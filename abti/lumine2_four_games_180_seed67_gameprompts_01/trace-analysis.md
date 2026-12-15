# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.67-lumine2", "duration_override_s": 180.0, "duration_s_per_game": 180.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_180_seed67_gameprompts_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06310263728837673, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.06310263728837673, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 37326, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 362, "inference_events": {"count": 362, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.23547765400144272, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010744147002696991, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2467505239910679, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.14756584000133444, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007340034004300833, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15516608400503173, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.14350661799835507, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005342953998479061, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.149117124004988, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.14393154600111302, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005202350002946332, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.14938185100618284, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.15630666600191034, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005299702999764122, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1618656939972425, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|action_start|>0 10 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 362, "tokens": null}, "bytes_written": 27894558, "dropped": 0, "dropped_essential": 0, "events": 14666, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004338483005994931, "instrumentation_overhead_s": 0.7337607243098319, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 513, "saturation": 0, "serialization_s": 0.21158674368052743, "total_instrumentation_overhead_s": 0.7337607243098319, "trace_bytes": 27894558, "trace_writer": {"bytes_written": 27894558, "dropped": 0, "dropped_essential": 0, "events": 14666, "flush_complete": true, "flush_duration_s": 0.004338483005994931, "instrumentation_overhead_s": 0.7337607243098319, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 513, "saturation": 0, "serialization_s": 0.21158674368052743, "total_instrumentation_overhead_s": 0.7337607243098319, "trace_bytes": 27894558, "write_errors": 0, "writer_busy_s": 0.4175948158081155, "writer_terminated": true, "written": 14666}, "write_errors": 0, "writer_busy_s": 0.4175948158081155, "writer_terminated": true, "written": 14666}, {"agent_metrics": {"inference_attempts": 422, "inference_events": {"count": 422, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.24736522100283764, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.023441340003046207, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2716896870115306, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.152336020997609, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009862006001640111, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16245807500672527, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15221496499725617, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008690941001987085, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16139337900676765, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.15124961599940434, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01161689599393867, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16318280500127003, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.14971109200268984, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009404679003637284, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.159521883004345, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 422, "tokens": null}, "bytes_written": 4998535, "dropped": 0, "dropped_essential": 0, "events": 4076, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0026636850088834763, "instrumentation_overhead_s": 0.18257407659257296, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 424, "saturation": 0, "serialization_s": 0.07408432080410421, "total_instrumentation_overhead_s": 0.18257407659257296, "trace_bytes": 4998535, "trace_writer": {"bytes_written": 4998535, "dropped": 0, "dropped_essential": 0, "events": 4076, "flush_complete": true, "flush_duration_s": 0.0026636850088834763, "instrumentation_overhead_s": 0.18257407659257296, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 424, "saturation": 0, "serialization_s": 0.07408432080410421, "total_instrumentation_overhead_s": 0.18257407659257296, "trace_bytes": 4998535, "write_errors": 0, "writer_busy_s": 0.21394381629943382, "writer_terminated": true, "written": 4076}, "write_errors": 0, "writer_busy_s": 0.21394381629943382, "writer_terminated": true, "written": 4076}, {"agent_metrics": {"inference_attempts": 406, "inference_events": {"count": 406, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2600700729963137, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01598213599936571, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.2768805939995218, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>-50 -130 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1897632740001427, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009968317011953332, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.20007080800132826, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>-240 -260 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.16930736700305715, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00886716099921614, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1784457980102161, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>85 130 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.18070507601078134, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010285341995768249, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.19124159798957407, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>75 125 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.21647682999901008, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009458480999455787, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.2261701920069754, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>105 125 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 406, "tokens": null}, "bytes_written": 3990898, "dropped": 0, "dropped_essential": 0, "events": 3616, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002504318006685935, "instrumentation_overhead_s": 0.16162839739990886, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 346, "saturation": 0, "serialization_s": 0.07125150272622705, "total_instrumentation_overhead_s": 0.16162839739990886, "trace_bytes": 3990898, "trace_writer": {"bytes_written": 3990898, "dropped": 0, "dropped_essential": 0, "events": 3616, "flush_complete": true, "flush_duration_s": 0.002504318006685935, "instrumentation_overhead_s": 0.16162839739990886, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 346, "saturation": 0, "serialization_s": 0.07125150272622705, "total_instrumentation_overhead_s": 0.16162839739990886, "trace_bytes": 3990898, "write_errors": 0, "writer_busy_s": 0.2401531494979281, "writer_terminated": true, "written": 3616}, "write_errors": 0, "writer_busy_s": 0.2401531494979281, "writer_terminated": true, "written": 3616}, {"agent_metrics": {"inference_attempts": 822, "inference_events": {"count": 822, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.1840329500118969, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.369100836105645e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.18454008099797647, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.10893388000840787, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.349399437662214e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10916288000589702, "observation_id": "gga-1:off_line:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.09774898499017581, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.46960116783157e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09798437700374052, "observation_id": "gga-1:off_line:20", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.09831733199825976, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.542800211813301e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09860415999719407, "observation_id": "gga-1:off_line:24", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.09981134500412736, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.4836001102812588e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10010723999585025, "observation_id": "gga-1:off_line:28", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 822, "tokens": null}, "bytes_written": 23685409, "dropped": 0, "dropped_essential": 0, "events": 14487, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004995042996597476, "instrumentation_overhead_s": 0.6259109339298448, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 749, "saturation": 0, "serialization_s": 0.20841263905458618, "total_instrumentation_overhead_s": 0.6259109339298448, "trace_bytes": 23685409, "trace_writer": {"bytes_written": 23685409, "dropped": 0, "dropped_essential": 0, "events": 14487, "flush_complete": true, "flush_duration_s": 0.004995042996597476, "instrumentation_overhead_s": 0.6259109339298448, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 749, "saturation": 0, "serialization_s": 0.20841263905458618, "total_instrumentation_overhead_s": 0.6259109339298448, "trace_bytes": 23685409, "write_errors": 0, "writer_busy_s": 0.4964383058832027, "writer_terminated": true, "written": 14487}, "write_errors": 0, "writer_busy_s": 0.4964383058832027, "writer_terminated": true, "written": 14487}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2359, "mean_s": 0.054127, "p95_s": 0.0708, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1963, "mean_s": 0.18742482808031874, "p95_s": 0.3961171950068092, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2359, "mean_s": 0.191271, "p95_s": 0.264, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 322, "trace_errors": 322}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b6c43415c71a412c87cba8fdef5ed5c0` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `96c387b93b6a47d3ba52190c6da38f64` at `2.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c03d08d1019649228fd246aa53a973c8` at `7.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `892d2dc79cc3432aaf4f5eb56f7db16f` at `9.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eea27334eaf740ccbe18fca94d80f54f` at `11.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eb1048b950194495a9df07b32d85388b` at `11.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f785213c22e94310abfc56e90454f565` at `15.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `777b2ac5065f499b93273761053feccf` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b2582efe2947471a8b05ce8e7fb1b141` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d4d91207d4c9454c9d4b4e7112795f52` at `17.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f328722e8bdb4cebbcb622a389d40da0` at `18.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `abbd5f1c854f4b3d8f3dc8e8a946c70a` at `18.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 2012, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 2012, "valid_empty_actions": 1058}`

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
Value: `{"count": 20, "samples": [{"duration_s": 10.4, "end_s": 141.8, "first_observation_id": "gga-1:asteroid_capitalist:2628", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:2828", "lifecycle_owned": false, "preceding_execution_id": "308f477e2de24c4c97a7e13f10e3eac7", "start_s": 131.4}, {"duration_s": 24.4, "end_s": 25.2, "first_observation_id": "gga-1:blarglike:16", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:496", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.8}, {"duration_s": 8.4, "end_s": 34.0, "first_observation_id": "gga-1:blarglike:512", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:672", "lifecycle_owned": false, "preceding_execution_id": "d1a2d9833bea46aa875e890b40fdcf88", "start_s": 25.6}, {"duration_s": 22.4, "end_s": 56.8, "first_observation_id": "gga-1:blarglike:688", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1128", "lifecycle_owned": false, "preceding_execution_id": "757b9db965a8409b9cba3ffc1ef440b0", "start_s": 34.4}, {"duration_s": 20.0, "end_s": 99.8, "first_observation_id": "gga-1:blarglike:1596", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1988", "lifecycle_owned": false, "preceding_execution_id": "1def548f394248da88e1c2889627d0c4", "start_s": 79.8}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a98268e33da843c09a457484bc8595b5` at `131.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `70008afd797649dbb2a3d0f5c1ef6c18` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f4762d71b6de4175827faee8a81db485` at `25.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e0313f16dbdb481c8d5247a9dc73ba65` at `34.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `74e9ddd8041649a7b675977733912f5a` at `79.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65bb55b11f3f44248d777b5db16f9c48` at `106.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bbb8bf3aa4b4d41b276a0b4ee25b061` at `118.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be09fbe538f44253a797555e3c8f858e` at `130.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1bf1209ed9034ee2afe6d36a69674279` at `145.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `5c07bfb6cb2646bf9065046191b02b70` at `0.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `dc989590ca784fdfb78df02dd959fc4e` at `28.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `4200e700a976411c9af2e25d7d031736` at `96.6s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 352, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 409, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 397, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 805, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 154, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 352, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 409, "effective_actions": 154, "physical_inputs": 10968, "selected_action_decisions": 352, "selected_decisions": 352}, "blarglike": {"completed_actions": 10, "completed_programs": 2, "completed_without_physical_dispatch": 2, "cpu_opportunities": 409, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 41, "effective_actions": 15, "physical_inputs": 559, "selected_action_decisions": 409, "selected_decisions": 409}, "cavebots": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 397, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 15, "effective_actions": 0, "physical_inputs": 123, "selected_action_decisions": 397, "selected_decisions": 397}, "off_line": {"completed_actions": 6, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 805, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 251, "effective_actions": 6, "physical_inputs": 7870, "selected_action_decisions": 805, "selected_decisions": 805}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 2, "interrupted": 1, "started": 1960}, "terminal_executions": 2}`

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
Value: `{"episodes": {"lumine2_four_games_180_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_gameprompts_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_gameprompts_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_gameprompts_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 1963 | 149.67 | 0.18742482808031874 / 0.3961171950068092 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 716}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 352 | 0.2777399074091756 / 0.3984245970059419 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 63 | 0 / 0 | 986 | 12 | 0.0 | 0 |
| 30.0–60.0 | 56 | 0 / 0 | 2456 | 30 | 90.0 | 0 |
| 60.0–90.0 | 54 | 0 / 0 | 2288 | 40 | 20.0 | 0 |
| 90.0–120.0 | 57 | 0 / 0 | 2230 | 31 | 30.0 | 0 |
| 120.0–150.0 | 68 | 0 / 0 | 155 | 2 | -140.0 | 0 |
| 150.0–180.0 | 54 | 0 / 0 | 2853 | 39 | 20.0 | 0 |
| 180.0–181.46488605999912 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `cc395deb82c74c04b4717c7f4ecd12bf` |
| 1.8 | 0 | 0 | 0.0 | 0 | `9a1eeab4996c440cb2a480f61b30398d` |
| 3.6 | 0 | 0 | 0.0 | 0 | `c5025ba229ef423f994673ef40d36f7f` |
| 5.6 | 0 | 0 | 0.0 | 0 | `5f8f89529cd54d568bc3837fb2b62b87` |
| 7.6 | 0 | 0 | 0.0 | 0 | `8b6b781b32424e78a95a15c94edf34c3` |
| 9.4 | 0 | 0 | 0.0 | 0 | `8e73436f939c4feda794d46d386a4b5e` |
| 11.2 | 0 | 0 | 0.0 | 0 | `c6222acddae349d694440062874fef6a` |
| 12.8 | 0 | 0 | 0.0 | 0 | `c1d4ba2037f14215a2c00adfdbcf25ca` |
| 14.8 | 0 | 0 | 0.0 | 0 | `22d8be0c354f4d27945a560c076cec4a` |
| 16.6 | 0 | 0 | 0.0 | 0 | `aba2b3fa02b7454987930179dd257585` |
| 18.0 | 0 | 0 | 0.0 | 0 | `70a9212ac70e49f385c755df71410b78` |
| 19.6 | 0 | 0 | 0.0 | 0 | `c97f96484678404284d41ebdccbb9ca2` |
| 21.4 | 0 | 0 | 0.0 | 0 | `334d5e17cb4e433b9bca50d4b61cd8e4` |
| 23.4 | 0 | 0 | 0.0 | 0 | `17b9fd82256a40c5b03de3f85fd8d003` |
| 25.4 | 0 | 0 | 0.0 | 0 | `ac61324ebc4643aaa996ac2007d1443d` |
| 27.0 | 0 | 0 | 0.0 | 0 | `6985d4e1a0b2400ca056797f65716388` |
| 28.6 | 0 | 0 | 0.0 | 0 | `ea8c5005fb484523883e46b71904b8bc` |
| 30.4 | 0 | 0 | 0.0 | 0 | `9e20a056bf6e4d8fa95e56a83203ed11` |
| 32.4 | 0 | 0 | 0.0 | 0 | `a6695047060d4e1d95dbaf9cef9e66ab` |
| 34.4 | 0 | 0 | 0.0 | 0 | `e1c003affb4041ed81a0f7d12fd271b6` |
| 36.2 | 10 | 10 | 0.001736111111111111 | 10 | `ec480448414e4cb7b5b63dce5a1aacc3` |
| 37.8 | 30 | 30 | 0.005208333333333333 | 20 | `e21b397eb23c4ceeb907916aebe571be` |
| 39.4 | 30 | 30 | 0.005208333333333333 | 0 | `7251e1f268634701887f40e81d451d26` |
| 40.8 | 30 | 30 | 0.005208333333333333 | 0 | `04716ab6e95948c9974f5911f5dca4b1` |
| 42.4 | 30 | 30 | 0.005208333333333333 | 0 | `66c990498c5d410f93f33243fedb858e` |
| 43.8 | 30 | 30 | 0.005208333333333333 | 0 | `af08cfc50f254de38183a8f6b210fe39` |
| 45.4 | 30 | 30 | 0.005208333333333333 | 0 | `3b96280f24b147c9b970a7a09fef58d5` |
| 47.0 | 30 | 30 | 0.005208333333333333 | 0 | `37b174b04b51465ca32a46673115df45` |
| 48.6 | 30 | 30 | 0.005208333333333333 | 0 | `da4b13c4a363489aaf44d22ffc815d08` |
| 50.2 | 40 | 40 | 0.006944444444444444 | 10 | `c7c5973ec0a4440c829e5691b91070c5` |
| 51.6 | 90 | 90 | 0.015625 | 50 | `51a0147443484235a42922cb75032d83` |
| 53.2 | 90 | 90 | 0.015625 | 0 | `6ed7351533d0422b868182e878bc4ccb` |
| 55.0 | 90 | 90 | 0.015625 | 0 | `fd186efb940a4494930fcd1f00cfc0ac` |
| 56.8 | 90 | 90 | 0.015625 | 0 | `04f9e89df0b246cfb7c6d11116455778` |
| 58.4 | 90 | 90 | 0.015625 | 0 | `33451986d33c4c24bc56be6d97a3aadc` |
| 59.8 | 90 | 90 | 0.015625 | 0 | `8bbfe0cf868349088b96346d6863f01f` |
| 61.4 | 90 | 90 | 0.015625 | 0 | `889a5f8a5d8344f286aaeaaf21b74833` |
| 62.8 | 90 | 90 | 0.015625 | 0 | `7f01867506784a56bf2dca5b5a9fafb2` |
| 64.6 | 90 | 90 | 0.015625 | 0 | `bafa7805138446e2a18a99a19b89c729` |
| 66.2 | 90 | 90 | 0.015625 | 0 | `c732fbe309d44e6eb1324d314f806465` |
| 67.8 | 90 | 90 | 0.015625 | 0 | `fdb562c4e502417683d899f07c183ae3` |
| 69.2 | 90 | 90 | 0.015625 | 0 | `28114a1c0c054e078100c590f6f8f871` |
| 70.8 | 90 | 90 | 0.015625 | 0 | `b93e6d0607c94b1d8690c8b946c4ca64` |
| 72.4 | 90 | 90 | 0.015625 | 0 | `a58ed42aa1944b5eaa194ab96461e5c5` |
| 74.2 | 90 | 90 | 0.015625 | 0 | `5911a4b84a274dab9eee489a73d20ae7` |
| 75.8 | 90 | 90 | 0.015625 | 0 | `7576235673ff4b57bb823f948b1e8fa7` |
| 77.4 | 90 | 90 | 0.015625 | 0 | `740b024caff942b7974e1c866eae2f79` |
| 78.8 | 90 | 90 | 0.015625 | 0 | `4b9b0203cd1043ef8a14089287b8fe1c` |
| 80.6 | 90 | 90 | 0.015625 | 0 | `75649b9af1dd4ad7bf558df3857f9053` |
| 82.0 | 110 | 110 | 0.019097222222222224 | 20 | `6a3ec740aec44f669cc682293efda559` |
| 83.6 | 110 | 110 | 0.019097222222222224 | 0 | `10a978f9ee9845d9919a6577cdd268ca` |
| 85.2 | 110 | 110 | 0.019097222222222224 | 0 | `6f175cff359b461ca4c333a05a675d13` |
| 86.8 | 110 | 110 | 0.019097222222222224 | 0 | `34362687732749b6a868421e4de3cb45` |
| 88.4 | 110 | 110 | 0.019097222222222224 | 0 | `2550509139f74ff5903840e641c75024` |
| 89.8 | 110 | 110 | 0.019097222222222224 | 0 | `ea87dbeb8d1646ee8f57b11d30ebc63f` |
| 91.4 | 110 | 110 | 0.019097222222222224 | 0 | `89d574b679024746ab5de587e793b1b6` |
| 92.8 | 130 | 130 | 0.022569444444444444 | 20 | `26aca1aa269d431490c59bcf6b53e087` |
| 94.4 | 130 | 130 | 0.022569444444444444 | 0 | `1257a33b16a249f691faa6fc1993f959` |
| 95.8 | 130 | 130 | 0.022569444444444444 | 0 | `83c10951955e497c9249bd5bb4ced418` |
| 97.6 | 130 | 130 | 0.022569444444444444 | 0 | `7eb0ed185fba4d48b53ce8082cdd9f53` |
| 99.4 | 130 | 130 | 0.022569444444444444 | 0 | `382e4d4c3eed4cb482924fae393a2ba6` |
| 101.2 | 130 | 130 | 0.022569444444444444 | 0 | `c04d8c470ba54c98b50dce859236e809` |
| 102.8 | 130 | 130 | 0.022569444444444444 | 0 | `5d285b41847b488aac255b3d65d03edb` |
| 104.2 | 130 | 130 | 0.022569444444444444 | 0 | `6fb0fa3dd1414489b47580873040f2bb` |
| 105.8 | 130 | 130 | 0.022569444444444444 | 0 | `042087aeb0474455bfeeb4daa394e909` |
| 107.6 | 130 | 130 | 0.022569444444444444 | 0 | `aa2d1a1216df45b0acdf783248ea6789` |
| 109.4 | 130 | 130 | 0.022569444444444444 | 0 | `6d7dbf4506344143a78f77c4d37917e2` |
| 110.8 | 130 | 130 | 0.022569444444444444 | 0 | `e4aaab95f248427fa308c129b192513b` |
| 112.4 | 130 | 130 | 0.022569444444444444 | 0 | `d28d5ae4b24f423fb6e48de6fb8093c8` |
| 114.0 | 130 | 130 | 0.022569444444444444 | 0 | `e0c98160cf4344d4b946f089c96cd1d1` |
| 115.6 | 130 | 130 | 0.022569444444444444 | 0 | `d052a4da4ed441ac8630a9d4800d6d76` |
| 117.4 | 140 | 140 | 0.024305555555555556 | 10 | `7bda511cbfc14bf4885ca3feb51994ea` |
| 119.0 | 140 | 140 | 0.024305555555555556 | 0 | `e4c5aa28e9e740418feff1d903418fef` |
| 121.0 | 140 | 140 | 0.024305555555555556 | 0 | `f7454139ca7f4bc8bb828ff0ec99b2a0` |
| 123.0 | 140 | 140 | 0.024305555555555556 | 0 | `11674e8cfb524fb4ab0f58c07a220112` |
| 125.0 | 140 | 140 | 0.024305555555555556 | 0 | `8a194cd5ab2841a193cad4121a6bb0b8` |
| 127.0 | 140 | 140 | 0.024305555555555556 | 0 | `8805558a72b249b1bcf5742ba80b5983` |
| 128.8 | 140 | 140 | 0.024305555555555556 | 0 | `70adb2eec96d403aa22840ec1eb78861` |
| 130.6 | 140 | 140 | 0.024305555555555556 | 0 | `9d8593a8e2fa410386d4edcb0f47fe70` |
| 132.6 | 140 | 140 | 0.024305555555555556 | 0 | `ab55e5c1f1ac462a953bbb025659c5c4` |
| 134.6 | 140 | 140 | 0.024305555555555556 | 0 | `f27fc9231390447cb10df7f84c7fecca` |
| 136.6 | 140 | 140 | 0.024305555555555556 | 0 | `365975726c334e0da42b7ef7b94f1610` |
| 138.6 | 140 | 140 | 0.024305555555555556 | 0 | `eed81ebf130e475588de3646b5c8f091` |
| 140.6 | 140 | 140 | 0.024305555555555556 | 0 | `884182ce524e49f383f42ec03e91278b` |
| 142.6 | 140 | 140 | 0.024305555555555556 | 0 | `faa6bf80ccd74b68b83c5fa1403fe613` |
| 144.0 | 140 | 140 | 0.024305555555555556 | 0 | `25414f4b79254aacb889dc31ee313f81` |
| 146.0 | 0 | 140 | 0.024305555555555556 | -140 | `ce6641907bf74571802f11798eb78a06` |
| 147.6 | 0 | 140 | 0.024305555555555556 | 0 | `b082cb13af484872941615f98fa3196a` |
| 149.4 | 0 | 140 | 0.024305555555555556 | 0 | `b2d5ce675426420cb966a08be14dd504` |
| 151.0 | 0 | 140 | 0.024305555555555556 | 0 | `58c99f0d5a9641e78f9acc74cef361b9` |
| 152.4 | 0 | 140 | 0.024305555555555556 | 0 | `a4f04d48e60d4344b2ec1266f7a1d6e8` |
| 154.0 | 0 | 140 | 0.024305555555555556 | 0 | `812851fc427b4b5880f1e3d6c42e614c` |
| 155.6 | 0 | 140 | 0.024305555555555556 | 0 | `f33d3c686f1548bc97f8dffa4ec7d2f1` |
| 157.0 | 0 | 140 | 0.024305555555555556 | 0 | `bd6e95fc6b604a66b2cb635a1ece87ad` |
| 158.6 | 0 | 140 | 0.024305555555555556 | 0 | `24a9d0f6c1394bd19fc73c98c9619794` |
| 160.0 | 20 | 140 | 0.024305555555555556 | 20 | `94e7a6df6d6844bfbe08cd258e12d9e9` |
| 161.6 | 20 | 140 | 0.024305555555555556 | 0 | `9c1451142f8e4cb8bfeb4cf494193438` |
| 163.0 | 20 | 140 | 0.024305555555555556 | 0 | `f0decd2018fb43f4978b63e61aef8ba4` |
| 164.6 | 20 | 140 | 0.024305555555555556 | 0 | `81e9b50d76ed45e8a83dcf47d3a4e16d` |
| 166.2 | 20 | 140 | 0.024305555555555556 | 0 | `f0de2f5f41d5401bac767ba8ea525a58` |
| 168.0 | 20 | 140 | 0.024305555555555556 | 0 | `b62b798c4e304c919f66607951ae64ac` |
| 169.8 | 20 | 140 | 0.024305555555555556 | 0 | `3b19d2a5425f4d27b2968a37654b7e13` |
| 171.6 | 20 | 140 | 0.024305555555555556 | 0 | `65d94061490a4dba87aadd2dabbc2756` |
| 173.4 | 20 | 140 | 0.024305555555555556 | 0 | `f0a5ba2e44b94b108852eb7e9cd4bc36` |
| 174.8 | 20 | 140 | 0.024305555555555556 | 0 | `4525521338174d438daa948168123fa7` |
| 176.4 | 20 | 140 | 0.024305555555555556 | 0 | `f439364407c64657b514fe02b5fe07b3` |
| 177.8 | 20 | 140 | 0.024305555555555556 | 0 | `9bf5f5fe6a60415b9669ecb0cf6996a0` |
| 179.2 | 20 | 140 | 0.024305555555555556 | 0 | `46609a552b99479eb955d71473c28dc0` |
| 180.0 | 20 | 140 | 0.024305555555555556 | 0 | `ea4ba5c060cf468fb2a4f48c2432cfb3` |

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
| CPU | 409 | 0.2119679682516501 / 0.5700273719994584 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 72 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 30.0–60.0 | 70 | 0 / 0 | 1 | 0 | 1.0 | 0 |
| 60.0–90.0 | 63 | 0 / 0 | 62 | 0 | 0.0 | 0 |
| 90.0–120.0 | 62 | 0 / 0 | 293 | 7 | 0.0 | 0 |
| 120.0–150.0 | 71 | 0 / 0 | 27 | 0 | 0.0 | 0 |
| 150.0–180.0 | 71 | 0 / 0 | 175 | 3 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 240.0–241.19571126899973 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `60bb87e36df6426ca4a44744ce8ea673` |
| 1.8 | 0 | 0 | 0.0 | 0 | `8df91cd5f20c4f2593479b17eb1592fb` |
| 3.8 | 0 | 0 | 0.0 | 0 | `eded98eef3b34215af2a493b35930868` |
| 5.8 | 0 | 0 | 0.0 | 0 | `8c0ccaa83f834a0c8a0ceb243710c9c4` |
| 7.8 | 0 | 0 | 0.0 | 0 | `536eea285ff247c98c17368a2456db2f` |
| 9.8 | 0 | 0 | 0.0 | 0 | `eada450bb2664a939955f985b378fc18` |
| 11.8 | 0 | 0 | 0.0 | 0 | `b517ce2c51684408ba805d2c10daa3b8` |
| 13.8 | 0 | 0 | 0.0 | 0 | `65e19719798a491d92e41b962e5e0821` |
| 15.8 | 0 | 0 | 0.0 | 0 | `22b86bcf94f9401ba313d036fa7f9f7a` |
| 17.8 | 0 | 0 | 0.0 | 0 | `714647e3bebe40bc8a7287341916d350` |
| 19.8 | 0 | 0 | 0.0 | 0 | `046ee8198bfb48869ddcbea526a6a65d` |
| 21.8 | 0 | 0 | 0.0 | 0 | `e7eccaaf293043a8a85cdc69c1c0ffa7` |
| 23.8 | 0 | 0 | 0.0 | 0 | `a87aa0a4786e48508375e10d5eb41983` |
| 25.6 | 0 | 0 | 0.0 | 0 | `0563c2825f3945f7847835649580153f` |
| 27.6 | 0 | 0 | 0.0 | 0 | `46faa13a070f41e7b8ab8b73d4caa297` |
| 29.6 | 0 | 0 | 0.0 | 0 | `b69cfe75597740bfa5a1d2401a339332` |
| 31.4 | 0 | 0 | 0.0 | 0 | `11f13cace3c946f58ffdeedb910bd17a` |
| 33.4 | 0 | 0 | 0.0 | 0 | `4143bd29015d4346a4c04b8bccae5629` |
| 35.2 | 1 | 1 | 0.0 | 1 | `c1fc6054d76d442da7825fc252c98179` |
| 37.2 | 1 | 1 | 0.0 | 0 | `645daf5f92364850af2c80425d66760b` |
| 39.2 | 1 | 1 | 0.0 | 0 | `3be4d11d0ad547efa36784ebe0335aa6` |
| 41.2 | 1 | 1 | 0.0 | 0 | `c288a8c68e704fe9ae38d4239ab3133a` |
| 43.2 | 1 | 1 | 0.0 | 0 | `eee024a0a90c44f1a5b26769ba2ccc27` |
| 45.2 | 1 | 1 | 0.0 | 0 | `65ff27e3692840f6a606b5cdf9f3e1fb` |
| 47.2 | 1 | 1 | 0.0 | 0 | `b86ec7629df94a7aa6c362f384278ac7` |
| 49.2 | 1 | 1 | 0.0 | 0 | `2a320b8a371d4bc08336655d0a9bd139` |
| 51.2 | 1 | 1 | 0.0 | 0 | `4b43d31afed74bd3bb194e2737dea23c` |
| 53.2 | 1 | 1 | 0.0 | 0 | `b76b2e569fce4ed4bf28f5631ab4969b` |
| 55.2 | 1 | 1 | 0.0 | 0 | `4f6717a907d44609be8d23e40078d110` |
| 57.2 | 1 | 1 | 0.0 | 0 | `13d42f8caaab46c29c0f13cd4e96275c` |
| 58.6 | 1 | 1 | 0.0 | 0 | `81eeafb80a18429fa5ec42b292c43346` |
| 60.6 | 1 | 1 | 0.0 | 0 | `bdfb6d7fd8114d06851bbe9cc3aa42d6` |
| 62.2 | 1 | 1 | 0.0 | 0 | `1d7f0b5a8b7b42c7b5c12924df76c5fe` |
| 64.2 | 1 | 1 | 0.0 | 0 | `b318ce56638045d29e5471b70ed2bc26` |
| 66.0 | 1 | 1 | 0.0 | 0 | `d36961ce7732448994f2b14f68a56b57` |
| 67.8 | 1 | 1 | 0.0 | 0 | `52ab968903c64c50b946bcbea3cd8d3d` |
| 69.8 | 1 | 1 | 0.0 | 0 | `10caa7e51fc6460c8bb918c56b5bf5c1` |
| 71.8 | 1 | 1 | 0.0 | 0 | `e0e495e94c794cd08de4b73541ea8692` |
| 73.6 | 1 | 1 | 0.0 | 0 | `61d5b37c209144daa68d9011d32b9ed0` |
| 75.2 | 1 | 1 | 0.0 | 0 | `67649d7a23f94167955324b9ef1a25d6` |
| 77.2 | 1 | 1 | 0.0 | 0 | `458496b93bda47b69b8e271a9c7b45b7` |
| 78.8 | 1 | 1 | 0.0 | 0 | `e3c2c8aa80ea4b59b45460761552af50` |
| 80.6 | 1 | 1 | 0.0 | 0 | `7ec15e9dec5f456eb4748205f214fe8b` |
| 82.4 | 1 | 1 | 0.0 | 0 | `aded07b906924d6ead85958ef3833281` |
| 84.2 | 1 | 1 | 0.0 | 0 | `b61ebe2a237b494b86e42e8f06abaa68` |
| 86.0 | 1 | 1 | 0.0 | 0 | `912fd26f004a40e8b22047004d3f6b5a` |
| 88.0 | 1 | 1 | 0.0 | 0 | `22069abfe2154593be21ca44e973c4b0` |
| 89.8 | 1 | 1 | 0.0 | 0 | `89c6c277193e4095843a9feb9310da8f` |
| 91.4 | 1 | 1 | 0.0 | 0 | `53187415c97548e9978d9fe6cdee3a6a` |
| 92.8 | 1 | 1 | 0.0 | 0 | `eda9bd029da34d50a37a2785567249b3` |
| 94.4 | 1 | 1 | 0.0 | 0 | `4b78331649e347a498ae01da20353a86` |
| 96.4 | 1 | 1 | 0.0 | 0 | `01602aae653b4b30825343adb6603903` |
| 98.2 | 1 | 1 | 0.0 | 0 | `45afbcfffb7f4c338c51231651f47482` |
| 100.2 | 1 | 1 | 0.0 | 0 | `755f74516c034cc7b472fd0b9a82773d` |
| 101.8 | 1 | 1 | 0.0 | 0 | `3e19f1594dc3434da9ee35d209b78c07` |
| 103.2 | 1 | 1 | 0.0 | 0 | `41311b88f07e44c7b12cfc3e7eaa77a8` |
| 104.8 | 1 | 1 | 0.0 | 0 | `f80a0deba88f4f17ad8336e2f3aab774` |
| 106.6 | 1 | 1 | 0.0 | 0 | `64a531ff409c4164b915ee6c5b98ba6c` |
| 108.4 | 1 | 1 | 0.0 | 0 | `168c8319337b4b96b15ee764bbac74b4` |
| 110.4 | 1 | 1 | 0.0 | 0 | `14f4a7d446824dd799927d152bdd2482` |
| 112.4 | 1 | 1 | 0.0 | 0 | `19737bd7f4934fe3a2c90d2641278445` |
| 114.4 | 1 | 1 | 0.0 | 0 | `7966f0c0e51b442997e57fa071dc3f78` |
| 116.4 | 1 | 1 | 0.0 | 0 | `b68918ba117841a3bf0dd508728ae453` |
| 118.0 | 1 | 1 | 0.0 | 0 | `29872b4c863f4242ad76b2df9eb54b8c` |
| 119.6 | 1 | 1 | 0.0 | 0 | `c8c17c21a8544edba4ede2c142fa2f8d` |
| 121.6 | 1 | 1 | 0.0 | 0 | `f1c3552b462346e39376db796e664908` |
| 123.6 | 1 | 1 | 0.0 | 0 | `6d7b65f7ecdb4177a498982499b24a18` |
| 125.6 | 1 | 1 | 0.0 | 0 | `e35fa977f40f4e41849b42d9a7ceda19` |
| 127.6 | 1 | 1 | 0.0 | 0 | `af8415476a0f4030b36bf71f52327817` |
| 129.4 | 1 | 1 | 0.0 | 0 | `d2e613da85ea4328b2edffb2ab0e8070` |
| 131.0 | 1 | 1 | 0.0 | 0 | `1d618ec16e1745b89b7e783a1ce1dee9` |
| 132.6 | 1 | 1 | 0.0 | 0 | `9522c4d0d352453d815c97dfc2c0ccce` |
| 134.6 | 1 | 1 | 0.0 | 0 | `7fb311b46c49449ebb74cc7d0220f819` |
| 136.6 | 1 | 1 | 0.0 | 0 | `08a61c117b004fff8a4e4d0bb2bae3ca` |
| 138.6 | 1 | 1 | 0.0 | 0 | `9eed8336af194ce1acde6e11d24dfec6` |
| 140.6 | 1 | 1 | 0.0 | 0 | `66222a93483541a1abf94c5892fabd3c` |
| 142.6 | 1 | 1 | 0.0 | 0 | `b165e2f780134be4b4de0d4a46485792` |
| 144.4 | 1 | 1 | 0.0 | 0 | `97a0670d633145fbad8a9382de3755aa` |
| 146.2 | 1 | 1 | 0.0 | 0 | `0645e8f4772c44b498c7e39169e36269` |
| 148.2 | 1 | 1 | 0.0 | 0 | `c6252eb7b1574032acbfe38a9d2b2f17` |
| 150.2 | 1 | 1 | 0.0 | 0 | `aab1f1b8ba3b429288433c20286ba5bd` |
| 152.2 | 1 | 1 | 0.0 | 0 | `7b2385e18ddf46d88749a3be4098eaad` |
| 154.0 | 1 | 1 | 0.0 | 0 | `0fd733ecb9ff4e8ba022471fa12f8377` |
| 155.8 | 1 | 1 | 0.0 | 0 | `044c6a3c8abb4d89aaf78893a6b5aaf8` |
| 157.6 | 1 | 1 | 0.0 | 0 | `fe25c32f293a44f4873b2ca979a136de` |
| 159.6 | 1 | 1 | 0.0 | 0 | `7fe72587718248a5968a56e366c0395f` |
| 161.4 | 1 | 1 | 0.0 | 0 | `f5a2bf1e70a64fb2bbc71a46af88ae46` |
| 163.4 | 1 | 1 | 0.0 | 0 | `86923375bd984122884d81a19d2ecf63` |
| 165.4 | 1 | 1 | 0.0 | 0 | `2711d95c8353470a9989270d914336e4` |
| 167.4 | 1 | 1 | 0.0 | 0 | `04dd1a0f1d7b41a7b60c95190c74438f` |
| 169.2 | 1 | 1 | 0.0 | 0 | `9f643e824c164d80a0628f877ac496d3` |
| 171.0 | 1 | 1 | 0.0 | 0 | `0f281166671649cc81f8293cb3c7dc77` |
| 173.0 | 1 | 1 | 0.0 | 0 | `8f89fb313e5644adad096eb949e17b6b` |
| 175.0 | 1 | 1 | 0.0 | 0 | `0419bfac83db4520b6ca562495f27c51` |
| 177.0 | 1 | 1 | 0.0 | 0 | `b3121d392437422f95cf899f1b2e9837` |
| 179.0 | 1 | 1 | 0.0 | 0 | `b7f7d01b944845a69fae240506627530` |
| 180.0 | 1 | 1 | 0.0 | 0 | `9cc47270a4ca42948e4c3e954e602427` |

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
| CPU | 397 | 0.22808369123610764 / 0.39993574999971315 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 63 | 0 / 0 | 0 | 0 | 30.0 | 0 |
| 30.0–60.0 | 72 | 0 / 0 | 0 | 0 | 31.0 | 0 |
| 60.0–90.0 | 72 | 0 / 0 | 0 | 0 | 29.0 | 0 |
| 90.0–120.0 | 62 | 0 / 0 | 0 | 0 | 2.0 | 0 |
| 120.0–150.0 | 66 | 0 / 0 | 46 | 0 | 0.0 | 0 |
| 150.0–180.0 | 62 | 0 / 0 | 77 | 0 | 0.0 | 0 |
| 180.0–183.98826193499553 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `328b40f252d34281bb729dadfb54ddb1` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `076b5b23f82a4f74965d636b81eec979` |
| 3.6 | 3 | 3 | 0.005 | 1 | `4dada150b35b4f4a99516bf6866bfbb7` |
| 5.2 | 5 | 5 | 0.008333333333333333 | 2 | `cd7b083607c04df08d3734ad24363396` |
| 7.0 | 7 | 7 | 0.011666666666666667 | 2 | `fb5fbf6e0e25418080268b85a0486cb9` |
| 9.0 | 9 | 9 | 0.015 | 2 | `912ebed16304460bae605a52f1bd9a37` |
| 10.4 | 10 | 10 | 0.016666666666666666 | 1 | `a15b54c66dad40f0a431b2fdf4b6ac5b` |
| 12.0 | 12 | 12 | 0.02 | 2 | `26190e04ae4544af83e33c4ebe524c59` |
| 13.6 | 13 | 13 | 0.021666666666666667 | 1 | `ccc54047d55f4c1a9f2f77336cfb8feb` |
| 15.2 | 15 | 15 | 0.025 | 2 | `f4942eabaebf4ac392d6976dc53264f8` |
| 16.6 | 16 | 16 | 0.02666666666666667 | 1 | `ab05cd2b4d68435fb5873300b3dff331` |
| 18.4 | 18 | 18 | 0.03 | 2 | `441fe66ba3de49b687c3f125159174e3` |
| 20.4 | 20 | 20 | 0.03333333333333333 | 2 | `c6909393e6494a4fbbc431fbee986bfa` |
| 22.4 | 22 | 22 | 0.03666666666666667 | 2 | `0e5b8f7569b849d38b19c482b301c6b2` |
| 24.4 | 24 | 24 | 0.04 | 2 | `c3db37f1e08840f385a56987d9d25336` |
| 26.4 | 26 | 26 | 0.043333333333333335 | 2 | `ea60c8ba14e643ffb7c489cbaa74baf2` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 2 | `beceaacdd0184763bff0810a48a970de` |
| 30.0 | 30 | 30 | 0.05 | 2 | `bdaaadfa489e488395cb40236af0ffa5` |
| 32.0 | 32 | 32 | 0.05333333333333334 | 2 | `ce2781b783e9466d9a1e0de764447ab1` |
| 34.0 | 34 | 34 | 0.056666666666666664 | 2 | `ac9e600f6b8d44b98dd53350f519e2f9` |
| 36.0 | 36 | 36 | 0.06 | 2 | `90979d8e1fab41d387c60f69824a5595` |
| 37.8 | 38 | 38 | 0.06333333333333334 | 2 | `057c4f830dea49f1a72bbbe2b523cf1c` |
| 39.6 | 39 | 39 | 0.065 | 1 | `6e1517d7320f4edfbfc21beec53acd7b` |
| 41.6 | 41 | 41 | 0.06833333333333333 | 2 | `1a39ae27b447499cb1fb58bf4c4c078d` |
| 43.4 | 43 | 43 | 0.07166666666666667 | 2 | `b019b613e38e4b549b4a8e9c11bf2c04` |
| 45.4 | 45 | 45 | 0.075 | 2 | `11f15484a89d42be91b44a5ba05dad15` |
| 47.4 | 47 | 47 | 0.07833333333333334 | 2 | `28e6020847fc4cff99c5d9219c9cc155` |
| 49.4 | 49 | 49 | 0.08166666666666667 | 2 | `42731203258a4879a427cb1c9509bb02` |
| 51.4 | 51 | 51 | 0.085 | 2 | `c7d67912b1ab42598ed4a2862bdd5cf6` |
| 53.2 | 53 | 53 | 0.08833333333333333 | 2 | `e2bfe69e1ee249be8b7e6b72f612be8e` |
| 55.2 | 55 | 55 | 0.09166666666666666 | 2 | `a96afee6723d4655a4390de7d4c760c6` |
| 57.2 | 57 | 57 | 0.095 | 2 | `0d0e05e25b2c4548961229165ad0d8b7` |
| 59.2 | 59 | 59 | 0.09833333333333333 | 2 | `b3fe80fd3c5b433095afa3e8fe8a4eba` |
| 61.2 | 61 | 61 | 0.10166666666666667 | 2 | `3cdaa998b80f487a87b86afbaa830929` |
| 63.2 | 63 | 63 | 0.105 | 2 | `32749c8c624a472991bf23fa8311bde8` |
| 65.0 | 65 | 65 | 0.10833333333333334 | 2 | `fb32fe1eccbc4a46a5f6940c019ea36e` |
| 66.8 | 67 | 67 | 0.11166666666666666 | 2 | `201aff06a9724b71a583ee0522208fd8` |
| 68.8 | 69 | 69 | 0.115 | 2 | `5ba2f8570df74f1fb1eda3612eca0304` |
| 70.8 | 71 | 71 | 0.11833333333333333 | 2 | `535f05dce7d44a2980f44ac4b89a2cdf` |
| 72.8 | 73 | 73 | 0.12166666666666667 | 2 | `537326a7116348a89e0f8ac0623a2990` |
| 74.8 | 75 | 75 | 0.125 | 2 | `b3daa9463f44474eb978bf252649f984` |
| 76.8 | 77 | 77 | 0.12833333333333333 | 2 | `16a2974355924c5086e5cd41e8524622` |
| 78.6 | 78 | 78 | 0.13 | 1 | `4583146317ef444c9ab579d392abdf33` |
| 80.6 | 80 | 80 | 0.13333333333333333 | 2 | `036362025ef840faa7131c1a73bc967f` |
| 82.6 | 82 | 82 | 0.13666666666666666 | 2 | `57a60c6f007b44eea4cd4759f3c72d04` |
| 84.6 | 84 | 84 | 0.14 | 2 | `220bfbe02db4417eaf75bc2eecc87450` |
| 86.6 | 86 | 86 | 0.14333333333333334 | 2 | `cd6c9c1a254b4f08a811c5de3aa517e7` |
| 88.4 | 88 | 88 | 0.14666666666666667 | 2 | `2003e31a6eb248808de2879bd6df6669` |
| 90.2 | 90 | 90 | 0.15 | 2 | `2e52f5b2c53d42cca50f373d33cd0911` |
| 92.0 | 90 | 90 | 0.15 | 0 | `5cc8e82db9a64277bfcca6fccaad550c` |
| 94.0 | 90 | 90 | 0.15 | 0 | `43e10803f46c4aab8ee3962cb4f83e9f` |
| 96.0 | 90 | 90 | 0.15 | 0 | `bc5b415ab2724eef928dbc1aca03655b` |
| 97.4 | 90 | 90 | 0.15 | 0 | `a821644682454b1dbc48116511c63b90` |
| 99.4 | 90 | 90 | 0.15 | 0 | `6a5cd2d469474780b2f743c39ae57a74` |
| 101.0 | 90 | 90 | 0.15 | 0 | `df047844657e4296b8ac4c32dd4df2b6` |
| 102.6 | 90 | 90 | 0.15 | 0 | `0bb5f2fc1e304733be8996b8308aceaa` |
| 104.4 | 90 | 90 | 0.15 | 0 | `325fc160a1aa4d46829e4140404c58ed` |
| 106.0 | 90 | 90 | 0.15 | 0 | `d8864eaf7eef447b84a0c4a27092e115` |
| 107.8 | 90 | 90 | 0.15 | 0 | `de7940f2b667442fac145dcccfcdd0f1` |
| 109.6 | 90 | 90 | 0.15 | 0 | `863ff145c0aa47509574950afd2fccf0` |
| 111.4 | 90 | 90 | 0.15 | 0 | `466a2ae36bf94d6bb9aac0a9e0374a9a` |
| 113.2 | 90 | 90 | 0.15 | 0 | `4a08a9a15e784f6588680818e2c2510a` |
| 114.8 | 90 | 90 | 0.15 | 0 | `0918e887abca4bb6ac4d579487eefcc5` |
| 116.4 | 90 | 90 | 0.15 | 0 | `adf463eb73cc4f3b972fcde9bdad18cb` |
| 118.0 | 90 | 90 | 0.15 | 0 | `45c561ba16344d84ac066c481c9de313` |
| 119.6 | 90 | 90 | 0.15 | 0 | `f87f58bdc1d740778c727236ed921f6e` |
| 121.4 | 90 | 90 | 0.15 | 0 | `dac3265dd24c4788bc9680f16bcc5d7c` |
| 123.4 | 90 | 90 | 0.15 | 0 | `b51dfcfa8f8d42d98a1a57c7ff802209` |
| 125.2 | 90 | 90 | 0.15 | 0 | `4d137becc7644897a537a7175618a602` |
| 127.0 | 90 | 90 | 0.15 | 0 | `128e43f62fd649bebee36057af1debd4` |
| 128.8 | 90 | 90 | 0.15 | 0 | `bd54db26ecf94b04865a1e495fefa204` |
| 130.6 | 90 | 90 | 0.15 | 0 | `fc1100ed71f34895a40ca94a3f554730` |
| 132.6 | 90 | 90 | 0.15 | 0 | `089fca20b0e74423a44ef1695de6a451` |
| 134.6 | 90 | 90 | 0.15 | 0 | `8d14672a41504fd8afd9eccde144ab73` |
| 136.2 | 90 | 90 | 0.15 | 0 | `f865a54d799a4039bd79f3c2baf202f1` |
| 138.2 | 90 | 90 | 0.15 | 0 | `a7ab8d20629f4493b99131d6c32097da` |
| 140.2 | 90 | 90 | 0.15 | 0 | `d6e8c31fcfe044138336bbecc2adba04` |
| 142.2 | 90 | 90 | 0.15 | 0 | `73ab6398a09e4e9899ebf62d555231eb` |
| 143.8 | 90 | 90 | 0.15 | 0 | `312ccb10ae3948cdbf64bc8c514f12c8` |
| 145.6 | 90 | 90 | 0.15 | 0 | `997a7386149846d6ae7fbfb6e7b00fa9` |
| 147.6 | 90 | 90 | 0.15 | 0 | `55285a8929a24f1497f5fd96cf755c67` |
| 149.4 | 90 | 90 | 0.15 | 0 | `44bf1811904948d7bb6007b8bee28724` |
| 151.2 | 90 | 90 | 0.15 | 0 | `0354b983af89470db72ee6ea75dc9c4a` |
| 152.8 | 90 | 90 | 0.15 | 0 | `16121debf4de49b38fe3f6cb960f0c0a` |
| 154.8 | 90 | 90 | 0.15 | 0 | `4262192e683c40ad88f7621a59d0eab1` |
| 156.6 | 90 | 90 | 0.15 | 0 | `655b50f058ba45fc8846c856f4588657` |
| 158.4 | 90 | 90 | 0.15 | 0 | `53e133430a434588906f7718eba1e5f2` |
| 160.2 | 90 | 90 | 0.15 | 0 | `a977c938931f4701bc6115f6549f90de` |
| 161.8 | 90 | 90 | 0.15 | 0 | `c2e6cfb4c2834250b87a50be0defd275` |
| 163.6 | 90 | 90 | 0.15 | 0 | `bb28e5927d2b4ba2b4830c663988b896` |
| 165.0 | 90 | 90 | 0.15 | 0 | `bcc58db877a34e88917d160d0864a56d` |
| 167.0 | 90 | 90 | 0.15 | 0 | `e8bd0e3a55bb4225b43a5b746b86115e` |
| 168.8 | 90 | 90 | 0.15 | 0 | `1e8842878b3b42638a213542b86388e3` |
| 170.4 | 90 | 90 | 0.15 | 0 | `caa5d1988bee488bb5473a332650e596` |
| 172.2 | 90 | 90 | 0.15 | 0 | `584140926dc84645a4adf9d8325e105f` |
| 174.0 | 90 | 90 | 0.15 | 0 | `46f9aa4be9da4da8a7c2855a9e8165dd` |
| 175.6 | 90 | 90 | 0.15 | 0 | `b240157cd48a44e297a71a8c4763b7b1` |
| 177.2 | 90 | 90 | 0.15 | 0 | `11d42fcd936b4c65b48aea381651c14b` |
| 178.8 | 90 | 90 | 0.15 | 0 | `60dfa6ee979f47409b32936d7a585c78` |
| 180.0 | 90 | 90 | 0.15 | 0 | `66cd4ef5796141d2894da933b935f039` |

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
| CPU | 805 | 0.11541163438257923 / 0.13429476399323903 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 132 | 0 / 0 | 1530 | 1 | 34.0 | 0 |
| 30.0–60.0 | 127 | 0 / 0 | 2383 | 2 | 22.0 | 0 |
| 60.0–90.0 | 123 | 0 / 0 | 1856 | 3 | -39.0 | 0 |
| 90.0–120.0 | 143 | 0 / 0 | 2063 | 0 | 45.0 | 0 |
| 120.0–150.0 | 141 | 0 / 0 | 6 | 0 | 0.0 | 0 |
| 150.0–180.0 | 139 | 0 / 0 | 32 | 0 | -11.0 | 0 |
| 180.0–180.2832013659936 | 0 | 0 / 0 | 0 | 0 | 4.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a4f6a6c8d0f34582942ca71779d45452` |
| 1.4 | 0 | 0 | 0.0 | 0 | `6ef9426272ab4af19114010f6b0d0a25` |
| 2.6 | 0 | 0 | 0.0 | 0 | `5ce4a8194f3b46ee8a8f9bb23e13676e` |
| 3.6 | 0 | 0 | 0.0 | 0 | `952f1e0aec94454985f84c9a06fc8a16` |
| 4.6 | 0 | 0 | 0.0 | 0 | `04ce238ade1445678b9f20fd49ed6054` |
| 5.6 | 3 | 3 | 0.0038412291933418692 | 3 | `0258889085ab46b8acbe732de5802177` |
| 6.6 | 9 | 9 | 0.011523687580025609 | 6 | `35b45bab81534c359be57961f9f8c113` |
| 7.8 | 16 | 16 | 0.020486555697823303 | 7 | `944708cbc55643d988c5dfaf82a1d420` |
| 8.8 | 23 | 23 | 0.029449423815621 | 7 | `b268a03bfd024ebebcde5fa892f36bba` |
| 10.0 | 29 | 29 | 0.03713188220230474 | 6 | `c512c36f8c0a48ff934b2b0d6b8385fb` |
| 11.0 | 35 | 35 | 0.04481434058898848 | 6 | `86a3bfc428aa49f0bda937a2f279b525` |
| 12.0 | 41 | 41 | 0.052496798975672214 | 6 | `9ebe23530fc24ba9b583d0dc7b198f47` |
| 13.0 | 46 | 46 | 0.058898847631242 | 5 | `8d337d821d154ba0bd59ae0762659109` |
| 14.0 | 46 | 46 | 0.058898847631242 | 0 | `73811984e49f41ea808fa71aa8a21c92` |
| 15.2 | 46 | 46 | 0.058898847631242 | 0 | `29221f894e2d4742ab49ea8c752b0de2` |
| 16.2 | 46 | 46 | 0.058898847631242 | 0 | `20781bc9bc8046ff9bada48b56bf655f` |
| 17.2 | 46 | 46 | 0.058898847631242 | 0 | `b78713c3a1e94b1faf6ff2d8020b3496` |
| 18.2 | 46 | 46 | 0.058898847631242 | 0 | `4aebabc000dc42f68b2ff77a1833ee98` |
| 19.2 | 46 | 46 | 0.058898847631242 | 0 | `92f6e328aabb489c9bad92c0b76af26e` |
| 20.2 | 46 | 46 | 0.058898847631242 | 0 | `c1dfa304c3794454a098a7bfe65b3535` |
| 21.2 | 46 | 46 | 0.058898847631242 | 0 | `ddffc9251d554a3b89ee27d431055ad8` |
| 22.2 | 46 | 46 | 0.058898847631242 | 0 | `5acd2c56da6746a4824993a10c8d8748` |
| 23.2 | 46 | 46 | 0.058898847631242 | 0 | `901f489fb4ed4407ad8d21b2405ce55d` |
| 24.2 | 46 | 46 | 0.058898847631242 | 0 | `30b9e1956a5940c0a29ddf3675f3f2f4` |
| 25.2 | 5 | 46 | 0.058898847631242 | -41 | `3983a364e9ce439d9526e8fa41a18d7d` |
| 26.2 | 11 | 46 | 0.058898847631242 | 6 | `ea9d9c31700743268fab1d18840c0bf0` |
| 27.4 | 18 | 46 | 0.058898847631242 | 7 | `84baf0d62a4a4c978681c0fbd5c36d9d` |
| 28.4 | 24 | 46 | 0.058898847631242 | 6 | `54f07f6753354531b3c316fef3eb2e17` |
| 30.0 | 34 | 46 | 0.058898847631242 | 10 | `137d84d866474c35b69f221c856f22af` |
| 31.2 | 41 | 46 | 0.058898847631242 | 7 | `984de2601a5341c8bb46ff53c8d6ce3d` |
| 32.2 | 46 | 46 | 0.058898847631242 | 5 | `4bfe70e80cc945ba9691705ff16ea55f` |
| 33.4 | 46 | 46 | 0.058898847631242 | 0 | `323aa7edf7014d77bea7c1486d3f1359` |
| 34.4 | 46 | 46 | 0.058898847631242 | 0 | `0c99f12010c642b98d09aa2c899033ba` |
| 35.4 | 46 | 46 | 0.058898847631242 | 0 | `5880a6563fa646d3a3a2e7a7f60677ac` |
| 36.4 | 46 | 46 | 0.058898847631242 | 0 | `087c7141f92046e197e571b9157f6882` |
| 37.4 | 46 | 46 | 0.058898847631242 | 0 | `6902d8aafbd44c7db66f362f0b3aff02` |
| 38.6 | 5 | 46 | 0.058898847631242 | -41 | `fab640f8c320439a87b0227e783692b1` |
| 39.6 | 11 | 46 | 0.058898847631242 | 6 | `159a07366b214d6c85c19826a3c74533` |
| 40.6 | 17 | 46 | 0.058898847631242 | 6 | `0d98dfa484ea4c7bb76ac3ea3c5338e1` |
| 41.6 | 23 | 46 | 0.058898847631242 | 6 | `82366f2b311648cba71d037157e34463` |
| 42.6 | 29 | 46 | 0.058898847631242 | 6 | `035b46d9e11c4198a8153ac2e77cffd5` |
| 43.6 | 35 | 46 | 0.058898847631242 | 6 | `4bd21497d29242788fb0296b0ecdc5a3` |
| 44.6 | 41 | 46 | 0.058898847631242 | 6 | `ca91dd0c3cf545ac8175d4de1782c02a` |
| 45.8 | 46 | 46 | 0.058898847631242 | 5 | `adc6e79c4e364c258d76faaf89c65e05` |
| 47.0 | 46 | 46 | 0.058898847631242 | 0 | `c1e4f380785f450b9c48d4926255c784` |
| 48.0 | 46 | 46 | 0.058898847631242 | 0 | `043f0d9d8fbd4a39a881085e3dfe49d8` |
| 49.0 | 46 | 46 | 0.058898847631242 | 0 | `192397f4fe1844509aec476d537f002d` |
| 50.0 | 2 | 46 | 0.058898847631242 | -44 | `7172b5ae027d428e9858ebb4c6a2695f` |
| 51.2 | 9 | 46 | 0.058898847631242 | 7 | `ea14d5a9efb64deb8d80dfaa2590984c` |
| 52.6 | 17 | 46 | 0.058898847631242 | 8 | `375ef42e7a8a4caca156cb09566917ed` |
| 53.6 | 23 | 46 | 0.058898847631242 | 6 | `36b24f81866d4006a668784a0563e492` |
| 55.0 | 32 | 46 | 0.058898847631242 | 9 | `7f92e602ac44403ca04e1dd27f2a3015` |
| 56.2 | 39 | 46 | 0.058898847631242 | 7 | `09e4f85498c34e7d9270af16dee156e3` |
| 57.6 | 46 | 46 | 0.058898847631242 | 7 | `8fc36694bc72468d9e7c6ab358b7b84b` |
| 58.6 | 46 | 46 | 0.058898847631242 | 0 | `e11381a506f945a6a948e2e809a7e8c8` |
| 59.8 | 46 | 46 | 0.058898847631242 | 0 | `0bc4ca66d6744e80aa010aac00807b6f` |
| 60.8 | 46 | 46 | 0.058898847631242 | 0 | `8f3de5272fdf4404ab174b166104883d` |
| 61.8 | 46 | 46 | 0.058898847631242 | 0 | `d7bff09d1ba1415295750348490d7669` |
| 62.8 | 2 | 46 | 0.058898847631242 | -44 | `f3fd1b42202d488e82a9e41e43bc06cc` |
| 63.8 | 8 | 46 | 0.058898847631242 | 6 | `51eb79976bd74c20b28ea96a9752415c` |
| 64.8 | 15 | 46 | 0.058898847631242 | 7 | `e76be4bc0e394bb7884a55bfc0231212` |
| 66.0 | 21 | 46 | 0.058898847631242 | 6 | `83bd8e15be684f749b4c5f36ff79b510` |
| 67.0 | 27 | 46 | 0.058898847631242 | 6 | `902d9a719e6a480784ed1aaf29e4425c` |
| 68.0 | 33 | 46 | 0.058898847631242 | 6 | `7e72cf69dca84462819a03a09b94aa95` |
| 69.0 | 39 | 46 | 0.058898847631242 | 6 | `972e741a9a2d49fdb9150715f223b2c0` |
| 70.0 | 45 | 46 | 0.058898847631242 | 6 | `b9f38529fe3c41798b474e3351b26ce9` |
| 71.2 | 46 | 46 | 0.058898847631242 | 1 | `def34835af71455b91263c0043353929` |
| 72.2 | 46 | 46 | 0.058898847631242 | 0 | `8bec9b451c124018ae01e5819945f769` |
| 73.2 | 46 | 46 | 0.058898847631242 | 0 | `e0b214931e624cbcbff387d6be77b65d` |
| 74.4 | 6 | 46 | 0.058898847631242 | -40 | `116366a2d930433c9d730c763805891a` |
| 75.4 | 13 | 46 | 0.058898847631242 | 7 | `628728d42bfc4c54980634f93f8716fa` |
| 77.2 | 23 | 46 | 0.058898847631242 | 10 | `0fb63ea393cf40bcbd758d3bb3012241` |
| 78.2 | 30 | 46 | 0.058898847631242 | 7 | `9b00558cf7444f2695a22848f5e7fb23` |
| 79.6 | 38 | 46 | 0.058898847631242 | 8 | `ab0498edc8e64284a76c986fa0d7023f` |
| 81.2 | 46 | 46 | 0.058898847631242 | 8 | `42721cf3278c45e3aa1e2c33e663cc2c` |
| 82.6 | 46 | 46 | 0.058898847631242 | 0 | `7400d50d87724a23b874a9da704049ed` |
| 83.6 | 46 | 46 | 0.058898847631242 | 0 | `c09abc3d93844d30a86c9cde907d9147` |
| 84.6 | 46 | 46 | 0.058898847631242 | 0 | `a4356a1e15c34c429055ade5c530aa0c` |
| 85.6 | 46 | 46 | 0.058898847631242 | 0 | `f2dca45a95b648aa9d548bc0c29d61ae` |
| 86.8 | 46 | 46 | 0.058898847631242 | 0 | `cb42ba9bf66b4479bcffe2e079e29340` |
| 87.8 | 46 | 46 | 0.058898847631242 | 0 | `be6a507519784c80892fa6aceb1a6083` |
| 88.8 | 1 | 46 | 0.058898847631242 | -45 | `ec24b941fae24b498348910953eac2f0` |
| 90.0 | 7 | 46 | 0.058898847631242 | 6 | `c95bfe076e8a4ffb8b424f3a1b23fd25` |
| 91.0 | 13 | 46 | 0.058898847631242 | 6 | `0a8a6e162ada4ae996942c933f84a312` |
| 92.0 | 19 | 46 | 0.058898847631242 | 6 | `f71ba600490d4d74ad433ed4e4dde43c` |
| 93.0 | 25 | 46 | 0.058898847631242 | 6 | `85c20aafbd5a4a22b7b20b9ee6321b29` |
| 94.0 | 31 | 46 | 0.058898847631242 | 6 | `a790052ab7774b6d886f961c79ffdb80` |
| 95.0 | 37 | 46 | 0.058898847631242 | 6 | `ef32a9a3b3e44774b954eaed4278b4c8` |
| 96.0 | 43 | 46 | 0.058898847631242 | 6 | `188a6af65abd4aba9701328b6ac02b6c` |
| 97.0 | 46 | 46 | 0.058898847631242 | 3 | `9f20d509a7194dd4bc2ea78d03ce0b43` |
| 98.0 | 46 | 46 | 0.058898847631242 | 0 | `549d99956a7941c0ac0bbbd4e56ac197` |
| 99.2 | 3 | 46 | 0.058898847631242 | -43 | `d3bf967cc63a480db9d90da8901e6112` |
| 100.2 | 9 | 46 | 0.058898847631242 | 6 | `f8a9ea7c71ba49428e8e9d3d7f7e9ac0` |
| 101.2 | 15 | 46 | 0.058898847631242 | 6 | `d9c4ecb9952b4610ad172a5ea538bc3b` |
| 102.2 | 21 | 46 | 0.058898847631242 | 6 | `ebd06a6742a54bdfb59d166f85f23b59` |
| 103.2 | 27 | 46 | 0.058898847631242 | 6 | `11bbfde67507456abd0d380d828a4710` |
| 104.2 | 33 | 46 | 0.058898847631242 | 6 | `7cfe4cfc128b48afadb97856c90cae7c` |
| 105.2 | 39 | 46 | 0.058898847631242 | 6 | `cca48368a2b847ef9b258221a4a65168` |
| 106.2 | 46 | 46 | 0.058898847631242 | 7 | `25e05595959d4c919c8a00c29024956e` |
| 107.4 | 46 | 46 | 0.058898847631242 | 0 | `e890cbdecdb94793b2072b11eb4047d5` |
| 108.4 | 46 | 46 | 0.058898847631242 | 0 | `e09779a77b174f878a4812f71659636f` |
| 109.6 | 46 | 46 | 0.058898847631242 | 0 | `d4998376548b405a9f91963a5a8c2b16` |
| 110.6 | 2 | 46 | 0.058898847631242 | -44 | `395e68bd9df44b8e8f014753bfb48aa0` |
| 111.6 | 8 | 46 | 0.058898847631242 | 6 | `e145ae6155984965874aa33e29ce87a9` |
| 112.6 | 14 | 46 | 0.058898847631242 | 6 | `64cf497b22284ef1a293f72a0483b1b7` |
| 113.6 | 20 | 46 | 0.058898847631242 | 6 | `2909178feccf45ab9b1a51a223c94a0f` |
| 114.6 | 26 | 46 | 0.058898847631242 | 6 | `a5916ff0b90e4925924db479bf597f35` |
| 115.6 | 32 | 46 | 0.058898847631242 | 6 | `ef791bd18bef49c7ad55e8cf146f36be` |
| 116.6 | 38 | 46 | 0.058898847631242 | 6 | `db3cd1c3a4054e359ac13431c28fbd7b` |
| 117.6 | 44 | 46 | 0.058898847631242 | 6 | `8ec036ce90b94710bec30d1f96561f52` |
| 118.6 | 46 | 46 | 0.058898847631242 | 2 | `24d1a90314384d269640d0c142f5bc82` |
| 119.6 | 46 | 46 | 0.058898847631242 | 0 | `cd0b58a2d0e8485db09d59fbaf25efb4` |
| 120.8 | 1 | 46 | 0.058898847631242 | -45 | `350e861c564f4c85b8bf81966437ccfc` |
| 121.8 | 7 | 46 | 0.058898847631242 | 6 | `4593d1537ded4ceeb1804780f63bfb28` |
| 122.8 | 13 | 46 | 0.058898847631242 | 6 | `233816820a094de4925d3587b28ee7aa` |
| 123.8 | 19 | 46 | 0.058898847631242 | 6 | `41a1c6679f2d4a9683090db46379ddd5` |
| 124.8 | 25 | 46 | 0.058898847631242 | 6 | `96f81a924b8847218fe1493fb371d892` |
| 125.8 | 31 | 46 | 0.058898847631242 | 6 | `c001d4f14ed44023913bcc143afde240` |
| 126.8 | 37 | 46 | 0.058898847631242 | 6 | `98cc9453769542a2937f8f0d48fb2bee` |
| 127.8 | 43 | 46 | 0.058898847631242 | 6 | `3a1ab686b8f64df4a1c4e87d9ad65cc2` |
| 128.8 | 46 | 46 | 0.058898847631242 | 3 | `de2ea847e389469c8978d6b16cc9a954` |
| 129.8 | 46 | 46 | 0.058898847631242 | 0 | `92d89e006e9c4a02822a87aece4cbea3` |
| 130.8 | 46 | 46 | 0.058898847631242 | 0 | `fa87618bf41c448998af93ff431163ae` |
| 132.0 | 3 | 46 | 0.058898847631242 | -43 | `57fcf18f495945ce8f9bfe2786fca851` |
| 133.0 | 9 | 46 | 0.058898847631242 | 6 | `9787cd20423c4b7fba190b3709374c60` |
| 134.0 | 15 | 46 | 0.058898847631242 | 6 | `d46cd140365b417ab81acb9ea47d6e6c` |
| 135.0 | 21 | 46 | 0.058898847631242 | 6 | `c0bb7863de4649aca7b60231e557acd6` |
| 136.0 | 27 | 46 | 0.058898847631242 | 6 | `fe1d55d8031b46bc9fbb121dffc948b4` |
| 137.0 | 33 | 46 | 0.058898847631242 | 6 | `6b9693cf1b904529a808e810101fe1e7` |
| 138.0 | 39 | 46 | 0.058898847631242 | 6 | `2bda901e333c465eb05b78c0d75a2bab` |
| 139.0 | 45 | 46 | 0.058898847631242 | 6 | `228372d68f624b8c842df7dfba339334` |
| 140.0 | 46 | 46 | 0.058898847631242 | 1 | `e43f75c9918645ef99bf62f773104b16` |
| 141.2 | 46 | 46 | 0.058898847631242 | 0 | `e9b2f52c6cfc42b2a4a370d732850dd5` |
| 142.2 | 5 | 46 | 0.058898847631242 | -41 | `3419286d95bb45579754033a263e257b` |
| 143.2 | 11 | 46 | 0.058898847631242 | 6 | `c8f51790004142c4aa1618217dc51614` |
| 144.2 | 17 | 46 | 0.058898847631242 | 6 | `10116bcb6ac54e628b66e097db2cc32e` |
| 145.2 | 23 | 46 | 0.058898847631242 | 6 | `19d95e9d34194ee4beb2557609b07588` |
| 146.2 | 29 | 46 | 0.058898847631242 | 6 | `4b346d4761864993bb97eb06ba8ea3af` |
| 147.2 | 35 | 46 | 0.058898847631242 | 6 | `79f293a9006f43c5a0a49b927c52fa0c` |
| 148.2 | 41 | 46 | 0.058898847631242 | 6 | `5ebc4477fe6c428ebadcfb7a326ff6fa` |
| 149.2 | 46 | 46 | 0.058898847631242 | 5 | `9b034c9a56c9444e9623ecc5993ecfaf` |
| 150.4 | 0 | 46 | 0.058898847631242 | -46 | `67f293758f064b5197b6a48d1bc26e23` |
| 151.4 | 6 | 46 | 0.058898847631242 | 6 | `43fbb8f5fe0a4ac296da214873fedcce` |
| 152.4 | 12 | 46 | 0.058898847631242 | 6 | `c1efd055e8a041c6b7f499554bdabd6d` |
| 153.4 | 18 | 46 | 0.058898847631242 | 6 | `a81d2f27686f43f1b23e7b0bcf9ce62e` |
| 154.4 | 24 | 46 | 0.058898847631242 | 6 | `797760be34014b48a2af7dbba75c6179` |
| 155.4 | 30 | 46 | 0.058898847631242 | 6 | `2572794d287f409e9d5a54c8f8a6c385` |
| 156.4 | 36 | 46 | 0.058898847631242 | 6 | `3cc45deaa1564011abda7e7b6f7269af` |
| 157.4 | 42 | 46 | 0.058898847631242 | 6 | `9645f4bb3ee44a348cd0651c78934b12` |
| 158.4 | 46 | 46 | 0.058898847631242 | 4 | `61a121be7f9a412dbfe7cad1b66a679f` |
| 159.4 | 46 | 46 | 0.058898847631242 | 0 | `8cab39100ac646f7952d5d5705b77f51` |
| 160.6 | 46 | 46 | 0.058898847631242 | 0 | `a9bb792fcfc24a9f8d3a841a8f4cf551` |
| 161.6 | 5 | 46 | 0.058898847631242 | -41 | `437c847dd33b4032858e4b78f8ff9be9` |
| 162.6 | 11 | 46 | 0.058898847631242 | 6 | `8717999c556345709ea6efddaae75995` |
| 163.8 | 18 | 46 | 0.058898847631242 | 7 | `8d6a7a26df554b8f8365e6e3d50e36c3` |
| 164.8 | 24 | 46 | 0.058898847631242 | 6 | `1cadff93e25f4985889be259b70b2599` |
| 165.8 | 30 | 46 | 0.058898847631242 | 6 | `caa0db41dcd14e388b4e342bb6e2bc7b` |
| 166.8 | 36 | 46 | 0.058898847631242 | 6 | `8ba0307589f24a2682b09aaaa183889b` |
| 167.8 | 42 | 46 | 0.058898847631242 | 6 | `8533bec3ca4345a08c80f9a433934c1c` |
| 168.8 | 48 | 48 | 0.06145966709346991 | 6 | `cefcd54c836946a0b04da44572dad089` |
| 169.8 | 54 | 54 | 0.06914212548015365 | 6 | `c97b7a115ab34f37a191c4b016cc1450` |
| 170.8 | 60 | 60 | 0.07682458386683738 | 6 | `89165466c4914aea93ae37d314dd2dbc` |
| 171.8 | 61 | 61 | 0.07810499359795134 | 1 | `55569157852e4e0d8b9510808b4477de` |
| 173.0 | 61 | 61 | 0.07810499359795134 | 0 | `6d534c43b3424c42bea7d8aaa58d796d` |
| 174.0 | 1 | 61 | 0.07810499359795134 | -60 | `caa801fdedac408199132d24cfbb3540` |
| 175.0 | 7 | 61 | 0.07810499359795134 | 6 | `ceaae793dea44b8daf717ecb59131f93` |
| 176.0 | 13 | 61 | 0.07810499359795134 | 6 | `6fd8194f438e41bdb88b1e89c7045a91` |
| 177.0 | 19 | 61 | 0.07810499359795134 | 6 | `be33f78e208747f4b418d496d16b8a89` |
| 178.0 | 25 | 61 | 0.07810499359795134 | 6 | `e7198febec9343b086ab6c8165fca934` |
| 179.0 | 31 | 61 | 0.07810499359795134 | 6 | `c791ec5de123422489c55fffdecc4fe1` |
| 180.0 | 35 | 61 | 0.07810499359795134 | 4 | `01ee34e9c9f24815b93e726d6f1c0508` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 326 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 170 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 202 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 124 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=326.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=170.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=202.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=124.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_180_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 1.8s; refs: 9433cd97c37f46adb794c149a88b80ef, fcd62581f1ce4284b6bf2f279b678472, 7c6144ae96464b88a3d44f594595e7b2, +1 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a0a166f072c84f12949b1263770a7061
- **2.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: dfecd2b136f14947869095c2eb414dbc
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 574}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21fbae0c6f3049f7861846d3aa85d9dc
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: a52bbf932397443f8558c27f3efeda3a
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04ffda8e23d241e181679ee7f8e5388f
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: ecdfab9f6dd646148c578601f1aea7f6
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 621}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c970876aec74f798fd4a8109e08a980
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 535ad2b127a44300a0190626883e991f
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 862, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4f61723d98d49c5a086dfe84a4b87ec
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 662}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67bf5410f3454ff3b324ef8bf389349e
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1f4bba9d9f74013900aeff0e6708c6d
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 788a9ca282274272aa3854728f34c06d
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 613}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab55eea0bef4465c951bd3005c24bfb7
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2aac02a927174ce9b5cede2c2d21f32e
- **8.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [702, 599], "release_at_end": false, "star; refs: 657f55fa41a74404813a29f15bd0e78a
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 698, "y": 610}, {"buttons": [], "duratio; visual=unclear; refs: 12567ce86400477c8fcadc04a71621af
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7b75fb6c0d44f778a6bebae1f44170c
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5604adabd3b34900b5fb7689cdeff939
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3778543de9a4463bf456a0ff734823a
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7122dd06914643c58a0679925540ac96
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: e552b53c9cbb4d6899fb2602396c3a2d
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 608}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96ee41b9c62c49239af0662764829469
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 622}, {"buttons": [], "duration_ms":; visual=unclear; refs: 518eebb25a21405591c1a49b78303d40
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 588, "y": 685}, {"buttons": [], "duration_m; visual=unclear; refs: ef8c9080360544219116651b2414b4f7
- **12.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [728, 650], "release_at_end": false, "start_f; refs: 7928cb69a1fa4c8992bb7ebd3232fd73
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 581, "y": 677}, {"buttons": [], "duration_m; visual=unclear; refs: e4891755f98b41429b9ead5ffc71e922
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 577, "y": 669}, {"buttons": [], "duration_m; visual=unclear; refs: 69d98e30acbc45caba7e8556325622a3
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 576, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: 187bc95c3a3c4e518ee719e4cbac4611
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: a495c3bad5ef4d1faf4a256fc5462980
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19ba8ab540524dcda19f22a4249d9f97
- **14.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [535, 801], "release_at_end": false, "start_f; refs: 49f9ac3beeaf47fcb35ebe5de8f9a1db
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 548, "y": 707}, {"buttons": [], "duration_m; visual=unclear; refs: 2b89484a00c74d39b4efd4e44ea996d2
- **15.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b44ba58b3be1425e9ba8d40fd2465d4d
- **15.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 534, "y": 710}, {"buttons": [], "duration_m; visual=unclear; refs: 5a67d31c88184aaf8dd6d9b94b2cf91e
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94eab15780fb48d991c6112ebce3170d
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 526, "y": 711}, {"buttons": [], "duration_m; visual=unclear; refs: 8a71779f79ea4802bc0a8d175fd4bd62
- **16.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e29ffbe6ba134214bba6a38c8dc81e01
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 523, "y": 710}, {"buttons": [], "duration_m; visual=unclear; refs: f17e627626194e5f9250e067cdd458fc
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94b5ae0164fb49dcad7beb4466b765e0
- **17.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5755aae46e1f41719a8fa5dd548ecfb0
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 520, "y": 707}, {"buttons": [], "duration_m; visual=unclear; refs: 74640ab6b84b4b6bb620211860ba2f19
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 834eaf08cae045afb310dfa56dc5eba1
- **17.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 72f9f46dde7c4df4b5945b67e9708dcc
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 516, "y": 707}, {"buttons": [], "duration_m; visual=unclear; refs: cbc0e6afa84a4778b565813ebb24b3ff
- **18.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 580257a6e314434ab4d3920bb5c6ddb1
- **18.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e0e28ebf125349a3b9d2125df6e5a53e
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 513, "y": 707}, {"buttons": [], "duration_m; visual=unclear; refs: 884a0efcb9b54879b4c4d1b0d6cde367
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 663ec51c905d44df8cd4559734adb451
- **19.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4da1235742db4247a55cf6611f5341a3
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 510, "y": 706}, {"buttons": [], "duration_m; visual=unclear; refs: 6c95e19e977f4fedbc9dc9a2ed3332b7
- **19.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef0280a412f54952b48eb6b9b5f95ff3
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 509, "y": 703}, {"buttons": [], "duration_m; visual=unclear; refs: d2cd6cdc8c4f4bd9ac2a75d9b7bdf7ed
- **20.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7a93bdaf9c0446a891effd78ea2e5885
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 505, "y": 700}, {"buttons": [], "duration_m; visual=unclear; refs: 38a17d43d37847aa8e5faecabd2bd232
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b47c8aeb02554c0caf9a4f9aa1371487
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 504, "y": 697}, {"buttons": [], "duration_m; visual=unclear; refs: c5be43d2126d4e698c759bb1d719777d
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 503, "y": 694}, {"buttons": [], "duration_m; visual=unclear; refs: 42a40cc8bae34a58a477c11c7492d002
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 500, "y": 693}, {"buttons": [], "duration_m; visual=unclear; refs: 907c434243404f44b97158b2fa4269e0
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 500, "y": 692}, {"buttons": [], "duration_m; visual=unclear; refs: daedfd5e465746b3adaa51fbd1d71ead
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 500, "y": 689}, {"buttons": [], "duration_m; visual=unclear; refs: a539c08be71f46aab36fe066191d0fb1
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85e77e8f8b134b10af7fd76cd0b2aee6
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 500, "y": 688}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 23.0s; refs: f5329f791bb240f696fc8f34afe7807e, 024ab284581d474a825b72f44f71aad5
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 500, "y": 688}, {"buttons": [], "duration_m; visual=unclear; refs: 38bdbba06a6a4d989676d19f981e8571
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: d79d288b1ec54c6f8a217dee9ff55f9d
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed1b79a97e584584824ea9d2874dc043
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 491, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46ce27e3f7844e94b1b7c92fabdb25f6
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 491, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8af83078f07046d39afeb759958a4ae6
- **25.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [491, 688], "release_at_end": false, "start_f; refs: 348d82fa228e42028b03f061082214a8
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 490, "y": 688}, {"buttons": [], "duration_m; visual=unclear; refs: f293508f5c924974a33da5c5522cf9d3
- **26.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c1cdd8b6ba3546638c49b1b8aefb8287
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 489, "y": 688}, {"buttons": [], "duration_m; visual=unclear; refs: 1d614ec8910c46e88a8554b7845acaf5
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af03f8869d4f4a4f8776f5d171c8dc7f
- **26.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9715eb7f1afa4a2a9c388b591d0eed62
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 486, "y": 688}, {"buttons": [], "duration_m; visual=unclear; refs: c08ee99f1c7d434483774f02da238268
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5bfc0c4c29c849ff97db57b04f1cfc96
- **27.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 85c2d0f36f244273b8b1c7e65978b3ee
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 480, "y": 685}, {"buttons": [], "duration_m; visual=unclear; refs: 2b81f5882f16493ebfe144c1071eaa16
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bda1bad9c374b69acd02aebbd4cc01e
- **28.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 818cec74db1d4c909fa7adf51ad2a928
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 477, "y": 682}, {"buttons": [], "duration_m; visual=unclear; refs: 2c3178ea86294301b20149b1aa1d5135
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f06ddaa8314456f81834a1d0cacd489
- **28.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cd33a3136cad43c1a1e3128a57107f18
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 476, "y": 679}, {"buttons": [], "duration_m; visual=unclear; refs: 8ce1d9d38ecc4851ad25884298aa2fb0
- **28.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e84abc8f5d914eed87dd378832816625
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 495, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf561ca4011046d193613096759d1576
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 640}, {"buttons": [], "duration_ms":; visual=unclear; refs: d0e07b430579499fadc7edd85ea849df
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a6c385f163d45dc8820adbe91c0d07f
- **30.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [538, 626], "release_at_end": false, "start_f; refs: 8ca8d4ac97c64516ba76a3e114599ad5
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2ccb6f51ecb4c52b74c4138e29eebd6
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 538, "y": 637}, {"buttons": [], "duration_m; visual=unclear; refs: 6457154a947e4db4a2bf04dab97e487e
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 539, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: 089dead119ee403586d296f79dc648e0
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7f9f9480e3345bc834515041e338caa
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 546, "y": 619}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a0d800755b043539d108a61b15e5878
- **32.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [568, 584], "release_at_end": false, "start_f; refs: 174e0928008d40428eb632887ab7852f
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 549, "y": 616}, {"buttons": [], "duration_m; visual=unclear; refs: 7983e6555d0a4848845768687e7a4d66
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 553, "y": 613}, {"buttons": [], "duration_m; visual=unclear; refs: 5d8654db2c5148e6b5c24c16a3a64535
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 554, "y": 609}, {"buttons": [], "duration_m; visual=unclear; refs: 598ef262d6f94814b4b7a8dab43fddf3
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 558, "y": 608}, {"buttons": [], "duration_m; visual=unclear; refs: 103992ced39b418a83470f6567a64279
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 564, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67cc2b9a7c7d41a985a3cc6fc91865f1
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 570, "y": 601}, {"buttons": [], "duration_m; visual=unclear; refs: 98db5c4e33da4f508288ef64a4277413
- **34.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e6349754f697443ca0c6c2b1b437b842
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 576, "y": 601}, {"buttons": [], "duration_m; visual=unclear; refs: 006ed4edac9248fd8bb625dc33c003ba
- **35.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de2bfcff326b43cc8f394ec570af5b95
- **35.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 577, "y": 601}, {"buttons": [], "duration_m; visual=unclear; refs: ddc880e369cd412395e0f56f385f5cd3
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 588, "y": 601}, {"buttons": [], "duration_m; visual=unclear; refs: 0aa720b6831d4f6d8022d2b611d0cf16
- **36.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5d738ddf0d694a74b025229f44a1616f
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 626, "y": 594}, {"buttons": [], "duration_m; visual=unclear; refs: 891ea653b8af4b8788b2c20a33bf8ba2
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81626b9ccdc54aa394572b6ec3ac791a
- **36.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1df12308d5144dc3867568d88644d217
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 647, "y": 586}, {"buttons": [], "duration_m; visual=unclear; refs: 320dcc13682b4eecbec7c87d81b9a03d
- **37.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd00e7bb96664d76911470f127947b8e
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28b60a41e1e3409d971665e12e876d4c
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 655, "y": 579}, {"buttons": ["left"], "d; visual=unclear; refs: bfcf268bff814cf2a9d08b015b6bbfcd
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 665, "y": 578}, {"buttons": [], "duration_m; visual=unclear; refs: 5c4b20aad67d4f5fba06acfd759f3d1c
- **38.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8776de00abf44f858196e9bef79f0863
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 673, "y": 574}, {"buttons": [], "duration_m; visual=unclear; refs: 8e2a381b0384480a8f94bedc7f842dd4
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f259070931a433fb6c46f83219faa18
- **39.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9574cf00b0864f5b9ac4b465bd658302
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 652, "y": 573}, {"buttons": [], "durat; visual=unclear; refs: ac161ac427d949b29b0fcbec5dbc0ed8
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3a7683525234bf8bd81cdaeb5781bb5
- **40.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c65839667c564014a9b3826c30f28f86
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 546, "y": 555}, {"buttons": [], "durat; visual=unclear; refs: 8e19b495a9184e51aa24ad719f8d9dc8
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb02078d96094e969e50d947a41ff3c8
- **41.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cef3933071704d0880e72262f6747d89
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 528, "y": 544}, {"buttons": [], "durat; visual=unclear; refs: da257f3172354473b036d5f0a92f3f15
- **41.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5aab9d8a35784f509fbc785cd61ec4ea
- **41.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c502efda4914425b864badb99042e4a9
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 521, "y": 544}, {"buttons": [], "durat; visual=unclear; refs: ba9b12c018de40c78ef090904bf873a4
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 688491b5712e4a65bcc6ae1a09c609c5
- **42.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a16d685a289c4bbcac68ee26733124b2
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 503, "y": 537}, {"buttons": [], "durat; visual=unclear; refs: 463ff6fb326a4d1fb931530c1856a75e
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9eb90a4bdf140ca800b66c43d2e7b25
- **43.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: daf56823dadd44d2be88499a4935417b
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 461, "y": 533}, {"buttons": [], "durat; visual=unclear; refs: f02fd7d98b494e71a30de6f3068e2230
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59987eca9d7646229542d00d137cf813
- **43.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a58beab3b8704c8eaebeeab983842608
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 447, "y": 533}, {"buttons": [], "durat; visual=unclear; refs: 0e5b3cc1bc3e4c7b93c2632d3653396d
- **43.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0728b0dd47d41f6ad6f60144b7d48a1
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 448, "y": 533}, {"buttons": ["le; visual=unclear; refs: 27db3ca3aa294b8aafb70f81d2ddff76
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 504, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5a4202cb2ef47fda2d499ba58a395e7
- **45.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e6689bd2b854469ba7dac7f0cc2e3aaf
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 712, "y": 537}, {"buttons": [], "duration_m; visual=unclear; refs: 7e784ed503a04598abfa0fb9a4558f76
- **45.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5aae1281af04abd82b61ceaefb63315
- **46.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5f361b2e2f944e30a04161fa5f6340d6
- **46.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 697, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: b18f80ab4c8f46f29b85b705315052c9
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 333dd5d174c74367974199af77db8856
- **46.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b34da71157034ece9391c29582282805
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 709, "y": 506}, {"buttons": [], "durat; visual=unclear; refs: 370d5c0660c9456ebade3a0bf7142d21
- **47.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b19138946e0c4840956de1ed0ae87af6
- **47.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: faa211c614ba4633a507d502df20a531
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 708, "y": 492}, {"buttons": [], "durat; visual=unclear; refs: 4c3a6a13edbb440681a0c43e9b984e7c
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1895df67f5484c129aa9fa1a56a31afb
- **48.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 40cce61beada472eae3e0e838b58891b
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 766, "y": 475}, {"buttons": [], "durat; visual=unclear; refs: ed41feb9f01c4926abaf663e6d2a3646
- **48.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b02177f8446c4895a6a5b0e96e58af2f
- **48.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 756, "y": 468}, {"buttons": [], "duration_m; visual=unclear; refs: 29b698449663432fb16311b7bbdce73c
- **49.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dbba82a47c484f8fb63dba3aa3b0ca36
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 744, "y": 465}, {"buttons": [], "duration_m; visual=unclear; refs: b39faaf670bd4672acbfdcbf162c344e
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e67b644da2ef4ffdacb121eea7b7455a
- **49.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 11f7eecb3baa4da295e3b2d45dcc1a55
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 758, "y": 468}, {"buttons": [], "durat; visual=unclear; refs: 63cbf99e34954b42b890c494a6ba4cb9
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3e8a39d159b41d383ff1026447f5340
- **50.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c0b5a20247e64923a3c3bef337aeedd5
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 786, "y": 464}, {"buttons": [], "durat; visual=unclear; refs: 34c6eaa2e4f04cf2b768592c5453bd32
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d177b02eb15b49eabe0d59ecd5aa4087
- **50.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d3d2b8285f2e4d18ac08e3290135c8ba
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 786, "y": 476}, {"buttons": [], "durat; visual=unclear; refs: 5bf05328c5674d9f9027afdd26a53c3b
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85317fe21d7f4bbe8e537051f8218e27
- **51.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c097db052ce548b6abc62d9ba41e2d61
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 778, "y": 490}, {"buttons": [], "durat; visual=unclear; refs: 4c8aa687af7141699ee186d7025c12bc
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e75131cd1f784b33b9853cc5f0b0e59d
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 789, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: ea339436f94a446797e02a48e222d5c4
- **52.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fc11618d88ef41c9bd58e356ab906195
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 803, "y": 485}, {"buttons": [], "duration_m; visual=unclear; refs: 2aad1c5c8df049d4b600a17345c44e34
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74bd6e9010424bd5ba69cfb1e2df105c
- **53.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a060db9d7f6e464b940e8b9cdf3fbaf7
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 803, "y": 488}, {"buttons": [], "durat; visual=unclear; refs: fd37673b96744f9dbabeaaeb6520df26
- **53.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aebb30b3e5da4f3cad4c9c8bbdd7ad5b
- **53.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6ccb47973a724928a1b975c9129ce7eb
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 802, "y": 491}, {"buttons": [], "durat; visual=unclear; refs: 5fbfe13fb56249298639e7f9b27eb02c
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55b0629a33c848779eac77d39388928a
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 802, "y": 491}, {"buttons": [], "duration_m; visual=unclear; refs: c931bfd4518a4a038ab62b12010dcd21
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 802, "y": 491}, {"buttons": [], "duration_m; visual=unclear; refs: 8f4479538e4d4eaf8dd599373d19593b
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ffb9638701b4d21bc2f18b9416c2866
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 807, "y": 474}, {"buttons": [], "duration_m; visual=unclear; refs: 8b65e46775364926ba71a52aef12d5bd
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7dd97012f5814ff0b39dd0f6cba367ee
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 807, "y": 467}, {"buttons": [], "duration_m; visual=unclear; refs: a8699f717a1a488ea175c2eb317ee19e
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 804, "y": 474}, {"buttons": [], "duration_m; visual=unclear; refs: c9e53d1ec25d436bb1357a25877d53a8
- **57.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc3b9a6c211244daa94ac05e347df41f
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 818, "y": 471}, {"buttons": [], "duration_m; visual=unclear; refs: d5a07cd429f84520bc14e5828056e921
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6f3e4f64c934b3b9e4141b4bae2be0b
- **57.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 144864d8a26e435f9891d1582e01029d
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1156; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 812, "y": 456}, {"buttons": ["left"],; visual=unclear; refs: c8e9bc85da564c76b37a825938faffff
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00265b01085f462f85bff082cb464937
- **58.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4686e853fb964932bf505354c302dce5
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 808, "y": 456}, {"buttons": [], "durat; visual=unclear; refs: cc61927d8c534773bf870bdf7a13e2a0
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90a9fdb3195c4f1d9fd66e0b6b1bb94d
- **59.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7aef7b67f2354659bd081409243325b5
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 825, "y": 457}, {"buttons": [], "durat; visual=unclear; refs: 1c26a13133d544a590b2af28e75449b3
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2a1b5e98f4f49989f554f20b06210fb
- **59.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 65f534e5dd28461b9992012b3c9f22c6
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 825, "y": 460}, {"buttons": [], "durat; visual=unclear; refs: d40df0c814b34b84b97bf09ecf82f939
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7c2c82da270411d9b7a363ee71def0b
- **60.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1409413cb4014010b69ae77845e1b062
- **60.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 865, "y": 468}, {"buttons": [], "durat; visual=unclear; refs: 7c202c9a4e664050b9d29b5491a71a12
- **60.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dab70ce043c45388c96020a7980043c
- **60.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b053b6c88c8e44daaba924c276d25fde
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 893, "y": 460}, {"buttons": [], "durat; visual=unclear; refs: 14082be08e274bac944edb5a8fa327c6
- **61.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6db44c49ec6448ae9f06dafe67a9409a
- **61.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a186bb1711a641b1bf9058d651b59f48
- **61.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 893, "y": 453}, {"buttons": [], "duration_m; visual=unclear; refs: ce6dd308359b40db8b68d2aeb9ac1338
- **61.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0105b8eac7c842a4aae293f2c75617a8
- **62.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bc79fab66a434d66abbb75709dfe378e
- **62.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 907, "y": 474}, {"buttons": [], "duration_m; visual=unclear; refs: 0edd6274ca4e4c04bd0be045b806d6a7
- **62.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 611805f768304b8cafb3825b7bf3fe6a
- **62.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3191b8cdd15c47bf94c65a70a39008c1
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 954, "y": 509}, {"buttons": [], "durat; visual=unclear; refs: 0af21d6c0d6f4a16b9f0bfda25cbe47d
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2de829db009846d9894732e5e6edeec4
- **63.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d1913c687547487d9d63e7d21da8882f
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 954, "y": 505}, {"buttons": [], "duration_m; visual=unclear; refs: 48a7067d6e504e0295ccc99abf93e73d
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95ebabd829604d1880eb854623330d2d
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 950, "y": 505}, {"buttons": [], "duration_m; visual=unclear; refs: 5cd3485ab8d14be69d8e8e36bb107e99
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57ed74d8e6a84e129901596f6c0e9e1b
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09a90260fe76440c8d91def7fbb08af9
- **65.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: afc9b8f76f9b48598104e3f1f9476822
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 921, "y": 493}, {"buttons": [], "durat; visual=unclear; refs: 1fd71e0dffb4473d9027a7a9885695eb
- **65.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0483431bab845808dc3064f471e5729
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 902, "y": 471}, {"buttons": [], "duration_m; visual=unclear; refs: 8719960ffed84de396a08e710372224a
- **66.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5150ec7fe44c4b7092877f5be0bb5d0d
- **66.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 930, "y": 485}, {"buttons": [], "duration_m; visual=unclear; refs: b1dd6cb70cef418ba147edfb3905aab1
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab94415e513145ee994d150d3ad72d14
- **66.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6303f7971497453b9a2960aad2340123
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 902, "y": 484}, {"buttons": [], "duration_m; visual=unclear; refs: 8bf5fcabff1c426b8fec6c31e52c5a60
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e14a28d32b04b6d926380d988064498
- **67.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0e471bcbcee249d5b9e366609758341f
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 876, "y": 481}, {"buttons": [], "duration_m; visual=unclear; refs: 577567d1064240ffbb1052ce335d1ea8
- **67.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d96191f9e9c346c299f3e3ab172ca049
- **67.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fd246dc3716740358f56558f81a90efa
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 911, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15730450e6b84f56b9377e3462c0e318
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: feda7726e8cc42959690d3f9dd22f668
- **68.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e34f3f1e6af14a23aea8623e8ff42364
- **68.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1368; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 911, "y": 470}, {"buttons": ["left"],; visual=unclear; refs: 024e2b8f94e145f9ad15054a4df75ec9
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 883310ca0fd04c6d8096579fcf8dcf6d
- **69.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d63f8eafa1d34fe994c309bbe6213ecc
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 855, "y": 484}, {"buttons": [], "durat; visual=unclear; refs: 01443837325c4399aff0d464af98077e
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8949a7fc23e147a4a835700b4971719a
- **69.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e959a7e62f1946f5ad32421e15f63a95
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 834, "y": 481}, {"buttons": [], "duration_m; visual=unclear; refs: 9435f0c5b6d541ad9819c39e27e6959d
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd2a19659cf249a68a8d4a7dbe50afca
- **70.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 61471e9f0b344d1ea14ab7d4ed2aff5b
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 865, "y": 482}, {"buttons": [], "duration_m; visual=unclear; refs: a01cf8990ec146c3a9f9eb3dd89efc28
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b198116a49b643d29f1e5452411952e0
- **70.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 04552d65ca364e15b38e17c430708abe
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 871, "y": 482}, {"buttons": [], "durat; visual=unclear; refs: 8026ff472629413b860a8853d31b163c
- **71.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b35c4d3292cc402c9e83647c649d19ff
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4560a15e74d14b6986fab4a8c8114eac
- **71.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9c70309f90514d88b8362461f5075022
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 871, "y": 482}, {"buttons": [], "durat; visual=unclear; refs: f239d03393ae40839e3ea6645d31b7e4
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e5d62de872e4c77a0c22b41a1585080
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 874, "y": 482}, {"buttons": [], "durat; visual=unclear; refs: 38bc7aec7a5046c0b6cbdd511ed15573
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 966, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2b526fd633344c5962033e632ea5a52
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 985, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0555968837e41f5986dfeca2538b404
- **73.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 77115cdb9ac6431e9d195da50ebf5606
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1472; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 978, "y": 511}, {"buttons": ["left"], "d; visual=unclear; refs: 0ec2d41df9df45d0bbad3b61ef0cd582
- **73.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57a8ef2b91af4653b62884b5104dd91f
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc9902155ef7426ba593ae30e5a97f24
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 938, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f19c29993a24194bc612801a234fc21
- **75.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebc321354dc147669846d2e30d74aef0
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 977, "y": 512}, {"buttons": [], "duration_m; visual=unclear; refs: 7cc83e02d68944b78e696ecedd1e4da8
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4da4c5e82ad249baa21c5b992573109e
- **75.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 088a7b1f3eb141458884dc5ace45a035
- **75.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 937, "y": 533}, {"buttons": [], "duration_m; visual=unclear; refs: a742a642aeb14139a441d1ffab926b87
- **75.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0eba53980d2048c79758eca3918d4f10
- **76.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f30cdb1e5f4e4f6eaf297d7eced93d7a
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 936, "y": 534}, {"buttons": [], "duration_m; visual=unclear; refs: 5b3491a49e0c428a9d5482d9ca65bc95
- **76.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 789df221e2f94fb992be82cb92846c7b
- **76.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fa3f7b48544d4089909bd7552c9dec79
- **76.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 932, "y": 530}, {"buttons": [], "durat; visual=unclear; refs: 2c8cbc4231a54b4d9ee0fffe0514d709
- **77.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1489a911f8c94e0d8d0fcd72f054d38c
- **77.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 88f9c22ce13744fb96db9e0ff7a9d5d6
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 916, "y": 514}, {"buttons": [], "duration_m; visual=unclear; refs: c2510a2e739844e2bffdfa915dad94d5
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0ea097d5a1e43e1988f1b5e0f18f5ea
- **78.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5ab720288f7947e8ad8b7ec72a5b6990
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 916, "y": 514}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 78.8s; refs: 075c8d5f956f4a0b8fb8afcb10b2ee36, f9fe715754244af490d1ed9fdd3909ef
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adcadbcf693742e489c85cfbb90e9c9f
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 916, "y": 514}, {"buttons": [], "durat; visual=unclear; refs: 54b15e6281ba47b18447450c0759d805
- **80.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3eda05c319f8497687e0b2a8538e0934
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 916, "y": 514}, {"buttons": [], "duration_m; visual=unclear; refs: 5cf5388f0a094ba39af0e3e92c024a9c
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9782f266518a417f8c4d535a2c8b3571
- **80.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fcb5b5badcd14151b5a851cede7b9e6c
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 916, "y": 514}, {"buttons": [], "durat; visual=unclear; repeated 3 times through 81.8s; refs: 879540ba3d224b4b974f7b18cbc75d6b, 301b4ba056134087bfbdbef41b82a682, 29eae48acb3f46e79725da4bc819d728
- **80.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca7b89ef8f0a4634bb2818817ee95709
- **81.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ec6b93ea2b9b4802b8ea509b25617772
- **81.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9aa07b10033f4874a875a0b773272144
- **81.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fb59578697114239999873db09423385
- **82.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 229f966b8c0749568c3cfb1c9b51f195
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 916, "y": 513}, {"buttons": [], "duration_m; visual=unclear; refs: 5701b96947bc489cb04c27785ba2d6e7
- **82.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 60dca5d8fd7347939bbc5c18dc317da2
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 909, "y": 485}, {"buttons": [], "duration_m; visual=unclear; refs: c58e29f6eec2405ab6222582e6c9a566
- **83.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa647648b5c3433183f2f2de7ec988d9
- **83.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f00dc77e57344dcb825b2500abc2c32
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 897, "y": 452}, {"buttons": [], "durat; visual=unclear; refs: 0930dcd02eca437fa5bee5c019d2430d
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4b5e45b04d84d29a4d1b695e2bc51db
- **84.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8e9703426d5f433ea7abd7832b733a54
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 876, "y": 438}, {"buttons": [], "durat; visual=unclear; refs: 78a9f0474fcc4895beedadae031a56de
- **84.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08449d18b0c946ae82cdd5918f86eb39
- **84.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cb51e99efcd84049ac766876c11205da
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 864, "y": 462}, {"buttons": [], "duration_m; visual=unclear; refs: 3f6c44c003f047e5b1f3f710b8723ccb
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de62a1c9d7cd474a91f125bfd6c539bc
- **85.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8882a9b5924e4d55ac10f5526e317819
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 892, "y": 469}, {"buttons": [], "duration_m; visual=unclear; refs: c0530a7020c14aff811f860607d96369
- **85.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f62f2b20cb3b45f18571eb49143df5cb
- **85.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 47432c6b0ab54c03b228370b146cc205
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 895, "y": 445}, {"buttons": [], "duration_m; visual=unclear; refs: 5618bbb64d4040f88c8905ab66a0dc0d
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9add5bd9e56b4bddafc5245decc92887
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 888, "y": 445}, {"buttons": [], "duration_m; visual=unclear; refs: 7a5c6ce086194e1ab99d0adadd0be036
- **86.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e5b642cfa8f44b6780d5781565583bc0
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 882, "y": 449}, {"buttons": [], "duration_m; visual=unclear; refs: 8158384bd8a048fcadde061456be8561
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a79ed75a6544338b9ef099884f4b81c
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 882, "y": 466}, {"buttons": [], "duration_m; visual=unclear; refs: cd4fde427c1c4dcf892f9361fac5f093
- **87.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4046f4f64f474e38ac6f872541b0a8da
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 896, "y": 465}, {"buttons": [], "durat; visual=unclear; refs: 9aa6967f5c0f47949c491f7c71aa9d22
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: baf94c0c77aa4f9e849790753587aa6e
- **88.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fdc9e57f8ece46f2b628932697a9692e
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 897, "y": 468}, {"buttons": [], "durat; visual=unclear; refs: 8d6e8063a8614effaf3a9bead0d40104
- **88.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ae39e9614b848b39a284452e93a765d
- **89.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 75a96d4a3e944db79214d23c6a85526f
- **89.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 897, "y": 468}, {"buttons": [], "duration_m; visual=unclear; refs: ad7baf8115f3497abb38fac25d4480dd
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f0222553ddf4c8fafdde382884aaf2c
- **89.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 405f880e36a041609e6eed742e985459
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 897, "y": 468}, {"buttons": [], "durat; visual=unclear; repeated 5 times through 92.0s; refs: cfe1558741d0456d8e82dc3b2b0c8d72, 25cb157965134ba88b9378a7f44bc5a7, bf78dc5786b14dd1a26ed37941ba41d8, +2 trace refs
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42c20ac9e981433b98ce677bef2aa68f
- **90.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 10d704ae71c54317a42e15c0d9238eb8
- **90.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcbd73a0e1d7439782fd046d5d945851
- **90.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b0dd025a3815477c829824c5d2cfb7df
- **91.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bb7c19eb06c40bcb74c18ec1fcc876c
- **91.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 916b6675c6c1495e835a14b7a968ee56
- **91.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21aceb8638764029b98005c42c3edc5d
- **92.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bcafbed20b7b41299fd006ded4c765a3
- **92.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41894c00b6b445a893853e8685ec7018
- **92.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4081ec742d8f45848a86a3219a53b6b1
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 897, "y": 468}, {"buttons": [], "durat; visual=unclear; refs: a29b089819d14ddab351b41b398d1264
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9780f32ba77f400bb2397b80c31c4599
- **93.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 03a8c0449efb4a21b72161f3abc19866
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 879, "y": 447}, {"buttons": [], "duration_m; visual=unclear; refs: d32c6b88ec3048d186ed555bdb12e88d
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19032c2ccd2b4a8eb65b33adc369f3d5
- **93.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8860bee62f024731ad5829de8c38647e
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 850, "y": 433}, {"buttons": [], "durat; visual=unclear; refs: 11a45ea279b14e2786897b72ab3374a2
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c136049427043b88e8b1d1b674f1222
- **94.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 10460a0b39bc4662af1a254e599ad871
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 829, "y": 433}, {"buttons": [], "duration_m; visual=unclear; refs: 810b78e3796a49c9a4f529420af69843
- **94.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63837fa636ee430a9cde21b2c92ec2bb
- **95.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0a2917c25ec147309bf3bb0c6588be79
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 829, "y": 455}, {"buttons": [], "durat; visual=unclear; refs: 7547bb5e61e74d7b9ec2f61a7ad910f5
- **95.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce0679d1f6274a0cb9d1945f6b3269e4
- **95.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 69d4f6d83c61465788716011dabdc9e1
- **95.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 829, "y": 455}, {"buttons": [], "durat; visual=unclear; refs: 6d33dae9c1e647fe94b060d654c0c803
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a938d62da4a4475827ec2ace3a16d51
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2b7342c15af422282761ba8e67fb6f1
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4ef32f6bd314bff9bf0f8e785880606
- **97.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4d3b31a7b6804cdc963e49b324842e97
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 829, "y": 455}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 97.6s; refs: a29fa4eee9d54ecf99f22d813f3edfd0, 79ef0ece432c4d1bb1aa6a7c04335ccb
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5040fc179374474a2a4ad08c8b315d4
- **97.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 277692d79232437d93407e224a20067b
- **97.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8998e771115a4813a439456298ddf744
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 829, "y": 455}, {"buttons": [], "duration_m; visual=unclear; refs: 3ae0dde8b9dd4d1b89471d31ce624186
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d73187536b44d7a8cd0d6c8e1333b67
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 829, "y": 455}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 100.0s; refs: c6e0864e38ef4908a9b07590f201c20a, 45c0fefd9f0140e099d2351eab755619, bd7b1d171aeb4a07b350f1bd46a8f6e9, +1 trace refs
- **99.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c2b1923b83b34e0194737b6e12d691bf
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5888ea7d43f7454eb65057ea6e855f66
- **100.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 829, "y": 455}, {"buttons": [], "durat; visual=unclear; refs: 09516292fe814688a6da09d3eb18d4be
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25bdf1cd956247899b638486f461fbf9
- **101.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 547c7e37ee1b4d709482584130548460
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 449}, {"buttons": [], "durat; visual=unclear; refs: 4912d15f8a7d459b898309276dd9afd8
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20d64b5cbfff487e82331a5ea436ef82
- **102.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5d8433466128492cbd9777e9aa150c81
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 446}, {"buttons": [], "durat; visual=unclear; refs: 72a50cb199634a98822062da97b67de4
- **102.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 005c92866f604f309d89f7eed4942440
- **102.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 565fab3fedfc4bca8cba9a7a12c82f16
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 443}, {"buttons": [], "durat; visual=unclear; refs: 9d66950ff7de43139712841bf2953748
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f31b2d3a56347c9b35b5f62ffbf3040
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c432ae3ae0648d4812b63efeb2e64ce
- **104.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c966ac7c523246caa762bbd186672c80
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 433}, {"buttons": [], "durat; visual=unclear; refs: 9a23339deea14fff8d555cd324bb4b78
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cbba44cadd1420f9635941ff1d63f1f
- **104.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fb6c1d86af50411ab55d6fe853253406
- **104.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 430}, {"buttons": [], "durat; visual=unclear; refs: ed0fe523aa1c419cbbcd4e8644c05abe
- **104.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7052c908c5ca4992b2a6341ba1dad59d
- **105.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e65f1367a2fd4fe6941c7333a6d8821a
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 429}, {"buttons": [], "durat; visual=unclear; refs: f144150be53c477698d022a69c29bdda
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42bfca0bd5c84d4b8eee8205c5bdd919
- **105.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b517c9130e6541deb5e6db0a82a1a5de
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 830, "y": 428}, {"buttons": [], "durat; visual=unclear; refs: 34bc72a24f92428aaadf2540851ffdf4
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7f88ed606864aacb01b18f32f135610
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 830, "y": 425}, {"buttons": [], "duration_m; visual=unclear; refs: 45e24bbc314e4a8ca556c4d2bbde04c7
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 829, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: 26e53d840196499dba69c211ea61677f
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 829, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: 94da25b066654a23b9c5ff7cc00e53a4
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 108.0s; refs: 8b74dfec9c7d4d31b20ce1fbf79f53be, 901c4826cb4f4077ba5735a7cf33bd5e, f6f83d769d654ee4a1f8147fb3ef45dd
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: f68f4bc6db4c44689cab36ffa81ba55d
- **108.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [829, 424], "release_at_end": false, "start_f; refs: e068d953fabe4a54acb861684a8bd792
- **109.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 79f22bfcc48f4c7095b840c11fbdae79
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 828, "y": 424}, {"buttons": [], "durat; visual=unclear; refs: d74b83d96b5d4f239d7d21594877101f
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0efdb470d99c43848529b48f6a32a387
- **110.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3f447e20b0434d6bb6564e5b20e30a79
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 825, "y": 424}, {"buttons": [], "durat; visual=unclear; refs: 2978b0d5e66e4e648db016c101388772
- **110.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 865068fa75514f79b59814aceed922f2
- **111.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 080092c94fab4bc7b13d841cfdbae817
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 824, "y": 424}, {"buttons": [], "durat; visual=unclear; refs: 965001cb30964e789c7e5eeccb98d7f9
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f87154b84cc4c8f9ba8f6d34604fd6d
- **111.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 575f9ac9e21b47bb86b15709b967c8e5
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 824, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: d2df68b9ad46421a912abfd89feeefe4
- **112.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd30ea56e2304c9f9b02b71a42faff0b
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 824, "y": 424}, {"buttons": [], "durat; visual=unclear; refs: 57a49f9bfe5341af8083e85d7913d228
- **112.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dcb99d4e6da6486386b792cd264ca212
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 824, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: 88c3d7f1e5bf4122980901cd0137e63b
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb0602e7a40349258a4b558a6659af46
- **113.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2884ea8a48bd44bb9e9b0cfd3ce71147
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 824, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: a8ecc3b7ff914bde8b3372190e67392b
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9cc9d28d46824587a246dab4e301bb24
- **114.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: be0b3626fa17489e8c82bc6c10c1ec89
- **114.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 821, "y": 421}, {"buttons": [], "duration_m; visual=unclear; refs: a95ccc1612bb4ca98102fc60631aee70
- **114.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a0b8d88ab2b46ebab88cd60b48f7d6f
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 821, "y": 421}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 114.6s; refs: 663cab2d0c4e4e9e98f3409d4819170d, 1169158e41ae42d5a7ef507d5ab21091
- **115.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2d8ab1e865a245d3ab9507bd820bb443
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 821, "y": 420}, {"buttons": [], "duration_m; visual=unclear; refs: 67221b85e0574ef683081bbeeffd1223
- **115.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de81f3565b434987b636ce2ba547c960
- **116.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6dd056e0521d405ebb001450fe1a7be3
- **116.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 821, "y": 413}, {"buttons": [], "durat; visual=unclear; refs: 780d85ac817b492694d689d6701f0607
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f02dfe5c8a374bb6a61bf23969d493b9
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 821, "y": 413}, {"buttons": [], "durat; visual=unclear; refs: 92bbae4aeb0a4f63863a08db620724ba
- **116.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 820, "y": 413}, {"buttons": [], "duration_m; visual=unclear; refs: 4590223739ba4690bede991561f5fd4c
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 820, "y": 413}, {"buttons": [], "duration_m; visual=unclear; refs: ce6d9c5f08cc4056adff12588ae67a9a
- **118.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a6677c5e9a4c4e2faed1454a812d874e
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79fc3de2e2014f9db9981dc4a0dea0f8
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f39e09479994b1390cfccde49208092
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: a529af5a53704d87a89e5651b7fbae0f
- **119.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12570b30360e48109679f1881d4925ad
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd9451103c324884ab0b23253c164fde
- **119.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a65cfea530641e7bb242280c0ab1c55
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9504cb288d0461d83711b91c84577e7
- **120.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 847, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54e9eebda2e84ae293c6a7c1200c26fb
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6664b2b0c25448f4a391de369c8d2839
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: d58b9f2878ef41ef94d02d059029d0d7
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49eacbece73449a9ab2a8363494371d0
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0edd3ef668b4a1dbd64f25aa0b72892
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: fed4f4bd8aa14dd19cbeafd24f569307
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 471}, {"buttons": ["left"], "duratio; visual=unclear; refs: f10e1689182b465f99821a0b48d546f3
- **123.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [828, 471], "release_at_end": false, "star; refs: 560de385420f4e10bac30a9b8362ff00
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36b69b56442b4a678746f4edad2f47c2
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08fa5d0cbd9e43d1928178baa289c056
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b2127adea9c45e29f4a0706a9f48a5f
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6fc9d066df34eaf9a0a121546fb96b7
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb516bf61a56402d8c5ed0be6a93de97
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 800a5aac7a4f44b2b49d0367c6a45900
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2516; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 833, "y": 486}, {"buttons": ["left"], "d; visual=unclear; refs: 7ab83145b26d49ca855018e8351e79d2
- **126.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [833, 486], "release_at_end": false, "star; refs: 2bb04f3d34564a30bfd603e8e2755624
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a4ec46c1e6b42a98ba0df1f0acdd955
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d9af999caea47abb6f65efa072b1ac7
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2540; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 837, "y": 464}, {"buttons": ["left"], "d; visual=unclear; refs: 3e3868d2bb1f416ba5a3f6f1f3851179
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: b44ccb6d892449e6a73af83702e53c5f
- **128.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17e20d3041614885b07da80832d3b723
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: d5c11fe2bdb345d5bd6c64f0734ab376
- **128.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [794, 440], "release_at_end": false, "star; refs: d5c44ca286c6450caaad56b2e1e54638
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2576; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 827, "y": 475}, {"buttons": ["left"], "d; visual=unclear; refs: f5751e3892794b279e0cf3b8a0c5f925
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9566e090a74f4bf7bea8fb31fad54cfb
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd01dac4db7d4b2bb0982267e78bd485
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4abdadbab9a2489589634f904689ea65
- **130.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [825, 459], "release_at_end": false, "star; refs: 85b5af1f65d5460e984d096d459b753f
- **130.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2612; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 825, "y": 459}, {"buttons": [], "duratio; visual=unclear; refs: 7094a3cd24594fc7b4b73c84b4491e72
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c75182f7aa84c77ba6213543b80ea18
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: a98268e33da843c09a457484bc8595b5
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3b85082e8cc4133bc005374e984d43f
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 520938b2cf304325aeb4d3860c89eaa8
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 728862d16d3b485fae7cd387c4574833
- **133.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 339ede1df67345ab8a9daccea96716e3
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6544b4d47c47403394ed3589b13f26a0
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53b0b48838274a96a96b09918ccf741e
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: f733a6590a5f416db31ed08001a4b74e
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3899224a24bb407e982a0e4b92bf02b1
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 289ff77de3ef4931822b397c90971194
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7a1242b6de64005a62ef35a13bbe40b
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea0b8bc3d0964f2ab9a29b3c2afa7331
- **136.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5893f0bb28f849bfbeaa57e39e31fcb5
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 796a927f7e8a41f19fadc0d614b33a31
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: d599d2b6d871463c8f36e679ba38f53f
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e5c42e9ac7b4f79af9b53245b40d974
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 719a9fa376464eaa88f669c41ba82bba
- **138.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76d71ee921e145ec8c137801de9f5839
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e7c344b15064fefac29c95ad1f4acd9
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3971d4c57ee4a8c8154a2f3ff42a1d4
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0864477211c0478889859c09875a0dc2
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 592bc31815194100a4448e070db7b314
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f507d82790546e3aca3442c51cfc2d0
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f026493a5d24058ae0f8836a560ddbe
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad2240e5740c45169f97f7c7556160a1
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd0afb27df144c7385ebc55032892f96
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 857, "y": 512}, {"buttons": ["left"], "d; visual=unclear; refs: 798f5950c7a64d2782b840457323b44d
- **142.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [857, 512], "release_at_end": false, "star; refs: 9c240441e9c243c698449ba0115228f9
- **143.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16392cfa6ef84c37a6dc3fa68d3ee5b7
- **143.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: f13c1b7df3e245bc9323b47eb8fb4106
- **144.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: b40124143dec400790d3dd9db345aa2a
- **144.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d9884ca8da242a2ac45ac47f220ac55
- **144.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [864, 590], "release_at_end": false, "star; refs: f59b2d0ee24c43799f6e4ac5aa56a04d
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2896; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 864, "y": 590}, {"buttons": [], "duratio; visual=unclear; refs: 4b4d81b27f1c455bb7b8fa7612b7f338
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61b98cf60a8545a4b9dbd05d665834ad
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 883, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: be7e5572b7354f6fa369b282c6b72241
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 918, "y": 563}, {"buttons": [], "duration_m; visual=unclear; refs: 225c95faf4864f61abd1787a875d494b
- **147.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [918, 563], "release_at_end": false, "start_f; refs: 572380718aa74e1da980f291933dd585
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 919, "y": 563}, {"buttons": [], "duration_m; visual=unclear; refs: c7e3911732534fd18de3ca847d22f352
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9965ef6260984930ada625f0b08963d8
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 978, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 564c50b6614344ae91c5da857949319c
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 982, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47a25810f573483db1ea6de63720b1b5
- **148.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [999, 537], "release_at_end": false, "start_f; refs: d387ba09c915457c8ea388c9f8c28d2b
- **149.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7e3d9581e5fa4b68acd327580f25695f
- **149.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 981, "y": 555}, {"buttons": [], "duration_m; visual=unclear; refs: 2075a8ff7e77438ab46d7c835b48bd8b
- **149.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c491282d81e49e890a99d11c1a528b6
- **149.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a9570ec0c0641db9fd44657e3858966
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 977, "y": 549}, {"buttons": [], "duration_m; visual=unclear; refs: a8dbbf330fcd47ad815463c04101368e
- **150.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d758ca13a5c94d35931d5fde897f6385
- **150.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99f0a465ceb34d2cbf650c38d9949386
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 971, "y": 546}, {"buttons": [], "duration_m; visual=unclear; refs: 4985d67d54604be6966673b60e7714e2
- **150.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfd9681dde6f423d87b31ae17b9d5ab8
- **151.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0ea56e072f7a4ade80d5b52ff4cb2d3d
- **151.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 970, "y": 539}, {"buttons": [], "duration_m; visual=unclear; refs: 6608848f22b948f0b9f6edac2a0e8f63
- **151.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f61c951a8b0d4e59978511e0e558f96c
- **151.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3af06b7a4ccd4155964d849f4e7d5877
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 981, "y": 538}, {"buttons": [], "durat; visual=unclear; refs: f0cfa3fa80a44fd498864dad8055271b
- **151.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c006abd60ac48de8244371932ce84b9
- **152.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 544a3195c234429194edbd40b1b12f1a
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 998, "y": 526}, {"buttons": [], "durat; visual=unclear; refs: 70533688795c4b2f9de987347e432ebd
- **152.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90e2e2ca86a54c508edf6a68f83ad161
- **152.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0e38c2d3cc49450b92d06a6063ae51ca
- **152.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 1008, "y": 516}, {"buttons": [], "dura; visual=unclear; refs: 7860c3f99dae4c91ad65b4647714022d
- **153.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b242979d92747d6b525b19a23b124b1
- **153.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1014, "y": 524}, {"buttons": [], "duration_; visual=unclear; refs: 947327b2b3664295bfd3896c4729e434
- **153.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 798621d939ff4ae19c21841337fe4fd1
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 1014, "y": 524}, {"buttons": [], "dura; visual=unclear; refs: 142f778704fd4b428cac6b4e7f1d0b3a
- **154.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 889cbaf508c04450bd56250738ef2f13
- **154.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2f6635f21fe14f1c9226b19382dc6b62
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1011, "y": 524}, {"buttons": [], "duration_; visual=unclear; refs: 913630952dad438d89232427c8fefd2b
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72c8fcd2002c4c0fafd1a4e80e623e1c
- **155.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9b22e75369744466b4485692eed5c572
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1010, "y": 524}, {"buttons": [], "duration_; visual=unclear; refs: d2537ce8d55e40e28c1091e6d61bf3e5
- **155.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b83e73e000d4745bbeed15cab4b28d0
- **155.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a1cfb6d85bdd406d96c85cc96ae905dd
- **155.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 1009, "y": 528}, {"buttons": [], "dura; visual=unclear; refs: e10096c4426743568425f0f1535abe07
- **155.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cb7ae0726af4a8c87ee6e60a02422e8
- **156.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d0357a09577248b0afe7d226c527bb23
- **156.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 1008, "y": 535}, {"buttons": [], "dura; visual=unclear; refs: 90a603c7e8334914b60b7566c4bde46d
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 361c0c75e01a447d94a66e38c960be84
- **156.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8bcc9f0c02fc4956b44b576ad700ddbc
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 1008, "y": 536}, {"buttons": [], "dura; visual=unclear; refs: 05deb05cd3e64c82b69503f6a1e65d74
- **157.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93c11c1439b44ad5af73cf2ad2b71342
- **157.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d1855976d7f8407a9ad52ee247da8be4
- **157.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1018, "y": 524}, {"buttons": [], "duration_; visual=unclear; refs: cde965e0567446cc8870dcc341e81ada
- **157.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1acace23b58c42d296714268a1e949ce
- **158.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e65b418c2426456b8e13e2232d3c96cd
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 1018, "y": 521}, {"buttons": [], "dura; visual=unclear; refs: 9548001510ff4cbc8155f949fbd0855a
- **158.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: affd06c246d04ed794f3541b4d55dba5
- **158.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0e5fbfd789c442cca0b88ed4b16dbed4
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1015, "y": 510}, {"buttons": [], "duration_; visual=unclear; refs: f3a3b188ed744735b36a02a1ba6ea923
- **158.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9812f29d02a84e9584964293c160a21f
- **159.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14a0cc03af5340a29f8f3d6e3d234058
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1011, "y": 503}, {"buttons": [], "duration_; visual=unclear; refs: 99ea332575a4425c989403250b608808
- **159.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71939208964f49338ec82d9c22c419b4
- **159.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 317aab44a14f4373907da17f97d7a2ef
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1005, "y": 503}, {"buttons": [], "duration_; visual=unclear; refs: fdb5e1b84db44bb2aec5d3e6a4f75698
- **160.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39eef12a3a224f5fa404e3a12fe67a1a
- **160.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d454c55f42af4ebf82e989f97b42db50
- **160.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 994, "y": 510}, {"buttons": [], "duration_m; visual=unclear; refs: c27be83450ff48109ceacef521d20e2a
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c65c4a963a87472eb2e4daf2dbe3dfdb
- **161.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 936e0a29d80849bfab5eee078021f43f
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 988, "y": 511}, {"buttons": [], "duration_m; visual=unclear; refs: 2384df16ae924bed842589e31112dd2e
- **161.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26b199d66b554d428f020950f2740ec5
- **161.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dcc00d19b81945bda175fd3ff724f696
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 980, "y": 511}, {"buttons": [], "durat; visual=unclear; refs: 07b781fdfa2346659f8e6642cdbd5169
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed0faa0233c44fc096f7fe2670350bed
- **162.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 975f28900c604040858fbbc764ad135e
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 966, "y": 515}, {"buttons": [], "duration_m; visual=unclear; refs: 1b6ef661a4b449dca47db022a9455b2f
- **162.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32215c039ead45dc888dfc42c6060e19
- **162.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1197d38f4c2d48df8af03a6d054c10e4
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3256; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": ["right"; visual=unclear; refs: 3a5fbd643fc6495ba90eb47e43143f07
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3c4071792304bc6963de50e748bf8f4
- **163.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbd7d62518534d37b2a9a02465bb2bd9
- **163.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3268; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 967, "y": 518}, {"buttons": ["l; visual=unclear; refs: 4827f9562ab5462386bcaf408024de37
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ac23c9e251b47a3ad8e2968766f3d62
- **164.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 20f23af88dc0450f96dc2fad311f4246
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3280; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 967, "y": 518}, {"buttons": ["right"], ; visual=unclear; refs: 5ee43eddc6d44638b394b6aac483cb25
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f71adebcdd47455582f9f92b0e926988
- **164.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8703111e78c54ad2b7e22a4b8c6cd33f
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3292; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 967, "y": 518}, {"buttons": ["right"], ; visual=unclear; refs: 6f1a195ffa6447a985e3215a63147af0
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9298ca811cb48d1a844807a6bcb65fc
- **165.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eef83a530d354a7b8882c3d215830f64
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: 14a9418e4b144a5fb490b25ed7769d13
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 882fc271c9b84957a844db4d8781563c
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: 5c1ad7aefc434582800e69cce08922c0
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 6c387b6b54b14aca85ae84a571e75834
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: 663b79403ee0467fb10160a55ea247ca
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: 2b984a0514bf4e39a1b9714e086ad5c6
- **167.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: a3878a91771b490f8b1be9ba963984bd
- **167.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6e2761b5633f40228f10b7ef98cbedd2
- **167.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 168.4s; refs: cb6c4e76c55c4766b9f9fae6d7a21a9c, 364175c78cfb4784938d34ae381bc74d
- **168.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94a3d549c6e44abf9117a7956ab79be9
- **168.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cf5450db14054204954ec2fa14955ccd
- **168.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c2b6fe5e21e478a8c99807a935741be
- **168.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: 2c74ae31f6c44f28bf1e450dd60e5627
- **169.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 169.8s; refs: 93f6625135fc4cf1b942c45e70ddbe36, 7c41e73421fb4b06b3ada63123b00c96, 5fb04f01ac0e4c5c9141663aedbe9d3a
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 2afc8a9e81c64dbc826e7ed526210bb4
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 5d0d77c6e5d54efa816c8e2f42531443
- **171.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 689aa7d98b74450d8e66f599e1a3286a
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 73bb17f8513c4dfd8f3153f9b944a9b6
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d6fccaa63eb445f85d02fd05402bedb
- **172.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84c8bdd3dfb44150b4b3ea2c88fa3a6c
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: eff5601a0fbf4285b4d4384308b3a7f3
- **172.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 200bda1589d14b50afdd52e56677d79b
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 172.6s; refs: c489bf1f8b3942f18c5ca04e9e012def, da48637dc15a4cd6a4a58fe590cefb5f
- **173.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2fa148715fc840baae044506f26d854b
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 380febe455aa402d83693d675567fdd3
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3c356c7be524791bf1ea68811e3f9d9
- **174.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2ebe0524adec4f2cb72e419b6e889314
- **174.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; repeated 3 times through 175.2s; refs: 6361493c9cec44278bfbf1736f65962c, 0351b614439245f2b831d9ee1d4a66ee, dafcb3373e71461c9048ab2e150862b1
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26c332ac8c094d2d8c238c55c8e62cab
- **174.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ba2ae9267bb84fa288a39a5492947c1e
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecfa8ecc1c854124a6b135edf495edba
- **175.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5791d596055149aab5cb89a2e233046d
- **175.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7aa92e02b94a4c4a85748b6fda22e5f2
- **175.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4479f1ff9ec5456bbbc30733925d1b6d
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: f212c57a4bf446fba0cd5dab9991246a
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdf72cf2560a4945b4be04487986626e
- **176.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 759228ab83d04153a4939c2b4c4826f0
- **176.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 967, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: fc589e007d4c46068ab8c1ed56d94f5e
- **176.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d7c52c1009c4f98ab6f4d6e053f199e
- **177.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0b5ef25a83504aee9e802462c7ffbb94
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; repeated 3 times through 178.2s; refs: 8c904b1b71424ed7a25aebb9280dff3e, ff12b2ebdb0d4097b5e2c02a6b460cbd, 52cd6a3cbf44467eb4282c23d4a9dc0d
- **177.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c9ebe04e86b4f9d921efa54f9c630db
- **177.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fe441677fcdc4b119c92dc99b1c46480
- **177.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a507cbdcb94d4d0fa885a7f35f3b65d6
- **178.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9d794d8b8ed64c079bbcdf90935a6ba9
- **178.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf855171f2ea41f4bf55ea6877d920af
- **179.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: feff8c2805d14ffab3336a0e5990a084
- **179.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 967, "y": 518}, {"buttons": [], "durat; visual=unclear; refs: f75c2a16851147499741207a0459e79f
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18adef3061e24f0ba74612baa11c3bc7
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 967, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 808285360b4c4340b2d04b4469b07696
- **181.46s | G4** Inputs released during interruption; refs: 11f0d3ef9e0a4651b06aed53f7bf22fe

### blarglike — lumine2_four_games_180_seed67_gameprompts_01_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 59 times through 23.8s; refs: 70008afd797649dbb2a3d0f5c1ef6c18, 9ff4ff2791134c8ea9e339fadb5b4575, 63714a58acab4176a03de8ae764c4fde, +56 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e6f4c71c45844d15bbe8adf187120f7d
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 559b2ead7d174cfaa1d82cb34bcb755b
- **25.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 978b746f36554c4f8cbb7e6cb4bcc737
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 32.6s; refs: 331bed3f24e241e9bc3635129479d1b2, f4762d71b6de4175827faee8a81db485, 954984db44694e5983a1a4d0b21bd684, +15 trace refs
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 8f5e42043c0e460a960467cd71d89090
- **34.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 15effd915c2c45349b464ce0d4994765
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 58 times through 56.8s; refs: 54ba6d5315ab4d23b2bb613bdd08b478, e0313f16dbdb481c8d5247a9dc73ba65, c751de4175324652a21282f3993e5520, +55 trace refs
- **58.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 514}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08ad1e5148a3424fab2882adaf00a703
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 552}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff6598920aa14bc5bf5ad529e1db5e11
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 306911683a4e46b3b92bb5ff02f8746a
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 59.8s; refs: fc797e9103a84fa0aaeef30fadb27b2c, 11bf8454715a41c0aec3d4d112176186
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 801, "y": 545}, {"buttons": [], "duration_m; visual=unclear; refs: e79fab6609ca4d19af405dc49b221aa8
- **61.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [801, 545], "release_at_end": false, "start_f; refs: fce6dd17f86849a8926c0fa9c288c9a1
- **61.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 63.4s; refs: 954b3e6e4e94431f88058c15ba92452b, 63135b5824d54abf8ed442c41a9d4f39, 93d221f7a7be4a0e9f4b97acb54771d3, +3 trace refs
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 801, "y": 545}, {"buttons": [], "durati; visual=unclear; refs: d8cb635a8ba74fca94573b3e4e9fe852
- **64.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [801, 545], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9f26d622a2924b6bae87acfcef93a506
- **64.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6999c8403cdb4f9594033861f3c0ac92
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f93891aec71454195fa3500c391a567
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1451fa53df9742a99cb0f4440ebf229c
- **66.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3f8966539a544bba58999ed991393c9
- **66.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: f180882812b14abba0e2b8269e11afa7
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 835, "y": 586}, {"buttons": [], "durati; visual=unclear; refs: 98232cdb1be64653b811b58581a0d7f9
- **67.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [835, 586], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e015e5b8d9d148549394be254d8ceabe
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76222b041e124931bd1c6566e34b9636
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: d40556ecc9d4408d89bb82fee3d88629
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1838fe5a7e24855a8d532205f4005d3
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc6f76e6b9584c259ac88ff9b16abbec
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20a11484635f48a4bb4d283ba02928b6
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1a2e2e816d34ab0a7623e2b9cf90129
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 70.6s; refs: 77a957b273a84ff3b03f9ba2f0368813, 436a8517c67b459c8d91b1a421a0fc3b
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad0f5dd7ff634103b7e48e2a4c800c88
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: 654f41f95e98407c9066b023066eb1ad
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: b12c4eba6736499e9092bf958d8d557d
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79729c65f73746cabc8dd1598a9f639a
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbe5c963c739434f8a41051921b78c28
- **73.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [808, 579], "release_at_end": false, "star; refs: 90b867cdee574e939b67a9aef1f6d8e2
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1464; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 808, "y": 579}, {"buttons": ["left"], "d; visual=unclear; refs: e9f0ecbe771a47ea9513b409ef8b383c
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f57af6c039b487f9fbed794b4b0eb35
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aecd3f9505b4c8fbbc68adeafbf7e8b
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 838, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: de8d07b56e11425a8d0d1331adb497de
- **75.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [838, 540], "release_at_end": false, "star; refs: 2edcc65b709b49bf8772936b00e38ef3
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 77.2s; refs: dd65ff5f3a244e41b716e62d38820a5c, 87f3de26960544aabbc0f0b35bd23619, e7d7a950b65748f5bc28e4e058261806, +3 trace refs
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f95e71d60584bb3a23ad5dfeaf34b01
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 511}, {"buttons": ["left"], "duratio; visual=unclear; refs: 77e432b0297b4b69bcdd54f552e93e40
- **79.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [864, 511], "release_at_end": false, "star; refs: 984c9a2aeb904cf6a7d5a4413967eefa
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 81.0s; refs: 1da227bed2cd407b85fab93988a5feb0, 74e9ddd8041649a7b675977733912f5a, b68c1f510f2340f8825fdcf9e4d5a855, +2 trace refs
- **81.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a0d3e21a8de43c08031a26361a3ff69
- **82.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 514}, {"buttons": [], "duration_ms":; visual=unclear; refs: b62da06367c942329f3895e2a5446c25
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 514}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25fe251f2b934abf96f4cfe0454e5361
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: 376dd8cb03b84bbfbdd336dd79d6d7e5
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 84.2s; refs: 3e01613c0fe34cad92d46ef5406197f9, 21e462920ae44e49827a4e3c1c081156, 1bfef8647519426a8c1905e60927494f
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 974ef2b5291c407eb5975021f5660b27
- **85.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: b97ac95064fe48ddb63db63a1396f283
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8660ce9b282b4ac0ad45092659eaecab
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07600dab53b54d30aef84c39187a44f0
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 87.2s; refs: ee68a28c1238441995c40b3ce9211da1, 452503e2041d4ea19a0eba2cc6ddb36f, a5024ff144d540d8894055a5b4e313ff
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78574d897c6d4d058b39da1c787f46a5
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd224bb34cca40c3b093f0d663e45e51
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 379}, {"buttons": [], "duration_ms":; visual=unclear; refs: df1bd75750354fc6a135d441bd0177c8
- **89.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0406900ea7d54f5682ab929a2f05c352
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82758e2174fd43b592a034b7f51e9937
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c9de65a761743a0aaa102282da5f5e5
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4454585f0814404988c598b6afbc9680
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ca7dce4c4e94e248746605a5053075c
- **92.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 804e5f520788479d97d8abdca2278bf3
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1923446b86bd4d8ba8c097f2e839288d
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 377}, {"buttons": [], "duration_ms":; visual=unclear; refs: 687da7eff4ac49e9a0e4252fb699f506
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13116a582a66455d953f2e490412619d
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 113012969f2941cb83ff037282195589
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 307}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70f7d61b976a4a0da07efb6fdbd3ec9a
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 307}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 96.0s; refs: f7940bd31f634935a0d9f0e90b034412, 224dba6d14904597bd684f61d5f0f4a1, 2dc63160b64a426abcc72296797e123b, +1 trace refs
- **96.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ab2067cd1df476db7c9149b31a5732b
- **96.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a6fb4cdd6d544698ffb561fd303aadc
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 83ffd0b062d44566a186376c6bac0178
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 369}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98f8f49f3cf04ceeb4a2b2947821f26d
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa1f70a6ec3d4a72b8186ac40c52b01d
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: d85050fe3e604f4a99bb55442443464c
- **99.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6807951039947c0bc34cbdb835b6701
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: b922f52fd1d74ef79a17c2bfa9fd9d11
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71eb4658669440dcb9c09bb6ea934d7b
- **100.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [682, 378], "release_at_end": false, "star; refs: 28c3ae8448a240999515e1d93b60eda0
- **100.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ab07e1361ba646df9cffa378cffe8b12
- **100.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2012; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 674, "y": 378}, {"buttons": ["left"], "d; visual=unclear; refs: a8041fcb8fd446c9a21be5968f8ce4e2
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11de626c385a483c85dbc3082ea66764
- **101.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b07afc2028fb456bae80868ac8c46d66
- **101.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2024; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 656, "y": 378}, {"buttons": ["left"], "d; visual=unclear; refs: eafa69ff3da048a5bb20c5b6063f12df
- **101.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c9b8d6ca5504ba2afcd8d80ef67f483
- **101.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee7b05e57a214775a5dcf2b299728410
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2036; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 656, "y": 378}, {"buttons": ["left"], "d; visual=unclear; refs: b3c3eb13eec74a039a7880a78b24d6dd
- **102.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bb9fe7236304526b8cbbc9d5125e3a8
- **102.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c67339f9ccc84eb7a548243c47e7aa9b
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2048; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 684, "y": 375}, {"buttons": ["left"], "d; visual=unclear; refs: b5237e5d8e7140aa81afb2af4126d901
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cb8a5fb45e9440f90d795d8b302a51d
- **103.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3d97a30732974441b52d524ccc4893fc
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2060; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 712, "y": 368}, {"buttons": ["left"], "d; visual=unclear; refs: b95fa0f587d3409fa20d2f12c8f22165
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97878f86006e4b8797639684f1fcc2b6
- **103.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 985ba1d92d0b453f97dc5d2a501f90a4
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2072; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 724, "y": 364}, {"buttons": ["left"], "d; visual=unclear; refs: c2e23f0b93844cb78ff7d545b83274e2
- **103.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a20a8b7c4b44bea85f22042696efde1
- **104.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d28f028a16694b2c93d98f4d4846a2a6
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2084; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 731, "y": 363}, {"buttons": ["left"], "d; visual=unclear; refs: 358023b5da7c4fec9d07b523dc1a7113
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 639c548284eb45a69cf5cd8cfe245a08
- **104.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 105.6s; refs: 06d85a0596924459b83e1fccac05e389, f17daebdf0944dc09550426940baea08, 6eb0991456cb4a50a0009e4c68779ab2, +1 trace refs
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 614, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65bb55b11f3f44248d777b5db16f9c48
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 628, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41d04781a24148069bdee60ef0919322
- **107.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13cd456798b44e75a7806f66b12ccf1e
- **108.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: c03180fffb1245a9b3151bde12cfcf87
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; refs: bdc65259853546619bf5836752ac4267
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55eef849a18f463589023629fcd245ec
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: ccec3bb8f7fe424180453cbab41a6c25
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d45955eee5b40aaae8d4f589f67c409
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8dc5ba9458094cf2bcd6130ad5c14ec4
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: ebf1d26a68ed483a8ad96d6022892068
- **110.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28e9345bdade4c2392aa2e484423b579
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 111.6s; refs: 6e4d150ff1634e80870042172eb0c5d3, d36099da2f224c97a663bf1ea63de4d7
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: a65146166bfb47f185c585a11d785954
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c45bdeb93514f23be3b1765525a83ab
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0139332b363b463bbe5909dcb29e827c
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00110303a79e4bcd920c765c31545132
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 115.2s; refs: e17bf4a5255344d99951fe5b4794f475, 3457361a06c64dbb8e6692b79f08d195, 8b9302aa1bd94f3a8ef083b33f8dc5f0, +2 trace refs
- **115.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b04ddb218dc430f8bcfb1a134c7040f
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9553f799a48b4e16aa76ab3c2568d516
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r"], "x": 799, "y": 312}, {"buttons": [], "duration_m; visual=unclear; refs: db2e3b99c9224d57a71684e8e9e2e7e4
- **117.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["r"], "mouse_endpoint": [799, 312], "release_at_end": false, "start_f; refs: abca597154084470982eafa2a3cc0018
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b29b00fc4174e77a45a3b0d63572c27
- **118.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bbb8bf3aa4b4d41b276a0b4ee25b061
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 299}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9215b9fdab3c4ab3867c2051fbe3a705
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82c09fc8851c479ab009d34ea0ac74cf
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9a5c65440bd468987571fa247877684
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e39d0d8d78c4404b864cc973d0e03c9
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0685146b60644279b053106c8e6338c7
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 474b753a5f52459799ff54732c084e59
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad1928cda1a64b4a9b92420f2575df9f
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 126.8s; refs: d8de384ae13b4c1fb47303c93608b462, 93a760dd2fb142d3b1f82a88d36c5d56, 5b3f7724588645c9a54e73936d8b3d97, +10 trace refs
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07451080adbd41bea217c8407bdbcfaf
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c17958383e746ba80278f9d1d4d12de
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d33e6e62b264c01876e1b7c47812ecc
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0be26dae41b74965a9bf522f7b0330e7
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: eff0e10e6aee4e1b8cd85e6afc0a238e
- **129.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [808, 336], "release_at_end": false, "star; refs: 5c0a75482af64a7ab325e9e5031cdf61
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0bb94a3d838643b68a649d59f3ccf960
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 314}, {"buttons": [], "duration_ms":; visual=unclear; refs: be09fbe538f44253a797555e3c8f858e
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 275}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4059aadcc4fe450dac2517b4373ea4f0
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 913ca1242ff74d319db4f10b4258f9d3
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24ccb5f5b75d4b7086573123535dd70e
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b1edef01e1a4be29304d9d33c53b211
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21529d8481514e7c9593d7c79de640ee
- **133.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c48a2a7692040e39f115517af58071a
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa9fd1cadb0d4db7b14658d3dd2c9c58
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0df9ad276c94b5187d0422eb328328f
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9b3342b6ad543beab3ac0a83d2b75eb
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ab57986275f48da8f6927bae040cf63
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9ad7ae8a5514e539242bd2ba4877284
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a1a76edda0b4b5195e1ade50fca26da
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; repeated 20 times through 144.4s; refs: 74303d1d02144ac08b81cdc9e44b4469, defb59812ddc4f02a55145531c846ee4, 63345a54c3054584baba7c6a16ae22c8, +17 trace refs
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: d58674567aa446ebab1f10ade137b3eb
- **145.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [827, 336], "release_at_end": false, "sta; refs: dc869e054fc94faf911976680e5089d4
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2900; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 827, "y": 336}, {"buttons": ["right"], ; visual=unclear; refs: 7259db6120a342a8bfa88af88eb93afa
- **145.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 147.4s; refs: 77bdfaa173f84b97b33f45d994c35033, 1bf1209ed9034ee2afe6d36a69674279, 9a58e257538945e5a5e314bbadb8566b, +3 trace refs
- **147.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f045e6bd9eb476397fe42b958d641df
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3480a25ace0f4b4da6bd09244284e743
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 149.4s; refs: bf8a0bd1ce5d45d3b25d573504bbfe0b, 3a34c5d38406434c91f796d62df738bf, c7407b82378c43f8adaab3ffe7e7254f
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: fae69a498e374c79a82c246e534f4c2e
- **150.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: c29c12d443ac4dc99ab70790a3ea55c1
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ad059fab1004079988c109ccf6dd793
- **151.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e664a3ffd5f472b9b1704c2f0fb6278
- **151.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: b16bbb4ccbd2480fa85ac2e4aeffe1eb
- **151.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfe07eab214c4576a395369f4f78694d
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62b81b8149ae4d6283a5ddc98a81dccf
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 307}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1f85f1364e74043b52ed9d635ec8eda
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98c4842129dd4c20afa11a57064b4b4d
- **153.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31d5a1180c9a45faaa79e990ef1dc4a5
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 309}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54919f45b8fc4a7c86e294f1c8be4f96
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 309}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 156.6s; refs: 5a9fbdfd42bb4935945adcc9ec74295f, 7e64278173de49fb847506f2f760c168, b338107434434953abb5c70a4c78b74d, +3 trace refs
- **157.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 873, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: 472db24c664949af940f8add4d76b907
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 873, "y": 288}, {"buttons": [], "duration_ms":; visual=unclear; refs: a08778ad3d39431db55b8493c4ebb74e
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e787ea5f6164ee29a8e9358099dad03
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: e48d410ec47c4121ab5cc9c9cba9f7dc
- **158.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [877, 282], "release_at_end": false, "sta; refs: 86cb5b5b1591483c83c14be274a801b5
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3176; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 877, "y": 282}, {"buttons": ["right"], ; visual=unclear; refs: 53a15b4da9d34aa5bb20a16c85596622
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd04da8ccbf446fda67eb57e25e74167
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4db78bf836d04de49c082271e79c9ca4
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9330e6bc4eeb4ad381f574b02ed7e7a8
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3216; action={"params": {"dy": -8, "x": 872, "y": 247}, "tool": "scroll"}; visual=unclear; refs: 83b7e0f8e17941dcba4dc081574cfb68
- **161.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [872, 247], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 46ab383c057c4a0cad8d14b8f6ba96a1
- **161.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 686612532ffc4c9ba030e5156aa849b9
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 872, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45f1e48b4df648cea6bbe4727d56c707
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3492185904f947bf91d7baf1e6cdb78f
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3228; action={"params": {"dy": 4, "x": 867, "y": 247}, "tool": "scroll"}; visual=unclear; refs: acbd034d6fff4202b946fd66340b8877
- **161.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 91b814e836d94633ac36f72e06b5f10c
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3236; action={"params": {"dy": 3, "x": 867, "y": 247}, "tool": "scroll"}; visual=unclear; refs: 210a1dd6f1be4984b4d31113a3b2559a
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 168.2s; refs: 6a9b674db5694eb08826cb33203032b0, ca9c8d2f19734deea0ca4437678c5cb7, 399f09f3533f49e98579acdae7e73f5d, +13 trace refs
- **162.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0ff772a8bfe047319b1fe4ce0ff62b51
- **169.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3388; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": ["left"], "d; visual=unclear; refs: 404d8af96c3341af968fc374d2b3d9a8
- **169.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [867, 247], "release_at_end": false, "star; refs: 13f4d70bc92143d28c00bac112eb23f1
- **169.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba98756ab31c416db8f53e80552244a6
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3404; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 170.6s; refs: f448b197adfe4bd28e49bf0b9753c379, 0be035d2a6dd403381152102086f73d7
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": ["left"], "d; visual=unclear; refs: 2fae6f524c944fcfa71b193a3295d502
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f5293747a4845cab25defaee359f697
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d81a78e2c9641a38c6a8ed154aba232
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3444; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": ["right"], ; visual=unclear; refs: 27708021df0442838f79093c195ce526
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3452; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": ["right"], ; visual=unclear; refs: 9f9e8d00d7cb4b32ba303442ae4130b9
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 179.8s; refs: c459a02b7c3e4e72bc9e061df296a54f, 3d504913fa4944f1bbb3558ab4606724, 8e5d644ea09c43b5a196d5ea95ab772c, +15 trace refs
- **241.20s | G4** Inputs released during interruption; refs: 4e7d0a262bd9485d852a544e38fd9eea

### cavebots — lumine2_four_games_180_seed67_gameprompts_01_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 307}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c07bfb6cb2646bf9065046191b02b70
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce952ac84ee744079e1e0b4760700a35
- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5478e1c83cf94cfdb0544d030c6556e4
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2f295175a4c4ff8a06d1238aa2b8a1a
- **1.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11df2b9c707045c8a2197f0816e47243
- **2.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: d418cb492e0848aa9ddb2f749dd5f6f8
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: 635dd598d5054b83b2d97ba5f0fc2fed
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2615194ff4e44be49aadd753cbb83722
- **3.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b66e05a583c4a93b14ef9db0aaa36da
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98b191030330477d81c0ac9a2e6360f0
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e5f14b76471431dbdace1aa0908fc06
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5452121ae1a41d590aaa95b52b6c6f8
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 193788c07a554a458f0b389fbc606a7c
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37b5d30c426a4a35a734c2d14480af36
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fdf7c5bf53148e88e8b3b7451f5e065
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e252e2ebe5242f8871eb3e48964bcf9
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 616b4ad279b443efb019226b734017f5
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cf5ffd62b8e4071a691d008ba57f45b
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: f97770a5f85f478ab309f797ce89ff3c
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: 751ff52ae3c741248495d2b82b099f8c
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 355}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43b2d6352069446aa4607712b8509143
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b25e900d1344751a75171c65d3bccab
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12e99a8f2f8b479ea44b17bf3a0aa779
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3da4c710a40a4e749078fb6c04ac9359
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a86366231d8418fa65e24bbd8954a30
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 14.0s; refs: 88ba3e361bf74cd78a422f316a3197af, fe8dc88e2bda46be8d794faaf83d7539, bbaa061cddca4e3a9a1812207c5c025e, +1 trace refs
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed1d002bb1ff4a7cb2d1e558714b79d0
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b4078ec993142c1bf71a603b3d93351
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24b3038d26124c49bbfb7a1934d8e147
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 134 times through 72.0s; refs: db3c31d782a6462d86441364de547395, 39b13e8be4dd4c3ea2075da5e4e5ea46, 510791b99e0f45fc9ccc36625307b3ac, +131 trace refs
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfb3c622528346c9ab64733d7d924f10
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84eab09935c44d4b98e1412c9ea38748
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 30 times through 85.4s; refs: 5f3c3fca3ccf498982c99825b61068fa, fd47831eb9724ff3b9f27824d26f6f5a, 123102d9ac1f4d0681752135bab14e22, +27 trace refs
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: 595326fa07e9416aacea50f1d9c3d48a
- **86.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1979f31fb7a242f3990fa5fb63d22c02
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 494ebf3b92554158aad482ee0bf20158
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a9a0a2fa9f5494983141ab444acc8a7
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92f53a095b18459db3ba07608afaf803
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1467307187824587b132d38eb131ca27
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 89.8s; refs: 4a710c763e404e66801baac009fd6235, 16ed424b797e49f5ba4978888e9a0059, bdf1a23386b5470aabe738bbcee3405b, +1 trace refs
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 669cc74de3804299b5919f037de6411f
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 95.2s; refs: d610d79e89ee4b10bf8bd2ac4902923b, 9d0cd9172dfc41398e0145e820345e50, 1334e3be627b4cfb804ee107e0f6bb04, +9 trace refs
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4200e700a976411c9af2e25d7d031736
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e02cad3c2db4041be6a57898c06a2b5
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: d371a5621d5c4e2fbf5f32f0648cd2f3
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: a955db28a760407b9bb0b13914317693
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35e15a5ed81c43cf91dd9600145d0700
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2439c44e823e4f84846d8b8233d5e969
- **99.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ae0d299ab074470a259c0be026b10ab
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bc7c04e224c4d86984c2ac8a11f88e0
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a525696a21647aeb25ddfd75a8b868b
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: fafa0eec11d94339a444400fe63a5b76
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: da2a0200b88c4c27be716ba44c3064b3
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: f70752781d584576b7594000ebea9c28
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d3bf8d807774570b95dfa49905be7f7
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 076b8828d0f5473f9e40ad689f67384f
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c676054195b45079b82d87dd6dacd15
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: f711ec2f0cb842a2be6aba3cbd01e56d
- **104.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e023770510b4721a8493534e8dbd4b3
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 396483b7cd8b4a0eaaf8c41d5d4e075f
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbc1beac83b947b6aa469e92df217354
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fb462483e4c40c69db75c7832eb3243
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: f210a9dbe1bf4ea8ae254958785ae467
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 107.4s; refs: 427b0cc3b0b14d46b3047cae0505d6a7, 8c455ad881304b7d8d8c571ff053185c, e6972a89de454ead82db0d871170a9f4
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46f147a6eaab46cab8704084b82cde10
- **108.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2778bb5e7f564d84bc61080d28c925a3
- **109.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: fffb6d4cab3c480fa76893b0e4a1cde9
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4783aa07890f4888922b181aaef2d57b
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: 103e248288eb42b4ba7b0a19cb9edb12
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8e6da29bd35a42919f0a5bf899423409
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 610d1ba665884654a4bffd6b38667e32
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 111.4s; refs: ad309bcbd5a3499a8477357ac51a83f4, dccced3f7ddd4388bd4d2185d332648d
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: d41a30e291134accbb6712d81f41133d
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: fecec405ee334328b4b78fb746dce0c9
- **113.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 75d2faa62c754632b501a541e9f96a32
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: eacaf058682d4b3bbb0179d271266d31
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 377}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ce76da13f7745019336ac6df9ccb1a1
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11b67f488b8d441d84d2512849c7905b
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cd6cdfd0ee243f397f72ebe2b8fda83
- **115.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2dc55da212241b69cf79a5992d2fb64
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: beed581c4d8941c3b9c5f1b9f8f9686b
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b7f79a843974605a7b9029e1c79abb7
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46adfbccdece436693f76c1ac478e5d1
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 348fb65790fe4dc09be6ffe5bfb70965
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 400}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17e87b4c2476442ea071ebf0f5fd43b2
- **119.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 400}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9229184cbeae4291884d04c4d5298501
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: 243c5c259b554ebea3d52d87aa18b216
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14dfb0ce28e74a289783d45fc07991df
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42749bc3317d4e2186913bfd9a0bb103
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77a3b75a38ba4509970d7ad3bd4734cb
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6991c498dbe4922809d208b64aa8993
- **121.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [756, 438], "release_at_end": false, "star; refs: b615e83311a24f24931aa9d48cbb994d
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2428; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 756, "y": 438}, {"buttons": [], "duratio; visual=unclear; refs: eb67c6fe26fb4616a0b778e0e76cb31a
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: e43b1f310eb7486da4379be4514d70fa
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0fafe98599f247ecb6e7bd0b08199766
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ef641ab27dc441db2bad9fc902cbd7c
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49740869098c48d9955cbeeb3eef897a
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56813eae8d4c47368f22126b83fcce5e
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4306b7fea92f4eb2a1e954c283696bbe
- **125.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 590}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3a702faa11ad455e95e343ec074ad376
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1018, "y": 610}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5348bbad66ac4e1084c9b5d2352cfc5c
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1039, "y": 590}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2e21bb2032624a5bb2d1829f58528aae
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1099, "y": 585}, {"buttons": [], "duration_ms"; visual=unclear; refs: f6781c5a4fe5457799c93a8b31ce9617
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1121, "y": 593}, {"buttons": [], "duration_ms"; visual=unclear; refs: 87dcc02dbd5440a897f37e47fa98bde0
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1139, "y": 621}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9fa7409652614c74bfe3e53550c2fec5
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1083, "y": 609}, {"buttons": [], "duration_ms"; visual=unclear; refs: 53f7886b407440299366580efb2ec695
- **128.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1093, "y": 567}, {"buttons": [], "duration_ms"; visual=unclear; refs: e37998e1aaea445e851b39c42e2c2569
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 578}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4e44f2344a5a4b64af857b76c39d9a43
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1114, "y": 602}, {"buttons": [], "duration_ms"; visual=unclear; refs: ee76c0ed3e5d4fc8815a0395bfd10f07
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1088, "y": 593}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7de7838fadbc4a14b10b340c0fdc8efb
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1088, "y": 593}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 131.0s; refs: bf819f90358447f6b04c42028e37c717, d17610eb620842d883d5dbdd92a844f9, b4b6a3f23ea44fa3a50a593bb7827d2d, +1 trace refs
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1088, "y": 593}, {"buttons": [], "duration_ms"; visual=unclear; refs: fcd37f78877b48c5a03dec139cef49df
- **131.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1088, 593], "release_at_end": false, "sta; refs: ae717734a28d4729aea3d0b0f6700c21
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1088, "y": 593}, {"buttons": ["left"], "; visual=unclear; refs: 3bf674db25864986aaaff4942768265d
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1088, "y": 593}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 134.6s; refs: 66b85049c29f4c3b970e1c20badba5d3, 71607c93ba064d17b3d4b4504a167fff, d3550e1c3a52422d94a75b68a0c86b9c, +4 trace refs
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1092, "y": 541}, {"buttons": [], "duration_ms"; visual=unclear; refs: d1635786e3a04f6e8b25ed4e0b1fcf7b
- **136.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1090, "y": 517}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4a2bfd18d9b44648ba65c43eb918b76d
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1061, "y": 515}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8e4a1728c80c402da829badc08c57001
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1036, "y": 534}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7a3bd48f95e741fcbc6f7980c60199f6
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1084, "y": 555}, {"buttons": [], "duration_ms"; visual=unclear; refs: a6e60efb56994d8fb9ff48333443f212
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1102, "y": 511}, {"buttons": [], "duration_ms"; visual=unclear; refs: e6888af8c10147d8a77431b4761c03ed
- **138.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1063, "y": 509}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3740aed557b341978c2d7aba9a7db30e
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1063, "y": 509}, {"buttons": [], "duration_ms"; visual=unclear; refs: e9a292430ebc4665b3bc1260543e3ee2
- **139.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1063, 509], "release_at_end": false, "sta; refs: 799c916590b349b39d27d45a71ff6c62
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2780; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1063, "y": 509}, {"buttons": ["left"], "; visual=unclear; refs: a8e88be72fd542bf93c5398383dec150
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 509}, {"buttons": [], "duration_ms"; visual=unclear; refs: 38f14beb8ba546bf9e235dda8356d629
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 509}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 141.4s; refs: 5ac47091c6f6402290b5bd467d2294e0, 69c8638906ec4b7794c89f2c4c40e7c7, 5ea6a88cf64a47c0a6ba2c74647cdc1b, +2 trace refs
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 510}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9adfd345bdbd410a83074110c11abb8e
- **143.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 543}, {"buttons": [], "duration_ms"; visual=unclear; refs: 59c4e6e472544cafb39b8443a689ad2a
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 544}, {"buttons": [], "duration_ms"; visual=unclear; refs: fa87228447944376a5953b94ca3d48c7
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1008, "y": 548}, {"buttons": [], "duration_ms"; visual=unclear; refs: fe606cd894e74360ae93c357f2963639
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1027, "y": 549}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1ce8cf994a8049119daf49ec3638e471
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 545}, {"buttons": [], "duration_ms"; visual=unclear; refs: 820f05eaad6848b9839dd0e0257ac96c
- **145.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 545}, {"buttons": ["left"], "durati; visual=unclear; refs: 04cbc128e6c9413cae9aa72a1bd10546
- **145.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1038, 545], "release_at_end": false, "sta; refs: df2ce5fca8194ae8b535e0fa914d5fe3
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1039, "y": 545}, {"buttons": [], "duration_ms"; visual=unclear; refs: 270ef6069e1e4476a405f3b441b10c37
- **146.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 545}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1537e10a52104d739ea7adce2f08ffe2
- **146.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1028, "y": 545}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5932fd64982c471ab15160fb7f3839c9
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1040, "y": 537}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8020102ff1dd41cdbc5bfec6cb1c5a35
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1049, "y": 498}, {"buttons": [], "duration_ms"; visual=unclear; refs: c204f7f641d64341a597d19333deaab0
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1030, "y": 486}, {"buttons": [], "duration_ms"; visual=unclear; refs: 91a1863045e44b2485bf487c77c18ebf
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1024, "y": 525}, {"buttons": [], "duration_ms"; visual=unclear; refs: 208ed0772e144c8fb2e1504fe01f2ad1
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1030, "y": 531}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0500c84754e847d095cb9e6c3cac37c4
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1005, "y": 537}, {"buttons": [], "duration_ms"; visual=unclear; refs: de365a712fd147dd9d6132c88f534771
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1011, "y": 536}, {"buttons": [], "duration_ms"; visual=unclear; refs: b03031b849b540cc9ae2ebd02d4956ce
- **150.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1041, 532], "release_at_end": false, "sta; refs: 6f91a4d2fb8847bea479769d43f2b1c8
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1016, "y": 534}, {"buttons": ["left"], "; visual=unclear; refs: 802dacc7f0704172af43a907ba750c51
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1081, "y": 498}, {"buttons": [], "duration_ms"; visual=unclear; refs: 350470fa699b41668cc2b0e33fa9083d
- **151.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1349, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; refs: b3e48c5046a74a18aacda904dc4077fb
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1344, "y": 385}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0e57340d24b3414c9a4446c6a28ecda6
- **152.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1356, "y": 396}, {"buttons": [], "duration_ms"; visual=unclear; refs: ffce3eef9b4d44e89928353b2c1cb7b1
- **152.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2d98c0ed1d8e4b9ba4cc77238be77f1c
- **153.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 420}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4cc3c4ada07f40368a5e286c1bc31294
- **153.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1357, "y": 429}, {"buttons": [], "duration_ms"; visual=unclear; refs: 317eb97f5fe3419688123a487f0fabd4
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1351, "y": 433}, {"buttons": [], "duration_ms"; visual=unclear; refs: c7e83f832c9d4f819b6468374812f451
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1359, "y": 422}, {"buttons": [], "duration_ms"; visual=unclear; refs: b3fb4f754aac40af83833b9a47305e22
- **155.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1347, "y": 426}, {"buttons": [], "duration_ms"; visual=unclear; refs: 24a97eab44314a52a0b7c1c809e06ddb
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1335, "y": 415}, {"buttons": [], "duration_ms"; visual=unclear; refs: 14b458b2c88347b0bcae726a1d99bb53
- **155.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1349, "y": 413}, {"buttons": [], "duration_ms"; visual=unclear; refs: 57b055a840a04b92b8c4727fca5dab0e
- **156.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1353, "y": 423}, {"buttons": [], "duration_ms"; visual=unclear; refs: e71c9e914a7d4c22862104eecadc0e0f
- **157.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1379, "y": 395}, {"buttons": [], "duration_ms"; visual=unclear; refs: 492494f00f3a4ec8ab20609d8040dbc0
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1341, "y": 395}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8219f3e33bcb4dbfa3e1553426473498
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1370, "y": 397}, {"buttons": [], "duration_ms"; visual=unclear; refs: e58a73408b1d46fd966c3c6114435e31
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1364, "y": 385}, {"buttons": [], "duration_ms"; visual=unclear; refs: d429b151886a4a669912017d2118cada
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3176; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1364, "y": 385}, {"buttons": ["left"], "; visual=unclear; refs: b36617401436423089dc611598dba90a
- **159.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1364, 385], "release_at_end": false, "sta; refs: 13eb97e0f9a44a23a11a2bbfafa28f45
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1372, "y": 396}, {"buttons": [], "duration_ms"; visual=unclear; refs: 669ca44e559f4d48b6dd9e30c02cac12
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1363, "y": 420}, {"buttons": [], "duration_ms"; visual=unclear; refs: f93d6bd9c3f1488d802802006de3d67b
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1398, "y": 426}, {"buttons": [], "duration_ms"; visual=unclear; refs: d4fcb7b5efb844e8ba91b1010a6a844a
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1374, "y": 424}, {"buttons": [], "duration_ms"; visual=unclear; refs: a63939278d034f5eb5b84951c11d04dd
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1368, "y": 429}, {"buttons": [], "duration_ms"; visual=unclear; refs: da86f7eb0f204f5c9e04c9a8217387b0
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1368, "y": 429}, {"buttons": ["left"], "durati; visual=unclear; refs: 1a331b17fac4434ba7e158fd35e093b8
- **161.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1368, 429], "release_at_end": false, "sta; refs: e716664182c64aa18fa2874de5880876
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1353, "y": 390}, {"buttons": [], "duration_ms"; visual=unclear; refs: aa646d6d046a46fe91b74eea189db2f0
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1375, "y": 329}, {"buttons": [], "duration_ms"; visual=unclear; refs: 53f9cd851f8f41648a62771facdaa88c
- **163.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1307, "y": 329}, {"buttons": [], "duration_ms"; visual=unclear; refs: 38db056de5134e97869eca38a68382d1
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1381, "y": 325}, {"buttons": [], "duration_ms"; visual=unclear; refs: f243573da6ec42dab38d707f89b59fd0
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1356, "y": 350}, {"buttons": [], "duration_ms"; visual=unclear; refs: fc9058fcc66148439cd0852e90988f6d
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 274}, {"buttons": [], "duration_ms"; visual=unclear; refs: a6676ee6d3574ef3b7ea159ff0904421
- **165.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1325, "y": 268}, {"buttons": [], "duration_ms"; visual=unclear; refs: 74ec15c52e2d416fb23b49b5a63c686e
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1316, "y": 328}, {"buttons": [], "duration_ms"; visual=unclear; refs: 728ee0e600e04440b6cbd6430e7234a8
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 316}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6b6b10cb6b7348e18a59f662979a34e5
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1340, "y": 277}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0b7040cc0ca247928b9cd6fda5eb90e9
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1325, "y": 328}, {"buttons": [], "duration_ms"; visual=unclear; refs: c3d8b9174f4f418ab18129c9112aa5cc
- **167.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 286}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6ab561797d114aab8d6c243cab2d2be2
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1343, "y": 267}, {"buttons": [], "duration_ms"; visual=unclear; refs: 417d771d6f584bd8a6ed797272fcaff5
- **168.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1349, "y": 326}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8b851edd05af42baaf359f78160d8e54
- **168.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1383, "y": 280}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ce14eaa64ab442599b1275c1b547be3
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1334, "y": 269}, {"buttons": [], "duration_ms"; visual=unclear; refs: 12556a9200f546cab9995391958e3bc9
- **169.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1355, "y": 325}, {"buttons": [], "duration_ms"; visual=unclear; refs: 97e88fd8e08a4920998457420a38096b
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1329, "y": 270}, {"buttons": [], "duration_ms"; visual=unclear; refs: 41b4d39d7ad34eae8a41da995dc34f15
- **170.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1299, "y": 316}, {"buttons": [], "duration_ms"; visual=unclear; refs: e380f7755c50479c8e09560aec71a0a5
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1374, "y": 291}, {"buttons": [], "duration_ms"; visual=unclear; refs: ffbbc3f5fe864379913e91386d4b0c1c
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1313, "y": 279}, {"buttons": [], "duration_ms"; visual=unclear; refs: 95ed103de60a4c26b5ca6f683975fadb
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1334, "y": 341}, {"buttons": [], "duration_ms"; visual=unclear; refs: 40c49e6ea9ca4f4fb70a363d5c8df323
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1340, "y": 295}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4c2cdce2172844b6862c14d16c8ec03b
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1310, "y": 334}, {"buttons": [], "duration_ms"; visual=unclear; refs: 70272fbba8b847a88ca555684649a263
- **173.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1368, "y": 316}, {"buttons": [], "duration_ms"; visual=unclear; refs: 28e29f7bc29b4c7f8d0cf380293f4854
- **173.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1356, "y": 290}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0cd3b04e841b4852bf09f2d8f999e2b3
- **174.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3488; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1355, "y": 294}, {"buttons": ["left"], "; visual=unclear; refs: e70c952326ed43779a9c7e2bf191e78d
- **174.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1351, 308], "release_at_end": false, "sta; refs: 60514c956dc54bc0a9d8ab56da72e620
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1354, "y": 310}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0518d99f735b4e16b6972eee199977c3
- **175.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3508; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1354, "y": 311}, {"buttons": ["left"], "; visual=unclear; refs: 4fe7703068f24702bc03cb2d4ac0bd1a
- **175.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1354, 315], "release_at_end": false, "sta; refs: 0338475bb258437392da5d191de437c3
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1352, "y": 330}, {"buttons": [], "duration_ms"; visual=unclear; refs: e691868ad2ce4ccfb37590ee3d52f805
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3532; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1352, "y": 331}, {"buttons": ["left"], "; visual=unclear; refs: fc992bb80fed422daf0f4c7f13b58382
- **176.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1352, 335], "release_at_end": false, "sta; refs: 3a38f5cbf32d45708dcb78ac3c8a86c4
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1348, "y": 351}, {"buttons": [], "duration_ms"; visual=unclear; refs: 60296519c3b2448b9e3ab10cf8a82cfa
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3556; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1348, "y": 351}, {"buttons": ["left"], "; visual=unclear; refs: e5bcbd3da53e4926b729427ceea68ba0
- **178.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1348, 351], "release_at_end": false, "sta; refs: 5a736d5b6239434990a15da5a74d3db5
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1364, "y": 319}, {"buttons": [], "duration_ms"; visual=unclear; refs: db8346a29e2f4b629fc734b3700a81ea
- **178.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1372, "y": 278}, {"buttons": [], "duration_ms"; visual=unclear; refs: df308a7011344c7f8638b0f646124e9c
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1303, "y": 254}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4dc5eef125b54ee292e6239e59afbf68
- **179.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 968, "y": 161}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10a1bbc9db204d34ba65fbe2c052d4ae
- **183.99s | G4** Inputs released during interruption; refs: b1485d3cf36a4db181f5fed45964d913

### off_line — lumine2_four_games_180_seed67_gameprompts_01_r01_04_off_line_off_line

- **0.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 4.8s; refs: 2840bad2c4c141adbcbab853bf628d22, b5c8ea50c74545899d17ab9156f604c8, b3a25b5e783b4b46af18a227c95336fc, +16 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb787b3c4fd148f1949c7e1cb75e2c16
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65c968683a8241c59b14a591a54828fb
- **5.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 74b6423572024bd28c9d4137761cded8
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 7.8s; refs: 6368ec9d7be349afbd769e0e7d69dc1a, ae4fbb67b52d4ea4a009517a0fb6df64, 3c76095a911f459a9054e96da295a8c1, +8 trace refs
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 602c4827f1f64203b0cd38d0771ab4ca
- **8.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 623c137dacb947f5bb63635dc112582f
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 8.6s; refs: 2a584d45adc344229a91f1c7ba6e581c, e0ea2638a2294ea9b1b250c4a506db00, ac2535f1cf9d4ab5b79ca209b85a9267
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 8389bd9476c84db0a0b7fa440cdca29e
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 9ef880fb78434981b03c107955b5cf8d
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 19 times through 13.0s; refs: a6b29f3169744484a07c22a962da3b25, 817231d7fab4438c90facd164cb2402f, aa07aa57eb4d4a93994ed2fa9c8d6724, +16 trace refs
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3aa37d486c38486c8a655d243ea6a83b
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 51 times through 24.0s; refs: 605d2d4b9c704bd7ab8ee26dc10b3e14, 1712f91f9bf54435a9258ef878767063, 601539687719474992da008dab3f34c1, +48 trace refs
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e01306d224f46aebcc9ad2b31bce489
- **24.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 2ec785f5b1884328911d65bdc07754f4
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 0f0fd1ff01954318a6672f54411f9f34
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 25.4s; refs: 6f8ebe00fa67467982593dc990d6239a, dc3e6f7b2b524cfa94d11aa8695472f8, 369d9e0e73034298840192761f16d7db, +2 trace refs
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34f22576a22942a6b11bedf82fe9a266
- **25.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 08ab5f6ef83342408eadda53061551cd
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 28.2s; refs: 6239d55df8c04b5db3ee1d915fa64b26, 1d93fbb8a5d541c6af3802f883811af0, b4db7b5ea16a4eab8228b84fef95da20, +8 trace refs
- **27.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6c8ff27c8ba546e3addc333edec1c129
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2641cb24ceb41c2af98bc8d7ae69154
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: ca7d5babe8f54ac9ab5f3513ffed838b
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: aa9ad49a698c4ea684cb06ffb73f38a2
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 29.2s; refs: d023ab08ce2342f9a123d035a701c615, 5ff2355c37eb49acbf145e37596aca9b
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d0736f6114aa4e94bc0588d34d5749d3
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 30.2s; refs: dd85ca7264984a669ab24548a232db7f, ff6850a089614994b781f77f28e93c7a
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d4c640a0d31742b6a24e89f34ab4d4df
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 39e898fb3cda4622b66ae6f91bf97a19
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 7 times through 32.2s; refs: db09448bf5df4973920e877ddf0506b8, c9d1518705b640299a825261590afec5, a56f3158e9184feebcf6dce16cdca3ff, +4 trace refs
- **33.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f8dbfd205f541b2be14c5f2cfc687ed
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 37.4s; refs: 5b1ca73ec1e34b7499751bfa2b687a2d, 2b79243a1c6548c5a232d5c9c98d64fd, 7c837df4835c4cca856e9c7ed79bff2e, +20 trace refs
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: dca12ca0b29f4736886d8bfb08d03c22
- **37.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 293ed56ab4ad4a8d8d679d5423140de6
- **37.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: eafd00b6fd4b425fbaf6a586f5d9eda2
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: eef735f81191428787b54098fef66126
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 38.6s; refs: fd7a12c638a743ef9739af03c8d79262, 9156e13c1aed436f82073c0e4ad831cc, f1d6971eec16412a9adf22ec35826183
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff98ec463c61429287be25bfd889d865
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 40.0s; refs: 368bad2956384b84a5ef19dff26f2b07, 64041a40d39245a489e59f3d817cbe5e, 4f159abeb8b540cc88ac357197fe35b6, +3 trace refs
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 0b335b75a62440d69f2e69b4915335f3
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 40.6s; refs: 9135d0fc9af8495ca4955d934ea35f68, ca6f15b0d4654e27972644778ca77e12
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62f45867ae694cc9815aac0dc4b0f09a
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 20 times through 44.8s; refs: bd5ce94353d54e639190ec855ea16f94, 535558ea415b4cb9a3aed7a28845d1b7, 5951c93318134fa798d5ff9555199621, +17 trace refs
- **45.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4c8b7cefcf584f979fcc1a2a79cbdb88
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 48.8s; refs: 42a74f4d4dbc47e291690aa65304857e, 86c2511e3115488fb7f152af44b48c35, 713aa4b1168e4752a8684383669430d1, +10 trace refs
- **45.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a52505e4c371454aa7285bc21860cd21
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38305cb6f39b405fbbc91d232bd9341c
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 49.4s; refs: 23cf25e1afc742f0875870d739af418e, a4373750bec84a4c92144c18a549737a
- **49.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: acb2ed7c25644991988eead3e9b9d662
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d1b4f49df574c90b3db38c7a800ed42
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 5ef29dd0f44a420a9e1efda5ca346f84
- **49.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7ea643aa3ebe42bdb98c58f49271dc24
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 50.4s; refs: d34cbb14f65a4f5cbd9b96a3f3b16807, 39d19706504f4e57b99e233d20543cfb, 16e2b81522ef4346a2b9f499123ab8ed, +1 trace refs
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b886b99e3de425fad1fadfc2cb70d5d
- **50.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [319, 317], "release_at_end": false, "start_f; refs: 149d1f1f6969494cb278dd2b447b6a9f
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 1d44615d7d534f4f8321c01f1356c148
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 8e3b019c75174825914f46f5687ce4f6
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 32c7e42a0acc49359ab05a903d87f310
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 4c76a75e7aaa4cd18fbe4c543dc2cc6a
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 53.0s; refs: 9cf71da85b9c40ad90eb9b0e0c887571, abb7c9bd12eb4486a4aede687590421a, 76e67e9497f2409bb96c5548cb834517, +2 trace refs
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 53.8s; refs: 7774c7cf885147519469318b7f7f852c, fded30ddb15b4bd6aac89be61ef00b17, 6bf35f8ae8ef48689d16ecad493f3822, +1 trace refs
- **53.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [319, 317], "release_at_end": false, "start_f; refs: 8c6e7b244afd44a19a4751f758ed765a
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 83942cbfbc4b4266a75a0d6448347b07
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: cc78d2eaa0d34b85bc3a15c8edfb46d9
- **54.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 56.4s; refs: 5fddffebd70445f09b898503c8d0cc36, 5e9a3816b06e47a8990817bc355ed9ae, 32cfbafa48a0466b9a1a109d0e4f819a, +5 trace refs
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 462e11d157954876a86736ea2b09318a
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 57.6s; refs: ab306f4d2ca24f97b539999c866b05fe, 91805d559fe04430a74db7e31f67a048, 09542cb63c144bfe9198ad687ade7c25
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: e6d8b8d5af3f4264b08d2323c1c9cc4d
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 62.0s; refs: f82410871702444499ba40f51dd2e3e2, c7c7f3c8e9584f668e5abcd6ee513079, fb488e946d994c4f915dc6f8956e04df, +15 trace refs
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc783e0278e6416bba15c3a007c30254
- **62.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a0dd85de828a4079a025767c6754aab8
- **62.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: e443e8288953447ea770be719487b096
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 64.6s; refs: 8ed9f7f5f4684e01a9aab6708ec008fd, 35965b62fe69432c865cf25f50e1c068, 10679417830d4dd1b076572abc7af45e, +8 trace refs
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 25 times through 70.2s; refs: fab9d8c88afb4e5b860df2306a4dfa31, b70f7a63e5494b87b981d2af25d28217, 8d0ae219546d44eb96b080e8fa58f641, +22 trace refs
- **65.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [319, 317], "release_at_end": false, "start_f; refs: c4dc92ea90904256ad3ed6918ca741fb
- **71.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ab58cc226a8645edbd6a166099c73950
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 73.0s; refs: c145c13b4c79422abdb9e7afb7b7e12d, c1dd5ab8fdf04051a0fb3f1d5d245cc2, 23788f4d7a604bc590c9393c1db4bb46, +8 trace refs
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bb4297e829194b5ea3011e4ad32f6a19
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1624175319994124bcd4ffe7175380b6
- **73.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 2 times through 88.8s; refs: 6a2dd74475df48ebb58c9bbe570d41ba, 773773ff1bbb466e89765f06291d5631
- **73.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7d4ef233ee67445780581efe96fdfc58
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: a7a9d5d25eb040b3acf930bcba139d19
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7ecfab4db7844f29064694aaf70b5b0
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: de123d3190404566814f132931ac8987
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: cff7cac7c4444ae7b5b192ce15fb4c33
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d824d975930419e8685b408682758e4
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7afff820bea64f5c9f5a93aa3104f97b
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 75.0s; refs: 82cb67b646ee4ac5a0fb0da9f87f2e34, dc4495555167421fb62f00949fe9f14e
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 604a662e62e64a6ebbd7514ffe86828b
- **75.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: d32acec9bc334a4aafb508322a505723
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: ee94641b7aec406089ea7107472b6718
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: a1e7ea40de3449afb122fc942e109333
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 4365277bf1834691a3c6b0d47bd0d586
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48724f1639064f5dab87d990b72947b3
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: bda858fb341c43a7a89d6a9b4c03ad69
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: fbd57c94099444e7b39063d0f803f94d
- **77.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 63bf8a2b98d34396b9bf38c8be49676b
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: aeb3aab54c2f4acf8516074988aa4c21
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34dbda72337a4f35a6bc895b981703bf
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: c94562397d1e458c800ac68aae57f1eb
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 7224d99e734548828a3720e14bd5d96c
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 79.4s; refs: 36fa8d79ac904094b6791a0a5c45b0ea, 8ea2f007395d462089c0dbec14cc8da0, a10ee2bc6ee24b1e95a5c67736ebc84c
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: c3b1bd9544a1432f96ca41f619a57f54
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: d93c8d9155ab49cd850859e22f93e31e
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 201464bb4a104fadaf92450d4205521c
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5dabad008fd4a5287448fce52cab1a8
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: a5971443bbae42c5ace549d2f7d1502d
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 97c0e4b5a9d24680b6dc237247d6df90
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 319, "y": 317}, {"buttons": [], "durat; visual=unclear; refs: 2cb34ac2860d4188ad82a0b131733a7c
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 29 times through 88.4s; refs: 0d4d91c19ede4c7397b71f3299f88997, 0e83251606ad499c9fbfc3d5c19dacee, e262ac7ddf244b2181a214843cb76556, +26 trace refs
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64fa6f28bc704f5f82a9894305d6e827
- **89.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1648c1583d354628bbf60e93340bf64c
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: df412288a85d4ab2a404bb29d55e43b9
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b667745a59e4304861a99b8c3bfe201
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 90.6s; refs: 19f0564d8be44a6883071438060d32f1, 3137ffeffef548f386583b9fb78ac944, f89d2793be3f473cb82fa0409cdd5d23, +2 trace refs
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 6e987bb7d95241e0a6a8aba6a1f0e462
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 92.6s; refs: bc341279d4904c82be8cb7a2232b6ae5, 0e5ea18125324fe0bd8dacb66ca86302, 0aa89caeebc94216b87c97d0311e818a, +6 trace refs
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8546ed257374fe3928bfee24bed7233
- **93.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [319, 317], "release_at_end": false, "start_f; refs: dda23052987a40968be82ac1f887b555
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 29007a9904a44748bbc19f9cc39dd79b
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0c83456245948a69b99bc5f565c6061
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 18 times through 96.8s; refs: 37215187718d484985ca586e9caf9751, ed3eb25277d848cdb555aaa15b0dce1b, 4f6ef7c6f30d48448bba23b67d1e3210, +15 trace refs
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 0fc96e6fef03492cbe62e32a893ad995
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 97.8s; refs: c275113cd5994d33aff19dfe7741f642, e911735c85194307939ed3dc151c0d71, cc659cb9af1944dd89af72437b9d1230, +1 trace refs
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 65a4032077fb46d38b0bb848fc4a1e64
- **98.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9b8911a5bc664b65ab667f6f89229108
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 99.8s; refs: f3b62b855478422093413437ceff79ca, 49893e3c827849699f2be34d026819a1, bf12afbfcf3b478c9b64e71caa33f913, +3 trace refs
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae0ad066549041df97932c993b75dd9e
- **100.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [319, 317], "release_at_end": false, "start_f; refs: 0fdcc48ac8a443ff8c81a845eb640d68
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; repeated 33 times through 106.8s; refs: 9fd4619be1c045c08e5035987af47558, 3eb01475e3584dc19071bb32a8b42a78, 3fecef7eff5c43b3a07f7479b17abef2, +30 trace refs
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 319, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: e8e77d758a994cc498656c50ec5fdfbe
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 110.0s; refs: d4ef4124653647289453f0c765d8d77f, f2d62f63a6194f86a78fb3ac5299479e, 011f481c3cbf41168f217e4f80a92818, +9 trace refs
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8b03a8918d94bff9157bc143c4f3e66
- **110.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b7c526bf1f8444d5b2bef265284f1c13
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 49 times through 120.0s; refs: f1d4b3bb8108493481d85a07b1676acb, 4973809e11c6421ba3da728e21cddd0e, 85252a12755c49ca937ad145f431f972, +46 trace refs
- **120.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 6dcd47c26bbf4d1ba1529dedaa9f7b6c
- **120.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 985bfd4418f5426cbca8ab30b56e7474
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 50 times through 130.6s; refs: b952a82aaa794bd5b290b6651f6207be, f07c01a221844d8ba803160e0ff86dc8, 01f9080c2cb64599911b58b1dfec60ae, +47 trace refs
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: d7d5d74ea4bb444fa69c3b43a752bdbf
- **131.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 2 times through 141.4s; refs: bcddc8076da5424abe462a2314c7c318, 9747576880c348338aa939e033875186
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 45 times through 140.4s; refs: 3670fe1f73854e72afdbd5a409333a72, 2748173f15cb4983ab1a9435d6586c49, 199cd59720ab4d14ad003539faf4ca4c, +42 trace refs
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 05f4b1ef6fdf46279cea74f7308ec262
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 42 times through 149.6s; refs: 311e0243a9374208934c7a7d1c25a240, 462427c82d6140f89f1fc6c263a8a613, b68773fcdcb14625b7487b0a8b9c1b4b, +39 trace refs
- **150.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53925543bf1445da938567606b153ba8
- **150.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 2 times through 160.8s; refs: 7978fb0807bc4a0299547f25af6b1ab5, ef908da193f54136b03c12a7d615c5c1
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: c2824c6ca1a64c51a138be54f2971cfb
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 48 times through 160.0s; refs: d756c0c652db4a5db92720d3c01a9629, 1841d0ae157344dd84c74540d390630c, 7d159840168e4e14a6b4b39b6db1f82e, +45 trace refs
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: e75b8db419de4b3c80dbf229e8479b0a
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 7747562576a546278f2e903689b48b9b
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 162.2s; refs: 9ffc9275a02442a8979c9671b90d78e4, 6ef4d418aef44d8aba50828fc9a84094, 1bc00370e9374cacbb7df42505af0d74, +4 trace refs
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7691a4b8dd64208856ba672cbcd3ca1
- **162.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 753431c49b674912b24539eab7eabace
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 319, "y": 317}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 162.8s; refs: c015ba31afb54a77b1673e6156c82c89, 9b732f4168384190bdccabc8e309f7b0
- **163.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 163.2s; refs: 3da5acf4da804a1ea2df775b8521fa8b, 8ef58135bfb84e8b9c0852a5e6d8762a
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 319, "y": 317}, {"buttons": [], "duration_; visual=unclear; refs: def7dfb3d69041a681d8bcd1d07a7fb4
- **164.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 163aa660469c4bb09b99999436c21816
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 43 times through 173.6s; refs: a4ba32da09464383b26d596053c57068, d3a3d8f2b0d34447879528a25d11bf9b, 64b4e30c226b4395903969627481f39f, +40 trace refs
- **173.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 319, "y": 317}, {"buttons": [], "durati; visual=unclear; refs: 433d2dc395bf4998ae9b2ba15f68c2fc
- **174.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [319, 317], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: f6b2b1116d1e4f0aa7130d44a61a985c
- **174.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; repeated 30 times through 179.8s; refs: 4359998901ff416f8264024bd77cc439, 0d7f7bdf2c2540ee87b5d2b9cbc52865, 9f530e096d67403a8281396ec690f02e, +27 trace refs
- **180.28s | G4** Inputs released during interruption; refs: e709e6828a744ad1bb12f60e26e11945

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 11; Missing evidence: 8; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `54.266s`; investigation duration this resume: `133.363s`; cumulative investigation duration: `133.363s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1369.342s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| LUM-01 | incomplete | incomplete | 74.004 | 200.0 |  |
| LUM-02 | incomplete | incomplete | 59.359 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


