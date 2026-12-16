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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_300_seed67_force15_matched_02_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.14314927443448572, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.14314927443448572, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.72-lumine2-cpu"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 48758, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 668, "inference_events": {"count": 668, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.42352189001394436, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010894495993852615, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.43512471599387936, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.15104424898163415, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0070034599921200424, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15838260899181478, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.17333316098665819, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005686627002432942, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.179307638987666, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.16591060400241986, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005029894993640482, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17117300399695523, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16745020399685018, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0052584240038413554, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17315379402134567, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 668, "tokens": null}, "bytes_written": 11095922, "dropped": 0, "dropped_essential": 0, "events": 7876, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00382374000037089, "instrumentation_overhead_s": 0.375297924678307, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 538, "saturation": 0, "serialization_s": 0.14615199106629007, "total_instrumentation_overhead_s": 0.375297924678307, "trace_bytes": 11095922, "trace_writer": {"bytes_written": 11095922, "dropped": 0, "dropped_essential": 0, "events": 7876, "flush_complete": true, "flush_duration_s": 0.00382374000037089, "instrumentation_overhead_s": 0.375297924678307, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 538, "saturation": 0, "serialization_s": 0.14615199106629007, "total_instrumentation_overhead_s": 0.375297924678307, "trace_bytes": 11095922, "write_errors": 0, "writer_busy_s": 0.49689631164073944, "writer_terminated": true, "written": 7876}, "write_errors": 0, "writer_busy_s": 0.49689631164073944, "writer_terminated": true, "written": 7876}, {"agent_metrics": {"inference_attempts": 696, "inference_events": {"count": 696, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2501365399803035, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0163868690142408, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2670875779876951, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.15386959401075728, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009943640005076304, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1641999300045427, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15558386300108396, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00927947400487028, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16519054101081565, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.16624929799581878, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009204783011227846, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1757165150193032, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16701823298353702, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008823416981613263, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17606877599610016, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 696, "tokens": null}, "bytes_written": 13616724, "dropped": 0, "dropped_essential": 0, "events": 9319, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004942400992149487, "instrumentation_overhead_s": 0.4317782764264848, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 704, "saturation": 0, "serialization_s": 0.16355133455363102, "total_instrumentation_overhead_s": 0.4317782764264848, "trace_bytes": 13616724, "trace_writer": {"bytes_written": 13616724, "dropped": 0, "dropped_essential": 0, "events": 9319, "flush_complete": true, "flush_duration_s": 0.004942400992149487, "instrumentation_overhead_s": 0.4317782764264848, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 704, "saturation": 0, "serialization_s": 0.16355133455363102, "total_instrumentation_overhead_s": 0.4317782764264848, "trace_bytes": 13616724, "write_errors": 0, "writer_busy_s": 0.5029061381646898, "writer_terminated": true, "written": 9319}, "write_errors": 0, "writer_busy_s": 0.5029061381646898, "writer_terminated": true, "written": 9319}, {"agent_metrics": {"inference_attempts": 662, "inference_events": {"count": 662, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2791127720265649, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.016041402996052057, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.29578984901309013, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16269404502236284, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009760990011272952, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1727397789945826, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.17563162100850604, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006221432995516807, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1820979729818646, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.1761566860077437, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005815520999021828, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18238689602003433, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.17610880598658696, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006406972010154277, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18276053800946102, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 662, "tokens": null}, "bytes_written": 7582334, "dropped": 0, "dropped_essential": 0, "events": 6453, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0030624110077042133, "instrumentation_overhead_s": 0.2876441033440642, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 518, "saturation": 0, "serialization_s": 0.12117097823647782, "total_instrumentation_overhead_s": 0.2876441033440642, "trace_bytes": 7582334, "trace_writer": {"bytes_written": 7582334, "dropped": 0, "dropped_essential": 0, "events": 6453, "flush_complete": true, "flush_duration_s": 0.0030624110077042133, "instrumentation_overhead_s": 0.2876441033440642, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 518, "saturation": 0, "serialization_s": 0.12117097823647782, "total_instrumentation_overhead_s": 0.2876441033440642, "trace_bytes": 7582334, "write_errors": 0, "writer_busy_s": 0.4430205239041243, "writer_terminated": true, "written": 6453}, "write_errors": 0, "writer_busy_s": 0.4430205239041243, "writer_terminated": true, "written": 6453}, {"agent_metrics": {"inference_attempts": 1141, "inference_events": {"count": 1141, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.20748215497587807, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.685698124580085e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20800075799343176, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.09758082500775345, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.769200364127755e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09788946399930865, "observation_id": "gga-1:off_line:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1092675400141161, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.5847984943538904e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10950068701640703, "observation_id": "gga-1:off_line:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.1098449130076915, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.489701728336513e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11017200801870786, "observation_id": "gga-1:off_line:28", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.09859572001732886, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.5578017812222242e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09882728499360383, "observation_id": "gga-1:off_line:32", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 1141, "tokens": null}, "bytes_written": 40953339, "dropped": 0, "dropped_essential": 0, "events": 24332, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008380946994293481, "instrumentation_overhead_s": 1.0938006392971147, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1114, "saturation": 0, "serialization_s": 0.35946293227607384, "total_instrumentation_overhead_s": 1.0938006392971147, "trace_bytes": 40953339, "trace_writer": {"bytes_written": 40953339, "dropped": 0, "dropped_essential": 0, "events": 24332, "flush_complete": true, "flush_duration_s": 0.008380946994293481, "instrumentation_overhead_s": 1.0938006392971147, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1114, "saturation": 0, "serialization_s": 0.35946293227607384, "total_instrumentation_overhead_s": 1.0938006392971147, "trace_bytes": 40953339, "write_errors": 0, "writer_busy_s": 0.832056307932362, "writer_terminated": true, "written": 24332}, "write_errors": 0, "writer_busy_s": 0.832056307932362, "writer_terminated": true, "written": 24332}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3835, "mean_s": 0.056472, "p95_s": 0.0709, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2937, "mean_s": 0.17737828069966427, "p95_s": 0.40039053600048646, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3835, "mean_s": 0.193116, "p95_s": 0.2696, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 429, "trace_errors": 429}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3213fc893685418885f672e835766886` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7d5a1f32a9aa4bbfb6111f98093b1a1a` at `5.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d85f5588a70f41cfa1386a403aeb4e52` at `12.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `cb0870aa7c9e438583cd194d8943da40` at `12.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f80024281d484319afd29896af13d606` at `18.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b06dcdf071d649fbb37b576dd19a175e` at `24.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a0eb2923f9d54054a442248b91b09407` at `26.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `dc9d93df8aba401a9ed66768009f3006` at `30.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c3a18154bf31499fb33d660996be4621` at `31.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `505fe5d82d8e4101a6f51ff769208ba2` at `35.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9c4383ce9ce44813bda990b1e04e2f62` at `37.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e6f4c3ddcc2141608895cba860bfc957` at `38.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 3167, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 3167, "valid_empty_actions": 1386}`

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
Value: `{"count": 12, "samples": [{"duration_s": 8.0, "end_s": 54.2, "first_observation_id": "gga-1:asteroid_capitalist:924", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:1080", "lifecycle_owned": false, "preceding_execution_id": "63cd7e1671254f32a69aa3530c500908", "start_s": 46.2}, {"duration_s": 10.4, "end_s": 25.0, "first_observation_id": "gga-1:blarglike:292", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:492", "lifecycle_owned": false, "preceding_execution_id": "e678bff37eab4d998f5fa3f4f4ac6731", "start_s": 14.6}, {"duration_s": 8.6, "end_s": 93.6, "first_observation_id": "gga-1:blarglike:1700", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1856", "lifecycle_owned": false, "preceding_execution_id": "e0ba86a6dc194681a826c6a510f844d9", "start_s": 85.0}, {"duration_s": 10.4, "end_s": 109.8, "first_observation_id": "gga-1:blarglike:1988", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:2192", "lifecycle_owned": false, "preceding_execution_id": "aa3bdaff615d4bc39080fb253901d673", "start_s": 99.4}, {"duration_s": 11.2, "end_s": 135.2, "first_observation_id": "gga-1:blarglike:2480", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:2696", "lifecycle_owned": false, "preceding_execution_id": "fcb461027aef4588941289323aff53d4", "start_s": 124.0}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a61bfa256918416cbacde37a6b6cf51f` at `46.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3ca21af1b8a4d6e89041a1f696ada2d` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `128fb99692484f32acf21a534b25ad28` at `85.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb140f97b67b46fcade3d52f39c097dd` at `99.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `17d6a7839cc844e5b5ceb1bddfc2a149` at `124.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6afe6452745546a9a03303c8bac041ac` at `136.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a711def6d02c495ca5887a0020760528` at `183.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3d51686ed6304318a3e977968befd4a2` at `275.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `f6d78759ac1045f8b09e2272c3dc56a9` at `216.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `c04f7b27f4e04c28b60ba27c2cf610b7` at `278.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `52437e5d07364654b5cfc2741d96e85c` at `0.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `7884751afd39442caf8191e81ff18a51` at `24.6s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 616, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 647, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 613, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1061, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 48, "completed_programs": 1, "completed_without_physical_dispatch": 1, "cpu_opportunities": 616, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 190, "effective_actions": 50, "physical_inputs": 2050, "selected_action_decisions": 616, "selected_decisions": 616}, "blarglike": {"completed_actions": 39, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 647, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 203, "effective_actions": 39, "physical_inputs": 3431, "selected_action_decisions": 647, "selected_decisions": 647}, "cavebots": {"completed_actions": 9, "completed_programs": 1, "completed_without_physical_dispatch": 1, "cpu_opportunities": 613, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 71, "effective_actions": 11, "physical_inputs": 692, "selected_action_decisions": 613, "selected_decisions": 613}, "off_line": {"completed_actions": 113, "completed_programs": 1, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1061, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 576, "effective_actions": 115, "physical_inputs": 14505, "selected_action_decisions": 1061, "selected_decisions": 1061}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 3, "interrupted": 31, "started": 2934}, "terminal_executions": 3}`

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

### E-01 — Lifecycle uncertainty: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{}`

### E-02 — Recovery exhaustion: INSUFFICIENT_EVIDENCE
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{}`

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
Value: `{"episodes": {"lumine2_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_force15_matched_02_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_force15_matched_02_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_force15_matched_02_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 2937 | 129.905 | 0.17737828069966427 / 0.40039053600048646 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 1040}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 616 | 0.20049141232944254 / 0.40066872801980935 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 65 | 0 / 0 | 35 | 0 | 0.0 | 0 |
| 30.0–60.0 | 64 | 0 / 0 | 106 | 0 | 0.0 | 0 |
| 60.0–90.0 | 63 | 0 / 0 | 209 | 10 | 0.0 | 0 |
| 90.0–120.0 | 61 | 0 / 0 | 551 | 14 | 0.0 | 0 |
| 120.0–150.0 | 62 | 0 / 0 | 32 | 0 | 0.0 | 0 |
| 150.0–180.0 | 62 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 180.0–210.0 | 61 | 0 / 0 | 302 | 3 | 0.0 | 0 |
| 210.0–240.0 | 57 | 0 / 0 | 137 | 5 | 0.0 | 0 |
| 240.0–270.0 | 61 | 0 / 0 | 66 | 7 | 0.0 | 0 |
| 270.0–300.0 | 60 | 0 / 0 | 611 | 9 | 0.0 | 0 |
| 300.0–327.1436968149792 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `0f8570bc8d314bdb9946895ce0f240db` |
| 1.8 | 0 | 0 | 0.0 | 0 | `8ec25328c6a64b85b2e448bff61acb96` |
| 3.8 | 0 | 0 | 0.0 | 0 | `8dde90fa60e44e128c72906ab881ac66` |
| 5.8 | 0 | 0 | 0.0 | 0 | `03e8ce1efcc347c6b9bd62465dd35904` |
| 7.6 | 0 | 0 | 0.0 | 0 | `0a5ee5e0caa54825a37bea752a1b1555` |
| 9.6 | 0 | 0 | 0.0 | 0 | `56fd6b825ba64fd59c909dddafc016b8` |
| 11.6 | 0 | 0 | 0.0 | 0 | `03eeeee12a27490588cbc22022238256` |
| 13.4 | 0 | 0 | 0.0 | 0 | `d56be4a1664f41c3b3c995a96b55536c` |
| 15.4 | 0 | 0 | 0.0 | 0 | `b43cae8bd0ba4350973f08de3a446a14` |
| 17.4 | 0 | 0 | 0.0 | 0 | `58b1d349cba74cdca6a0351c9977b720` |
| 19.2 | 0 | 0 | 0.0 | 0 | `30209a4336f54cb9ad093f968ff66e4a` |
| 21.2 | 0 | 0 | 0.0 | 0 | `1d719709ba844f32a8f432bdcecf62df` |
| 23.2 | 0 | 0 | 0.0 | 0 | `3b58e174c88045e1b81649f16f08cf4a` |
| 25.0 | 0 | 0 | 0.0 | 0 | `31b8b06914324f31931fbde067c4ce39` |
| 27.0 | 0 | 0 | 0.0 | 0 | `11b181ca97974f20832e5c1c7cd2ed13` |
| 28.8 | 0 | 0 | 0.0 | 0 | `48f593e469124c0b8379137e3c6feff6` |
| 30.8 | 0 | 0 | 0.0 | 0 | `dcd2003b6d3f4604882129f1c3fce6d0` |
| 32.4 | 0 | 0 | 0.0 | 0 | `4591a5fcfb3344348b94c61dae2a8f63` |
| 34.4 | 0 | 0 | 0.0 | 0 | `7b2414908ced464ab28bd82310db007b` |
| 36.2 | 0 | 0 | 0.0 | 0 | `c32cdb129f6443e4afb98d84fb6ffed8` |
| 38.2 | 0 | 0 | 0.0 | 0 | `3df87fe6700e47d484f8acc0118eb51e` |
| 39.8 | 0 | 0 | 0.0 | 0 | `4fb4e3791d164cd4bcfdf61767de7dcf` |
| 41.6 | 0 | 0 | 0.0 | 0 | `70fc38124a61435e9e2943f73928b43a` |
| 43.6 | 0 | 0 | 0.0 | 0 | `07714d46c5e748faa126f7b6508906f1` |
| 45.4 | 0 | 0 | 0.0 | 0 | `7082154bde5b4a1e8d0b5b477d00e576` |
| 47.4 | 0 | 0 | 0.0 | 0 | `3c6e567ea94346f781f77c7b55e3662e` |
| 49.4 | 0 | 0 | 0.0 | 0 | `4f416dafbb7d42a4b58d4de8b0b159f1` |
| 51.4 | 0 | 0 | 0.0 | 0 | `f4b0013ec5644e1e81e355f1c3922505` |
| 53.2 | 0 | 0 | 0.0 | 0 | `61f03618c6064d2b96ec751dd2c101da` |
| 55.0 | 0 | 0 | 0.0 | 0 | `83de971e051240acbada3cd163b1858a` |
| 56.8 | 0 | 0 | 0.0 | 0 | `8459f16e6cc041fea733c9f9a6037670` |
| 58.6 | 0 | 0 | 0.0 | 0 | `e22e1392977748579efd2016939876ed` |
| 60.4 | 0 | 0 | 0.0 | 0 | `548049d1659a4abea0324e935f080746` |
| 62.0 | 0 | 0 | 0.0 | 0 | `dbb03b29a5f54f0c84f893063942a3b5` |
| 63.8 | 0 | 0 | 0.0 | 0 | `17e3f2d992c04c00ad91e0f52ca1a87d` |
| 65.4 | 0 | 0 | 0.0 | 0 | `6521c068996941bc86754af7240bb5d1` |
| 67.4 | 0 | 0 | 0.0 | 0 | `3187cbe1647f49aeb5b2f970e7153f65` |
| 69.4 | 0 | 0 | 0.0 | 0 | `f70562493a704f7dbe9bd899f1c4b796` |
| 71.4 | 0 | 0 | 0.0 | 0 | `01a8496501394bffb795fa4e2887c04f` |
| 73.0 | 0 | 0 | 0.0 | 0 | `b913e6807b0f47469d9632eaf795d6a4` |
| 74.8 | 0 | 0 | 0.0 | 0 | `ad487112b85e4a4782e2ef10378fbdd0` |
| 76.8 | 0 | 0 | 0.0 | 0 | `f3441cb23ffb45d8b1d99fd7f981fa8c` |
| 78.4 | 0 | 0 | 0.0 | 0 | `0b56a9686dcf4bfda4963cad98534abd` |
| 80.2 | 0 | 0 | 0.0 | 0 | `c8b895f23ebd4d1e88806f1e7b41785f` |
| 82.0 | 0 | 0 | 0.0 | 0 | `85c8a97665c3464da54985f716051179` |
| 84.0 | 0 | 0 | 0.0 | 0 | `4358a33119a54f1592a9c8457a332974` |
| 85.6 | 0 | 0 | 0.0 | 0 | `5fbe511f456445c89af6e15b94f4484d` |
| 87.4 | 0 | 0 | 0.0 | 0 | `2616351847194d43b08ebf5408fd8051` |
| 89.2 | 0 | 0 | 0.0 | 0 | `7466dfe4966f4e8192b7d2361adfdea8` |
| 90.8 | 0 | 0 | 0.0 | 0 | `463a1107db1f47f79739cd06ce811049` |
| 92.4 | 0 | 0 | 0.0 | 0 | `5b25678a94a44fa5b52898054cd00971` |
| 94.4 | 0 | 0 | 0.0 | 0 | `ea99405d20c44abe9aee0048e7438dd3` |
| 96.4 | 0 | 0 | 0.0 | 0 | `0b7ffeeed8c942ae95fbaa62a04b53d6` |
| 98.4 | 0 | 0 | 0.0 | 0 | `2a01c4200c63470fa17b1c9f6ffa5d1c` |
| 100.2 | 0 | 0 | 0.0 | 0 | `712c1693e1e34e9bac3682f67b9a381c` |
| 102.2 | 0 | 0 | 0.0 | 0 | `792881ee6c104b22a2f89686e2987e6f` |
| 104.0 | 0 | 0 | 0.0 | 0 | `34623906f7264e149d173a70f91cb136` |
| 105.6 | 0 | 0 | 0.0 | 0 | `9ce35cd862ac41a58d322b0bc853a535` |
| 107.2 | 0 | 0 | 0.0 | 0 | `c3c483bf007a451bac10d0d27c58a30b` |
| 109.0 | 0 | 0 | 0.0 | 0 | `4bbc59307eda4359a25fcc0e44d6c272` |
| 110.8 | 0 | 0 | 0.0 | 0 | `1a4fe8987f8e40ab8eb68fb8979d0943` |
| 112.8 | 0 | 0 | 0.0 | 0 | `db0cbe8946e3425f8018b1ada76c2031` |
| 114.8 | 0 | 0 | 0.0 | 0 | `a42babcd7ace4ed29407fca481a900d3` |
| 116.2 | 0 | 0 | 0.0 | 0 | `20aa983f4a4d423da810c724b34ef44e` |
| 117.8 | 0 | 0 | 0.0 | 0 | `26e53b202d6c41e8827aa7ff60daaa10` |
| 119.4 | 0 | 0 | 0.0 | 0 | `f64ee13f83ba434cada1946b571a4f87` |
| 121.4 | 0 | 0 | 0.0 | 0 | `9be38c88c7e04db6b33cb93f0a4e49c2` |
| 123.2 | 0 | 0 | 0.0 | 0 | `1c0175cc0d004ef298b8f452f028cdf1` |
| 124.8 | 0 | 0 | 0.0 | 0 | `be54135b581d41d1b536a59591d58404` |
| 126.8 | 0 | 0 | 0.0 | 0 | `e5453cc7224043c79e666bec58abdf6e` |
| 128.8 | 0 | 0 | 0.0 | 0 | `9267fd11dd7d488483610649904467e9` |
| 130.4 | 0 | 0 | 0.0 | 0 | `a1efcfe68a784493873d39bd11e7ec15` |
| 132.2 | 0 | 0 | 0.0 | 0 | `6d7169508aeb45ef9100e93457ebbe99` |
| 134.0 | 0 | 0 | 0.0 | 0 | `2fe8d80332944e349a93c4a750b01195` |
| 136.0 | 0 | 0 | 0.0 | 0 | `90b90da6cb054bbbb3618502c8233e2d` |
| 138.0 | 0 | 0 | 0.0 | 0 | `4119ffee2edc43479b26dcbda31afce3` |
| 139.6 | 0 | 0 | 0.0 | 0 | `6b2d9dbf003f43fb8ac80c56d4181272` |
| 141.4 | 0 | 0 | 0.0 | 0 | `aa4ab84b908846119c6919d5002e6caf` |
| 143.4 | 0 | 0 | 0.0 | 0 | `bdb5d74207e042059727d6889f6f6d5e` |
| 145.4 | 0 | 0 | 0.0 | 0 | `d474879d3b7c4b5581fead34ad40e294` |
| 147.0 | 0 | 0 | 0.0 | 0 | `7d2308e0d96745948e31818b6b3e9071` |
| 148.8 | 0 | 0 | 0.0 | 0 | `34b179af83204a838091d4f7a3117093` |
| 150.8 | 0 | 0 | 0.0 | 0 | `bc6f58fe6e60451ab2e862991380281a` |
| 152.0 | 0 | 0 | 0.0 | 0 | `63b6a0d286c040f09609070dbad6cf32` |
| 154.0 | 0 | 0 | 0.0 | 0 | `38c8cb1bf3e04f8bad339adb98dc8175` |
| 156.0 | 0 | 0 | 0.0 | 0 | `8b82fa487126456fa4e61e12d14c9343` |
| 157.8 | 0 | 0 | 0.0 | 0 | `b2c43e508a7d4038b68573e7c5891133` |
| 159.2 | 0 | 0 | 0.0 | 0 | `aa8b57823e6b4118a274f5f62f7c2e83` |
| 161.2 | 0 | 0 | 0.0 | 0 | `419414c213ca49bcb01d8f54ab032c55` |
| 162.8 | 0 | 0 | 0.0 | 0 | `3dcaa21dd14e4060863ca75d3d74d224` |
| 164.6 | 0 | 0 | 0.0 | 0 | `42db22d3920b49eeb83e185569f4ee89` |
| 166.6 | 0 | 0 | 0.0 | 0 | `2a3260b3242948219a28660c63ea8433` |
| 168.6 | 0 | 0 | 0.0 | 0 | `eab17c6f3658466d98387fa90488e6e0` |
| 169.8 | 0 | 0 | 0.0 | 0 | `7523fd90381948a3b5d1af73c28806e2` |
| 171.8 | 0 | 0 | 0.0 | 0 | `6bca769a6b0d494d96dabba2d38c9b21` |
| 173.8 | 0 | 0 | 0.0 | 0 | `2e064778b13d4043a828e7e03de3ffc7` |
| 175.8 | 0 | 0 | 0.0 | 0 | `d828e080d066451e8ec94ee6a633dc2c` |
| 177.4 | 0 | 0 | 0.0 | 0 | `59224276465a4b4e97b635c15086b00a` |
| 179.4 | 0 | 0 | 0.0 | 0 | `b0282201dd044be1bc4ba32285b5cebb` |
| 181.4 | 0 | 0 | 0.0 | 0 | `6d46266733d241aa86e0260d3e66d0bd` |
| 182.8 | 0 | 0 | 0.0 | 0 | `488f8cebc28345aa9d80e572c3f34ac9` |
| 184.8 | 0 | 0 | 0.0 | 0 | `1427fff9c2be4a2091a9b95eac204430` |
| 186.8 | 0 | 0 | 0.0 | 0 | `f5204ca9526044df870958ac6e9f9f76` |
| 188.6 | 0 | 0 | 0.0 | 0 | `8e51b37e35614cd6b4ab190ffacce274` |
| 190.2 | 0 | 0 | 0.0 | 0 | `95436575c61f44a7a5a7d0364ce73173` |
| 192.2 | 0 | 0 | 0.0 | 0 | `7046616676ed4d8f8c5217403b874cce` |
| 194.2 | 0 | 0 | 0.0 | 0 | `396818a662214d9e9b19060a5d465bed` |
| 195.8 | 0 | 0 | 0.0 | 0 | `bd4bf94766b94d1c97726d9ac223d2bc` |
| 197.2 | 0 | 0 | 0.0 | 0 | `f92f663551314ed4916b39e502efc2e9` |
| 199.0 | 0 | 0 | 0.0 | 0 | `f323e1b490c3421ba54e2d43129f4d2c` |
| 201.0 | 0 | 0 | 0.0 | 0 | `fa691c4c1e0b4333bac6bf9f58702264` |
| 202.8 | 0 | 0 | 0.0 | 0 | `59097aaa74b24079bc5a02b8b9b750cf` |
| 204.4 | 0 | 0 | 0.0 | 0 | `3c5ab4134b514585b61e7ae68df9a436` |
| 206.2 | 0 | 0 | 0.0 | 0 | `bd7d15eff4344ab0bbadc32db513b3de` |
| 207.8 | 0 | 0 | 0.0 | 0 | `199fe82bd2c345ecab0c05fbe56df511` |
| 209.8 | 0 | 0 | 0.0 | 0 | `b98445b2ba734bcabdb9c7758a105327` |
| 211.8 | 0 | 0 | 0.0 | 0 | `cfc74d5afed641ffa52828ce4d4e53ea` |
| 213.2 | 0 | 0 | 0.0 | 0 | `5a0248ef0cc14c8a9a96b5a99aaf37fb` |
| 214.6 | 0 | 0 | 0.0 | 0 | `1ca465d3fcb4499ead106379ede8f495` |
| 216.4 | 0 | 0 | 0.0 | 0 | `8a3eb52b5ff0449f98763178e2605114` |
| 218.4 | 0 | 0 | 0.0 | 0 | `4a8e136061684d2bada96e1b27135dbf` |
| 220.2 | 0 | 0 | 0.0 | 0 | `9e5058853c55481b857b9ff8e75721bb` |
| 221.8 | 0 | 0 | 0.0 | 0 | `15fb34708b124810a2f85dbc66c97f3d` |
| 223.2 | 0 | 0 | 0.0 | 0 | `4cba7dc1d92b4d6e9d6bd0906c30b125` |
| 224.8 | 0 | 0 | 0.0 | 0 | `2bf0e250d164454db64569e79eb4000d` |
| 226.4 | 0 | 0 | 0.0 | 0 | `66227020b0c74edbb4e40bbc50bf187a` |
| 228.0 | 0 | 0 | 0.0 | 0 | `7375073367274b5e823e4e0a816003bd` |
| 230.0 | 0 | 0 | 0.0 | 0 | `4072fd1fde674664ba501ba0d58d56e9` |
| 232.0 | 0 | 0 | 0.0 | 0 | `82168edef7374076a1788796a495a3b2` |
| 233.8 | 0 | 0 | 0.0 | 0 | `074a6d5e96f345d4a7bf4ee8f3835003` |
| 235.4 | 0 | 0 | 0.0 | 0 | `06151ec07ec5470abb92aa83d19599cf` |
| 237.4 | 0 | 0 | 0.0 | 0 | `44d7edb501a14331abb0c03a7d33416f` |
| 239.2 | 0 | 0 | 0.0 | 0 | `d9c1183757ed496ca82c2ee0c99d8b93` |
| 240.8 | 0 | 0 | 0.0 | 0 | `c5a32e10fb9c4eaaa932fd51e8ebdcf5` |
| 242.6 | 0 | 0 | 0.0 | 0 | `6218095c8a394f00a4497467c147cdd2` |
| 244.6 | 0 | 0 | 0.0 | 0 | `2cf8aa6018f6453792e00617710596ec` |
| 246.4 | 0 | 0 | 0.0 | 0 | `94deef8e2d46465684f4552bd721957f` |
| 247.8 | 0 | 0 | 0.0 | 0 | `c3a859f3280c490b8c1bf3374a770a17` |
| 249.8 | 0 | 0 | 0.0 | 0 | `6a43f716c10f40e0a91dbcf9da8176cf` |
| 251.8 | 0 | 0 | 0.0 | 0 | `503fc1b37dad40c0beb3a840ce87a3b0` |
| 253.8 | 0 | 0 | 0.0 | 0 | `90e5ce511055438595ec6d4f8fd171df` |
| 255.2 | 0 | 0 | 0.0 | 0 | `5809902b8aec48e3b7533cf17be2dca5` |
| 257.2 | 0 | 0 | 0.0 | 0 | `a34b3664026f4cb18ee72f4d933e1d8c` |
| 259.0 | 0 | 0 | 0.0 | 0 | `a82aa03321354862825aa6c027b42fc8` |
| 260.8 | 0 | 0 | 0.0 | 0 | `fae2497ef7a44c4696a38bab90ff0780` |
| 262.4 | 0 | 0 | 0.0 | 0 | `9255155a2225482a9d41960384bb9ddd` |
| 264.4 | 0 | 0 | 0.0 | 0 | `1c7c75f746f4496390ec2ce5c6aed671` |
| 266.4 | 0 | 0 | 0.0 | 0 | `2416cbf601694579a3b9c51cc6f6850c` |
| 267.8 | 0 | 0 | 0.0 | 0 | `4f9cbadda884467e894a8cc8cbdae64b` |
| 269.6 | 0 | 0 | 0.0 | 0 | `b354d4bd8e524a5095ed4cbfb02fe70f` |
| 271.4 | 0 | 0 | 0.0 | 0 | `0874aa6e44ef485a933afd8cbadb5afd` |
| 273.4 | 0 | 0 | 0.0 | 0 | `9ea68710a4114bf39b7a5948f61110e2` |
| 274.8 | 0 | 0 | 0.0 | 0 | `a7b1d0ce2d1345ff81e9d31c197830d2` |
| 276.6 | 0 | 0 | 0.0 | 0 | `abe2966a32e44be0972ec3daf112f36b` |
| 278.6 | 0 | 0 | 0.0 | 0 | `e371d0b0506e426489b2dc137c249f5d` |
| 280.6 | 0 | 0 | 0.0 | 0 | `1b13f9e2b5c94038a549332807c49f41` |
| 282.2 | 0 | 0 | 0.0 | 0 | `a0dafe36080f45eeb036f149188a24ac` |
| 284.2 | 0 | 0 | 0.0 | 0 | `abbaec456d2445d384bdd25804629f7b` |
| 286.2 | 0 | 0 | 0.0 | 0 | `7c8ef458a96f4bdc818d9f6e9e5a42c0` |
| 287.8 | 0 | 0 | 0.0 | 0 | `b88286e28a184382bcd0b2b470b4ae0d` |
| 289.6 | 0 | 0 | 0.0 | 0 | `9c9528dbc6754c82b17ae742edd6a9f8` |
| 291.2 | 0 | 0 | 0.0 | 0 | `c589edba10f543dd8ff13c76a69c74bf` |
| 293.0 | 0 | 0 | 0.0 | 0 | `7e1e33fb82c045668cd67dc31ee18942` |
| 294.8 | 0 | 0 | 0.0 | 0 | `c368f7ac9d2b4087a1a1016091255c28` |
| 296.4 | 0 | 0 | 0.0 | 0 | `a0347f8113e2421bb9a13b1a1b249ae9` |
| 298.2 | 0 | 0 | 0.0 | 0 | `cc6e3b671702470abd9528d03eeacbe1` |
| 299.6 | 0 | 0 | 0.0 | 0 | `fe8c432a2abb44beb5b185af38bf701e` |
| 300.0 | 0 | 0 | 0.0 | 0 | `ad1a34602b2d4f26a122dd46ca9eb024` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 647 | 0.21947952799450093 / 0.5303776969958562 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 65 | 0 / 0 | 51 | 0 | 0.0 | 0 |
| 30.0–60.0 | 63 | 0 / 0 | 285 | 3 | 0.0 | 0 |
| 60.0–90.0 | 66 | 0 / 0 | 308 | 3 | 0.0 | 0 |
| 90.0–120.0 | 64 | 0 / 0 | 249 | 2 | 0.0 | 0 |
| 120.0–150.0 | 69 | 0 / 0 | 36 | 0 | 0.0 | 0 |
| 150.0–180.0 | 65 | 0 / 0 | 178 | 3 | 0.0 | 0 |
| 180.0–210.0 | 67 | 0 / 0 | 80 | 1 | 0.0 | 0 |
| 210.0–240.0 | 61 | 0 / 0 | 1466 | 16 | 1.0 | 0 |
| 240.0–270.0 | 62 | 0 / 0 | 706 | 10 | 0.0 | 0 |
| 270.0–300.0 | 65 | 0 / 0 | 72 | 1 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–396.8789043559809 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e9ccd54305ed466faaa6d24dcdc49fae` |
| 1.8 | 0 | 0 | 0.0 | 0 | `fb5f779e545248cc9ae96404cd181b12` |
| 3.8 | 0 | 0 | 0.0 | 0 | `3355e5fb93d44f769ce70a8b2d041094` |
| 5.8 | 0 | 0 | 0.0 | 0 | `1c25387a4f8d47fe83a0d855e6e36608` |
| 7.6 | 0 | 0 | 0.0 | 0 | `06850770df644c129e7795835d47f124` |
| 9.6 | 0 | 0 | 0.0 | 0 | `d1009fd5e1e44aa8abeba2a548917d55` |
| 11.6 | 0 | 0 | 0.0 | 0 | `0742ef668f29421c938eb3b61c30966e` |
| 13.2 | 0 | 0 | 0.0 | 0 | `2b82b3cd1c374016abcb5a41f02c429e` |
| 15.0 | 0 | 0 | 0.0 | 0 | `aee17b06a3c748bda1a5e913e23588e5` |
| 17.0 | 0 | 0 | 0.0 | 0 | `62e1c52237114a139508d40cf375dc1b` |
| 19.0 | 0 | 0 | 0.0 | 0 | `c6eb35e844624613834908168880d8d8` |
| 20.8 | 0 | 0 | 0.0 | 0 | `f572714973504d71bdb5478fa86dced4` |
| 22.8 | 0 | 0 | 0.0 | 0 | `18d723a920654b5ebc9376ffb04e017f` |
| 24.6 | 0 | 0 | 0.0 | 0 | `bd87b6bd027e4c5f9debde5873c8d9c9` |
| 26.2 | 0 | 0 | 0.0 | 0 | `323f93705d6f417389b48e0a1f7dadba` |
| 28.0 | 0 | 0 | 0.0 | 0 | `7e0ded54c28e42938edfce70a659f283` |
| 29.8 | 0 | 0 | 0.0 | 0 | `2acb55467a204f0d9cbcfa55f82b0d12` |
| 31.8 | 0 | 0 | 0.0 | 0 | `f41c41b8650d449cb560d98e300acdd3` |
| 33.6 | 0 | 0 | 0.0 | 0 | `5273a37e3b8a4af88201282c9ea0c23d` |
| 35.6 | 0 | 0 | 0.0 | 0 | `2637834bef714f44b2674e82c7e3facf` |
| 37.6 | 0 | 0 | 0.0 | 0 | `978b54ee3031485ba4a353335a4c1246` |
| 39.4 | 0 | 0 | 0.0 | 0 | `0d00bb74fe2b4a978283c28bd8c14d10` |
| 41.2 | 0 | 0 | 0.0 | 0 | `5c34c3e0fd0241918de97085c7bb6fa0` |
| 43.0 | 0 | 0 | 0.0 | 0 | `5b0da48d9faf41cbb23e16af8e77731b` |
| 45.0 | 0 | 0 | 0.0 | 0 | `ea7eb5075abb47259de89d6a5449d995` |
| 46.4 | 0 | 0 | 0.0 | 0 | `42a7841451864eb5bd44bcc7b6bb0b0c` |
| 48.4 | 0 | 0 | 0.0 | 0 | `48d0500b9b134e11bb8b900e1ac44a3a` |
| 50.2 | 0 | 0 | 0.0 | 0 | `4909c7cd1a904ac2bcfb2194c8d790fb` |
| 52.2 | 0 | 0 | 0.0 | 0 | `bdb47ddd12a64b8d911e2f69a3db5bc6` |
| 53.8 | 0 | 0 | 0.0 | 0 | `8c107d4bad904fd09d1ed438d0853417` |
| 55.6 | 0 | 0 | 0.0 | 0 | `f2393a5d72ad4d4caa531654d61b8858` |
| 57.4 | 0 | 0 | 0.0 | 0 | `e3222981399844319f1a34a4e87019e9` |
| 59.2 | 0 | 0 | 0.0 | 0 | `3ba5612cd95846a68d3330f93d2f6215` |
| 61.2 | 0 | 0 | 0.0 | 0 | `66c3cd2a6275408d8f758fe4ba1219b5` |
| 63.2 | 0 | 0 | 0.0 | 0 | `b10cd290ad674fb7af14c1bc2b80ed42` |
| 65.2 | 0 | 0 | 0.0 | 0 | `e479121131a04bff80b0b905d0c6b13c` |
| 67.0 | 0 | 0 | 0.0 | 0 | `435d4eafe87347e79027a26613c7056f` |
| 69.0 | 0 | 0 | 0.0 | 0 | `b9a9537f9f7d484097073cbdb5290780` |
| 71.0 | 0 | 0 | 0.0 | 0 | `0c215eafd3b5471ebb071352d0467cf4` |
| 72.8 | 0 | 0 | 0.0 | 0 | `aa2066e1c1074010bd665a9e099542dc` |
| 74.8 | 0 | 0 | 0.0 | 0 | `d0fc814130af44688d8efdff0e730e82` |
| 76.6 | 0 | 0 | 0.0 | 0 | `da07b2bad52749b5b42a9ed9ea38d847` |
| 78.6 | 0 | 0 | 0.0 | 0 | `89a7af3188df40409eb6af610154d024` |
| 80.2 | 0 | 0 | 0.0 | 0 | `5153e6a072eb44adba2781a19013543c` |
| 82.0 | 0 | 0 | 0.0 | 0 | `2bbd94700d1e42d98b5c14a91a9601bf` |
| 83.8 | 0 | 0 | 0.0 | 0 | `15e93bcb908f49b6bf5db3223a8b14d4` |
| 85.4 | 0 | 0 | 0.0 | 0 | `900556f644f94d81822fa5d325bb8ada` |
| 87.4 | 0 | 0 | 0.0 | 0 | `d6c36e722f404cfbaa8060acb3521a54` |
| 89.2 | 0 | 0 | 0.0 | 0 | `8491b1a5dfff46f4a4a50d4a87f75afb` |
| 91.2 | 0 | 0 | 0.0 | 0 | `e9ce11ffce9e453c9f6065f26f2a6e20` |
| 93.2 | 0 | 0 | 0.0 | 0 | `7ec2f7f05a354daa908bdfe138071cbe` |
| 94.8 | 0 | 0 | 0.0 | 0 | `fb9c418272524b7f96934fc78ca5b97f` |
| 96.8 | 0 | 0 | 0.0 | 0 | `f210cb42fc80485a98cc655390f26ca8` |
| 98.4 | 0 | 0 | 0.0 | 0 | `3e671376277147c29bbbb80d0398cf1c` |
| 100.2 | 0 | 0 | 0.0 | 0 | `01a258fdb3f74160b635ae311afc87ab` |
| 102.2 | 0 | 0 | 0.0 | 0 | `c3b79628b087473f9372fd808149f58a` |
| 104.2 | 0 | 0 | 0.0 | 0 | `dcc8b5d6d68a4279a9cd6cd9649ebd8f` |
| 106.2 | 0 | 0 | 0.0 | 0 | `bf10632ec2e9494f93ccd280f992c2a1` |
| 108.2 | 0 | 0 | 0.0 | 0 | `8b9bae86e064464e9e53d2872ed3f36b` |
| 109.8 | 0 | 0 | 0.0 | 0 | `442686e309f449f19ae1727d6424dfff` |
| 111.8 | 0 | 0 | 0.0 | 0 | `6479313fb29c4764862cecfe350d3224` |
| 113.6 | 0 | 0 | 0.0 | 0 | `b7a243140e05427babe39e64b5f622b6` |
| 115.4 | 0 | 0 | 0.0 | 0 | `bed08913f3da478d8c50492e75a5844d` |
| 117.4 | 0 | 0 | 0.0 | 0 | `5b11f1a05965478382130e9ccced7e52` |
| 119.0 | 0 | 0 | 0.0 | 0 | `6f972a0318654fe8b5b3a7e5e371ff3b` |
| 120.6 | 0 | 0 | 0.0 | 0 | `92db7242e7254924820ebc460e959fba` |
| 122.6 | 0 | 0 | 0.0 | 0 | `b640cd04b13349d8af199d3c6a1a7849` |
| 124.4 | 0 | 0 | 0.0 | 0 | `2ee17a0f6a73444eb50a250cd60b617a` |
| 126.4 | 0 | 0 | 0.0 | 0 | `aea85ad664334fe69ee6af582654222d` |
| 128.4 | 0 | 0 | 0.0 | 0 | `f99ce12e75e54994a300aa6bd771f13a` |
| 130.4 | 0 | 0 | 0.0 | 0 | `d1f56d944ae648249e5b39e5a7571a37` |
| 132.4 | 0 | 0 | 0.0 | 0 | `5481674caacd4318889f81a21988f28b` |
| 134.4 | 0 | 0 | 0.0 | 0 | `8ea73d2fbe984fabbe4fdb71a8a878ee` |
| 136.4 | 0 | 0 | 0.0 | 0 | `aa4d279a0be24a04b22dab16c5544263` |
| 138.4 | 0 | 0 | 0.0 | 0 | `739dd2b2221a4df5bc8ab47c56262735` |
| 140.4 | 0 | 0 | 0.0 | 0 | `91f38c474f8f4bdaadf54257164c9ea5` |
| 142.4 | 0 | 0 | 0.0 | 0 | `ce67d8ad56224660833df5747cc8e9de` |
| 144.4 | 0 | 0 | 0.0 | 0 | `9ff1fdac77ce4c419ac1a4c7051ef1d2` |
| 146.4 | 0 | 0 | 0.0 | 0 | `34e3562f9a29426cb824b72809260e6a` |
| 148.4 | 0 | 0 | 0.0 | 0 | `9ed6d9d846e641dba0c508140c5b38f5` |
| 150.4 | 0 | 0 | 0.0 | 0 | `15d9a395dddc435fae70b524bc6bf93a` |
| 152.4 | 0 | 0 | 0.0 | 0 | `0d7d971106084c739ff5f1114250d55d` |
| 154.2 | 0 | 0 | 0.0 | 0 | `2fe41551b7194da1b06395b2ea49c7ed` |
| 156.2 | 0 | 0 | 0.0 | 0 | `f04545e121ae41649bd6dc2f7bbbd75c` |
| 158.2 | 0 | 0 | 0.0 | 0 | `51465c609cc642b681a83e230c425251` |
| 160.2 | 0 | 0 | 0.0 | 0 | `7dbf920c82264bdc98d9f083bd34c149` |
| 161.8 | 0 | 0 | 0.0 | 0 | `6825ce5a65784c6cba28780715937cdf` |
| 163.8 | 0 | 0 | 0.0 | 0 | `9297c7609621453b8e1e6d1cd98c841e` |
| 165.4 | 0 | 0 | 0.0 | 0 | `c2cba7b514484703be13af0f63271819` |
| 167.2 | 0 | 0 | 0.0 | 0 | `df2c647fb8084e37a1dd04e452e04ff2` |
| 168.8 | 0 | 0 | 0.0 | 0 | `39105b50da21430e9116bda87e2578d8` |
| 170.6 | 0 | 0 | 0.0 | 0 | `b91f7f4bfc6b41e8b837b3899075cd54` |
| 172.6 | 0 | 0 | 0.0 | 0 | `f98e94968d284aa8818148066c3185d6` |
| 174.4 | 0 | 0 | 0.0 | 0 | `d82a6bd1388b4f6fb14b34ae5938c294` |
| 176.4 | 0 | 0 | 0.0 | 0 | `0f3b958df6f84bce8575ae1646d1f450` |
| 178.4 | 0 | 0 | 0.0 | 0 | `4d1f53cc1e674354ae455670630cc2fd` |
| 180.2 | 0 | 0 | 0.0 | 0 | `4b5f7e78fb7b4e419ec2e75a9b814ca1` |
| 182.2 | 0 | 0 | 0.0 | 0 | `f147af8673cc43cab315482fc8f0bea9` |
| 184.2 | 0 | 0 | 0.0 | 0 | `297f87869b5f4d92afff4cacc5460fc7` |
| 186.2 | 0 | 0 | 0.0 | 0 | `ffa8273fee3243dd890bc1aaf148ce12` |
| 188.2 | 0 | 0 | 0.0 | 0 | `55d77f252daa4a6192a99be4ce689c8d` |
| 190.0 | 0 | 0 | 0.0 | 0 | `53ffce9974394a72ae05898b7518047d` |
| 192.0 | 0 | 0 | 0.0 | 0 | `6ad8a90a61184699a0970ab65384bfee` |
| 193.8 | 0 | 0 | 0.0 | 0 | `67b90fccf7b841bfa34574b08a8846a5` |
| 195.8 | 0 | 0 | 0.0 | 0 | `e205a387e71b4cf4b49e57c98e1dce5b` |
| 197.6 | 0 | 0 | 0.0 | 0 | `fc778dc102e94418b394a38c1d745233` |
| 199.2 | 0 | 0 | 0.0 | 0 | `150cfa09a50b4c15a4e5077ebb2be41a` |
| 201.2 | 0 | 0 | 0.0 | 0 | `14a648df860e4f45951b740532a31f02` |
| 203.0 | 0 | 0 | 0.0 | 0 | `5079c236a09e40f68b93a3da884c393d` |
| 205.0 | 0 | 0 | 0.0 | 0 | `a6eea2cf2f4f431bb323a2e8a50627d5` |
| 207.0 | 0 | 0 | 0.0 | 0 | `305c6668b9624d86aeb4a20df5dfb008` |
| 209.0 | 0 | 0 | 0.0 | 0 | `e659845047a14de09a3c98578ca6eba2` |
| 210.8 | 0 | 0 | 0.0 | 0 | `03860ddfce8b437c938263a7cd41d7fe` |
| 212.4 | 0 | 0 | 0.0 | 0 | `b08481fc93f9429d884c43f6f8242f3c` |
| 214.0 | 0 | 0 | 0.0 | 0 | `b44c9dea9c16450b9ec62076949300ca` |
| 215.8 | 0 | 0 | 0.0 | 0 | `99b8562653dd47629eb4004a932fc952` |
| 217.2 | 0 | 0 | 0.0 | 0 | `01c5109e22824fd598faa87b0765af9a` |
| 218.8 | 0 | 0 | 0.0 | 0 | `29c8955868404d4f942b31d71686e69c` |
| 220.6 | 0 | 0 | 0.0 | 0 | `0fd20984b23a4130a186b6d4269a682a` |
| 222.6 | 0 | 0 | 0.0 | 0 | `1be4f45e6c204458848f37e3f78c96b3` |
| 224.4 | 1 | 1 | 0.0 | 1 | `5d95c251ac4e4f08beb0c03d4ba2600d` |
| 226.4 | 1 | 1 | 0.0 | 0 | `c7b294de04854b7eb8539aa7d971836e` |
| 228.2 | 1 | 1 | 0.0 | 0 | `6ccc27044a60459abcff37affe7a1a6c` |
| 230.0 | 1 | 1 | 0.0 | 0 | `aa22c261d6cb4cc9854945c6e9dd8af4` |
| 231.8 | 1 | 1 | 0.0 | 0 | `b4e81ddeae6145cf83ed1ca4b1feeb79` |
| 233.8 | 1 | 1 | 0.0 | 0 | `1a24dc22965b40959c4642382c76a476` |
| 235.6 | 1 | 1 | 0.0 | 0 | `f3fcc67b6b23413f932a065384b625c1` |
| 237.6 | 1 | 1 | 0.0 | 0 | `66a19a03e69149819a107eb67ed0ad23` |
| 239.6 | 1 | 1 | 0.0 | 0 | `3346ddfed6104640974d296aad64afb5` |
| 241.4 | 1 | 1 | 0.0 | 0 | `9f2b51b3eece4ca283418e43d7a4bdb4` |
| 243.0 | 1 | 1 | 0.0 | 0 | `a06589a1fafd439caee799d3edb12301` |
| 245.0 | 1 | 1 | 0.0 | 0 | `ee94c239b2ae4ed4a98c241465fe7194` |
| 246.8 | 1 | 1 | 0.0 | 0 | `5b71d7bb5a6b419080db2a64445c5cb6` |
| 248.6 | 1 | 1 | 0.0 | 0 | `f4365fd9ac124b708861c20e174bbf6d` |
| 250.4 | 1 | 1 | 0.0 | 0 | `36d36157e6d84bb9add0610c4df9b32d` |
| 252.4 | 1 | 1 | 0.0 | 0 | `841ce128a9ad4a8495b2550a1b52dd43` |
| 254.2 | 1 | 1 | 0.0 | 0 | `f04de342590a43dea20e05fa249dfd8d` |
| 256.0 | 1 | 1 | 0.0 | 0 | `90910179777d497e8740023437735bb0` |
| 257.6 | 1 | 1 | 0.0 | 0 | `1545e7c5c3734602918184e92399dcc9` |
| 259.6 | 1 | 1 | 0.0 | 0 | `330fbf3b1afc4d62b5280684e80c4513` |
| 261.4 | 1 | 1 | 0.0 | 0 | `4cf5254ccc9449ebab4b763e7c3a5028` |
| 263.0 | 1 | 1 | 0.0 | 0 | `9b10597c87b8483f97a945a15d8aa6e3` |
| 264.8 | 1 | 1 | 0.0 | 0 | `fb222b9209164a56825c3d32f769be56` |
| 266.8 | 1 | 1 | 0.0 | 0 | `81da3368fb5e49ea831048140cbd163d` |
| 268.4 | 1 | 1 | 0.0 | 0 | `2bdf7dcb10974c658c33d6f934088d05` |
| 270.4 | 1 | 1 | 0.0 | 0 | `ec3df8f454df42729f0bbd6d4a5f2607` |
| 272.2 | 1 | 1 | 0.0 | 0 | `53f782357ee84ac1897bd645ae73b8d9` |
| 274.2 | 1 | 1 | 0.0 | 0 | `358503efd5954ba2bb5ce8fa8e7f8387` |
| 276.0 | 1 | 1 | 0.0 | 0 | `0ecfe711c03d47fca947fe041db7909e` |
| 278.0 | 1 | 1 | 0.0 | 0 | `7da6e10686894070ba943bd764c2f8fe` |
| 280.0 | 1 | 1 | 0.0 | 0 | `5ea423062a6d4387a34389d24a858f23` |
| 281.8 | 1 | 1 | 0.0 | 0 | `73a3f82862d74450b07325faa4632b79` |
| 283.8 | 1 | 1 | 0.0 | 0 | `a4bd5b0d4e1040deaf3f7ecfd394d9e6` |
| 285.8 | 1 | 1 | 0.0 | 0 | `5cc7b04833374f12a0dbeb73903b5685` |
| 287.8 | 1 | 1 | 0.0 | 0 | `3a8625fee37440d8a6c47668deb5ef3b` |
| 289.6 | 1 | 1 | 0.0 | 0 | `0e25d139a2464b39a9887185cf03f916` |
| 291.4 | 1 | 1 | 0.0 | 0 | `b8b87e8616654301917e1cad20e7eda0` |
| 292.8 | 1 | 1 | 0.0 | 0 | `aef8b29618af49cbbd9f80db522ea014` |
| 294.6 | 1 | 1 | 0.0 | 0 | `afec17fbd4bf48dbb8b58d0fbfe66c8d` |
| 296.6 | 1 | 1 | 0.0 | 0 | `ae8877a4776d471396671784aeba6fac` |
| 298.6 | 1 | 1 | 0.0 | 0 | `0b3c66f1522d4085a4f20df330c33f34` |
| 300.0 | 1 | 1 | 0.0 | 0 | `701a103038be4005b63eb1f2d3dee494` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 613 | 0.21504257575687222 / 0.45283004199154675 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 61 | 0 / 0 | 25 | 0 | 29.0 | 0 |
| 30.0–60.0 | 57 | 0 / 0 | 128 | 3 | 30.0 | 0 |
| 60.0–90.0 | 56 | 0 / 0 | 138 | 2 | 29.0 | 0 |
| 90.0–120.0 | 61 | 0 / 0 | 51 | 2 | 31.0 | 0 |
| 120.0–150.0 | 64 | 0 / 0 | 110 | 0 | 29.0 | 0 |
| 150.0–180.0 | 62 | 0 / 0 | 64 | 1 | 31.0 | 0 |
| 180.0–210.0 | 62 | 0 / 0 | 52 | 1 | 31.0 | 0 |
| 210.0–240.0 | 62 | 0 / 0 | 18 | 0 | 29.0 | 0 |
| 240.0–270.0 | 66 | 0 / 0 | 89 | 0 | 29.0 | 0 |
| 270.0–300.0 | 62 | 0 / 0 | 17 | 0 | 31.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–332.16766397998435 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `888da3cee241412caff08c230af8dea8` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `ba1aa23c914d4c8594affca1b4d094f6` |
| 3.8 | 4 | 4 | 0.006666666666666667 | 2 | `915ffb2a07d645a1a1f0baf05e64e815` |
| 5.2 | 5 | 5 | 0.008333333333333333 | 1 | `f161640535774f75b78474d13778992f` |
| 7.2 | 7 | 7 | 0.011666666666666667 | 2 | `4da7c87a66e74f028cb08b04b29e4972` |
| 9.2 | 9 | 9 | 0.015 | 2 | `1178c0d16e184583b1baf4446f97d8c5` |
| 11.0 | 11 | 11 | 0.018333333333333333 | 2 | `6e433395112f4f068d2c2eaef64c9d5e` |
| 12.6 | 12 | 12 | 0.02 | 1 | `e39199630e9c45b1a75f3962170d1259` |
| 14.6 | 14 | 14 | 0.023333333333333334 | 2 | `edd2eb0da37d4484aad401527b44c976` |
| 16.6 | 16 | 16 | 0.02666666666666667 | 2 | `ecbb164f9ca64a81b2693d9824e9d2f3` |
| 18.2 | 18 | 18 | 0.03 | 2 | `af5bc4c2f48d401b9b231d33b914650e` |
| 20.0 | 20 | 20 | 0.03333333333333333 | 2 | `69f6d80ed86748009059439d231ef16e` |
| 22.0 | 22 | 22 | 0.03666666666666667 | 2 | `e60510dcd1904a59b676794d044db799` |
| 24.0 | 24 | 24 | 0.04 | 2 | `367e82a7d0e447d4862fab86efcf444f` |
| 25.4 | 25 | 25 | 0.041666666666666664 | 1 | `a79e966516084d7880ebc213ef635e78` |
| 27.4 | 27 | 27 | 0.045 | 2 | `b60e2dcfe576420392de5937c935cceb` |
| 29.2 | 29 | 29 | 0.04833333333333333 | 2 | `af3d7dbaaaac469db89688b5940972c0` |
| 30.8 | 31 | 31 | 0.051666666666666666 | 2 | `e48fe8baf3614d2abbaa039b77b1f034` |
| 32.4 | 32 | 32 | 0.05333333333333334 | 1 | `c67130f51feb416f88ca85dec464c2a2` |
| 34.4 | 34 | 34 | 0.056666666666666664 | 2 | `dcf4e3c5e1df4b108d38164d93c56b74` |
| 36.2 | 36 | 36 | 0.06 | 2 | `b8cfc94e8dde4d108c81a6c5031c445e` |
| 38.0 | 38 | 38 | 0.06333333333333334 | 2 | `aa306647eead4a57aa200c04d8daf47d` |
| 39.6 | 39 | 39 | 0.065 | 1 | `de1757291de94b90b565771fb32ec8d1` |
| 41.2 | 41 | 41 | 0.06833333333333333 | 2 | `0a1a21b00fa44146abacd6c39f87aab2` |
| 43.0 | 43 | 43 | 0.07166666666666667 | 2 | `5aadd281de2344ad9cca4391dc8903a0` |
| 45.0 | 45 | 45 | 0.075 | 2 | `69d5e9d28e4942e39b326767f70f31bc` |
| 46.2 | 46 | 46 | 0.07666666666666666 | 1 | `f3729fc6461241749bfde29f286968a4` |
| 48.0 | 48 | 48 | 0.08 | 2 | `6ea5974d70fe4d24be9ed6c2a7b92ef8` |
| 49.6 | 49 | 49 | 0.08166666666666667 | 1 | `3e751b6502344832aa5b57d28d40b032` |
| 51.2 | 51 | 51 | 0.085 | 2 | `bfb1356dcf814aafbd5b4d97c2a9a387` |
| 52.6 | 52 | 52 | 0.08666666666666667 | 1 | `034d6e6757c04eb287662dc61a326170` |
| 54.0 | 54 | 54 | 0.09 | 2 | `79faca73a214418e82a0a196305fded6` |
| 56.0 | 56 | 56 | 0.09333333333333334 | 2 | `3dc9af9fe26d46e193a5ccbc371146d3` |
| 58.0 | 58 | 58 | 0.09666666666666666 | 2 | `d71038f8d8f14f3faceb28199c6c1908` |
| 59.4 | 59 | 59 | 0.09833333333333333 | 1 | `c28416001e8144768bc915a15d5a0c20` |
| 61.2 | 61 | 61 | 0.10166666666666667 | 2 | `80abc2cc84ea4facb04f93e1701616bd` |
| 62.6 | 62 | 62 | 0.10333333333333333 | 1 | `15870c1ae2b246c19e6e90a6f2ce8945` |
| 64.2 | 64 | 64 | 0.10666666666666667 | 2 | `3548bcde25544bb88d708a2692ea6b30` |
| 66.0 | 66 | 66 | 0.11 | 2 | `f8bdbfd6a96742d3bd626af10ffe5d4a` |
| 67.8 | 68 | 68 | 0.11333333333333333 | 2 | `c3e285e367d44b7895391e96c64ffb7d` |
| 69.2 | 69 | 69 | 0.115 | 1 | `a518bd36798446429c7c96ebb530d268` |
| 71.0 | 71 | 71 | 0.11833333333333333 | 2 | `6d09f7d869264003a074e6741d3e88e0` |
| 72.8 | 73 | 73 | 0.12166666666666667 | 2 | `e28dce5909f141cca204f8ffe5377926` |
| 74.8 | 74 | 74 | 0.12333333333333334 | 1 | `721d4e1b1d354c7393e6a3e613511440` |
| 76.2 | 76 | 76 | 0.12666666666666668 | 2 | `1018fbbf3561480f8249c9ca81c66da8` |
| 77.8 | 78 | 78 | 0.13 | 2 | `6424063f319340f7a46db791ed3abfd8` |
| 79.8 | 80 | 80 | 0.13333333333333333 | 2 | `f57283252a1e451fa8e0b2c73ffb561c` |
| 81.6 | 81 | 81 | 0.135 | 1 | `0158f604b9744ba89fdf7e82be75acf0` |
| 83.2 | 83 | 83 | 0.13833333333333334 | 2 | `827fa72c3fbf4b6dae2b609b1948cedc` |
| 85.0 | 85 | 85 | 0.14166666666666666 | 2 | `a26f10f324e6452e8bbdf1479c30eca0` |
| 86.6 | 86 | 86 | 0.14333333333333334 | 1 | `35f1be70d67e4f4697273fe98a8eb8a7` |
| 88.4 | 88 | 88 | 0.14666666666666667 | 2 | `8bd64ee1982f48dfaac7b02977c77c11` |
| 90.4 | 90 | 90 | 0.15 | 2 | `6936c55a23a24b55a374283fc339e62c` |
| 92.2 | 92 | 92 | 0.15333333333333332 | 2 | `73b02370c539422e84dc5953b3a72baf` |
| 93.8 | 93 | 93 | 0.155 | 1 | `c218a94ef6fb4429b00704c5158bf580` |
| 95.6 | 95 | 95 | 0.15833333333333333 | 2 | `929d58b66feb41328e1484055068d2b9` |
| 97.6 | 97 | 97 | 0.16166666666666665 | 2 | `37563adb50ab476a939c478884adf9a9` |
| 99.4 | 99 | 99 | 0.165 | 2 | `9bdf986e2fda47b1bc37ddc65270e98e` |
| 100.6 | 100 | 100 | 0.16666666666666666 | 1 | `de7e884d5d39439ea23cd07435d83001` |
| 102.4 | 102 | 102 | 0.17 | 2 | `8daacbe9ff614ccbb244e5a5808cf78d` |
| 104.4 | 104 | 104 | 0.17333333333333334 | 2 | `4b44b697433d4a13a4a9c181f14e2542` |
| 106.4 | 106 | 106 | 0.17666666666666667 | 2 | `59cce3ca424c49c59d42368d75fdb2f9` |
| 108.0 | 108 | 108 | 0.18 | 2 | `1b2f01f75300484ab56ab8dfb4e8fce8` |
| 110.0 | 110 | 110 | 0.18333333333333332 | 2 | `6cf9c6424d084fff9c400d11c2ee78b6` |
| 111.8 | 111 | 111 | 0.185 | 1 | `45bc21bc4ee44deebba76bbd4103ee96` |
| 113.6 | 113 | 113 | 0.18833333333333332 | 2 | `57d82a3fa35b4d3288ab8809180a249e` |
| 115.2 | 115 | 115 | 0.19166666666666668 | 2 | `20396ed0829d48caa31d28fd97625703` |
| 117.2 | 117 | 117 | 0.195 | 2 | `898d0179951d4c6983ae896becc64e80` |
| 119.0 | 119 | 119 | 0.19833333333333333 | 2 | `89c2666000d5419e8d9dec16d3662561` |
| 120.6 | 120 | 120 | 0.2 | 1 | `71f656931c5b4ba4a9cd4798bf26d0a0` |
| 122.4 | 122 | 122 | 0.20333333333333334 | 2 | `4717f8374c5a4e2e9516601b88809cd5` |
| 124.2 | 124 | 124 | 0.20666666666666667 | 2 | `70749da9475046e093bcf7feebb5010f` |
| 126.0 | 126 | 126 | 0.21 | 2 | `6aa3b15f8ca6494fb7bf0adc575beec1` |
| 127.8 | 128 | 128 | 0.21333333333333335 | 2 | `da50465a160c4c01bc6777952e0d9819` |
| 129.8 | 130 | 130 | 0.21666666666666667 | 2 | `7433480f214a4838be0bdc301e67f154` |
| 131.8 | 131 | 131 | 0.21833333333333332 | 1 | `c9014428f5304028b31722c6769f19e6` |
| 133.4 | 133 | 133 | 0.22166666666666668 | 2 | `4ace5de2d0dd42bb870e87fc31e1d48d` |
| 135.4 | 135 | 135 | 0.225 | 2 | `2c26757e6ba346ef888a0a83574d710c` |
| 137.4 | 137 | 137 | 0.22833333333333333 | 2 | `b4de463020194e87a22d3fe902fac60b` |
| 139.0 | 139 | 139 | 0.23166666666666666 | 2 | `8569484aae364bd0a9a3a27c4469504d` |
| 141.0 | 141 | 141 | 0.235 | 2 | `a10870f7d55f42f79290cf2ca80770c6` |
| 142.8 | 143 | 143 | 0.23833333333333334 | 2 | `f55de51fe2294fb3ad0d9b18681aadf8` |
| 144.6 | 144 | 144 | 0.24 | 1 | `01c54595e5114ff4be6f7c80aa9b3d6c` |
| 146.6 | 146 | 146 | 0.24333333333333335 | 2 | `52bb911ea17d4c949c4fb1767b8a4088` |
| 148.6 | 148 | 148 | 0.24666666666666667 | 2 | `6074522e666a4b69a68b5097354c9f0f` |
| 150.2 | 150 | 150 | 0.25 | 2 | `16863db84fd74549baab055df566217b` |
| 152.0 | 152 | 152 | 0.25333333333333335 | 2 | `a32eebd2fe794e10b8c043b17e5a48e8` |
| 153.8 | 154 | 154 | 0.25666666666666665 | 2 | `7e6818d6641044518e403f80e97c787b` |
| 155.8 | 156 | 156 | 0.26 | 2 | `2a7b5f6d0a85417280ca36bc95a2e7e5` |
| 157.4 | 157 | 157 | 0.26166666666666666 | 1 | `9ae7d749cdc2491db73c512cbbdf9968` |
| 159.4 | 159 | 159 | 0.265 | 2 | `0ae6cca9380343e0bac2bdcb8a66925c` |
| 161.4 | 161 | 161 | 0.2683333333333333 | 2 | `74c7b93d20d145b59660441f2d5646e7` |
| 163.2 | 163 | 163 | 0.27166666666666667 | 2 | `04b62d7ad5194936a8a7c9a2343b3469` |
| 164.8 | 165 | 165 | 0.275 | 2 | `c503d8742afc482ab4693a02034ef09b` |
| 166.6 | 166 | 166 | 0.27666666666666667 | 1 | `3ea65a3e0db24ec59470dbd41d84a258` |
| 168.6 | 168 | 168 | 0.28 | 2 | `cbe08c27955b408fb9c8154542d73551` |
| 170.2 | 170 | 170 | 0.2833333333333333 | 2 | `1fa82e2650d64908b719ff4b4dd712de` |
| 171.8 | 172 | 172 | 0.2866666666666667 | 2 | `894a3db16c404f94afc023870f8d0997` |
| 173.6 | 173 | 173 | 0.28833333333333333 | 1 | `176a21b404ca402ca48f08568e0f8e07` |
| 175.6 | 175 | 175 | 0.2916666666666667 | 2 | `6e50d5f2f3b7434aa1828418c56b0daa` |
| 177.2 | 177 | 177 | 0.295 | 2 | `45c37e09425f4b96ab28158654c6116a` |
| 179.0 | 179 | 179 | 0.29833333333333334 | 2 | `46f18103a96e4d66a24514a5b8b0a9f9` |
| 180.8 | 181 | 181 | 0.3016666666666667 | 2 | `ed4acf56672d4b0885f0234d9a87969b` |
| 182.4 | 182 | 182 | 0.30333333333333334 | 1 | `f3d6d65a49954c1aae10a309afefea0b` |
| 184.2 | 184 | 184 | 0.30666666666666664 | 2 | `1e5683de11724279b9cc042a2a89c653` |
| 185.8 | 186 | 186 | 0.31 | 2 | `be3f6a214e9347149b8ae573e71fbba9` |
| 187.8 | 188 | 188 | 0.31333333333333335 | 2 | `757b87ab0d6d494f960b0e11dc2d78fc` |
| 189.6 | 189 | 189 | 0.315 | 1 | `a0235a3b030242d69092aa8f41b66646` |
| 191.2 | 191 | 191 | 0.31833333333333336 | 2 | `91f1e8dd344d44da92f09d30d1d42710` |
| 193.0 | 193 | 193 | 0.32166666666666666 | 2 | `eb33351a772d40e9999417b1f1449007` |
| 194.8 | 195 | 195 | 0.325 | 2 | `db0e99f6a51c45ddb3a1a7c570c3c674` |
| 196.8 | 196 | 196 | 0.32666666666666666 | 1 | `b6f2649c159141cfb849a0941c33a2ce` |
| 198.4 | 198 | 198 | 0.33 | 2 | `e64186b42c4a4cf2b49d474e75e61ae3` |
| 200.4 | 200 | 200 | 0.3333333333333333 | 2 | `524f224f85284bed8456887bad281a69` |
| 202.4 | 202 | 202 | 0.33666666666666667 | 2 | `d1c0d81e3efe4511be2b8cbd3ea34f27` |
| 204.0 | 204 | 204 | 0.34 | 2 | `90dd6f195ec246aeaaa3dd2f6e307bae` |
| 206.0 | 206 | 206 | 0.3433333333333333 | 2 | `7b586275eba4437a8ac9d16de4b22fa5` |
| 208.0 | 208 | 208 | 0.3466666666666667 | 2 | `374679efa9094be68da92ac9294e84f9` |
| 209.8 | 210 | 210 | 0.35 | 2 | `dd2740e97cb749f1b412aadaefcf5fe3` |
| 211.6 | 211 | 211 | 0.3516666666666667 | 1 | `6c3590d8f0294a308c85620b6d60681e` |
| 213.6 | 213 | 213 | 0.355 | 2 | `053b9c4e3fc644dc839a65f82ae62aa2` |
| 215.6 | 215 | 215 | 0.35833333333333334 | 2 | `1bb496690b5341ea8c0a1b7174d47542` |
| 217.0 | 217 | 217 | 0.3616666666666667 | 2 | `11f3d453a66541a797c6ff74ba247a7b` |
| 219.0 | 219 | 219 | 0.365 | 2 | `bea9fb4b5ddb4640be9a074ce075c1ab` |
| 221.0 | 221 | 221 | 0.36833333333333335 | 2 | `ba2bd963aef94516afdc31bb66008316` |
| 222.8 | 223 | 223 | 0.37166666666666665 | 2 | `17da0ae6da234d6c93cf63062de7833d` |
| 224.8 | 224 | 224 | 0.37333333333333335 | 1 | `60a48b70bab34077b3ba645133ebadda` |
| 226.6 | 226 | 226 | 0.37666666666666665 | 2 | `817f263c5cc44ec2a93617df44f53d95` |
| 228.4 | 228 | 228 | 0.38 | 2 | `a8150f5a81454ebeb65615381025f199` |
| 230.2 | 230 | 230 | 0.38333333333333336 | 2 | `59595785701840d385d9b7379088beb0` |
| 232.2 | 232 | 232 | 0.38666666666666666 | 2 | `7441e716db3d47f3a0e011861a2c975b` |
| 233.2 | 233 | 233 | 0.3883333333333333 | 1 | `8c8a5bb962b349cb815557c5b0e53f3a` |
| 235.0 | 235 | 235 | 0.39166666666666666 | 2 | `a4c50b58954341a1a1389685c109ffa2` |
| 237.0 | 237 | 237 | 0.395 | 2 | `4288270b1289426da052bbe281d05f33` |
| 239.0 | 239 | 239 | 0.3983333333333333 | 2 | `9d31e35b16034c49b69af0ce0d9a8966` |
| 240.4 | 240 | 240 | 0.4 | 1 | `acad99ffd28445c9bdeccf09246f18ba` |
| 242.4 | 242 | 242 | 0.4033333333333333 | 2 | `5e1ed13940fd4912be934520b95e461a` |
| 244.4 | 244 | 244 | 0.4066666666666667 | 2 | `e7bbdc2449c445538e791dd1713e1b89` |
| 246.2 | 246 | 246 | 0.41 | 2 | `d7ca74e3f995478ca3f28f8c4423e1d5` |
| 247.8 | 248 | 248 | 0.41333333333333333 | 2 | `f97cd255b19b4d9c89466c99daac9877` |
| 249.8 | 250 | 250 | 0.4166666666666667 | 2 | `dd3cff2c2b0243c6823630ce6641e4da` |
| 251.6 | 251 | 251 | 0.41833333333333333 | 1 | `a04471ea6c8c432e8cd5a0c29d72a262` |
| 253.4 | 253 | 253 | 0.4216666666666667 | 2 | `9f00239d19d140ae9100f326b5462f62` |
| 255.4 | 255 | 255 | 0.425 | 2 | `fa33ad76ef8d434fb28f070b7b1d2a20` |
| 257.4 | 257 | 257 | 0.42833333333333334 | 2 | `e88e68bf47894953940a8f66579bd428` |
| 259.2 | 259 | 259 | 0.43166666666666664 | 2 | `b4a71764d9b04470828d6ef5f7c0eb03` |
| 260.8 | 261 | 261 | 0.435 | 2 | `9b7f234a2f2a4c1c859aabd2ff7d82c0` |
| 262.8 | 263 | 263 | 0.43833333333333335 | 2 | `33cc091cedb9449ca32a714b2ed77516` |
| 264.8 | 265 | 265 | 0.44166666666666665 | 2 | `3117aca005a942a1a2ef8d74e7a97d36` |
| 266.6 | 266 | 266 | 0.44333333333333336 | 1 | `7e52f68ae3f7496f93bdc36641fa4e5b` |
| 268.4 | 268 | 268 | 0.44666666666666666 | 2 | `c4d94bcca6954e53ab54238f4a9f60fa` |
| 270.4 | 270 | 270 | 0.45 | 2 | `b2aabb6683f64c7a8255fcfe83f380e5` |
| 272.0 | 272 | 272 | 0.4533333333333333 | 2 | `710ed8218b524f619d885d5a12ba2c1a` |
| 273.4 | 273 | 273 | 0.455 | 1 | `2a99cba7a90a4d0b84548a230355ddbe` |
| 275.2 | 275 | 275 | 0.4583333333333333 | 2 | `89db6ba5202747a9a47709bc63937855` |
| 277.2 | 277 | 277 | 0.46166666666666667 | 2 | `898b29e0143d4d0383d7de327e428c82` |
| 278.8 | 279 | 279 | 0.465 | 2 | `f6e1671f3a004ea2bf0edfa9d98f1b50` |
| 280.4 | 280 | 280 | 0.4666666666666667 | 1 | `5e6bf196b75f432aa97daa4d99b697d9` |
| 282.4 | 282 | 282 | 0.47 | 2 | `e0ae206fcda04489b7e2ba58973044d4` |
| 284.4 | 284 | 284 | 0.47333333333333333 | 2 | `44c33c868776481eb6e8ea06c59768ad` |
| 286.2 | 286 | 286 | 0.4766666666666667 | 2 | `7bcc8887ead14158a41ed26bf39bdddc` |
| 288.2 | 288 | 288 | 0.48 | 2 | `d3c32d875f2c4f7b874a887e45e86da0` |
| 290.2 | 290 | 290 | 0.48333333333333334 | 2 | `7ab70318e22147bb846baf25c480b80d` |
| 292.2 | 292 | 292 | 0.4866666666666667 | 2 | `82a6afdc536448e6a7a5bc7dc08696be` |
| 293.6 | 293 | 293 | 0.48833333333333334 | 1 | `a6a64267427849b4b1ed6b54de3b2bc2` |
| 295.6 | 295 | 295 | 0.49166666666666664 | 2 | `aed13c89601247889007c4060b39d53a` |
| 297.4 | 297 | 297 | 0.495 | 2 | `35eafce98bfa4c92bfa55acc723ec1ce` |
| 299.2 | 299 | 299 | 0.49833333333333335 | 2 | `f4a221743ad94603a039cdbfbbc7f967` |
| 300.0 | 299 | 299 | 0.49833333333333335 | 0 | `c82cd1c383534b99a23bbeac5f638c5b` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1061 | 0.1165249263605774 / 0.13553121499717236 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/0 | N/A | none |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 119 | 0 / 0 | 81 | 0 | 34.0 | 0 |
| 30.0–60.0 | 114 | 0 / 0 | 70 | 0 | 1.0 | 0 |
| 60.0–90.0 | 100 | 0 / 0 | 127 | 0 | 14.0 | 0 |
| 90.0–120.0 | 115 | 0 / 0 | 1135 | 6 | 3.0 | 0 |
| 120.0–150.0 | 105 | 0 / 0 | 1915 | 18 | 0.0 | 0 |
| 150.0–180.0 | 89 | 0 / 0 | 2081 | 22 | 0.0 | 0 |
| 180.0–210.0 | 106 | 0 / 0 | 2235 | 16 | 0.0 | 0 |
| 210.0–240.0 | 106 | 0 / 0 | 1697 | 10 | -19.0 | 0 |
| 240.0–270.0 | 106 | 0 / 0 | 1752 | 14 | -26.0 | 0 |
| 270.0–300.0 | 101 | 0 / 0 | 3412 | 27 | 0.0 | 0 |
| 300.0–300.34066495500156 | 0 | 0 / 0 | 0 | 0 | -45.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `19d2c02f519c460aaa5ff60326c254dc` |
| 1.4 | 0 | 0 | 0.0 | 0 | `78f548fd77354e3d817c52c1a1f06e1c` |
| 2.4 | 0 | 0 | 0.0 | 0 | `26d0791e396342fe8d06085093dbd0f6` |
| 3.6 | 0 | 0 | 0.0 | 0 | `39c29f15793e41b3bcbacf1350c2dd02` |
| 4.6 | 0 | 0 | 0.0 | 0 | `e0d26a4b96104e098d8fb638c813987f` |
| 5.6 | 0 | 0 | 0.0 | 0 | `edee514b9e544880a50afe16aaababea` |
| 6.8 | 0 | 0 | 0.0 | 0 | `26ca06f7c9dc46cbb6b4e2b8fcb666b1` |
| 7.8 | 0 | 0 | 0.0 | 0 | `bdd610e89eee47a3bd838a20deb27357` |
| 8.8 | 0 | 0 | 0.0 | 0 | `9804619dfca7446790325922ac773b23` |
| 10.0 | 0 | 0 | 0.0 | 0 | `c4105e20b21947f2bd841391b08b74a8` |
| 11.0 | 5 | 5 | 0.006402048655569782 | 5 | `d8e8ade9ee78400c8afe1ea2f18bc625` |
| 12.0 | 11 | 11 | 0.014084507042253521 | 6 | `cfeb0fb48a0740e4997bc0ac6e85782a` |
| 13.0 | 18 | 18 | 0.023047375160051217 | 7 | `ff6e61ed6c3647edb0b8fa7c93411828` |
| 14.2 | 24 | 24 | 0.030729833546734954 | 6 | `a7f61f21daed451daa594e426042a6b0` |
| 15.2 | 30 | 30 | 0.03841229193341869 | 6 | `5b559c02aca44a89991dc967590c60cf` |
| 16.2 | 36 | 36 | 0.046094750320102434 | 6 | `608d19efb5214cdcb499d7ce7210854d` |
| 17.4 | 43 | 43 | 0.05505761843790013 | 7 | `462eed4c7ab24ccea2091dff9cfa1ad2` |
| 18.4 | 46 | 46 | 0.058898847631242 | 3 | `a3c8293a09244cbbb40806b37fe46b22` |
| 19.4 | 46 | 46 | 0.058898847631242 | 0 | `d4d49147c76e4f098e59323b4b46ac93` |
| 20.6 | 46 | 46 | 0.058898847631242 | 0 | `9c18135eef894c8ebb6cae9ecf8852ad` |
| 21.6 | 46 | 46 | 0.058898847631242 | 0 | `48dbf86abaf448dfa0600953bdbdadf5` |
| 22.6 | 46 | 46 | 0.058898847631242 | 0 | `9fbf144abacf4cf0aa77248195a1c6be` |
| 23.6 | 46 | 46 | 0.058898847631242 | 0 | `3e364ed3118f4ae7bd9e5c06628fe5f6` |
| 24.8 | 3 | 46 | 0.058898847631242 | -43 | `5a831706128744c782d71dd94cdc038d` |
| 25.8 | 9 | 46 | 0.058898847631242 | 6 | `b8cda95e01034ac48819ca07e90d4a5a` |
| 26.8 | 15 | 46 | 0.058898847631242 | 6 | `277634b31f30417c8e85b353975e13be` |
| 28.0 | 22 | 46 | 0.058898847631242 | 7 | `e00d63333e4a42b780d8bb05943d9d5b` |
| 29.0 | 28 | 46 | 0.058898847631242 | 6 | `c8d814f60cc045f4a315f0824d1418f2` |
| 30.0 | 34 | 46 | 0.058898847631242 | 6 | `eb853115828e492fa75752e92ea648b4` |
| 31.2 | 41 | 46 | 0.058898847631242 | 7 | `7074b1e73d8b407bbc3fcbc5e8a225ef` |
| 32.2 | 46 | 46 | 0.058898847631242 | 5 | `c921343f93a444fa8fdea9f0e33ea1a5` |
| 33.2 | 46 | 46 | 0.058898847631242 | 0 | `c7ef0a5fc5a04d8ea729e6dd4c6fb641` |
| 34.4 | 46 | 46 | 0.058898847631242 | 0 | `4cecb951a0424d91b737276e81a5ea71` |
| 35.4 | 46 | 46 | 0.058898847631242 | 0 | `72e6e6739dd944f6b76e3238fd93ddd4` |
| 36.4 | 46 | 46 | 0.058898847631242 | 0 | `a68621ce6a12493b99e0178a1263726f` |
| 37.4 | 46 | 46 | 0.058898847631242 | 0 | `cee294d98ab74a3c876388378487b55f` |
| 38.6 | 46 | 46 | 0.058898847631242 | 0 | `82d642149fa64494b07513755c804e7e` |
| 39.6 | 46 | 46 | 0.058898847631242 | 0 | `8885d044b9de4834bfe657689c4c7449` |
| 40.6 | 46 | 46 | 0.058898847631242 | 0 | `07e1d6e4d98c46d189e5243473866307` |
| 41.8 | 3 | 46 | 0.058898847631242 | -43 | `9ac3b30ff87f4f948b3c5c6e8c00002a` |
| 43.2 | 10 | 46 | 0.058898847631242 | 7 | `914e1a9fe4614784b17fd34080f3434a` |
| 44.2 | 16 | 46 | 0.058898847631242 | 6 | `6cc24dd5e16d4230bf1531e443f5a7ab` |
| 45.2 | 22 | 46 | 0.058898847631242 | 6 | `15f6c7dadc9146e9979ff4afa8f65102` |
| 46.4 | 29 | 46 | 0.058898847631242 | 7 | `82e25d477e4a4cc8af98d980acec1a31` |
| 47.4 | 35 | 46 | 0.058898847631242 | 6 | `943e346ed7af45ee8acf73a279a6fcea` |
| 48.4 | 41 | 46 | 0.058898847631242 | 6 | `59dcc23cf0a44208b0b2bdb65f98d41f` |
| 49.4 | 49 | 49 | 0.06274007682458387 | 8 | `ef2b5be312f345a0bcc4ce1550575e8c` |
| 50.6 | 55 | 55 | 0.07042253521126761 | 6 | `0fd9f86b3bf74acf871d8c35f0e13d5f` |
| 51.6 | 58 | 58 | 0.07426376440460948 | 3 | `e94087474b824b49b4dc596196fa974a` |
| 52.6 | 58 | 58 | 0.07426376440460948 | 0 | `8322950a629a40b9bb7f278fc1454b9d` |
| 53.8 | 58 | 58 | 0.07426376440460948 | 0 | `075ec47dec0f406481ed03654b563fe9` |
| 54.8 | 3 | 58 | 0.07426376440460948 | -55 | `0d9c4743bd49432b8314006b1ee9f085` |
| 55.8 | 9 | 58 | 0.07426376440460948 | 6 | `99a23309b3ed444b87f059a455987c68` |
| 56.8 | 15 | 58 | 0.07426376440460948 | 6 | `046e67a1fb6340b0b40795b963769008` |
| 58.0 | 23 | 58 | 0.07426376440460948 | 8 | `5e8a358f75374b7aaf6c722eaa2b204d` |
| 59.2 | 29 | 58 | 0.07426376440460948 | 6 | `d2fd0286d0b341d790391aff74f09566` |
| 60.2 | 35 | 58 | 0.07426376440460948 | 6 | `e66d5819cbe1456f839a918bbf62477c` |
| 61.4 | 43 | 58 | 0.07426376440460948 | 8 | `d78cd213b2e04726a489a4d4ed91fbae` |
| 62.4 | 43 | 58 | 0.07426376440460948 | 0 | `9f7dbac791ef494bb03ae8c5d1d73b3e` |
| 63.4 | 43 | 58 | 0.07426376440460948 | 0 | `ecf5c24204464d369ded8b12e740c958` |
| 64.4 | 43 | 58 | 0.07426376440460948 | 0 | `9db40ca44cef474d910ba4a69554be71` |
| 65.6 | 43 | 58 | 0.07426376440460948 | 0 | `17ff5764edd0423684c1b4f982096e07` |
| 66.6 | 43 | 58 | 0.07426376440460948 | 0 | `f4e42a429b7644f58cb8c7e6fd840c3a` |
| 67.6 | 43 | 58 | 0.07426376440460948 | 0 | `466fd746acd44770a0cd0ae4ff4d0625` |
| 68.6 | 43 | 58 | 0.07426376440460948 | 0 | `84b1c0cf950e45d5aab21f1f300353fd` |
| 69.8 | 43 | 58 | 0.07426376440460948 | 0 | `96a1654f3fac4508ae71bcce4ef27345` |
| 70.8 | 43 | 58 | 0.07426376440460948 | 0 | `fccca50453444bed998ee9640e8c7ede` |
| 72.0 | 43 | 58 | 0.07426376440460948 | 0 | `7dc8d2de59b34f9ea14fcf8489158c92` |
| 73.4 | 43 | 58 | 0.07426376440460948 | 0 | `e664200eeead4a3eae1290e364464a17` |
| 74.4 | 43 | 58 | 0.07426376440460948 | 0 | `d3bdd2dfe4d44fa8ae93812883488d7d` |
| 75.4 | 43 | 58 | 0.07426376440460948 | 0 | `cea03d9fcd5540b283b88bb0bece7f95` |
| 77.0 | 43 | 58 | 0.07426376440460948 | 0 | `5eaf31037c7f4ae1b53958d0cb437f86` |
| 78.4 | 43 | 58 | 0.07426376440460948 | 0 | `42d3e1abd54e427f9fe8d72a7d38e6e9` |
| 79.4 | 43 | 58 | 0.07426376440460948 | 0 | `96583feacad54327bc5ab6522252314c` |
| 80.6 | 43 | 58 | 0.07426376440460948 | 0 | `5dd75aa674ba46dd9fd3b36b3c96ee1f` |
| 81.6 | 43 | 58 | 0.07426376440460948 | 0 | `ba7cdb1da3584c48b48ac76f710e8459` |
| 82.6 | 43 | 58 | 0.07426376440460948 | 0 | `56ad45a1569e47018103af9b114ac732` |
| 83.6 | 43 | 58 | 0.07426376440460948 | 0 | `47e2689f7f6a47ec818c0346da141258` |
| 84.8 | 43 | 58 | 0.07426376440460948 | 0 | `3c34fa5429204624831c31d83c3c95ae` |
| 86.0 | 43 | 58 | 0.07426376440460948 | 0 | `e55aac1be11d4e41bfc9ee72d1d2fa64` |
| 87.2 | 43 | 58 | 0.07426376440460948 | 0 | `dc62a2885bef4b6680441364681bfe1a` |
| 88.4 | 43 | 58 | 0.07426376440460948 | 0 | `f3b929a0599e4cb0a6bca260267960aa` |
| 89.8 | 43 | 58 | 0.07426376440460948 | 0 | `593c928801e14ad7afd068bde824836c` |
| 90.8 | 43 | 58 | 0.07426376440460948 | 0 | `e144688da5be4552934187f54ba7f49e` |
| 92.0 | 43 | 58 | 0.07426376440460948 | 0 | `9fbdbf48c945494aa7db9d28436cd5f2` |
| 93.2 | 43 | 58 | 0.07426376440460948 | 0 | `fea88d834b3c42ebbee62318527882f5` |
| 94.2 | 43 | 58 | 0.07426376440460948 | 0 | `14fa7626a4a64fd591d829bd73a10d07` |
| 95.4 | 43 | 58 | 0.07426376440460948 | 0 | `ec5f4ad37a7849389505b2d041714707` |
| 96.6 | 3 | 58 | 0.07426376440460948 | -40 | `bddde2355f9a4dd9884000d199825238` |
| 97.8 | 10 | 58 | 0.07426376440460948 | 7 | `331a9325c2ac4f07817a2eb93ea97ae6` |
| 98.8 | 16 | 58 | 0.07426376440460948 | 6 | `b363296f982143f6a2e882fcb7f1e136` |
| 99.8 | 22 | 58 | 0.07426376440460948 | 6 | `f07ff7f3eefa44f6a57e3294a52e9eca` |
| 100.8 | 29 | 58 | 0.07426376440460948 | 7 | `97d810390762438ea51f5872591eaddf` |
| 102.0 | 35 | 58 | 0.07426376440460948 | 6 | `ef2dc817c02d409b89c5af5eaf620fea` |
| 103.0 | 41 | 58 | 0.07426376440460948 | 6 | `28f0b1a7abf54a638cdea39f1b00c29e` |
| 104.0 | 46 | 58 | 0.07426376440460948 | 5 | `b618f1f4ec044bcb95e4e12031637e03` |
| 105.2 | 46 | 58 | 0.07426376440460948 | 0 | `76544145dfa043078f56a3c4967303b9` |
| 106.2 | 46 | 58 | 0.07426376440460948 | 0 | `a467938dfa0f47d9aaa6e60895ecebf8` |
| 107.2 | 46 | 58 | 0.07426376440460948 | 0 | `571671a0348247e19bb4c53c74ede773` |
| 108.4 | 46 | 58 | 0.07426376440460948 | 0 | `df6aa35e82e34e62984ae94ba294e210` |
| 109.4 | 4 | 58 | 0.07426376440460948 | -42 | `f383495edb5a47649ad26aec58039263` |
| 110.4 | 10 | 58 | 0.07426376440460948 | 6 | `ce6943b8a6c24f10b7e62d401ad7454f` |
| 111.4 | 17 | 58 | 0.07426376440460948 | 7 | `b4d70e2685df498c9ae4ed2342965967` |
| 112.6 | 23 | 58 | 0.07426376440460948 | 6 | `cd19bb5a96234baab5bc63432e583107` |
| 113.6 | 29 | 58 | 0.07426376440460948 | 6 | `4b94f6220c0e4c04b9087d0af80054a0` |
| 114.6 | 35 | 58 | 0.07426376440460948 | 6 | `ea4ee31d5d84488dae514135e11f0bdc` |
| 115.8 | 44 | 58 | 0.07426376440460948 | 9 | `ea1401f8ab524f48b9ff2a8d62395031` |
| 117.0 | 46 | 58 | 0.07426376440460948 | 2 | `62335d2ddc6d4a45b0cdc660e8696579` |
| 118.0 | 46 | 58 | 0.07426376440460948 | 0 | `77ffa486ca464ad4adb60e18c9a34c43` |
| 119.2 | 46 | 58 | 0.07426376440460948 | 0 | `958cdd72222548cb810e6c11032038df` |
| 120.2 | 0 | 58 | 0.07426376440460948 | -46 | `c38695c7abbc4380ad25a48f99a32626` |
| 121.2 | 6 | 58 | 0.07426376440460948 | 6 | `8cb480490baf459cbb5d93904de74661` |
| 122.2 | 13 | 58 | 0.07426376440460948 | 7 | `ba609d282c4f45cab4e48da9c59a5fc0` |
| 123.4 | 19 | 58 | 0.07426376440460948 | 6 | `225265a98244455cb90f12f22363da11` |
| 124.4 | 25 | 58 | 0.07426376440460948 | 6 | `1a3b239b45ba4f6ea070e0e2d6f8ede9` |
| 125.4 | 31 | 58 | 0.07426376440460948 | 6 | `d15879d48bd842929c937eb6c85db9d7` |
| 126.6 | 38 | 58 | 0.07426376440460948 | 7 | `78e9b4c16ffe447cacd9134b5d0a5641` |
| 127.6 | 44 | 58 | 0.07426376440460948 | 6 | `9cd292b6dff5495090f8f9bdc5344ebd` |
| 128.6 | 46 | 58 | 0.07426376440460948 | 2 | `c41007c0e86c45419b9c89bde13dc4f0` |
| 129.6 | 3 | 58 | 0.07426376440460948 | -43 | `413044e40f6d4310b9526ccf726a2578` |
| 130.8 | 9 | 58 | 0.07426376440460948 | 6 | `367a77c1dedf46e2a9e031053377e682` |
| 131.8 | 15 | 58 | 0.07426376440460948 | 6 | `e4c35886bb80482d805b61d06623c5f8` |
| 132.8 | 21 | 58 | 0.07426376440460948 | 6 | `044e3217c16e4e57a8d9bb179681e577` |
| 134.0 | 28 | 58 | 0.07426376440460948 | 7 | `054a82107ce3425b811fe8b21533ad44` |
| 135.0 | 34 | 58 | 0.07426376440460948 | 6 | `cfd6b70c7bd24ee69971af88ef3305b9` |
| 136.0 | 40 | 58 | 0.07426376440460948 | 6 | `fbf20cc57f0042abb8f4965edc20bece` |
| 137.2 | 46 | 58 | 0.07426376440460948 | 6 | `cce16c9f8f604c5a99eb2d21f57f5a46` |
| 138.4 | 46 | 58 | 0.07426376440460948 | 0 | `7b6b7c3b1b4448548df9994927453f30` |
| 139.4 | 5 | 58 | 0.07426376440460948 | -41 | `493e63a5cfb44376ab29ffd690887cc5` |
| 140.4 | 11 | 58 | 0.07426376440460948 | 6 | `206703d60f894c9a8cf42a99aa72e43e` |
| 141.8 | 20 | 58 | 0.07426376440460948 | 9 | `035a01e1acfe44bfa80282dfdc3df007` |
| 143.0 | 27 | 58 | 0.07426376440460948 | 7 | `3bf66a5b8a054885ba310c882b76a62b` |
| 144.0 | 33 | 58 | 0.07426376440460948 | 6 | `3b277fbfa6e742e488ba424ed26960b2` |
| 145.0 | 39 | 58 | 0.07426376440460948 | 6 | `53da6a5e770d4a3fb65b0a12e6ef24c3` |
| 146.2 | 46 | 58 | 0.07426376440460948 | 7 | `ef4b4db03e5c4fbcb295e4a10d038e2b` |
| 147.2 | 46 | 58 | 0.07426376440460948 | 0 | `c477079c3e42465fbed0bd134ac9be3b` |
| 148.4 | 46 | 58 | 0.07426376440460948 | 0 | `534a37ffdb434a5cb4d198c5522a22b8` |
| 149.4 | 46 | 58 | 0.07426376440460948 | 0 | `0897d9ca1d94492da8ce8f2cff668787` |
| 150.4 | 46 | 58 | 0.07426376440460948 | 0 | `eed5cd9307f94d97a473cf6555e6311b` |
| 151.4 | 4 | 58 | 0.07426376440460948 | -42 | `2147d5ac8ec7491fb1b4048e224854ea` |
| 152.6 | 11 | 58 | 0.07426376440460948 | 7 | `8e5f1bddac834e2fb670bdd63c4b1756` |
| 153.6 | 18 | 58 | 0.07426376440460948 | 7 | `d3d2ae146595412d87960e3ee5437a60` |
| 154.8 | 24 | 58 | 0.07426376440460948 | 6 | `cb80576c7f2d499eb6c8b23c25d3230a` |
| 155.8 | 30 | 58 | 0.07426376440460948 | 6 | `7782e8c30f2145cba30cc1ebf2033860` |
| 156.8 | 36 | 58 | 0.07426376440460948 | 6 | `13030edfe5a54eabba99d54e5843873d` |
| 157.8 | 43 | 58 | 0.07426376440460948 | 7 | `91e77fbb7e7b40238fe3fbfe500edc90` |
| 159.0 | 46 | 58 | 0.07426376440460948 | 3 | `72dbd9108832444b9fff3f7fca5e2e57` |
| 160.2 | 3 | 58 | 0.07426376440460948 | -43 | `5cb412c34ccd454eaaf2faf159031401` |
| 161.2 | 9 | 58 | 0.07426376440460948 | 6 | `37f6a4fdb4254b01b75fc7881170d608` |
| 162.4 | 17 | 58 | 0.07426376440460948 | 8 | `76d9d774cfc84d3cb55112d71fa6975a` |
| 163.6 | 24 | 58 | 0.07426376440460948 | 7 | `da7c2b482bf64f0b921a4779892b2bdb` |
| 164.6 | 30 | 58 | 0.07426376440460948 | 6 | `a9aaed68fa6b4eccbd725be1cb49e0f4` |
| 165.6 | 37 | 58 | 0.07426376440460948 | 7 | `f0ee8c02c79740e58809c4f74599b4ae` |
| 166.8 | 43 | 58 | 0.07426376440460948 | 6 | `bb548786fc4b4847b8ed6cf130b732a8` |
| 167.8 | 46 | 58 | 0.07426376440460948 | 3 | `987acb6f586c486c99bf075a8026525b` |
| 168.8 | 46 | 58 | 0.07426376440460948 | 0 | `8160658314c5434798ed0a5f3d54c05e` |
| 170.0 | 46 | 58 | 0.07426376440460948 | 0 | `dd06aa2e2ea741bd8ef8e9dd7249f1f6` |
| 171.0 | 3 | 58 | 0.07426376440460948 | -43 | `ae8b93b217dd4bcb96628d06d67af446` |
| 172.0 | 9 | 58 | 0.07426376440460948 | 6 | `bf7b2118c07f4bbc8160244797874b2b` |
| 173.0 | 15 | 58 | 0.07426376440460948 | 6 | `b7ecf0f4674640d2853a89f055a39178` |
| 174.2 | 22 | 58 | 0.07426376440460948 | 7 | `c370191d9e954cc0b686bd1047e65ca3` |
| 175.8 | 33 | 58 | 0.07426376440460948 | 11 | `87fc2c0bd55f4468b3103f798a6771d9` |
| 177.2 | 40 | 58 | 0.07426376440460948 | 7 | `2699b8934b104f49829d11457ffb9e1c` |
| 178.6 | 46 | 58 | 0.07426376440460948 | 6 | `25449325e9d74daf9a8a82a5d48280b1` |
| 179.8 | 46 | 58 | 0.07426376440460948 | 0 | `b8382423d2bb496fbbde63755898e565` |
| 180.8 | 4 | 58 | 0.07426376440460948 | -42 | `cfd4cb46db6e4c73800a225646fdcd9a` |
| 181.8 | 10 | 58 | 0.07426376440460948 | 6 | `48261d195b3f4509868cebf3b4c623c1` |
| 182.8 | 17 | 58 | 0.07426376440460948 | 7 | `2db2b4075c7749a68c9707311724c2e9` |
| 184.0 | 23 | 58 | 0.07426376440460948 | 6 | `0b924ab1cca345429c4b9c49ba27e48b` |
| 185.0 | 29 | 58 | 0.07426376440460948 | 6 | `305c43038fb14364a375380d4663ac1b` |
| 186.0 | 35 | 58 | 0.07426376440460948 | 6 | `2c656bb467494922b6d31fbcbed421c3` |
| 187.0 | 41 | 58 | 0.07426376440460948 | 6 | `0c60c53640504250a143b440463e95ef` |
| 188.2 | 46 | 58 | 0.07426376440460948 | 5 | `4994fe372ead435db734daa5babd11f4` |
| 189.4 | 46 | 58 | 0.07426376440460948 | 0 | `e88ea59db63e44ea8ce0a8076b26d0c4` |
| 190.6 | 46 | 58 | 0.07426376440460948 | 0 | `91f06918fc614590861ab6163efe7930` |
| 192.0 | 46 | 58 | 0.07426376440460948 | 0 | `509dc2d7b2d44ee19b933b1cc201a639` |
| 193.0 | 3 | 58 | 0.07426376440460948 | -43 | `42b0084d8499412ea0e6868bbf58a5b3` |
| 194.2 | 9 | 58 | 0.07426376440460948 | 6 | `a2760695ce934c528cf13a1ac7d34ecc` |
| 195.2 | 15 | 58 | 0.07426376440460948 | 6 | `a1c8a6e855474fe2b41285bb2785524f` |
| 196.2 | 21 | 58 | 0.07426376440460948 | 6 | `aa9bffaf36e6436498e887d01d3a3be3` |
| 197.4 | 30 | 58 | 0.07426376440460948 | 9 | `ce6bc83b9e204c9ea2242b097b99115d` |
| 198.6 | 36 | 58 | 0.07426376440460948 | 6 | `f924664dd00d487cbd50900348bdb614` |
| 199.6 | 42 | 58 | 0.07426376440460948 | 6 | `dc37823e8e7d4320b016563e9a8aa9a5` |
| 200.8 | 46 | 58 | 0.07426376440460948 | 4 | `2393aa4dddb24bfcab1da8d1eb48eae5` |
| 201.8 | 1 | 58 | 0.07426376440460948 | -45 | `aa4b9f02a38f4e93b22f82afbeea243f` |
| 202.8 | 7 | 58 | 0.07426376440460948 | 6 | `fb21bb3e07d840efbcbb5a71e6a96441` |
| 203.8 | 14 | 58 | 0.07426376440460948 | 7 | `4bedfeb2b12e498b90b4998bbff0891a` |
| 205.0 | 20 | 58 | 0.07426376440460948 | 6 | `d6896c1a24dc432e8d53c9b81d715d48` |
| 206.0 | 26 | 58 | 0.07426376440460948 | 6 | `c90f00e149be4e1d938c9d5b50038f4a` |
| 207.0 | 32 | 58 | 0.07426376440460948 | 6 | `812d2e4b53be49b9a9eca7b2b6c959bb` |
| 208.2 | 41 | 58 | 0.07426376440460948 | 9 | `6ecce57379a44b149093f0225744315f` |
| 209.4 | 46 | 58 | 0.07426376440460948 | 5 | `40d9792ae3334dc6bfe256be85e092ca` |
| 210.6 | 46 | 58 | 0.07426376440460948 | 0 | `36ba33ea01af412780569921d75ee7fe` |
| 211.8 | 46 | 58 | 0.07426376440460948 | 0 | `df18883d51e641ceb00ef290f836e61a` |
| 212.8 | 3 | 58 | 0.07426376440460948 | -43 | `e3e233032af84321aee9e6e0f69538d8` |
| 213.8 | 9 | 58 | 0.07426376440460948 | 6 | `b4416dcc77c3406fa9af054fb9336952` |
| 214.8 | 15 | 58 | 0.07426376440460948 | 6 | `8a66bddec465467bb04e7866f8223412` |
| 216.0 | 22 | 58 | 0.07426376440460948 | 7 | `a22b2d005ab34cd080d3fd39555173bb` |
| 217.0 | 28 | 58 | 0.07426376440460948 | 6 | `99ce413d6e054ff68328d823762333ff` |
| 218.2 | 35 | 58 | 0.07426376440460948 | 7 | `ed3160e902a7452693ddd1b7975e1a28` |
| 219.6 | 44 | 58 | 0.07426376440460948 | 9 | `f8f2efde343844919c9726f8a92b75dd` |
| 220.6 | 46 | 58 | 0.07426376440460948 | 2 | `702de030386448e78b96eb37ab7e98f3` |
| 221.6 | 46 | 58 | 0.07426376440460948 | 0 | `2d7fcd252e3045e68361c5b684234452` |
| 222.8 | 46 | 58 | 0.07426376440460948 | 0 | `b8997c94e4df4706952c363bcfc9cce2` |
| 223.8 | 4 | 58 | 0.07426376440460948 | -42 | `52deaeeca42041f58a67ca235d3fcdbc` |
| 224.8 | 10 | 58 | 0.07426376440460948 | 6 | `18386dbb9bc4466286f02a62efbe1fa6` |
| 226.2 | 20 | 58 | 0.07426376440460948 | 10 | `7bc8612975a64dd88f995cfdf48d9f71` |
| 227.8 | 28 | 58 | 0.07426376440460948 | 8 | `9dbc0933a6e846ab92ec51c3754f39a2` |
| 228.8 | 34 | 58 | 0.07426376440460948 | 6 | `c8acd3db48484c3baec24abc9d109832` |
| 229.8 | 40 | 58 | 0.07426376440460948 | 6 | `4bde6d3f8cab456e9c3273e89e4ac78e` |
| 231.0 | 46 | 58 | 0.07426376440460948 | 6 | `8fdbe55886f745d6a7c40ab4874f8433` |
| 232.0 | 46 | 58 | 0.07426376440460948 | 0 | `7153e994bff64ef19f48e539501e8642` |
| 233.0 | 46 | 58 | 0.07426376440460948 | 0 | `5a264f9f928e443999e56e1961349477` |
| 234.0 | 46 | 58 | 0.07426376440460948 | 0 | `c0ea707bcc864d1ba8cb9f4e054cf5bb` |
| 235.2 | 1 | 58 | 0.07426376440460948 | -45 | `17b13e23528042e59c1e687664a604b8` |
| 236.2 | 7 | 58 | 0.07426376440460948 | 6 | `64f790ee11a84c4190790035ea3c3423` |
| 237.2 | 13 | 58 | 0.07426376440460948 | 6 | `d7a8af109a204a61b029f6b005a52835` |
| 238.4 | 20 | 58 | 0.07426376440460948 | 7 | `4565e5d2af214b418cd7c89d4de39af5` |
| 239.6 | 27 | 58 | 0.07426376440460948 | 7 | `c8ee1e2a60494e5581be829c0dcd689a` |
| 240.6 | 33 | 58 | 0.07426376440460948 | 6 | `14d945ff60d64bc1b04eba79b429f385` |
| 241.6 | 39 | 58 | 0.07426376440460948 | 6 | `111aa39e7bc94822945392ac8a2cd090` |
| 242.8 | 46 | 58 | 0.07426376440460948 | 7 | `0a942c59e6dc40d88ccbd4d99c750f02` |
| 243.8 | 46 | 58 | 0.07426376440460948 | 0 | `12799071ac484222b83eea52adaec7d0` |
| 244.8 | 4 | 58 | 0.07426376440460948 | -42 | `29d7ca16c4094bfa9d5caec455a1744f` |
| 245.8 | 10 | 58 | 0.07426376440460948 | 6 | `b099c366c7244679995b205ef8bc0440` |
| 247.0 | 17 | 58 | 0.07426376440460948 | 7 | `ec432761cb5043dda242c9e1d32e3686` |
| 248.0 | 23 | 58 | 0.07426376440460948 | 6 | `35f584e05f1a4b6dbdba445ebb4b158b` |
| 249.0 | 29 | 58 | 0.07426376440460948 | 6 | `ca26ab8ec02b4c1b87bbb508a6349651` |
| 250.0 | 37 | 58 | 0.07426376440460948 | 8 | `d72be2438051489f8992b0db187a0e2f` |
| 251.2 | 43 | 58 | 0.07426376440460948 | 6 | `27bfbaadf8604863badcd7be46c0453b` |
| 252.2 | 46 | 58 | 0.07426376440460948 | 3 | `3d165fd02c934cd7ab9adbb211d6bd24` |
| 253.2 | 46 | 58 | 0.07426376440460948 | 0 | `acf26ae910394bd3898e743d76b4a1ef` |
| 254.4 | 46 | 58 | 0.07426376440460948 | 0 | `95a58aaffac74b59b6b3401a060850d6` |
| 255.4 | 46 | 58 | 0.07426376440460948 | 0 | `3e5589073b0d41b7b9169d8870094a8a` |
| 256.4 | 46 | 58 | 0.07426376440460948 | 0 | `05a05767f65149079459a12d42dd965d` |
| 257.4 | 46 | 58 | 0.07426376440460948 | 0 | `d88ce2768da74c5ea4b40517daeceaed` |
| 258.6 | 46 | 58 | 0.07426376440460948 | 0 | `023523d16ce5412dbd0afdd772d5b048` |
| 259.6 | 5 | 58 | 0.07426376440460948 | -41 | `b670143fbb0e4f6bb7dd9f802f29849c` |
| 260.6 | 11 | 58 | 0.07426376440460948 | 6 | `0bba71d74beb48f0a3915f7cb90c6893` |
| 261.8 | 19 | 58 | 0.07426376440460948 | 8 | `b943ac2b59fd4cc38f2e77a5a29f9605` |
| 262.8 | 25 | 58 | 0.07426376440460948 | 6 | `9ac8e78603314ff1970d80858c9eb397` |
| 263.8 | 31 | 58 | 0.07426376440460948 | 6 | `9445b1d8eb9249eba7479328b9b81bff` |
| 264.8 | 37 | 58 | 0.07426376440460948 | 6 | `b543a51f85324e94bc8dd22a7d5253c6` |
| 266.0 | 44 | 58 | 0.07426376440460948 | 7 | `8dd05b5b83264acdbbbb9eb103a223be` |
| 267.0 | 46 | 58 | 0.07426376440460948 | 2 | `376bd62779ec4daa8ddeb5cf6829eb35` |
| 268.0 | 46 | 58 | 0.07426376440460948 | 0 | `077d5d07551348e1bc2c75c8054c4645` |
| 269.2 | 1 | 58 | 0.07426376440460948 | -45 | `653fe10819aa4aacb3342df2b8c6bc8b` |
| 270.4 | 9 | 58 | 0.07426376440460948 | 8 | `1e44b7d285fb42b6a845c1d6b1131eca` |
| 272.4 | 20 | 58 | 0.07426376440460948 | 11 | `1554cad101d546d1bc147a1d84f25798` |
| 273.6 | 27 | 58 | 0.07426376440460948 | 7 | `c0ebc448ca12439188c943f34a2b313f` |
| 274.6 | 33 | 58 | 0.07426376440460948 | 6 | `d0dd84d79cbe49e39d05e333ca44af09` |
| 275.6 | 39 | 58 | 0.07426376440460948 | 6 | `8aab93a88ef142ac867a7ffce56e7b1b` |
| 276.6 | 46 | 58 | 0.07426376440460948 | 7 | `785cce785fe243e9b1032e5b0d46f54d` |
| 277.8 | 1 | 58 | 0.07426376440460948 | -45 | `9055de6504ec426a8270de6c251510d5` |
| 278.8 | 7 | 58 | 0.07426376440460948 | 6 | `1e37d84798b643278c6eb5f11179c4f6` |
| 279.8 | 13 | 58 | 0.07426376440460948 | 6 | `0f0d9c000c694871a8edf99043eecc89` |
| 281.0 | 20 | 58 | 0.07426376440460948 | 7 | `b56c44ed20cb455ea6aba95012aed336` |
| 282.0 | 26 | 58 | 0.07426376440460948 | 6 | `365f52e1e1ee4173a0f05d1d8ac5ac2f` |
| 283.0 | 32 | 58 | 0.07426376440460948 | 6 | `8dac6aa524f44c58b53772c367106127` |
| 284.0 | 38 | 58 | 0.07426376440460948 | 6 | `2c5cbc8400a446e3a028a57d1a70adb9` |
| 285.2 | 46 | 58 | 0.07426376440460948 | 8 | `dbdf3332488643e9b45c2d33d5a214d8` |
| 286.4 | 46 | 58 | 0.07426376440460948 | 0 | `eaafc3b3c4c64c9893397e7812c27f3e` |
| 287.6 | 46 | 58 | 0.07426376440460948 | 0 | `630220b6e33b43f38f2e872fa9e365b1` |
| 288.8 | 46 | 58 | 0.07426376440460948 | 0 | `996828a25e7e4858a2c7821047b64877` |
| 290.0 | 46 | 58 | 0.07426376440460948 | 0 | `a90655e58c17420c8844ced6c8dd8735` |
| 291.0 | 1 | 58 | 0.07426376440460948 | -45 | `779d86e62514431cb9bc57274d3e4ce1` |
| 292.0 | 8 | 58 | 0.07426376440460948 | 7 | `3cd2efe02c04467d9a2042f2397a6d70` |
| 293.4 | 15 | 58 | 0.07426376440460948 | 7 | `ea2fc7ac84bd46ca917c423d0086a7ea` |
| 294.4 | 21 | 58 | 0.07426376440460948 | 6 | `26f002c15fe84a82b2410d3b1f767fe7` |
| 295.8 | 30 | 58 | 0.07426376440460948 | 9 | `ef36644fcafb45cc81adcca478c57b20` |
| 297.2 | 38 | 58 | 0.07426376440460948 | 8 | `1aec526c7c73467fa69211ee4394c872` |
| 298.2 | 44 | 58 | 0.07426376440460948 | 6 | `a23aacda34214b3189f32a5089bec6a0` |
| 299.2 | 46 | 58 | 0.07426376440460948 | 2 | `11173faaa9b94085a1e985e6e04d32ee` |
| 300.0 | 1 | 58 | 0.07426376440460948 | -45 | `d7c6f92954144e70a8479691ced2f454` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** no explicit component failure classification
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
| cavebots | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |
| off_line | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 446 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 308 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 440 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 290 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=446.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=308.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=440.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=290.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist

- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 5.4s; refs: ad6e7df60034495ea635563c657ea453, 4e3b7d83f8954960bba6135226c5b64b, aab7346ff2c649a89ec94ea4a162c3f7, +9 trace refs
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: efd5bdbcbcc34e42a12f4638fb2ff998
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": ["left"], "d; visual=unclear; refs: ed3dfb4a81054b7f856a768ad07a947d
- **6.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 500], "release_at_end": false, "star; refs: 8a09719779764e798786ffdbb7a5b0a1
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 8.4s; refs: fe1c2ddd1f42471d940ca7af4f429fe0, 5ab487ab4bac486d89b6d42fe77804b1, abcd90d687484375bf2553655981c741, +2 trace refs
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 101b237d36904016a5a5d47fb70a6a8f
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: c05c0039260e4fbc986cde6b1ef8feff
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: e40dc28b72ba4879baeabd581ea7ccec
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec511d5da0f64d1db9c3dc9c71393c9a
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3d0b78228af42a0bafd8cc108cbda78
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41e5db50bd99431699a79177e70ae543
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 946c5b55807a4167815398e6c596538c
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 514}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61890111c02141b4987911dcd7dad7ee
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48ec61e398704c51b66c0cd60c1f05d1
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67a6d636bc494db998d4c493a81edaf4
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1f83dd687904af38b8364bbb3211a22
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 555}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2bf36759b17a4067aa422709457b6bee
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70a72397ecc044b8beb7ef5904a7e62b
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: b830e52727774bc791abd27209fe9db2
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 266933dfde3945b0960e16ce15ddd324
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd8d89fea5fe4966819bbd96ec30cf5c
- **15.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [790, 543], "release_at_end": false, "star; refs: 37e52efd4b3843128579afaceefaf942
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 790, "y": 543}, {"buttons": ["left"], "d; visual=unclear; refs: c60721d1ea634edf922b82aad9c55344
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 16.6s; refs: 27ceb4ea38cd4759ab0a58a82d9da8e3, 7e302e7381a4485c973d06dae745fa80
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14a1d3b898ca48e58d7afb1899b7355e
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14057500c6c546ce86cdd16125bea9e2
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0829eb95ded49b29921b57511da0500
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: b47255fc67b541dba7b674bd6207ff60
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 657, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0dfcdfffdb0d4ce2a83a63d573efd72d
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7452421c2f3a44b18c795fc0eeabefcc
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 602}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbc5f6f28dda4918ada189834dec8d75
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7e9db6838ed41588fd79510ad8b4cda
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: 648f796b052144e1aa9222f2bc9449e0
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ffc27c1e5894a1d889cb1fe30ff7721
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: 767afb1d50e34089a7139ce12494fc76
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1a4eeb5a5ab4409b8572e707dde71ab
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfed398061064ba4b3da05d237eab8b1
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b641586810e4658b4d08b8edb737959
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:464; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 660, "y": 611}, {"buttons": ["left"], "d; visual=unclear; refs: 915c20ba448f46a8b45364a9625a34d9
- **23.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [660, 611], "release_at_end": false, "star; refs: 7fc3e8af9ee94075a3fe8f76a213f2c6
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 24.0s; refs: f63cab6e41844104a6fc25667da85b4b, 921004106a39408895253dde094fd467
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 660, "y": 611}, {"buttons": [], "durati; visual=unclear; refs: 0c2141aee7914837b0404aa82a7754d5
- **25.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [660, 611], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 82e8d845c69540d2b4e505b8ab097c31
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffc3f0f961c54eb1b9b98526f9d8f540
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 480e048faade44929a5a2e38297195f2
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 636}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f3e3d940f24419c83ef5ec533da9010
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1575, "y": 798}, {"buttons": [], "duration_ms"; visual=unclear; refs: cda10b7c20454b8da06b083e9edf9f3e
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8cdcf03549514e1799a4dc8fb5316801
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1572, "y": 831}, {"buttons": [], "duration_ms"; visual=unclear; refs: 658c8e7ca71f4b39a1793727fef70355
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1564, "y": 813}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7e0272ab6cff44518dfdcdd8e04183aa
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1567, "y": 806}, {"buttons": [], "duration_ms"; visual=unclear; refs: dec2a648cd4e4266ae40d8bb5b5ef94c
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1573, "y": 806}, {"buttons": [], "duration_ms"; visual=unclear; refs: 816af32dc6814d36abab018aa292038e
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1573, "y": 806}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 30.0s; refs: c8c433b562be4056aab6a882ebb6c92c, 251c563cf7b6474182c4747a096001d7
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1573, "y": 806}, {"buttons": ["left"], "durati; visual=unclear; refs: 9a400e9ecea544beb77e00cf7fac0932
- **31.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1573, 806], "release_at_end": false, "sta; refs: 5374798686a241fcb33d7809b47b9bae
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1573, "y": 806}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 31.4s; refs: fac9cced8cde4b5fa3f0538a8ef0bc2f, 88e43f56a14a4187b8ee0bfa79c73117
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1533, "y": 792}, {"buttons": [], "duration_ms"; visual=unclear; refs: bcec8a48565644aa8ce82d9728e8e21f
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1487, "y": 781}, {"buttons": [], "duration_ms"; visual=unclear; refs: 98e20039c7524bf38ef3edd7919719fd
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1425, "y": 762}, {"buttons": [], "duration_ms"; visual=unclear; refs: b9396749e7164ba4a7c9e6226d44acbc
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1404, "y": 748}, {"buttons": [], "duration_ms"; visual=unclear; refs: 20abd96a5f904b43b7baac31f74bca86
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1396, "y": 738}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2a4081f1b8f74a4f9ab329d48feb5ccd
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1406, "y": 728}, {"buttons": [], "duration_ms"; visual=unclear; refs: 80c3fc64381a4811b2725287185931e9
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1384, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: 66ec0ecfab6544ebbe288971714939ec
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1356, "y": 731}, {"buttons": [], "duration_ms"; visual=unclear; refs: 68a686e78e324628bb23e0d88ba9d64f
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1356, "y": 731}, {"buttons": ["left"], "durati; visual=unclear; refs: 683fcede82a942e486c4adc95759c221
- **36.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1356, 731], "release_at_end": false, "sta; refs: 9a2447071d2d45b29c76d0a9e8d7875a
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1362, "y": 732}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ccb512541ee415980edee48a2ec64a4
- **36.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1369, "y": 735}, {"buttons": [], "duration_ms"; visual=unclear; refs: fa7f0296cca049688fb195b95678aff6
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1381, "y": 743}, {"buttons": [], "duration_ms"; visual=unclear; refs: df066e0ab636471e8dbab99537e33899
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1413, "y": 757}, {"buttons": [], "duration_ms"; visual=unclear; refs: ab92467e5e914bfda33d2e5a4d0faaf3
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:764; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1413, "y": 757}, {"buttons": ["left"], "; visual=unclear; refs: eaf07281ec4749c48f68385087e00869
- **38.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1413, 757], "release_at_end": false, "sta; refs: 454dcbdae05b45358fe413388d488d58
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1413, "y": 757}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4fb45b397571422dbb3b30604b8ffdae
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1413, "y": 757}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3cb337c5d8594d488c3de783c7e2ac32
- **40.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1413, 757], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: d89820e9413a47c48c6ed7d05385cd65
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1413, "y": 757}, {"buttons": [], "duratio; visual=unclear; refs: 7cd02b3ee42b46558dc7c1831f0e34b7
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1413, "y": 757}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 40.8s; refs: 9b53fd1e056f4f3ea6da0c95a531df84, b4ace56d7caa4e32a029a4cf97ca74b9
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1407, "y": 764}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7e9b223873b24ec6ad1a0f23d5fe659d
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1419, "y": 785}, {"buttons": [], "duration_ms"; visual=unclear; refs: d89dadf6ca17427c974ab0e578a88ca1
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1441, "y": 778}, {"buttons": [], "duration_ms"; visual=unclear; refs: 238258ac1ada4a05b232e3b3464cd306
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1424, "y": 790}, {"buttons": [], "duration_ms"; visual=unclear; refs: 18e473dd00a54829802024808f37d967
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1424, "y": 790}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 44.4s; refs: 6bfef9c03a1e4de98e1dbd4f1ffbab3b, d2ad610085dc4d66ae7c098ac969fbec, 3fe48abaa812448b8d34a69c3bcb82d0, +2 trace refs
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1424, "y": 790}, {"buttons": [], "duratio; visual=unclear; refs: 203e0331bee142e8846671edf2f1b16b
- **45.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1424, 790], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 38859d9a273147639a5d285c71e1b2cd
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1424, "y": 790}, {"buttons": [], "duration_ms"; visual=unclear; repeated 13 times through 50.6s; refs: 644e275657bb4a7f80e21d36c086b564, a61bfa256918416cbacde37a6b6cf51f, b601908ea7d5470fa6c766b622ca1591, +10 trace refs
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1417, "y": 786}, {"buttons": [], "duration_ms"; visual=unclear; refs: e3cd5da291964cf4aeaccdf75d9ff6bd
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1377, "y": 769}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9d4995541e5f40f0824b629426dd3ccf
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1348, "y": 745}, {"buttons": [], "duration_ms"; visual=unclear; refs: d7afb0c7f6334d22a9a362176c642af0
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1377, "y": 756}, {"buttons": [], "duration_ms"; visual=unclear; refs: 24b43203dd194bf48ee000f22f3a81d1
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1377, "y": 756}, {"buttons": [], "duration_ms"; visual=unclear; refs: ddffd5906ca94cfc9a9579011c4c40a5
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1377, "y": 756}, {"buttons": ["left"], "; visual=unclear; refs: 9c52da3104954422a3e07591b9782047
- **54.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1377, 756], "release_at_end": false, "sta; refs: 82fd3ace57e24e21817d25f5b5914b5e
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1389, "y": 757}, {"buttons": [], "duration_ms"; visual=unclear; refs: b4975203c6fd48c7ab213a6148679524
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1428, "y": 764}, {"buttons": [], "duration_ms"; visual=unclear; refs: fd2008aa5cae4aef9c85c5b59fc763a7
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1428, "y": 764}, {"buttons": ["left"], "; visual=unclear; refs: 93a32eb8986f49d9a495fb8c4d5cdc2d
- **55.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1428, 764], "release_at_end": false, "sta; refs: 3f6cf0931ad3472d90e58e870ab3a273
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1445, "y": 770}, {"buttons": [], "duration_ms"; visual=unclear; refs: 380cd3874e87415c8e27739d75afa4b3
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1480, "y": 782}, {"buttons": [], "duration_ms"; visual=unclear; refs: 542b8e5522d2416ea1119ff82383f668
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1424, "y": 775}, {"buttons": [], "duration_ms"; visual=unclear; refs: a60b5691ba334742a3956f133b921e40
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 772}, {"buttons": [], "duration_ms"; visual=unclear; refs: b00fad34fdf741e9ba9aa42642cdbca3
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 758}, {"buttons": [], "duration_ms"; visual=unclear; refs: fabd096a40044a8f9a99508dc9f2abed
- **58.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1164; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1199, "y": 698}, {"buttons": [], "durati; visual=unclear; refs: 3c8cb31a25b54ac3ae32fa073fbe5f5e
- **58.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1199, 698], "release_at_end": false, "sta; refs: 8b49935b12a947a7836a54cee113877f
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1205, "y": 698}, {"buttons": [], "duration_ms"; visual=unclear; refs: e13f2e45465c4f2387913f34fabd1362
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 715}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3ee2dd6fba2146cfa752477cdd68ec92
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1206, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: 356fe16e92e948e49e2d087f2b1e3206
- **60.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1206, "y": 727}, {"buttons": ["left"], "durati; visual=unclear; refs: 8a7d1d944c484ae79a918fe9b154b9b7
- **60.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1206, 727], "release_at_end": false, "sta; refs: 8cbbc2a2779d4f7cb59d4a36dd5bbc53
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1206, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0ba33bfd16da45b7acf3ac6f28ec170c
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1206, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36a0fcdf4f31405885174d67fde77071
- **61.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1206, 727], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 475ad7d3d05a4f48896727a283f7002a
- **61.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9bc1c2d9b0e744969dae42fc584ad15d
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1207, "y": 727}, {"buttons": [], "duratio; visual=unclear; refs: 8e39313f917d46ea8938cb7ca55b3b31
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb8c14f0918f4c2ea7964f38c1b30c98
- **62.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9ba98a9fb7804de1b6e215f3a46d76db
- **62.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f1", "altright"], "x": 1208, "y": 727}, {"buttons": [; visual=unclear; refs: 485ded7bed9b4accbba884d0a6c16b64
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b980d1534d343d1b6e72b89e207b18f
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1211, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0910c539934e4d6eb13f5c100edf76da
- **63.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1211, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 63.4s; refs: 1de0e05e599343b2946bfc99db808691, 039117370ce8479ab54962c76ddd988b
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 1211, "y": 727}, {"buttons": [], "durati; visual=unclear; refs: b65171289232438ba17176fdc5557e1e
- **64.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1211, 727], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 76b966cf7a524527bcbc4ec72333a27f
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1212, "y": 727}, {"buttons": [], "duration_ms"; visual=unclear; refs: b20a20843caa441ba1f2512a48e175bc
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1219, "y": 727}, {"buttons": [], "durat; visual=unclear; refs: 0e93d9621b5f49d8819502f69215b7e8
- **65.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1230, 727], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 9f0e8f523d58404db1bb91c7459fec2c
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1219, "y": 727}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 66.2s; refs: 4f48c9628efe4bd39853ca9dfd890358, a35a7c4fbf564feaad743e5df005ebab
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1216, "y": 727}, {"buttons": [], "durat; visual=unclear; refs: 32a91f16367649dc97d73a22667b1019
- **67.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1198, "y": 720}, {"buttons": [], "durat; visual=unclear; refs: e8d3a295e5494c7ea5bf74ef83f752f0
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1201, "y": 720}, {"buttons": [], "durat; visual=unclear; refs: 672b0b0ea54347ffbffb7480cec7a9ca
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1201, "y": 720}, {"buttons": [], "durat; visual=unclear; refs: 35f014d84c1a472696f5b51a9c1585ea
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1201, "y": 720}, {"buttons": [], "durat; visual=unclear; refs: b663618f9e94475a8b3b9a1911d3d80d
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 717}, {"buttons": [], "duration_ms"; visual=unclear; refs: 348dddd4a67b48cea0d34ec1fcc05a38
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1112, "y": 682}, {"buttons": [], "duration_ms"; visual=unclear; refs: a902ece97e3f4ac2b26ba7ba9376c928
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1068, "y": 658}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5a5f3eee8fa747c5b8f4f25280ff1193
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1094, "y": 637}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0298577d717a430abc479d52cd9b197f
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1129, "y": 640}, {"buttons": [], "duration_ms"; visual=unclear; refs: 269fe95c3e50494e95a1faa51d490991
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1132, "y": 646}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5e7d6a3cfaaf41e495b68b2ea94d3496
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1139, "y": 664}, {"buttons": [], "duratio; visual=unclear; refs: 9ff39cd213ff43f29b0f9e8224dfaa0a
- **72.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1122, 647], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 817409dc038e4835b9f4c93353299439
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1138, "y": 660}, {"buttons": [], "duratio; visual=unclear; refs: 3dd02b4bf86b420aa4163303a68b63ad
- **72.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1138, "y": 660}, {"buttons": [], "duratio; visual=unclear; repeated 2 times through 73.4s; refs: 960bd84a2d6e468eb4df77486c8234a3, d95b734ed2f94c58937892ba471acfda
- **73.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f71ebba93e18474fb170eb3c0ceae55d
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c5db40010454e3eb69931096f561e2f
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1138, "y": 660}, {"buttons": [], "duratio; visual=unclear; refs: c5de8e5160da4474b235c58f8b6e9889
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1138, "y": 660}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 76.4s; refs: 33ab880a78194e9eb32948859dfa8dbb, 9c00e9daef6a4827a355076b9d5127ab, ef929e7c29604915ba56aaaf438da3b0, +4 trace refs
- **76.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1138, "y": 660}, {"buttons": [], "duration_ms"; visual=unclear; refs: 08a2914198994ae094a59c1f1d618a0d
- **77.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1138, 660], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 16fb5ac17af64311bd24a4806b4cf129
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1138, "y": 660}, {"buttons": [], "duratio; visual=unclear; refs: a6339731b9404567a7c61f9667ad7eb4
- **78.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 29fdf95fbe0443c29b465dac4e3d2fef
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc", "alt"], "x": 1131, "y": 661}, {"buttons": [], "; visual=unclear; refs: 02575ceed29d4b5ca558ef6052af3442
- **79.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6917fa6547e4fbcbd9b1b39f3d07d11
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1121, "y": 668}, {"buttons": [], "duratio; visual=unclear; refs: f560990eaa8d4ba1b9a45da21d4323d3
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1107, "y": 679}, {"buttons": [], "duratio; visual=unclear; refs: 4450ede8020e490f81b4be9bf282b4e4
- **79.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1089, "y": 667}, {"buttons": [], "duration_ms"; visual=unclear; refs: 169c65af80644fedab185eb4d802e380
- **80.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1086, "y": 674}, {"buttons": [], "duration_ms"; visual=unclear; refs: 969331d45e17486c8ba6dd0cdc94231b
- **81.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 718de854301a400d9eef0cc8a9ca0199
- **81.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1620; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1087, "y": 680}, {"buttons": ["left"], "; visual=unclear; refs: 486c0e26164f44109296568aa3a9eaca
- **81.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7588b5ddcc854f7b83335ee632f10227
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1087, "y": 687}, {"buttons": [], "duration_ms"; visual=unclear; refs: c98b90e7e2bf4f3d8c4e77cd91f5ae85
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1122, "y": 688}, {"buttons": [], "duration_ms"; visual=unclear; refs: 78426fdaedc541e2846377482640f751
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1150, "y": 692}, {"buttons": [], "duration_ms"; visual=unclear; refs: 37a5a47c0c9e400e83871025c4e405de
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1172, "y": 714}, {"buttons": [], "duration_ms"; visual=unclear; refs: 27fd372be4604c23b3478666942b542a
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1179, "y": 722}, {"buttons": [], "duration_ms"; visual=unclear; refs: 32ba63172c6642dcbdc6598ddd588d2b
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1179, "y": 722}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 84.0s; refs: a8b2c2d4a5e24c929f5e412625e3013d, c13ad1b6520c4f16912f61d07d3b9df5, 981d329985ba4c829843338d7a3d7c2b
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1167, "y": 718}, {"buttons": [], "duratio; visual=unclear; refs: 88f0312cbed04f0d86185017f05d3532
- **85.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1111, 701], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 41bae3ae14b1466b9e6c351de7ffa82e
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1167, "y": 718}, {"buttons": [], "duratio; visual=unclear; refs: 494d0301ee504200b939b1f05c5a3ea4
- **86.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1167, "y": 718}, {"buttons": [], "duratio; visual=unclear; refs: 30d64fc334b64499bc06642996229a0c
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1173, "y": 718}, {"buttons": [], "duration_ms"; visual=unclear; refs: 72b52ce835e54d17a1841f23ed1c2f80
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1173, "y": 718}, {"buttons": [], "duration_ms"; visual=unclear; refs: 88fb9aa984a84c9f82059a33415b3ae5
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1166, "y": 718}, {"buttons": [], "duration_ms"; visual=unclear; refs: 13187f6428824258900b87d49249960e
- **87.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1136, 718], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: e17301d8a9ef45a885120199b4df05aa
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1165, "y": 715}, {"buttons": [], "durat; visual=unclear; refs: 91b3b4e1ad5b43cba38e791c1337e82b
- **88.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7b35d8ed838248829282d04609d99bfa
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1161, "y": 712}, {"buttons": [], "durat; visual=unclear; refs: 4ac86eda935948528921e1583f08731a
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e971bec1e7a42e2b2025599a751c16c
- **89.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f7879a9dd1eb4532a799c30f5c9d6f34
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1158, "y": 713}, {"buttons": [], "durat; visual=unclear; refs: 105312c8e81d4b6d9942f7fc2f935bda
- **89.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4d10e7a511e429d8d21020fad2ae879
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1158, "y": 717}, {"buttons": [], "durat; visual=unclear; refs: 05009876feff4dafb40b88285dbfda91
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1158, "y": 717}, {"buttons": [], "durat; visual=unclear; refs: 8e61c761cb1040ec937e154f13da61c8
- **90.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 65710eb9cd3c4ae6be60090f181a45a7
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1186, "y": 723}, {"buttons": [], "durat; visual=unclear; refs: 912f5fe257f74bc08ebd0cf5544b8e72
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 066185e4106a41f98c39e889a0c5b634
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1193, "y": 734}, {"buttons": [], "durat; visual=unclear; refs: 8808dff178594bed9100eb4969d0ce60
- **91.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 722150741c874d5d87573dc6f3bb4b55
- **91.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1226, "y": 746}, {"buttons": [], "durat; visual=unclear; refs: 8155a946a58b4701be37f45ee3d1f78d
- **91.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7811d6e2a6d9411a940bc59f5feb8263
- **92.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84d27bb5c24449928cc5e969a9a36f51
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1381, "y": 802}, {"buttons": ["left"], "; visual=unclear; refs: 8ddcf921a6c54a61a28ceaa29689cf24
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f489a97f6824a7fa1bf6282d029205e
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1856; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1380, "y": 802}, {"buttons": ["left"], "; visual=unclear; refs: 02be2bec4b2c41c4920d6cb352181616
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1864; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 1362, "y": 795}, {"buttons": ["right"],; visual=unclear; refs: 3b553ca481184a26866423b9781d221d
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1362, "y": 795}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2c675f83357e4cfa97d64a623f83caf0
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1350, "y": 794}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7ba23552d5584d36a275e42b71c00558
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1358, "y": 801}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3cb48accf90642ac9c1538135565bdc7
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1397, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: dc27677439724276b52f7f352d1fdef3
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1397, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 97.6s; refs: e6dd972fa1ef4eaa826aa3282c848514, 17e748b0e04945c6b25d1ebe58837031, 32e728c47182472eb1f4bd58238330a0, +4 trace refs
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1428, "y": 819}, {"buttons": [], "duratio; visual=unclear; refs: 3885d5259f7544d7a548f8f0fd08f240
- **99.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1579, 819], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 22defaf0e16047f69014f68a9839eb13
- **99.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1421, "y": 820}, {"buttons": [], "duratio; visual=unclear; refs: 45a97e65ce4b469c806f57f2516a6bb4
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1421, "y": 820}, {"buttons": [], "duration_ms"; visual=unclear; refs: 86adc0891ff8454ab3cd8b4571b67677
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1421, "y": 820}, {"buttons": [], "duratio; visual=unclear; refs: 7907e8e5c96446fbb147dfb2eda11559
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1417, "y": 826}, {"buttons": [], "duration_ms"; visual=unclear; refs: d064853b1f0a42c9ae802bcc5a6945c2
- **100.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1445, "y": 829}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2f8804178d0544148f45345e5c171474
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1506, "y": 825}, {"buttons": [], "duratio; visual=unclear; refs: ab71647b54dd4d1694ebace60aeb067f
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1409, "y": 813}, {"buttons": [], "duratio; visual=unclear; refs: 7ca0c743cc61494eb3d326e717f06d53
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1399, "y": 810}, {"buttons": [], "duration_ms"; visual=unclear; refs: aef56d0c32b34b8db32f650b1ace767a
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1413, "y": 813}, {"buttons": ["left"], "durati; visual=unclear; refs: b47db2a9910b466a988c2a699b8aeaf4
- **102.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1483, 824], "release_at_end": false, "sta; refs: 7c82c5dfa6444772bce4907c2f14d649
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1507, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7cd11891c0004a3e8e155f36d82584fd
- **103.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1485, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: 171637b89b3245edaf8838684a3ee953
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1485, "y": 819}, {"buttons": [], "duratio; visual=unclear; refs: 8cd25e0e09ff4a4dbfa30e9cf9ac09c8
- **104.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1485, 819], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 9d0c0ebcfa804e70906393e2dbeef1e5
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1485, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: 56e60ab3e32940ae97c5cc0e5832e433
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 1485, "y": 819}, {"buttons": [], "duratio; visual=unclear; refs: 67633a1612d5412fb504f7dddec615c2
- **105.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1485, 819], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: e91823f3ea124548852cff1dfd1e6174
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 1485, "y": 819}, {"buttons": [], "duration_; visual=unclear; refs: cab25f54516142debf440bbcbf3ff33b
- **106.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4695d851d1894d56ad2e998921345e5a
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 1485, "y": 819}, {"buttons": [], "duration_; visual=unclear; refs: fd6d3edfdf2d4f2c9bac2f3e7ba080cf
- **106.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91952ff7faac441b974cad362a1ed73b
- **107.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8b1080c649af41d3a354fed4e2e5623e
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q", "capslock"], "x": 1485, "y": 820}, {"buttons": []; visual=unclear; refs: 33616ed63cef4d78b36c40222186dea8
- **107.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08e0a5a8c99347e99a9732beedbb6179
- **107.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 1485, "y": 820}, {"buttons": [], "duration_; visual=unclear; refs: 8f130baf423c4d32938b717a480fe0b3
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1485, "y": 820}, {"buttons": [], "duration_ms"; visual=unclear; repeated 6 times through 109.8s; refs: 45edcdb85f3a452196851774fbbedf98, fede5826b80841ecb9f1b8cd2abe4d88, 5f7512d327f946faa40b4ab1b4e8cf2f, +3 trace refs
- **110.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1485, "y": 820}, {"buttons": [], "duratio; visual=unclear; repeated 6 times through 112.8s; refs: db10af70708146fba2ca4f5683df9fcb, 3a0fa4592299412590b4924f7ecbfd5d, 484f2340d67c4049919425b01cdf1c79, +3 trace refs
- **111.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1485, 820], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 1479f9286b50468db9402ef3523e3ea7
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1485, "y": 820}, {"buttons": [], "duratio; visual=unclear; refs: 418e49fa48bb4c12beaa7c7bf792a8b3
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1485, "y": 820}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 114.4s; refs: a01376c2deff4d3eb574392eb3cfbf48, f46d7e4fd8694530a3b367b84f745c97, 011c69d0aca54fd2a9bc0137e978e724
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1485, "y": 820}, {"buttons": [], "durat; visual=unclear; refs: a50f7f87a5de462c94f8513ec61d3dd6
- **115.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1485, 820], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 89268237883148cf89c67b76aff15b28
- **115.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 31681a61edbb4fd4a0f408bfa0834514
- **116.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2332; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["shift", "alt"], "x": 1485, "y": 820}, {"buttons; visual=unclear; repeated 3 times through 117.8s; refs: 7c694ccada494eada83139cc2404d701, b18008c95b56482787c635ba6ad7399d, cad3cd43c9d94518b74a855c9e3a69f1
- **116.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22eb1883b57a4ca5ac0ab1fd7fa9eefb
- **117.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14b8f73a9e66490faf99f414b2c0e242
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18cddd2f9e394fad9312d254b70518f9
- **117.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d7a19d4fe0de4646832fbe3d72b93288
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffec081eb2004dcc8c0c4c6615cf0a1c
- **118.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ccb279a365b941e5b8abee4e53dbe426
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift", "alt"], "x": 1489, "y": 823}, {"buttons": [],; visual=unclear; refs: 6917e506e7d14b0f86a47c0f8a891c91
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1453c29819f74ff0ae1131b7f63dcf3b
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1499, "y": 829}, {"buttons": [], "duration_ms"; visual=unclear; refs: da912b1964f944f8867c945d7dbfee60
- **119.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1506, "y": 830}, {"buttons": [], "duration_ms"; visual=unclear; refs: f357ec8858584b05b8cd179bd0ac34c9
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1520, "y": 841}, {"buttons": [], "duration_ms"; visual=unclear; refs: b4590ca06a9742648cdcf9e8530dbf0c
- **119.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1523, "y": 847}, {"buttons": [], "duration_ms"; visual=unclear; refs: b0fab1e79cb6464a98f6f57a15ca9ec3
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1527, "y": 848}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5d447a37956541e2bb1561ae1fc73a1b
- **120.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1527, "y": 848}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 121.4s; refs: 87614758846148e2b5925fa0f5fda624, bce0da962e0e4cec9e1c2b77e674e552, cc057cd8fe514fa681b44b2200faa2f0
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1527, "y": 848}, {"buttons": [], "duration_ms"; visual=unclear; refs: 954e25f67f27479195851c654ef8cd89
- **122.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1527, 848], "release_at_end": false, "sta; refs: fe902d3f585e44e3ace0f962b351035e
- **122.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1527, "y": 848}, {"buttons": [], "duration_ms"; visual=unclear; refs: ecb59288e0c44ba0a028c73f9193c4ed
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 869}, {"buttons": [], "duration_ms"; visual=unclear; refs: e44fe1d880c0460ba53f06bbd0c38cd1
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 876}, {"buttons": [], "duration_ms"; visual=unclear; refs: fdd399d2ae574f43910f1bf98027a6f8
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1564, "y": 873}, {"buttons": [], "duration_ms"; visual=unclear; refs: f8de8ed917174486aa435827bdfd21c6
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1561, "y": 879}, {"buttons": [], "duration_ms"; visual=unclear; refs: 093714fe370b4d9da5fb4596ee4259cf
- **125.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1547, "y": 879}, {"buttons": [], "duration_ms"; visual=unclear; refs: fff543fd98e14902af80ecc2cba3bc10
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1541, "y": 878}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2b13e81e0ca94d9ba460a0b8e321a5e5
- **126.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1538, "y": 878}, {"buttons": [], "duration_ms"; visual=unclear; refs: 780f47f6114e48819fbe71e27fc6753f
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1538, "y": 878}, {"buttons": ["left"], "; visual=unclear; refs: 574d4563cf964ae7a4e3ff3f460d474d
- **126.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1538, 878], "release_at_end": false, "sta; refs: 5004bf0eed7248e2bf40c3a7cba2e8fc
- **126.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1538, "y": 878}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7bedd2442082487191667fbf99c0eb64
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1539, "y": 881}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3c9934bdeacb4d2283be1758f7cf6c7e
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1543, "y": 881}, {"buttons": [], "duration_ms"; visual=unclear; refs: 41af1e279e984b3ca64c1f71e83f7ca3
- **128.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1543, "y": 881}, {"buttons": ["left"], "durati; visual=unclear; refs: 60cce47598e14cae800b54c01c56775f
- **128.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1543, 881], "release_at_end": false, "sta; refs: 0d2a1b27229549e387ebb7fc1bae4b3c
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1567, "y": 888}, {"buttons": [], "duration_ms"; visual=unclear; refs: 995a03368b5d40959e169cbf932a21e5
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1578, "y": 891}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8fee1fd27cc848349282cd3768ade0a0
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1542, "y": 873}, {"buttons": [], "duration_ms"; visual=unclear; refs: a1151a66925b46f4854cac3d29234fb7
- **130.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1478, "y": 755}, {"buttons": [], "duration_ms"; visual=unclear; refs: 19c458f002444eae83b6a5a79bab8b20
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1457, "y": 715}, {"buttons": [], "duration_ms"; visual=unclear; refs: a80c1a4390ca4f5c88b3b52890fe9b36
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1474, "y": 739}, {"buttons": [], "duration_ms"; visual=unclear; refs: e371bc386dd441deb9c0a9ddfad55850
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1506, "y": 781}, {"buttons": [], "duration_ms"; visual=unclear; refs: aaf4793dfd5645c587135b7eb2b86ed7
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1491, "y": 796}, {"buttons": [], "duration_ms"; visual=unclear; refs: b61daa8d8d4640b097fd79fd7e6fed3f
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1399, "y": 862}, {"buttons": [], "duration_ms"; visual=unclear; refs: 24274975622e4ad58d658d8fb567b3cb
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1334, "y": 841}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3f64d7ced44747cf887a8c3952c9d215
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1323, "y": 835}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ace73ff54764f2a83c237df3fb14684
- **134.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1351, "y": 828}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0c21ea2934414a30a5dbc7efa2afcba2
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1380, "y": 831}, {"buttons": [], "duration_ms"; visual=unclear; refs: 74f23916d6494b5db90f5d0b43da49d3
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1380, "y": 831}, {"buttons": [], "duration_ms"; visual=unclear; refs: a19d15a4c1754be3a0012b5d64f0a7e5
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1370, "y": 832}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0c74bd92c2aa458d96019f8645d9831f
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1394, "y": 836}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3f9e6350e5ca400c87f42ea70ab8d111
- **136.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1510, 853], "release_at_end": false, "sta; refs: 2e3dc12cadbd4313be60e0371d6aefd2
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1398, "y": 836}, {"buttons": ["left"], "; visual=unclear; refs: 72b18847f76b431bb05349fdb8b71704
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1420, "y": 833}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6e17ef49dd704abb829e33094cbc8096
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1435, "y": 829}, {"buttons": [], "duration_ms"; visual=unclear; refs: f747723e21de428bb35f339d2e405eff
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1425, "y": 823}, {"buttons": [], "duration_ms"; visual=unclear; refs: ab7f9682c930459e972dc248193432ca
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1404, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: 63f1f24cbf104655bf3ff8cd1f4fddbb
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1392, "y": 819}, {"buttons": [], "duration_ms"; visual=unclear; refs: fbcca01371f54c388b043ced13e1acbc
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1301, "y": 818}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0ca983ce557b45e98676df68750f0006
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1234, "y": 807}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1fcdd48a257c47f2961b187f43a2f35a
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1249, "y": 814}, {"buttons": [], "duration_ms"; visual=unclear; refs: bb8884774a024f109bbb6a822a42e0f3
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1249, "y": 814}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 143.4s; refs: eddf65f1b80c4724a3edf3b22c355816, d2e37620e7894b95bc059410d68e7007, 03d6920e98444446b74ee1009b162a17, +4 trace refs
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1241, "y": 814}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4c4ecc0a1336444fbb616d7f56bd7d06
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1241, "y": 814}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6585b00e7c6648489d6f274b0b82e608
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1238, "y": 814}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1a96bb50d36a4e379a16654d82b0d4ee
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1239, "y": 815}, {"buttons": [], "duration_ms"; visual=unclear; refs: ee02d121bfc24c04b5f8d634dbf9b0ac
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1243, "y": 807}, {"buttons": [], "duration_ms"; visual=unclear; refs: ac6052e0b6554d77a0a51787ffa4dc2f
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1243, "y": 786}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4622e06f9f7b4806b45c624541b69b1d
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1207, "y": 660}, {"buttons": [], "duration_ms"; visual=unclear; refs: effb90b3703d45abb68b09416a264405
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1138, "y": 632}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8127614167984733b569a429df90f339
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1138, "y": 632}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4bd902a3adc141418c61e264751496dd
- **148.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 638}, {"buttons": [], "duration_ms"; visual=unclear; refs: 904b3840854b4d80b08b7075f2be9e66
- **149.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 638}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 149.6s; refs: 7e86c43bdb9942cbafea02b87d399ad9, 858b40bdf5b6475db32a4323afe78cb7
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 641}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8c78324bdd0843098618b544b8ec67b6
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 1142, "y": 652}, {"buttons": [], "duratio; visual=unclear; refs: 9e2ae4ab85a84de5a6b34f03f01788fc
- **152.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1142, 652], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: e21b0e96198e49f59b00818616c24495
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 652}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 153.6s; refs: 8bdbdad1c861462ab1d9c98b51ecc83b, 63eb49a633fa4111987d591c81cb5063, 5ff4860c56f443f1a682e7b08483e3d7, +2 trace refs
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1152, "y": 653}, {"buttons": [], "duration_ms"; visual=unclear; refs: c7bd1113f8cf4f58973b6a7e2173773d
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1152, "y": 653}, {"buttons": [], "duration_ms"; visual=unclear; repeated 13 times through 160.4s; refs: 5bd490df00e842babded241f02165841, 5f20ade60e244275b7ccadf91690be6b, 493bdfb9a382427c9933f865b958ee74, +10 trace refs
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1171, "y": 660}, {"buttons": [], "duration_ms"; visual=unclear; refs: eeb5d9993b594ad8a3349df66d6c243d
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1202, "y": 666}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3d9005b540c343a2899de1814d294fcc
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1202, "y": 666}, {"buttons": [], "duration_ms"; visual=unclear; repeated 29 times through 175.0s; refs: 6e0f858dec574c5b84df10ab268a4354, 856c91a36f314240863171c4f36d4092, c8fc4506f7924e3a82215cc0b0e8a33a, +26 trace refs
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1202, "y": 667}, {"buttons": [], "duration_ms"; visual=unclear; refs: 212ed7fa371d439ea2db14fc8ebdb36f
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 674}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3f5887b8427f4065b91df8bb175d2ffa
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 674}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 177.4s; refs: 99b893c93a8848dea5dae930224578b5, 850050c4deee4fee9d57f112a25fb7a1
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 678}, {"buttons": [], "duration_ms"; visual=unclear; refs: c1840cb60a3d440abd33c2a0fa28354f
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 678}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6fa31b40378045b7abb33afee834c769
- **178.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 679}, {"buttons": [], "duration_ms"; visual=unclear; refs: f600c623472445e3a7039ede154c6dd2
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 680}, {"buttons": [], "duration_ms"; visual=unclear; refs: d20de3cf309a4eb2a6d17cf7625c4465
- **179.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 680}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 179.8s; refs: d659f1798a154a2cbd82d3eef347a250, f9d3881b758e44da85ace3e23f74ffc6
- **180.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 681}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2c853193fa554de08ee5654f6dac0d02
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 682}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7e9de191d16c458c9b67c0acecb07683
- **181.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1198, "y": 683}, {"buttons": [], "duration_ms"; visual=unclear; refs: a6340fe9f608429da4022705c44b6d43
- **181.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1194, "y": 680}, {"buttons": [], "duration_ms"; visual=unclear; refs: 974f00f6ff6a40b49a9aca295bfe6bf4
- **182.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1177, "y": 658}, {"buttons": [], "duration_ms"; visual=unclear; refs: 98bb905dcbb444f58de8b3d06b981f94
- **183.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1191, "y": 662}, {"buttons": [], "duration_ms"; visual=unclear; refs: f83d104a68284e2f8edeabd688e2f8f1
- **183.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1195, "y": 672}, {"buttons": [], "duration_ms"; visual=unclear; refs: f6497900f44c47fb97661066d3559230
- **184.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1191, "y": 676}, {"buttons": [], "duration_ms"; visual=unclear; refs: 55f340a2245b48ad98dd77a7370ecd81
- **184.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1190, "y": 679}, {"buttons": [], "duration_ms"; visual=unclear; refs: e3b82a9e3e354948bd6cdc73bd213a0f
- **184.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3696; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1190, "y": 679}, {"buttons": ["left"], "; visual=unclear; refs: 22726cae775f4a6e858cafbe44b8a45e
- **185.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1190, 679], "release_at_end": false, "sta; refs: ad216cea65ef47868289a8d0ef235377
- **185.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1191, "y": 679}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6dfd6f3c8d15484b8c688499ba15e769
- **185.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1188, "y": 687}, {"buttons": [], "duration_ms"; visual=unclear; refs: cd6c2e6d7ec449ce83d4136a70e67f31
- **186.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1150, "y": 715}, {"buttons": [], "duration_ms"; visual=unclear; refs: 50522c0848714de7bfa2c4561f5a74d5
- **186.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1144, "y": 718}, {"buttons": [], "duration_ms"; visual=unclear; refs: 02afb83978c54d22901113fde370ff0c
- **186.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1122, 729], "release_at_end": false, "sta; refs: d2e4cf48e869477dae56a714b6df8828
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3736; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1155, "y": 717}, {"buttons": ["left"], "; visual=unclear; refs: 3adba342b4bc4b07a981a52f469990e8
- **187.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1193, "y": 711}, {"buttons": [], "duration_ms"; visual=unclear; refs: 680699a2561846a188b2c5da595c2b5d
- **188.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3760; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1182, "y": 682}, {"buttons": ["left"], "; visual=unclear; refs: ee7647066ab24198b3b5d848010ef7fa
- **188.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1130, 538], "release_at_end": false, "sta; refs: cc9b87f312924537b9f39af44ca6c608
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1139, "y": 603}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5a5823242ac342bf8d4f2406258d42df
- **189.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3788; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 928, "y": 209}, {"buttons": [], "duratio; visual=unclear; refs: 333876efc0e048fab4de8f088b7a991f
- **189.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [939, 205], "release_at_end": false, "star; refs: 262a870c4d774a8aa719da9cba1c8949
- **189.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 932, "y": 206}, {"buttons": [], "duration_ms":; visual=unclear; refs: 351dc001e1a0416b8e87fa7ad8fd1b30
- **190.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 932, "y": 206}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 191.4s; refs: 317195b7c26f420dbbcd0ea0675edd8f, 48ae7daf2c3e42ea8f288d69a1ee2ff6, ce5f05101f39471c8e6c362ab587a221, +1 trace refs
- **191.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 921, "y": 212}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2fe3ca2280644e1bcb5cde5361a8dfe
- **192.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 243}, {"buttons": [], "duration_ms":; visual=unclear; refs: f10408d0a74c479bb6918576161de6c1
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 269}, {"buttons": [], "duration_ms":; visual=unclear; refs: f76e41d2ecc349a1ab587a8f813c707c
- **193.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 290}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50a58052632e4c8e91393fef67e9ed65
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ec63b6e32804de7b7d365b18c3ba289
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b2d63527c68415ba8251aee01ab0fbd
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 870, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: 33a1894cdfe04b0d95c3f538440a3598
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 870, "y": 296}, {"buttons": ["left"], "d; visual=unclear; refs: 1d555fffe35944938267930974ae7a71
- **195.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [870, 296], "release_at_end": false, "star; refs: eebe4d6fc9874968b5a2d2a24a681639
- **196.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56ab8943ad7047928c64393638c8614b
- **196.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [917, 343], "release_at_end": false, "star; refs: 0b84a2a3467c493ba5b9769ea3ded51d
- **197.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5877abd38931472b8a5b35a1206f8d58
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3940; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 867, "y": 330}, {"buttons": ["left"], "d; visual=unclear; refs: 5c8b2596e5084d7aaf896529c7503482
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d0d6806343c4041bd8add484f0cc95a
- **197.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 50731fa33f4d471eb0ea5fae4d13c8d6
- **197.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3952; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 834, "y": 352}, {"buttons": ["left"], "d; visual=unclear; refs: dd4dea3c6ccf4e6b8a013c0e9d8d4723
- **197.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33c549e6f6da4a6bbbfcbd8923a1984a
- **197.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3956; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 824, "y": 351}, {"buttons": ["left"], "d; visual=unclear; refs: 596d62de9a7c4088b046ba9498006781
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b4751cee540416ebb612c3ab9008bdf
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 201.8s; refs: 22ac07593bca46c69e5af869c755ea37, 094a0053674642569c6981b7274075ca, 2a6fb5d9e3f241219a27576a55c6896a, +6 trace refs
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4068; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 824, "y": 350}, {"buttons": ["left"], "d; visual=unclear; refs: 5b677d49a5164aaca2d6b5c342a8ecf1
- **203.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [824, 350], "release_at_end": false, "star; refs: 15a21f20eac74fd3945817fd36b5e484
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 351}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d735e6e2303433cbae5b6775b1ed518
- **204.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61d2b13e57874fb793075f7b3759c1c7
- **204.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: abcf2c28c809417e8c47aa7aa3e34a98
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 351}, {"buttons": [], "duration_ms":; visual=unclear; refs: e208f11cf74f4fee97af978732b6d534
- **205.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84c9dc01c0624d329966c26dd69ca6b3
- **206.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 851, "y": 346}, {"buttons": ["left"], "d; visual=unclear; refs: 6681b2ae15f44050a84994a753bf1c5a
- **206.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [862, 346], "release_at_end": false, "star; refs: c8078ff5f612482bbe6172508b82cc3b
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 868, "y": 346}, {"buttons": ["left"], "d; visual=unclear; refs: c5a1c89f3d0f4e0d8fe7f6582ef5bf42
- **207.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7677f87bbb8041298f5c9663e7e3f4c3
- **207.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 857, "y": 352}, {"buttons": ["left"], "d; visual=unclear; refs: 0540caf9c23d4b7482c3e0d7778b2bd5
- **207.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d280ae5aee84c978430af80409b1fd8
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4156; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 826, "y": 355}, {"buttons": ["left"], "d; visual=unclear; refs: 648ba97a4e414c998bd3b48b5296518e
- **208.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 355}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 211.4s; refs: ca3c7ed7752e4cdfaf5a8f332e9058d6, 3c158fd9254f42a69f4f9a94ebd142dd, e216fb670fca4b3a8ac4a50b05e6b906, +6 trace refs
- **211.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ca55b13fb4e4df4802e240ae6fa026e
- **214.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89c5b0852a31405798a8063fe6e3b543
- **214.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: c14f21b107c54e5e92a27ba1dca69c01
- **214.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f2598f5a7da41699c59e1bb1be88103
- **215.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96bbd4e729b64fda96d9ea328d957f43
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 618767f8bd994154a1cb375935828f05
- **216.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3bff00416ee4df3a86835f8c60c5657
- **216.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 313], "release_at_end": false, "star; refs: edf2aacfc1944b188256885b525583bf
- **216.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 313}, {"buttons": ["left"], "d; visual=unclear; refs: 7a8c37f63ed147e7ab4e23b0451b62d5
- **216.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 219.2s; refs: 804de845ac294030830d519fa7cad88a, d7a19571cac6471e89972af99bb55d01, bb58baaf7af644f282d89308aa3797ed, +4 trace refs
- **220.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 313}, {"buttons": [], "durati; visual=unclear; refs: ffce54173e3845bfab06079d9faa285e
- **221.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 313], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d4a904352dac4545ad3f2b3d97889c95
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: a172e48184194f9181e7985b932ca0c5
- **222.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 772, "y": 268}, {"buttons": [], "durati; visual=unclear; refs: cfbb39d2565e4de09350ea7731f0421c
- **222.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [772, 229], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d765389bfbe84ac79c4b3525085930d0
- **223.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 61f8a3676b434c479b8c2a8a00d2968b
- **223.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 241}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c1d3a6e46c24ca7bdfa284d8dbf39bd
- **224.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b4d7c4e429b243f79b32d602de0f4662
- **224.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 283}, {"buttons": [], "duration_ms":; visual=unclear; refs: f224144f6b1e468aa9f45419509d1b50
- **224.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 258}, {"buttons": [], "duration_ms":; visual=unclear; refs: a07ec383f9b146e9afab076cd758956f
- **224.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 262}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0414623c4e484b6f927256645823ca12
- **225.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 259}, {"buttons": ["left"], "duratio; visual=unclear; refs: 274b2e1fd88b4c9aa215dda2b56e94e4
- **225.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [720, 248], "release_at_end": false, "star; refs: 88859865a1234c8994dcc6877dc03b61
- **226.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 985ce3f7cd5848ac9737ef2c7d35cb79
- **226.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4524; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 705, "y": 233}, {"buttons": ["left"], "d; visual=unclear; refs: 5a1952fef8e0461fa55106ca1a9f8989
- **226.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 196569f7ff7d405cb3b670341388c2c8
- **226.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 719, "y": 234}, {"buttons": [], "duratio; visual=unclear; refs: 0c00fdc45108426db4b65ba7b405a6dd
- **227.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 919, "y": 221}, {"buttons": [], "duration_ms":; visual=unclear; refs: 287110b05b6b41eb8219fb2bba1e5d93
- **228.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1012, "y": 304}, {"buttons": [], "duration_ms"; visual=unclear; refs: 85a3dd6ee4c44c57810392efe2462803
- **228.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9f43af4489e4638b58ddf30cd14a49c
- **228.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 925, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4f7d6c38ba94611a47ee49b337aeb99
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76e86ba2b61048f2ba9e6bb138881839
- **229.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5faae85f639b492086e72b2e005a91d5
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4600; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 914, "y": 345}, {"buttons": ["left"], "d; visual=unclear; refs: f7478b7dc9534203bb4d966553593784
- **230.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [914, 345], "release_at_end": false, "star; refs: 51d10d90a4224e7e9449d9197dcc8c99
- **230.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 191edf00b0634fdca61deee0fdea4257
- **230.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 931, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc8a7b0136b04b319ff45328bee3a364
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 935, "y": 303}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6393c91d21cf4bd2b05234ea4f6fe26d
- **231.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 929, "y": 278}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9534e34526b482782903c85ab15e8b3
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 921, "y": 286}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2b9204d435c4f82b33357cf0f76916b
- **232.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44d38f5cc0874cc5a595f1dbf8ed767c
- **232.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ad85f5a75994d3e98613c7518dba122
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 237}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f6290ad0c1e4930b5747b95d93a367e
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fec2d9e75004c999c0f055b31d4fdce
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 266}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f9a57e2d90340f1bf5a0c7169a58329
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 283}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36568786ebc44129951faa56a26b97f0
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: be71d3ac7ca44b358a691233a2a05628
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d8910b49ea844cc8e52a2179866f569
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 279}, {"buttons": [], "duration_ms":; visual=unclear; refs: 140eb18dd602404caa18020fd166f2b9
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 896, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8e43b36d5fe42a984d673a3e62d89c4
- **237.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [866, 242], "release_at_end": false, "star; refs: 803ef06d8eb54419bed591bc55767742
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 896, "y": 272}, {"buttons": ["left"], "d; visual=unclear; refs: b6c53c9d71e34aa4bcde55508edd3692
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 269}, {"buttons": [], "duration_ms":; visual=unclear; refs: be933fc4fea84b48b37c48dd2459d577
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 939, "y": 262}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9756c8bb6a734bc8b679d6c7da51cb02
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4776; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 939, "y": 262}, {"buttons": ["left"], "d; visual=unclear; refs: b62b6aa400c848dab955538b47d7610f
- **239.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [939, 262], "release_at_end": false, "star; refs: 7771d8158902473c8362130c041a9893
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 248}, {"buttons": [], "duration_ms":; visual=unclear; refs: d52b15558924455c9cf6d3f7d6055627
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 244}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2abc85887f1c4708b0a9fa4faf9c27a4
- **240.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 524d563661804a8c8343d2d98a11a838
- **241.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 945, "y": 199}, {"buttons": [], "duration_ms":; visual=unclear; refs: cdefb0d5802a4df2a5b2769d02f85960
- **241.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 48cd851b5d1847879cdc019bca5a9bdf
- **241.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 945, "y": 210}, {"buttons": [], "duration_ms":; visual=unclear; refs: 986483e3217e440694c491eb157515bb
- **241.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cd6f34824fb431196c8294dfac4f63e
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17e31843a6f149fd90e76afd1a8c3d18
- **242.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4467d4b9b504adbaa17b466d081c4dc
- **243.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: aaef0652f13241c8869e9fe59bbeaddc
- **243.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd5ad964687f4410b68632020b205527
- **243.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 091bcea7ffe846cb9d423f52e96acdce
- **244.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 985, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7ada03abaf24e2fa3efc2f0e3dbf65a
- **244.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 986, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68cf7fd3cae24ec38d34bb55f79b69ad
- **245.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 982, "y": 353}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b8c06c750bb41028ecfdbbd79488b45
- **245.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 978, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c734048fac442ea922415dbe9228ec1
- **246.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 977, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5db9eee389df4045867cd2621e7e8222
- **246.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 977, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36f30f7cb78944c0a05bebf7e3a89973
- **247.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [977, 348], "release_at_end": false, "star; refs: ca8473571fbd4da8bb0e7a36a6477844
- **247.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2ab88ed630e44b969432cb5006956551
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 977, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 249.8s; refs: 7fd52eac05774212839af91f21960eb0, 4c37b7cea4a34be09db8a396fd6e5f7a, 08acf2874ffa4ac29d321dd21d5d8c86, +3 trace refs
- **248.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d201283bbd246c3a2f7bf75de882ec9
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 978, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: 316a002db0d0470aa07548af2d04433f
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 972, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cbe37309619426a829f82dfbf7d8220
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 962, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb09e623f3a84d08a35e5ea71e53bf95
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 954, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6efc54bd55c94f3b8062413ddfbcfe58
- **251.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 947, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff54eff450314839b565765383cc10fc
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad2b1772b55540289eb3cb703d36afcf
- **252.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 939, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3ecb2f66152486cbba86a24a6001ecf
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 939, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a3cbc4e460445cbbed2a0536a7be53f
- **254.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 951, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b780bdc5d3047b88b2c9b9574fe30c8
- **254.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 966, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4443b4fab405485f99948788711519df
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 915, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcb8c6b0553e44dca2209fc91c43fa2d
- **255.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 972, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0677a197fe19413cba022fe558c11010
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 968, "y": 394}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6f1c785e87c44b89b119376b238625d
- **256.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 956, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: f93de312c09b48b19627072dba5a6b0b
- **256.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 956, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21ded44f14d04becb715ef17ac3de480
- **257.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [956, 390], "release_at_end": false, "star; refs: 3a9b224e24c54d34a5ac39b6130c9280
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5144; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 956, "y": 390}, {"buttons": [], "duratio; visual=unclear; refs: 142fc7f5d1014f54aa594b69ad43a9c1
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 960, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bb19d417e264865aebb9db618ce67fd
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 885, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36ea422a3636412d8d9c30ce8ef70566
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c3f1fccebc348df9cefc386bbc039a8
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 366}, {"buttons": ["left"], "duratio; visual=unclear; refs: 72b3f591dde2483caa760414dbf03c35
- **259.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [900, 366], "release_at_end": false, "star; refs: 7b2eb03eb535421291393a815afa81a7
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 915, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: eac86618f1f8410c9b8d0c5ddf561f8d
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 919, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14c0a596e0bc4b389db4471ebd00da6c
- **261.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 314}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e12f42ad6ad45cab31019c0d6d331c6
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 935, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b38d3a12ed84012b63c3dfbf20cf1a5
- **262.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 253}, {"buttons": [], "duration_ms":; visual=unclear; refs: da98c53a10eb48f2a4dd13c5f735ef5b
- **262.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 927, "y": 289}, {"buttons": [], "duration_ms":; visual=unclear; refs: d86383c0144b45149afb9c336cf498de
- **262.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 955, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d0a58d852784f1eab668c3d6f46d55d
- **263.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 981, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4df101b35924b21b1c9cc95651aff0a
- **263.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1006, "y": 400}, {"buttons": [], "duration_ms"; visual=unclear; refs: ad34eee900394809b1ffcc3c89dd04ac
- **264.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1006, "y": 400}, {"buttons": [], "duration_ms"; visual=unclear; refs: a8a24fa181374928a21c763e2522a2d1
- **264.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1006, 400], "release_at_end": false, "sta; refs: f6f31c29e4134df5af15b315a52dcd20
- **264.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1006, "y": 400}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 264.8s; refs: 47139e8f66464bddbb8d4760c7f25081, 89b98d284d6e491892e90c4c2a78f8b1
- **265.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 999, "y": 394}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd159cfd8373429695c317f46e2e56b7
- **265.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1032, "y": 388}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5041e97758164a8eb7ded9b9f34f6bdd
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1025, "y": 319}, {"buttons": [], "duration_ms"; visual=unclear; refs: 89f6e1a2d12c4127a72f423fb11ad904
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 921, "y": 301}, {"buttons": [], "duration_ms":; visual=unclear; refs: 364f7d17f5664334a27e6051485687cf
- **268.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 521, "y": 290}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2283ca8f21cd4cb98c4961394309490a
- **268.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 472, "y": 276}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98a6e6ed25124fb5a888028cd5013926
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 421, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: bea0529d154c489f923422d90c42e635
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 427, "y": 248}, {"buttons": ["left"], "duratio; visual=unclear; refs: 2fe0e986d3774167846f148a575e0333
- **269.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [449, 252], "release_at_end": false, "star; refs: d40ce25b13184b2b88d1cc52440741e7
- **269.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 427, "y": 251}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5ed8d899a294457b1f44717acd01ac6
- **270.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 417, "y": 263}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26ca9b5698b748c8b93e33c21c9bb447
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 416, "y": 266}, {"buttons": [], "duration_ms":; visual=unclear; refs: df6251497ae44bfe85ba997d54507e10
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 456, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e7698d7a32b4b068a013421707ebcf4
- **271.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 400, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6271bbf982094b3282b673c8a60f754d
- **271.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 421, "y": 260}, {"buttons": [], "duration_ms":; visual=unclear; refs: 272a5c70079b4bfc9de45d01c8741837
- **272.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 263b0301421344bebe7d1176d594922e
- **272.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["middle"], "keys": [], "mouse_endpoint": [185, 171], "release_at_end": false, "st; refs: ac3261c9ad6346d381778d794199d7ac
- **272.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 369, "y": 241}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fe07cb19eee499586c0e688bd35f7de
- **273.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5460; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 376, "y": 251}, {"buttons": [], "duratio; visual=unclear; refs: 88296920697c4c479dd834baf188faa8
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 388, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92ba94aa630b4c21bfaae639b2ea7460
- **275.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5504; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 447, "y": 373}, {"buttons": ["left"], "d; visual=unclear; refs: c418903c77724657869875cc78e234e1
- **275.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [458, 15], "release_at_end": false, "start; refs: c25096a6b0d64a94b869db58cb4a0763
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5508; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 441, "y": 358}, {"buttons": ["left"], "d; visual=unclear; refs: bae44493c47546fe9d8647395f4b16d2
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 440, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: f746a12bcb0e4234b4df129014563901
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcb5639dcde642f8ba160a737f66927d
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: b48eb56501544843b53758fe4b0a32ac
- **277.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 495b0befa8af4acda70f49e3d795c302
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 379, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3a77d71021c4ab9bcc228c3679a37ad
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7203c47eaa945a2b0648b4093129749
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43195f9a331d49cc8a26ee1120733a72
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 352, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 765fa7198b454d05b687bfb72eae3f09
- **279.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 352, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4c8ace413d74b9b888dced6659ff353
- **279.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [352, 472], "release_at_end": false, "star; refs: 61d9b6694f91403b8a8cca53e444a2f9
- **279.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 352, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 675fe45b97374d938868e79c3e032cd5
- **279.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 353, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31e148b5b0c445ebbe713dc7789ba731
- **280.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 457, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a4baac922b545d88ac6a9265df0be7e
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 925, "y": 207}, {"buttons": [], "duration_ms":; visual=unclear; refs: c609b9b1bf8b4181ba1bc725af846550
- **281.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 939, "y": 200}, {"buttons": [], "duration_ms":; visual=unclear; refs: aad5942a80564a6d946497bdd4bedfa2
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 956, "y": 200}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf37dd6ff3474f0f9bcfd3e39195d479
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 955, "y": 200}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c7bdb736d654c24a51bf3503cd3139c
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 955, "y": 200}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe72cf4299e04cf6a1b2b8937fe8ee9e
- **283.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [955, 200], "release_at_end": false, "star; refs: efba6a14ecd34531993f1324c8bfad93
- **283.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 962, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b98570fb61e471c8f29b6cb602422b7
- **283.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 983, "y": 187}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2967b42a615343a88828b20d0ae61d44
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 991, "y": 187}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3ec8a8d97544dd2b6472957dd226a1f
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 984, "y": 194}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6536d645fcc04f7da2d86219705c2c59
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 981, "y": 194}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3030bd912ce44335ab8a0aec69603b28
- **285.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 966, "y": 198}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02dd307edfd84e7b8b6e2914836d629c
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5716; action={"params": {"dy": -2, "x": 966, "y": 198}, "tool": "scroll"}; visual=unclear; refs: 6726caf1a9ee4a55a47f806bb70c1201
- **286.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [966, 198], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 545b988100b049979eb9d9653ea0489a
- **286.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 27f366db2f8e4e59a3511ff495b0fd95
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 967, "y": 199}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b751f4d414f4990959d6703e7280aa6
- **286.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 88bf107636304c4c9df50fb7a67e35b2
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 968, "y": 203}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77c4513e20ba499eb664375340fe2fe8
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 980, "y": 220}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0267627015aa419bb1a11dab3a1cb8ec
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 980, "y": 220}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 289.6s; refs: b4e8a36f4a78441eb416128d2f2488f8, 304ca758a79c41b294be0d482b83ce6a, 9342c2482bc245d5a775951b0f8a6664, +1 trace refs
- **290.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 981, "y": 220}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9638616e9c204aeabff6a01a03bb93f9
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5828; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 985, "y": 220}, {"buttons": ["left"], "d; visual=unclear; repeated 14 times through 297.4s; refs: 387879912702471597e1b51e76d7927d, a7ed45d2f381492e9c90b92ff8c7a1cc, 61cafee32b8141298628f1fb80acc189, +11 trace refs
- **291.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [985, 220], "release_at_end": false, "star; refs: 69d3d78193cc4d80803a7a8caa1611ef
- **294.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 95104c309b1d4c4d88faebd8595cbdd2
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8321bdbc7164d2c8a066c73f8a2e8d2
- **294.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fdaf64550246498da7fb7e75f75e8af7
- **295.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54ef756baf804da58677ffca6cc2f1b3
- **295.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a2386f5e79e54d8aaa66db732d723b32
- **295.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 320dc7768fa5488090a697182ff5a217
- **296.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae59e4ae1a304c4089162301b4ec74a7
- **297.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bcd0c7b399e46f586bd7bedcb45ae2f
- **298.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d3e38606036e4375b62c1aaa29fb267f
- **298.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5976; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 985, "y": 220}, {"buttons": ["left"], "d; visual=unclear; refs: 2068f14c106f41fd9b2d6235e1ca8c69
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2324df9e7ca4bcc9f2e3b7c01018748
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 985, "y": 220}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 299.6s; refs: 3bd05b207b2c4372b13bb94794f12f01, 56e90fb7ae194f90b27cbaaeb4a0f339
- **327.14s | G4** Inputs released during interruption; refs: 54e60f4cf5c942898434b4caeae3a44a

### blarglike — lumine2_four_games_300_seed67_force15_matched_02_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 5.8s; refs: 9fe95ae389fd46908b65d92afd095afe, 49f0bb2fc0da4e2e8074bae193395873, 9fca8d46836947169700175d89f3892f, +11 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8348262f736640839613471ef8b0b753
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 4bacb0797b3c438ebd1ef6136af5ea98
- **7.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1138e12d8b284732ac5c8ab3270124d9
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 12.0s; refs: 73f562e7e04d4b01905f58707e552f78, 3210604c8a614582a88b6579fefaa450, 543d14509e604ce6af5e58011f60d806, +10 trace refs
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: c74d0b4c483f4b4a86efef5112ce2c34
- **13.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 7151ec09bdfe4ff5a39299eec45473db
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 7bfb3e3e5ae644fea4ab28e5745574fc
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 21 times through 22.8s; refs: ad6a5a0fcd6c419aa1348c931722d880, f3ca21af1b8a4d6e89041a1f696ada2d, 59890af5d221413198641c63a7bb5061, +18 trace refs
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9136a76d4061450c98500f24bbbb6dcc
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 633, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3787795425e94191af87cd5e1b955ae6
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 514, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4499bae1e3ae4172b1f74358c46c16de
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 421, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a443b90dedf449bbda1a46be9aecb8d
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 392, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cb71853d86546f5bc255a751d8b0506
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 174, "y": 782}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f5a7a4010c4453c9bc7025d86236ac5
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 125, "y": 775}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6df35dd338fb4f78b3d16b137a9e226f
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 142, "y": 774}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e1d11fe839a43e0aef838046f7b2151
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:560; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 142, "y": 774}, {"buttons": ["left"], "d; visual=unclear; refs: bb6ce8f02ef0455ca78138abdcf5fb1d
- **28.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [142, 774], "release_at_end": false, "star; refs: 49d50c74d3a54be3b9496b0e13360850
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 114, "y": 781}, {"buttons": [], "duration_ms":; visual=unclear; refs: b019880b6bb84d5d8b43f78dd65aa0ff
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 759}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1d1f6f234da3447ebb775c010d958fe7
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 41, "y": 756}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1802c38e52f24628bdce88bccb147cda
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 41, "y": 756}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 29.8s; refs: 039501bde4594274a636b686096e90da, 5d0cc1bb00e34e2cb01d20d22a052a0c
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 59, "y": 763}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d202c6fdfbb8429b8d6d1594cf5df122
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 52, "y": 763}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2851236223ff4b0899befcd191adba8e
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 51, "y": 763}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 161084bbe96c4620b6543b0f15ca44e8
- **31.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [47, 763], "release_at_end": false, "start; refs: 92d9e3e837ad4d7291340c029f33071b
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:628; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 52, "y": 757}, {"buttons": [], "duration; visual=unclear; refs: dbad47dfbe544d81bc4e6f95ea78591f
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 76, "y": 719}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 783a5b8f386c48d89d14b929ce5d6f8a
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 192, "y": 533}, {"buttons": [], "durati; visual=unclear; refs: 5eec82d2d7324bd5815bda5179fd5520
- **33.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [192, 533], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 36252d0ec5f8461a8b35d7336c3b0ce4
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 192, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 38.0s; refs: 12b7b8e818e04e17871970de17715f1d, 2261ecc35d1346c5bca981e5846ec71d, d17aaabad31c4b689e17bc95f7266ffb, +10 trace refs
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 171, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed0c36e055c44accb608ac2df5de62e9
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 170, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8360a3e39d2e452081fc71197570e21e
- **40.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [166, 541], "release_at_end": false, "star; refs: 7bd5c85dac574640afaeb4945b5bb694
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 170, "y": 541}, {"buttons": ["left"], "d; visual=unclear; refs: d73546cb3c6d4078bbf84fc1cdd0918b
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 191, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30f8371b0b2b427c860adb4eab203a19
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 233, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: afd4295a9b9a40e5802a5e9f7bfb9afd
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:832; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 233, "y": 543}, {"buttons": ["left"], "d; visual=unclear; refs: c5cd514231bc493bb4785a732254786d
- **41.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [233, 543], "release_at_end": false, "star; refs: 3d6f502823354dfd9aa2b636353747a9
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 236, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 87651b3b10694b289b223d7bbefebf38
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1765773bcef24f21b966eb9b6ccefca9
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:852; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 264, "y": 536}, {"buttons": ["left"], "d; visual=unclear; refs: 3459dc6d8c134136a0e143a9d663e72e
- **43.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [264, 536], "release_at_end": false, "star; refs: ac549ae022994ed7889dd642a69918ee
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 43.4s; refs: 4a6f6db824af45b483fbd2d8b62083db, a9d80e013b2148538696d00efa0c01d9
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 236, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2033989649e4a5d8d2cc085cd66f81b
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94351a6183f24742be982baba187b7b2
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c39661ec5c6451ebe451cf822abf094
- **45.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [222, 547], "release_at_end": false, "start_f; refs: d67ffd9bd5cc42818be6852c3f12fddf
- **45.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 02c05ee03ad64f5d93f906af2294bf2f
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 46.8s; refs: b5d6a848a7ad4b44ae9f974549e0abda, b271086303c2488594b111978c8dc0d5, 9e88b282a85e418fa8aa43a6edbe11f0
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 30071ce0a9e1475e9320067f076117d6
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 197, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97fa7858ac924e9cade9e160975423ce
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 129, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 628f914105e04923830c2185d66baf83
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3b56e91fa6f48babefefca1c93049ee
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: e12ddb3d52664674bc939da2643e3154
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5324a0e3124d4d299a2c0150e8221b79
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 522}, {"buttons": ["left"], "duratio; visual=unclear; refs: cd3c684993cc4022961e9fb4127e9a6f
- **49.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [115, 522], "release_at_end": false, "star; refs: a6ee9a322aa24a09aa7bb8386be848e1
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5848ac7c233b4b6c96a82d97bc98caab
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 118, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b855dfc44964ad3b81137c45def271e
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: a80093b0dea146c6afebb90cc06243a0
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 123, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcd8250d67324e5db383c4fee0a3b869
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 124, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82780a5795bf4eceab23d188aeecfccf
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 129, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: 9d55c486ae844c1bbf0f825ea2ff418e
- **53.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [133, 525], "release_at_end": false, "start_f; refs: e737ebc6301a40cda9c76628c0e53a6a
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 129, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: 9bd24a7ddd694d4a887146490b06010a
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 130, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: 82f68e718f02443f92ed3cf9d0115c44
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 130, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: e29c78f96af740afaa41d7de7e57762e
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 130, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: ee49a6c0dc3b41949854fccbca82e74e
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 130, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 504fe52b666e431aa07eda4fdea25ee2
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: f82c9bfcc0554eab81a064a81bbffae4
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 131, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: bb68ecd670f74d169d68296fbc74d5f3
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 132, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09788da3a36143338fe4cabbb0b81a9a
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 133, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 736acbad9cae46c1bec2ffd4f78526ab
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 133, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 59.6s; refs: 0950519cc4474200a32a53e5eaeb294c, 9d40f956b834496f991f93e868385b1b, c94119d990d14ebe81d0d892717f7d8e, +3 trace refs
- **60.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 132, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c812aa956374c828c85d98d76ffcbdb
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 132, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 63.2s; refs: 6576d7f346aa433fba1dd8f649757bcc, d273e224a34344cfb3b21c3ca4601763, abc5aa6426fc4e7ca57f84458bc25007, +5 trace refs
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 857d1938fb26454293bc8889e661dbdf
- **64.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 65.8s; refs: 5368c057f8ad4309ac0280bc88f36264, 85f4d9d56f0348a081a23b9d21b2dd78, 41080a35895c4761972c820f2dcdf901, +1 trace refs
- **66.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 545818d0f56f4dedbbb2f09379279c78
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 68.2s; refs: 09c1d85c1356476faa2bd524e80ba2b4, b90ad4dd17274cefb39a5712ee9d3de0, b84095b662734fd3b71acbcf089f2b13, +2 trace refs
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48486bc7f64b4b7a9e855038028617e8
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: cef80ecee06142dbbda1f446430b9b07
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 70.6s; refs: c1df5d3e5ede4cf5a350ae41e6b8a847, 2a6c6f87eeb24ffb9acf8580af187d83, c9835f62cee54925b0a667d31d41169a, +1 trace refs
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 2b2d79bdd65e4519a9c81fb5e66f4c69
- **72.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [131, 521], "release_at_end": false, "start_f; refs: b17dfc415e03452aa56272e75d9be554
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 2cbef22b86fb46d39df8ce143f595b7c
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 73.2s; refs: e446903b4d71422aabe1f7571509cfd9, ca901f3128c147e796fca9813cb9b53e, 23e25eff803048e9a0bb8af41c532930
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc0cd4f581af4bf589bfd19a737f2af6
- **74.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [131, 521], "release_at_end": false, "start_f; refs: dc30398293764bafa2d8f28010d1e988
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 3ce3d05ca2064501ac9a065bb97619ed
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: de88c7e4e68e48418638ebfc88b09cb9
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: d6c056ef454c422b8b8f81d25cefd6cf
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6930b343e3824f3cb7975acd16c67a98
- **76.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d9f9950ce4b94c7a80424c4f9933bd34
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 55b3853d63bd4a02beaf28f81de77c5a
- **76.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f96a1a49226f496daacb2ca9e5c05412
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 77.0s; refs: 3ed219c46f944cb9bca2e37ea66f9db1, 877984d2dc8e43119533c347215ea981, 1014d08387064e2faa07c0459f5f6709
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 131, "y": 521}, {"buttons": [], "durati; visual=unclear; refs: a21a1901305247929f4f77e9a66be7b6
- **78.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [131, 521], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: bacdee82d4914f279460eabb183fc877
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 78.6s; refs: 333a87ba692340208d0827ef1116cccc, affefa8ff81d41a1880fc309038c9cbb
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: d03d4b8afbbe4ceaae66924d71df3095
- **79.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [131, 521], "release_at_end": false, "start_f; refs: 99c4a4a066db4e2684638c11db406a98
- **80.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b36c5878cb124625876f0dd228cceb6a
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 150a990e9b3b440db32334063205bb76
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22c85f49d706458296ca41df4a66c9b8
- **80.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 1ff35abb9f3b4982bd7d00b8b98f81aa
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f1dfe774f174d7fa38779f70c8f32cb
- **81.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf34a4ef92a1466cb02c3fd5e0fcba7d
- **81.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 92f1209cb0b64e91bb0bfd2e1ba43f70
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: eedbd2cd555147fd8402a2bd413507eb
- **82.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 398a7abc887345469ea7681715a159f7
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 146e6f2656b248fab15de4d7dde5be45
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc55bff79cf949018a012c2a6c06f04c
- **83.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 59d09c77f4e74ff7a90ec3bdbbe27e4b
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6885d1353b5c408785d017398a1bc443
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 131, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 1a86ac3a60b748b1988dfc2aca208019
- **85.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 87.8s; refs: 128fb99692484f32acf21a534b25ad28, 38875c2c889a48faad5e6f90ae66de08, 445854e55b064d28a5753c107e3a142e, +5 trace refs
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 96, "y": 507}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7789c613c6b14b76ac85c80f1e7e91f9
- **89.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 10, "y": 475}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9094ea57d37542eca057ae08b259b2cf
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 8e152346cf524f40b11cec16cc78d2fa
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 38, "y": 437}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b392596aa90f4a49bb971f624bcac706
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba8450aaf15e4834890210bddb7643f5
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 173, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 722559d3f17b453cb4ef3e5816064070
- **91.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 443, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 92.8s; refs: 79a6e6de1a0c49ab91488555b6cd99f1, 1eb382c52a5b44f994cec2eb82742efa, 13186c8d28624472bda62bc866066311, +2 trace refs
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1872; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 443, "y": 474}, {"buttons": ["left"], "d; visual=unclear; refs: 6fc836bc45984dad8f784f40a6356a0c
- **93.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [443, 474], "release_at_end": false, "star; refs: 7a59fabfdaeb46558784c9663950cfee
- **94.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e87d5252285740538f982298f381a593
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 443, "y": 481}, {"buttons": ["left"], "d; visual=unclear; refs: 6bb7f70feba448bd8b91cfb271d9435c
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a77cad6e58434a63b164a56fabf95f92
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1888; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 443, "y": 492}, {"buttons": ["left"], "d; visual=unclear; refs: 9db93fbfe6624dc4a1e9ea778ed3c1c8
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1896; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 443, "y": 492}, {"buttons": ["left"], "d; visual=unclear; refs: f07ac4c03747463f9e74b4371449b88a
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 443, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 96.8s; refs: 253d3c9ed25c45b4bd03392a737f9be5, bae71ed86a324fc6aaf1e67a9b24a0fc, abe10de97d714002b1f4f5610c0cf7a6, +2 trace refs
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 443, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 7c75c721bfb04a23aef177ceaba5d778
- **98.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [443, 492], "release_at_end": false, "start_f; refs: b76eea0727e74cd580a2c2c4c02b031d
- **98.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0380d75397eb4c5198416d1569d7babe
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 443, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: c93d5cc435df4cd28c145554ad7cd3d1
- **99.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60605790dbf44ecda412fc93b0ef9491
- **99.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 443, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 22 times through 107.8s; refs: a10b5f60e9a546ba895e8d46218396ad, cb140f97b67b46fcade3d52f39c097dd, 1708ee9c96314f359a8f420595a54047, +19 trace refs
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 486, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: c737007bcb094a98a6fb771fb09f3e55
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 487, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71302fe7e7ef4da48b61b63f61617484
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 487, "y": 465}, {"buttons": ["left"], "duratio; visual=unclear; refs: 617668a60b42414c96c9fdc068987832
- **109.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [487, 465], "release_at_end": false, "star; refs: 8de90c2d87364dc880905f1f48f67486
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 458, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f4ff2bfe18241bb8bf91fa8f9453386
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 278, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: dee8d3429ff34ed69887dcb04e417212
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 278, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f4bdfd30f78436b9a6c266858eaae62
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 278, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: a92c0fe483fb4d80be3151828900ed70
- **111.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [278, 443], "release_at_end": false, "star; refs: 41697f98e2a74add94ff9d2563c1a1c4
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2236; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 278, "y": 443}, {"buttons": ["left"], "d; visual=unclear; refs: f75a6f6649154bfd8b6072ce9633d105
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 278, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 112.6s; refs: 148a6191db544d1c9f73d49303eeb913, b8eca20fac2948dbbad6acdef3ecc414
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 302, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44bb5339bc0f45d59b97824d94dd79fc
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 331, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cc44726668949d690e4acc8af61f50c
- **114.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 331, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 963204d7c74d4094b9715b056098c973
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 310, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba662ba9253d410284ece70a0fa8222a
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 310, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ecc0410c43a4ca2853627a64200b4e8
- **115.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [310, 419], "release_at_end": false, "start_f; refs: ba6cd139d9d04b5fa17046fd3a38f263
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 310, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 116.2s; refs: 2e29651f41c6443f9ad5366f4b5bd76b, f94cae0626e4450ab3ed0d66b9eb4d56, e6982f69503c4652a4019916aeda2d19
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 400}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d449f531fcc4beb9f955c420829a9bc
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 302, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5288ea47f5a47d2969f376a1f8b2d38
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 302, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 261f758f376e40a1ab11fed457e29fc9
- **118.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2376; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 302, "y": 375}, {"buttons": ["left"], "d; visual=unclear; refs: 869e9cb093f04fcc97cfd645be838fdf
- **119.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [302, 375], "release_at_end": false, "star; refs: da0d8dc74472489ea86c21f85e059a76
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7b5af8ade3a4f21ac53b8795d9ca85e
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2275896f6544918a73ec08f65519e88
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": ["left"], "duratio; visual=unclear; refs: 1aa737dfc5d44356b6b0d4263b93b6ef
- **120.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [326, 393], "release_at_end": false, "star; refs: 3bd212aa43cd4ac6bad39e647486fd97
- **120.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 122.2s; refs: a1896d0c6d4846b9b40a099b7c542307, 1d77d371d2aa4b4facae00ebaed0ad72, 4bbf3db5033743e7a3fbdc931cd8fdff, +2 trace refs
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: d93b0d3b727d43edb284cf61b7b1c29b
- **123.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [326, 393], "release_at_end": false, "sta; refs: bea6c7fba9e045c2b2db015dbdcc96e2
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2464; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": [], "durati; visual=unclear; refs: c08fe13e1cc44439827609386766b0f5
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 131.6s; refs: 17d6a7839cc844e5b5ceb1bddfc2a149, 71e7b9f3c10a44769a8c7b54ddad1dcd, b6b502e95d3341b595d9fd261fcd4b0a, +16 trace refs
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0633954b134743a4baf345416b185488
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd9604338c814fbe87d89d340bfff20d
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 231, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cb0c4d76b67474db166cc499d7ab2ee
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 231, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb776f98dd9044ea92f04e0cc4aff051
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 245, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 009122e8725d495b8efa74d37288c721
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 245, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc9c590b957f4b16aada1f9030be05e0
- **134.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 245, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 401f0403627442daab813d710a09f348
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 245, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: b90e45258bb14ea3b236e1cd60f8d9f0
- **135.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [245, 388], "release_at_end": false, "star; refs: 78425e5005964253873355941d3b8efe
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 245, "y": 388}, {"buttons": [], "duratio; visual=unclear; refs: 79f7d4dab47d4225953c24df569af207
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6afe6452745546a9a03303c8bac041ac
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 75da7224e1cd4cdea87747a9d0c89c17
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 245, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9788cc4c07d842deae370e1cfb9d11c5
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 224, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: 383939d44b394078809b872b0287415e
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 212, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8dfb850ea3994c9dba3fd55c68ef3e2e
- **138.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 212, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 153.2s; refs: aa7b1ddeb22540daa40af96b1a176246, 96560ab335db495a9a5b448d657ecf53, cb588ae177f64a44b0f59fa3a51e469e, +34 trace refs
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 219, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2781ad7498a407a8b45ec9bc35718e0
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf05dee1ac8f4c42ba4ed121b7aa986e
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 160.6s; refs: 308a6ce850934f088cb29dcae27ae670, 49fcd47078ce411b8d38a03ea339dd8f, b50a998370e3423e82315bcd8c7df63a, +10 trace refs
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 223, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38bbcfdf9d854b5e9761b5930681d521
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 288, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29995bcf5a1d4ab48be11a0c1b8553ef
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 184, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: e26b7c1ab77b4415a4e0b67c3927205d
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 361}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f123bfe48e245c1ba73da817888e1d6
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 361}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 163.0s; refs: 0cfdb65c657144cfb7fe315035a88ae5, dc6ec321b55c467984482cbbdf821812
- **163.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 209, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18ea4bec7ba043b08d413e3b4dbeaff4
- **163.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [192, 356], "release_at_end": false, "start_f; refs: 0656ae0cb36144b7ae3f4a6fc783c0cd
- **164.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ba35b4e018d145f38394d506b08b2873
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 208, "y": 360}, {"buttons": [], "duration_m; visual=unclear; refs: f10be74d7e14401cbbaea64bfd8a77a1
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d9902fb66a941b191a7eb2bc93bc5ca
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 208, "y": 360}, {"buttons": [], "duration_m; visual=unclear; refs: fdf3908fabb84a5697f26041f48bf2f7
- **165.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4c49fea6ddd34c2293e4e16c9e504707
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 194, "y": 357}, {"buttons": [], "duration_m; visual=unclear; refs: 5882f94db1fb4cdd86149ba730f1b9c1
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6e27fe7841b4d1086f95cc07cc9f236
- **165.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ea031a840d9a4dbfb239d261c9de6566
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 180, "y": 354}, {"buttons": [], "duration_m; visual=unclear; refs: e7ff7dad6d294267ad045fea0d1e6a38
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 778f370a6ec84393972db3e390cfa95c
- **166.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3320; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 180, "y": 354}, {"buttons": ["left"], "d; visual=unclear; refs: 7277154b077c43dc84ecacdf8e3fd8f1
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 166, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: 768323be7de94fe1b98d98424b8f9e8e
- **167.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 92, "y": 294}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2551ccb7d9844f31b5bda61fe5f480d0
- **168.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 71, "y": 291}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 338753f6c035448497f76d75214170a4
- **168.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 53, "y": 290}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0595b73091c443c5b11f2719f8f70e8e
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 278}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 995b222d5dd044b7af974ab27c6d33ef
- **169.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 3, "y": 257}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 5e0a2890faec4f68bd83b95cd175119d
- **169.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 11, "y": 250}, {"buttons": [], "duration_ms": ; visual=unclear; refs: add612db7d6540b9b29fd2676b376870
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 11, "y": 250}, {"buttons": ["left"], "du; visual=unclear; refs: bb407b5368374885964d23738058fd93
- **170.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [11, 250], "release_at_end": false, "start; refs: 2515d5456348417dae683a886f760d21
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 11, "y": 250}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 171.0s; refs: 93e22874bfae453285f6c1b89b14c874, 554dd372b6bc4d969ad75b193719593f
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 103, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 046e1c6c38064fcc92021105d8fe30cd
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 167, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f42d353b75941518d1839520af7af80
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 153, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: d378502e61a64413abe4c1f39447198b
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 146, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07bf11850b6746648c447866952e2f41
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 146, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34f4336aab39484faaa0241208a32a7d
- **174.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 154, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb2354a628c8455ca930a291079c6507
- **174.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 194, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0e6fb09ee5c4073a86b7eb3ac1a6c66
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 226, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2012bc3984f34eea9d8a7a26405ed562
- **175.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 226, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e99f0ac816c4dc79fce26fef47b2045
- **175.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [226, 288], "release_at_end": false, "star; refs: d266acc465154b1382149c1a2fea1725
- **175.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3512; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 226, "y": 288}, {"buttons": [], "duratio; visual=unclear; refs: 8f103c5987434ce3ab93640abc03038d
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 226, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 176.4s; refs: f7193817ba584ef4b4ad6632700d7884, e43cf75851024d79ab8d3a18c17f73c5
- **176.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 223, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73931960db5944b4ae7535594add41a3
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02ab3eeabad24956b07dfb25e0b8ec15
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2c708fcbe8c42e6a5577abb808dfa7f
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 179.2s; refs: c886c518fd6e4f12a603d9cbc9cce071, 76fb45ecf22744ed9a54a9f9080e7482, 0ec400460e5141de8ee643107bc97c72, +1 trace refs
- **180.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 223, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57021b6a42c84cfdba79f2b8ca49beb9
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 234, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cd90902c0d146a089ee2f2383061853
- **181.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 234, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 181.8s; refs: ccf61fd828a74621a505baebdaa92d19, 1f741080b0854ac0af580640a1d3b817, 5bf39c4b09ce4400b389e1713542779f
- **182.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 234, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; refs: 053434ad051e4f1bbff655e284ec41b8
- **182.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [234, 272], "release_at_end": false, "star; refs: f0163775022344f8b4cc3a470dc6426e
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 234, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 183.0s; refs: 3ab550c1650043199273b4de171c305f, a711def6d02c495ca5887a0020760528
- **183.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 223, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3adacdbc0e3446088d56af1f7b596f6a
- **183.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 220, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: e00f84add629457d8736a139284dff41
- **184.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 220, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 185.4s; refs: 866d022bb3f84a2d86831a33e1d34787, 082d045046df41bc9617905080fee5ad, 78c8ef6bc6974cc0a620e70e3f25718c, +1 trace refs
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 219, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb91650ed19243b5b12e424d69a77034
- **186.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 219, "y": 281}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cd31f216a074a8d8444c878adc72f60
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 219, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f1bbd14b38f410b84eadb1d958e0dcb
- **187.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ed76687689c46ca806f749b5544d9ad
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 189.6s; refs: 46070ca0e733420ca80eb08b7dfa20d9, 5d19cbe62f62464c82555844a72bbb6f, 0a949f2b22c547f18be95deffdcea310, +2 trace refs
- **190.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 221, "y": 309}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6fa1e5cf29d404ab693338c7042d571
- **190.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 224, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c5d5b82f828429694102d4c1a41eb04
- **190.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce5009cdfaea455e9c041127236fe6f8
- **191.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 228, "y": 368}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8218721d4634432ea127048bd6b99777
- **191.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 236, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb7fdd364ad748f1b1bb9d39af096c34
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3852; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 305}, {"buttons": [], "duratio; visual=unclear; refs: ed126c84577a4dcebb56833786a31da7
- **193.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [275, 305], "release_at_end": false, "star; refs: 78dd6dfb7dc144f783b91252b15a992b
- **193.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5276036a24ff4c99824bf9595d7f206b
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49da639ba70b40db87c4eb13987ecd03
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 195.0s; refs: 7d62acbc419f40f6bde7f5bc275a3e5b, 3fcff21a8e094399a104eeac40b80c4f, 79f185faea27441aa0a7a612f0cdc823, +1 trace refs
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: 039c396de39246d39486ed875d7fe8f3
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3924; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 261, "y": 284}, {"buttons": ["left"], "d; visual=unclear; refs: b6b6874f60284d6cbdf936b520d0c278
- **196.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [261, 284], "release_at_end": false, "star; refs: 3def7b8c174b4d65b4d2ac7b84a20418
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 257, "y": 269}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7288d4b52264e36ab027a997dc1f928
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 256, "y": 263}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c2740bf79654813b629d95cfd949e02
- **197.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [252, 241], "release_at_end": false, "star; refs: 075e4b5598c5474eb04c3f28a7d4166a
- **198.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 08d77280d1b64ccbb0e4cb3f82d00492
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3960; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 260, "y": 275}, {"buttons": ["left"], "d; visual=unclear; refs: 3a8a45acbcd94f3e8c29b4a00bf83ac0
- **198.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d9c1a2d029b429ab4999726f0c6b03e
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5508277b3bf2451d99fa6b980d816d94
- **199.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3980; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 261, "y": 282}, {"buttons": ["left"], "d; visual=unclear; refs: cecd7a816c1b4b77bd22c39947309a15
- **199.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [261, 282], "release_at_end": false, "star; refs: 8842a2e8c8ea46ee8ac1354cf19ea06b
- **199.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7bddb2b37b245b9858af8c52ba1d441
- **199.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36137770b7ee4efa9670500581b6a0f7
- **200.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 264, "y": 270}, {"buttons": ["left"], "d; visual=unclear; refs: 981c0fa0bd0540ddacfe1a812867de06
- **200.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [264, 270], "release_at_end": false, "star; refs: 0abff8b3c6f546b287ff3ef959fef5e6
- **200.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 256}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd646369a73340ed9590dbf78e6743dc
- **200.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 241}, {"buttons": [], "duration_ms":; visual=unclear; refs: be08a41603ad4c349aab897c8dbbb328
- **201.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 241}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce9da3d8fec04b1d9faa3044b2d4e08d
- **201.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 226}, {"buttons": [], "duration_ms":; visual=unclear; refs: db7b4a9287d74fae852a74ce76822209
- **202.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4052; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 261, "y": 151}, {"buttons": ["left"], "d; visual=unclear; refs: d9f2904426b742d4a35846a347b92d8e
- **203.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [261, 147], "release_at_end": false, "star; refs: e315eff10ee24feabb5d0bb2d3ec7bb1
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 151}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8931cd7b1a594d4d8637e0e347f02159
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 152}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbe80328f74c4245bb76f9fbc7e59546
- **203.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 159}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ec7f5fdb4644834bfb6e08c6177496a
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 275, "y": 194}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 209.8s; refs: 2d71f92508144f87902862f91e965a32, caa7278fab394aeaa0ef8d3c67430f3f, 832c12f4ceb540b6a4d830f35f264d52, +11 trace refs
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4228; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 194}, {"buttons": ["left"], "d; visual=unclear; repeated 8 times through 214.8s; refs: 0ec09b28e63c41c6a9c53e3fa87c66a3, 0dd3cf32cb734631afce7da44cac06ce, f33eeea5ab8a46fda946939f4afddd23, +5 trace refs
- **211.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [275, 194], "release_at_end": false, "star; refs: fcf0a9ea844c4f33bbb389145ceb3e7f
- **212.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d4331924b491447cbf2246365c30cfae
- **212.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c9bd7a849e14496bb0e913def1b66b6
- **213.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 59cfa80a26c54e67b704bcba3a561834
- **213.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91ebc9d3ab7641e3adc14d12d3774471
- **214.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 977e968b8b934c6a82afa0bec1e9a1b5
- **215.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a6d1df23d8214af98ead80579cdd049c
- **215.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4300; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 188}, {"buttons": ["left"], "d; visual=unclear; refs: 7cce95ad5f9b457db63259c082ac3599
- **215.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 183eab16b2e04f18b4ac41adaa4bef15
- **215.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4316; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 181}, {"buttons": ["left"], "d; visual=unclear; refs: 0e3583d6ef07486cb259879bf49ebe2e
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 268993e35c51458fb080b60d3e4bc9f8
- **216.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8aef1391522e4f96aff58ddc84afb421
- **216.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 169}, {"buttons": ["left"], "d; visual=unclear; refs: 676a6230cb25475a848f4c488c08c829
- **216.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55955ab39e434808b3bfe61dab44a285
- **217.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b30e055f8c3f4b6ab0094297f8cb87a0
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4340; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 162}, {"buttons": ["left"], "d; visual=unclear; refs: e4ec8de99b2846098bba76adff8f7acf
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58fdf1c5e81845ad80297e1c5d58dcd9
- **217.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f5e36a0ebefb4978b55a47bbbb68eeef
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4352; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 274, "y": 158}, {"buttons": ["left"], "d; visual=unclear; refs: 4106245c5c924929b97a1670be3a9c8d
- **217.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1a559acad1f48fd84ac8f4905209688
- **218.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ffc4d1e723e54963ad39aa77e9a67a16
- **218.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4364; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 273, "y": 144}, {"buttons": ["left"], "d; visual=unclear; refs: b3480ab3bb474cd4933550049d65d695
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a19659fea51e4ec3a0d513c2cd0ac9bb
- **218.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 894c21a866c44c53b73361b7c594b7fa
- **219.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 254, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 02bea39e67bd4052b6792822c74ac116
- **219.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 919b69cfd7784beea02546733a7703d5
- **219.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5954658d6fc146aeaa5a269dc029a824
- **219.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 221.8s; refs: 42366c7766f646689a0ad0aa1c3a3b23, 603eae9900a74c03bbcac98f9b1d7bdc, 3acd9965202e40f9b4463ed916f8f458, +3 trace refs
- **222.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 54}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c784ee2977eb4ad098563eb8c1206399
- **223.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 253, "y": 58}, {"buttons": [], "duration; visual=unclear; refs: eeabb492155048218cea506301f35993
- **223.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [253, 58], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 857569b60e6e41b8bfd63d8234314ae1
- **223.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 58}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 224.0s; refs: 6c75a0ad485040c580bd6cf5f482054a, fefb443d0cd24ae29b9d53ae718919b0
- **224.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 58}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0630f9a5518e4fca94c2221c4be3a352
- **224.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [253, 58], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 67dbb5dfcb8a4bdb84f09e2177d8c113
- **224.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["left"], "x": 253, "y": 58}, {"buttons": [], "duration; visual=unclear; refs: 597c2a86c76c4694802f67421ff8eded
- **225.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 58}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 225.6s; refs: 57cfe41375c241a2bc22aed6a6193f38, ac33c45ebca7432ca7b64100bb707259
- **226.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 59}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 170b0e46a9f54d5ca88cc7e544530cf2
- **226.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 281, "y": 59}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 98da5122bc76423583cdce242652e3b2
- **226.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 267, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6dd2b85de0124c5cba285949018da8e5
- **227.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 266, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 77fd39cbe8b941cab772bc71e7d6b722
- **227.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [262, 56], "release_at_end": false, "start; refs: d9ac3bbd49524a58ad5678fdf8769787
- **228.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 76061e1245444867a93832958289956b
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4564; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 262, "y": 56}, {"buttons": ["left"], "du; visual=unclear; repeated 42 times through 246.8s; refs: 99008a7066d647b1ae7f82c8acb0f4b1, ee69e46b0f0043609f6c722c8daae633, 4c81aeb98abd4cba84eda79cead67a6d, +39 trace refs
- **228.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2fcf76c3eb24adf9a7d77b3644ac43c
- **229.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0b0a6b33ae6448aa991396fb07f9951c
- **230.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae9f87730b8d43839cbbd4dbc0ca2cc2
- **231.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8c056d6c41b04b5fa19195a869a3600f
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ecb890082d94a04a0070e19b41e13f6
- **234.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4dc0337d9d794e0b83294ba7f01fbb64
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5f0a5e829a14b4b8144c3d932c7cc9a
- **240.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 89d9f4dfb0b44981a97ec7dfe1947823
- **241.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 695a788632d94abea3f306bd657632b7
- **241.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2d2c663b5c044c0a8ccd74eea69894f9
- **242.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e3e3807d2d1459ca6c6f83501b00b5a
- **242.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c94acf8e24994782872a9b90560d259f
- **243.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6339a82e918b4840a87b9000fc3d1ad3
- **246.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbcda505d2214b6d92ffdf8e08241df9
- **246.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c61e02fcc34c4e7a9432f543088b3283
- **247.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a4d5408731ae4b1fae58ef49a2ec41e7
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 265, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0ff5671c241d4e88bcb84948258ea0da
- **248.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a5a1a4f458649a9a2fed0e9fb4b0bee
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 279, "y": 17}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 63e8f4dde74741d29a55500a2330e9b4
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 286, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: e6e3d7cc4a3147fbbebf8e29b6ee2945
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4988; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 286, "y": 0}, {"buttons": ["left"], "dur; visual=unclear; refs: 1617b0b1f2d4486bb1dc797b6a1ac50b
- **249.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [286, 0], "release_at_end": false, "start_; refs: eed214c1404d4532bc4797166cb4dea5
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 300, "y": 18}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3c10a905088042df98f38c7846e0be1a
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 39}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d2d8d1d9b0634db78781075f2bc0444b
- **250.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5008; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 319, "y": 39}, {"buttons": ["left"], "du; visual=unclear; refs: fa26d721e6794db89688455dbddf7f60
- **250.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 325, "y": 65}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3e4a17cd039d4e0a83a494ee7bf85313
- **251.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 310, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0b6c22d763c34dddb57f900c3b3df0f9
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 310, "y": 83}, {"buttons": ["left"], "duration; visual=unclear; refs: ef8de080666e4e2e9c30b4f7e626f097
- **252.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [310, 83], "release_at_end": false, "start; refs: 8a8bff72e8ad48ab9990dae0e47a5e01
- **252.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 91}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e0b6ed5412de4d98bd5b3c975ca95a65
- **252.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0925ba087810418b9ca866ee236a19ca
- **252.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5056; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": ["left"], "d; visual=unclear; refs: 1ae5f23620fa4677a31f403a0d157e5a
- **253.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: 341c0be91cac49f4ba32b36e0cf0f767
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 264, "y": 101}, {"buttons": [], "duratio; visual=unclear; refs: 5c97c2f6b8bd46f7b95d85f49c443a28
- **254.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5eecb7ab05f846b48b624695c767fb8b
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 255.0s; refs: 0fc898a83d0a45b5af9fbca02fb87b99, 0bdc1e6dda114dc6980b488e7dc9e07d
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46416b349fd14c5e9bb964f020e901ba
- **256.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e729b58e20f147ccb7f6c6c539c10ff1
- **256.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4fae82bb99b74f83b945c2d56b485f1d
- **256.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 264, "y": 101}, {"buttons": [], "duratio; visual=unclear; refs: 8d56ad0b43364a55a39c5597ab6a35f9
- **256.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 335b12d69c9a435291ae290f5e7c98d8
- **257.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 51aedc63b93a4f24b44d87bd1e433ff4
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 264, "y": 101}, {"buttons": [], "duratio; visual=unclear; refs: 072cbf4d70bc47a9bf4600305dcccc81
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d87f25949ab489ab927d5d57a7278ce
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 260.0s; refs: 775fab91a2164f649d77ec183e3df0a7, 93757f11454544319be339ea410ea60d, f4d2e5e89f9145a4b19840738f4000b0, +5 trace refs
- **261.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 264, "y": 101}, {"buttons": [], "duratio; visual=unclear; repeated 4 times through 262.8s; refs: 81072a46f8a04624bb2bcdea7841e5d3, 6cd5c99233f6431bb5fe5cdd64119af6, 6e5cddf5e3a047a48959d55cce554543, +1 trace refs
- **261.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d11e52dd2acc432ab4faac3afe2968c2
- **262.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1a66958ceb2b4ce2a3f66f7fb4d729c4
- **263.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74e7fae14f70429f83b10ef591e4666b
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 264, "y": 101}, {"buttons": [], "duratio; visual=unclear; refs: ebee1a4a2b9e429ab1af4d9b010dbe06
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 263.8s; refs: 35426cdc1ea4421bbe6a2069fe1bbd77, 7763158939f7447b8526cc8e4d08a09a
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 264, "y": 101}, {"buttons": [], "duration_; visual=unclear; refs: e9934de0a4ad40fa8fb4eb33bf714cb8
- **264.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c6131b71ccbc428bb3387ad5f19e1edf
- **264.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 270.4s; refs: 170165db1b5849228be014ab78b5240b, 685186c2f6f24b4da09c28e71b553966, facd0c3775f846c990a63c1f735e9908, +10 trace refs
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60542c9c709d43f89f998b53e5982846
- **271.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 427c4791975348f488c6291e3ab58023
- **271.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 273.4s; refs: 8a40e2bca7ca49e897b95133b87f0d9a, bd040143673845b59245d0ec4844ed67, 34f56b7861a846cd806637029103e8eb, +3 trace refs
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 264, "y": 101}, {"buttons": [], "duration_; visual=unclear; refs: 5061977069954d8bbd013f07ab028d36
- **274.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [264, 101], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 564477bb0c9f4d64ae0d6d1600dd4d23
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 281.0s; refs: 708f25f7c03c4374a870963843908a4c, 3d51686ed6304318a3e977968befd4a2, 2fd9fbe970f54913bc3fbac6bc14d632, +12 trace refs
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 115}, {"buttons": [], "duration_ms":; visual=unclear; refs: d63de7a6d52b4f949845dff0de469aa9
- **281.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 268, "y": 129}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f940a7191e9432c93dba00cd0c7a58f
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 280, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0e49042084b48fabb33ff77e4c8e95a
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffbb2bfc37284e46825264b7bd4a0a5a
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 284.6s; refs: ea720b44e8194839b563816cb17e217f, 737f317086c84fa98db230db15ed02fa, 0a8b0eeb44384d6899e5916137b3f857, +2 trace refs
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 271, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; refs: 603a9d24744249abb9bbd082af4421b4
- **285.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 271, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; refs: 149687e05b2f4c35be3386043f199eed
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 265, "y": 123}, {"buttons": [], "duration_ms":; visual=unclear; refs: ebd8353fe3bf4e8d8b7a2db2839d0f55
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 275, "y": 55}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 538dd1ddf91d4c5787cf69c0e22fa915
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 43}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ba75178b88484a81b833f727f37a7a20
- **287.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 308, "y": 43}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5ebfa9dae9c04188b91983501f31351d
- **287.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [434, 43], "release_at_end": false, "start; refs: 5aa5efa72ab44d13b01eb80ca222e02c
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5756; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 308, "y": 44}, {"buttons": ["left"], "du; visual=unclear; refs: 8dee186fa3054afc9ae81b1267e521b4
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 294, "y": 91}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 308c6a9325314f9fadde029a9a25b7b1
- **288.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5772; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 273, "y": 124}, {"buttons": ["left"], "d; visual=unclear; refs: c88f7826622b42d586a09a79ca2c40f1
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 238, "y": 163}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60d381276a20423abbb01abf0e3b3517
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5792; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 216, "y": 184}, {"buttons": [], "duratio; visual=unclear; refs: 44875e81b830475fa35a480f399ffcb9
- **290.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 185}, {"buttons": [], "duration_ms":; visual=unclear; refs: 748f7f7440454985b5a166c4a63376ed
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 203, "y": 189}, {"buttons": [], "duration_ms":; visual=unclear; refs: d5e6b1f58966458ab84a7f018f651515
- **291.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [147, 206], "release_at_end": false, "star; refs: e2f7b70d41c948f5ad795d7af71dab66
- **291.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49a55aecd8fd4879acbc3f5df69100f2
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5828; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 191, "y": 195}, {"buttons": ["left"], "d; visual=unclear; refs: 38c55c1bc1ef4d3b9ece974e964d5fec
- **291.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4c473e80aa74e04bf3ca048f7453423
- **292.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5840; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 184, "y": 207}, {"buttons": ["left"], "d; visual=unclear; refs: 726b892a57af4d3dab2bc49f6bf1ce5a
- **292.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbb65bf9d9fb4cdf8d9c845974503a35
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8d3ff1a61fa4f908da67657c16bf61f
- **294.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 178, "y": 219}, {"buttons": [], "duration_; visual=unclear; refs: c33c412d041e4fac8ee138aeffc34cc7
- **294.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [178, 219], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9cf7bbe5459d438eab3d9546a29e2d3b
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; refs: 791788d138b04b0db04dcbc6583f5a35
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f2a4addde1a4e6ab5bd2db17f18ed78
- **295.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 295.4s; refs: c15708f0fb634694b8d1de15c75abdbf, a044d58e8b614a3abc6898cea2695ead
- **295.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 178, "y": 219}, {"buttons": [], "duratio; visual=unclear; refs: f4fa0279a14b44e4ad5440e7c4e52116
- **296.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [178, 219], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 80f115cf1aa442b397a2507619aa2ef0
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 219}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 299.0s; refs: 54544254e0cf467d9cf156a3c2e6104a, 20af924cfca04890a5d5b1f802ea589d, 452e412c00104d589a36413c15ef2226, +5 trace refs
- **396.88s | G4** Inputs released during interruption; refs: 5699f9db6e834d5283d130bdca82aaf8

### cavebots — lumine2_four_games_300_seed67_force15_matched_02_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 3.4s; refs: c41d146ba2c842b79b9e894bc82727ae, f096f3fc950a47b78bd841d0f9e49b8d, 8e7e49a06a2b4d629aa0255a01d79f36, +5 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d38a28436c9845b8bf9516badbe85bb3
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 131ed65818b8462fb41e4725b7e233e0
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8e9b01dbb9c40aba938cbb843c2ac05
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 347c236a193b4525a6bbba2e547102b3
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: af04962189a5446eb33663c29131ad04
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15f9c96822b94437a8ccef2267b5fe30
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94180191e75349d0b738db08d4032030
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1f30a5a9dad493787e9f678e8e8bf89
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc2e699c690e403d9d905cdab9d55486
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: eea7c32322d44ad285b9d868edf34f43
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51407e01c0a04b44a37e342afb11ae7b
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae7c74e243d44bfba970d9de38a1528f
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: b096b7821d2042d7b89d1c96acad79f3
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd2201cca14d46198bd431d4647eeb80
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: 262fb0c987b9492fb44eb1db92171a4e
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: e61f1128b73f4c63b861d4e77793ffec
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1840a0b404bd4c90b0809f0f43e49ccc
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 165f719c944141898d6d9d80ea54c212
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 872, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: affb0ec9de524237991800ee3a0421b9
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22ef05d3d2784752baae3a45bd18178e
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: e701b385216748eeac5f6e7c1e1bc8b2
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bf08cd18ff74bc3ac4bee65b926533d
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0f9ab090ad6480babee3dfbcff4e355
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: c71dd9e48b5e4186ac51ac95e01f1b87
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35a0e6f6b2724ab9b5297f1dbc21a603
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7452bc69df1144979a9df32d3466c37d
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7591478550fc49068dab35486bfc34f7
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8588edd6d1e941eaaa6c151be15df44a
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 403e2b607533443b862b4216f41f7bd2
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 385499bccb694692baff25c363e2afff
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95da7f4efb2a414b98558234609b1f9f
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0acd6de22e6436cbdea78ef1f590c6c
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: edfa8a78633b41a292a9068ee1f714fd
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: d510aa1416a74df1a74461956f2bca19
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 80d30ea9fd06450baf4c8b813b409e2e
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b248254f05e44fca9eaf31ffe9fdf03
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98aa7f29a85f40c7b278b4fd231cdd3e
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: de568cdef75d4090bb9cdeb99da9fbbf
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: de43eb2b60254d4785cf0467f70e21b8
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4193256a8ec149c8b9adcec6b0c77307
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76e87fe624464e08801219c25a5ab8de
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6aa1d37b1d7941808b65de6cdc215cdc
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3b2e959e84340febaa35217abf38f6a
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:496; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 758, "y": 426}, {"buttons": ["left"], "d; visual=unclear; refs: db3c496766d14fb692412d8987e1ebc7
- **25.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [758, 426], "release_at_end": false, "star; refs: 8e47f211e94349efb638524f826ec95c
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 28.2s; refs: 41d1cb7c54ac4f2c979eec744b6929fd, 3878aee943e0480e880767dac9d5e9ef, 31e7d4b0d85b4d84a7884a9af3e93b02, +6 trace refs
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:596; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 758, "y": 426}, {"buttons": ["right"], ; visual=unclear; refs: 8cce705bd7fa4740a9539b26b7b4fc51
- **30.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [758, 426], "release_at_end": false, "sta; refs: b9479c1d0e7a4253a27092ba4765e957
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 30.8s; refs: 2f3063c0932c431f9f5cec7dc50a09fc, 33f3897874d0441a877edb7258088af9, d7333dd34ddc46c49da66695f8bb722d
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ccbc5c5bf17498b89e0d8cb6c7ac820
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 979dd50b9f2e421384b8f96aa39a9ea0
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2c3f280681b4dd9ab465d05bb8b0806
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b39412dc82f4ef7a8e56f4349cf84cb
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7329410a764459e82018f31bf2d2000
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94f1cbb4fb8a41a984d58461fcaf45a9
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: de1321cf5e124547898d33ad3da35e8f
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: d60a7ceb29584349a540a8d6848412a9
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd6b687e4366464095e62feb2d7c5eb3
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8382f3026383448e96536d729d7d52bb
- **36.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: add5859607014de2995feab7f59f1236
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 873, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 536a8eba3dfe4e6cab4e17171493d938
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 872, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 068bf42240ab4c3bbd69949801519149
- **37.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 868, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: df5419228a24491c848cb5d8266d62e5
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: a20b7d52b1a3478994c3eabad0f572da
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 307}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5facbab2aa4a49539b62232b07bc8d73
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 279}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b11e4611cf349c59fd0c0fbf26e1669
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: 073cbbb46aad40c38265f06c7fa91bd8
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 276}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ffa8397b63b4a3da285906d69833c92
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbbd32e3140446acb6646643492e4fe5
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1f9c330e27a4239a4d34e8df6d37eb8
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 286}, {"buttons": [], "duration_ms":; visual=unclear; refs: 198b59634b0f43f8949d3e060ffc0751
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbb01022cb01476785d873031b60bd12
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23caccc3eb89423186c9e2bab5114a0d
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 377}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fc250af91ba44ddbf6897a6826c0983
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 377}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30378fcaf5364280a6b053e5e678dba5
- **44.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [760, 377], "release_at_end": false, "star; refs: a21be8049db6431eae7f757848bc0532
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 377}, {"buttons": [], "duration_ms":; visual=unclear; refs: 997bb0185e9c4c05816c66f545dee0d8
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f6d786a03b449d79b46191707897513
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: df4b4fed04f64987b161b0ec95138e9d
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: afdcdf9427804746b6de19a1aff89098
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: eaef7700a579413bbbc68a621235119b
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54e31974e1204351992c0095dba50c47
- **48.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [893, 272], "release_at_end": false, "star; refs: f34288f525834eafa63a93dd19e9d42f
- **48.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 263699a07e8d4041b4c0c4fdcb102c09
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:968; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 888, "y": 333}, {"buttons": ["left"], "d; visual=unclear; refs: e5ef092c529143b69f8f38c19eddc8d1
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3720163b0864dd29dfb2fe992486748
- **49.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 644c5e4f0fe846e89cf1b40c964e9c02
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:980; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 883, "y": 333}, {"buttons": ["left"], "d; visual=unclear; refs: b20b61e5978a4dc29f75ca011b35b1a6
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dfb261368881417ab569c37f856cd3d4
- **49.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 27c55cfd28964fe5aaad3a5344a0dad7
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:992; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 845, "y": 333}, {"buttons": ["left"], "d; visual=unclear; refs: a721ef34d55646b9be1fc5aecee848e8
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e144e020a3e4de7a717fb6a856a35d5
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1004; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 861, "y": 333}, {"buttons": ["left"], "d; visual=unclear; refs: 1c11b0c000a349c8a3d36e6933588b68
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b29056eb6a14751905d93a073e08fe0
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 373}, {"buttons": [], "duration_ms":; visual=unclear; refs: d75d93ffc7724d6fac0467fae232e6e7
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: 457c53702d8c4087b58a7952030054e9
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7539b1d265d14e93bb1456dde3c8d4b0
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: e180ef86419b4a0f901a7a82e6a2f2de
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 293}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1ae909ec1394e9982a54920f882cd72
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 293}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 54.8s; refs: 9794e8bcbe4a46edaf3d6236f556b15f, ed03ad38beb74186aad1b6966b7d938d
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 294}, {"buttons": [], "duration_ms":; visual=unclear; refs: fac4c00ba7e046ddb35abf0dc954d373
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 294}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 59.4s; refs: 50220b4030604e849330ce88ac0474b7, 42ffed68a417423ba44fd1c95adf0b4a, a5974b15ccaa4d529330f6d14f3a3333, +5 trace refs
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 847, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 670629a4af664cd084700e8052a8f2ba
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1224; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 823, "y": 591}, {"buttons": ["left"], "d; visual=unclear; refs: dd4017bc4c1c4f918843a9d537a20fb9
- **61.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [827, 488], "release_at_end": false, "star; refs: 1527a060b17f4cb6991bca9f92cf4688
- **61.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c30c16a204cf45ebb5c445b6bdcc9beb
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 823, "y": 566}, {"buttons": ["left"], "d; visual=unclear; refs: 95742746b4ad464aa71ab9dbd16a1880
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4710d1515174af6978cbb2b31258f8e
- **62.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 48c739c9efd24f47b7dc9a3f268be556
- **62.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1248; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 823, "y": 560}, {"buttons": ["left"], "d; visual=unclear; refs: eff8758d279d45768a225c5a6e01670a
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d4bc73174d949779cde6ac0a1b98889
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1252; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 823, "y": 560}, {"buttons": [], "duratio; visual=unclear; refs: d12b87280899401c899de8c3a818f0cc
- **63.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89de2d8055074ed6a233e875935f7d46
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0fe556e9800446f394bd1d5b42c11401
- **64.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: a76f6cd5d8fb4d038b18f107f91e2023
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: b834a2de4654420c877c9e116127407e
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: d778f267b0bc4f348f6fc5e2fe386a9a
- **66.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f59cb079e254ec0b60207640269111d
- **66.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1771b4c4d26643f4a4eb68cbd0e9ec5b
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0612edee80e497c8e43008d83c11972
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e96c69bb8e345f4a0bdb704f82db2cc
- **67.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [791, 493], "release_at_end": false, "star; refs: ed2107c52f4e42d0bfb393a294fc44f8
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5da55ba2607f447f8194f6a75f0bda9a
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8f6788d04384971a058cd44a060839f
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 938fd50dc4c74d758b974a619e800450
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8af8591748fb40009050517125293460
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6ae9b9a5cad445dae8723dfa0a4ea87
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 524500a86d324e5ba68a7dc184555c60
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cbe3f338d4c4543942c7c2ecb7945c1
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9dfae40a8fc485dba39aafe010f0de3
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea0a05931ebb4a558005400cf13f7398
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbef6822d2084594a94d069eacb5d2b7
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab37a85f3c38478c99f02e3153c7c9d8
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ac04c203f7041479089ee1d85c3a687
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8d2dd7d548b4b1b82f6ced133b9ebe6
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 526}, {"buttons": ["right"], "durati; visual=unclear; refs: 7fc87687a96240169b91b3d01e2693e8
- **75.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [824, 526], "release_at_end": false, "sta; refs: 62853d23fe7a4944822be2c361818ef0
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee783e0e2e3342fda740e5e67a8107ce
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc49b03ed9b64b96b2f7cffe36feb68b
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2bd8125483f4e2a927fc43769849a1d
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 179781b12cc64e27afdad399da3f8817
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: f284de241adc4ac6983c19603458da36
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9876470241724e65960f32d40f0bffbf
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ba94e8ac1fe4bf18a9178b6d31b57ef
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ec7ab5f63c948aea7c725b9e74fd0b5
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe529c00391b4599a6b17a111c3298aa
- **80.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48bd9928ff0640a583789208bb9819a8
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 046a2fb0b770498180922caae0be9c7e
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9220a47297344cfc879eddd6dc2191df
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71be657e181a43e9b37da70c3aa760ef
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70d8c40408184b378fdbce13a70724fd
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 976e26fbf5a44a7e8400af6d1978ce2d
- **82.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [792, 526], "release_at_end": false, "star; refs: ee0153dc47e749978d7c965dbbffcf51
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 85.4s; refs: be2f4fa8e211476788e401b341385d2a, 71ab146584dd4c7cb0793edeb504f7fe, b0125fb03b5247c8806a37b2a44e54d7, +3 trace refs
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 514}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16b8f4b8b64d416eb2d5a00416f866e4
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e7de55e617643d0b81ca7dd5fc10988
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c4acfd0b42e4456afa66dac1226f204
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 143d7d5246974903bc2c121b52f84392
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07dbc43aad714713b1a62a837a62e762
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f07d6d2b1be4b5a9d8ec00dc208ddbd
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 138e7a5b396140329e88d95104707179
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba111960708242208d51d75d77d34309
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 554c52c91c71416197bf57fd6e2ee689
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: f67257f1994b400cacb33d8236faebd3
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffd2d6d59edc4901a695e028d1213da3
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: 879c159d3bb840d98e23f483b53b2f3e
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbdf71c86eaa47a9ba6e52db20f326ad
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 734dbc68657f40d8812d261e66a6ec8f
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34924fd3b78249e4b3461bac5d16c43b
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: a676e2bb5205495d86e90ce4f4d66ffc
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2f967139a7f4e4b8f2aa78b4fbfcbbc
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7c83d6393c642a7a101d36d91e9a769
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: adced7daf4244d189467247dbb0f9d35
- **95.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 97.6s; refs: 50ca3e3459d6452195192acdf8e2f102, 8225f2cd1aba468aba159fa9170e6157, e5cda823699f4b55a9af9c4b24bbcec1, +3 trace refs
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e043ffb55e74b6eac440ef10e48c5da
- **98.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [736, 517], "release_at_end": false, "star; refs: 338bd14297384a869b93614ba3825cd7
- **98.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4bfb8eb72c884e26a3752c8efa626869
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1976; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 736, "y": 517}, {"buttons": ["left"], "d; visual=unclear; refs: b24296223be64d4485777312c397bfb3
- **99.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 089bb30b90224c3cbeba6b316325d77e
- **99.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: a699201e77704e8b97b74745e76431ac
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d0289bb2fc54f5f8c529fcb7e7e4d1d
- **101.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a8bbb57ab0541e4b816b9775ef9f31e
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54ac71092c5a4cda835cf7ebc5a80175
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b0531e49bec4663afddf00f2e6cf8e5
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8e04d5ff6fe458c96a703b48cf3aa92
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2469c8528ae04a22b5ed3eb9651c3eda
- **103.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4cf819b42aa46dba4cbf6c071e2e40f
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: a318508cb11943bdae6e5ddb8c153150
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7ac3b65db514b98b5ff9017aca05a6a
- **104.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2088; action={"params": {"dy": 1, "x": 746, "y": 490}, "tool": "scroll"}; visual=unclear; refs: da9bf7c99c7d45b9a2e32699305057ab
- **104.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [746, 490], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1b7b2fade5b84b649a0732f5e2cebb6a
- **104.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c068b96e49964da497202536704299ba
- **104.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51d8cff82b5e49be971a1ad138c63765
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 386601e6070040d6aab2001ac4b09ed0
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e62e660bb0c4a0d8419394329d93807
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5041badd47d48a8a82b37c79ce67016
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4e8b3ebc34140f197e952b2ce831636
- **107.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 108.0s; refs: be1738790bc64a5da54d411aa6edfb7b, 9b3b6248aeee4e2c8802914a0d606e2b, ec819a7d5c944637bd2d799bd8612155
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b8de3cd11854550a0c581ab89ee7811
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38533432a339424eb00cf91f619b0344
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6ac35fa90e343b386d48363ed388313
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42e4d35678274eeeb02d15d93c20eba6
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa052ba38f7d47f4bf23ae5d9c63e7c0
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7b283405b7f4caf8ef4f91df4621ea1
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85e97ee7682b4b29a45aa20a9ffc16da
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7f5b273cea841eb9fb69240a1ac5c26
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8b0b538d2ad46faa7eced829d02eec9
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb7b6ef5076345bab96f2c35d92b92f8
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5bcc67f4f54424daebed2c9b6887021
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd7656c38f83491db405126545ba8199
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: b899086f319d45b78c53f432ec5f188c
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 660a1ede1ede4e9889b5639a85258bf6
- **115.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [747, 509], "release_at_end": false, "star; refs: 97e2af8d9b5d4f58aa49be7dac88282a
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2304; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 747, "y": 509}, {"buttons": ["left"], "d; visual=unclear; refs: 73ab236ee92d4a66b64059ca00512ee3
- **115.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 116.0s; refs: 409a73f3db004457a8681f201b3aaa71, 70f4448c8d89416a82c6b5129af93693
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7b711050a7e472baf42101fe2d6fd83
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49560cd1ffe9486d85163055660e2245
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2352; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 742, "y": 509}, {"buttons": ["left"], "d; visual=unclear; refs: 8380a7af92fd4a53b31162f77aa14edb
- **117.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [742, 509], "release_at_end": false, "star; refs: 2814192bac504623bfc66f92e80c6754
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 118.2s; refs: bc5ed0dff6b747b9bcb368fdabfaba39, 95b036a2ffbe475bbcb47802a1a70a3e
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: baec010722554a8b8d797a318b309be2
- **119.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [747, 483], "release_at_end": false, "star; refs: b7752d8e53664adda44c1ed585a32b1d
- **119.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2396; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 743, "y": 504}, {"buttons": ["left"], "d; visual=unclear; refs: d07ee0f5e94b4fde8ccca8602e9c446e
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 093831fef8344fe1b2694996da2dc0ba
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12b6c6ec5f094358acf2ebc7dceae567
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: bad58b8360584b3f8e7bbf3ecf2e3480
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1a3da2db8e742b68573a108eb68effd
- **122.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [745, 481], "release_at_end": false, "star; refs: 60b6707945f64535ae7863ce8378d6c5
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2440; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 741, "y": 485}, {"buttons": ["left"], "d; visual=unclear; refs: f8841fa564b64684a24cb6a313dddd86
- **122.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34f7645ba4b14ae09ac504f32ea2f6b4
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9c63ea314fd493d892e4d37f0aca96e
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a60f643fb1a4bf8925bacb3899b92c2
- **123.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [739, 474], "release_at_end": false, "star; refs: 98135621b79d46bdb2047f645210f73d
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 739, "y": 478}, {"buttons": [], "duratio; visual=unclear; refs: 72c54fe58d0f4e2fbd039afa2b762e38
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc58a078a9514e17bbe19da01e392428
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: e38cf7a994a7418d85d7d35fdbc99707
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c5288f94d984198ae855e760b87b64c
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 733, "y": 456}, {"buttons": [], "duratio; visual=unclear; refs: 7a0e8a3b40db47c783f1e3d9c5c0751a
- **126.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [733, 456], "release_at_end": false, "star; refs: beae716a07624ad69e3de008dc2d7663
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 127.0s; refs: 4eced6913d984d6a8ccf341db53124b4, df1b70ca45f5496a86a7fc8595ad353c
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: d0537a1eb1ac4b4f983960f02cd245db
- **127.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [733, 456], "release_at_end": false, "sta; refs: e37aa16a33ad45c4a5d4cfe3145f573f
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2556; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 733, "y": 456}, {"buttons": [], "durati; visual=unclear; refs: 6be9561975c5429dbbb51bf525a024bd
- **128.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 129.4s; refs: a095d6e228c04ab2a391e93c30eab08e, 006150b269ff458c8f8c209648e40245, c386de37757740718a77f8cfdd749515, +1 trace refs
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6c4e24913294319a83d8c98d1e314a8
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 131.0s; refs: da5bb01d1de049b88fddb65a9bc6b759, 5dfba23bb40f4548ba4bb084e2adec69, 55f60e15df9b46a897356fcd73fdc53c
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": ["left"], "d; visual=unclear; refs: 81d9da6a2b2341e8933eb6cd907e09ee
- **132.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [731, 458], "release_at_end": false, "star; refs: f5d396d7c1724ab490201c3ac8f9833f
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 137.0s; refs: 7e373999419247b0a5621fa2086006ef, 6b961e35c3044622b56263bb53563767, f45be755c2964ce19dc8c3a264cca1a8, +9 trace refs
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0fcd104402e4e518347d5e3b21a623e
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32982faaa777494da8d9d61aa9cdb516
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6355086fadf545cda25dadea59a038d1
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cef903cbe044992bab2edc1a2f94e44
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d91f8bd1cde436bb7277c2b11cda5bc
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf732a9382b34dbbaf82cc7ab415e957
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f6ae6b6d71e4c9099ac0354f81d3148
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59765541f9ec495490067434e4e7e0ae
- **141.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [711, 463], "release_at_end": false, "star; refs: 7aebf4c9a318411eb7d13b68d93421bc
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c9140d3c6f14116959cd4521e536509
- **142.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4586a78f226d4bcfb283429ad3a46143
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 774f03685d464908baedd26b81df57e1
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: babad574daf24560b577a3c00f3e47e5
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 703, "y": 463}, {"buttons": ["left"], "d; visual=unclear; refs: 73dbef0f0a344d8f9d2577606b10f741
- **144.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [703, 463], "release_at_end": false, "star; refs: 74f0c170703c430a8b7125f8a3140ac9
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4bb54b022c94167961e65859b5bfad1
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 940827072cb14982b5d89fb9f4500589
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2214e8d5aa5b4c4aa6114772cb22afab
- **145.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9d714261ea044f5acfa80b10fba2f4c
- **145.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [694, 463], "release_at_end": false, "star; refs: 29220919826343d4b6c3a85a3b8792dd
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2916; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 694, "y": 463}, {"buttons": ["left"], "d; visual=unclear; refs: 6f917edf3c184dd689c784cc23fbc50a
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 146.6s; refs: 68ebe422fb254989b7584c8b71f4a643, 3a47601357964ff3b52f7f5e8a8efe6e
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bf843571f4c4e55ba61236161a57b55
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2ba69afdfa948c39b49cead7431968b
- **147.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e336256d96a44c4abba84b3810bf378
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0b72daeb27345778c0ac0756b632271
- **148.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [688, 463], "release_at_end": false, "star; refs: 937c5cac51324658b5640bfde8765c97
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2972; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 688, "y": 463}, {"buttons": ["left"], "d; visual=unclear; refs: 144abd5c896e46c1812f1ab6386a5554
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fd4d980be4e4cf9bdc6713f96bac38f
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fef7c644423486e866542a317664d75
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca855841471b4e61a2793f2a3b052fd2
- **151.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [684, 463], "release_at_end": false, "star; refs: 491e7e272ff74dc881699c40600843c1
- **151.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3024; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 684, "y": 463}, {"buttons": ["left"], "d; visual=unclear; refs: 88c95d9578004e5eb2cac06d1c49545a
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5833a953217c4ef5a3cd221730708cb3
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0be330845b8a4f4a92739271fa700055
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba4bf766a6d445958d69831a61f1db8a
- **153.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: e08b17b720c8437c86cc96f217709e4e
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 155.8s; refs: bd3cd62920d043f2a79a9f96e6ee96b3, bf769344bdd24344a84bbb44d27717e7, 6d9dec660e6b4d8997e0e560729ac636, +4 trace refs
- **157.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b6bcbc086a245bda4af99a91fcaa499
- **157.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbb70861ea7f49aa909572f5079280bd
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8df390711e44fcab9b6db651b76014f
- **158.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [671, 464], "release_at_end": false, "star; refs: cca0b57118bf46fc9b583f59383a3abd
- **158.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3164; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 675, "y": 464}, {"buttons": ["left"], "d; visual=unclear; refs: 185cd63132854fabafad5befd9332ac5
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bbc3d92f20041b2822b31471571ad36
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22fb77685c4e4e61830d52f5561c7898
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8e2d2d324ba45c9b22a7182800a1053
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 160.2s; refs: e0feec70a22a470b826651556eb9d870, 9d558cbb581a4bbb9a14e2e5154a4473
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 768c8dc3143f4c1a93badf27eb2c8d79
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3eea1c8d0f04c1692ae4e624251a3ee
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e04b7cac48f4197b40c0b7582d278ce
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: d604762703f242a6b6eb0732f86e1109
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 164.0s; refs: d1a9425fd60c4b1c876bb387431440b7, 198b1089dcab48c4ac6d74fc04246952, fc5eae074b0442beb9ab8e38a2fe9a4a
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5df8be20414f43acb36e5e365d7e3ecb
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb250cfe0ec948d7ad559f877234d008
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: fef8cfdcea8a4b1ab8f88ed19185c6c6
- **166.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: e24d97403ca54f6ebb39233376d138b4
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7baf39a3e61f4feeaeb5b0e01b4e8662
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7349731885c40f3b69ef3588e90f3c8
- **167.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 168.2s; refs: 05eebc7797364dc3b38729812d65804c, 1a4e9a0d6a9f45b5833c49322dba1ca8, 9de152b387eb4b859cfa1ada625632da, +1 trace refs
- **169.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8af948050be24e3fa6f7496757a92c0f
- **169.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [717, 436], "release_at_end": false, "star; refs: fb93f04948c348d1b8a073db0b23bedf
- **169.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3384; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 717, "y": 436}, {"buttons": [], "duratio; visual=unclear; refs: 4af199a0e1ae4827a1d7f992d60aab49
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 430}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d094e2d07b54dadb51c1abf2dc28403
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19d609b90e0044589ac3708693230f50
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 414}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f1f5402db9a4d31b34eb3de0488f88e
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea7427b161414918948900c54f6b01c7
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28b7246fb12849b1ab2fb644dda5a1a2
- **172.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [717, 412], "release_at_end": false, "star; refs: 51e7e19d7af140069576d08e9805e791
- **173.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0f25ca56433f40cdb1790e3e9109badc
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3460; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 717, "y": 412}, {"buttons": ["left"], "d; visual=unclear; refs: 2251aaf2456a4c5fa0f9d94494b6bd47
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c78acc961e04ba0b4dfc291673e2920
- **173.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 176.0s; refs: 806de16e5b6c4bc787c07f1cfd81d36c, 2ad7e1a007dc42b885946b23e13761f0, f5419c37002141c1b060e21ab2ffea9b, +5 trace refs
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 404}, {"buttons": [], "duration_ms":; visual=unclear; refs: a22c4dad27974205997a351dfb626560
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ec7a6ca80f54ac7baf132c50c76514d
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3cc9ad0ba20494eb6fb32a752e0480d
- **178.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [717, 396], "release_at_end": false, "star; refs: 8c53ff412d544530863d4947ad21e6a7
- **178.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3572; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 717, "y": 396}, {"buttons": ["left"], "d; visual=unclear; refs: 49a9c39b135944009988396f748b81a7
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a55d7972839455da19719f7ee4237cb
- **179.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e8c9f9700604df2bb7cecbb3fbfd2c5
- **180.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0cde362e66e5445bb3b7a6fa55c4f823
- **180.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: 572326ac71e14ebdb7bdf594645cafbd
- **181.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad5983f661ff4433b17383f3ee03e752
- **181.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [717, 380], "release_at_end": false, "star; refs: 75dce60744cd4d4bb5cb7598d6e57345
- **181.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 66bd9d51d326442f80c22bd81d468c4f
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 717, "y": 380}, {"buttons": [], "duratio; visual=unclear; refs: 86c44996f36a4050b3e3afe45a78ab93
- **182.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1d6471373e04784b8b194a5c33e2a5f
- **182.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: 381f2555e82943569c65a59f10d697e6
- **182.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9c38e8f6b4e42999415cbf1dc474468
- **183.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: af6ba1c846c44a7da4361e8e107ca29d
- **183.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd53098dcf8f4f06a14b2c647149ea0c
- **184.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3692; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 717, "y": 372}, {"buttons": ["right"], ; visual=unclear; refs: 6ea6edb9e6f74e8ba65336966a2e5819
- **185.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [717, 372], "release_at_end": false, "sta; refs: d4edb4dd4cc8437f981efef7382e3f36
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 367}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff060745549343f0a44d893188899434
- **185.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35f793b456134879bd4a7d87b05f82a9
- **185.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; refs: 628ea520acb54626a516be4d0cff58d7
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 186.6s; refs: ffe92c47f85b43a58c3047c9611c79f4, e93438ab734047db9b696f1eee409fdb
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d6cb682d2e24aa490675ddd9f897139
- **187.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: 355353acf0dc4b17ad288942736f7ca1
- **187.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9ec4f5337524101be0241b5363b0e4e
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e3bf55bfe3546659f99504f507b21f9
- **189.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 190.0s; refs: 176129b3b9a848e698c4a0c5e30a5234, 415387c487cb4f8fa80a8a4203ffca75, 943134a6bc1240a1b9e786e5bf81c739, +1 trace refs
- **191.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: da20472833e54d348079796f9e05191d
- **191.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1b5fafc1f5849fdbe1876942d91312f
- **192.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9adc55f458746afaf986fdb2fae5d82
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 678d3b6a26c043b0881520f6ad0eb4cb
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 744, "y": 390}, {"buttons": ["left"], "d; visual=unclear; refs: 8e9aeb0a88e74adf8dc495bb44e97347
- **193.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [744, 390], "release_at_end": false, "star; refs: 459083c71a7749ed88f375422cef0a6d
- **193.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 195.6s; refs: 9a3f994f2f6c40e88afc1f8c11151f05, 3cbf6c15803040a38c8be608c292a90b, 8900b70265114d41a9425fb3eff7b262, +3 trace refs
- **196.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: e591244549ad4bb5805003f0f5d03c89
- **197.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: ccbcc809e92a40489a8b09261efad6ab
- **197.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 402}, {"buttons": ["left"], "duratio; visual=unclear; refs: 5e994ea059d949aabd094b90b876f2e0
- **198.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [749, 402], "release_at_end": false, "star; refs: cbdced9db63b4191ac35dde390e926a4
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 203.6s; refs: 19af460f642b44abbfa9ce6f9d138137, 2ac99d48453446079dc08fa360b5338b, f517fa1848bc4e47a63083ea512fbd0b, +10 trace refs
- **204.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 408}, {"buttons": [], "duration_ms":; visual=unclear; refs: 648977f68e5c453f86c7b0914aa6712f
- **204.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: e439d186b1014593874b62ed0d136537
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 207.2s; refs: 344313ef20bd4fc5a5c57d9595f10383, 3025a035176b470fab8454cb6f7d3ca1, 2b6e78b09b0947c4bce76fa8af226965, +4 trace refs
- **207.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9a8f6b65e884aa1b3f1b22fb02d7b0a
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; repeated 31 times through 221.8s; refs: d80e0430ae984064954accb5c468a020, caf1bd2c72924fdea61e2fb0c91a94a5, 54c1f0fd63614751b76353607c021649, +28 trace refs
- **222.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ca91826a14c46bd8c9651c68504b5c6
- **223.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: a204ced6e28f40349bdcd3f151d8869c
- **223.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 622b2075dd264563be27376d8824b18c
- **224.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb6e34cf7ffc4197a7f104f194c4fb63
- **224.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb87f53eb23a4e979dec7772acbb9b6a
- **225.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7923c161c91f49babae1665e4abc0277
- **225.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57fa342158ef49ea8c5b701c6cc39058
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: e19be4b05e9448ac8d64608d93f8e61c
- **226.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7bb356fd7344181b65667aa164992e8
- **226.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: eeb5e5b19a7e45cdb68be397ed2cf4ed
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a898cfcbcc64f94af74e92a570cd130
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: e123ddc1af6e42cba2d48c3c996c9503
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3299416647f94a228c1c39fed4c19eef
- **228.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 231.4s; refs: 2c799a036ee44bf6879e26ff1de55a79, a8fcc2c04b5b4fbfafe0334cc0193731, ce26c31c2f45492797d05fd52b7ebdf1, +4 trace refs
- **233.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 877f1a9fd2c742c8949a82de879b58fa
- **233.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48f5bdbc066343209685334c0fd97561
- **234.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3e5a348440447eba0b1e077e31e9e1c
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 382e7d3602f4400a989c2bd79c1868be
- **235.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [738, 447], "release_at_end": false, "star; refs: 1454e39e1ed64d4995629b3042cf3851
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d277f60fe0044c592b72ed7aaf2b978
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 738, "y": 447}, {"buttons": ["left"], "d; visual=unclear; refs: 9dcfd6f031634fad8f4b58a3d5078d45
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78b2e881dbad4a4b9f9f849c95671b6f
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0e114cf7d844e8590dfdfd3f8bc779b
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 730b7bb8dd804cb9ad11e8a14225afe1
- **237.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2331c9d5dfe542b58e225e915714cfba
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 089427db129c4c7591a1ab6cded708fd
- **237.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: babc4f38558f4581b73c5c22aaffe0ea
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b3a839c0fec4ce98bed7df4c409e134
- **238.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7453b7ae51d94bc98d83acdb2c38f44f
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 245.2s; refs: 644243a5049348499c3a626d46100552, f54fb6353d8746c3bf6cedb750ff9409, 9c626cab258a4e3683b236c5f5bda4d7, +11 trace refs
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8017918c60e24d29bc1146fbf55dd515
- **247.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ceb10cfe0c24669ba8cc97e33baa81b
- **247.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 679, "y": 455}, {"buttons": ["left"], "d; visual=unclear; refs: 8bf197ea4f504ab9a3090bc813244187
- **247.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [679, 455], "release_at_end": false, "star; refs: b859c52d7a874199848f291ce9b0bc97
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 645b65dcd76f44e19027b4597fda5d50
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77bb1fdb40df4c50bc1eb465712c7bc1
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1d03e151e6dd41669465e8ac21a49d0e
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8e64be806f547ada18e4d869a56b61d
- **249.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [679, 444], "release_at_end": false, "star; refs: 89fa975393234b7795560acd953a0ff8
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4988; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 679, "y": 444}, {"buttons": [], "duratio; visual=unclear; refs: 0c0734978c51499db51c62e7bf2401b2
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a20322c76a84920b08cfde9ba44b3d6
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb6950d5d7644af6ab7f8dbdac1210f7
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54776c413af740a9aa75e0de20f43de1
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3085a0cad1894d1a82cddbbda60ecae5
- **251.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [695, 412], "release_at_end": false, "star; refs: fd2cf398abf543e3b71d6ac0d14c8740
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba724f1522d144d1a563669ffc3e55de
- **252.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e66ec03478944ad8b05a068685f6c8f
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 649, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6abf900e35b1441f81677f2a2e068a13
- **253.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0af4f697eefa4512ad7545af4c707be3
- **253.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 417}, {"buttons": ["left"], "duratio; visual=unclear; refs: 2f7564c800c246b69467b64516d89309
- **254.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [647, 417], "release_at_end": false, "star; refs: 91ad4864f29042548ced43ae65a23043
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a15dd0a0ac549c985f006a80dd15dfc
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c445e13cbd542979922668f093c4e92
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 257.4s; refs: b3d670cd83784a97a5a37ca0f93bdb26, bcdcfef200d04ee19df158c09aedb66e, 3c3b5e43b77442069bf95f55d0fec98d, +4 trace refs
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fe33f5067cc45a5968ae5b6c37a846e
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 430}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86ff26d3eae4452a9f7cfb533bd4ca94
- **259.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55ecebc837724ff086d4d808adb9825e
- **260.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57a17bd703cc48b18232afe6ec3a89b2
- **260.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6203152a97e0483c8fdb68ae1660bbbd
- **260.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 681, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: ccedbabbb0e047609600b01e99f5bb93
- **261.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b7971937b59469f82754246ef454c7f
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 262.8s; refs: 1525e18390fa4ff6ac182e6b200e56d7, f389f9df1d824ead8c44d94e037061a9, e451eaa4d9d04c3ba42586edd2145303, +1 trace refs
- **263.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2f74d449a0c4582a34b06cb7b8d645a
- **263.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d122ec1d28e41168cc489f9d9a0d938
- **264.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: b985f53662ea41468502307a50325aed
- **264.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: f55afb9aea1a4236b496da5cc7cc7d15
- **264.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3338604a86d4d7d96de50fa1fc609bf
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e38555ebffa45329a0010f27d380041
- **266.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73123f1370364407a644695e9aef1246
- **267.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38020d595dd5477f8eab54fb997cd7f0
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 685443303be64e9a9a438f93e0a92098
- **267.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7719febbb10f46e69414dbbb22591e7e
- **268.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: c15daabb50584657a861f2872a4b3cb1
- **268.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: c519c4f0f05a41d8a5c736a01bca19ef
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17ca25915d3547ceb0875d3ca0d1696f
- **269.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [711, 458], "release_at_end": false, "star; refs: b8e962e76aad432bab551b99f7fb0194
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5384; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 711, "y": 458}, {"buttons": ["left"], "d; visual=unclear; refs: d4e9a2e813a74a77867636b8df726022
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92f22fd619c243dd9c82fed754e1e515
- **270.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: b08aaf0efdb34cb58725c95833e42504
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86150bc9c09d4c27bc40df15559f0aa8
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 210218e7c3e94b3fa1435d633273fe50
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 708, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61e3e7301f5444488d8c9f3e44a5b346
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ca4e440e5394444a48784678f24c1bc
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 430}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2564417dcf0467b8d4cf17e93dd0f71
- **274.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4324b736ab5045e4a9fda7424105e7a4
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3bbe5c61fa9444689d2b80f62c797f7
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72b7bd38021e44da86b590078b5f8ae7
- **275.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18635802e65c44b6813f1b9edf40dc68
- **275.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28c65ba6cdeb4a3a8b4248cd9ee235ad
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e86ead5240042bc8435ce75dca3ab54
- **276.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: e792aec4e3e048da8bc060964cfadef0
- **277.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b7d7718e17d4d239638b1ca12b4cb96
- **277.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [758, 453], "release_at_end": false, "star; refs: 5cfa703efb064e278c626a85b18d80e8
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5548; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 758, "y": 453}, {"buttons": [], "duratio; visual=unclear; refs: 89c229859b3b4c2f88249f772536ea34
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: b892b2de22dc4be1aaff3e4c68cbe214
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: c04f7b27f4e04c28b60ba27c2cf610b7
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: f263ce60fc0b463a89074b71daa857f7
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66f20991158b4f5b99ced3e11b314394
- **280.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 523366b469b345258474bd4519a9a1b3
- **280.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 284.8s; refs: 86fd110053514dc2bf5dac0b578e2d7c, d07aa5889ac34d3ab5ee0184f29e68ce, 9290bf8f14e14a15a171c4d3eb5c84dd, +8 trace refs
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: c675b01b997f4137a46136c1c228c6c5
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a01009938914b4aa01f3a66a133bf6f
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: cac44b64a2bb4f4b999454cf8bf66ca5
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 909284487fcf4ae0a83bb95b2e8d1a03
- **287.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: b03804a383b44f2584b87de912c618b1
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: fff9f80e0074451fb24a6bca950fcc81
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 83d6cc2870c14fc683e8be6dd9f336aa
- **288.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78ad75e565b24881b8fba3ddf35adca4
- **289.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: b73a01647a024cc39cd33d3f70d811cc
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a530950ba684b7cb9bf3206e5232f4b
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0607d8790fcb4a7cae69ded02e36a928
- **290.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7927e8f6a7146f2a90f8633023be6e1
- **290.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4058e890d42443cc9b0ec361bbb03984
- **291.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: b18fc7b4130d4d9893d74070ce531f29
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96edd0a1ff0541df902e5736610909ed
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c3800351e9243d698a1997bfdf38bc0
- **293.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c4f155cfded4a7caed290f8e99fe54f
- **293.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0728baf9faa04b0eacc02b3fc1c969b8
- **294.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7b67fafdde040a78089c02a7810981b
- **294.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc7ace5af7e842468875dc10cf0082fc
- **294.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6f864e8b0c4498b8320c90b26165044
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: b69c01bb683c441daa9f4bd86f0cce93
- **296.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ae07cf62c314298bcbf77c7ef9a20f5
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 783c50f6a552497c8e5ae25223ace94b
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: da0d4bb12fbf4161906b249e8069a9ed
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e8a38589c7b49948378f20404558bcf
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 297.8s; refs: 43ee38cfc91f466a93a63d60f5e46dd5, 20b33ed5b87f4c0d9d098041af971ed7
- **298.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: dea7e10e0b3540fd9abe9d391f75b941
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 299.8s; refs: 77aa5e2ae9a2485590ca43d8d07a2fea, 704d88e4a4d14dbabdef48d64ab78617
- **332.17s | G4** Inputs released during interruption; refs: 8b960e7658fc4c5aa723549cf76c61c0

### off_line — lumine2_four_games_300_seed67_force15_matched_02_r01_04_off_line_off_line

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 9.4s; refs: 52437e5d07364654b5cfc2741d96e85c, 066467d814c549f4ae63b3605c3cbbcb, 7b10c785ab2f4dde9b7f15e4feceebc9, +34 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 002ef6a588354d74af8f3b78a675cce3
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 886b6adcff6e4997a56103f10a5d36d3
- **10.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6220a06f27d248ceb243a1f48b4abcab
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: d16eed86b03643b99ee2362ecd4e33b6
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 28 times through 17.4s; refs: 0a26d1c0ad7c46c2ad766e14d8c1458e, 8e22f287a8354eda8c3eb4a796a2ab45, 8f5cce402d1242c190e26063cb3fec2c, +25 trace refs
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0b20b6874984e8191e7a562c1b9f88a
- **17.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: f10e3578c1774d59a649c796950ce7ae
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: fa96fa1400ae4bfebf742170427e5d86
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3489f9e510c54de7b2ff14b366ee464d
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 24 times through 23.4s; refs: 0129266f6bc340d98156217e8d50de69, ced5e9d5cc1e48cda5f61c07a38ca060, 21250f6b4ac14c7faa2df77d32ae6ed5, +21 trace refs
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: be682a9a37e84c2f8f651e78172b09ff
- **24.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 888c8ef4640e414d9c971b2d2009e057
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 71 times through 40.6s; refs: eefc7da3fb0d43feb3b3c0bd2fee4af0, 7884751afd39442caf8191e81ff18a51, 98dd39a647024c7eadba309e26256a26, +68 trace refs
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 60d5fc27416f4c8d89c98328856f3322
- **41.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: fb4d6a6faa124e0e81ae31086082b0ff
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd221237933e4844b150a3dc8fde6ce1
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 4d6d29a0533b4266b3b756811260bcf4
- **42.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3f9043e61eb6427b900f2af6b09ab14d
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 43.6s; refs: bb0881c13e714dab95cad013aab0b471, 1f26eee8ddee4b25a380ac73a81c83c5, 94e4b6f858cf464f9b3a328919e293b9, +2 trace refs
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ff7465c466a47558ea814b196c38150
- **44.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: dce12ab9acf542019084eb994d34caad
- **44.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 3b8ee8bccef74483901954e956e0101b
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 45.2s; refs: 995800adf0e94ddf990ac8664359253f, 32bfee2b099a418ab9c8ccff794ccdc2, 4e1a9ca517e248a58d85165b7e48fb9c, +3 trace refs
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 7505728e1ff4467fb0bc33570814865c
- **46.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: be863db32691402f8ca09041dfe34df8
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 3c20256f81834ed184f6ef6ddaa05619
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 48.4s; refs: fcfce51ec9a84eb58aa008815c5902e8, 61de7c3e143f4a11af1949317895ea5a, acddd64307724307b157a9448ed4f687, +5 trace refs
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 415b25d9291b4505b3d8e91d64187664
- **48.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 2a733ec6c20343df95880703f2aa19fe
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 999ec2998fa4445e8638a3d306161bbf
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 133315c246f24d098a53cb3d9ec9de06
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 278f92b894364870b9de0d991707cbac
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 320}, {"buttons": [], "duratio; visual=unclear; refs: 32ad357e111d4c6fa3fc7682ea3a48f7
- **50.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 111d0a8c279b4dc9b99adbed5ba3f9c0
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 50.8s; refs: ea50748128ec497db37f3b8011af27f5, 538f87d3b5d94d748d2dd8997bc00e67
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c52c28d873a84c06bb789ed899ca0c59
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 320}, {"buttons": [], "duratio; visual=unclear; refs: 90992b93f9d944da8a512b8acfe15979
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 320}, {"buttons": [], "duratio; visual=unclear; refs: 68bc7814c9064dcbabb148004888e849
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 53.0s; refs: ea39b9983dae4daf8cdcd6d2b0172c6f, 54cb30032e0d4557a1c8c07f8434d826, eed73a31817940cd99e01c4f3d9113b0, +5 trace refs
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: bf6530cbac634e52924593c13b8ade21
- **54.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3ed5a68edf7d430ab80448bc1c3a5551
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 56.8s; refs: b0f8a12208dc4fcebe11824e313be08a, da40019702494b2a954aa07e23b2b69f, 243bd5ae994a4394a7f61088f4010816, +10 trace refs
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; repeated 3 times through 58.6s; refs: c0df8360a4284e88a27b68682c3601c3, 877251e968464307bb1dbf908c81eb91, e66cc70e48204708baf58f6140db21d8
- **58.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 76e2e5235db04c3999484c911eef2949
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 44 times through 72.0s; refs: e002f27fb1ba4c2bae0ade4e06c06f98, 7ef760a6aff34eecbf31affd1d4affa5, c528691789134e2bad074a94cdab526b, +41 trace refs
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 328, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ffe20c314954464a17a770ecfe780f3
- **73.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 336, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1210c9d298b24df9ba3ec0514505780c
- **73.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: d7ea7501c3c34457bf1f6d1057292f20
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 352, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49c767a08a4f4b7581e7a970b07be386
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ebb7f9237b046498995c1b8a09da505
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 377, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cfb8cc12b6a41b99b6aff32e16df5a7
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 386, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef8722b379a24485a20981c4e23cc18b
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 391, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19d271bf56284fbaae95693e8d7ff293
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 394, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5465151c97ad4d238d39be420b72fd61
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1496; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 394, "y": 321}, {"buttons": ["left"], "d; visual=unclear; refs: c4a2dc242f434ab4ae460e3ad4427896
- **75.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [394, 321], "release_at_end": false, "star; refs: c373c97816d34b0abd3a1aa2e5ee87d7
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 394, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: baf08a0587e3415f8128516533a2570b
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b3b64577ed23461f83950d078789f8fc
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 388, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: b684c6cf48a342e782dfa4e9fcf0f357
- **75.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 368, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: f788533ca96542918b583e21059aaead
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 351, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca75b974793047f3b9c6c41a992bab78
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 327, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 919a81a7b0d849bc88ce5750cecd5341
- **76.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 44f5e9309d5d46e3b5be18559d660132
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 168, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77e0d08e148845df97895877367cb758
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8cbf93470cb1405c9265376730e230d9
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 143, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76f78c17c3b8490f968b5a54633f9525
- **77.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 142, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37e936c7ec0d415382bc5b48c5e90a19
- **77.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 28588752affa481b9dfd1c678a643eb3
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 142, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74708f4d21844e3a8c800fb45d42f6a4
- **78.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [142, 329], "release_at_end": false, "star; refs: ccaa222f998b457287d099503f866920
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e1d741020524d6e9114d165ee5e2e39
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1564; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 142, "y": 329}, {"buttons": ["left"], "d; visual=unclear; refs: 0c6fceee300a4c378e5e63a55ed33455
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 142, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 78.8s; refs: 356e6f7e31f7454e9467b6470c02ad68, 0809c646f2bc4a51b5a7a9245ab4378a, 0754958def1b4d3e98aa3e713b2a5dfd
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 145, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6ea1f4619224909aa55138a3226ea02
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 192, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c194503942d4e09b4a98e0c749b8c72
- **79.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 50aeda7987ac464695a886946538dcc8
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 237, "y": 293}, {"buttons": [], "duration_ms":; visual=unclear; refs: 031a3d2007c1425691b6533a09585558
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 257, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ee39b9387044ecd90e8b85427a04eed
- **79.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 257, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 83.6s; refs: 5ca9ac5107284103bb86d6c4b2b4bcbb, b73c9c23961b4794bb551df880de84eb, bc2df4e1675945e298f4066982d913f1, +13 trace refs
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 521267a731c94046aa6956de9eb3cac4
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1692; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 257, "y": 285}, {"buttons": ["left"], "d; visual=unclear; refs: 4bf77b334e4f4b18a163e5d73f6b7b32
- **84.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [257, 285], "release_at_end": false, "star; refs: 54c6aa80ade14a27a60e5815dfbb3045
- **84.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 252, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a72a3d506ff412f9dfe8c7ae84d8078
- **85.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 214, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa489ad13e9d4462b4fd662157987fe0
- **85.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: a078d05243c04e39852fa1b30f1fef2a
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 211, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: de182d257fa74aeaa8a46d6045a13f98
- **85.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 211, "y": 287}, {"buttons": ["left"], "d; visual=unclear; refs: f4427e604e5e44da8ace1e9b433c0cf1
- **85.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [211, 287], "release_at_end": false, "star; refs: e96985c007b8473998cdb41bb90e4617
- **85.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66abfefe54444693a37ed29db2608671
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 221, "y": 286}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab524bb8b132434cae4927143d260678
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 249, "y": 281}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7136684179d40a9bc05ec4dabab218f
- **86.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: d348ff353eff46e883a6b6c10cbce5af
- **86.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 254, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54ea1ec216d447428e66d4868c7b4123
- **86.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 26513f2507e84b82a7b660cb91cb7618
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 254, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1d285e43fdb4b659dabedd5cdd90af2
- **86.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [254, 280], "release_at_end": false, "star; refs: fad28e4fb7f64b5493ae53a1b51a040a
- **86.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 5ff3a9a742bc40a5bccb2d20d3541a74
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1736; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 256, "y": 280}, {"buttons": [], "duratio; visual=unclear; refs: f80e0b5dbae54e39a393db43154f6a42
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2db829989704778a3109d9ca54dc6ca
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 281, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84f8361104e941c7b9cd3cf1d29721e7
- **87.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 0f0d39b78d0949a3b44ac96ec31a8c21
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: aebaa4c4996346fcb0f3a5a43e154ebc
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f4fa2e08c9b48649075888a8bb19b37
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 282, "y": 277}, {"buttons": ["left"], "d; visual=unclear; refs: 495ff82104c442549f88f5d9cd4ca589
- **87.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f2da54ae39354896a100df63479def42
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 296, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5040756535148a1b97266ee23c2114c
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 317, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: 728bf456c0ac4359b72b2ab9612c5c8f
- **88.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: e5e70f64068a438499f2263bff7408c2
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 338, "y": 272}, {"buttons": [], "duration_ms":; visual=unclear; refs: 382808fbbfb0405282853dfa3d6c43ed
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9104da0273264a68b2a46c6287489d6e
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 348, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: 140d0c787a9f4c0d8e70b41209ae9a3d
- **89.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 66992df622384b13ad0ed209bce01716
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 348, "y": 271}, {"buttons": ["left"], "duratio; visual=unclear; refs: 0369adc1d886431cb975d37f04b51f75
- **89.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [348, 271], "release_at_end": false, "star; refs: cf714a3ffd2a4a3d938ca8c898fa0a75
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15363206dd324f0aad77f35df757fac2
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 348, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: da46e5db6f5e4691bed3c1f41c42149d
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 355, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14c7d170e1a94a6f88511d1b06439bcb
- **90.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 371, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: c536e21ba4b9462aa09a2970230c5006
- **90.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 9fe89ddc7b9142f8aa9ecf1f3ad5539f
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: 362987403dc04ca2860141a0acbddc85
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 374, "y": 271}, {"buttons": ["left"], "d; visual=unclear; refs: eb5a7dcccc144bdc99bc43f695fbcd8e
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2af95f8412d4fa4a21d9a84e27dba30
- **91.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4933962cfd0b49368ec93b5ff4cf36d8
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2ce121910bc4dbbb916f24001a97909
- **91.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0660221b25c433096bc01e002a9f020
- **91.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: e432720e5d2d467b897a1eea76a74f9d
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4404a701724d42e6aed4f4074e52854f
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5416f6ab03f9481889b5360f6e7cc718
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a0d8ef2ced74148b211cdc3be2b8c61
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cbcdfcc83d24f1c83c61f67c020b6a5
- **92.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 525cb4577118469a93ef49fb04286fc2
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: a91e33699dab4f9e9f53e759e98c30ec
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37c50bd119914a7aad90a611d45588cb
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: a254b7b2616c4c859becc7462910c239
- **93.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 315], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 4ec5ff5beafe42b482845b8c83f24172
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1e3a3e241394f8ea237ae95704f5fcf
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 374, "y": 315}, {"buttons": [], "duration; visual=unclear; refs: 192ee761de54455faa1930bf6c2363b2
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 94.6s; refs: 6e9cec7d78324355b1ae60206aafc876, a3ff8f6d21014b1aaca85a9940200e7e, d68e73330c4e4f8596df2eda6b5a11b6, +3 trace refs
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef1feefde6f34692a26b64974a3430ca
- **95.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 315], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 88ca0da097064c129380796b9bf7258f
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: 561f428fe51b45788e509f8585d84752
- **96.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 315}, {"buttons": [], "durati; visual=unclear; refs: 7ecf18952dd943e58c56265e74396318
- **96.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 315], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5dc898884aaf492daeb874ff32eaa9b7
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 97.0s; refs: 80d5cbcc53e742c2b10c9850a1225dd1, 5ef80fd17b3946428fb679831fa19a51, 83e2023cb276473ea473f09b942958c2, +2 trace refs
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b3dccaad4ee4711b4d4ba8d7ce9a37b
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: d91cc741b66f4cb8ab5ab3b5702b3eaf
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e71a208d1a042c08a2eae42ea4ab939
- **98.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: d6297c5e4b6440b9b139b0061b154730
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9217db192a454ce6a6af66efbfc76319
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 99.4s; refs: 8e2ca5134e66481d887b741441475c2c, 28e0c8212e8c45978560e1cd22dad407, 037fe3363ddc48b7bba74966de81a5ba, +2 trace refs
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cc2c0b72ab64d92b63df243d8c37c73
- **99.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: a920ef9876d44b6c84e46a388c154b59
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 100.2s; refs: dcd5166b7f0d4c0db56caf551cad79a6, 6cb7638cee5f442bb36dc31f78b5d92b, 3944885165ae4847a9a31bebb88545b8
- **100.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52a07bf957bb48abba45a77d36a73262
- **100.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3422434306784f858d0e54d981218e2e
- **101.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ff126a5992564c59af0ae06cd90d151f
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: efeac1e95b3e4c75976b5afc4be3d51c
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f124c05215b0475a89f4fab342ab286b
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07136e208ad2432eac04bf0a478255d6
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 104.0s; refs: d575407c8afb4476a90ae9aa12df82e9, c41b1e157f8641f490df27730d039acb, 4d2ea6e42bb2441fa9778f60f6588e0f, +8 trace refs
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d7977986dca2426cb21c1693fc148d91
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 107.8s; refs: 3954aaa7a5514419b86df799c587a1ee, 9ccf928548a34dbaaf8ae433a3e42c50, 1840bf3f87ef452692e87a6bb1c05101, +11 trace refs
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: a002a98628d04997b9fce9b8bffc4df0
- **108.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: eed84a662061488cbb4628789f92fafe
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 109.2s; refs: af230d0be8e34f799bc2e0bd95358615, 770a9ddfa682418aaaf47b2e4ada99ce, 1eb9497a4d614ef1ae1c17f3660277db
- **109.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3b36b51922840f3b38d8ad0bf7186ee
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 9 times through 111.2s; refs: 914723c17d1040e1b8c1b775ba212061, c9318fb8def643a3a1cc79540aef0341, ea572dea72b04f6e83a0b99f6f04a881, +6 trace refs
- **111.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e4694ff14aea4f44a75c2682176057c0
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b60ad8425784a7b97422455c2959e0b
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50089264da644bcbb712bc78bc3a8fb5
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 114.8s; refs: b15738da60b8497f9dc1e7f01fd798e2, 05c3448352ba4f01a7fc3a71d00ccdf1, a595ce058f8e4e5d9914f42c1960bd63, +10 trace refs
- **115.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 116.6s; refs: 7bc86fa0cf384d2b8484498a1d83f0aa, f63a71b3930b485984453707395e8ad6, ddb135651e4d4bad8344329efb23fb7c, +1 trace refs
- **116.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: bb74cc5586c740a0804dfd4b80d7bc6b
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9d3d7fb4a2374fe198bbbd287f2419f5
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 119.8s; refs: efd48229825a4889ac8dbabdba5ec922, f1aa3440ddc9401480ca577819464088, 404d7defe5c2476d9f18e22146e5369b, +8 trace refs
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68fdb70a410e45aa9fed51d9dcef6250
- **120.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: eb1ad1494ba0418bb349e9d809e8f1d1
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 122.0s; refs: 9112ed2c0d38480ab3e1daad75695dfa, 177295ee452d4d13b48736ced5d79c52, 172bdbba869145b0b6e893267b3c5724, +7 trace refs
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 12 times through 125.2s; refs: 621db618e1b84fb2b2ef7f7e71897fc2, 918de19bf888466bb25291c94486ffa3, eaf865e8a19b425a88ba08699825a075, +9 trace refs
- **123.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: e9f834c2f7b242ef88e55a1191f29079
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 428d20be26624c758914b951f2950c00
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 631aa769ff60440d807a0a3b6ef7438a
- **126.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 128.2s; refs: d2c8e7f34332483abcadde43bdc26f81, 284b151603ad407e9ef95b51e5da1f92, 9b94e70f804742279634b4a41027a477, +5 trace refs
- **127.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 600a261cbc24419b8d874c73438afecb
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: f1cf0a39f3854bf984b85df8a6dbd8fb
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 750e49332b5641968e1ebec07d535782
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 129.0s; refs: 542918520cbe49539e9649e3399f65dc, 3b7f87b83de8470ebb2c48855c7d508f
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50d688dd72d04136a610d261e91c1c15
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 130.8s; refs: 34e1d3eaefda4af2b962800ca5868c42, dd367c434e2245e38ad2a6ae3d47b3df, 17197394ebd24205801b3a6187aea646, +1 trace refs
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6b237f6a71d44c298e00a11c377b5e4
- **131.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 6ae5c6914401443eb479b0df0e47cec6
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 47816b72bd414f88a45b2c0f9b383cee
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9ce598dc6c624bb189e865286837dfa0
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2831993d32a3430e807e9227c96ef64d
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 132.8s; refs: 689ef48d720b49a3bf67b995922be945, cb5a845d903346f697f240c524d4ee0f, 83c65611e8484d3bb22b3228708c57df, +3 trace refs
- **133.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06245ee43fa848c2b02a13cc10557b65
- **133.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: be3be1c3be6d4c5eb74d58db5c23eab7
- **133.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cfabe223ef8e439f9905e492dfebd9fc
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 134.2s; refs: 62c1a6c9789041a79ed5db3fa01bd387, 5b049b2732b74386b85562ae2291538a
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bdfa951e52bd47c8bc84d462a4c87fe8
- **134.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25d5812383f5450f8b76a73331407725
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 29fab713dd5c4ee59c9208cdaa6db666
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e48c4406d0740fd82e2f3d19a44da8c
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 358d120f83884f48b7d0bd466c0077e6
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 135.4s; refs: d2e7958a85044f65af913ff4c373fea5, 986c20523bf94f1d8e5dd0af7c2d06ff
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 073bc9c53f4e4700b01cd869e8a20091
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: badbfd431a3c48bcbca5cbd24d897b2a
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 136.2s; refs: 6d9b4f3393194fabb97c615fe90e321f, fe4f0e279d7f4bad9e49be3309687621
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d837b926e2834567878a5d44f8f92c0e
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3270f067b43c4b369a4d6bf135a4eac0
- **137.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 22f218892f5d4e2ba37279e4d43770f8
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 729df63f356944e8ae65b4947c9b9eaa
- **138.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80bd986fc1454f4cbd52160b3cea3a92
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 139.0s; refs: 502abba7ee934ee58008b82069da50b5, eb686ff6a00f4e8fbf8fa1cd613f12e1, 9594c5a64c6b485fa060e19e8a4dff23
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41815fb46d0a42babd27bb269b9d2d35
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 23 times through 145.2s; refs: cdf57475addc47a79fd52caf153eba84, 37fa25ebb6cf4615885f4bc1849032fe, 86b9fe69d7b34d15bef2b199dc69172e, +20 trace refs
- **141.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8bec78174b3b4caf8db2d8dd3a5e007a
- **142.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcefdd31b0344594939904c147d145c2
- **145.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae7a7f9067b440ddb06c1972da376ae8
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 150.4s; refs: 28451c657cf04935be64127f7df664af, 8d2b667c36e54c2f93f8c2a6fbea9727, aef351435cf74244a759d72d0f0ac17c, +10 trace refs
- **146.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0b5827969cf54338a46fd5ff9822ccfd
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c35d3fa68b14409986cb7b321a5fd755
- **150.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ad4d833b34f2498c97a80fba40aef9ba
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 153.4s; refs: b8e7f229958f414a983cd9a29c8e5c2b, 2cea15fc84294667b7207682e2aa5aee, 4444677680f749eab47c983b37714807, +5 trace refs
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 157.6s; refs: f73d3c92ec544df6af50afb3c27f28a6, 933acddb5eca4132a693d916d4c688d8, cea49bf03e584dd280801bdfa41da702, +11 trace refs
- **155.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: b77969366bc14b26b1663aaa12ba7c41
- **158.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 55b77abff5384326b6e57cb762bcfbf5
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f729a8c2b59d4c1a8a17997d2800fca9
- **159.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5df0cce2b0844319ea44abcac718024
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: e69bbda8f54d45338e82a52fab97e813
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 161.2s; refs: 409fdde923184c0c938fa6ca9aa2b8ce, f6e3d3ae903f4ee5bdd6a4097eadf497, 666370a4b31f44d2adca7ff74983aa6b, +5 trace refs
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 17 times through 167.4s; refs: 5334a715b94d438f8c13d08a417d06d4, 1814bd2fe2c745a4b899c5e54a49a3e6, 519f28a9007643afb21ff2ef799c3ec3, +14 trace refs
- **163.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 2f34be97a22144b7a73dedc12c9c0fd8
- **166.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 95ffe3c9719844b1882befc4d9aa9b34
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31c81c1022b34ac4a992d9d0e1bb3129
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: cb4f28fdedfa4e659d6bda14f701dd83
- **167.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 169.0s; refs: 4f36e72df3f74150bf055d354917e78d, 5b58e0ee111e4177be080cb1ceec92d1, 83e704b4b7754dc4bae33d5a216fafb1, +4 trace refs
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 02bd8ae549274c1db7be242ee513bce1
- **170.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7747bc3b67a846e58af167cfdcf7f20b
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 171.6s; refs: 38d8e408743e4863b79efcf3d39cfd2b, f745b57c087341618642798e80d209cf, 0a682b2fdbb047f8bbcb6df30c22d89a, +3 trace refs
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8e84a677032d4a7a89a938580e64776b
- **172.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 2a4cdf68c2cc45c28457b18925ed1ee0
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 173.0s; refs: b84a0924095f4b2b84be0d9d4e5eb27b, 1140d4e9946f4edfb7d5928a2ccd3ba0, 1c6fd2f6f7f24c6a939f0c2005c96806, +3 trace refs
- **173.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5cd5aafd0bf04829a72d498dfe648ef3
- **174.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 06b16029a51644a78daadf9f9f6df5ce
- **174.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3698dc7a9b1c4deab65ffcafe6133d25
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 503de21585944dfaa7680a4c6644015f
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 976c288aea1047abbeb458744e33332c
- **175.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e3cc7d2fddd147679d3f157a8e5d8a25
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 007c0552c3994e0d849e886613bf98ee
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 177.4s; refs: be5e0a40b1df4ab6a2271f7bd891a8ae, e1e4634a2a0841eebb1f4eb7df39f32d, 7dcff75477d34fc89a6732665668b3d3, +3 trace refs
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 54e03a8f990643e0b5f12d1e87864edf
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: ccef17dc95d04645ab6cf341aadddff8
- **178.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 07ff90267ce34e929cedb661ca66944c
- **179.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b3770d22ce8945ba834ccafff73b430f
- **180.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 741ad233c4ab41ec87c6b4ab20cd08d7
- **180.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec5e5391d3804ea78b8b3c6a64576271
- **180.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 181.6s; refs: 65e7e2633edc4730875e5256d28fa8fa, e034c747133546c79b2cfa7dcfb96b32, 9f6fb611ac834bb1816871cf789619cd, +5 trace refs
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51edd6b597934d3e88a2d7087401dc4d
- **182.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: d62bcbf7a37c40b291fca12cabcaed52
- **182.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 182.2s; refs: d1a7830d2e20478d997ff32fe6f1a7da, 93661cf683e9482393c9099ca1d28a85
- **182.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 182.6s; refs: 1fb1fdae855f4d48903cb2c6a6880e63, 49fabe075b78443594eed436e5dfa5a9
- **184.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 15 times through 188.0s; refs: 9f35b5c54610445fbe5016da63c9143e, bc1a2ee2198a4b9699bb119d0f65d696, 97aa61a461f54fdca0db9ff7c46ac4b1, +12 trace refs
- **184.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 919662dd94704c309e6b57cc24d509de
- **187.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 254e3d22e3304cf49c1a524ada4a1f04
- **188.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f7da6ae350c4f8a9ccf5dec16f47b04
- **188.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b47c42f014e04a43bffa29aed5939e1d
- **189.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 191.4s; refs: adf9dd8936c54fcfb76286e4c3a163be, 4f4aa88649e94a4981619ad078ff6e0c, c2f439b5a7d64192b9f6d80d1a887aa0, +5 trace refs
- **190.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aed0ca89873a462e9f6b538e74761f9d
- **191.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7d3ee0249d024c638b1cb8b8ede67a1d
- **192.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 192.2s; refs: 9af5558419d54a6cac1d8f4fb1f9e891, c59e24e0223e4228a9978f75b24bb230
- **192.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 577c759dc5e44e4f99e674bf4a2157bc
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 0376d2d5f5ed4b9387fd47574cd2d5ba
- **192.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f57691e39fe54a7d9c138d7bb3ccc002
- **194.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 194.2s; refs: d649d73baf9b4db69009fbbde9aa3fe2, 1dd5008875d04af2a7d43f273509bdb8
- **194.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 916cd04c5f024e45ba89c85a2a157434
- **194.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 0d1e638946034522a93464b08c547831
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: f13a4672efb94c6082c8ea721afa2336
- **194.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 196.6s; refs: 73bea2f2693f4a3fa477e1eb6620b209, b32f4f28cc894e2ab2f5fc0ec4924eec, 3d63b70a05544a42b21f6d2a0a72de84, +7 trace refs
- **197.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 54639d672e6d45c0ae1eb75b35ced0ef
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: e143b7ba33d647378790cc0a163618ef
- **197.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8956e19caa34b44bab6dcb0354f6dc2
- **197.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 0899557dc4c4433cb47c84c30a7b2c69
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b6fb5a1c02f14b33a53871e65998c9fe
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 198.6s; refs: ebcdab00bcfa4433b6d136c8252a1f96, f4d797009cf24a6ba408121455f2126f, 140ec257c71b4d11b67ce0a3f2f3df8e
- **198.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 199.2s; refs: 66ca4d752d584a1bbedd421141a09c03, 33fae44ed87147c88cdf91b52438e46f, a3e323fd92e548cc9d3d8d675dcbf09a
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 780057e7e58c41e38a1271cfb33888f0
- **199.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f175a42170f4e5c8a5d75f202aaa0f7
- **199.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad7eac91332c4a71b942987a5b73c816
- **200.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b21237221f854a158805e45af07e270b
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: eb154257838f48819f9829c5c69c8140
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: cda24ea435014381adb324759ffcbcf1
- **201.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 9023926c8f5648e49640fe559d672043
- **201.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2f53cb9162fe4bd2991ab60108fb32cc
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6562d2a355e46b492fa863dc456a653
- **201.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: c90a9119b24747f89f2e06d68775964f
- **201.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 203.4s; refs: 041d14b8f53b4a70a3a505efc45f9cfc, 6e7ecead9c734a6c988e2c730f30b02e, a92b84239ba543638d19f286c4e6b2de, +6 trace refs
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0fd6277980644247936b574ee80b7820
- **203.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 528fb850d6ac46eba1f7da3a0d0c70a8
- **204.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 83ac3db9f6cc4afca25d81a92e6e6f37
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 204.8s; refs: f8168589f8df431a9f002e01b8ab85ef, 20bce41425954b3687613a746ea743ba
- **204.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e921a1edab5d45f19f3dd4222f14e328
- **205.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e72e20b8e7dc40f897c5c65b1ed69b27
- **205.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 205.4s; refs: f902dcb36cff4130966cfd42d87d27d2, 290470a975424e5fab70ecc453fc690b
- **205.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25587a17594f4e9ea37d476353840225
- **205.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: cefed27373d246388c6f5285bae272db
- **206.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 97b0c55b92c4497ea6ed0a9847dc0321
- **206.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4124; action={"params": {"dy": 1, "x": 374, "y": 320}, "tool": "scroll"}; visual=unclear; refs: 89e8aef6383e4d6c95a17196b0b24a47
- **206.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebe9f799395946ea8826d8caecdc6445
- **206.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 206.6s; refs: 373f3e8091644a7eb86721479f57c079, 583252072cc94f698df63902ef8806bb
- **206.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d8bd4ab5feff4cc8a87c7f5ff8b1aa61
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 434eddaf4e094997a83eb58c7f54acb4
- **207.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e2770bfff9504f2980740f60be73c77e
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39da1542284a422684e6fa152a25c792
- **208.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 210.0s; refs: 2ccff2e572c84545aa537e43ac842f5a, 44b27542db4c4ab191ed395fec07d882, 12d518929b854f53996fbfe565fb047f, +5 trace refs
- **208.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 74d8a76b16414834ae094e8c86255d43
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 211.2s; refs: a641bb7d1d784a4d9f903cdb2a6f987b, d2213d7332484e2fb3d16c3f1e865a55, e40d05cad5c845b4a7c9c4d20214b61a, +3 trace refs
- **212.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: f38bd451ddde4c5b999d10ce73321b29
- **212.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 952a3e3be40d4728befa9051d19d11b6
- **212.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 214.8s; refs: e7eb083668cf4e8487cbd7bb74780067, 3e9cf557805241bdb5b6506e553ba278, 966b90f2da9540c7b60cca916d5f30ba, +10 trace refs
- **215.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 216.8s; refs: e4bc413926b74d47a3d65fe63925b2f8, 05f5df2426b04fa9b18e908ad42ad990, cb3e180f638c4e449d803253253c05fb, +3 trace refs
- **216.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 33e5fe2ac58f4059888f57398dfa3162
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2de98393b8184626b7927bb333b32562
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: db9f0fbb944045688ebf839ba81a0c21
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 220.4s; refs: b617edd9e7ef407b8a711d253e757b35, 9cbb1577472a400b836b3ec4d86da5eb, 5ed06c9f66ca4bacbd27a5cfdae8bf09, +7 trace refs
- **219.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eefc877a19f848898a49d5a8bd15e87c
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a71f4bd4c4f4fc9ab9b9861ff444639
- **220.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: c6c4f0f9993743b193ae054930635699
- **220.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 221.8s; refs: 950978b0c614414484d4f8b94f3c4af9, a4aa36784b3e4582b2a1897cefd87c7a, c0ceb88b96074173b4f85cffcd46c43b, +3 trace refs
- **223.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: d599f88ab3af481bb5bc4620bffe348c
- **223.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: af5e0e55d16c4c418a1be8beb0d92b95
- **223.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 224.2s; refs: 6680d06874d144688aa4138393ca65ef, bb84573ed5bd41b78965d280c07a7e13, d3dabde1214e4c49894d74b0556ede0e, +3 trace refs
- **224.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09956b1e418c433596cf505819ea9009
- **224.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 3075351481ec4ac88ae5774d1e498f06
- **224.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 69a92414b5f34a4db072701a731b4819
- **224.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 947de97fbe3b48dd9d311570702d0703
- **225.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 6a16e14d3235480eae9752ff681b916e
- **225.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 36008e467d1745d2b2ecc9886b7d66a4
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 226.0s; refs: 4e6209cb793f4546ba26a1dd6a938e7e, 13dfb996e83147c1820d1b4494c42307
- **226.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3109b85025f343ca94c56a033c939e92
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 48931ca2da3b424e978b6049d9ad2414
- **227.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5da44418641441ae9da388b591aec1f8
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 98da24887d024f8aa6513d1459d954eb
- **227.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 12 times through 230.0s; refs: 68ad13645adf4ecc8ff7dda3f294a211, 068f80a9c88c4a4082c91d877ac27dd7, f3f4b12f880640fe9fbfa7658935532b, +9 trace refs
- **230.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5663f7b8aebd44a5acf4ad3d027191fc
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 233.8s; refs: ad1e1a801ee54e488cfdf9c6d15466d2, 944ae562ee3447abae6806ab25641b33, 5552490ecc074be6b7ddf0a21091401c, +11 trace refs
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f8ffb23245c4489a9b1a7b297eff282f
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: ea44895fb59d43919e96526eba98498d
- **235.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9cdca87dca9d4d03b6b3fbb9eefaa7a1
- **235.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 237.6s; refs: b3ce740ce6f14c629404e5a33f57a527, 3fdec25dd8bd419eb2194ed91c4ea9a3, a8202a1eb28b4317a5549700cf34a40a, +10 trace refs
- **239.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 241.8s; refs: c51b8cb6cf0d43099a4a4947a5917d37, 01ae07e97c76444caab153e167382716, c4e661f9450c4fe3bd1a28cfdd8cadf4, +11 trace refs
- **239.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 16955da33d6f49c584bcc9332e09da21
- **242.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8541bfa9e8854215a48ad26dd811959c
- **243.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 243.8s; refs: 82b30dece47b4675963473eb61fca0dc, 99bb44a8da2241b3aeb4653eb321269f, 8d667dab82e84636ab646c8f169791fb, +1 trace refs
- **243.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5db28068ce494e7fbb29e2d9d279465f
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 3fb982ab1ef444d6b4a121c0357c9358
- **244.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 398f9455040d4f529d0f52408faaf55a
- **244.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 245.8s; refs: 56f5ce4801c946edb2ae17d8e2d4040d, 7fa5ac39e87c4dd3b140cd79f5a833d2, 052c020841754436ba72dce769e4a0e5, +6 trace refs
- **247.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 1b37309c5ea74b95a627b18bd153905a
- **247.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 1fc24b2f66464be5a8b3cf36eb9b7179
- **247.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 249.8s; refs: 8ab470521b3c41edb883faf5ac67a776, 30b6578e248c400eae0bf1cf9822541d, 66797e40bc3f4f8ba4ba4e4bf02a7e82, +10 trace refs
- **251.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 252.0s; refs: 05b96ffd9a004b57a6c9035b23934a43, 5f79c1aaca314d05bdbac63e86b8ae8e, 62260b4de815450fba1a29177a089aec, +2 trace refs
- **251.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [374, 320], "release_at_end": false, "start_f; refs: 7a54c40a7e694eecac32891b166bd52d
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: fdddc2aa3f8c4a62a50eb0cda169db0a
- **252.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 21 times through 257.6s; refs: 4b7bd11b4e774f81b8cd652e9aab9833, a16db3206a3944b19a90ed7a00ec8c09, d0356bbf23904211b18a43bd5649b063, +18 trace refs
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: f686c699af2a41f88fe9f7996e386c3b
- **258.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5d21d3392cb442efa34c7cb5bbdb4fbc
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba24d58bf2f34d71b1a79c0dd052e0d0
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 17 times through 263.2s; refs: 48f4ceb6f5334e5d8da04089fe13298c, c8d42ee9c3df4d49a583e9c6f5aba7bc, 14dcad04666649848a41882f263caaa9, +14 trace refs
- **261.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f331204d38d24b919f17ea38e2cda478
- **262.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 064bb22fe96f488b8d17e53adb883127
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6fc4915f37574470a786e467ef2ea9df
- **263.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 1990cd6dd5724ec990ef275e8429b769
- **263.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 266.8s; refs: 6be3678a639e4aec8ab258d3670e4ab3, 27ba944d4aac499e95b2af970feb4703, d586359f31a54533a42c64c97c2031fd, +7 trace refs
- **265.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 368415aa2ac54988a26a053b3dc66d69
- **266.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17352de519d84de18258986a27cf7ede
- **267.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: ef60590138614c4080ac649d39ad3ed6
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 267.8s; refs: ad42b1387d114ff890a0230a7a213a63, 13192eb843684204ae5d901135e6c910, 7024952d72594178a4670b6aefda9ac5, +1 trace refs
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 94991c32a4f94cdcb7de1dd83caa0a5e
- **269.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7eee13b17db0457780344afb3d9729ff
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6ad6fcc4dff4a698a8d67242fcfd6c9
- **269.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90f78d9d207e47938ddc7a98170eed36
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 40baaff1cfb9475fa594b9a65cf1bbdd
- **269.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: fb2d6a5607424101bc708977e3694f79
- **270.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; repeated 4 times through 271.2s; refs: 71f5ac2847bf423a9bd1adc8912b974c, 7e040d0adaf548b3baf13d0bc79e546a, 273fe2d6dce749e98c8e0575f388a927, +1 trace refs
- **271.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 61fb4c2dc03048ac9937e6016a2694ef
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 272.8s; refs: 04dfa501d3d9470abcfbbdbf8dcbfdbb, a1695872b78144eb8e8005b77a4f0f5c, 355570b1ee8b43748cd167167cd8e775, +1 trace refs
- **273.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c97b3d3613734075aa83e639312aa2c0
- **273.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w", "space"], "x": 374, "y": 320}, {"buttons": [], "d; visual=unclear; refs: d24f0dd1cf5246efb5266effb758c23b
- **274.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85b61c7d11db4c9ea96a578b7bc9d460
- **274.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 13 times through 276.4s; refs: 716b0ad9613f4fee9308d3c37dd07785, 2a99a52f88714fbb9680288b1477a412, 3c92a4759b834423803dfc9922274d26, +10 trace refs
- **277.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5aee9d79236d4bedb6999c01eea7618d
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w", "space"], "x": 374, "y": 320}, {"buttons": [], "d; visual=unclear; refs: 27a9b1f16d654ab78905894c69e135ce
- **277.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5605309f171a42e392a47af1b3eb2397
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; refs: d1cd4ba18bf94f4492dca81796f0c9cb
- **278.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 278.4s; refs: ae924ef8eb4a4881a5e8b3d4488cae52, a7d1f1dfb3c74883a74267e7de449669, bad7a06f55554e60a4e8323856f786db
- **278.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: aa35fdc998ba46c58a3e2caf8f85cbbd
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ca5fe53cf0c649d7bcb07031e2478296
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; repeated 23 times through 284.0s; refs: 677ec237e43542d3bce738687a012935, 71adbdbfe71145bfb8c3e667c4a7215f, 410da57c24894c6786bf129616db9091, +20 trace refs
- **280.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8146d99ead9d4c0a9dc5bc7d07afccc1
- **281.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcacb07ec5924409b555e38d4c037822
- **284.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9a0c625ac084b64b68176c2191cd449
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w", "space"], "x": 374, "y": 318}, {"buttons": [], "d; visual=unclear; refs: cc7a457c538140e083a0c699372f195d
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a7587f44668415fa7ec18b953841fad
- **285.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 289.2s; refs: ca5d4f9243954bcfa2fa5474aea2daf6, 2cbcd9d42c0d45cfb74ed7cb05ad679b, 476c8d5dffb6455fa12b8c2c6e2c1b96, +11 trace refs
- **288.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b7b50689d6c44dcb8089bf3ba52c8170
- **289.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f217a441b3f478d96a9b8f708254e3f
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; refs: 329d176494d34bf381d92399fd10680a
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 290.4s; refs: 1027c9aec756459b8c7a957f6d7d7dac, 42697a5c6a0c4917963f334837da8005, 82dc4c11c0d0457db5dd844487009131, +1 trace refs
- **290.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: db9cde6359b5490c92784e8921c1f4f2
- **290.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [374, 318], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 87edd76a47604ac08a2fb11905fa10d8
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 374, "y": 318}, {"buttons": [], "durati; visual=unclear; refs: 8d7457b37222499a96e63bf5ccd672c4
- **291.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 291.2s; refs: d6a1924b344040d19c245b16193f7e75, 189ad730f6844736bf5237cd99a5fbc3
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 374, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9e332f156ae40aa9e8a9f251f7df216
- **291.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 294.8s; refs: c5643755b5974a3191f93043fda4b436, 7d52150b12374519b771815ba807dea5, ac9760a5194d432a8890a7afb30d05ad, +8 trace refs
- **292.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e783a8e9b3ba42f4a29bcb68e0d2279d
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3681c4feb36a4cd19ce5d97adec4aeb7
- **295.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; refs: 0eae6ad4eba442149a48d5de16e9edc3
- **295.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 318}, {"buttons": [], "durat; visual=unclear; refs: 9a8ebd589b9a411c9bdde51607734f5f
- **295.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 296.0s; refs: e45c1d9457d44fdd90d93f646f70eff8, dae4b59ef5d1467d84a5e03f324c67ad
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 374, "y": 318}, {"buttons": [], "durat; visual=unclear; refs: c093f70658bc443b89053cd0d4738ac1
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; repeated 7 times through 299.0s; refs: f90010abf9a142a2b1eb2c22217ad895, 50e90a86e19649c181b5e79008fa0033, 54bec44a12b84499ae4efde563c651fd, +4 trace refs
- **297.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7306e05636d942249d6fb7e31d69278b
- **298.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 707f50a24bca4acc9ff4299d05dd7f87
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 374, "y": 318}, {"buttons": [], "duration_m; visual=unclear; refs: 506d1116ff19417e8e4e67137a3d87d3
- **299.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w", "space"], "x": 374, "y": 318}, {"buttons": [], "d; visual=unclear; refs: 0fc02495b4c848f29c2423c6e8b030c3
- **300.34s | G4** Inputs released during interruption; refs: e08baffc47a34804a2ef4a79272307ef

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `42.039s`; investigation duration this resume: `360.708s`; cumulative investigation duration: `360.708s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1254.205s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| LUM-GAP-01 | timed_out | timed_out | 200.291 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| LUM-FORCE15-01 | incomplete | incomplete | 104.577 | 200.0 |  |
| LUM-VIS-01 | incomplete | incomplete | 55.84 | 200.0 |  |

Codex reported 3 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


