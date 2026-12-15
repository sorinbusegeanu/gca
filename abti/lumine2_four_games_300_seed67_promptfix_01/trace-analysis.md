# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.71-lumine2", "duration_override_s": 300.0, "duration_s_per_game": 300.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_300_seed67_promptfix_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.1436483230189216, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.1436483230189216, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "incomplete_reference", "compatible": false, "reference": "V10.2.67-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 41552, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 687, "inference_events": {"count": 687, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.6834898840024834, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011546862006071024, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.695638543998939, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|thought_start|>The game has not started yet, and the pointer is at the top of the screen. To begin, I need to move it to the Play button at the bottom of the screen, then briefly press the left mouse button to confirm. Next, I need to wait for the game to start.<|thought_end|><|action_start|>-40 140 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.17631369800074026, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0072204419993795455, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18382417899556458, "observation_id": "gga-1:asteroid_capitalist:24", "observation_index": 1, "raw_output": "<|action_start|>15 185 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.18273603099805769, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004968423992977478, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18792560399742797, "observation_id": "gga-1:asteroid_capitalist:32", "observation_index": 2, "raw_output": "<|action_start|>-15 70 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.18443086399929598, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005167130002519116, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18983872000535484, "observation_id": "gga-1:asteroid_capitalist:40", "observation_index": 3, "raw_output": "<|action_start|>-20 15 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.16193853699951433, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005238063997239806, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16741949900460895, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 4, "raw_output": "<|action_start|>-30 5 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 687, "tokens": null}, "bytes_written": 16000023, "dropped": 0, "dropped_essential": 0, "events": 10216, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004093903989996761, "instrumentation_overhead_s": 0.4901170851808274, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 580, "saturation": 0, "serialization_s": 0.17134326373343356, "total_instrumentation_overhead_s": 0.4901170851808274, "trace_bytes": 16000023, "trace_writer": {"bytes_written": 16000023, "dropped": 0, "dropped_essential": 0, "events": 10216, "flush_complete": true, "flush_duration_s": 0.004093903989996761, "instrumentation_overhead_s": 0.4901170851808274, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 580, "saturation": 0, "serialization_s": 0.17134326373343356, "total_instrumentation_overhead_s": 0.4901170851808274, "trace_bytes": 16000023, "write_errors": 0, "writer_busy_s": 0.4928237119456753, "writer_terminated": true, "written": 10216}, "write_errors": 0, "writer_busy_s": 0.4928237119456753, "writer_terminated": true, "written": 10216}, {"agent_metrics": {"inference_attempts": 671, "inference_events": {"count": 671, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2513956160109956, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.018371004989603534, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2703645110013895, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.15408339200075716, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009764316011569463, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16410602499672677, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.1548218550015008, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008504746001563035, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1635662649932783, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.16611360700335354, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00836450100177899, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17471700999885798, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.15578287000244018, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008414095005718991, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1644215200067265, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 671, "tokens": null}, "bytes_written": 12414201, "dropped": 0, "dropped_essential": 0, "events": 8835, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005453801000840031, "instrumentation_overhead_s": 0.41225655177549925, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 712, "saturation": 0, "serialization_s": 0.15230531932320446, "total_instrumentation_overhead_s": 0.41225655177549925, "trace_bytes": 12414201, "trace_writer": {"bytes_written": 12414201, "dropped": 0, "dropped_essential": 0, "events": 8835, "flush_complete": true, "flush_duration_s": 0.005453801000840031, "instrumentation_overhead_s": 0.41225655177549925, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 712, "saturation": 0, "serialization_s": 0.15230531932320446, "total_instrumentation_overhead_s": 0.41225655177549925, "trace_bytes": 12414201, "write_errors": 0, "writer_busy_s": 0.44923534568806645, "writer_terminated": true, "written": 8835}, "write_errors": 0, "writer_busy_s": 0.44923534568806645, "writer_terminated": true, "written": 8835}, {"agent_metrics": {"inference_attempts": 646, "inference_events": {"count": 646, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2776425210031448, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014539557989337482, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.29314597400662024, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.17694124499394093, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008767609993810765, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18599578099383507, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.17524527900968678, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00626507299602963, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18175161399994977, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.17494788600015454, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006283777998760343, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18148110099718906, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16366207200917415, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006466639999416657, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17036310098774265, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 646, "tokens": null}, "bytes_written": 9823404, "dropped": 0, "dropped_essential": 0, "events": 7592, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004447573010111228, "instrumentation_overhead_s": 0.3396905972476816, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 568, "saturation": 0, "serialization_s": 0.13741150581336115, "total_instrumentation_overhead_s": 0.3396905972476816, "trace_bytes": 9823404, "trace_writer": {"bytes_written": 9823404, "dropped": 0, "dropped_essential": 0, "events": 7592, "flush_complete": true, "flush_duration_s": 0.004447573010111228, "instrumentation_overhead_s": 0.3396905972476816, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 568, "saturation": 0, "serialization_s": 0.13741150581336115, "total_instrumentation_overhead_s": 0.3396905972476816, "trace_bytes": 9823404, "write_errors": 0, "writer_busy_s": 0.4423234287532978, "writer_terminated": true, "written": 7592}, "write_errors": 0, "writer_busy_s": 0.4423234287532978, "writer_terminated": true, "written": 7592}, {"agent_metrics": {"inference_attempts": 1273, "inference_events": {"count": 1273, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.20788228099991102, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.6617005611769855e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20839939299912658, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.09783645899733528, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.277200110256672e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09809399300138466, "observation_id": "gga-1:off_line:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.10895714699290693, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.190099621657282e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10918845199921634, "observation_id": "gga-1:off_line:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.10995851999905426, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.589900395832956e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11018955399049446, "observation_id": "gga-1:off_line:28", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.09895811699971091, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.6309004169888794e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09920369800238404, "observation_id": "gga-1:off_line:32", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 1273, "tokens": null}, "bytes_written": 18846784, "dropped": 0, "dropped_essential": 0, "events": 14117, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008106268011033535, "instrumentation_overhead_s": 0.564385956764454, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1225, "saturation": 0, "serialization_s": 0.22291027320898138, "total_instrumentation_overhead_s": 0.564385956764454, "trace_bytes": 18846784, "trace_writer": {"bytes_written": 18846784, "dropped": 0, "dropped_essential": 0, "events": 14117, "flush_complete": true, "flush_duration_s": 0.008106268011033535, "instrumentation_overhead_s": 0.564385956764454, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1225, "saturation": 0, "serialization_s": 0.22291027320898138, "total_instrumentation_overhead_s": 0.564385956764454, "trace_bytes": 18846784, "write_errors": 0, "writer_busy_s": 0.6844802178238751, "writer_terminated": true, "written": 14117}, "write_errors": 0, "writer_busy_s": 0.6844802178238751, "writer_terminated": true, "written": 14117}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3904, "mean_s": 0.055008, "p95_s": 0.0696, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3092, "mean_s": 0.18082018424638413, "p95_s": 0.42259835499862675, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3904, "mean_s": 0.190181, "p95_s": 0.2687, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 489, "trace_errors": 489}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6402032893e54b26933e8477a211680b` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `aa647c35ffdc468abb06ed17063fe7fb` at `8.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e37095fe3e2345f38100556a13588f17` at `17.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7bd01d6c6251405bb7c23ce755dcf22e` at `24.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3032ba50a4a34677b6288c7f8337e425` at `25.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d2d1ae128998400fa60522067c589e50` at `26.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `40ae69e7dab547ab8f6bada2a7666fdf` at `29.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f5f7469c36fd429ab292b11a2b954b5d` at `34.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f69dc43da0fe4db2b83ed142bcfdd1bb` at `37.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `09ec48b359db49b88d16960c134970fe` at `38.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `cae41bc38dc649bcbaf60af1b052e082` at `40.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `86a74e9b42994160806300baea6d80dc` at `42.2s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 3277, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 3277, "valid_empty_actions": 1872}`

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
Value: `{"count": 21, "samples": [{"duration_s": 9.0, "end_s": 152.2, "first_observation_id": "gga-1:asteroid_capitalist:2864", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:3036", "lifecycle_owned": false, "preceding_execution_id": "cc5694160d81460c81fbd98487b5ef3b", "start_s": 143.2}, {"duration_s": 11.0, "end_s": 276.4, "first_observation_id": "gga-1:asteroid_capitalist:5308", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5520", "lifecycle_owned": false, "preceding_execution_id": "72ca9944e1154482a1cebdaec1a90b52", "start_s": 265.4}, {"duration_s": 20.2, "end_s": 43.4, "first_observation_id": "gga-1:blarglike:464", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:864", "lifecycle_owned": false, "preceding_execution_id": "cb2d2c3530984762a0a25dcaf7a3a5fb", "start_s": 23.2}, {"duration_s": 8.0, "end_s": 58.6, "first_observation_id": "gga-1:blarglike:1012", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1168", "lifecycle_owned": false, "preceding_execution_id": "f54c2df94e744f238dca2e2b2649a30e", "start_s": 50.6}, {"duration_s": 8.4, "end_s": 91.2, "first_observation_id": "gga-1:blarglike:1656", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1816", "lifecycle_owned": false, "preceding_execution_id": "6a625464db8f41868096928099c1c5f6", "start_s": 82.8}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6b70eedf1cc742dcbaa82609ea92b024` at `143.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5aceb262a66a4c42957687628841f34f` at `265.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0ec6063d9c3d4301ac72759d8df280da` at `23.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ade1551a72214de192cc12cd18041234` at `50.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b07a93b319b44a06aaa84a13b1678827` at `82.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e26c335b9f8348f5b73dca72ea8e77f4` at `266.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `34b2d8fe5242414bbb726a98b4b59d48` at `23.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `c0375c2fa286473b97d27fe0613d5bec` at `53.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `e3be7312c3ba4908a78539b568ca7b0f` at `129.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `586f5c044f9346e8b469124e7eb0c299` at `166.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `8e1b6b10fe81432db80229349639f7a3` at `0.8s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `2f5b46c6c562405ab19e4886f1540cc1` at `48.8s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 648, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 630, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 609, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1205, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 46, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 648, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 255, "effective_actions": 46, "physical_inputs": 4317, "selected_action_decisions": 648, "selected_decisions": 648}, "blarglike": {"completed_actions": 85, "completed_programs": 9, "completed_without_physical_dispatch": 7, "cpu_opportunities": 630, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 258, "effective_actions": 113, "physical_inputs": 2941, "selected_action_decisions": 630, "selected_decisions": 630}, "cavebots": {"completed_actions": 47, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 609, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 141, "effective_actions": 47, "physical_inputs": 1773, "selected_action_decisions": 609, "selected_decisions": 609}, "off_line": {"completed_actions": 12, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 1205, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 168, "effective_actions": 12, "physical_inputs": 3617, "selected_action_decisions": 1205, "selected_decisions": 1205}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 9, "interrupted": 6, "started": 3073}, "terminal_executions": 9}`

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
Value: `{"episodes": {"lumine2_four_games_300_seed67_promptfix_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_promptfix_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_promptfix_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_300_seed67_promptfix_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 3092 | 139.911 | 0.18082018424638413 / 0.42259835499862675 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 822}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 648 | 0.20437723387207102 / 0.39523125100822654 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 65 | 0 / 0 | 83 | 1 | 0.0 | 0 |
| 30.0–60.0 | 60 | 0 / 0 | 848 | 7 | 0.0 | 0 |
| 60.0–90.0 | 63 | 0 / 0 | 1128 | 15 | 20.0 | 0 |
| 90.0–120.0 | 61 | 0 / 0 | 779 | 13 | 80.0 | 0 |
| 120.0–150.0 | 62 | 0 / 0 | 340 | 6 | 0.0 | 0 |
| 150.0–180.0 | 66 | 0 / 0 | 381 | 4 | 0.0 | 0 |
| 180.0–210.0 | 68 | 0 / 0 | 71 | 0 | 0.0 | 0 |
| 210.0–240.0 | 68 | 0 / 0 | 101 | 0 | 0.0 | 0 |
| 240.0–270.0 | 67 | 0 / 0 | 354 | 0 | 0.0 | 0 |
| 270.0–300.0 | 68 | 0 / 0 | 232 | 0 | 0.0 | 0 |
| 300.0–305.0703019240027 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `3ce79068fbc54c718c84b89f2f578fd9` |
| 1.6 | 0 | 0 | 0.0 | 0 | `3495fde8b25b4a8983d6359fe7d02f93` |
| 3.6 | 0 | 0 | 0.0 | 0 | `10bb616e2ecf46c68fd90af012196fb1` |
| 5.6 | 0 | 0 | 0.0 | 0 | `40849ef33f1043bfac650b8d67daf099` |
| 7.6 | 0 | 0 | 0.0 | 0 | `1f8a0400e70c4e99b06776b9104200f7` |
| 9.4 | 0 | 0 | 0.0 | 0 | `20ebbcadfc96451d8b22f863c76c8025` |
| 11.2 | 0 | 0 | 0.0 | 0 | `605025d5dd9647a893a471326a724509` |
| 13.2 | 0 | 0 | 0.0 | 0 | `c9025b12014d4a4daa0b0ae432ed697f` |
| 15.2 | 0 | 0 | 0.0 | 0 | `069e65c27b194769aaa41abb92f134c7` |
| 17.2 | 0 | 0 | 0.0 | 0 | `46c3089f718e40f3a6c7fe6940c7f504` |
| 19.0 | 0 | 0 | 0.0 | 0 | `809753d4acb54753aa7e5acc433a2b28` |
| 21.0 | 0 | 0 | 0.0 | 0 | `a45caaa4aeed4f0781a54499875d3673` |
| 23.0 | 0 | 0 | 0.0 | 0 | `c6ce8d67f3214b4da15e346e0f1c3262` |
| 25.0 | 0 | 0 | 0.0 | 0 | `7fba5c4d03d2418984cd66643be58340` |
| 26.4 | 0 | 0 | 0.0 | 0 | `f7f14ac717714d689eae71c0855ef1f2` |
| 28.2 | 0 | 0 | 0.0 | 0 | `6b2afa4bbca142868aa106b983165770` |
| 30.0 | 0 | 0 | 0.0 | 0 | `49b964bc07fc4f7e89245dd78570727c` |
| 32.0 | 0 | 0 | 0.0 | 0 | `2abf0575684b47e9ad57b782131996ee` |
| 34.0 | 0 | 0 | 0.0 | 0 | `d89253b04a784a278f18123b4c2b67f3` |
| 35.6 | 0 | 0 | 0.0 | 0 | `ca8962f23b8c4956841e04f07af4e766` |
| 37.6 | 0 | 0 | 0.0 | 0 | `e891cdab941e41909a09b0be5037adeb` |
| 39.0 | 0 | 0 | 0.0 | 0 | `c21f4ab6e0134a189a8e9d68346daa9d` |
| 40.8 | 0 | 0 | 0.0 | 0 | `19665277166646be85ffd2b948e292e8` |
| 42.6 | 0 | 0 | 0.0 | 0 | `47b7ee43071441ec809ecb6d32ecd3cb` |
| 44.2 | 0 | 0 | 0.0 | 0 | `0e9ada278e9d46eb866fc80296750a07` |
| 45.8 | 0 | 0 | 0.0 | 0 | `123b38a544a64aa2951e930d682cc00f` |
| 47.8 | 0 | 0 | 0.0 | 0 | `c1a8f29e671f44228635554ed019ff51` |
| 49.2 | 0 | 0 | 0.0 | 0 | `640606330f264c059b00a18b79a29adb` |
| 51.0 | 0 | 0 | 0.0 | 0 | `93ca1be7f0844be99ff03ae0aefca18a` |
| 52.6 | 0 | 0 | 0.0 | 0 | `cce3d16c39a54603b032f5acdb82277d` |
| 54.4 | 0 | 0 | 0.0 | 0 | `cb8d57267bfd4d72934a08f5131b3965` |
| 56.4 | 0 | 0 | 0.0 | 0 | `5ebea4c9b7f943f8869a38f9807394b1` |
| 58.2 | 0 | 0 | 0.0 | 0 | `f99dace44e394d9185a7d01526dc2fb6` |
| 59.8 | 0 | 0 | 0.0 | 0 | `1b5852ea15b944ada657c6855eefe177` |
| 61.6 | 0 | 0 | 0.0 | 0 | `30dbbccc50694fc0a1bc22743543ded9` |
| 63.4 | 0 | 0 | 0.0 | 0 | `2cb3e251ce794ce48608615fc52f8564` |
| 65.4 | 0 | 0 | 0.0 | 0 | `f240634484094de880ef400795da46e8` |
| 67.2 | 0 | 0 | 0.0 | 0 | `6a86b51e8b9b4882a910538c5fa0acf7` |
| 68.8 | 0 | 0 | 0.0 | 0 | `bd227140415446388516c97e9ad389b2` |
| 70.4 | 0 | 0 | 0.0 | 0 | `0fa649c870bc48038206bccf57873e08` |
| 72.0 | 0 | 0 | 0.0 | 0 | `d6bdabe3bd014e1ba1068d5698d8b4a8` |
| 73.6 | 10 | 10 | 0.001736111111111111 | 10 | `2c59305bb1044e73be037db98fe223d1` |
| 75.2 | 10 | 10 | 0.001736111111111111 | 0 | `bc2b2848eb8c4908b0d81c6f30aba7d0` |
| 77.2 | 20 | 20 | 0.003472222222222222 | 10 | `bf872ca9050a4032bfac05022ed2e4b0` |
| 78.8 | 20 | 20 | 0.003472222222222222 | 0 | `2291184ea9284d6ab1ceb43ccce4144c` |
| 80.8 | 20 | 20 | 0.003472222222222222 | 0 | `8bce50a23a9340b689d04e00e3d1a24c` |
| 82.8 | 20 | 20 | 0.003472222222222222 | 0 | `570f12911df74a768b5d8ba818f6a904` |
| 84.8 | 20 | 20 | 0.003472222222222222 | 0 | `f528bd103a254aeca3d4b1c75d0a30a6` |
| 86.6 | 20 | 20 | 0.003472222222222222 | 0 | `c8396f3ea743489f8a06c790824bbab5` |
| 88.4 | 20 | 20 | 0.003472222222222222 | 0 | `29355b59d46d4481b5d7e2df25cbe55b` |
| 90.2 | 20 | 20 | 0.003472222222222222 | 0 | `47c0304dba954da3af7ce4fec55c3987` |
| 92.0 | 20 | 20 | 0.003472222222222222 | 0 | `64aa13671cc3461e9bee5da4eff58842` |
| 93.8 | 20 | 20 | 0.003472222222222222 | 0 | `1548915ddfe04dc085dae2e801bad88b` |
| 95.4 | 20 | 20 | 0.003472222222222222 | 0 | `5d479596a6ec4940bd3e2f011cffbaba` |
| 97.4 | 20 | 20 | 0.003472222222222222 | 0 | `43c8d42243da4f3fb4240b2bd4c294a6` |
| 99.2 | 20 | 20 | 0.003472222222222222 | 0 | `5be3c2ac54c7457fb336f9f8ee38e523` |
| 101.0 | 20 | 20 | 0.003472222222222222 | 0 | `6ffde247b93642aea426f89dc593bc32` |
| 103.0 | 20 | 20 | 0.003472222222222222 | 0 | `baa44eba9458449a9c53601c8d188665` |
| 104.8 | 20 | 20 | 0.003472222222222222 | 0 | `3566d15ca28045f691161f7ad74c9424` |
| 106.8 | 40 | 40 | 0.006944444444444444 | 20 | `76404ef1f07446f5a2a9b44eb37404cc` |
| 108.8 | 40 | 40 | 0.006944444444444444 | 0 | `c762c3e0bc514118baf9577a8e2ff63e` |
| 110.6 | 40 | 40 | 0.006944444444444444 | 0 | `1c009124d54c4712b619d9d1678f3ef4` |
| 112.2 | 60 | 60 | 0.010416666666666666 | 20 | `1a949de3733043a1be91e8b6a7b02eea` |
| 113.8 | 60 | 60 | 0.010416666666666666 | 0 | `91f97a06a2b147938cc8382b1d082940` |
| 115.6 | 80 | 80 | 0.013888888888888888 | 20 | `7007f7267db0415f9deee85e522d163e` |
| 117.2 | 100 | 100 | 0.017361111111111112 | 20 | `a7a895d8edd4444dadbd2ec6863f109a` |
| 118.8 | 100 | 100 | 0.017361111111111112 | 0 | `38093d9fd8ee418183ef78a505ef015a` |
| 120.4 | 100 | 100 | 0.017361111111111112 | 0 | `25ed70cb34aa49859a595dc82a3035ce` |
| 122.2 | 100 | 100 | 0.017361111111111112 | 0 | `b20b7839a93e42c698fddd4ae3da2f7e` |
| 124.0 | 100 | 100 | 0.017361111111111112 | 0 | `90e601eb1dc74e38b18c9a618472225a` |
| 125.8 | 100 | 100 | 0.017361111111111112 | 0 | `db223464b73d4bf8a7ecad01bc49e7e3` |
| 127.8 | 100 | 100 | 0.017361111111111112 | 0 | `2d3c57d08770462c88218a353aac6b9d` |
| 129.6 | 100 | 100 | 0.017361111111111112 | 0 | `a15fa26ff47c416286ee1aee9f7f0b0c` |
| 131.2 | 100 | 100 | 0.017361111111111112 | 0 | `39c63a9da786454485860e5f43d7573c` |
| 132.8 | 100 | 100 | 0.017361111111111112 | 0 | `27113ab5543d4ef2acbf361d7f8b2e1a` |
| 134.2 | 100 | 100 | 0.017361111111111112 | 0 | `5b6e9c918e2749b796acf2a2032a3f10` |
| 136.0 | 100 | 100 | 0.017361111111111112 | 0 | `f926c64e61b046688de410115e1b8ca4` |
| 137.8 | 100 | 100 | 0.017361111111111112 | 0 | `1dd445089ded4906bd0fd7f1a00c9dba` |
| 139.4 | 100 | 100 | 0.017361111111111112 | 0 | `0f047e9f21f74fb7be79a6b8ad976587` |
| 141.2 | 100 | 100 | 0.017361111111111112 | 0 | `a77aa9b4402541dab58279ce39044151` |
| 142.8 | 100 | 100 | 0.017361111111111112 | 0 | `1b5fa7031c734c5aa8149ab9a150932e` |
| 144.8 | 100 | 100 | 0.017361111111111112 | 0 | `516bf66edb7a46abb620d5c980e4c3a7` |
| 146.8 | 100 | 100 | 0.017361111111111112 | 0 | `185f660a60584de7bbee26292ce0528a` |
| 148.8 | 100 | 100 | 0.017361111111111112 | 0 | `9c4b5e6d1cb74e1dacc934a0def885ac` |
| 150.6 | 100 | 100 | 0.017361111111111112 | 0 | `a4df164330e14512aa21252f11b422ea` |
| 152.6 | 100 | 100 | 0.017361111111111112 | 0 | `67508cd1eea341a9a44226a75c627f88` |
| 154.6 | 100 | 100 | 0.017361111111111112 | 0 | `64281922e43a44ffbcefc44ca8018705` |
| 156.6 | 100 | 100 | 0.017361111111111112 | 0 | `5a54e0048236467a9a4ab97cfdc44ed0` |
| 158.4 | 100 | 100 | 0.017361111111111112 | 0 | `b88ad6a218bb46f685d02e7c5c38fe74` |
| 160.2 | 100 | 100 | 0.017361111111111112 | 0 | `4087412bf77c4ad3b71f489a6f041ac4` |
| 162.2 | 100 | 100 | 0.017361111111111112 | 0 | `f90862c7d9f444a7bc492107e329fc7a` |
| 163.8 | 100 | 100 | 0.017361111111111112 | 0 | `1ab7ff3ebca643b282ad730b22fd17d1` |
| 165.6 | 100 | 100 | 0.017361111111111112 | 0 | `58795b10af454eb7a124572dbb85436b` |
| 167.4 | 100 | 100 | 0.017361111111111112 | 0 | `b5adecec5192400d8da7406a069ccaeb` |
| 169.4 | 100 | 100 | 0.017361111111111112 | 0 | `cab6d210ae63463083f9536bcaf8c611` |
| 171.0 | 100 | 100 | 0.017361111111111112 | 0 | `e44fc4e59c4545cfa9a9041bb15c6b75` |
| 172.6 | 100 | 100 | 0.017361111111111112 | 0 | `2642f12a69a04a8db7c54c9a60a90619` |
| 174.6 | 100 | 100 | 0.017361111111111112 | 0 | `406fda10833f4fafad3425180bae066e` |
| 176.6 | 100 | 100 | 0.017361111111111112 | 0 | `8252e39a2b9b4d5a91bfea3dda3fd7f8` |
| 178.6 | 100 | 100 | 0.017361111111111112 | 0 | `72c9f65f859749aaaa41b96de7ceff19` |
| 180.4 | 100 | 100 | 0.017361111111111112 | 0 | `ea0adfa1315b419e8a9532cb13d72ed4` |
| 182.2 | 100 | 100 | 0.017361111111111112 | 0 | `8e99343df820450fa9af20c949e0e2cd` |
| 184.2 | 100 | 100 | 0.017361111111111112 | 0 | `a585b1c71b784062a0af2dd4f1964293` |
| 186.2 | 100 | 100 | 0.017361111111111112 | 0 | `63d45cef56584e0682207898dd9a9070` |
| 188.2 | 100 | 100 | 0.017361111111111112 | 0 | `fb5dce99802b49aeb1a7daa4e059f7df` |
| 190.0 | 100 | 100 | 0.017361111111111112 | 0 | `63fb5ca84aa543ff950ec4e1bb11dca3` |
| 192.0 | 100 | 100 | 0.017361111111111112 | 0 | `c8a581a280f74b418b1d68a923cf8b13` |
| 193.8 | 100 | 100 | 0.017361111111111112 | 0 | `7bafcea58a0d48aeb8a8aace99af6cd7` |
| 195.8 | 100 | 100 | 0.017361111111111112 | 0 | `7b61e80e245e460e9e9e0c4160c4b882` |
| 197.8 | 100 | 100 | 0.017361111111111112 | 0 | `7f73393c999e4ead8848465f38850dd6` |
| 199.8 | 100 | 100 | 0.017361111111111112 | 0 | `32c260ca5e6b4185adb65ce5b34c6946` |
| 201.6 | 100 | 100 | 0.017361111111111112 | 0 | `8900d99063664a91b24b2c472c23230f` |
| 203.6 | 100 | 100 | 0.017361111111111112 | 0 | `0e198886e17843558fe8c0bff1243431` |
| 205.6 | 100 | 100 | 0.017361111111111112 | 0 | `e211533e82ce432aabc592e64f54d3e6` |
| 207.6 | 100 | 100 | 0.017361111111111112 | 0 | `a163d7b2518044b9af7bf72e44228d15` |
| 209.6 | 100 | 100 | 0.017361111111111112 | 0 | `8d866579351c4109b6d1d79ab6060bf0` |
| 211.2 | 100 | 100 | 0.017361111111111112 | 0 | `4b392a93d42e48838332797be6153617` |
| 213.2 | 100 | 100 | 0.017361111111111112 | 0 | `8d355e9f32d94388958ad45329e7cfd0` |
| 215.2 | 100 | 100 | 0.017361111111111112 | 0 | `2f8ad64e67a44e6bb4e003a13964aafa` |
| 217.2 | 100 | 100 | 0.017361111111111112 | 0 | `6e64e328a8c84a74b7bc6ebd4e758402` |
| 219.0 | 100 | 100 | 0.017361111111111112 | 0 | `1baef714cdbe4ad2b3f634ec6ac8a316` |
| 221.0 | 100 | 100 | 0.017361111111111112 | 0 | `3c78845536974fd79abe9b303e255e61` |
| 223.0 | 100 | 100 | 0.017361111111111112 | 0 | `1ff804a6d9254584a717136a68b3f7a9` |
| 225.0 | 100 | 100 | 0.017361111111111112 | 0 | `8ede6d348ef34ed98390e2bebc5dff7a` |
| 226.8 | 100 | 100 | 0.017361111111111112 | 0 | `9ca751b05dd54b209e783816a6985a0b` |
| 228.6 | 100 | 100 | 0.017361111111111112 | 0 | `3481c942f8a744d1801733c0028e710f` |
| 230.6 | 100 | 100 | 0.017361111111111112 | 0 | `d54815864cda4072a3488fa21637ad2a` |
| 232.6 | 100 | 100 | 0.017361111111111112 | 0 | `0f6c092c9ea744a98853ca03b64f2b25` |
| 234.6 | 100 | 100 | 0.017361111111111112 | 0 | `4b0f3489623b45719d49fb4532881279` |
| 236.2 | 100 | 100 | 0.017361111111111112 | 0 | `8e32f8dd55484fd9973448d02e31f2f4` |
| 238.0 | 100 | 100 | 0.017361111111111112 | 0 | `1028878b2be747558c59a4413d298e50` |
| 240.0 | 100 | 100 | 0.017361111111111112 | 0 | `82d76979c9794b429eeb501cdc01eabb` |
| 241.8 | 100 | 100 | 0.017361111111111112 | 0 | `742f2ed7590a42c38b34a08d53f45190` |
| 243.8 | 100 | 100 | 0.017361111111111112 | 0 | `a09e017735114bb9aeb3218ca085ec32` |
| 245.8 | 100 | 100 | 0.017361111111111112 | 0 | `ce6ad75341ae493ca05ad8dd1339babc` |
| 247.4 | 100 | 100 | 0.017361111111111112 | 0 | `d7dd8efb6f094ea08f1d9278d5b347b6` |
| 249.0 | 100 | 100 | 0.017361111111111112 | 0 | `7668d414175143a4930b98f81758be5d` |
| 251.0 | 100 | 100 | 0.017361111111111112 | 0 | `508f5255e0d24626a51d4691b11f1012` |
| 253.0 | 100 | 100 | 0.017361111111111112 | 0 | `67d501121fd44c23949c47e8639f6232` |
| 254.8 | 100 | 100 | 0.017361111111111112 | 0 | `7cfe761e06d1408a9eaf3c111daa8756` |
| 256.6 | 100 | 100 | 0.017361111111111112 | 0 | `58195060db364f919f3d95ad993ef148` |
| 258.6 | 100 | 100 | 0.017361111111111112 | 0 | `34e24f6d385d4c43a743315cef579afc` |
| 260.6 | 100 | 100 | 0.017361111111111112 | 0 | `3ef8d5c376104833a2bfdeafa349defe` |
| 262.6 | 100 | 100 | 0.017361111111111112 | 0 | `6b9f5a211fa848b381bde1768231d249` |
| 264.4 | 100 | 100 | 0.017361111111111112 | 0 | `d3dc7fdcc4cc459dbebe42555219bd0e` |
| 266.2 | 100 | 100 | 0.017361111111111112 | 0 | `b26c5822980c4e2298ff1d6e2f1e909a` |
| 268.2 | 100 | 100 | 0.017361111111111112 | 0 | `6f091b84ea684c6b8d0267867460de23` |
| 270.2 | 100 | 100 | 0.017361111111111112 | 0 | `f3caefbf6f8d466fb3d24fc25d832f6c` |
| 272.2 | 100 | 100 | 0.017361111111111112 | 0 | `4f732268358b48d7873c5847eb2217fb` |
| 274.0 | 100 | 100 | 0.017361111111111112 | 0 | `821c8b7e79ec42b687de170da1a01e86` |
| 276.0 | 100 | 100 | 0.017361111111111112 | 0 | `d6351747cf954d95bd63f9f65a2a3eea` |
| 278.0 | 100 | 100 | 0.017361111111111112 | 0 | `554e5dd232ac4505bdb3d56513cac2b3` |
| 280.0 | 100 | 100 | 0.017361111111111112 | 0 | `0fe387e1df0a4c19a658b76285c2fa9d` |
| 281.8 | 100 | 100 | 0.017361111111111112 | 0 | `1b7073f51aed482dac699c5845238ad6` |
| 283.8 | 100 | 100 | 0.017361111111111112 | 0 | `610262231154400faf5f33806e9958b9` |
| 285.8 | 100 | 100 | 0.017361111111111112 | 0 | `8eda1985d4074e17a6f1ecefe46303df` |
| 287.8 | 100 | 100 | 0.017361111111111112 | 0 | `39fb54c18eaa4d258702bae53ef1c2aa` |
| 289.4 | 100 | 100 | 0.017361111111111112 | 0 | `19f5138920164e6b91af69b4ced73508` |
| 291.4 | 100 | 100 | 0.017361111111111112 | 0 | `ed0bdc4229f5464dad391d2e736afa5b` |
| 293.4 | 100 | 100 | 0.017361111111111112 | 0 | `c8d80ac62209484682cec1a3423852a0` |
| 295.4 | 100 | 100 | 0.017361111111111112 | 0 | `fc23ce72776b4cb8b1b103a180a8d6f7` |
| 297.4 | 100 | 100 | 0.017361111111111112 | 0 | `8769e9b2476541f2afe3d974965c1527` |
| 299.2 | 100 | 100 | 0.017361111111111112 | 0 | `2e18bf37788541a794528568b066898a` |
| 300.0 | 100 | 100 | 0.017361111111111112 | 0 | `1b5908f7eb7b4ae2abecdc63745e235d` |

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
| CPU | 630 | 0.24146702033329 / 0.5568146760051604 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 68 | 0 / 0 | 14 | 0 | 0.0 | 0 |
| 30.0–60.0 | 67 | 0 / 0 | 72 | 1 | 0.0 | 0 |
| 60.0–90.0 | 66 | 0 / 0 | 141 | 5 | 0.0 | 0 |
| 90.0–120.0 | 60 | 0 / 0 | 794 | 16 | 0.0 | 0 |
| 120.0–150.0 | 58 | 0 / 0 | 218 | 10 | 0.0 | 0 |
| 150.0–180.0 | 64 | 0 / 0 | 147 | 5 | 1.0 | 0 |
| 180.0–210.0 | 67 | 0 / 0 | 34 | 4 | 0.0 | 0 |
| 210.0–240.0 | 62 | 0 / 0 | 115 | 10 | 0.0 | 0 |
| 240.0–270.0 | 60 | 0 / 0 | 319 | 14 | 0.0 | 0 |
| 270.0–300.0 | 58 | 0 / 0 | 1087 | 20 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–390.88774985598866 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `35b117002ae440adb367f7f4596237ed` |
| 1.8 | 0 | 0 | 0.0 | 0 | `2f180b5828944eecaf0c5b01a863f8d7` |
| 3.8 | 0 | 0 | 0.0 | 0 | `139b5570f4a54913afe54e694fa3f8a0` |
| 5.8 | 0 | 0 | 0.0 | 0 | `3ed90475d0df47fd966fa429f20ad6a5` |
| 7.6 | 0 | 0 | 0.0 | 0 | `6031af67757947b482c79dbbac97e5a6` |
| 9.6 | 0 | 0 | 0.0 | 0 | `78f22531c5fb480a98ce36510f2609a7` |
| 11.6 | 0 | 0 | 0.0 | 0 | `7764d5df58384c9ca05695fbbadd3e3b` |
| 13.6 | 0 | 0 | 0.0 | 0 | `ca7a15bafb5a4f8f8d21afb1649358bb` |
| 15.6 | 0 | 0 | 0.0 | 0 | `3cdaa4a083124364aa12b3e273f8c517` |
| 16.8 | 0 | 0 | 0.0 | 0 | `21b9de39d449406fb5ec00b068c2b496` |
| 18.8 | 0 | 0 | 0.0 | 0 | `547972a26c034163b87c43aef50f3794` |
| 20.8 | 0 | 0 | 0.0 | 0 | `3ab5df5725314a9585a7b053c5cc4a74` |
| 22.8 | 0 | 0 | 0.0 | 0 | `26d817050f194dd1ac8ceffb606bd2bd` |
| 24.6 | 0 | 0 | 0.0 | 0 | `47e842cce3674d308c5ce6f680fae92e` |
| 26.6 | 0 | 0 | 0.0 | 0 | `154f038f48bd47f18d1d14ef91e0401c` |
| 28.6 | 0 | 0 | 0.0 | 0 | `454986765e694a2ea41037aff9079877` |
| 30.6 | 0 | 0 | 0.0 | 0 | `1f000ce3a2344ed391deb193ca3b6d3c` |
| 32.6 | 0 | 0 | 0.0 | 0 | `e4b45aceb9d9462dbd0f797923c63610` |
| 34.4 | 0 | 0 | 0.0 | 0 | `d5a45ff5a3fc47a7b7b45db7ce71f91c` |
| 36.4 | 0 | 0 | 0.0 | 0 | `95bb057163d74668ad21cd23693caa40` |
| 38.4 | 0 | 0 | 0.0 | 0 | `2de1c368372042e8982b86dadf8ab5b0` |
| 40.4 | 0 | 0 | 0.0 | 0 | `64e7c736c4b04ef3a5b154c4337b2177` |
| 42.4 | 0 | 0 | 0.0 | 0 | `f036b3f4642f4512b5d335ece4ee7002` |
| 44.2 | 0 | 0 | 0.0 | 0 | `bd9cfe70661e4b47a08d16e6f3b74201` |
| 46.2 | 0 | 0 | 0.0 | 0 | `7b0287bc6d87401282074324d8711e7a` |
| 48.2 | 0 | 0 | 0.0 | 0 | `1f6030ef273546b89357903110ddb717` |
| 50.0 | 0 | 0 | 0.0 | 0 | `bb1ae3f452a345b2aeaa57210c73d8d1` |
| 51.8 | 0 | 0 | 0.0 | 0 | `96bcdb8cbdbe411695f625560e2bce07` |
| 53.8 | 0 | 0 | 0.0 | 0 | `0016e677cbda446aa5d04fa3399abed1` |
| 55.8 | 0 | 0 | 0.0 | 0 | `57ba0c1b6421463cbe72b3c6fa209797` |
| 57.6 | 0 | 0 | 0.0 | 0 | `3ea162e96e9d4c1a9416e900a006e5a3` |
| 59.4 | 0 | 0 | 0.0 | 0 | `ffbfe8e6940049dbba1578d2fd545ffe` |
| 61.2 | 0 | 0 | 0.0 | 0 | `cab956539d9944d9a7416b04b1357c63` |
| 63.2 | 0 | 0 | 0.0 | 0 | `c66a204572a54650b0f7cfc382723fbb` |
| 65.0 | 0 | 0 | 0.0 | 0 | `979d9615d0364738abd643539261098c` |
| 66.8 | 0 | 0 | 0.0 | 0 | `dc69b96780834eafa3cdeaebd5ea93dc` |
| 68.6 | 0 | 0 | 0.0 | 0 | `85f1e798f1114a7ca7c4018afc5b48f4` |
| 70.4 | 0 | 0 | 0.0 | 0 | `1f972070b3e7461d8c27e56fb721595f` |
| 72.4 | 0 | 0 | 0.0 | 0 | `63bbc8ae846a45d1ad11c42910a1f23f` |
| 74.4 | 0 | 0 | 0.0 | 0 | `daff23d4e2a14ca5903e3438a3bedee8` |
| 76.0 | 0 | 0 | 0.0 | 0 | `2fac095570f9440ab188e8ab20fc326d` |
| 77.8 | 0 | 0 | 0.0 | 0 | `67464ee0e0f44af1960723c344a4a4dc` |
| 79.6 | 0 | 0 | 0.0 | 0 | `2ff84ad29e844ff7b94fd35d222edc8a` |
| 81.6 | 0 | 0 | 0.0 | 0 | `0917cb51cbcc4d4db35930326ba67f36` |
| 83.2 | 0 | 0 | 0.0 | 0 | `89ea766e765445feb30d91fe400732e2` |
| 85.2 | 0 | 0 | 0.0 | 0 | `fd1832509b594025a33689f74806b44f` |
| 87.2 | 0 | 0 | 0.0 | 0 | `23b479e052054a33bf9f49fb59bdb5f3` |
| 89.2 | 0 | 0 | 0.0 | 0 | `e13f654420154199ac8944c99ed83bfc` |
| 91.2 | 0 | 0 | 0.0 | 0 | `f85d57cf52824764855e4f14a0b84cb3` |
| 93.0 | 0 | 0 | 0.0 | 0 | `ed860ff5569349009b3efc7c351d6bda` |
| 95.0 | 0 | 0 | 0.0 | 0 | `569c048c550e46dd8c3ae84d98a19fd0` |
| 97.0 | 0 | 0 | 0.0 | 0 | `c605892a35de4262929c62237dd49a34` |
| 98.8 | 0 | 0 | 0.0 | 0 | `f66788a3edc141efbd91f41db93b337f` |
| 100.2 | 0 | 0 | 0.0 | 0 | `880f60589dff4999b35b6ea886af7b7b` |
| 101.8 | 0 | 0 | 0.0 | 0 | `0fc25dc2e2a64f19b31f3704c8965616` |
| 103.4 | 0 | 0 | 0.0 | 0 | `cbaf0369ce5a4b7cb3f55ef88547ac60` |
| 105.4 | 0 | 0 | 0.0 | 0 | `4ce1d99399c64e73aba24ee163dfcf68` |
| 107.0 | 0 | 0 | 0.0 | 0 | `e7dbe70b93c84a5c92279d6bd9cf250e` |
| 108.8 | 0 | 0 | 0.0 | 0 | `cfabc560296446aba8f82a83494fc87e` |
| 110.4 | 0 | 0 | 0.0 | 0 | `af8d8cc32b1b482c888b653783a39849` |
| 112.2 | 0 | 0 | 0.0 | 0 | `989ac86e30674d2b8b528e6c0c5fee60` |
| 114.0 | 0 | 0 | 0.0 | 0 | `aca3679e2dbd4b22a270cbb376896484` |
| 115.8 | 0 | 0 | 0.0 | 0 | `de15427e7b0644708a67f49433c3e813` |
| 117.8 | 0 | 0 | 0.0 | 0 | `734f0603d0a74ae0b0c76fcdf0ca7036` |
| 119.8 | 0 | 0 | 0.0 | 0 | `ace8a994f5b140589fc829ca92fb48dd` |
| 121.6 | 0 | 0 | 0.0 | 0 | `8e097691533d4ae3a95d75bc2b80e614` |
| 123.0 | 0 | 0 | 0.0 | 0 | `307192df40274f4bba633331f2200715` |
| 124.8 | 0 | 0 | 0.0 | 0 | `08135d077c5346d781e941bd8e1c751d` |
| 126.4 | 0 | 0 | 0.0 | 0 | `c3d73e31a86249339f68c9f631842603` |
| 128.0 | 0 | 0 | 0.0 | 0 | `edc9638333134a4fadf218e3c0d7d5f1` |
| 129.6 | 0 | 0 | 0.0 | 0 | `9ddec0c626d84d1ea69320027263ffeb` |
| 131.4 | 0 | 0 | 0.0 | 0 | `81b44c87fcf141748bfd49f5069ffaff` |
| 133.2 | 0 | 0 | 0.0 | 0 | `96d54127dcc64e7bb38481718b17939a` |
| 135.0 | 0 | 0 | 0.0 | 0 | `c7f7563d323f42cc8b8b8d287332ed78` |
| 136.6 | 0 | 0 | 0.0 | 0 | `1ea8b2ca32b9456bbdba207a9096d78a` |
| 138.4 | 0 | 0 | 0.0 | 0 | `cbbb29db5ce64483bdb6207fbe2c8d5f` |
| 140.2 | 0 | 0 | 0.0 | 0 | `4a7d063a1522429392a8d3f5395324e3` |
| 141.8 | 0 | 0 | 0.0 | 0 | `6229992ff9054b32b05524ac6fdd07d7` |
| 143.4 | 0 | 0 | 0.0 | 0 | `d9ea29afc525455c9193fc9257f0191f` |
| 145.2 | 0 | 0 | 0.0 | 0 | `b76bad35f7f24b3fb576cb01d78bf630` |
| 147.2 | 0 | 0 | 0.0 | 0 | `ccfb5cd3bb1942a0b5e90b96534e2073` |
| 149.0 | 0 | 0 | 0.0 | 0 | `ecc3a28c09a34ff0a68be42087c13411` |
| 150.8 | 0 | 0 | 0.0 | 0 | `3b65c78fc65c43e2917f7965aa77cb49` |
| 152.8 | 0 | 0 | 0.0 | 0 | `67c451dc61884b009e78eedebba3329a` |
| 154.4 | 0 | 0 | 0.0 | 0 | `2700040ffa19440f9407cc2e41f9c71e` |
| 156.2 | 0 | 0 | 0.0 | 0 | `9da20c5787184793b5d9cb139825c999` |
| 157.6 | 0 | 0 | 0.0 | 0 | `8b5aded6c29848aebab23d160b700103` |
| 159.6 | 0 | 0 | 0.0 | 0 | `73caafa396164ffd84e856080ff09e23` |
| 161.4 | 0 | 0 | 0.0 | 0 | `48ba1a62732f44d6ad29372855783193` |
| 163.2 | 1 | 1 | 0.0 | 1 | `a2c955b5ed284af68c97057a3634ec4e` |
| 165.2 | 1 | 1 | 0.0 | 0 | `c235660e480a447db89f8a6c1cec4f69` |
| 167.2 | 1 | 1 | 0.0 | 0 | `60b4072cce3041c99172586f885ae046` |
| 169.2 | 1 | 1 | 0.0 | 0 | `e9499e1d0f2d46e1961f4f58874e548f` |
| 171.0 | 1 | 1 | 0.0 | 0 | `ca83ef32b05246e79a8bafee397459d7` |
| 172.8 | 1 | 1 | 0.0 | 0 | `4c65fbb2b06944fb8a5886a45933a3c4` |
| 174.8 | 1 | 1 | 0.0 | 0 | `6fae9a3cd8384a49a34bdf5da84ed96d` |
| 176.4 | 1 | 1 | 0.0 | 0 | `25e4bd726ab942fe99bf4dbff24dba15` |
| 178.4 | 1 | 1 | 0.0 | 0 | `72ef38ee74a046888aaac54e9d7dbe60` |
| 180.4 | 1 | 1 | 0.0 | 0 | `f8eaf4a7cc79458ead42c1734477ac44` |
| 182.4 | 1 | 1 | 0.0 | 0 | `c489c4efe1604c94881e726c1625aa5d` |
| 184.2 | 1 | 1 | 0.0 | 0 | `bb620e7f0a114a05abd75ad8d3ac157e` |
| 186.0 | 1 | 1 | 0.0 | 0 | `b26723fd95374773893977cd3a5ada2e` |
| 187.8 | 1 | 1 | 0.0 | 0 | `0b59f0131d4b4f0a94d69a9ded7edaee` |
| 189.8 | 1 | 1 | 0.0 | 0 | `83d5660c8eb24dd2847ee5078258e93e` |
| 191.6 | 1 | 1 | 0.0 | 0 | `545f6d8ea4e74d568221c6cb5dd34575` |
| 193.4 | 1 | 1 | 0.0 | 0 | `928074c7deeb45f39e1b107bd912424f` |
| 195.4 | 1 | 1 | 0.0 | 0 | `96efb8b23981460f9c523e480a3df5e2` |
| 197.4 | 1 | 1 | 0.0 | 0 | `ad81cbd0abab44429b396858bfdbe550` |
| 199.4 | 1 | 1 | 0.0 | 0 | `f68b06bc9dfc4e21867b93171f534c7d` |
| 201.0 | 1 | 1 | 0.0 | 0 | `8b7c938dad4b408eaca67248b9ee2541` |
| 203.0 | 1 | 1 | 0.0 | 0 | `afa817f4f51b4ad189db974d4ecc593c` |
| 205.0 | 1 | 1 | 0.0 | 0 | `a524eccfcee9437293aa66e6615411a8` |
| 207.0 | 1 | 1 | 0.0 | 0 | `7419912c19154903893a4c45967d952d` |
| 209.0 | 1 | 1 | 0.0 | 0 | `6ef62aacb8684e9795b110fc01606156` |
| 210.6 | 1 | 1 | 0.0 | 0 | `63b252855d974535a38aa22aff0dd09f` |
| 212.2 | 1 | 1 | 0.0 | 0 | `53ca1e705c394dcca5984efc97017369` |
| 213.8 | 1 | 1 | 0.0 | 0 | `0a7b4a70a8054c70a3e9048a78ad74f0` |
| 215.6 | 1 | 1 | 0.0 | 0 | `280e15905df346ef9adb1982b8b649c9` |
| 217.4 | 1 | 1 | 0.0 | 0 | `b9ed4e5fd7724b669e378f69fc12d18d` |
| 219.2 | 1 | 1 | 0.0 | 0 | `13356a62e0b540148c61cc51eefa57fe` |
| 221.0 | 1 | 1 | 0.0 | 0 | `c550d4dd95024426bf437336f3fcd759` |
| 223.0 | 1 | 1 | 0.0 | 0 | `d047d8255a6c4cf6a4728d75c21eb728` |
| 225.0 | 1 | 1 | 0.0 | 0 | `5bc134a2b06a49a68d497f98a9bd78ee` |
| 227.0 | 1 | 1 | 0.0 | 0 | `ffae8862931e495db5298288fabec0df` |
| 228.6 | 1 | 1 | 0.0 | 0 | `553e5059adf8487e89d59e4b33658e3f` |
| 230.2 | 1 | 1 | 0.0 | 0 | `5878b3abe3964e19827b35a30433d283` |
| 231.8 | 1 | 1 | 0.0 | 0 | `c9156c1ae7984534aa094ed93f41974c` |
| 233.6 | 1 | 1 | 0.0 | 0 | `ef8bfe47b15443f79a60baa5a4e864d1` |
| 235.6 | 1 | 1 | 0.0 | 0 | `99a70be917d74c0789117e1961a9e905` |
| 237.2 | 1 | 1 | 0.0 | 0 | `64787776b3db4a8abe8123db366922a1` |
| 238.8 | 1 | 1 | 0.0 | 0 | `8c594bbb53464ff4b4ae129a374a045e` |
| 240.8 | 1 | 1 | 0.0 | 0 | `3e0e8f23d6b54f4e95c08217b6fd28c6` |
| 242.4 | 1 | 1 | 0.0 | 0 | `9f6063c73fa64290b0e75284f73a5897` |
| 244.0 | 1 | 1 | 0.0 | 0 | `3d3086b1074f4bcdb2f5e0fd0e62063f` |
| 246.0 | 1 | 1 | 0.0 | 0 | `376f5dd004254d2fb722856fa4d33cf6` |
| 247.4 | 1 | 1 | 0.0 | 0 | `ffed4d31ca5f492cb8650397eae19617` |
| 249.0 | 1 | 1 | 0.0 | 0 | `b001f81017cf4dbda2334b49f98136b9` |
| 250.6 | 1 | 1 | 0.0 | 0 | `62e27a253efd4cc1a91f76c45b8779db` |
| 252.2 | 1 | 1 | 0.0 | 0 | `0ff1b208ddc4419a92643edac51d770f` |
| 253.8 | 1 | 1 | 0.0 | 0 | `7177135ef35240bfa6010cedc7e54364` |
| 255.2 | 1 | 1 | 0.0 | 0 | `99b1cf29743f43ffa5ecbdf2b2e29603` |
| 257.0 | 1 | 1 | 0.0 | 0 | `400ec2f372934ecba38d860e4049d1af` |
| 258.8 | 1 | 1 | 0.0 | 0 | `0400ce7730224ba28c9a4b0df8fec67c` |
| 260.6 | 1 | 1 | 0.0 | 0 | `5a0ec41fe0d748ffa818bca0eeed17e5` |
| 262.6 | 1 | 1 | 0.0 | 0 | `01bcba2b385c4e9db8b019ee03754563` |
| 264.6 | 1 | 1 | 0.0 | 0 | `f99d622f87cc4161b0b900b720a9b80e` |
| 266.0 | 1 | 1 | 0.0 | 0 | `a212ff230a1047b4923e3e1caf2cdd4f` |
| 268.0 | 1 | 1 | 0.0 | 0 | `2e6d6777e9b444e4970da6f6ac75417b` |
| 270.0 | 1 | 1 | 0.0 | 0 | `ce7ada8d552e4b2a8e6a0d06c018f2a2` |
| 272.0 | 1 | 1 | 0.0 | 0 | `38a97b4b4e4e405d9a659babf2257e50` |
| 274.0 | 1 | 1 | 0.0 | 0 | `c26f12c2e8dc4128a00134b34873cb21` |
| 275.6 | 1 | 1 | 0.0 | 0 | `c60f60cdfbad412ea2be78654659ad2e` |
| 277.2 | 1 | 1 | 0.0 | 0 | `9ee3e8ea9c7c47289a4ee57bf619a184` |
| 278.8 | 1 | 1 | 0.0 | 0 | `3893945e0b9e48b7a05eab35088322fe` |
| 280.2 | 1 | 1 | 0.0 | 0 | `d4e25a88b05d4f91a2626984a393f419` |
| 281.6 | 1 | 1 | 0.0 | 0 | `22b1aeb2161847ffbfb5643ffa130102` |
| 283.4 | 1 | 1 | 0.0 | 0 | `4df91432197a4686ae242bf473cce903` |
| 285.4 | 1 | 1 | 0.0 | 0 | `c8c7435a906b410b999a14dc6ded7d5b` |
| 287.2 | 1 | 1 | 0.0 | 0 | `96f8a9f1cf7a490e8542e614361be94c` |
| 289.0 | 1 | 1 | 0.0 | 0 | `ae1b20cf80214ee48abaf651b456564d` |
| 290.8 | 1 | 1 | 0.0 | 0 | `9689caea974245e9838e3b9f44031de1` |
| 292.4 | 1 | 1 | 0.0 | 0 | `3bdb4c3c42d54e2eacff01329793e5da` |
| 294.0 | 1 | 1 | 0.0 | 0 | `8b9be84e51b7401ca8b7fe23c679dab3` |
| 295.4 | 1 | 1 | 0.0 | 0 | `6fb6f40c5b70419682447f3bd04576b8` |
| 297.2 | 1 | 1 | 0.0 | 0 | `e390d3f4308448d6982e7fc0801a5b4a` |
| 299.0 | 1 | 1 | 0.0 | 0 | `26d8ce8fe5b94ca69a27746e066ea16a` |
| 300.0 | 1 | 1 | 0.0 | 0 | `46c82aefa52c475884aa5fe26377577a` |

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
| CPU | 609 | 0.23384307710332866 / 0.4680739579926012 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 60 | 0 / 0 | 0 | 0 | 29.0 | 0 |
| 30.0–60.0 | 61 | 0 / 0 | 299 | 9 | 31.0 | 0 |
| 60.0–90.0 | 62 | 0 / 0 | 112 | 0 | 29.0 | 0 |
| 90.0–120.0 | 64 | 0 / 0 | 43 | 0 | 31.0 | 0 |
| 120.0–150.0 | 59 | 0 / 0 | 42 | 0 | 29.0 | 0 |
| 150.0–180.0 | 65 | 0 / 0 | 30 | 3 | 29.0 | 0 |
| 180.0–210.0 | 59 | 0 / 0 | 461 | 12 | 31.0 | 0 |
| 210.0–240.0 | 57 | 0 / 0 | 520 | 16 | 30.0 | 0 |
| 240.0–270.0 | 61 | 0 / 0 | 69 | 1 | 30.0 | 0 |
| 270.0–300.0 | 61 | 0 / 0 | 197 | 6 | 30.0 | 0 |
| 300.0–329.6688846809993 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `85ff9745d13c48f8b6d047e5955a0c28` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `865bd031d0c24b4a86776be6cba80271` |
| 3.8 | 4 | 4 | 0.006666666666666667 | 2 | `c6fd7897e3794621b514650e08a5430e` |
| 5.8 | 6 | 6 | 0.01 | 2 | `3101d3a0dad94c7d91d5eeead96adb6f` |
| 7.8 | 8 | 8 | 0.013333333333333334 | 2 | `2988a4bfcf234ba1af2a16d559ed7f9b` |
| 9.2 | 9 | 9 | 0.015 | 1 | `f36901a3e8fa4534ab5cb89918099512` |
| 10.6 | 10 | 10 | 0.016666666666666666 | 1 | `90e6c1236b7d444b8621166199af039e` |
| 12.6 | 12 | 12 | 0.02 | 2 | `019b83ff38154638b04e3f73bcbf10bb` |
| 14.0 | 14 | 14 | 0.023333333333333334 | 2 | `c6defaef6e81431bbda4bf7aa78bf2ee` |
| 16.0 | 16 | 16 | 0.02666666666666667 | 2 | `7d692876d3b4436ebb64720d7fa67a13` |
| 17.8 | 18 | 18 | 0.03 | 2 | `08160b9c47d94202b6cc714568c10603` |
| 19.6 | 19 | 19 | 0.03166666666666667 | 1 | `897ae77af35d4ba2b867c9e590e45b2c` |
| 21.4 | 21 | 21 | 0.035 | 2 | `c5bc4984f14649b18782074db666fef1` |
| 22.6 | 22 | 22 | 0.03666666666666667 | 1 | `c3f56270f3694b82b84d7550bc297814` |
| 24.2 | 24 | 24 | 0.04 | 2 | `979bfc2e55ae4da183a686d2971fba61` |
| 25.8 | 26 | 26 | 0.043333333333333335 | 2 | `7c93d411ded847fd87e8402e35c5790a` |
| 27.6 | 27 | 27 | 0.045 | 1 | `4806ae4dbfbf45e7a3af34c7695bc437` |
| 29.6 | 29 | 29 | 0.04833333333333333 | 2 | `8922b0a13f8248bea7b20cd2588c8f1c` |
| 31.4 | 31 | 31 | 0.051666666666666666 | 2 | `204005becf8a430e8846ebf77d077d08` |
| 33.0 | 33 | 33 | 0.055 | 2 | `853b61a3191047acbfb0bf99a8c03573` |
| 34.8 | 34 | 34 | 0.056666666666666664 | 1 | `9fe591223ab04782ac470f50fc910efe` |
| 36.2 | 36 | 36 | 0.06 | 2 | `b368eb5981fb4b3cb8c2c216a5d0dc0c` |
| 38.2 | 38 | 38 | 0.06333333333333334 | 2 | `f37ed1b451294dbeaa1be27dc54af63d` |
| 39.8 | 40 | 40 | 0.06666666666666667 | 2 | `da4462dd4cb441409c98e777ac890d6d` |
| 41.6 | 41 | 41 | 0.06833333333333333 | 1 | `3214cfa8ee9b435ab8a6db7ca28cf77c` |
| 43.6 | 43 | 43 | 0.07166666666666667 | 2 | `1b2d0ee87ef845a0957275f2afade31a` |
| 45.2 | 45 | 45 | 0.075 | 2 | `129928c18e334ae3b661158bde21adcb` |
| 47.2 | 47 | 47 | 0.07833333333333334 | 2 | `d72440ea20f74a1687103a075b9df777` |
| 49.2 | 49 | 49 | 0.08166666666666667 | 2 | `b0786b0ee77e49c7a767f822ed3b2e98` |
| 51.0 | 51 | 51 | 0.085 | 2 | `8aaf26661f3e40728ece43eca2ec0413` |
| 52.6 | 52 | 52 | 0.08666666666666667 | 1 | `20dcd921251246fca9f8b313e8ed1555` |
| 54.2 | 54 | 54 | 0.09 | 2 | `eee9e644a09c4e2a8a53f035f21f9a15` |
| 56.2 | 56 | 56 | 0.09333333333333334 | 2 | `5f2c89682e704c6c8b2ea6ad88d7fae9` |
| 58.0 | 58 | 58 | 0.09666666666666666 | 2 | `e85a1ac8b2c843c6ac717533af9123b8` |
| 59.8 | 60 | 60 | 0.1 | 2 | `841a3f14c30c4dbaa98072c8bd88557d` |
| 61.6 | 61 | 61 | 0.10166666666666667 | 1 | `0f3efe44e5ef4506a3ed84a1b136984c` |
| 63.6 | 63 | 63 | 0.105 | 2 | `58a70a197ad64f3081ae8a5e15b3a897` |
| 64.6 | 64 | 64 | 0.10666666666666667 | 1 | `013342f5a79b4e859fa3cc2693c19068` |
| 66.6 | 66 | 66 | 0.11 | 2 | `8f41a1fa21504daaaecd458c4e19c26a` |
| 68.6 | 68 | 68 | 0.11333333333333333 | 2 | `43accc4be85d47d5814a9c5f3ee8497a` |
| 70.6 | 70 | 70 | 0.11666666666666667 | 2 | `601fef54681347a4b8d77d9bf6b57e79` |
| 72.4 | 72 | 72 | 0.12 | 2 | `2da07dd7c3b74b7fa2f3771976a85f78` |
| 74.0 | 74 | 74 | 0.12333333333333334 | 2 | `d0c821fc00e349fe947a91793d3aed01` |
| 75.8 | 76 | 76 | 0.12666666666666668 | 2 | `e0d1dfa9efc74938877407a28d4d1850` |
| 77.8 | 77 | 77 | 0.12833333333333333 | 1 | `fb124d176a2c4ee7a70b1e75bb39343f` |
| 79.6 | 79 | 79 | 0.13166666666666665 | 2 | `6a21990281de4d94884af1ad552e1b71` |
| 81.6 | 81 | 81 | 0.135 | 2 | `bc23b243f99943c386de18dcf517ea08` |
| 83.2 | 83 | 83 | 0.13833333333333334 | 2 | `0dbfc9766d6a475f8c225dfcf1ece943` |
| 85.0 | 85 | 85 | 0.14166666666666666 | 2 | `40eed6618fd84b4ebd34f20b6cfc1b56` |
| 87.0 | 87 | 87 | 0.145 | 2 | `0b66dcf534df42d5867511c127bef52e` |
| 88.8 | 89 | 89 | 0.14833333333333334 | 2 | `8023c44df57d49dc8778657c98d39cbb` |
| 90.8 | 91 | 91 | 0.15166666666666667 | 2 | `fee668766b1349d4ac7b7a5bcbb9deec` |
| 92.4 | 92 | 92 | 0.15333333333333332 | 1 | `f0131afe85484198adcdd341f30fc453` |
| 94.4 | 94 | 94 | 0.15666666666666668 | 2 | `d8aa16b8cb5f4a0497db8b5247eb7b33` |
| 96.4 | 96 | 96 | 0.16 | 2 | `1ea41ec2483948d3ae6f94b2498c0e77` |
| 98.4 | 98 | 98 | 0.16333333333333333 | 2 | `5c00118fba04484db0d2862642d5caa8` |
| 100.2 | 100 | 100 | 0.16666666666666666 | 2 | `647030c3caaf4694a87374672d83fcd3` |
| 101.4 | 101 | 101 | 0.16833333333333333 | 1 | `15c3377055114667bd9c3ff55fd9a098` |
| 103.4 | 103 | 103 | 0.17166666666666666 | 2 | `f368e8500a544d259f197803e770e78b` |
| 105.0 | 105 | 105 | 0.175 | 2 | `87579d983fac4c70b858aa248c7e2525` |
| 106.6 | 106 | 106 | 0.17666666666666667 | 1 | `578e4343c093493bb7f8338706e026fb` |
| 108.4 | 108 | 108 | 0.18 | 2 | `111d49848a0a4efb82d989cfebc93404` |
| 110.4 | 110 | 110 | 0.18333333333333332 | 2 | `d359126b1e3842538dec2c765d22a069` |
| 112.4 | 112 | 112 | 0.18666666666666668 | 2 | `d9631848566c45779e83fbcd9d9e2041` |
| 114.2 | 114 | 114 | 0.19 | 2 | `d68234636a4b4145a2bb9fb89e123500` |
| 116.0 | 116 | 116 | 0.19333333333333333 | 2 | `486ff7af7bd44a36802f8b4bccad856f` |
| 117.8 | 118 | 118 | 0.19666666666666666 | 2 | `09c9a70ae30e43f6945d0c7eb01f725b` |
| 119.8 | 120 | 120 | 0.2 | 2 | `e203caaf3eae45d0a780b1cc677602ba` |
| 121.4 | 121 | 121 | 0.20166666666666666 | 1 | `16d8983be92a433d8c798025b3ec29d8` |
| 123.4 | 123 | 123 | 0.205 | 2 | `b00f4772dddb4a2a8da776e942f79b98` |
| 125.4 | 125 | 125 | 0.20833333333333334 | 2 | `74dc0789b1de43d0b1c9c131d9736558` |
| 127.0 | 127 | 127 | 0.21166666666666667 | 2 | `86f04fbb269f40f0a3f651edcda07912` |
| 128.8 | 129 | 129 | 0.215 | 2 | `536e9803da064ad3bd8f9a67a0055530` |
| 130.4 | 130 | 130 | 0.21666666666666667 | 1 | `3a389f32faa04fcd8c2aa13596a5dda9` |
| 132.4 | 132 | 132 | 0.22 | 2 | `08619f79a1bc4cb68ddff58416b8c7f8` |
| 134.2 | 134 | 134 | 0.22333333333333333 | 2 | `8f7eb7ee5b1d4cde89aa92db128aeec7` |
| 135.8 | 136 | 136 | 0.22666666666666666 | 2 | `c00fdba180f34a29a68409edd98c4f5a` |
| 137.6 | 137 | 137 | 0.22833333333333333 | 1 | `60bb605a673047939f3a071f7202f3af` |
| 139.2 | 139 | 139 | 0.23166666666666666 | 2 | `3278ac0f395d4b88a7c1adb97b5cda4f` |
| 140.8 | 141 | 141 | 0.235 | 2 | `48fa9c8fc1a6430abc6dfda1d1764c22` |
| 142.8 | 143 | 143 | 0.23833333333333334 | 2 | `33730242c0cd4c4c8146dfa66d9094a6` |
| 144.6 | 144 | 144 | 0.24 | 1 | `530542a89d4343198178d01f1d1a4d2a` |
| 146.0 | 146 | 146 | 0.24333333333333335 | 2 | `75c3577ebaad4ca1863ba54daaf27067` |
| 147.8 | 148 | 148 | 0.24666666666666667 | 2 | `a319814b0a074527a3dd71891945172c` |
| 149.0 | 149 | 149 | 0.24833333333333332 | 1 | `a8b10662d2364330bb83080d375e5e5b` |
| 151.0 | 151 | 151 | 0.25166666666666665 | 2 | `2c344870b23b4deeb0c9eb3a796a5ffe` |
| 152.8 | 153 | 153 | 0.255 | 2 | `b317dd9db6f84228a1c6d2791a264524` |
| 154.8 | 155 | 155 | 0.25833333333333336 | 2 | `9294a93099b74ea8978db3be57f58994` |
| 156.8 | 157 | 157 | 0.26166666666666666 | 2 | `722fdb38a9cb4695abca171932d2ae48` |
| 158.4 | 158 | 158 | 0.2633333333333333 | 1 | `6b70cbc09f2e4261af17010f5c3ef2ff` |
| 160.4 | 160 | 160 | 0.26666666666666666 | 2 | `cf9692c29b0a4cb9b8d2402c507b581b` |
| 162.2 | 162 | 162 | 0.27 | 2 | `e96bddf031914b5c9d235ccb3e9f51ce` |
| 164.2 | 164 | 164 | 0.2733333333333333 | 2 | `aaec35056bbe4f0a8c7bc3bd5526eee1` |
| 166.0 | 166 | 166 | 0.27666666666666667 | 2 | `e13ab279600543b09fe117427be72eb2` |
| 167.4 | 167 | 167 | 0.2783333333333333 | 1 | `09ce60996b164dbabdd144762d68837b` |
| 169.4 | 169 | 169 | 0.2816666666666667 | 2 | `a604f7a9b22141d6bc4cd1a06ac8b54b` |
| 171.4 | 171 | 171 | 0.285 | 2 | `354b34353aed4c8887ef153e15505220` |
| 173.2 | 173 | 173 | 0.28833333333333333 | 2 | `aa7af2bf388d4154afe144945527e5e3` |
| 174.8 | 174 | 174 | 0.29 | 1 | `78bf6cc267c3488e83d062286fb174bd` |
| 176.2 | 176 | 176 | 0.29333333333333333 | 2 | `15721cef5ad44ee8a0113c4ad1300b04` |
| 178.2 | 178 | 178 | 0.2966666666666667 | 2 | `e470b44a26ec4c85b65ce68ca65adbb3` |
| 180.2 | 180 | 180 | 0.3 | 2 | `59b784a70dbf4b68a85933ed1c767f90` |
| 182.2 | 182 | 182 | 0.30333333333333334 | 2 | `b037443b81294c0f81dd4ae3f033e78f` |
| 184.0 | 184 | 184 | 0.30666666666666664 | 2 | `d508d47bfb704ace8c76f08f76a5316c` |
| 185.2 | 185 | 185 | 0.30833333333333335 | 1 | `6d7d0fe32d0f441a8671b3d699ff4fb2` |
| 187.0 | 187 | 187 | 0.31166666666666665 | 2 | `6fe5f4ed30764daea3953e2a3267db6b` |
| 188.4 | 188 | 188 | 0.31333333333333335 | 1 | `88bf2bff7f3348ebb2615fb9fe553bea` |
| 190.2 | 190 | 190 | 0.31666666666666665 | 2 | `b58ffd55964d417c9dbf3beb542b9ebf` |
| 192.0 | 192 | 192 | 0.32 | 2 | `5245d400e3404a5794795ae824eae945` |
| 194.0 | 194 | 194 | 0.3233333333333333 | 2 | `5a88d16a32e14b5880a7ed2230e7ba6a` |
| 195.4 | 195 | 195 | 0.325 | 1 | `5885464c50fc481ea595db97a12a0e8f` |
| 197.4 | 197 | 197 | 0.3283333333333333 | 2 | `240dab8f6cfe4812bedba4e634be10d4` |
| 199.4 | 199 | 199 | 0.33166666666666667 | 2 | `c42c332c405347c6971306f784c1f04e` |
| 201.4 | 201 | 201 | 0.335 | 2 | `f20add3bbaae4defabbfd9f1d354496f` |
| 203.0 | 203 | 203 | 0.3383333333333333 | 2 | `d8dbd058a4214ce58b1114761c556da7` |
| 204.6 | 204 | 204 | 0.34 | 1 | `96a951be993d46f882420d27d445c5e1` |
| 206.2 | 206 | 206 | 0.3433333333333333 | 2 | `b722f16f271a4875b260869f93f5f921` |
| 207.8 | 207 | 207 | 0.345 | 1 | `985a013df6534ebaaf63b52591a88d42` |
| 209.2 | 209 | 209 | 0.34833333333333333 | 2 | `99286ba9012f4bdcb95a3b00a612776f` |
| 211.0 | 211 | 211 | 0.3516666666666667 | 2 | `bc0cebb5335a4f3d8f2bc270e130ac0e` |
| 212.6 | 212 | 212 | 0.35333333333333333 | 1 | `3156671eee7b43dfabe1cab5bf999283` |
| 214.2 | 214 | 214 | 0.3566666666666667 | 2 | `a05607cdcba040799a1fcc9f8717d8d8` |
| 216.2 | 216 | 216 | 0.36 | 2 | `1dd836e1a1bb40ed98920d3f8a8c197a` |
| 217.8 | 217 | 217 | 0.3616666666666667 | 1 | `311f8c7337a64fa0b063c3de973b7be8` |
| 219.2 | 219 | 219 | 0.365 | 2 | `84e5b09ec4714069a8489cfcbb3f9d37` |
| 220.8 | 220 | 220 | 0.36666666666666664 | 1 | `8dfd04160e6c485eafdc5de264e8613d` |
| 222.2 | 222 | 222 | 0.37 | 2 | `6399cc0650424c50bd6c5417142507a0` |
| 223.6 | 223 | 223 | 0.37166666666666665 | 1 | `0a66fcfca0144eefa29bf1ec1a658760` |
| 225.2 | 225 | 225 | 0.375 | 2 | `c7c9a482c9e94ce99b5b0c26cd468051` |
| 227.0 | 227 | 227 | 0.37833333333333335 | 2 | `7d39d0ee26624e4da9f768f9a0cec676` |
| 228.8 | 229 | 229 | 0.38166666666666665 | 2 | `e5d4dd9ec04c4cff8f8f7efdd40d017d` |
| 230.6 | 230 | 230 | 0.38333333333333336 | 1 | `2777dc5e2b824cb690f8fe4e354f403e` |
| 232.2 | 232 | 232 | 0.38666666666666666 | 2 | `e13810d13c9f4f3c90bced94916e5843` |
| 233.6 | 233 | 233 | 0.3883333333333333 | 1 | `ceff67c342c344acaeab24b99f2d8701` |
| 235.4 | 235 | 235 | 0.39166666666666666 | 2 | `294c27891b47458b81b13628cffa5cc3` |
| 237.4 | 237 | 237 | 0.395 | 2 | `b74de87fade14370890861b7ffce2fdc` |
| 239.2 | 239 | 239 | 0.3983333333333333 | 2 | `e988302e573c4960bbf905a4d97307bc` |
| 241.0 | 241 | 241 | 0.40166666666666667 | 2 | `317551d8333e4049880d1e6310af810a` |
| 242.6 | 242 | 242 | 0.4033333333333333 | 1 | `965b5730fed34f7dbbc78ce4544ba539` |
| 244.4 | 244 | 244 | 0.4066666666666667 | 2 | `f8fa1a63214f4c8ba46f070d9ed59890` |
| 246.4 | 246 | 246 | 0.41 | 2 | `6c5d721b785247609897dd116c9ff910` |
| 248.4 | 248 | 248 | 0.41333333333333333 | 2 | `ce00be23553241469f85f779315fbef5` |
| 250.4 | 250 | 250 | 0.4166666666666667 | 2 | `674ec400219a4faca4ee6485f48ec795` |
| 251.8 | 252 | 252 | 0.42 | 2 | `fb9070bd26ef4e1fb7d79f74da19b494` |
| 253.8 | 254 | 254 | 0.42333333333333334 | 2 | `82fc412c2f504c138e6747882bb51309` |
| 255.8 | 256 | 256 | 0.4266666666666667 | 2 | `1af58409eca044ef8686bf40c15dedb7` |
| 257.6 | 257 | 257 | 0.42833333333333334 | 1 | `1548a17215824b419265ecb8fcda0840` |
| 259.2 | 259 | 259 | 0.43166666666666664 | 2 | `52d8ca3c592d4469b05cd2dab2194108` |
| 260.6 | 260 | 260 | 0.43333333333333335 | 1 | `647337db917a411b9987bf192f45028a` |
| 262.0 | 262 | 262 | 0.43666666666666665 | 2 | `dcf62531bd38499390264172e8f4e800` |
| 263.8 | 264 | 264 | 0.44 | 2 | `4d9844e2131c4dae8d3b6171d7669c52` |
| 265.6 | 265 | 265 | 0.44166666666666665 | 1 | `4e362fda24854352af4ac4118d85613b` |
| 267.4 | 267 | 267 | 0.445 | 2 | `0a4fe798dbed4433a128a66f04fea2c4` |
| 269.2 | 269 | 269 | 0.4483333333333333 | 2 | `e356b3d744f64797b3cf954b250d86fe` |
| 270.6 | 270 | 270 | 0.45 | 1 | `9c45784d2e9545d28db65c0c63b3dbb5` |
| 272.6 | 272 | 272 | 0.4533333333333333 | 2 | `e4db568f5a8a41468c77080aba49f152` |
| 274.4 | 274 | 274 | 0.45666666666666667 | 2 | `fce2a5aefed94b5d9ad765a513bedb4d` |
| 276.0 | 276 | 276 | 0.46 | 2 | `2e23c8a144fd4a87ab9a999a44f13547` |
| 277.8 | 278 | 278 | 0.4633333333333333 | 2 | `9bcab1a5b0e044e4b3d9e1a9a144fb6a` |
| 279.6 | 279 | 279 | 0.465 | 1 | `20f211032a2d4a39920392b62b2a5b79` |
| 280.8 | 281 | 281 | 0.4683333333333333 | 2 | `fcbc1f6bc26d432eb9c4d8d3fb13fe0e` |
| 282.8 | 283 | 283 | 0.4716666666666667 | 2 | `2a7ee772dba540178831b42afc45e77a` |
| 284.8 | 285 | 285 | 0.475 | 2 | `e8fe662f612845e5a2e0ef8ed4db98c9` |
| 286.8 | 287 | 287 | 0.47833333333333333 | 2 | `9a6d4fbff04449c5bb01a3a70928bf40` |
| 288.2 | 288 | 288 | 0.48 | 1 | `d9b2649aef6d47f9862d88e3f54f4a9c` |
| 290.2 | 290 | 290 | 0.48333333333333334 | 2 | `7905a3c275024754b9ff22c645fb58b3` |
| 291.8 | 292 | 292 | 0.4866666666666667 | 2 | `63fb3d32a98b4371b8a3a446d88c743a` |
| 293.8 | 294 | 294 | 0.49 | 2 | `ce0c7301c1fc4ab9bebc0cfb429c8737` |
| 295.6 | 295 | 295 | 0.49166666666666664 | 1 | `c56493b676044552b72875f59cd7f919` |
| 297.0 | 297 | 297 | 0.495 | 2 | `4829289d317d4a17b76d2bba061967e2` |
| 298.8 | 299 | 299 | 0.49833333333333335 | 2 | `cdc0b194947e44c58ec106b33fada330` |
| 300.0 | 299 | 299 | 0.49833333333333335 | 0 | `3ccaf676c09d496d87e74251e99d8067` |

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
| CPU | 1205 | 0.10964722437744225 / 0.12531107000540942 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 121 | 0 / 0 | 461 | 2 | 14.0 | 0 |
| 30.0–60.0 | 112 | 0 / 0 | 15 | 2 | -7.0 | 0 |
| 60.0–90.0 | 123 | 0 / 0 | 1479 | 4 | 9.0 | 0 |
| 90.0–120.0 | 119 | 0 / 0 | 1560 | 2 | 36.0 | 0 |
| 120.0–150.0 | 122 | 0 / 0 | 7 | 0 | 0.0 | 0 |
| 150.0–180.0 | 130 | 0 / 0 | 13 | 0 | -30.0 | 0 |
| 180.0–210.0 | 117 | 0 / 0 | 10 | 0 | 13.0 | 0 |
| 210.0–240.0 | 123 | 0 / 0 | 7 | 0 | 23.0 | 0 |
| 240.0–270.0 | 121 | 0 / 0 | 5 | 0 | 0.0 | 0 |
| 270.0–300.0 | 117 | 0 / 0 | 60 | 2 | -14.0 | 0 |
| 300.0–300.35834986799455 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `8d99a556910e4bb3a14d49fec9b81b7c` |
| 1.4 | 0 | 0 | 0.0 | 0 | `882f51b066b3405e97c9e77dd39d5274` |
| 2.4 | 0 | 0 | 0.0 | 0 | `e9750af35f524668a2a0d3bc19edfb98` |
| 3.4 | 0 | 0 | 0.0 | 0 | `5df85832a2ff4564a4be33a5e648923a` |
| 4.4 | 0 | 0 | 0.0 | 0 | `ef5dd7b8eb634420b4a025df80550043` |
| 5.6 | 0 | 0 | 0.0 | 0 | `7dcda335697b42b5995e7d3ee742e1b6` |
| 6.6 | 0 | 0 | 0.0 | 0 | `1c9990b1821a4aeea16eafcc462fadd0` |
| 7.6 | 0 | 0 | 0.0 | 0 | `11d08faf37e84e6aa6d07134087e6d6e` |
| 8.6 | 0 | 0 | 0.0 | 0 | `bc98bbc22fd845e5b88edafcfafa2430` |
| 9.8 | 5 | 5 | 0.006402048655569782 | 5 | `00dc246377fd4a839f3cd43fb1c49d2d` |
| 10.8 | 11 | 11 | 0.014084507042253521 | 6 | `4a4cb9f8cda34b82ab3eb087f10c060c` |
| 11.8 | 17 | 17 | 0.02176696542893726 | 6 | `4b6f8d33ee9e408e88c9be319a387d64` |
| 12.8 | 23 | 23 | 0.029449423815621 | 6 | `e73cbae7bdff428181fd46967a1f6b63` |
| 14.0 | 30 | 30 | 0.03841229193341869 | 7 | `3216918a4050471eabea62570eab7781` |
| 15.0 | 36 | 36 | 0.046094750320102434 | 6 | `e77ec86d34f24047b49fd5fe8fac4276` |
| 16.0 | 42 | 42 | 0.05377720870678617 | 6 | `fcce548b0dde468b912b8d5a3577494f` |
| 17.0 | 46 | 46 | 0.058898847631242 | 4 | `176d7b534b6c42ed818061c01a845ca0` |
| 18.4 | 3 | 46 | 0.058898847631242 | -43 | `83a2a50ac49b40828dd9d59b7e4e908e` |
| 19.4 | 9 | 46 | 0.058898847631242 | 6 | `a5e18db1a4b14d278f1a87ed6478f0ae` |
| 20.4 | 15 | 46 | 0.058898847631242 | 6 | `36a7f01411b543a69a7d3afc8d94ac01` |
| 21.4 | 21 | 46 | 0.058898847631242 | 6 | `d74f04cb27fe45359908dfd4e93d16b4` |
| 22.6 | 28 | 46 | 0.058898847631242 | 7 | `529260eee561487cacd27ec753b7423d` |
| 23.8 | 35 | 46 | 0.058898847631242 | 7 | `cd88fd99916d496d9df04900a9252881` |
| 24.8 | 41 | 46 | 0.058898847631242 | 6 | `e24c511ebc4d49358961f8ea75aca3fb` |
| 25.8 | 46 | 46 | 0.058898847631242 | 5 | `194c8244f6774f638b68099a450663fd` |
| 26.8 | 46 | 46 | 0.058898847631242 | 0 | `9fc0c8bfd6c041f68a4eef470f2e279b` |
| 28.0 | 2 | 46 | 0.058898847631242 | -44 | `dde643208aba4bd8a2e229c6780052b0` |
| 29.0 | 8 | 46 | 0.058898847631242 | 6 | `db2952154d5c4d3cbcd237c9efb35522` |
| 30.0 | 14 | 46 | 0.058898847631242 | 6 | `e3f385ac09ab462f8e02dcbf794d6ee0` |
| 31.0 | 20 | 46 | 0.058898847631242 | 6 | `7f8ac8205cf54a618a19bf88485bb8b2` |
| 32.2 | 27 | 46 | 0.058898847631242 | 7 | `82256c8303fd4b6aa3b06088e86cc9df` |
| 33.4 | 35 | 46 | 0.058898847631242 | 8 | `3db5fde77c334bf9b020d7faeb31bad3` |
| 34.6 | 41 | 46 | 0.058898847631242 | 6 | `9f7130fb24614c1c8d17dea82764ec00` |
| 35.6 | 46 | 46 | 0.058898847631242 | 5 | `73d3514d0f21416f8c32bc5c78d360e1` |
| 36.6 | 46 | 46 | 0.058898847631242 | 0 | `ca453310fc6f4995964a0215b9079874` |
| 37.8 | 0 | 46 | 0.058898847631242 | -46 | `c63fd0211819435ca330bf7cf646aae4` |
| 38.8 | 6 | 46 | 0.058898847631242 | 6 | `d1fe5ccaf0d941d698e0926f7d96b7e9` |
| 40.0 | 13 | 46 | 0.058898847631242 | 7 | `e742d7d6790e40dd836d6ae6ba0be680` |
| 41.0 | 19 | 46 | 0.058898847631242 | 6 | `fc05aad6a304446a9ce265c073f5c210` |
| 42.0 | 25 | 46 | 0.058898847631242 | 6 | `2638f95bd44445488e5a7b037498e4aa` |
| 43.0 | 31 | 46 | 0.058898847631242 | 6 | `b063864aec4447029b4a3c75b076cc72` |
| 44.2 | 38 | 46 | 0.058898847631242 | 7 | `14d5812fb7394c31b207fe0411f5751e` |
| 45.4 | 46 | 46 | 0.058898847631242 | 8 | `6b9052db564f49eeae0c0780029ed6af` |
| 46.4 | 46 | 46 | 0.058898847631242 | 0 | `a726de3679fa450b962a25ec02915024` |
| 47.4 | 46 | 46 | 0.058898847631242 | 0 | `a3546dd441824ed982aecc077f838103` |
| 48.6 | 4 | 46 | 0.058898847631242 | -42 | `fd61d59476f64c4c9ea89495121ce3c9` |
| 49.8 | 11 | 46 | 0.058898847631242 | 7 | `53ca70262876463fb440f94a9b207f86` |
| 50.8 | 17 | 46 | 0.058898847631242 | 6 | `238b37935a4349b09c38eda2ed314d99` |
| 51.8 | 23 | 46 | 0.058898847631242 | 6 | `755939cc16594d2a8a50841efd13f5f9` |
| 52.8 | 29 | 46 | 0.058898847631242 | 6 | `aaf85d5f27364af8abc3f629ff10c7cd` |
| 54.0 | 36 | 46 | 0.058898847631242 | 7 | `99fa5b21b13d4440abffb4ec893f50cb` |
| 55.0 | 42 | 46 | 0.058898847631242 | 6 | `b709c1d341ce4f58a102eaadaf099ef9` |
| 56.0 | 46 | 46 | 0.058898847631242 | 4 | `d2b0901c7731479bbe405acba51c86af` |
| 57.2 | 46 | 46 | 0.058898847631242 | 0 | `29bf4d3318ba42e69f568c8b915a3d40` |
| 58.2 | 46 | 46 | 0.058898847631242 | 0 | `3d5984bd6a6047dca0cd1e8765979e45` |
| 59.2 | 1 | 46 | 0.058898847631242 | -45 | `cfd21dfd10a44165b5a179b05e8dbea3` |
| 60.2 | 8 | 46 | 0.058898847631242 | 7 | `02ec3ff943a24a7ebde8dc4a13faa56c` |
| 61.4 | 14 | 46 | 0.058898847631242 | 6 | `e146fa9bfd6e4f7e989e829665f784de` |
| 62.4 | 20 | 46 | 0.058898847631242 | 6 | `fa335559b8d64c949d77bf93668c0701` |
| 63.4 | 26 | 46 | 0.058898847631242 | 6 | `34c1583c955b44f59e780aaceabe263a` |
| 64.4 | 32 | 46 | 0.058898847631242 | 6 | `6e195d0e543945d1bc33fc843345f47b` |
| 65.6 | 39 | 46 | 0.058898847631242 | 7 | `b0717c9c51124f50a396d2b2db94d4fb` |
| 66.6 | 45 | 46 | 0.058898847631242 | 6 | `9995d2403dc24a54b7318ccfcbc99f28` |
| 67.6 | 46 | 46 | 0.058898847631242 | 1 | `f4e980a081a94235bb2b5a033c3d7500` |
| 68.8 | 46 | 46 | 0.058898847631242 | 0 | `a5c8b06d447a4473890c597b67f8fc31` |
| 69.8 | 3 | 46 | 0.058898847631242 | -43 | `16340b3957a540b4a02471b3b781194e` |
| 70.8 | 9 | 46 | 0.058898847631242 | 6 | `1fd0426f605443bd877e24515c354ba3` |
| 71.8 | 15 | 46 | 0.058898847631242 | 6 | `a35ce1212baa4501b33684b7f20e10ed` |
| 72.8 | 21 | 46 | 0.058898847631242 | 6 | `ce528f6d297b46e1af05dc7810fc4c33` |
| 74.0 | 28 | 46 | 0.058898847631242 | 7 | `77af4f5b89a14769b49cab828ec02643` |
| 75.0 | 34 | 46 | 0.058898847631242 | 6 | `046685d6e2d1492ba258dd3d148671bc` |
| 76.0 | 40 | 46 | 0.058898847631242 | 6 | `7474e3e80c8143829369b0956fcbb92a` |
| 77.2 | 46 | 46 | 0.058898847631242 | 6 | `dcc7fe26cb804b49b6517200d20d977f` |
| 78.4 | 46 | 46 | 0.058898847631242 | 0 | `d1594496c4d94b3fabcae331b7fdb9ce` |
| 79.4 | 4 | 46 | 0.058898847631242 | -42 | `4d021bc675ec419298c2feb1c74a64e9` |
| 80.4 | 10 | 46 | 0.058898847631242 | 6 | `8004369e278a4e8c8dca0de5f8e100a1` |
| 81.4 | 16 | 46 | 0.058898847631242 | 6 | `e4b555744bdb4d88bbd4382fac532318` |
| 82.4 | 23 | 46 | 0.058898847631242 | 7 | `5e9519e144d747c89f44d43389c9a98b` |
| 83.6 | 29 | 46 | 0.058898847631242 | 6 | `92ebe22d1f964ccabd566fa3391ca99f` |
| 84.6 | 35 | 46 | 0.058898847631242 | 6 | `008bf3e329d94a9980b5a7dbb9851e0c` |
| 85.6 | 41 | 46 | 0.058898847631242 | 6 | `056de5d48c6a4b14ac1a66b4d58a9d19` |
| 86.6 | 46 | 46 | 0.058898847631242 | 5 | `9ace1eee28e646c1ab1779e4128de52d` |
| 87.8 | 46 | 46 | 0.058898847631242 | 0 | `b4b5e61dac494337900155d1c31164cb` |
| 88.8 | 4 | 46 | 0.058898847631242 | -42 | `a33b9dc5fa0541e4b8fd59c50956a4ba` |
| 89.8 | 10 | 46 | 0.058898847631242 | 6 | `6e4560f5ca394dc5b6d77de8d42855fa` |
| 90.8 | 16 | 46 | 0.058898847631242 | 6 | `1623ef6be26e41ae89aa68c471d650fc` |
| 91.8 | 23 | 46 | 0.058898847631242 | 7 | `de9f33b024a94581b0940ab25d482246` |
| 93.2 | 31 | 46 | 0.058898847631242 | 8 | `28f8ba36148143beb7fd175899b4d989` |
| 94.2 | 37 | 46 | 0.058898847631242 | 6 | `969c2b8356d54bfeb047e5f70c2079b3` |
| 95.6 | 45 | 46 | 0.058898847631242 | 8 | `18c6a23e25fd45edbfb89b7fd4db4459` |
| 96.8 | 46 | 46 | 0.058898847631242 | 1 | `df47af78ed344a0aa2f5055adb316064` |
| 98.0 | 46 | 46 | 0.058898847631242 | 0 | `d74bcc0ac51f405dad1258c78add84d1` |
| 99.2 | 5 | 46 | 0.058898847631242 | -41 | `892ab2637ac343bf89ab1db164b22aa4` |
| 100.2 | 11 | 46 | 0.058898847631242 | 6 | `665ff6a58ec94414b55b6ea7a45f3f99` |
| 101.2 | 17 | 46 | 0.058898847631242 | 6 | `b417d9a01c3044628443ab5ea95ac5a0` |
| 102.4 | 25 | 46 | 0.058898847631242 | 8 | `5f5721a68af34578bee5c4931d4ed1b4` |
| 103.4 | 31 | 46 | 0.058898847631242 | 6 | `7137e95dbd974ab187324b97793aa4c6` |
| 104.4 | 37 | 46 | 0.058898847631242 | 6 | `d5ad7a445c5b48fbbebad6ded5d8728c` |
| 105.4 | 43 | 46 | 0.058898847631242 | 6 | `8af5ecfd92f34372ad08273bcfa4b5d1` |
| 106.6 | 46 | 46 | 0.058898847631242 | 3 | `1d75055c7b8f440e8da5a4ddf94f590b` |
| 107.8 | 46 | 46 | 0.058898847631242 | 0 | `61b5e72f055c44139fd28c6b6e75d486` |
| 108.8 | 46 | 46 | 0.058898847631242 | 0 | `de6f826637ab4a1d82bdc4f4d31bdb83` |
| 109.8 | 46 | 46 | 0.058898847631242 | 0 | `44fe62212e194da4b1cc6f80009197bc` |
| 110.8 | 46 | 46 | 0.058898847631242 | 0 | `8994affc1e1143d5a0de8008b830eeae` |
| 111.8 | 46 | 46 | 0.058898847631242 | 0 | `9d4a72cee00842269d65dda8cec36a1f` |
| 113.0 | 46 | 46 | 0.058898847631242 | 0 | `20e7d4cea6754f1c87f256b30acbe42c` |
| 114.0 | 46 | 46 | 0.058898847631242 | 0 | `72ae116b53c5453bb53943f2a8767635` |
| 115.0 | 46 | 46 | 0.058898847631242 | 0 | `64646b7cc18c43dfb5b9fc91ce505c44` |
| 116.0 | 46 | 46 | 0.058898847631242 | 0 | `74084132b1d54c97b7bf5a80ca11510c` |
| 117.2 | 46 | 46 | 0.058898847631242 | 0 | `b0d37c56e2d24872aa9886494b69142b` |
| 118.2 | 46 | 46 | 0.058898847631242 | 0 | `4c5723eb986e45ca977ad6ca30ab3c7c` |
| 119.2 | 46 | 46 | 0.058898847631242 | 0 | `ab71a96978a041a0a600c32bf1da8f55` |
| 120.2 | 46 | 46 | 0.058898847631242 | 0 | `a2513616a33d4031a5003ac4ce310647` |
| 121.4 | 1 | 46 | 0.058898847631242 | -45 | `70e92f4db13f459498bad5fd5a64b52e` |
| 122.4 | 7 | 46 | 0.058898847631242 | 6 | `76d24605d35b47508291e13214a287d0` |
| 123.6 | 14 | 46 | 0.058898847631242 | 7 | `4782719312a542f488bc6b3666969b2f` |
| 124.6 | 20 | 46 | 0.058898847631242 | 6 | `86c2e68cea904bceb15f20ce563aed94` |
| 125.6 | 26 | 46 | 0.058898847631242 | 6 | `debceda90c8a4e758eadedb9d35810c1` |
| 126.6 | 32 | 46 | 0.058898847631242 | 6 | `a0516e92187e495f96748c0a9bc21e37` |
| 127.8 | 39 | 46 | 0.058898847631242 | 7 | `e5db4a62174d4b5bae578ac20abb91c2` |
| 128.8 | 45 | 46 | 0.058898847631242 | 6 | `b6a0d9f089584c818aa313b54f2d1fe9` |
| 129.8 | 46 | 46 | 0.058898847631242 | 1 | `9708ba91f4444773b464ae7a709499fb` |
| 130.8 | 46 | 46 | 0.058898847631242 | 0 | `4cf0de100d2e400887d9aad9abdacfbe` |
| 132.0 | 46 | 46 | 0.058898847631242 | 0 | `9edae3513d404f7f984b466ec4fb2fb3` |
| 133.0 | 5 | 46 | 0.058898847631242 | -41 | `48d99fa0dd6046f68e38cf85ceae42da` |
| 134.0 | 11 | 46 | 0.058898847631242 | 6 | `be44d635ce4543b794dc8a98116261c1` |
| 135.0 | 17 | 46 | 0.058898847631242 | 6 | `34cd395e5dec4db89703599b53afa507` |
| 136.2 | 25 | 46 | 0.058898847631242 | 8 | `282bd7d938be45b1ad9061787567aa0d` |
| 137.2 | 31 | 46 | 0.058898847631242 | 6 | `6d218b8134a742668c6934512c1a8bca` |
| 138.2 | 37 | 46 | 0.058898847631242 | 6 | `fc315e68ff9243a9b1710424b5d424eb` |
| 139.2 | 43 | 46 | 0.058898847631242 | 6 | `cc85933c1a684696b0971d1b7ec9d5d2` |
| 140.2 | 46 | 46 | 0.058898847631242 | 3 | `4e1625d5fac845b59ca9e729a1b8e9be` |
| 141.4 | 46 | 46 | 0.058898847631242 | 0 | `c39644a564ce4eeba30737cb3068eb77` |
| 142.4 | 46 | 46 | 0.058898847631242 | 0 | `ad3486eed59e46328764bf3c89910afe` |
| 143.4 | 46 | 46 | 0.058898847631242 | 0 | `bbb0f7b10c78405b9dd0839671dd1119` |
| 144.4 | 46 | 46 | 0.058898847631242 | 0 | `e3adf764b26f4384accd1c02f51b1d9a` |
| 145.6 | 46 | 46 | 0.058898847631242 | 0 | `6cc072740b4c4e90b38b8250600b77ec` |
| 146.6 | 46 | 46 | 0.058898847631242 | 0 | `caee24b722e24db99f86fb0e0c3f0f60` |
| 147.6 | 46 | 46 | 0.058898847631242 | 0 | `3b48524486bc427990df8dbbc63fa916` |
| 148.6 | 46 | 46 | 0.058898847631242 | 0 | `7deee517d4b84a8b92c23d24933ec888` |
| 149.6 | 46 | 46 | 0.058898847631242 | 0 | `baf3626ce59c4b279b3c30d691f2b19d` |
| 150.8 | 46 | 46 | 0.058898847631242 | 0 | `35e7ff3941194a90a9fbafef2a081deb` |
| 151.8 | 46 | 46 | 0.058898847631242 | 0 | `de52c4a8ee4f4fb9a62decd97d16c744` |
| 152.8 | 46 | 46 | 0.058898847631242 | 0 | `918730b157024a9890a847e4f8f62fc0` |
| 153.8 | 46 | 46 | 0.058898847631242 | 0 | `8beb71cb241b44d0844c4e5510e1b683` |
| 155.0 | 3 | 46 | 0.058898847631242 | -43 | `65eb23eb48c6479ba76e61b2495decdf` |
| 156.0 | 9 | 46 | 0.058898847631242 | 6 | `f6a7f570a2044856a13cb08814471010` |
| 157.0 | 15 | 46 | 0.058898847631242 | 6 | `e408ffe7235f4d609078645f4520aff8` |
| 158.0 | 21 | 46 | 0.058898847631242 | 6 | `143bbec8dfca4c69b2ac34bdcdd2aad2` |
| 159.2 | 28 | 46 | 0.058898847631242 | 7 | `a15be065c2ff429cb7ccecaa29ee6e60` |
| 160.2 | 34 | 46 | 0.058898847631242 | 6 | `d48f918c60294a03a7b0474c8e0be8f4` |
| 161.2 | 40 | 46 | 0.058898847631242 | 6 | `f5d1b3b3ec324c4c9864902f306b3733` |
| 162.2 | 46 | 46 | 0.058898847631242 | 6 | `5c7795d02ec0427f972994f4c8a99cdc` |
| 163.4 | 46 | 46 | 0.058898847631242 | 0 | `9bd37ab81f2a4fa3a2206577b8bf452c` |
| 164.4 | 2 | 46 | 0.058898847631242 | -44 | `c4a6ff4aed3a4965820c7ee094f4fa83` |
| 165.4 | 8 | 46 | 0.058898847631242 | 6 | `f39d18865ae14922a2e15729506d948a` |
| 166.4 | 14 | 46 | 0.058898847631242 | 6 | `d90972e051ee46119864280effb37a72` |
| 167.4 | 20 | 46 | 0.058898847631242 | 6 | `e2a0437704a5429fb7e3b3b2dcd04d46` |
| 168.6 | 28 | 46 | 0.058898847631242 | 8 | `d70e12f061964817b6ef8fb504e244ea` |
| 169.6 | 34 | 46 | 0.058898847631242 | 6 | `e7f8b57ac85444a2a0d3ce31445f334f` |
| 170.6 | 40 | 46 | 0.058898847631242 | 6 | `211c7bd0fdbe4e74bac529ea379eff5d` |
| 171.6 | 46 | 46 | 0.058898847631242 | 6 | `72b10af7fb76438cbd7e402142e7336d` |
| 172.8 | 46 | 46 | 0.058898847631242 | 0 | `1859634e0a624e1aafddaeb3e990c453` |
| 173.8 | 46 | 46 | 0.058898847631242 | 0 | `5260ab39cdf4474f891e7444da44d574` |
| 174.8 | 46 | 46 | 0.058898847631242 | 0 | `ccca16b89ab94a69a7b0c0f6974554a3` |
| 175.8 | 46 | 46 | 0.058898847631242 | 0 | `b650815fd7d743d0a9334579be35f5cc` |
| 177.0 | 46 | 46 | 0.058898847631242 | 0 | `ec7aba18923849fbbf4b34b427b45dd6` |
| 178.0 | 4 | 46 | 0.058898847631242 | -42 | `2b903efc435a4c1e962009d20a939c97` |
| 179.0 | 10 | 46 | 0.058898847631242 | 6 | `aa07322671e5485b9ad3178b9c0e35a4` |
| 180.0 | 16 | 46 | 0.058898847631242 | 6 | `9be20652c54e4b3096fbcf1868e9c4c3` |
| 181.0 | 23 | 46 | 0.058898847631242 | 7 | `791a2003f67e488a954f96d673b39c2e` |
| 182.2 | 29 | 46 | 0.058898847631242 | 6 | `e984064730ad44b5b07a92c391ee7dd0` |
| 183.2 | 35 | 46 | 0.058898847631242 | 6 | `6c1c0d99cf1641c694515f7ead1f4370` |
| 184.2 | 41 | 46 | 0.058898847631242 | 6 | `42fe71019ec649c79848ab64dc46c660` |
| 185.2 | 46 | 46 | 0.058898847631242 | 5 | `03eb84f646c94bb7b5b43ee8eff15daa` |
| 186.4 | 46 | 46 | 0.058898847631242 | 0 | `968ee2a0a33248709cef1b42378327fa` |
| 187.4 | 46 | 46 | 0.058898847631242 | 0 | `8e6d6684f8594efe97986646efe87f11` |
| 188.4 | 46 | 46 | 0.058898847631242 | 0 | `3038531f0dc34895a66b9710b1ac3887` |
| 189.4 | 46 | 46 | 0.058898847631242 | 0 | `d9cc4f4f6fcc48baae2843dbca5b54e7` |
| 190.4 | 46 | 46 | 0.058898847631242 | 0 | `458ebce9c67f48da8e87df9b58b94b8f` |
| 191.6 | 46 | 46 | 0.058898847631242 | 0 | `59d651e6150440cda1512013ad355eed` |
| 192.8 | 46 | 46 | 0.058898847631242 | 0 | `b69866325ae6403fa94fc8cddb2b0f4e` |
| 193.8 | 46 | 46 | 0.058898847631242 | 0 | `56c606a96a5f43d6bb071648626d7c10` |
| 194.8 | 46 | 46 | 0.058898847631242 | 0 | `b5839e0d7d6a4f66a1663481626aa46e` |
| 195.8 | 2 | 46 | 0.058898847631242 | -44 | `3e0d12038a7a4631baa56d37f99791cb` |
| 197.0 | 10 | 46 | 0.058898847631242 | 8 | `12af6bfbd7364d3c8c911f033c5b3af9` |
| 198.0 | 16 | 46 | 0.058898847631242 | 6 | `41dbecfd26b5420a9e68aff7dce712b8` |
| 199.0 | 22 | 46 | 0.058898847631242 | 6 | `58762d9748bd4545b19d7f7280d73171` |
| 200.0 | 28 | 46 | 0.058898847631242 | 6 | `165a87cee057413f81dda8f5f472bce1` |
| 201.2 | 35 | 46 | 0.058898847631242 | 7 | `4568fdd25f2e4c8295436432165b3cee` |
| 202.4 | 42 | 46 | 0.058898847631242 | 7 | `7fe41bb9f0b74027a3686a8c4ea2ae26` |
| 203.4 | 46 | 46 | 0.058898847631242 | 4 | `23408d58470540f09b2d356b6e600563` |
| 204.4 | 46 | 46 | 0.058898847631242 | 0 | `4320b8fd63424b52b9d1e0925d67af42` |
| 205.6 | 46 | 46 | 0.058898847631242 | 0 | `a54e5db4fca64133bb802f96e6f07583` |
| 206.6 | 4 | 46 | 0.058898847631242 | -42 | `a51b3b2d438f40428ea1c0cb5e41674e` |
| 207.6 | 10 | 46 | 0.058898847631242 | 6 | `682b0b70d1974d4fab09fdb6c567a3fc` |
| 208.6 | 16 | 46 | 0.058898847631242 | 6 | `c745d19db858431aa40bcb6de218c32a` |
| 209.6 | 23 | 46 | 0.058898847631242 | 7 | `7c219741dc5f43ee8286252ba2e8ceca` |
| 210.8 | 29 | 46 | 0.058898847631242 | 6 | `c0e8466e6d4a46519b5130b4fdcc98af` |
| 211.8 | 35 | 46 | 0.058898847631242 | 6 | `c64d4faad9564071bd8002fce35b91b2` |
| 212.8 | 41 | 46 | 0.058898847631242 | 6 | `c00caac366cf439783a8d3cf6e8811bb` |
| 213.8 | 46 | 46 | 0.058898847631242 | 5 | `73d81ee65e9f48ff99fb11b04dffe942` |
| 215.0 | 46 | 46 | 0.058898847631242 | 0 | `fc49759f49d648dea970e9e4140e60af` |
| 216.0 | 3 | 46 | 0.058898847631242 | -43 | `3e69dc3d64a54d6b9b041a804c2cc371` |
| 217.0 | 9 | 46 | 0.058898847631242 | 6 | `a1c89c5d416049609ec5c2e41c756052` |
| 218.0 | 15 | 46 | 0.058898847631242 | 6 | `2524c25916b046a9a4b2941b79e9ae4a` |
| 219.0 | 21 | 46 | 0.058898847631242 | 6 | `321d1933f4a14f199c228567f9ba2847` |
| 220.2 | 28 | 46 | 0.058898847631242 | 7 | `d88e3611a08f428d82e385bb0a9c4b50` |
| 221.2 | 34 | 46 | 0.058898847631242 | 6 | `e71d048a54bd409680bcd0b070e4a297` |
| 222.2 | 40 | 46 | 0.058898847631242 | 6 | `eb4c8c34be384775afbbfde0ec630dff` |
| 223.2 | 46 | 46 | 0.058898847631242 | 6 | `389ae240ee1940998cfc41c99be9a7c9` |
| 224.4 | 46 | 46 | 0.058898847631242 | 0 | `5c9024e3745a45baa233803a23ba8dc9` |
| 225.4 | 46 | 46 | 0.058898847631242 | 0 | `eb55b5e0e7e448258d07404b4afb4f75` |
| 226.4 | 46 | 46 | 0.058898847631242 | 0 | `4a8ddb9996e841d48c2c0ce15a768716` |
| 227.4 | 46 | 46 | 0.058898847631242 | 0 | `cc1e046d41474a3ba0a1d53c957cfd15` |
| 228.6 | 46 | 46 | 0.058898847631242 | 0 | `58a9f1c5092c4237a93c8dd1ffbed4a5` |
| 229.6 | 3 | 46 | 0.058898847631242 | -43 | `d6ec5808d48d4322a9e2be01ed4ccea5` |
| 230.6 | 9 | 46 | 0.058898847631242 | 6 | `72c108199d174263ac936c233fbd9655` |
| 231.6 | 15 | 46 | 0.058898847631242 | 6 | `378c182e41334657b144995f1af7098d` |
| 232.6 | 21 | 46 | 0.058898847631242 | 6 | `8a9cb39c8f4649aebebd8671f32f8547` |
| 234.0 | 29 | 46 | 0.058898847631242 | 8 | `a55451b655e7454f8f62e9be3e040f5b` |
| 235.0 | 35 | 46 | 0.058898847631242 | 6 | `31e7fa11f85c4c8983ca442e2d682b8d` |
| 236.0 | 41 | 46 | 0.058898847631242 | 6 | `3cbd32b8caab44ff844ad66824094b78` |
| 237.0 | 46 | 46 | 0.058898847631242 | 5 | `41313037e6ac4f3c9924c8682772bb9d` |
| 238.2 | 46 | 46 | 0.058898847631242 | 0 | `2373312613ab494ba273ac07d7739239` |
| 239.2 | 46 | 46 | 0.058898847631242 | 0 | `07021ad34e5f4b0e8e65c3ea0f27c24e` |
| 240.2 | 46 | 46 | 0.058898847631242 | 0 | `5ff0a2f2308e4728b2ae5cdba15aac17` |
| 241.2 | 46 | 46 | 0.058898847631242 | 0 | `4166c94a64984bc09641c426587070fb` |
| 242.4 | 46 | 46 | 0.058898847631242 | 0 | `6af24d3bb9484101a7ccebbc292b79a8` |
| 243.4 | 46 | 46 | 0.058898847631242 | 0 | `ac020f61085445998a616cf1a6ffe139` |
| 244.4 | 46 | 46 | 0.058898847631242 | 0 | `1fe05387ff0a4739bb0912cbb047ac25` |
| 245.4 | 46 | 46 | 0.058898847631242 | 0 | `1e9cffc0dcf144d6b643aec5632371ab` |
| 246.6 | 46 | 46 | 0.058898847631242 | 0 | `1f54aace239048e8a29ef649896f1a20` |
| 247.6 | 46 | 46 | 0.058898847631242 | 0 | `24a3d4a7723c486884e5e2c960b4f562` |
| 248.6 | 46 | 46 | 0.058898847631242 | 0 | `5f5f96bd7fde49a7aaa667619db8df95` |
| 249.6 | 46 | 46 | 0.058898847631242 | 0 | `57f65890b0da44e49d6a1cb2e777ac7f` |
| 250.6 | 46 | 46 | 0.058898847631242 | 0 | `8211c04355254672b10f8ef492b32fc1` |
| 251.8 | 46 | 46 | 0.058898847631242 | 0 | `85f22191a24e427a879683dfb1fbac9a` |
| 252.8 | 46 | 46 | 0.058898847631242 | 0 | `d0da83ba844648f8bbab8e6292c6d0bd` |
| 253.8 | 46 | 46 | 0.058898847631242 | 0 | `776bfd565bcc48c982182fb9b8a5fb41` |
| 254.8 | 46 | 46 | 0.058898847631242 | 0 | `a231c0490cfd4a5499fc5a0cf3722934` |
| 256.0 | 46 | 46 | 0.058898847631242 | 0 | `34a5467e64594ac392d1e51f51a17d9b` |
| 257.0 | 5 | 46 | 0.058898847631242 | -41 | `379846fdcb1445d5bdc51d4229b0b3f6` |
| 258.4 | 14 | 46 | 0.058898847631242 | 9 | `dd9ac4b6187f46be9c5577c8432a36ad` |
| 259.4 | 20 | 46 | 0.058898847631242 | 6 | `977de569254f411aa0b26e258bcae00b` |
| 260.4 | 26 | 46 | 0.058898847631242 | 6 | `f9c9442739f44832aaac699ce8a1f1b0` |
| 261.4 | 32 | 46 | 0.058898847631242 | 6 | `763afe4129dd484f9962f5d28e83657e` |
| 262.6 | 39 | 46 | 0.058898847631242 | 7 | `955c23cc7e0c4f99a769052a6a7a5734` |
| 263.6 | 45 | 46 | 0.058898847631242 | 6 | `36d7009e49a349c985aee2a081f4bb80` |
| 264.6 | 46 | 46 | 0.058898847631242 | 1 | `55a9aea6eca34b7a978c5c2a99474118` |
| 265.8 | 46 | 46 | 0.058898847631242 | 0 | `5fbef4e36c644359b7031f354603d525` |
| 266.8 | 46 | 46 | 0.058898847631242 | 0 | `3ebccd8fcaa74222a6956c3edd3675b8` |
| 267.8 | 46 | 46 | 0.058898847631242 | 0 | `58d4c181b6c841fbaa5d4e6477456431` |
| 268.8 | 46 | 46 | 0.058898847631242 | 0 | `63b0c59fe0fd47eaa516b5741d64dd96` |
| 270.0 | 46 | 46 | 0.058898847631242 | 0 | `bd810fc9d0384b3481355d13884b4162` |
| 271.0 | 46 | 46 | 0.058898847631242 | 0 | `f1685753a9114354b41258fe70ad6109` |
| 272.0 | 46 | 46 | 0.058898847631242 | 0 | `c1723daa61104ab497caf2338235a85d` |
| 273.0 | 46 | 46 | 0.058898847631242 | 0 | `71931bfc57a749faac50c871d6d0c796` |
| 274.0 | 46 | 46 | 0.058898847631242 | 0 | `294a8ee451154bf9a19f7783256363b9` |
| 275.2 | 46 | 46 | 0.058898847631242 | 0 | `d975e5a44e334ed6b5349d59489d1506` |
| 276.2 | 46 | 46 | 0.058898847631242 | 0 | `fe445a83e0fa455282703428a216c59b` |
| 277.2 | 46 | 46 | 0.058898847631242 | 0 | `e4fc7ed3c7bc4cc391df20e82f15ea23` |
| 278.4 | 2 | 46 | 0.058898847631242 | -44 | `ec07bbd8f73f40308dd8597194bb6e2b` |
| 279.4 | 8 | 46 | 0.058898847631242 | 6 | `638fcb56f8054e52b27c7a3804062386` |
| 280.6 | 15 | 46 | 0.058898847631242 | 7 | `c5fc6ff44e024a7a8c2882abf41cb51b` |
| 281.6 | 18 | 46 | 0.058898847631242 | 3 | `724a6637ab7b4c4bb785125a838d006b` |
| 282.6 | 18 | 46 | 0.058898847631242 | 0 | `5477e21bec79402395a3fb42950806bf` |
| 283.6 | 18 | 46 | 0.058898847631242 | 0 | `b624012a9670458aa67fc561c666237b` |
| 284.8 | 1 | 46 | 0.058898847631242 | -17 | `693f96054b3a433abcf61fa20f9ef11d` |
| 285.8 | 7 | 46 | 0.058898847631242 | 6 | `777f97f8267e470390eeb4168442c3ff` |
| 286.8 | 13 | 46 | 0.058898847631242 | 6 | `908334b45f074eda9553ca3b5eb7c53c` |
| 287.8 | 19 | 46 | 0.058898847631242 | 6 | `67af19ca8ffe4db59a9edeb269f764da` |
| 289.0 | 26 | 46 | 0.058898847631242 | 7 | `3ed82f06af74417cafbbda8722df5608` |
| 290.0 | 32 | 46 | 0.058898847631242 | 6 | `023d036579064bbfb7d8af5bc56c59f4` |
| 291.0 | 38 | 46 | 0.058898847631242 | 6 | `6303f91b8d3c4b4d9aac1eec60df0863` |
| 292.0 | 44 | 46 | 0.058898847631242 | 6 | `63b42911099c46a39ff07f16031afe49` |
| 293.0 | 46 | 46 | 0.058898847631242 | 2 | `656f65b20b8743778841be42b06327c8` |
| 294.2 | 46 | 46 | 0.058898847631242 | 0 | `610695d027c445cc9568e41d469f69f8` |
| 295.4 | 5 | 46 | 0.058898847631242 | -41 | `1c37e1f984004b9aa2ef58d8be8719ae` |
| 296.4 | 11 | 46 | 0.058898847631242 | 6 | `0ba92ccfd868453e80755d82bce02d2b` |
| 297.6 | 19 | 46 | 0.058898847631242 | 8 | `5cd6e3354c024130b3b1302b780a6613` |
| 298.8 | 26 | 46 | 0.058898847631242 | 7 | `df1566b0edc2405a8eb34b4e061633f9` |
| 299.8 | 32 | 46 | 0.058898847631242 | 6 | `90bd36672db5483b977fa6fa455433a9` |
| 300.0 | 32 | 46 | 0.058898847631242 | 0 | `fb83cffa38db45369ecc7b835b535061` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 496 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 313 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 442 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 134 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=496.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=313.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=442.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=134.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_300_seed67_promptfix_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **1.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4d0c51c747b4129a4cfc1caefde9236
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: de4e7ada9e84464a8740e9d4f9fd8dc0
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 690602eea9fe433d8c1e902d0b25bc30
- **2.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a849b5361574146b2cf22c4355fc47d
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: edca4244a5ba41548b3234afd8d718c6
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8f37b9144694c8f806aa44ad6199af4
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: db6a7f7bfa3f40aa90e9045e75695a3d
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 4.8s; refs: f4178328117c4d4d86fa3165f6afd889, 686552d75fb34eb0af80c0e9924ce305, 1b1940dcf492468a95380b3bf3995d44, +1 trace refs
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 565}, {"buttons": ["left"], "duratio; visual=unclear; refs: 9acbec81721c4f85a91c47465f145212
- **5.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [774, 565], "release_at_end": false, "star; refs: 5d2e34d022794a52949c6d3d3d553f34
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 6.0s; refs: a9f4ef063b364359bc9d102cb12c25b5, b6b1db3de7e24d0499fa0739cbf27a0f
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7235d22e9e0347d18bd2708909ad9f26
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18f1b660caf14c55af8c9df607594350
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71258a4341df417ab74f052914f6c8c0
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f64e3322a0f412996deb077af10fd10
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cb678d8249a4c739390d2e457a4dcd4
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b93a39800e44870b5ab1b60b03632a0
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89e0f616d2894001a9c3e8f8645aaee1
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43b4ff4adda84e3ca7fa47e1cc11b64b
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f59db8e726e4a84876f0899f041394c
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17d0f23a9e0948d3b7abbaf8da8a689c
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4b33668f244427896e6dead9ff11291
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0105e41546b43c3b3c159e608a88148
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6dcb0dd0ffac476eb1d56ee2912bd136
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85bfb7bdd705440b939e14b75b013307
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 652, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 322e8930a2b84b928157b863902e5ad9
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 75bd86432ef14747a09430c23e1603c2
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcc9f501c49142e8948ef49994e21556
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cfb3480ad794103abcc71f1ed371bfd
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15790b52bb754b02b342a0ff7b1ca125
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b3a26a47de14811b5177cd733c18f18
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa234edd62f341b9bdbc31f546e9abbb
- **15.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6af541a3c03842749950c112fbce104a
- **16.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [757, 482], "release_at_end": false, "star; refs: ea9714f5d9ae438485ab6bd6bc867b35
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:320; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 757, "y": 482}, {"buttons": [], "duratio; visual=unclear; refs: 8851b2363fa34dc5bc98f1577e600c07
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2de3ca804f94f23ae070887ba51f2aa
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a7b018f2b1e4f66b79ffa76d4ab6d07
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 925, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: bca81013031b45e6b35b484097e44d30
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad61d3817ea642a2ace76fc6506d6287
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb274f56a3f74f86ae6763057abbd6e2
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: ccb45726456f4602a0b389185e433184
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 394063fe3e124c48898ab8ded28a538d
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 708}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6f691a36727411f82fe4cfbdc7b01a0
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a8703491eab48fd82b66ab61729dd0c
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 721}, {"buttons": [], "duration_ms":; visual=unclear; refs: 460a06f02bda42afb5bc6e18e537e149
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 717}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6562a4e1446743f39551255478b23a45
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 716, "y": 717}, {"buttons": ["left"], "d; visual=unclear; refs: 5bd87f4498b94bf3bc592cc3ae6a4c2b
- **21.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [716, 717], "release_at_end": false, "star; refs: 47e8459df6ae46d091a5c63236640dd5
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 717}, {"buttons": [], "duration_ms":; visual=unclear; refs: d40e1d17652e4e91941bb9ef24979336
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8f71cd1284145109ea4a9d68f443095
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bd745a87f6c40ed855e660e7b02dde9
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: d24c649e5962467185d823caae677102
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 698}, {"buttons": ["left"], "duratio; visual=unclear; refs: a218a27298c24807ad2b0c50f7db19f8
- **23.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [714, 698], "release_at_end": false, "star; refs: 50cd9130d6ee40a3b3e380fbd792ec81
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 704}, {"buttons": [], "duration_ms":; visual=unclear; refs: beffd8b8878542e28292ab8e572fcd82
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 701ddb9d5a0143f3a7c09f3b0727e043
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 693}, {"buttons": ["left"], "duratio; visual=unclear; refs: af812b7d729e426fb26794879fd8f518
- **25.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [719, 693], "release_at_end": false, "star; refs: 64a6f603229a44aabc181f7f1e8cedc9
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: a27fd9ed7c544ba684b36d622c6d0cf6
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 721}, {"buttons": [], "duration_ms":; visual=unclear; refs: acc69055942a4ebd90e49621ef840f8e
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 729}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ba220cfc5b6416da1cbf3cdc5600ea8
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ff4cca9a12141829a0617dc7e3e943b
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f2e642cdc434ab3837dcd9d8630e4a5
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 710}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0625c0a47eaa432fa13ed86a27fa4532
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 710}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4796c75352f54807bd2657ecdf9f1c46
- **29.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [675, 710], "release_at_end": false, "star; refs: abad078b965041e68bc9574e756eb4a5
- **29.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eb28395989d641b9877681333705638d
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:588; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 675, "y": 710}, {"buttons": ["left"], "d; visual=unclear; refs: e646b0ce98f74b5cae62c8bb805a718b
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b43f7dc909748f78b862932de2d2252
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 682, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: d67e077dee19457093f37527c4647cb2
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ffaaebe4d074e0e8f9ad01dbdc2726f
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2adac4852d1d4fd2ab0b31e5ba8c2840
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: fabe3c414dc84a7a9683bfa9db000c65
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6583cd2bc4d0461887b44b0dfe63f98e
- **31.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [683, 676], "release_at_end": false, "star; refs: bd243c220ca5454388394320ada78196
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:632; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 683, "y": 676}, {"buttons": [], "duratio; visual=unclear; refs: 07561b12a6c449f3872d32a3a00c67cd
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19aa9241fee24385b8aea52e895bb41b
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 684}, {"buttons": [], "duration_ms":; visual=unclear; refs: 180a76ff68194c818e2d4ec19955833f
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9633cc628a724417be9c8c29df6c163d
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 34.0s; refs: 15eb824a7cb94dcdb1999208bc5e9535, afa0ef35321a4a52ab00d2f0a6437b30, f3141a45fbe643238465cdc3022af0b4
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3892a6fadd74077bd1d6423aa5aecf6
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:712; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 701, "y": 670}, {"buttons": ["left"], "d; visual=unclear; refs: 0b63d13ec11e446aad7bad01fd328650
- **36.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [701, 670], "release_at_end": false, "star; refs: 37f32ac9ec354cb7bd51af581c57948d
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44a95c292ff74832b123d7225cca9361
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 649}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc35c04cd3bd459b8d1635bb1a43e3e9
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:736; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 719, "y": 649}, {"buttons": ["left"], "d; visual=unclear; refs: 889c674450b44ce586b8e623f0712230
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6eff5be8240345c68eed545ccc0ed2a3
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 757}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1e9d32c78be48e7ac35e34bc402e7d4
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 715}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f3e8780460b4779be87097ee84c0fd1
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0a3707b0ed34ee588512811f85f1fbe
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 704}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f700fcca4a046d9875f25c77d942c0b
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26d89b26342d436785aaed92476b77c4
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 746, "y": 690}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 42.6s; refs: 47a11e9ac1d14e28b47ad02d2697d4f8, 0b9bec437f63445fbc64a4ba80cbcdb5, 57b11028505344298eaa04ddbe02a61e
- **41.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [746, 690], "release_at_end": false, "start_f; refs: 0421b67d236b4eb794977841b3cac9ef
- **42.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b0e18f6202924c48bcd4faa7272e6778
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c473d89ef1de40818e8592e213c5e851
- **43.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b223da63655c47539ba97a3d86a3e124
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 746, "y": 690}, {"buttons": [], "duration_m; visual=unclear; refs: 14970bbf02b74f60b64f23ec04d75af9
- **43.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70b4562dd4c54585b466e53b9075cdda
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 746, "y": 693}, {"buttons": [], "duration_m; visual=unclear; refs: 72a1b4c237e64fb5b6d046a6d9273e7e
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 746, "y": 697}, {"buttons": [], "duration_m; visual=unclear; refs: eb83e847cc924840a9017e8d3e5b6e48
- **44.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99c6b846324149eba70aab5ccb68a33e
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 746, "y": 698}, {"buttons": [], "duration_m; visual=unclear; refs: c300c5c629294318a7e776b516ab765c
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 731314f92e94495f8879a495da1b9f3b
- **45.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fc92f7b7a72a41acbca7f80ae01309c5
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 746, "y": 702}, {"buttons": [], "durat; visual=unclear; refs: 850966a6941d43288172c133308e5378
- **45.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cbffee22e7d4c13be592122fd5a81b9
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 746, "y": 703}, {"buttons": [], "duration_m; visual=unclear; refs: 2fd15033b3aa4693a4d473cc7f414cee
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 749, "y": 703}, {"buttons": [], "duration_m; visual=unclear; refs: ad5a493d2f174e9f900e586f362b163d
- **46.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 756, "y": 704}, {"buttons": [], "duration_m; visual=unclear; refs: c3bbd3847b4e44448ca49bdb6757abb4
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 756, "y": 703}, {"buttons": [], "duration_m; visual=unclear; refs: 2fad2f20ceb84e91ba29d427d159e084
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 730, "y": 696}, {"buttons": [], "duration_m; visual=unclear; refs: e604040bc4794502b2a79c46dd1261aa
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:956; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 729, "y": 696}, {"buttons": ["left"], "d; visual=unclear; refs: 9ef0759a540b46668e5cfe16f09c3dc4
- **48.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 54c675f79731427e95e040899cc74080
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 722, "y": 692}, {"buttons": [], "duration_m; visual=unclear; refs: 0dee7756bae14ac1af20d29c85084ee8
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b13ce1e7cd94bdaa5b289f67f444d41
- **49.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9572ef1c57d04dabb365685878b23663
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 725, "y": 677}, {"buttons": [], "duration_m; visual=unclear; refs: 99e47d3e076b42fab73a0dbcd8344e6c
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcc959ef07c741dc82dc660673fd195f
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1abb018927e944e99903087f1eb06f4d
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fd9288eff1c4cee9eb9f5ffedca9a75
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 664}, {"buttons": [], "duration_ms":; visual=unclear; refs: adff09abbb9d41fc837198fe726a399e
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4994673840a4aab819110670bb2d4c6
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 708}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9be8df912bd54a6b8221b1fd213cdc00
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06222441571048a787b605ce4ba99334
- **52.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [970, 550], "release_at_end": false, "star; refs: 14c0b44801b34ca282b36642569636b7
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 708, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44175fa8cb894cbea3ad675e6c5c1a04
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: b81379ac984449bcbb0ced167e9ee07d
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 726}, {"buttons": [], "duration_ms":; visual=unclear; refs: 026741d007524ff1bd05c736a0761c93
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 732}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09fd99f2b0414a8c945641aa4d4932ec
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 732}, {"buttons": [], "duration_ms":; visual=unclear; refs: ecd23b78d1624d4086d5b39372726f2d
- **54.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 733}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a17eacbbda8422abb8d6e2e0cb8963f
- **55.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [694, 737], "release_at_end": false, "start_f; refs: 8642e9a935c94531a956f9bd89548b54
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 682, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: 26768242da764112959c8579857493f1
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 668, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: 7ae932254c394a64a48f501a09103500
- **56.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a3d3dad8463d4df39fc29ff40090050c
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 668, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: 03abc7cf53b24f6ea69284728d28ac65
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72e609f957ab479a96295780798878fe
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 665, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: c72a60ec63434de3964209321ca9d585
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 664, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: 7c2e0b5433064f4399fe1ebbe5d345b1
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4da750462d574e369ee141e229f19e60
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f8a5235ff4e48158f4e1877987d750e
- **59.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [664, 734], "release_at_end": false, "start_f; refs: aa30f36fe125400991bd639544361ccc
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 664, "y": 734}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 59.8s; refs: 9947bb2d634047bba35754f6a31a946d, 49ca69c2a3684c80b0e40d7854db424d, 72dc6e71cf6d4388ad8c7e9a55bbc628
- **60.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6c2e464d06f5423daad08718d1226332
- **60.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 663, "y": 734}, {"buttons": [], "duration_m; visual=unclear; refs: 01f6f2a7244a46b3bf2030513a6b9f42
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0987859a2bc04f338f8ce2e34f71ce83
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 645, "y": 737}, {"buttons": [], "duration_m; visual=unclear; refs: 5eb1d0af17944dfeaafbd2c1c6261c1c
- **61.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cf741e62a10f4c0fa27ec9abd5aa87c3
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 624, "y": 741}, {"buttons": [], "duration_m; visual=unclear; refs: 92cd21666e0e40498ea0a900bf7bda21
- **61.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a4e1e4c1b7e4133aba5464b011acdb3
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 602, "y": 744}, {"buttons": [], "duration_m; visual=unclear; refs: 9fa50cd980614487b9b77ee6c1ac01d5
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 584, "y": 745}, {"buttons": [], "duration_m; visual=unclear; refs: c5d273ef088141ebb4a3d87e596c52bf
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 83f15cb9568e498498cf865fe602027b
- **63.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f48a55628444a108d5576df2f9c06f6
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 744}, {"buttons": [], "duration_ms":; visual=unclear; refs: 477a7d06f5d24498819d79c245448daf
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 744}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b120d28e48c4b86a8c90c0f2405f788
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 585, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1775bab5fa2d4cf39452544a81d1f1c6
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3a1dcefdcac46619a9f6666dc8cdd70
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09045991daea461593f6d89a046af709
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78c787175dee4b8e9ef2c4114cae5695
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: f47208a1700340b4a15dc1d748f04f87
- **66.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: b24be21229ce4e3f94b4393ef41a05fa
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 563, "y": 659}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99ddeeaa97d14fddbc27022efba03f35
- **67.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [468, 494], "release_at_end": false, "start_f; refs: 3757cb87ed7745079658c9f26b317090
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 570, "y": 653}, {"buttons": [], "duration_m; visual=unclear; refs: 91fb70d2a3314428a03962191e7efac2
- **68.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 206926e0da144c9a956ec2ae87a0741a
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 588, "y": 665}, {"buttons": [], "duration_m; visual=unclear; refs: 9fea922d5d6841e5b385130fcacc1315
- **68.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 740338f7afc348d1a4f127dc6465192f
- **69.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: aa1ae17d535c487d844f407d170937b4
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 595, "y": 666}, {"buttons": [], "duration_m; visual=unclear; refs: 5de58d8fda7141fabb0214596f3d69b9
- **69.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dac5621d218e4537a026ea5c253188c4
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1388; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 594, "y": 666}, {"buttons": [], "duratio; visual=unclear; refs: 55e035f389fe4cdc98bafeb002f2b50d
- **70.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 250210a33d584c508589af2593b74a2b
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 586, "y": 665}, {"buttons": [], "duration_m; visual=unclear; refs: 1f973ebd3ca34de7b9419c4526cac7f8
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d325f63966d41cc911062cfd518e23b
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 558, "y": 639}, {"buttons": [], "duration_m; visual=unclear; refs: 68a1a43337234e229592cdd19ace4b8f
- **71.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 274b2336ebde42bc84bd1b90890f88d8
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 536, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: d6a376d6dac1473a808bd942c8788591
- **71.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d49b4f74b54f4959832f4b5362ddc4ff
- **71.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14f38184ed554494b451e0f5830fc441
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 512, "y": 636}, {"buttons": [], "duration_ms":; visual=unclear; refs: b06380e072a9447bac465d62fbcbd9d5
- **72.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abb3ebc55ad14f51b62b8e2ccf79e895
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 508, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce6106e21ca44636a85c4cbaaab8e2fb
- **72.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1c806e66306c4a3485fce81fc51c8fbd
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 530, "y": 657}, {"buttons": [], "duration_m; visual=unclear; refs: ab3b3de8415c4be883c75cd708906639
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ab42c9cf92b447294d6cd634061b106
- **73.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f9c626edeb6841768792f2ad6e66b8be
- **73.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 565, "y": 640}, {"buttons": [], "duration_m; visual=unclear; refs: f86317b9968f467ba3cd6fd15059e649
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d171d820989f4aeea82cf7c6cfd8bfd3
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 565, "y": 640}, {"buttons": [], "duration_m; visual=unclear; refs: b0a0f02654954e8c84fc00181f6fc203
- **74.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 287ebc641d7f4bab8c2f397f46e5ea2d
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 562, "y": 644}, {"buttons": [], "duration_m; visual=unclear; refs: 61e3dcbf8b0c4ac9aca89dce5731800d
- **74.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18bee67cba4b4547bba2e58ce6bedce7
- **75.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 73da12cc26a3486a8af22df0bb4cb00a
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 594, "y": 643}, {"buttons": [], "duration_m; visual=unclear; refs: 2d5451f0c3864f36af9c7727eab3f56b
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98dffdbaa8734ab29bb74416979c0609
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1504; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 604, "y": 644}, {"buttons": [], "duratio; visual=unclear; refs: 02c3ce01d0cb4101906a0da07a8b034d
- **75.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2a27fc39bca4d8b9ac5d4f623c8aaf2
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 652}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee6bbdc94e024c96ad74d766199863cc
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 652}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd6b59ac3aa7405585e0b11187a90197
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 644, "y": 652}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 78.8s; refs: debfb5fe209c4e788e7e1c3e0d7bb6ef, 18a1024a9a3145158e3ed981d1db92be, b4df0066ec8b40058880dba5be37c9d8, +1 trace refs
- **78.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [644, 652], "release_at_end": false, "start_f; refs: c32beb6f47ab4e82bf981cdc008e786c
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 644, "y": 652}, {"buttons": [], "duration_m; visual=unclear; refs: 3d0f781314d14f25bf656937006b6e79
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 659}, {"buttons": [], "duration_ms":; visual=unclear; refs: f98ea78d55d14a83ba6a775c9157577e
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14e0d8804098419bad425e703e70e123
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88f63749b9314a2c9c4d296572d77931
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 82.0s; refs: c67b971deb3e4e29a1e0f76c51c06c13, c9e8db0c499c43dc93d5b441e906048e, 8cff564ce53b446b94aa9f32864a508d, +1 trace refs
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae86f976d037478ebcbd572145b40518
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 83.2s; refs: 8388d9841ca7488b8569b1ac392bf065, 0ce40032d3734d599efc74298b2301da
- **83.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: dabc9ecd12314f39a0d2a6feaaedfbe6
- **84.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [680, 665], "release_at_end": false, "start_f; refs: 27e7fb408b254b9faf772569e6a042f2
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 680, "y": 665}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 84.8s; refs: 9b3533f618b74785b93f0dca5edb6e93, d1117773a13241bba395a44883cc1660, d219cdf0a4c943628f24a080f3cbf1f0
- **85.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e4c589ee56624c90ae66c87c8a4eae00
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 677, "y": 659}, {"buttons": [], "duration_m; visual=unclear; refs: d4bcc15cf3c6479ea70b186a9888ce60
- **86.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c415152f0bf40e5b42ffc36e19e45e8
- **86.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 749ec300c5e948a883ad92aed35effbf
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 677, "y": 658}, {"buttons": [], "duration_m; visual=unclear; refs: 0b5b83b4804e4f3dba0d2a1b710bb4b3
- **86.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74ef3edc7fe9440c954f13f6bb74ba73
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 677, "y": 658}, {"buttons": [], "duration_m; visual=unclear; refs: 2bc19df112134bd88bc90e69e2f56da9
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 652}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90e453dd3f94478e9986338ee56487f9
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 673, "y": 649}, {"buttons": [], "duration_m; visual=unclear; refs: 3ad4c4818f4d4c9c8eff83677c69b07b
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 673, "y": 648}, {"buttons": [], "duration_m; visual=unclear; refs: d0bc29690a7e4685812789436ce6061c
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 666, "y": 644}, {"buttons": [], "duration_m; visual=unclear; refs: 11794f3180d2412b95ffeb8090637893
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 666, "y": 643}, {"buttons": [], "duration_m; visual=unclear; refs: 7fa21b54e38d4172baa88aed7e1829b8
- **89.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eae0a2cc1b3646afa719ffc87bb749e1
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 688, "y": 636}, {"buttons": [], "duration_m; visual=unclear; refs: e08b59adbe1144f1aa0eb2392e2410c6
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 672c53b7ee6c4de7ade3acad23c81e39
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad5f7948218c4522943dc9eeec9356de
- **90.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 612}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cc96a0b56774b7386cbfbeca2e7966c
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 619}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70bb16441abf4b6bb93e7b980d873a6b
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: 124c4420488a4e57a73c1eab285620da
- **91.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [725, 640], "release_at_end": false, "start_f; refs: f1ca7df933b544c78f93cf1a4a739db7
- **91.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cb34fa9db28d42ddaa3a107f48f315e0
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 724, "y": 624}, {"buttons": [], "duration_m; visual=unclear; refs: 1e584a04cb02467ca505abba68fade45
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38a6603e21d9461f8ca337811ca897ee
- **92.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 718, "y": 634}, {"buttons": [], "duration_m; visual=unclear; refs: aae549097f8644128834df4f45cd9230
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 635}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4d0c3ba48e54a378efa6c3bd5444b6c
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd82e217e4c341ec9f864099646972d3
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 603}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ce24557befa4e14a8bdc340f9690232
- **93.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [641, 568], "release_at_end": false, "star; refs: ba5bcb963e1d4b72bd8ddae6715c1532
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1876; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 715, "y": 604}, {"buttons": ["left"], "d; visual=unclear; refs: 5b9b4d714b594db3a195c327c9e6fee4
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 607}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6771e5abb125448da55afed5eb4ea0ef
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61412fbb0a34472cb5edd48e1d1c8b2b
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: a788d3961acf4a509677837c2d96f72b
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3e7ef6877a7497cb279701e0aa6aace
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1932; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 730, "y": 579}, {"buttons": ["left"], "d; visual=unclear; refs: 1fc7fb51541c4472a635facedf89714f
- **97.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [730, 583], "release_at_end": false, "star; refs: f19ee3755ff14ff59bd408ce3869f618
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 723, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: b465e9447e4f42a5b4ac8ce2422bd861
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 722, "y": 572}, {"buttons": [], "duration_m; visual=unclear; refs: 5c433a27a23d49debe9cc79e3b540b4e
- **98.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b50ed54522f64e0db59ea4ae2c1d0ddd
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 718, "y": 560}, {"buttons": [], "duration_m; visual=unclear; refs: a36c13d6432d487d952f2380229dec30
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c047158fdf5742c29f77cf7109a3c177
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 712, "y": 553}, {"buttons": [], "duration_m; visual=unclear; refs: 17000ca917f2459e9949c8228989ff43
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: 883816da23ce4fbf892dd6a044fa0a98
- **99.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 699, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35abb3aa1e914f108f39af1cfbce4bfc
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: e16a79d3bd85482f8d788699135c4958
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 813ec88ee72f455cb67e134ad4a49f41
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 681, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 705117d8dadd4ddda78e58177758c3ac
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 678, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: 074338692cd04e79a72c483226bb53b8
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: f703ce6f81c74fccbbabe3f3c9b56e62
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: df354a64bf7d47ac845be955fc5729d6
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: b27a59bb82dd44a9938ece1aec163f6d
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e10f3fb17dd400289ab3b9185ceb78a
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2072; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 621, "y": 500}, {"buttons": ["left"], "d; visual=unclear; refs: 1eab38f90a004539bd356a071f078511
- **104.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [621, 504], "release_at_end": false, "star; refs: 7d9574e3668f4f2ab21dcc3e0376f2ab
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 620, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5be7668968a4a3aadee27512734bea6
- **104.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90d8690eff4149b98ef2387ceae7961d
- **104.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 626, "y": 514}, {"buttons": [], "duration_m; visual=unclear; refs: c268614b8f454e9cb5c4f1bf53dd123d
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 627, "y": 515}, {"buttons": [], "duration_m; visual=unclear; refs: a2c685b9818b4c408ee94f52ef404902
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2112; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 623, "y": 519}, {"buttons": [], "duratio; visual=unclear; refs: 04ded093a17c4f339333a120c2268c83
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 620, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69b8a137a7a04a2e83d037b38b0bc4c7
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: f24a950aa5344c5c8af21b8fe580d9cb
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 615, "y": 519}, {"buttons": [], "duration_m; visual=unclear; refs: 2aa0712b0e324f58b8fac08058ceeeb6
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 612, "y": 518}, {"buttons": [], "duration_m; visual=unclear; refs: 62d53b0129594dc1bcffa2e889449f00
- **107.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 636, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5445598bec424dc4bd102df205688bac
- **108.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31f3f767cc484270841d0cdf9ef9bbde
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79ce608310c244b28b2da9ed24c8a84f
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe95ece97dab45e8b419eb8602976634
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06154df537bf4585957f00d6efabbc83
- **109.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [709, 461], "release_at_end": false, "star; refs: c7e2a39892134663885e7974ab2f930e
- **110.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a3410817b5554f4ebadaaf8d73ab6c00
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2200; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 706, "y": 495}, {"buttons": ["left"], "d; visual=unclear; refs: e01fe92bfe324936a8916502eac790a1
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3cda80dc50241639d84b5201e26853d
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: b39908c235a34fb18ec35d87216136c9
- **111.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fee6df7e6bfe45c5878f98c4435aacba
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 691, "y": 484}, {"buttons": [], "duration_m; visual=unclear; refs: 91b93dc76412453fa522ab1a52b57a7a
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31348d19b3fa4eeaace905c6eb83472d
- **111.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: afe3aea7568d4f62b101775293200d12
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 699, "y": 478}, {"buttons": [], "duration_m; visual=unclear; refs: a2147d4a2c504140bbe07fe24327c46a
- **111.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a7d6850550148b8a7ed46161227a9f8
- **112.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 704b991488b74f74b7c0053f944a0c42
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 732, "y": 453}, {"buttons": ["left"], "d; visual=unclear; refs: 60bc8ca3a77d43cf8c6a5caf55b5462c
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 155a0128337d4ed7b8773f597718cfba
- **113.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 751, "y": 460}, {"buttons": [], "duration_m; visual=unclear; refs: b122250f26e2451d95d2d480dfd9d9c3
- **114.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2280; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 834, "y": 480}, {"buttons": [], "duratio; visual=unclear; refs: 3e6520e059654079bc58dd6de0c49d2f
- **114.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [795, 434], "release_at_end": false, "star; refs: a09bfffb956c4b17b7d37b01b77f518b
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: c12c03d9d79d4845a16fc0143c5c15f9
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: b085d9c29ab7420dbc68a79ec224ab00
- **115.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6aedd91dbaa84de2805d4740f4b2a3de
- **115.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 812, "y": 522}, {"buttons": [], "duration_m; visual=unclear; refs: 37a58a2ba1b146598bb429b6837fe8f2
- **115.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d155e4f4eb341009698cc828293b967
- **116.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a94b58bb3c9f46e39bda7362d3212074
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 813, "y": 511}, {"buttons": [], "duration_m; visual=unclear; refs: 220b7c9a00884723b88f6c1301410c14
- **116.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1604da592fb45c7ace155c2a456eff4
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 799, "y": 485}, {"buttons": [], "duration_m; visual=unclear; refs: 387b8f25217c4379a880a750fb7847bb
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 799, "y": 485}, {"buttons": [], "duration_m; visual=unclear; refs: 977604cfc4b145f4aca4f7fc56f3798c
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 813, "y": 496}, {"buttons": [], "duration_m; visual=unclear; refs: 5fe3490824404e7f8f39a7ee2aa13790
- **118.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f4c825fe25c14e82905412c89a3de858
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 816, "y": 474}, {"buttons": [], "duration_m; visual=unclear; refs: d61cfaf115a3410d92d46955a6a9689b
- **118.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3a9effbdd0a406282f53e5d66221141
- **118.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d1fb6fe0dccb41f0a7877f5dd71b70fc
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 797, "y": 470}, {"buttons": [], "durat; visual=unclear; refs: 91487ca7fa7a4458bd11affc49b28678
- **118.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e194905a49e4652be6f51a2f4116afc
- **119.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cf3fd72915014f4d82c3cc8f3a70e97f
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 815, "y": 503}, {"buttons": [], "duration_m; visual=unclear; refs: 0a7ee1dcc3164a3f97b2be8ea93a0ad6
- **119.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67863a94fd494ce3b0b3c86b127f60b1
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 124efe9cb87c4a3c8f2578fd04e790ce
- **120.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f6e583ad20194955b67589ddcea1c432
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 816, "y": 478}, {"buttons": [], "duration_m; visual=unclear; refs: d21dca50a32f49f58f96bbe1a3173ea4
- **120.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d639b30a68614147b49049d29774ad49
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 815, "y": 478}, {"buttons": [], "duration_m; visual=unclear; refs: 558a4f4b363148cb88e47a00019bf5db
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 121.2s; refs: 3223196eda914d69ab3d3ca8042964b3, 483eae9990e04a5f8112173ad7a57d66
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2ab06ec6df74ee8a8c4694af8131b9a
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e258f4371e64690b995de8cc7cbb133
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9fad8b3bdbca4d09b93358475480bebc
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9e86a27fd7d455d80f15c12943365e7
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9116e7d611c240a98d7f6b90031d301e
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89d61cff3a3f4dc4866b16c6f455edcf
- **125.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: b930b47e54174cb8925c7da03d088ff8
- **125.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [783, 472], "release_at_end": false, "star; refs: 208eb89361854f59bded3bdd504018d5
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2508; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 753, "y": 502}, {"buttons": [], "duratio; visual=unclear; refs: dc1c198e04bb49a290d7e503f998a7d9
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2f4a1effab64f0bb438fa11c889355a
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9f6d12fa2904963bb38b8016e97384d
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb252a03e4934814bea08ee575dca362
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: c15b62eb395047b9bf7f8991a1b133c0
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98fa66f785cf4fa58d1297c1b9e2bd25
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43e4290265f7497b99113dfe67f6abf2
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa1ec3e7d13046419735573ffc278597
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: e88f3365690d4ab5af693819d2110ec0
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca6d09dbdf0b43e7992f423e86b1fb66
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: eabfed9bab3f401ba4a1919da6269c4c
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f094f2f18a048e58b0ac07c3da4b610
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2628; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 793, "y": 807}, {"buttons": ["left"], "d; visual=unclear; refs: 7af688679dce49baa43cf9073781c4b0
- **131.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [880, 685], "release_at_end": false, "star; refs: efb9a9d6521a4368847477dc03c10ecc
- **132.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3f008dbfc1d742748ca3af29921d8832
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 786, "y": 783}, {"buttons": ["left"], "d; visual=unclear; refs: e5a3dea1f72b4401bb7975fc42e0b23b
- **132.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36fa9022a3f74987996a69627a814169
- **132.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a4beeeb3ead450b8647e3141ad2c54a
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2656; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 751, "y": 782}, {"buttons": ["left"], "d; visual=unclear; refs: 44d6f450ecfa471dbb053885a699fd36
- **133.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c8122043bdd440caa35db70afa3093a
- **133.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7daca2c0f4dc4eff810fa9fdaa9c3ece
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 732, "y": 817}, {"buttons": ["left"], "d; visual=unclear; refs: d98fa8fe56d844d1a37c17fb513b0f28
- **133.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46ea275187824e20b18efe30677c1f15
- **134.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e89d7fdb01ad42dfb82cfe1eea9c51fd
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2680; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 729, "y": 842}, {"buttons": ["left"], "d; visual=unclear; refs: 3aaf3d2a4b0349258436af28bd5c203b
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38d96a306c904108bc95130243d2e193
- **134.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 835ed838e4bf445ea921596fa9d2c5a7
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2692; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 758, "y": 871}, {"buttons": ["left"], "d; visual=unclear; refs: 1aabb131ee42473bb378ce2e3fc5a8d7
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 303e801039bb4584ac175a4c12364f34
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2696; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 754, "y": 863}, {"buttons": ["left"], "d; visual=unclear; refs: 858d38b6eb0a45a1bf116de7506d9aff
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 852}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0489866eb6184ccbb4f47cd9a73907f5
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 877}, {"buttons": [], "duration_ms":; visual=unclear; refs: 166f4477acce4f9882fe5a9e6a7799b5
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 917}, {"buttons": [], "duration_ms":; visual=unclear; refs: 090038f81f684dd5b66c4c528194c7bf
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 973}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d6e0bcdfde346ffbc604db7c0c707a6
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: f84ad7dc96f041508402204f394f2478
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d34d47d4af146c3bd56e8e2f5eabf1c
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 971}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a06c2827dad4c698e5eeeeb7e999db6
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 699, "y": 931}, {"buttons": [], "duration_ms":; visual=unclear; refs: f31e692504f742f78086dc87582a96d6
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37fc4159d3e54bcca8fbb840e510890d
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 140.2s; refs: 55f377ca1a7a46b09ad9d88f8bb4cd83, b6b7768961dc449fbc99d52f8b61e1e2, 7598949f7867437c9e81f4d3a6ee6ed6
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 691, "y": 945}, {"buttons": [], "durati; visual=unclear; refs: 58f5767bf30e48289ac2258cb5ec337a
- **141.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [691, 945], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6d4b8cc44aba4b74b8a0477c16a574bb
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2852; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 691, "y": 945}, {"buttons": ["l; visual=unclear; refs: cb0a66197cd04140a94e7371ddc59794
- **142.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left", "right"], "keys": [], "mouse_endpoint": [691, 945], "release_at_end": fal; refs: 3de79fb6cb5142148a6834735b425d24
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 144.0s; refs: ed00dcf19c35427c8785de9d85774495, 6b70eedf1cc742dcbaa82609ea92b024, 62400c0e54fd450c85f7610358bbd225, +1 trace refs
- **144.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 966}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24be3c47330343f2a6739f4f9a1cec21
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 980}, {"buttons": [], "duration_ms":; visual=unclear; refs: 308db7adc73a4a2aace6a5b7f300c5f8
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 987}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba19edaaaacb45b5bc156e2a6f5a4bcf
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 987}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 148.8s; refs: dea43d16d2c6481285ba3b9b1a7ecd15, f161f7a2c6e64a1699088ce1a8270120, 3384fa30585341fabfca264fc8bfecec, +6 trace refs
- **149.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 993}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fdc0763ef644af9b3f4d726d897c72b
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 993}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2415877fde1343058942df9696855b9a
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 996}, {"buttons": [], "duration_ms":; visual=unclear; refs: cdb1ad7d0b544f279483f34e12a55c84
- **151.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 233e28ccfeec4936b6335213da3e6b1a
- **151.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 634, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3519cfdb785469faf3fa01536576682
- **151.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 634, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: a72653f569144cd48175a94bbd8adedc
- **152.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [634, 999], "release_at_end": false, "star; refs: c0dc056e8d7546ba98b307031f1be616
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3044; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 634, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: 510bfb117872471bbe51a6d177ccc26b
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 634, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 153.0s; refs: b08b8185cfdc415980be4f78a1c712dc, 7833451af13e4eb291164897e2499bf7
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 630, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36b6e831d2d743caaaf08e83e46d737f
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 835e7c8bcaf94e4bb8c85e2309a4c59b
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 581, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57525b6b4a764421b20bbba7767a580a
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: a496595529db499b992dcbe9b87c7059
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9130d32f67504967ab0cfbde961c30ee
- **155.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [571, 999], "release_at_end": false, "star; refs: f3201494b43f414c9832fc5327599242
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3108; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 571, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: 9e10f47a0cff443a90a1678ad3a57116
- **155.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 572, "y": 978}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fc65a3b80874f4a8f8f09003dd13519
- **156.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 561, "y": 916}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2560531e8829467d980362fd80f6a755
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 530, "y": 901}, {"buttons": [], "duration_ms":; visual=unclear; refs: b227e3813b8445319b183780b19e4b74
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 529, "y": 901}, {"buttons": [], "duration_ms":; visual=unclear; refs: f184df55cf314be1b00d033fce15afb1
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 575, "y": 902}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c2ae018a50241878d6b648c5a630092
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 902}, {"buttons": [], "duration_ms":; visual=unclear; refs: 375bceb6b3204335886de3d845e36ee9
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 638, "y": 902}, {"buttons": [], "durati; visual=unclear; refs: a9d820a9edbb444480d4dbeb0858f9dd
- **159.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [638, 902], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 51d790a377cf4e60922eaf6a2f6300ff
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 902}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c4e653b64b24a36a9f05720bac3a491
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 906}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1bb56dd1b0de4965a0760855c1db9045
- **160.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 913}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6d934006c524a938d4e67d51c1529ea
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 914}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66460241e6e847b3a593efeb39b02a3d
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 915}, {"buttons": [], "duration_ms":; visual=unclear; refs: 939da151e45b479f8edd6d6bfa505b48
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 915}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 161.8s; refs: fe0304df7bda4d51937aede187832a96, 39195e6b6feb4756a1d297ef6922fcfa
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3dba2a15b882408caedd00bc1675b8fe
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3272; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 573, "y": 936}, {"buttons": ["left"], "d; visual=unclear; refs: 298752ee179c4d85b1a3832def0e41e4
- **163.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [983, 906], "release_at_end": false, "star; refs: 959bfe0ac81f423c81ed272024ba1cb7
- **164.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7c0e02697f5d45669b466f59d9954af8
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3284; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 547, "y": 935}, {"buttons": ["left"], "d; visual=unclear; refs: c123a688550a45cb82e5e584e861be98
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e73df02fd093441b86fc2d20e4629bdb
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 464, "y": 935}, {"buttons": ["left"], "d; visual=unclear; refs: c5bf4fc0b1164c79a50ca02c5decff86
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3296; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 475, "y": 935}, {"buttons": ["left"], "d; visual=unclear; refs: 43bc874384ad4497a01d2d5aaa5aa80f
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 564, "y": 932}, {"buttons": ["left"], "d; visual=unclear; refs: 8c3103d6ec5c403980f9bc2f5abe0cfe
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 467, "y": 935}, {"buttons": ["left"], "d; visual=unclear; refs: 17d07be7dff74f0d8d709f9086b25348
- **166.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8de3b59b822b4c2795e3e15700dd78f6
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 502, "y": 932}, {"buttons": ["left"], "d; visual=unclear; refs: c096f4b630234518a9e258e216276fba
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed1237077426457b8da3791b2538b4f9
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0381ac0d248d4cdf808357c2a7a4c4bc
- **167.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 167.8s; refs: eaed2771e836481e97a2fb2dc7939322, a967b7f82684419294e104eeee7c4e66, a7530adef4b64ffca40279a938aa3e8f
- **168.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3364; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 496, "y": 932}, {"buttons": ["left"], "d; visual=unclear; refs: 29d02a939b044a55b7835d62b2e94554
- **168.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [496, 932], "release_at_end": false, "star; refs: 3c3f0672492c47689f25cb105092b855
- **168.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 169.4s; refs: 3baa327f75464df0b309c0b07686b9ec, effc626485514aadb0792f9d838d3d57, 8c543e47053345dcb3102f913f6f41d5
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 552, "y": 928}, {"buttons": ["left"], "duratio; visual=unclear; refs: f14bbda02cdd44bf8918ee01c6c626d5
- **170.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [822, 911], "release_at_end": false, "star; refs: 7db1a39742a041d5924a619b87b41b6e
- **170.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bc7315edfe474321ae83bee70e2c25fe
- **170.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3416; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 438, "y": 929}, {"buttons": ["left"], "d; visual=unclear; refs: 65b2c09a215d4224a633c069a8c2cc99
- **171.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a33c38a67fb84f85aca1e925cfb53bbf
- **171.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2992a69332364ac09b1c7410e4aa9016
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3428; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 446, "y": 929}, {"buttons": ["left"], "d; visual=unclear; refs: a3833191ffdb4af78927d76ade7bc14c
- **171.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d556beb4c4b04781b6da0deeefa050a5
- **171.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 929}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63ad0e1506d248788e74326ba2b8f82f
- **172.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 929}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b1124abb6c74346a9462d49e9961766
- **172.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [445, 929], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: be46a42b7ae2423e9e6af374c85ec3d8
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 445, "y": 929}, {"buttons": [], "durati; visual=unclear; refs: c0f7b4efd27441aeaeff2d18ffca9729
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 929}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 173.4s; refs: f83a93ca00794c36ae1bc82eaa5178ab, a3609525ae524425bd55aa0db4a6b2e3
- **173.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: 505980dc73fb470a8a62af773a4764c3
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: d19b64d1b0064a38b2fb1d6cecd17da8
- **174.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [438, 932], "release_at_end": false, "star; refs: f13a9bf9150f4055b990b9d8e6baeb9e
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3492; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": ["left"], "d; visual=unclear; refs: 2745100b8a644f528375f234b9bf67b8
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 175.4s; refs: 26799ee6031f4b3c980fd6a6a3c16bf8, 01eb21ad0a6c4f7aadfb75931d8d4785
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: 398d8d9ba4fe4a82ae62adb8ad060799
- **176.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [438, 932], "release_at_end": false, "star; refs: e00dcdcae0ba45deabad5baf2734c529
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3524; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": ["left"], "d; visual=unclear; refs: 115660f5f85848f4b5e6e45dd25c9ba5
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 179.4s; refs: 0d1d411a7b334d2f8dc09cfaac4c43a6, 34bf5fe883c840659c57b1618f787f44, dee7f63fd05549da8531529d739e56da, +5 trace refs
- **180.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 402, "y": 965}, {"buttons": [], "duration_ms":; visual=unclear; refs: 998da24f808245c09e2003d4ff415d4b
- **181.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 402, "y": 966}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf4c0b0a36684b40a2e0f83c5fe49e10
- **181.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 414, "y": 952}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06764063429743e1bca20311df10efe7
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 407, "y": 959}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cb7a7c6f4a34fe0b1fa6af0bb4c56b7
- **182.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 406, "y": 960}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9d9a970bba94c9a8c4d48f181a77c17
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 406, "y": 960}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4e769e84cf64434a58e91c8e41e4b98
- **183.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 402, "y": 959}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2b9a2b2e62b4d6b94732a1d4b2e1885
- **183.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 987}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8d89d41f1f44ce389dc9870630925ab
- **183.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 362, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8768aac3a62c4302a80381d7f036a144
- **184.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60c1ed7f1a084b538fedc26bd69a4a47
- **184.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 185.0s; refs: 7681553f56ce41c6b5dc8fcd22a8c70e, 3dfeb12536044a2cbc23988bee700061
- **185.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 650893acd34842d69ccef8f09e5fdb07
- **185.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: af2e73027a8747efa090cc7168f7365c
- **186.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [366, 999], "release_at_end": false, "star; refs: 3015819e1c3041a18cf6e3b596488ef3
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3724; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: 4623825ee6ff4273be8dbd6b478c7a01
- **186.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 187.8s; refs: ba65c76446944259b8524a2bddb5e6e6, c41e3d09be66494cafdb99ac50da4d34, 5875d15ad9ba4cd58699868006b2da82, +1 trace refs
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 366, "y": 999}, {"buttons": [], "durati; visual=unclear; refs: 56dbbbfca5824b4e960574c745874cbe
- **189.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [366, 999], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 85b0ae4e3e314d81bc68af6ce70b55f8
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 192.4s; refs: ee47e44f5fae4178aa41ae803bc47295, ec02f228428e4632b2742cef1c99b6bd, 3e19f1fdf5a84c5c838840e9c1359abe, +6 trace refs
- **193.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50577e1ae1b4484da8b5ca318bceebbf
- **193.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [366, 999], "release_at_end": false, "star; refs: 4e40053c3c064f75bf0bcfda6a595495
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duratio; visual=unclear; refs: 445f320f4f5e429db3036fb8b460e0d8
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77584cb1e619489f800cfe18ac607b74
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28850e1daebf4eeea8ad6e70095c3371
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3892; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: ccb418c4586c40a38827d75a67daec2c
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8117051ad7d24520bcbfb07eaf06540c
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbc91bb8a0cc4b33875ba7799ea68c6d
- **195.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3916; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: 27f0ee25e10d401d86523040b559bae4
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 197.8s; refs: 11960d84565b4f65bc4e8ba19c398947, a03ae36b984442db8b76b6b945a63614, df9ab40fe26a4f778e109889e86d5c69, +2 trace refs
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b68ea5c30494c4999541264465e6809
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: a80cde371e8a4e198c182c1ba3792fc6
- **199.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [370, 999], "release_at_end": false, "star; refs: c854b0d716b741469338a8fc1afbbb72
- **199.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3980; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 370, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: c755661443974f00a47513a04723858a
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 380, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: b42021180cd043d892d2edae9220c612
- **199.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 380, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: e22a2b08c0d848cda60fa1e95eff8ff1
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 329, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e4708484e1547e4ae465c165bb67523
- **200.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 317, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3388bff40b1d483ca9a67e6795be9be6
- **201.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: e07dfb084a5e48ef8e441f77e1b9dc24
- **202.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53efb81d24d346cf9f3891b11e09ce2f
- **202.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [261, 999], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: fffac6c8b1554a38a59af2ce6adc5557
- **202.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 261, "y": 999}, {"buttons": [], "durati; visual=unclear; refs: 125238b74843406c8a5ea82d37d0ea79
- **202.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 261, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: d74e37b5310041a2981e85ae3a636b25
- **203.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 257, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11a4d7927af74c57a76575a2371a152f
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 257, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 206.0s; refs: a2e88487ea864ee6b98040339d1f094b, 0da8ebbbdf4c43e4a639c77ffd533a54, bbc48e30be3344e7b0257dd28287c780, +4 trace refs
- **206.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 258, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c3a11499620446cb8943e4df809def9
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 259, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffcb8822d1bb41e2b1630e31d1044ba7
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 259, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 208.8s; refs: 91647d759b774a2994f95e214e2c22cc, b4d032ba7298493c9e97f575787ddaf8, d797013ae92c4c64b6d00c8036b2adec, +2 trace refs
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 259, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bb9a078fa4045b7916139967b669fed
- **210.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [259, 999], "release_at_end": false, "star; refs: 18c8d44ed48e4cda94402fa620f26df1
- **210.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4208; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 262, "y": 998}, {"buttons": [], "duratio; visual=unclear; refs: f448a7dd227c45d9b4d88dae3e8b994a
- **210.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 291, "y": 991}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46570c369e30497f9c0793ebc0376fac
- **211.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 258, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 026765ac443c4a49b8467fd993b2adda
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 254, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 792f7acea9ca4fa593e76ca4409ec855
- **212.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 254, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 215.2s; refs: 9fefc7148b82495c8fd2516551862710, 24268039ba504e7bb180ed17bff06d50, 741f221d8e7f4cd582a2aca41ab4afc3, +6 trace refs
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2a33cce833e4f70a12e4d4715de1fa0
- **216.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0510547b8cd941559d8363696e09aaef
- **216.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 250, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c75f49b11dd4087826e45edc8711274
- **216.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 250, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 217.2s; refs: 089e781c812c41ffad8a21ce36618244, 134d1bae2c324ddcb6e2b0f3ad890cab
- **218.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 250, "y": 995}, {"buttons": [], "durati; visual=unclear; refs: d1e034e7a4f6400fa685c558dab27774
- **218.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [250, 995], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 164770719357445cae7dc0d5ae2dc4eb
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 250, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 225.4s; refs: 7220314a43a748d29f4eb46c9e564d7e, 0c135594f3f44c2ab7aba0c1cc6cd16d, 593f04839cda4c8ba80524e6e673b955, +15 trace refs
- **226.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 244, "y": 988}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6229e98ec7e5437b9ca37803ff6cfe6f
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 244, "y": 988}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 228.2s; refs: 71f8506c75d0404f8833ce95125fbe9e, 65e950cf7a774094a4f141973813bb25, cb3140fc9d874ba8b38dcee44b1cbad5, +1 trace refs
- **228.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5af23e1315e0472a860f6cbaaab869d4
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1da6b78eac314fdf9616ed972b0d5a0d
- **229.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 214, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: eefe00bc91c84023925750f6d0993e56
- **229.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [210, 999], "release_at_end": false, "star; refs: 40a535b2c94943f3b8d6f572e96681df
- **229.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4596; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 214, "y": 999}, {"buttons": ["left"], "d; visual=unclear; refs: 69f3f3f86b724f8fbf134bfda209d8f4
- **230.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 214, "y": 999}, {"buttons": [], "duration_ms":; visual=unclear; refs: 978c877bb82c490da8695ac736b61a6a
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bbc91da388745449771e0353742281e
- **231.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 231.8s; refs: 7bcff83d9ab14a1c9dc60aa25c727bae, bc9da609af0241de80515800c454a873, 6f9ddda881f149b2aa83e83481310777
- **232.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b7946bc80724eedbeb7dc11417eea48
- **232.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [213, 995], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: bb33e453ec2747c6a2b3af47274f6ef8
- **232.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 213, "y": 995}, {"buttons": [], "durati; visual=unclear; refs: b4b89b1cf1394846a40200030eb4df14
- **233.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 995}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 233.4s; refs: 39940fc240f24712b71293b861373dc3, 03e6fe2fef5e4be4aca128127fb1518d
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 984}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cbf29915a1f46658168dd2f295441ad
- **235.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 227, "y": 932}, {"buttons": [], "duration_m; visual=unclear; refs: 958bfc23b4bb4ef2ad95e5dcd171eecf
- **235.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [227, 932], "release_at_end": false, "start_f; refs: 0cacca7a3c374879b630be66cf65312e
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cd8fea0e210400d8ac81ffdfb3065e7
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 227, "y": 932}, {"buttons": [], "duration_m; visual=unclear; refs: c961c8148fcf4a9dac9d3a1cfbbb4ef0
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 224, "y": 939}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0282da5dc84549f29b574ee15e2799c3
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 202, "y": 964}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0f826c21fba4584951fc4c5df9c0b93
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 79, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: bd9169da6c3140c6a3f0e2283da8425a
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 71, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9ca76537629e443093651529d5c98b84
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 132b2114f33043eebe2cbbe0c3a12d3b
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2bc62c9f8e8c4e8a9037a0d1c0c15e05
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6761e228c4ba4d908d13ff4cc0f35d20
- **239.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [67, 999], "release_at_end": false, "start; refs: 5e6e1b5564fe41c7acc1cc9cb88ea20c
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 67, "y": 999}, {"buttons": ["left"], "du; visual=unclear; refs: 78fba5c452244bb0921d1bd61d2e24df
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 60, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 55e1c5378756438486505d3669d6cb8c
- **240.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 36, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ea5a671c8465422bb4705d9cbeb049c9
- **241.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 24, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 95decd07174640b491c36480cbb06f53
- **241.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 17, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 72563d634b44476bae6baa45b02e6de1
- **241.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 10, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e78920ad3afb432e815cc25f710cbac0
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 2, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 8f703089b7c04724b5e896e5b3fa6413
- **242.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: be781afd031a43fe94ee95666918fdec
- **243.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 3 times through 243.8s; refs: 3b8a3c56a95343d299f403eac7ff3e96, 57d54d5ccd2849dba28b38f5ef4ffd50, e02d4d631bf04959a552e11b1b395c8d
- **244.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 491206c46fe44a8e8eb9ba36e374ec50
- **244.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [1, 999], "release_at_end": false, "start_fra; refs: 54072e1839c1453ab56ba4e1f7277a1b
- **244.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8b7b469057924417a4a97419106da947
- **245.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 161d7c118a454deab3eb4cb3763e880c
- **246.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 58cc1764147e47d8a582bd3f9485534e
- **246.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [1, 999], "release_at_end": false, "start_fra; refs: 41a9611af3384af182bdbb3b48801d79
- **246.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 52b7265bd6e84538bee0eb4d16cba25e
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6529d1c12f7441de8c2f0ff977cd3011
- **248.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 999}, {"buttons": ["left"], "duration_; visual=unclear; refs: b5fe320aceab45df90c7e042baef12e5
- **248.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 999], "release_at_end": false, "start_; refs: 5f062d8d149f457d871bef8cac1c5a9b
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 996}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ae1aff1b800042ab9156b155131427d8
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 11, "y": 967}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fd25eca3be694933aa2e6065e990e09e
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 25, "y": 938}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ddbec11c0a2d4208b06a5f11c578395e
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 29, "y": 932}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2079a8f8d8074c268d5d4d46835a2a66
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 55, "y": 939}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 530052aa68e04227bade8e8445265cd6
- **250.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [181, 969], "release_at_end": false, "star; refs: 1d59e0b1cb394860b58b4d1c1afc9f4f
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5012; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 55, "y": 939}, {"buttons": ["left"], "du; visual=unclear; refs: ed520db3ef4f4dbc9c2981224f36e535
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 55, "y": 932}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9b60649948054218845b603b77d99f7d
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 79, "y": 914}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 624edc2c8cb54a1693d2c4b7d52483de
- **251.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 920}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f70e03273d849b5b6daa68526f016ad
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 920}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6dd9876c54347478183b583539fd90d
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 920}, {"buttons": ["left"], "duratio; visual=unclear; refs: 4c72b5cdb23c4d25809590952eb7bf9a
- **253.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [107, 920], "release_at_end": false, "star; refs: d6a34e3df89342d48bdc1c2bba8d9551
- **253.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 920}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bc3b4572fdf4fdcaabdb6f08530003c
- **253.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: 444011cc41904527b67b0ef3b381cc32
- **254.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 255.2s; refs: d332f364088744e9b1577e93a80c62f4, e5dbe36f49e646b0b75d965cf79575da, 7429f2a167e84da2a06c2628cb54d8cd, +1 trace refs
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 1d02677d8dba430bb4ac7c730108cd5f
- **256.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [107, 921], "release_at_end": false, "start_f; refs: 1dc5cd82ea1048b98398e7f54ca8def6
- **256.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: f4224f014148468180f73a9aa16822af
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4150c60c06be403e8759f1ac3427476b
- **257.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 385e8d2d9dd9429ea8337c0a40968d89
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 6d594ac60fc548f484cc1545742ac3b6
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7216ca36bca44e32bfa0f04829f467e9
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 04d83d8542aa46118461d7543c8a96ed
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: a50ae08534954e1b9a3c80caeda14772
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 1a5049a546354717a61003adfed714cf
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 107, "y": 921}, {"buttons": [], "duration_m; visual=unclear; refs: 5f1934a68ef44ecda49c77c06ef7dca0
- **260.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 262.2s; refs: cb33f8a1c46b49b28a4498214b44e2f4, 770eeef78f4641ac9f3fc276cb10f357, 5c982d81863c4b16b44000c860dd30ac, +3 trace refs
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; refs: e81da6016a784dfd85addf07aa77c261
- **263.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [107, 921], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 0855a621a2e147f49e164019b863966e
- **263.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 263.6s; refs: c6db130810a148d3a0f836111724a65e, 5eafb92fb0d74396821cf104bcef8eb4
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 107, "y": 921}, {"buttons": [], "duratio; visual=unclear; refs: 02a7d0a278d94a88b1e3c8bd46beecd7
- **265.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [107, 921], "release_at_end": false, "star; refs: 786c6e3e6dfe48cc99db9d2b4aa1c2e7
- **265.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 114, "y": 915}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00fb0c94004942fe86613b62918803e0
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 118, "y": 912}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5aceb262a66a4c42957687628841f34f
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 118, "y": 912}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 268.6s; refs: 8e8142101e724738b1f79156cd921084, ad7d6c97f1b84bfa8462413675ab66eb, fba2ee2586054f6495686ed068496d7a, +5 trace refs
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 114, "y": 926}, {"buttons": [], "duration_ms":; visual=unclear; refs: a76fc226d7d748dcb099aa728cdaa022
- **269.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 102, "y": 954}, {"buttons": [], "duration_ms":; visual=unclear; refs: f12068367b544383960a24fc7b3fb40a
- **269.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 90, "y": 976}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6eba6252fa42429d96093c29b8d281f4
- **270.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 86, "y": 987}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0235f98c9cc044b0a35b18f0581aa3ef
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 93, "y": 976}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 74892bdef3414eb18a3076479496fb56
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 96, "y": 969}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 288e804834f8466cac7949ba19b91aa0
- **271.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 96, "y": 966}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 71f168c8af324f0d9c0bf58389c03c90
- **271.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 97, "y": 962}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 911c7d7a406c4a118b5eee1d003d7586
- **272.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 275.6s; refs: b34a0ec6dbb64e29b5afc8c73f5c0613, 1ffc1c6166244748960b61990986ac72, 8923e57ecbcc417ebf8d2df5d6e72bac, +5 trace refs
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; refs: 70e085650f5f4c2996cce32a07f14884
- **276.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [101, 945], "release_at_end": false, "start_f; refs: 2946bbea6ce1443cb6a3fb61da5b08cd
- **276.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; refs: d4b95ba1f36b431eae7b905f0be05a28
- **276.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; refs: c74e698996424f8cb37a6fd708318dfe
- **277.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3944af95ac3249849ad5f83617d0a97e
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 278.0s; refs: 8edacb1f452c4d1d9833bdaed76f1218, 4a851e3eac0f4f2fa6e267c3e74617cd
- **278.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; refs: 6f148a5e36bb47c5ab6c292037140822
- **278.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; refs: 753b21a5ebb2444aa8efbc9745fb9211
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 101, "y": 945}, {"buttons": [], "duration_m; visual=unclear; refs: 226aacefb79c4b25b408d309d500e8dd
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 945}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 280.0s; refs: c9e196d8f30143b3aec090fc661d6296, 11bb19570f994286aa0f9e54a7642925
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 89, "y": 957}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e833aed894cd42d0974270a1b63ad8c7
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 77, "y": 974}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 305853d4084f4a3db5f641a2ba6134c0
- **281.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 993}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 42351974043b4235a135a897ab3eb6eb
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 993}, {"buttons": ["left"], "duration; visual=unclear; refs: bc01186f0ced4dc882af835f414b4dd8
- **282.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [67, 993], "release_at_end": false, "start; refs: 869ac9df742847cc872683c98b07f28a
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5652; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 67, "y": 993}, {"buttons": [], "duration; visual=unclear; refs: ebd78961cf8346dd828967eaaa38cd46
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 994}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f8b6d4b6b3d44fe583658ec30376fdf2
- **283.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 994}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 283.8s; refs: e9135cf72f0544eb929b87596d1228fa, cac5d236fa4c4ef4b573e4e951cdab92
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 993}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 528d4b7c47ee41b79912e298763a4b5f
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 73, "y": 990}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5adad458a57848a8963002802f2913ce
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 999}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 9d7d4a1af95e4318bc392e657e096f94
- **285.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 995}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 03e3b8062de842de8138375bd4608457
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 26, "y": 974}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e23760ff2d604d59a8b49bc94e473462
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 84, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1a6338970b494341bcf134472d6a8367
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 84, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 5 times through 288.2s; refs: c3da1f398a6248abb0d8819c4acd5582, 6fd94a37ae224f8a8548bcca22e0387e, 28c4d5168b82409484483562be793007, +2 trace refs
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 77, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d4db9e4a2d6249f6be9af84879256dc4
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 77, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 8 times through 292.6s; refs: 7f5c4d7356bf4183b8eeb7d8e1647a27, 7e125fde8eaf4b17af5fdce37ab08b28, 9d20d0ec34b64ae287d6c31ebb1bb7d2, +5 trace refs
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 77, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 909cd28099534ede89641bccf287bd05
- **293.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [77, 970], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 79c85f226f7945de9fa1beacc6486cd2
- **293.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 77, "y": 970}, {"buttons": [], "duration_; visual=unclear; refs: 350baa71f6424acba9d0fca0e3a8e7a3
- **293.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 77, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 8 times through 296.6s; refs: f7a4d25548024e15aa5cb8b20cb3a453, 25e9cd73c7bb4729a7f1cdbd3bddeff2, 71944b633e074468ab6b4373e069e471, +5 trace refs
- **297.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 74, "y": 970}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e356fa52795e4be485277f5a94553533
- **298.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 60, "y": 969}, {"buttons": [], "duration_ms": ; visual=unclear; refs: acb178523be84f528f206dde071d6147
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 60, "y": 969}, {"buttons": [], "duration_ms": ; visual=unclear; refs: dae9541d8637496dbb9a8ca5117f79ad
- **298.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 976}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9326f1e313214016bc29996236058988
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 46, "y": 990}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d77ee19865a94f648245c606dd37fdfc
- **299.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 18, "y": 999}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0912968f63584ee3adbce7cc354a9283
- **305.07s | G4** Inputs released during interruption; refs: ff8313da3cac4e08b68fa936648450f9

### blarglike — lumine2_four_games_300_seed67_promptfix_01_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 6.6s; refs: df39b6e4ded14da485078805713683c2, ba0ba503ce12433ba03884ced88f829e, 3c553b8d732842c0822a28632f4d89e4, +13 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9a536615fec5460d8eb4ab1beb10902d
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 407e678498a6420091dad1d256b83772
- **8.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 4b740f122dca4404a81933ca85c6fbbb
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 32 times through 21.6s; refs: 508f0675e06842789c0cca128eaef445, e72412f261cf46a48167f1f186604058, 9503a3350493418e82e0fb96a7befcc1, +29 trace refs
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 262dbd40f0f04d82b5b48ae62aaea561
- **22.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: b828bb8d47c44cb1b183eaf30e0e3706
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 045f208fed9542b082c54bc6ee48cd87
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 39 times through 39.2s; refs: b7957971cd8b4de9be2289afa8aac0c6, 0ec6063d9c3d4301ac72759d8df280da, 6f12da72ab7b4ee8a73e8a0de0e33940, +36 trace refs
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a45015c16834fc7bee6f36595f1c0c4
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05c565a682bb482680012de7761c2e5d
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 42.4s; refs: 2233f763ea044a41b70ae23a4cefda5b, daeb15c92798489d97d8d106e23aff7e, 545f22d7539d4683be8e52d55280f673, +2 trace refs
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37077222b4b04288bd0ccaccf2759413
- **43.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [797, 492], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 0ddc8cdaa1a14d38b6902d222bee53a8
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 48.2s; refs: f627ea22fe6a42d688e2a5b05ccc0fab, 31d72b0f164745a794793cc56b9dcd78, 03fd118e87b541df83403bd77255f872, +10 trace refs
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 797, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 5a052e0a411c4ff19b9cff6e882316b6
- **49.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [797, 492], "release_at_end": false, "start_f; refs: ebee90eb2212416c9e9c3bf3c4428f98
- **50.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 13b4bdef7a0b45d4a6cb64c6edbd0aeb
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 797, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 269fc1399aa34703bd0302bac5561bd2
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8e345e706ec4231b998328e41e64f32
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 17 times through 56.6s; refs: f78bc763404f4003bd43444885751d15, ade1551a72214de192cc12cd18041234, 49091622b8f942209a8987d98d7567f0, +14 trace refs
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: f17a60f3738e43749fef3a596061c39e
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90bd1a4b6230492db9fdb11d8cde4038
- **58.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [809, 496], "release_at_end": false, "star; refs: bfe29644127447b08c015667a5fb1b38
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 191c7024cfc9460cbc98d8bc5fe2aa6b
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7800c3622e6b4572af58d400a24e75ef
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4184d9c31ff743c3b8ca9d630f705030
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1c56d85788e45b1b668dea8b3cfa177
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7cf09e11ed14f6a928274617d9ebce5
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1922a81f6ff49bca8ab30670d33ad2f
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9f5a49f8fad4b43953019eedc2f614e
- **62.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8a8805989b744cfbafc055162348ec9
- **62.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 905, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 197d9e054c99431fa1663b0e284f3c4e
- **62.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 970, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5380c10796994097a69425dbaf44eae9
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 976, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 719b9a2b61c547e78165c328e50bd25c
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 972, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67e5680995f242de97960f54663e61d5
- **64.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 966, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52c6b070fac34911b03a08b36d9f7340
- **64.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a05d67d908c458a9ee27f8a6b2ef6c0
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85582d8fd9d043528e838e5df2872e8b
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72da6b6c96014c7e88b4f1525c136f80
- **66.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [963, 462], "release_at_end": false, "star; refs: 073f60b37c7c431aa97bc7214cc8d55d
- **66.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1320; action={"params": {"dy": -5, "x": 963, "y": 462}, "tool": "scroll"}; visual=unclear; refs: c08dfb114b2a49e1adfb8f787ff8eb62
- **66.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c1851b7a17e04b8e8bfea1b2779f7906
- **66.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1328; action={"params": {"dy": -3, "x": 949, "y": 499}, "tool": "scroll"}; visual=unclear; refs: 78bf6fb2b0bf4db4b16ac131f5a6767c
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1336; action={"params": {"dy": -1, "x": 949, "y": 499}, "tool": "scroll"}; visual=unclear; refs: b138ccd69b31496682d55ba0e75a942e
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 68.2s; refs: 7d92748337584ca2a1b0ebff3291a08f, 370c8ca9fd8348f396e1b071f967fe66, 1b34c17e0bf547b8ab714ceae1f1a438
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: dfcf8b80d0f34e478dbc780e94bf9d29
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 946, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 337e6368644f43479da12045a24065e9
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 946, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e770067debf94122bfa3453b327d081c
- **70.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab2b72e3d9154161aeb087007bd4a1d7
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 71.6s; refs: 85d8e289d01341e9a8b08c58df3fab6e, 1e913f63340b4e628174db700864beea, 0c7a8280e67d422085594640bcfe9d92, +1 trace refs
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: b579d6857ba2457086752ce2169f2889
- **72.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [943, 504], "release_at_end": false, "start_f; refs: b477507db4c84446ad07bc16b4e499a5
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 943, "y": 504}, {"buttons": [], "duration_m; visual=unclear; refs: ce0cf4ff661d4a69a67113533db072f4
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 940, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: f34b909f7194487ea091ebdc9b3dce5e
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 954, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f46543841e74c8bb6f825232818b4ea
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 996, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 691909983e8847038c754c947311c4d5
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 337}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1583689656204610b8c6ab87d0359aee
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1137, "y": 340}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9ff314982b7b4e89a3eb3e82677fde32
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1079, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 83f5a72965074ff99ad4793ba45b8c50
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1073, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 233a529f5e92429281e8eda410467fe0
- **76.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1051, 346], "release_at_end": false, "sta; refs: 79b5a0df871c4ab787624821006133d6
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1101, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: e2ba4de7a83e428ab95bc22d76e57405
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 70f889c7023943918f6b458f7e12ceab
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: f5453a8836774465931820c62c77bfab
- **77.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1133, 346], "release_at_end": false, "sta; refs: 97e06ede7df14703991a6cdf1e39bcd5
- **77.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: adf50cc61bb24534afed8d3b98e182b0
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 43273404ad854c22aac37a368321c1f9
- **78.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78f4149bd42b4deb83622de2d7f8922f
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 79.2s; refs: 35163f69f13e4243a4468468dcc3f1a0, 896ad31839c04aeca760331e1cd4d182, 2919acd9100c454281a2c3dd7b7e1993
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8612ac5295644cd6849ddef59d429abe
- **80.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 1b99a21380c941048912b40be685be52
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: a55de68626b048aabdf46adc36051c24
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3eedfc7fc1d440db949d81f74924c352
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: b1f8ad7b79cb49be8f1ac532c643a4b7
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 07f8d1fb1d9a468fb30fd0444950f922
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 1133, "y": 346}, {"buttons": [], "durat; visual=unclear; refs: acbfbb79135a4503b03d0fce987938db
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 19 times through 90.0s; refs: b07a93b319b44a06aaa84a13b1678827, 23a06c372edc48318eaa0f33fa221664, 346a5e5b075e4367ad559e72551e4bbc, +16 trace refs
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["1"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 158c1061536740df8b211d3bfbb68a71
- **91.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["1"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 20cc02ece74a4ee0bca7572e410229cf
- **91.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8f6892e84c8a4e41987bf060a6c4345c
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 1133, "y": 346}, {"buttons": [], "durat; visual=unclear; refs: ace0f254ee9a44748458a44d98da0e22
- **92.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1133, 346], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: e42b6e85c8fc49739c20b6d33f77752b
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 94.6s; refs: 3b7bb3a0ad884250a2ec878b4fb7015c, 6a9200043f294ad89ba721366346aa7e, 8396996b35c8415d9d0b42b9e5312ed1, +2 trace refs
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: eb80aeee464c407ba369c478dc120fe9
- **95.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 00814cc3494d4c9eb1f66ad363ddd518
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; repeated 5 times through 97.0s; refs: 463b7f3fee0e40b2801b74adcc4352df, ed4ddf4f6c624dfc9767cb09e62ca391, 3707df906d414dc8887194b58ea2f757, +2 trace refs
- **97.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e2439aa305b04a91b5d1cab0a894c5f7
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: d84e16cfe06a46d7916005c42f0664be
- **98.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b97e0dccd7564551a9b06f34286e1b5e
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 94dd67d0fa6040639292f1a735b13aaf
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; repeated 3 times through 100.0s; refs: 79440a15c8c44ef8963a946681f828dd, 26a56e3d9bfd401e999a5623ef2f7abd, 321d47b75d324ea19e1f334f01c4b8c6
- **99.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 9e65c080d60a4d439f4fdb5a77b0abb8
- **99.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49391ba49ff648dc9595e09accb9333d
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e04e8f2d81664aaf9d7951a0abd72798
- **100.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2a0b6e5f39744dcda98f74d12989b525
- **100.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d71bf1767d545f1972f098595acc8d4
- **100.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9c54fb1970b2430b895064485cceefe7
- **100.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: d5dcf7b8169f44918294cc03fce7f570
- **100.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 48e68641ac394ad88107edb047fb5b86
- **101.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b6f6e13b470d46a1ac1c1967ab54aa80
- **101.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 217214ee26bb4a76abbfab5b805b0748
- **101.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b898c0bf1ea49ec821ce90de4c9ea9f
- **101.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7be5cebdd16c4ed1bd311f7bef054e85
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 9d1ba228a30841a18f9acee9f8e12ec6
- **102.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd86957662704dad99aea95898945100
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 103.4s; refs: b01a13ae0f3847479d78319f5cb54821, f1ff3288668644b9938c585d3f2e9b33, 8b695d06fddf4b79837133c63dcca202
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 859eb62d0a2e4cc699c8c79d76c83bfb
- **104.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: cc479ea6d0814249a73f80423e017e8e
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 104.6s; refs: a1c5375cff774ab3be7741728a949153, ffee117c310a4dc29731b367347c9f35
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: bd495fe2becf4a29af1124d6db24a94d
- **105.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 669d85a9e7dd45988651b2a219994cdc
- **105.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 36c542295269449fa6687e14d8a57fe9
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 106.4s; refs: 1136c065de0e49b7a990c7631c3cbd97, fa852b09debb42629821c850f5c41338
- **106.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68922521a0c449cfae6ea089295deb81
- **106.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e904bd7a1dbb4adf9da460bde7cd9856
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4d880aec2184318953379e3606f71fa
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: c99bb70d3f7548d0a4275d6d786c907b
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: e7067e85b455491ea4869816066614cc
- **107.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 108.2s; refs: 5bd617383a0e4d0d9d592b3bd9e934a1, 3dd779f8b1634ac08b111f2b31348bfa
- **108.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e2f49bab05ea4957bab7271cb5001ba3
- **108.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f1014cdffea439588807e73d40ac436
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 108.8s; refs: 74997da2db1c4db09cb6eabe4dc015a1, b1132bc3d270454ba79c74998a19f65b
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 1891bec2f9194d8291a2928d8841af03
- **109.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [1133, 346], "release_at_end": false, "start_; refs: 8c8083fe3b204a6bb173023a19d13fb4
- **110.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 43e0b91dd8b848dca1a1d57907e235df
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 28567b6685354d6fbdbda4c970f1a5d4
- **110.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80b428b4a191456d858df69f3d813512
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: d0d83dfaf5674477bf59646485db551f
- **111.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8389dd41e2f34e5b99af345b78c6fb61
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 436251f0b9ad486ab34b917521a82f66
- **111.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e984ef4fc79e45dc836f48a38c845d0c
- **111.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0af69a8513ed40c4b5da95e4952dfae7
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 112.4s; refs: a3800c2399134c7ea55d7f064784d194, 72cba145a5544244b4b5aabf5c6a35e9
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3060171189be457090d1f88aee72f847
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 5e131b9428a743e4a1330076a67d33b6
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: a8749c95ace648f687ae2b85ae55b265
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: d862fee9b3bd4dacaf0a20103534a0be
- **114.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2474770868074dbdb98436980eaf952d
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1133, "y": 346}, {"buttons": [], "durat; visual=unclear; repeated 3 times through 115.4s; refs: 654756812c164133a9a8d1606570e7cf, 17f5b1389ad74224a5f15aaed8f09cd5, c70e292af1c74afbbdba4d6813922b7c
- **115.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dce256c172f488c9660205b8c0295e3
- **115.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1133, "y": 346}, {"buttons": [], "durat; visual=unclear; refs: 3beee63a59d04fcbbfe4eb9df5fc64e3
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 118.6s; refs: 5f3803f7c0de4ca1857a30f90bbe3623, 60423e121dd84a56af9eb77eb33f8f5d, 8082b0d5d37946c48a15b26f8ed73832, +4 trace refs
- **119.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0049d9f2d92a4beab2fa530638884e04
- **119.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1133, 346], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: db140ce897124e00b2080eeecb451b14
- **119.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 37806df9b26d4b34b00076b6daeae5c6
- **119.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 1133, "y": 346}, {"buttons": [], "durati; visual=unclear; repeated 4 times through 121.6s; refs: 4740eb68d11f4211a7f083a39abacf4d, 7cb901df604441af87602b222d9eaa83, adffabbedc60499b9f82db93249cb90e, +1 trace refs
- **120.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb16588e97fc42e892939bf7358c6c98
- **121.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3724e0fcdfb642e1abd2d4bbdcd8bd71
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b58353bc186d4939ae8cbead4a29ef20
- **121.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 507686b02ecd4555b2df460f976e2052
- **121.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50c538c0f3044b4d97cb07a7be9e2b72
- **122.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cdedac600b984a27880035e94dff08d9
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 1133, "y": 346}, {"buttons": [], "durati; visual=unclear; refs: c3fb5d6788514014b5ee873058a070e1
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1b64d8f5ec04a87b35c3ae13173175a
- **122.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8754715322294af796003f54641444ad
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r", "ctrl"], "x": 1133, "y": 346}, {"buttons": [], "d; visual=unclear; refs: 29beb9f3b05644daaba42417c0c13297
- **123.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b24a20435cfd4863bb691763d70f3cc1
- **123.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 44c28a40581a4a19863f73c71d3096ef
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r", "ctrl"], "x": 1133, "y": 346}, {"buttons": [], "d; visual=unclear; refs: fb2bdf45052a40beac4a2089563aa9a5
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7f22c1b346d494282c42890c278ff74
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1d2de3e4d75044d194f4d56830fbedf0
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 68b757360feb4b97b3bd075fd2ff97f7
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["e"], "x": 1133, "y": 346}, {"buttons": [], "duration_; visual=unclear; refs: 20a62acbc0784dbabdd997937cb3640b
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 346}, {"buttons": [], "duration_ms"; visual=unclear; refs: 84a77ef02094456f8d7ecb45a38e7b09
- **125.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b48cfd258c034f90980dbf8a9be75b75
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 1155, "y": 300}, {"buttons": [], "duration_; visual=unclear; refs: dd7d5ecd4d074f2aa3a37c15c227c313
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1dc05d8250f14dd4ae28bba2dfade9ad
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1156, "y": 292}, {"buttons": [], "duration_ms"; visual=unclear; refs: fc1e8543431747a9b3de473fac521ab6
- **126.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 89a50de3ca714debb90413358164125d
- **126.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 973, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc2259d8a65a4ba29648dfcb3d460dbd
- **127.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d22f6a8ac7141ff99495760f80f5ce7
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 944, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: a68a70e5c3cc402eaacf67e6ca4f66d3
- **128.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 959, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: a96c09504688478ebbbdcfb565566478
- **128.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1034, "y": 349}, {"buttons": [], "duration_ms"; visual=unclear; refs: 57b9c38f168d40c1b16ebc597240af3e
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2580; action={"params": {"dy": -8, "x": 1039, "y": 344}, "tool": "scroll"}; visual=unclear; refs: baae03b596594ee9bed4729b4f3b51d2
- **129.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1039, 344], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 069237683bac4efa9562ccf7b5ab4172
- **129.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b2c3054924494593a208d0f1febf6a8f
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1039, "y": 344}, {"buttons": [], "duration_ms"; visual=unclear; refs: cad0e63c53ad44deb1b31c597b6a995a
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a5da7f90090540bbb12f043b6ff9854b
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1039, "y": 344}, {"buttons": [], "durati; visual=unclear; refs: 0e43bc56a004434daba07556e74e5b1f
- **130.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1039, 344], "release_at_end": false, "sta; refs: bc5ed04e80164dbb83d86ba33f4403bb
- **130.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1039, "y": 344}, {"buttons": [], "duration_ms"; visual=unclear; refs: 521b253fc12b4a0fadca24878d1ede92
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 343}, {"buttons": [], "duration_ms"; visual=unclear; refs: cbf26778fbef4c629b0d914bdcb0be7d
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1082, "y": 350}, {"buttons": [], "duration_ms"; visual=unclear; refs: 60a16ce5f4714d18a722eb88be0ffd89
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1079, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3006846cd3924611bcfafe9b6491e288
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1079, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8f9e5fe778624e28bc88cae936e56636
- **132.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1079, 364], "release_at_end": false, "sta; refs: bda576832ee24d1a9e9ce18c42f63cbe
- **133.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 904570a1af444b11a8d88345a7faf942
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2664; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1079, "y": 364}, {"buttons": ["left"], "; visual=unclear; refs: 37ae43637bf34579918e6673d171410f
- **133.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4afadab34e34962b2c085bdd916a979
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1079, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 133.8s; refs: 07fbf3108ed8421dbe9e7d084111e874, ab1b580d4ca54187bc555cbcfe332005
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1076, "y": 367}, {"buttons": [], "duration_ms"; visual=unclear; refs: c134930de2644dacb8f3a4d53be1f198
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1043, "y": 409}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0664861ddc614995ac85e7c9dfd9acea
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1007, "y": 433}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8cc542d859fa4567bbeb4389bd3dc9af
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1021, "y": 412}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5022e3b002a04dcfabcd16446e3a3486
- **136.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 406}, {"buttons": [], "duration_ms"; visual=unclear; refs: 276e9321c5004df5b82465fcff0ecb7e
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1038, "y": 406}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0a08248dece345528e6bfc44951ecf26
- **137.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1038, 406], "release_at_end": false, "sta; refs: 0c3280ac54d14d5dbd7e0bdeca7e3e87
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1034, "y": 394}, {"buttons": [], "duration_ms"; visual=unclear; refs: 79bde23da11d428f801570f9f0d9113b
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 998, "y": 294}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb0dc5c6d04d4a08b46891c7307545fe
- **138.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 258}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e414abc27f0472b96ce3bc018697e5b
- **138.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; refs: c41caddbd36a4614a951af8773c43a20
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2788; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 108, "y": 127}, {"buttons": ["right"], ; visual=unclear; refs: fd02b3558b4448158c8d8f57b843e4c4
- **139.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [108, 127], "release_at_end": false, "sta; refs: f414c96d32954f57803a26fb0405194e
- **140.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 120}, {"buttons": [], "duration_ms":; visual=unclear; refs: e81e7e1961d84e8db329f772bb8b84f2
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 172, "y": 87}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0931c40d8c664f618000c682d972f856
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4c6b5db6c8f943538e52e6c37aea0599
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": ["left"], "duration; visual=unclear; refs: 7456ba53580c4f33b8f6e6d90e3347e7
- **142.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [126, 83], "release_at_end": false, "start; refs: 6395cecb5fc8433c81cc2fb2e9da11d4
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a28bb1d1bee246408c7e141830c153b5
- **143.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": ["right"], "duratio; visual=unclear; refs: 7eec0eb9bf164b1790d043497e3889a3
- **143.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [126, 83], "release_at_end": false, "star; refs: 8c031035478f489a87cd001d84fb0e12
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2868; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": [], "duratio; visual=unclear; refs: 07a4b30697f041b1b5d2fda1bedfcb8c
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 144.2s; refs: fc129e636cc8439dbadb115a6c728e50, 4bb0f425fd57459cbb998a877026dead
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 563c6aa41db5477db3053dafad78a4f0
- **145.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["middle"], "keys": [], "mouse_endpoint": [126, 83], "release_at_end": false, "sta; refs: 709a53e81b28489f94935daac31cbddf
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2904; action={"params": {"steps": [{"buttons": ["middle"], "duration_ms": 33, "keys": [], "x": 126, "y": 83}, {"buttons": ["middle"],; visual=unclear; refs: 325035fab791463d97236fa217a70f30
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2912; action={"params": {"dy": 2, "x": 126, "y": 83}, "tool": "scroll"}; visual=unclear; refs: 7935a2fa6c8e4f48a0a4d7686d8dc1d5
- **146.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d897e6cecbc54508b7b4aa40b3ea8ade
- **146.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 126, "y": 86}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1940979d2b464fe29d8f00da0dac1527
- **146.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 18e85bcdd933408e983192c177dc0af6
- **146.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 01b7358010a74e158b282aa938ec9143
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 147.6s; refs: 2af5dcfe89e84018a3e7d4d07daa0402, 870831492e934250a85ce0594c4a7aac, 8ea972a5ebaf4cfb81f9837aa1320aee
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4751d8b25ef34963870c85c07a22c3cb
- **148.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [122, 93], "release_at_end": false, "start; refs: ea5b2eab886043958417ea6b8b2db9fa
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0150781bb6d648a0b84bc694849c4367
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["1"], "x": 122, "y": 93}, {"buttons": [], "duration_ms; visual=unclear; refs: 4dc1044b73a0434d8c140a0ba9a01e7d
- **150.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["1"], "mouse_endpoint": [122, 93], "release_at_end": false, "start_fr; refs: ef75450c388e4b4ea4a1345ffe97887b
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 150.4s; refs: 80df15854df34234ae5deb90b8d1fe09, 9abe7f3b532b487099742a652790572d
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f9fc0c7dffb547a5ade87f49163af7ef
- **151.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["2"], "mouse_endpoint": [122, 93], "release_at_end": false, "start_fr; refs: b04775cfc644492bb93c1886a0b3e900
- **151.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["2"], "x": 122, "y": 93}, {"buttons": [], "duration_ms; visual=unclear; refs: c73f548cceb8418e96e16c6e58b01089
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 152.0s; refs: cd73d8d16b304272931210fed9a2337c, e5c59422bb934957b2ae3a21ddc8021a
- **152.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 121, "y": 86}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b159c9bb51924853b1e6dc416cfef027
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 117, "y": 56}, {"buttons": [], "duratio; visual=unclear; repeated 13 times through 159.2s; refs: 4d391bd682fa4a45b6372a9e23a29e77, 900d435470494bd68454c3765c1c7499, b5979fc48bc84b8cb3496c38cb2ef288, +10 trace refs
- **153.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [117, 56], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: cdf5521ccf794224a2e70a6fe1fd3fe2
- **154.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f52e8e0204f424a91ce12b2ab9cbae5
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f25e76e0263745f5a97ddbbeaa5df29c
- **155.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 89dad9bfbdf84b7f93fe10a3b818340c
- **155.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b1c8dfabdbf47629f428a49dadf9042
- **156.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 943f21018a734be0b1091392f0b76355
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dccc7eb7c326448d94f8296239b0b325
- **156.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e96037e764a249a5a1517faca1b99953
- **157.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3782e31f9c75419faaee136b79f94261
- **157.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bed61d8a81d3413c85c853806a2f0a8e
- **157.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80fd871f2883496f9392f444e1de9fc6
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 117, "y": 56}, {"buttons": [], "duratio; visual=unclear; refs: d94b201199ae4dfda304c60f1733d6ac
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 161.0s; refs: 8de214e8b5864681a2eaa126f718594a, 11810fb4e53049b4a6ca10d5e8a52272
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 117, "y": 56}, {"buttons": [], "duration; visual=unclear; refs: 2543db1e00f046f8ab07f840d75efbf1
- **161.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [117, 56], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: b812697bac584716bc9aa531d8d000d6
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6fa62dc3da964217b2f1e245fcbde4c7
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["left"], "x": 117, "y": 56}, {"buttons": [], "duration; visual=unclear; refs: 34ad8764a93945e88a1707c96cc67192
- **163.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [117, 56], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: add8b69f560246e5a3ebf0bcbe561448
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 20 times through 171.6s; refs: 101fac596a1f45f3942e33143d885e34, db3b83c4de9340af89b42b274e05976f, 73f9fc54303740888baf773a33c3d5a7, +17 trace refs
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2884c82ae7e141f792403e253e4b36b4
- **172.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [117, 56], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 2c07f943b35d49d99761fff49e66f812
- **172.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 174.4s; refs: 117aa7fc17d04a1c9ee36d050d35e1e1, d6edd4ea6be646a09aebbd7614049f53, 02328ae3a02f4aaa914646ab35c0495d, +3 trace refs
- **175.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 117, "y": 56}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 176.4s; refs: 09e0d172d52045a7aafad5794b8777b6, b56ba0029a5340e49ce4c8a9e4d1957f, 2bfe351c321f4842a074dd1bfd9c08d6
- **176.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [117, 56], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: f7b92f970d484dafbdde78c8068368e8
- **176.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 56}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 00b1b08f1cfa474a95fc3424497d8fb7
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 100, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b1bc1fedd8094a288a0bda02d65bc900
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 100, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 35887a01295e41a59543f1a171edd80d
- **178.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [100, 53], "release_at_end": false, "start; refs: e84d1e6908dc477b87877497d9415514
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 933002ff1bf843c6be576c0ee8e8ce58
- **178.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 5 times through 180.0s; refs: 5bf34aead7c349369335e78242f5013f, 7119ebab63f64cf6a08263aa60577c1e, 28a4a969853f4950a6a07f9e2b0a7892, +2 trace refs
- **180.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3608; action={"params": {"dy": 2, "x": 101, "y": 53}, "tool": "scroll"}; visual=unclear; refs: da7e308b4c544c868c5414c7e11ff9b1
- **180.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [101, 53], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: a3294827c5b948ffb5332a8d594ce842
- **180.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 293cbcd67c584c9584cfea84b25b7658
- **180.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3616; action={"params": {"dy": -1, "x": 101, "y": 53}, "tool": "scroll"}; visual=unclear; refs: 714ac8b4ca5d4d918a4b73f238e164f6
- **181.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3624; action={"params": {"dy": -2, "x": 101, "y": 53}, "tool": "scroll"}; visual=unclear; refs: b16c9cee58c646cc8a52da50f5f2a74d
- **181.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3632; action={"params": {"dy": 1, "x": 101, "y": 53}, "tool": "scroll"}; visual=unclear; refs: 8db62ded3d064d23be12e8f9433ff0d9
- **182.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 182.8s; refs: 80d649a2c4264ca3a99d7ac0a946402f, f1681e8991ad47c280beff5b9d1c4b94, d795c8ed98ca4831995ba140e5df3bc4
- **182.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 165db45b522a4b619d04444a98d3d740
- **184.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 101, "y": 53}, {"buttons": [], "duration_m; visual=unclear; refs: 4e691d7a8b964823a7c45a476610e1cd
- **184.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [101, 53], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 2e7bb602b3da48c7889385501adea7b4
- **184.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 5 times through 186.0s; refs: 4217b2cd0e004d59b49c2227589c3a1b, 1cde47f15e654f05a5fa6c585926ecfa, 6ad13ab885f447af82f1248eadb5fa96, +2 trace refs
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 101, "y": 53}, {"buttons": [], "duration; visual=unclear; refs: fe5a488bdf0b4b238ad3c28c7b10ed85
- **187.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [101, 53], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: b339ee90da3143f29aeee9a24089d5c0
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 53}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 8 times through 189.8s; refs: afc35f7707414733adbcf6bd033cc061, eb2e3fd3137a4c63aa2df1fbeb65df44, 1d8f162b03864d90ade3b9cdc8d7417f, +5 trace refs
- **190.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 115, "y": 39}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 806988fd8d8c49c981c8f6f068f8fec9
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9f924d6361124d52b5b10dc3ce347fc3
- **191.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 92b6e03871b54c91b8a5aea7b35838f7
- **191.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [122, 49], "release_at_end": false, "start; refs: 03de7c2ae895448cbad278cc7e1c43f1
- **191.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c3a0490615e04904b28392150afbbd65
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 122, "y": 49}, {"buttons": [], "duration_; visual=unclear; refs: dcfb0d59124a4e96b80916b6b8a8ffdc
- **193.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [122, 49], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 366255d028174bc49d84528cea27744c
- **193.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 193.8s; refs: b655343abfd249959d37022fa4a66eac, 44255829fa1d4979a97be790bf67d50e, e4e13553a7684a4484b2ee124f9c1773
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: cef48d63bb2243e8b522502fc0c51c0a
- **194.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [122, 49], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: c992d95f0b0a47619ee25d1a6a0bc1e7
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 122, "y": 49}, {"buttons": [], "duration; visual=unclear; refs: ca191e2e4b3543e48645771a5c721e0e
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 195.4s; refs: a34a21442aa6470297751f0ae24b0662, 72d113a12ece4362b3d35d77ea341e91
- **195.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6f76140693ea4b5f956b85f5e7d085c8
- **196.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [122, 49], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 3c91d8598f6a4d649213c0f8580e73ea
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 122, "y": 49}, {"buttons": [], "duratio; visual=unclear; refs: b75af77405e04179affae8db00a7d4c4
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 122, "y": 49}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 9 times through 199.8s; refs: 0a26e441364f48808cf5586e4893e87f, ca4a0a165e82472496d8659521789a5c, 3e3a8cc0149743e8b01e18c9deda27aa, +6 trace refs
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 64, "y": 0}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 25ee029be5d9416a9dbca6ed1203b7ff
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 63, "y": 97}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f50d591c557b4054a33625e60a15841c
- **201.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 191, "y": 40}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9392a5031d3d4778bacf096be598da0c
- **202.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 61}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 711aa895c0014f1fa1bae03be8bf719b
- **202.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 4, "y": 97}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 919464f2891c4ea9826b0c89997e3744
- **203.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [21, 276], "release_at_end": false, "start; refs: 56edaaa743eb4476bcf74580151159dd
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4060; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 4, "y": 97}, {"buttons": [], "duration_m; visual=unclear; refs: bbfdf023507245aaa7be98675fe4220b
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 22, "y": 104}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fed34767af7a4c458b48a3385fd7d07a
- **203.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 33, "y": 108}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 521a10c9010b43109b35b0fed1e6ac88
- **204.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 33, "y": 108}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 11 times through 208.2s; refs: a3c2b5f8d5db4e7d897ec2fa358e9612, 50675e3d53b744ff80ef14816b571a29, 3e2e9769c620467ea925e12d8c8bd58f, +8 trace refs
- **209.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 5, "y": 68}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: b78e75d4f9334f7089f3d369199994d6
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 58}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 563b65884ee549d39afca77f30156139
- **210.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 54}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: e7a7f142240344148c161ecc672a4577
- **210.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 54}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 83531e75409a4bdfadcb03de771785d8
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 54}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 2078eef5d0914cabaf228fb4837f5019
- **211.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 54], "release_at_end": false, "start_f; refs: 7ace4c9bd80a43f4823211fa5e7a0999
- **211.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 54}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: f40ced945eee4c138cf0ec60c9f91659
- **212.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 54, "y": 50}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 70b232e9dd8147489249300d2e7f33c8
- **213.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 61, "y": 50}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 7235b607af7e429b9f31068b4dac4099
- **213.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 61, "y": 50}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 2f2f1fa54a1e490d8f7654656602949c
- **214.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [61, 50], "release_at_end": false, "start_; refs: b519c8c59a1a4dddb4e389375d14fc17
- **214.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4280; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 75, "y": 53}, {"buttons": [], "duration_; visual=unclear; refs: a899bbce378b4fdfb82e300c25d0df0a
- **214.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 85, "y": 54}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f0f0189d0d254a1db4e0e9c56a2b30e9
- **214.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 85, "y": 54}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 2e0da9d6414d47719b533567c13f68e1
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 82, "y": 61}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: e6f4b8d75dd4429dbe02b558ed6669ab
- **215.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 82, "y": 61}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 883c54b5512642b2b29b5e02596c2ff9
- **216.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4324; action={"params": {"dy": -4, "x": 82, "y": 61}, "tool": "scroll"}; visual=unclear; refs: 7f2c0c08938b4421bc8d99a980a6d11b
- **216.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [82, 61], "release_at_end": false, "steps": [{"buttons": [], "duration_ms":; refs: 6f4ab7ffda4646e5b0636b04ee4dd69d
- **216.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8b8162fcd4d84447ab5f7d287e83e910
- **216.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 82, "y": 61}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 2 times through 217.0s; refs: 4e300c2f451445afa01783194d552e71, 144b9909893a4b4abd06fe9511648287
- **217.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ea5a7c393c3143978d56fbe15e9de751
- **217.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4348; action={"params": {"dy": 3, "x": 82, "y": 61}, "tool": "scroll"}; visual=unclear; refs: 06a188cddcc0422c967c847ad3d4ce13
- **217.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [82, 61], "release_at_end": false, "steps": [{"buttons": [], "duration_ms":; refs: ce636cf68a4f4b328b46d10fc76909b0
- **217.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 53215c879b9b4213b53e812264de4eab
- **217.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4356; action={"params": {"dy": 2, "x": 82, "y": 61}, "tool": "scroll"}; visual=unclear; repeated 2 times through 218.8s; refs: 0083fa6b94a9421fa777293ef4c5c2f0, 5797d589282c424a978dcdab2984d7f8
- **219.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [82, 61], "release_at_end": false, "steps": [{"buttons": [], "duration_ms":; refs: d1e58a2a885241a59458d3fb8f74c862
- **219.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4384; action={"params": {"dy": 10, "x": 82, "y": 66}, "tool": "scroll"}; visual=unclear; refs: c56b49d3529c4d48a67fd6a9b9fb21ba
- **219.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 75, "y": 108}, {"buttons": [], "duration_ms": ; visual=unclear; refs: bb7a4240dfed4445acaf3ab8595a187a
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 094842edf9384243b26ce288db7b6a26
- **220.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 60, "y": 172}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fefcaed4dbb948f19d52ce70ec144343
- **220.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 180}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5d831ad80ab2464d944abae2ebe9ec61
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 180}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 14 times through 226.2s; refs: e8f65efdab1a49af9f0e91f0a9f96a60, a5902df6c1e745d3992cbd0cd5f08873, 9d0af26a346d49e18ac8edd06a130a7e, +11 trace refs
- **227.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "space"], "x": 56, "y": 180}, {"buttons": ; visual=unclear; refs: 407029f4d5804bf18137a7818c372710
- **227.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [56, 180], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 627190e177394b94949fa939e199c0af
- **227.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 180}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 228.6s; refs: 49fcef5909b84f23bcd04a2771b8f08f, 078a7af5f2dd45909a5685886fea46c6, 94a148daf1144bfb9cbb8c164b709f44
- **229.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 180}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 742b46ac13be4cc288c3344c7f36c41e
- **229.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [56, 180], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 27cf980328984266aedb08125bb7d8f4
- **230.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1cd672efe92d490c8061a51193f155b4
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 56, "y": 180}, {"buttons": [], "duratio; visual=unclear; refs: 0e676a3ed1374ff98bfaa04072f8a9e1
- **230.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97c99809a54349518b79aca6604d7125
- **230.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1ccb5086b10a4562bb578a8caebd5bdd
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space", "shift"], "x": 56, "y": 180}, {"buttons": [],; visual=unclear; repeated 2 times through 231.2s; refs: 91bf8843089f4766a482bbbd06e5c20d, 01bae1af28314ce3b2f41e70cb3f30c2
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: addb700381d74c14aa37c58a50336f91
- **231.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4a5043e1462d47b5af445e2d15e25f83
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6faae7c149ca43d785ef0775c28ffaa0
- **231.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 81880f84d42a4b699175d1eeb9f9b852
- **231.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space", "shift"], "x": 56, "y": 180}, {"buttons": [],; visual=unclear; refs: 6af9ad67a730425a872b9561405589e0
- **232.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee483e69ea704bd78e244ee4d84c78c3
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 56, "y": 180}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 8 times through 234.8s; refs: aa0e40c176564006bb89b9df2e39079b, a3d14f91b3b64bcebbab96361724d520, a23262efaf5c4d6fa7cd2447d5503e15, +5 trace refs
- **235.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 117, "y": 173}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6e871f2466d40d5915e1f3a6e1688bb
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 131, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6f64ddd5a3f4696a1b6ce52edf0209c
- **237.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce05805b3d134b01b48df9165563f37e
- **237.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [290, 444], "release_at_end": false, "sta; refs: c9963e4334e74c0ab352f2c4ee5ac6df
- **237.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5e2c0606d0164dbb9389701c9f7cf7aa
- **237.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4756; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 195, "y": 289}, {"buttons": ["right"], ; visual=unclear; refs: fc1f9bb40ec84c379d586c09d025cd86
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 970f99d5d971417f9925b5207957b7f5
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 199, "y": 251}, {"buttons": [], "duration_ms":; visual=unclear; refs: 094639d24d5944a7a273da30ef66d023
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 199, "y": 263}, {"buttons": [], "duration_ms":; visual=unclear; refs: 413351b94ba8434490b633111983bb8f
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 199, "y": 264}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d1eb5814f4345c7a2d98eb5f7e74060
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 199, "y": 264}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 239.6s; refs: f5a76d0150134c0fbacdde784e5dd90a, c51095c1b43546b2a5d4dbde3c9be912
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 202, "y": 263}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17a07d5916104a4dbeb5289505b6472c
- **240.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 202, "y": 263}, {"buttons": [], "duration_ms":; visual=unclear; refs: d27076425c8741a086b6f213f2ece5df
- **241.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 267}, {"buttons": ["left"], "duratio; visual=unclear; refs: 32aaf42dea7d46bd840ba85acf90ba0a
- **241.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [230, 284], "release_at_end": false, "star; refs: 3e8f46073df74d62b667dd5c3348a813
- **241.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b0a667b3472045b8824f04d5036171ba
- **241.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 229, "y": 281}, {"buttons": ["left"], "d; visual=unclear; refs: 27d8c276f9d34afbb48022690399cce4
- **242.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4f5a36d00a24fb695657874d753b62f
- **242.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 103315f20b084b8b82eb558ca736e826
- **242.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 236, "y": 289}, {"buttons": ["left"], "d; visual=unclear; refs: 97955e811d4643479b2e3d61136124ed
- **242.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07bb1a8ae4f4444f9c1eb8991a2f0b3e
- **243.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a125d68a7629454d9b3829418d5b4545
- **243.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd93035aecd749c2b6024251498ced17
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8a00daa947dd4256a4c78696db025042
- **243.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 275}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2428a64bb4142caa85130a57bde5d91
- **243.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 275}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02c57bd67814489e988b3e6cd8c9a670
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 275}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 245.2s; refs: b50524918e0445e9b308cf1cec865da0, 389b358fb0a1431495392b2534fe00e8, ed32bb938f9643b49d1dd41844660a3d, +1 trace refs
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 212, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f4998238a874b829b578dbc45ab38d6
- **247.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ff4ff1ccc384750a5596f2803194a28
- **248.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 259, "y": 309}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc2083236bb34b0fa380ec47fdf03eae
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 256, "y": 303}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ca8162d2ef548cc88dc6c2b3c65878c
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 256, "y": 303}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38098604f7a54ce7a03f05c861eb62a8
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 937429775cf34287a12eef286d470c53
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 242, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcac3984cc99440ab14613054f0bc5f7
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 234, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: 217610273c244028a7e708631ba5b1e8
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 233, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07b42d4dc6224271828dda05c71a8404
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 230, "y": 286}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7156e1b2372c47b2990ac277aea2e482
- **251.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [219, 282], "release_at_end": false, "star; refs: fa3ca6d2aa924655ba606a3ca406bb63
- **252.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3c0fadeb48d141ba8c964000c7de876a
- **252.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5040; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 258, "y": 272}, {"buttons": ["left"], "d; visual=unclear; refs: 8d8fe5fcb42a42eeb869905691587836
- **252.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bcd05b6cc0f64e3db3b8c0136fc84dcd
- **252.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2fc0e80eff85439ab3f7c8b36bf5437d
- **252.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5052; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 251, "y": 272}, {"buttons": ["left"], "d; visual=unclear; refs: 47312237113c4068a9153a228082eb3c
- **252.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02ed31ff5d1d4763be2e465621c3dcc1
- **253.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e575a8650023494da96c518d53f8102d
- **253.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5064; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 227, "y": 278}, {"buttons": ["left"], "d; visual=unclear; refs: 0ef92fe0a41747c2bdbecac4121cc144
- **253.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f638a3762ee443b9a43a5ff121b205d
- **253.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9e9721320424999803573c94a2162d1
- **253.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5076; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 227, "y": 302}, {"buttons": ["left"], "d; visual=unclear; refs: 318ee356eddb4b34a4e659838bd724fe
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64bab91759c948ba918a0542a98f8d3e
- **254.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbf75d185a0e49c69330f85b5f651909
- **254.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5088; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 245, "y": 267}, {"buttons": ["left"], "d; visual=unclear; refs: 328db885a1774654882eb3d8aed6a8c5
- **254.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7da5766cd8b4c28891c07702fe190d4
- **255.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4e7238af6d874026a5730a49c00f2581
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5100; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 228, "y": 281}, {"buttons": ["left"], "d; visual=unclear; refs: 519c804f48474095af63b6ab4a326fd9
- **255.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5863198895c14acca391d304f8fb8e96
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: d483dbbe2eea4e7cab84c7a10ce8e003
- **255.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 230, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73526c0f991844229bac5c8efac467f2
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 231, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 335c7e5744fe4db9afa229c7fc0ab97e
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5144; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 235, "y": 315}, {"buttons": [], "duratio; visual=unclear; refs: 100244985ebf47759c2083c7d32df8a6
- **257.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [235, 345], "release_at_end": false, "star; refs: bc50d28015fa41a2a26ad42309f5f727
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: b394bc02d7b244dd9ed9b2ef817fdf26
- **258.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 205, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4beee43e885a473ca764d56b9b2a0c86
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5168; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 254, "y": 387}, {"buttons": [], "duratio; visual=unclear; refs: 85f6ab2d1cbf43708d2cd3a09e10f118
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: 81cfa02c430340aca78ee09b0f421e51
- **259.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5184; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 305, "y": 291}, {"buttons": ["left"], "d; visual=unclear; refs: ca8752064cd44f65a84bbbfb2957bb98
- **260.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 249, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e62c41de75f4ae288df8827d76800a3
- **260.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 249, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39ce3769d2aa4c35b79e46c38a8d0506
- **260.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5212; action={"params": {"dy": -8, "x": 235, "y": 339}, "tool": "scroll"}; visual=unclear; refs: 862ea8b83e44470bb5c15a7efa3634f7
- **261.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [235, 339], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 63338fd2d1ee4412bd9d0c6447befaf2
- **261.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84a05dff3fbe46b68964f829c40fc52e
- **261.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d549937bd4a4742aae4d94c225adb13
- **261.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b32442e363424dbd859b377e2dc4aa6b
- **261.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5228; action={"params": {"dy": 8, "x": 235, "y": 339}, "tool": "scroll"}; visual=unclear; refs: b9d0e856e45b4379be9b883ef24bb103
- **261.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e2724bbda3bf4e4b84383b8dc4788b6d
- **261.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8321eb462924ac79750749e93e1a6b0
- **262.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 86f91c0a765545a0a965123a9d0f10ab
- **262.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5244; action={"params": {"dy": 6, "x": 235, "y": 339}, "tool": "scroll"}; visual=unclear; refs: b011505302e841728354b956afdc77ee
- **262.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4a1fa45b869c42968e1424bfc25e7b35
- **262.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5252; action={"params": {"dy": 1, "x": 235, "y": 339}, "tool": "scroll"}; visual=unclear; refs: 52da282a7d874f13aef58c7ce01b35a8
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5260; action={"params": {"dy": 6, "x": 235, "y": 339}, "tool": "scroll"}; visual=unclear; refs: c0a733faac184e7b8fd921a53ec54d74
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 273.2s; refs: 2e8ee4eee3244866ab192a7f51cbc8fc, ff7d499235514880ad82f38caebcdc06, 20f072743b144d118c829383266c974f, +20 trace refs
- **263.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c44c85fe75bb48a29f098fa7bf59fe02
- **274.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 274.6s; refs: fd83b0bae068433c946d93e5d35dc5ef, 3c606f8029f34f949c3da01a4a610031
- **274.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [235, 339], "release_at_end": false, "start_f; refs: 0f176f3e152c4c08a47671327900d2f7
- **275.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: aaf62c964a0543408603d413ef57384f
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: b5674f426a754499875724e02a1e7d42
- **275.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11e2d28c8ab7455f9a5fb10e5c25bf05
- **276.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ac6b8758024043a68a501fd9a515d08c
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 235, "y": 339}, {"buttons": [], "durat; visual=unclear; refs: f424c414c9c84438887a4bcc5fb76901
- **276.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45485ad68b0a4931bec164db0959c0ab
- **276.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9f90bfe54c64b1aa40b44ff18704b4b
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: 8e1cb51ed95e4bffa3b030cbf348364a
- **276.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ae0a504f9094cbd95d7d0af35de9ff3
- **276.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 664f083f85fc474ea83bf75fff6503b0
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: fac6518b4adf410ea661a76396a46c42
- **277.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [235, 339], "release_at_end": false, "start_f; refs: 19361f9a0f1940f69c1b6a3438b2ce3b
- **278.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 707f438a3b864b78bceda51555511d30
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 235, "y": 339}, {"buttons": [], "durat; visual=unclear; refs: 7a397b1a72da4620babf31269d9aa8ac
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f48eb0f41ba6443f8855a3e2aa6b0ae5
- **278.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1a1c35897c4746198698cec19f7709d1
- **278.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 235, "y": 339}, {"buttons": [], "durat; visual=unclear; refs: a32c1ee7285446c99d73fdbbd6e96713
- **279.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 384824e89b3c4bfba2b43f8efcc23772
- **279.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c7a86c9512a2441998caa3a2d3971d8b
- **279.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d"], "x": 235, "y": 339}, {"buttons": [], "durat; visual=unclear; refs: e598b500e3a441a08f2a6739d7ac7cbe
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0b8bb87008c4938b21e27fe19513daf
- **280.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 92818f8b35d842018651d276dccc6629
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d", "s"], "x": 235, "y": 339}, {"buttons": [], "; visual=unclear; refs: 77dffca1bbda4c1d95427fdc79e5986e
- **280.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb7ff6ca7acd4a1180bf0fab2ac01e84
- **280.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 292240c6712b45448b0c2da03cf18d5d
- **280.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 235, "y": 339}, {"buttons": [], "durat; visual=unclear; refs: 4b47fc3c5dad46a492dcf65ee779c4f1
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23c0cf812faf4884b82332f9bf6ce222
- **281.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: f460e60791fe4ecfaa0fabc3f7c0833d
- **282.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0422d1e48c234f88bc226104fa73d521
- **282.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [235, 339], "release_at_end": false, "start_f; refs: b8faf515d319468aa1b27cfb8e01d888
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 283.4s; refs: a9a10b78441e41958a6248b9f754a12c, 9bc18ae954234929906195d4574f6b5f, 42d0938c2bde4ce3a1356fa7a95e7648
- **283.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: 3e6f39996a3446e48ed0a5eab8d14b2a
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 671a4a9f49b44830845be6735afd0527
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: af7377cadb0e48e6826054fd5f69cea0
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 285.4s; refs: e281ba3bb2204533a6887b4997df0001, 5f497aa78dd94e64b2f401b5caeae4f1
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: 6db62226f6914668b6604974eea94276
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: 16803681692f4fd49f4e731fe80a43ca
- **287.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5799a9d4d14744448b3225c3199c7a8c
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 287.6s; refs: 067fc27f8b0e43e4928fb54c251062bd, f84474e296004217a57bf55b7378aa5d
- **287.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2808b57cdeba4154a6f6a216db57ed3d
- **287.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 69f8d7b645f74e3f906e35c0b0a6e857
- **287.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e093f16899844665a11b95f2fc5fc5f0
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: 9a24f9faed3a4e0ca2b494f61f6f180a
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 289.0s; refs: d195dbe535f24a669012e61b96ff7091, 349a9df884f342e2877f273063064c66, cbf361e0ebe94a39b60e9906f632ecb9
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc21f0a711f040cba902993e9c87d966
- **289.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [235, 339], "release_at_end": false, "start_f; refs: 112ae7a4e9f4442b89862ec278064e90
- **290.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8276ee1bbd98415789b218fa95cb920a
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 235, "y": 339}, {"buttons":; visual=unclear; refs: ba10aab237014a8293f8ccc27c2a9fe6
- **291.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2503fcff30974f17830319af1639c1a7
- **291.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 291.4s; refs: 4b304075896648d3a73d2fc2c4d6a961, 314140e59dca4344a32618d929bb7201
- **292.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74f68a84dfa84dbb822c7bc5295a9766
- **292.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [235, 339], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 06111a69e17d4aa4af37b7126a7ff059
- **292.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ca3cbc7a626f4d8db72e609cb5355076
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 235, "y": 339}, {"buttons":; visual=unclear; repeated 4 times through 294.6s; refs: d5faa3ad5f5140bc9a901b62a0432246, b51fe9f8dc6542bf9f66e2546a253052, b2095f47658649f2930d0cbbf1981732, +1 trace refs
- **293.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: faafdab9342d42eea78584d29bc86812
- **293.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c3d6b2dc513f43e8937527965867727b
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 123e866038ee418daf9efeb2660ae0f5
- **294.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7fd02665632840558eb2e85b60d50d67
- **294.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 892c7a452b0d4609ad230700c956938c
- **294.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f7e97d064f1c47cb916b8011cb2dd3f9
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b231354fd9f4b8b91f5bf1dce7bf752
- **295.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6134af25c97544a893d4d7d7b4796e0d
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 235, "y": 339}, {"buttons":; visual=unclear; refs: 189c32b689d6445fbdf593e701701b03
- **295.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4622004e59c43cb8f2b50f7d0ec1919
- **295.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 296.2s; refs: 8db00a11ee634945b1fb61b8f40858eb, 34dc7e4412c1469b996a1c6c9e11dfc9, d7de9d6f7303469fa2cf54f381a83856
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 235, "y": 339}, {"buttons": [], "durati; visual=unclear; refs: 69d6911f3f01462698ed5b9c96ca6021
- **297.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [235, 339], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 11cb69a6e271445aa65532fff41a4081
- **297.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6737055654c7489ebbb72b6ad6517324
- **297.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 235, "y": 339}, {"buttons":; visual=unclear; refs: 3911e2ca95844e83a55ec35ed20dd54f
- **297.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63b2849eb6544327b9d5b0446ccb8670
- **297.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 298.2s; refs: 1ec4dc76d2424f18b4c0f88e1a55da58, d5dca97492c14d18a05ce9f52fa9cd3f
- **298.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28fde89875dc48cc90bbf367bd945e2b
- **299.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [235, 339], "release_at_end": false, "start_f; refs: 075b505e53484cbabb7f3ba1b4d0b01b
- **299.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c2267a2ecf1c4ce59381946342e1cf5f
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 235, "y": 339}, {"buttons": [], "duration_m; visual=unclear; refs: bd403b18a3564753b2c339f42078a85c
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0287b1feb05b423ba80a6b5a20f40def
- **390.89s | G4** Inputs released during interruption; refs: fa37b72d56a04f7aabc595a7f1622fd7

### cavebots — lumine2_four_games_300_seed67_promptfix_01_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 7.8s; refs: 421cf645af4447f888079456661fe9ad, 3542c68a0d1941bc8e5c35007095c6e3, 695482f6ce6c401c80173b52a23e5fc9, +16 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 55798a7bd21c42bdaea74364f708ed7a
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: e031f5b797634e5c904bff17eaff7b31
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 301}, {"buttons": [], "duration_ms":; visual=unclear; refs: a75cb6d096f94d458a0aa155ba8dccc9
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c1da53658d54f0791abf3d3a016462f
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 11.8s; refs: f5196ce26ced4c668ad77c0d4c921369, 35684924caa74bc1b722e5a184574ad1, 721b739e91144ce793df249a88b7ef2a
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2753653b4592459ebe58d0c5093a7a24
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00008abeb59049749e4297b89c79fe0b
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 351}, {"buttons": [], "duration_ms":; visual=unclear; refs: 323dca924e444a948a8564acc05e17ca
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22f31b3df7c64e09b665a702f5000ed1
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f52926a5c314315be791b4fa32f3cf0
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 362}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 15.6s; refs: 8119fa3aed6a4487948d4edfc7f3d935, b5691b1d68dc4e89884f74af6aed5fc1
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36af865de25e453ab5d195199d2b9314
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15fdaf8fc66d44dd956135f9ff868f35
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2105d607719e48e88bf35401ddedf4c6
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2ce1d6c1b1e4ab8aade429a0e3b7da9
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd4b46c49b4940f89b0e9c4eda9e79b0
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3ecf089ef504d0fb87107a93fa7a108
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c592fa12e974f60a6cf680570b107e0
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a5e52fe0b014a2a87dfbfff6cc3baca
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: da5e4e967d0648aebf91f539c3b74d0c
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: d80e2a6181be41dab34cef08c5cb128b
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ab89575847e42afbc29a9d5f2bcdd76
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1bb0596dee6646339d5ba5b91c7b51c6
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34b2d8fe5242414bbb726a98b4b59d48
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 469, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: f27e4dce0abe4d7aae5c2fb5d85efad1
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 455, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60d641ffa7c645008530bd65be1f3efb
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac3b052a42214b4c92aadb83108dc54c
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 459, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba9f091d67bd4857b24e001c098b6d36
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 471, "y": 369}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd4ae96f265b49078c96f0dafcef3d73
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 483, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d97aa894610432bb277696988af0eee
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 499, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7991bda78a5452ba336f1c42eaa4fd0
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 507, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: c94717e85fd244218c869811ca210781
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 528, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2b35a45a2b6432f8a006084a5190416
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb9f90a660e444b7af2b499d5913ba97
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: 910601a8c0a941518f21b5303ac33f7d
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 560, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 976917e434b940a8b44e46c2aa671dca
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 572, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec0b2d70b4e747e0bf341b939d03d92e
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: f345118f96bb448aad291cbce62d9ac1
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: e313bb43bfd14271aa421b73e8677c1d
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 573, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2244b6a4d83249cfa5b5b9672b22cd0d
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:620; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 559, "y": 439}, {"buttons": ["left"], "d; visual=unclear; refs: c1a72d6e3131437f8fd5dfa98140c8fe
- **31.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [559, 439], "release_at_end": false, "star; refs: c2b72bb5b97b46259cc21e60286a6b41
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 559, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17db99f87a51427d9853baffa5ccb2c2
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 559, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8767ede4b48640b58e38af6bf0630e12
- **32.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 380a63452e0142f7b7030c929d964635
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:660; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 559, "y": 439}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 33.8s; refs: ad2928814c48411692c96163c39899e3, 8f9dd69e5cef40819c224aec3d26640d
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3759ffa2c55344c28e57fa30f51740ef
- **33.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7314fcffe0b945b38b5e37a5514daf4f
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3872fc68f8ba467b865fba9c9d42157e
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:680; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 559, "y": 439}, {"buttons": ["left"], "d; visual=unclear; refs: 171145c0360342ea9fdaf65ca220dce1
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 554, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: b64abfccfadd4dfeb4ec7889954540d6
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2920b9f1e5ef40b3a316caf189618e07
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 37.8s; refs: 0861872402da4018abb4adefeafb3d5c, c32684dab1784ac1b730cb7568c0417b, ed2115ca9eb54cb0b6a5c431012ce16e, +2 trace refs
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": ["left"], "duratio; visual=unclear; refs: 51bbc60774ee4934a8f30e64f6c108cc
- **38.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [549, 439], "release_at_end": false, "star; refs: 816a5b609ec548b9b428b09445579a32
- **39.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8dc8a45f7e444e9282d9a32a8f8f24b3
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 39.6s; refs: 0373297130494fb590abdab493530237, 8d0776f2500443c985dd3b417d4521a3
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 231ab9714eb641e9b8191e0cb6cf9d0f
- **39.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 70dd93f6bfcd48fe8ad80d99f4ef55bd
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 841ee383dfd34e4aac8fcba2c7532c9c
- **40.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dec34891e35649dfa7c7f83fb21a7f50
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": ["left"], "d; visual=unclear; refs: 1e468676a8ab44d1ad2d7969370ae453
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eaebd22fdbf144cc9110d4f216f1e5b2
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 43.2s; refs: 8578f4204f09489699c49ee9ffa630b1, 167599ef50bd46a99a73fe20412fd168, b06263202344437b9bd63ab1a19813e7, +5 trace refs
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 555, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee9deb08aa4c43299deba6f24f69bfed
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0785b4627d342d28c9ec3b4b49951d1
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f0adddba49344f1ba4c51990e969dea
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d55863cc7354761ab59663c7de886e8
- **46.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [550, 437], "release_at_end": false, "star; refs: 58d993c4422e46528717ccf933e7f64a
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 46.4s; refs: 64d79427d9dc42cbbc2821623a192ff2, 500f61697cbc481e9c264107ed147ecf
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: e579ec07cc9a4013bccbc57f3bf2d1fe
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3731e1f5bb584409918a549b9ef47f37
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21e489ea04314ac1b714602cdd8e9a70
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 49.2s; refs: baeec375030842aaa6983ed2ba103fa6, 6c208624a9c442b8a8bc281a2d4af8b6, 155c0228be8c48c9af6582fbb010ba46, +1 trace refs
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 531, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c56d380105c4ecba1922e5cc4414cdf
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 531, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: aabce59c2ae24047a8b54fa26226e918
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 531, "y": 436}, {"buttons": ["left"], "duratio; visual=unclear; refs: 0116d5f967be4a838a18f1af28d0ff7f
- **51.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [531, 436], "release_at_end": false, "star; refs: dcf2447fb01d4b83ab13fa09ab74ff05
- **51.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4460b26fea7647a294696f9618bc8279
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1028; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 531, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: adfd492155b44e84b91d325d3309105b
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28bf56c1e78f4f45be079e6935ca255b
- **52.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: baabf6728b074b4780401dcb01b2df02
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1040; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 531, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: fb977b17c8434051bef5b73de7417dfe
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aec8a97455dc496891252b6b0e5bf5ec
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 530, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0375c2fa286473b97d27fe0613d5bec
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: c61a609364a548fbac1ad5fc5cfa9761
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 519, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3b516b778904abfaf39d2ff66b59741
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 511, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e04bc030c204a0caa0ad4c32a919da2
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56070fc117944c6da0e469d88da5dc7d
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 55.4s; refs: ac4eebaac17d42c6899736d9025e177c, 7e8bfbb89d244d9ba645f9f48275a22e
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3c5e733654b414991071db039da5808
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c1144bc36be405a9139297feeba569f
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21bc0aa19db74843a0eb0a1a63d153f7
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f56632297e24031b269a9907eda5fef
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 60.6s; refs: dc3ec15bd8a54a30a45dfc8e131c8636, 571860cd010641e689cb731d2bf01357, dfda1703990844e1bd76176303b09953, +5 trace refs
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1232; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 493, "y": 440}, {"buttons": ["right"], ; visual=unclear; refs: 7b4d25a1476843d8a10e92798110c6b7
- **62.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [493, 440], "release_at_end": false, "sta; refs: 77c2ac3cf9f144c89c8d440e5f33a476
- **62.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 62.8s; refs: ce80059250eb437aa2803f99feb210f2, da0dd5773c7e4e83a9b0545b5f2af757, 3f59bea869154ba4bea0489bed9c22c3
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 499, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74e5d6df315f445fbb8ed2def969fcd9
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 508, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 244f6583abb1489097c17fee702b9c7f
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 513, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c0b62c51b4b4ff9a312b9de050ef6a1
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 513, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3ff224cdbe743b4bfa329333a5a339d
- **66.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [513, 442], "release_at_end": false, "star; refs: dfe4af0fba1a4a7ba19409afe5fdcbeb
- **66.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1324; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 513, "y": 442}, {"buttons": ["left"], "d; visual=unclear; refs: 207335da78c64eca8a4cca238b55a66f
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 513, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 67.0s; refs: 97178151e1104ec6aefcd313fe08f4df, 728632ca54814693a4b57ae5037c99f7
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 508, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24c38f1b44184c9f9da63a7127d25371
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 508, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2df7f1c3bd34e6dbe9de7c14da01ea7
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 508, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79ae4f6217db482289467d7b5be6320a
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 509, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e73dac2c17b4b0aae64c9108b58d404
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54b19cb3c48747e4bc3bfc3a789a9e43
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1be42b48ae6341e78e10167cf3e119a1
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 579bdbf4a7ba43ce916108ba5ebd2069
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcfd704d7312493481f5c0101dc56bf3
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 528, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40ccb5583c28490187c2fcd28e8ba3e4
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7a9a530eba24615ab490e0de5b0b518
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcaa85d8085147e7ab82e17afe704688
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1444; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 538, "y": 456}, {"buttons": ["left"], "d; visual=unclear; refs: f83180f04c4b48608a23027bb18d9b46
- **72.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [538, 456], "release_at_end": false, "star; refs: 627980de445e4669b087b38dc0bc9df8
- **73.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 548, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d4c648e91c044f7b99ea9519df5739b
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 547, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: de62a18e781c46d08028b9a3b8ea819e
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 531, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5856221f7a984dfb9a04c073c043ffe5
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 531, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcf23bf086fd4aae9bb660fd2b4c0796
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 532, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99f8b95087c24a5b94f9c35d4e2290cb
- **75.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 532, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20354596e5504bb4a7d26dc70c1b71ae
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 533, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ed1e8339d984b049f007f967bbbba9c
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 545, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: d20e4ea9c1184cbebe23d1d3bbae6a11
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca8f3f0326ab4a679a1947d96e0e73eb
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76a735a2a4e849fab782dfabb8fd3023
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1556; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 550, "y": 442}, {"buttons": ["left"], "d; visual=unclear; refs: 749e0f92a34f4ece841111be8abb051d
- **78.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [550, 442], "release_at_end": false, "star; refs: f3314ff60ea24088a3a6f415d166752e
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 79.2s; refs: 16ff86df5d9640409c0f405ca1971bfb, bf7c7d02c8c74730832138b61c7a54c4, 7c7901ab47424ed4a99985082b255404, +1 trace refs
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 564, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: b09e667a48754628ab3c0f707e815b5b
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6258b1c6f5604fe8a115bc51a80565b3
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: b991fc6207394801ace8a72685094dcf
- **80.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [570, 447], "release_at_end": false, "star; refs: a995bece2d724b768f55c97c7f0b82ca
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b4d4fa26c2f4094b3f9bec999346f5b
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 576, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21d418a15b994974b1d08d9336dd61c1
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e278ff819544fca8b79b7a7e7ebd6be
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2fe69f249f3d4d61a014336c5414b5db
- **83.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": ["left"], "duratio; visual=unclear; refs: 0967896f0a204c67a69e1541e743a978
- **83.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [578, 445], "release_at_end": false, "star; refs: a586b32097dd417fa1d218ea5c7cfeec
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 86.2s; refs: 0e1aefa21a424bbfbd0c396268b50608, a08bbad74e2949f49ec5378ec7a9235a, 75de01f64a4444aaa10b4284b402c828, +4 trace refs
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1744; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": ["right"], ; visual=unclear; refs: 906fdc54fe0b4c3a87ce68326f82476e
- **87.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [578, 445], "release_at_end": false, "sta; refs: 87372a2bf1514853a6e123bbf4a1d66a
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 88.4s; refs: ff774ad624f645308182ea4cedd8d45e, 579c6b84a010466688ca313bf2878edf, 68a8861a01384886a3fd321effe7666f
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 589, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c1334db03c04609a9a92f0471ac0ce6
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: d363d52fa3b045369606d172e4d9d5cd
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9fca2401c33f456e960f89bcc36e15ee
- **90.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [591, 445], "release_at_end": false, "star; refs: f3ab3e44fd624242abe42a8d9f0980db
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1800; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 591, "y": 445}, {"buttons": ["left"], "d; visual=unclear; refs: 1f4b81477cbd4e79af15cfd8608e551e
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 91.2s; refs: 143b433775584ad8b67db166e94761e9, f2f691a78e034ecca63a17a3b6e62280, 84044a4fbfbe41ddb94e50d8e8e7fddd
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26b13146caac4459a26c05d922935390
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: bdecd2f2b510489ba273984c8d769458
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 612, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6556dfbe24cc4f22815b09887befb78f
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 612, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3593c833cb334a53bf443493e64f37f9
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d8cd68d15b64abd84b8b76e74786edc
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbeaa02adb7a4f6e8a80ba6c29af918d
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 98.0s; refs: 1c8261e980d64c6c99ba21795c559fc5, f9a49962523c4bf18acfcff99aef0245, bb1113c9cf9b48ea8590600cd04ba842, +6 trace refs
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 275b3adb4df1403dae12c80d8e004d4b
- **99.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0cac480e901499a806fcdb498580091
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c5030b6535d499aa2cf965d3d95b2ef
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8aa9d79b7e604a9f86fb57261816f4e7
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 727, "y": 433}, {"buttons": [], "durati; visual=unclear; refs: 5fde8b49f1f94ab291f61493ae56f74d
- **101.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [727, 433], "release_at_end": false, "sta; refs: ee4b8162c280447bb41af4702dd7a91c
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3be2626f330645a5bed27211e0d4c45e
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: a894ebf2fac542378ce79c4fcd5b9465
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbae76783d7842178218c57f260bf92d
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c35f472a13541be91afcc145d5c6441
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6f1b65f36dc4dbbb38523916a2c0dce
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: a16e7844f20c419b868cb76c1de7a350
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 412db564c0aa4f9d9f34ff13ed1b9ce0
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9bfc270ebf5149a096bcdd435610d607
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68df3cf60bc342d4aede7e0cd62bbfc9
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1800112da704221967eddb69bcdb659
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce0e0e2a6c324cf78d94fb12aaf207f9
- **107.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: f37f12e5f052472b8a561ce81ea56ca5
- **108.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 418}, {"buttons": ["left"], "duratio; visual=unclear; refs: 62ac8536d2fb4e3a967d566a67dec7f0
- **108.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [684, 418], "release_at_end": false, "star; refs: d5505d1b07e544dfb0384a5127e9c524
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 112.8s; refs: c2330aba7d6247ffa297016e15f0582e, b867129339ca43428a1debb357baea09, e37d040a3e1f48e2bab33fc66ff8aced, +9 trace refs
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8985511d94304a1397456eb270b85644
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f22d1171fe34290b89d1e8d60908e73
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a5692eaa5144d62b90ca11bfa929c95
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a2565aa4a0e450c95ea5a70cb362513
- **115.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: d53e0086b49c441aa341e6adf309235d
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38afa0c2dccd47049dd09f4ce6a8225e
- **116.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 121.4s; refs: 654a8a6dcfda4f88962c1a611ab0423b, ae557dfa53254d5584488731e10b9fb0, a23f40136d0b48b4af7f4c5fd56b3b34, +8 trace refs
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 645, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41c43efb3566473f8951371c1ce5cd2d
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 643, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0dde201bfcda402fb3f73c5c8d1c5b5b
- **122.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [635, 435], "release_at_end": false, "star; refs: 1c076867f2264918a9829d0ff81b9c28
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 643, "y": 435}, {"buttons": [], "duratio; visual=unclear; refs: 10c133817d70444ca381d09350ae2b6f
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 643, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 123.4s; refs: 8bc5104e31b8451aacf0d232c275fa6d, 262cb682f568499ba81d526cec0c9b78
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 909eb856db3b42f08a0fc2a021df57bd
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb5bcc613a6d42019bb8f96df663e0d7
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6e913992f80400eb69e2f5a0992250a
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: e792b542b9834c38816ee6bc0680218e
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3699fe8e48374eb192ac77117f7fe52b
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: 102d109bfbd84996ac1540ea977de5a8
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: e52df065564f420cace59e789376e3d3
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9d89b7139164e6ab610536f31e8665b
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 128.0s; refs: 7a48e3ae9c1342b38ff0f32c5e2bba67, 1b970540d6cb473682cf5fdadf7bd32c
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: d273ff5bbd4b462fa91e76d95000c468
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 626, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3be7312c3ba4908a78539b568ca7b0f
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: 541219527953486b8cd9767d548a7028
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: b32d2ccc2caa436fa3b549fcb6a9d6d9
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7431658aa9314490ae7006cef44c84a2
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 258a051257b74540902d739dc823f68b
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: be49fb92e0434b74828e14c693d9b2c5
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0afe2e9fb67746e4b6f3c5029161eadf
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46d66bac0e2a491d8c9a4d27be77e340
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: a297d9b7a05a46ec90c530e9c210e751
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba043c8db1b545b3b21f4a80dfab3713
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 604, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: e64df26862ac4ab6991e41f016fe4af9
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01f93bba59ef4ca382feca6aaa79f372
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42dd8ec7066649c5964a90555ba1e03b
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfeca5e21fa7404f8e623dbb3e6bfdc8
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc80ab25cd02437592d70650f20837d6
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 276aff748e2b45a68da70cf78de744b6
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 592, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0de420e547a84b8886e55edccb174bb3
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1705711b999a4f039c5f1a6ab5a2c5b9
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 585, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 434c9bba403f4b0fb6ebfb9fe9007c2d
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2784; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 577, "y": 591}, {"buttons": ["left"], "d; visual=unclear; refs: b301fa6238df464286f3f1d723412491
- **139.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [577, 591], "release_at_end": false, "star; refs: fa2481942e844bcaaa9bc0c41dee75bc
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 566, "y": 592}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c6d8f3ac1894287ab16f1bc731435f9
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 560, "y": 592}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf05acddfcd34ca1931c50b9d958828f
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 560, "y": 592}, {"buttons": ["left"], "duratio; visual=unclear; refs: 11eaa21dc01b4662a606278c84ffc96b
- **140.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [560, 592], "release_at_end": false, "star; refs: 2e85e05fb0594355bf37c208cae34784
- **140.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 555, "y": 593}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9df2f3cdff24476d9aa293a065ad4ff8
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: e618d7fb99fe41e1832dfca1a0a7cf0e
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0624d14f645e4992bf0efbc98a2b62f8
- **142.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 542, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95fc816e1e064c86a6a87a1f67ecbfcd
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3473cc9837f4bc4be142be51fa65d55
- **143.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 572, "y": 607}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bd4092b351b43c9b3d5be37b6eb3111
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 612}, {"buttons": [], "duration_ms":; visual=unclear; refs: a76b0decc5a94d5d8d0135e5ae45ab3d
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 612}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6c33aba9e82454d975690323bf5f1b3
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 942f717e50fd419d890e5f985f5c5395
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 624}, {"buttons": [], "duration_ms":; visual=unclear; refs: 553fd63c34684639905afa1b11546e3e
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 602, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 877e93cb21fd4527b50f117fe7b66b90
- **146.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 608, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3978e41d11a44932a31b6d1019d37d29
- **146.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 608, "y": 643}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f57331a36454c35b00a92ab4f79e5c9
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 608, "y": 643}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 147.4s; refs: 62670734cd07419c8477869c184a0974, c0eb44ac445946c0a302432a3c03818c
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 604, "y": 643}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44bf4b193ca64a2aab19b9f72af63c62
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 649}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc72753517eb431393449619969281de
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28c730432f1e474c91cfb38d38abebc7
- **150.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 659}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8df2d3704b044bbb5e33bbd0158ea95
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: e689a693b2374d828863d7fe90519cc3
- **151.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2922e011a3e942869e09d79f0de3955c
- **151.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 665}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5eeeac93a7d248b69901aab642c8c9b4
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 600, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: abd8e2bf28c94f54a8040423447aba8d
- **152.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 600, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 153.2s; refs: 30a15eff59d54786b0c780e28dad1921, 083df0b5bb194431806e766434af6591, 3868174359904b459710e2914b16d70c
- **153.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 600, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fbfc06dadf2406e9ed51ee40e078dfb
- **154.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [600, 666], "release_at_end": false, "star; refs: c1dcd7aa9a964cd69cc93b78fb5443fa
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 600, "y": 666}, {"buttons": [], "duratio; visual=unclear; refs: 24ba3b449d6541859408961374170b1a
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 600, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 156.0s; refs: c35033bc37b449e081bd9dcda12d2bc8, a9ef4f88730343758aa27a41a816eb95, b0247c7ab49f4302a86ab57c98ac1d69, +2 trace refs
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d4bbe826b2d4ec48e08efd395ad707d
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 584, "y": 678}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ded5a46951848d891162edadb0be3e9
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 690}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1abd4e3631d94085acc9110544c27668
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 590, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: b581be1003364fa0b1e6c207e075b87d
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 590, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea1b7a144f924793b62e60f3f998caac
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 644dd502ea4d41efb8066429f715b547
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 160.8s; refs: a08d5a85cf984a41a5d90040260a4f07, 3e9020f3a52a40038243a1f1d9b014ef, 6bccddda849e4d04b644c51b46198bce, +1 trace refs
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 590, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd0167c96fca4112a1eae06856541d5f
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8381d34ab7624739bd937c2e7b20473e
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 604, "y": 705}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f4eae6badec4163adaf797d0782b874
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 610, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 059fd113c8b441ad81ab2e9567c2774c
- **163.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 606, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05f7d5e9ac3f4c2ea195e5bbb5cf7c18
- **163.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 606, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: d92ed0d27bb84353beb23397be4d2441
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7370e074dea2461394a011ca69815427
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 609, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16d8d5db745147fb995c562bc476f601
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 624, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: 251cb0c6acea4c9b82465d955cd17bde
- **165.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6f17f78845d4f06bc5dad1c58c0842c
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 650, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 167.8s; refs: 586f5c044f9346e8b469124e7eb0c299, 737bfdcfff0846aebb39fdf4fa3e4b47, c459978069194a7cb3e25eb041ac3dcb, +1 trace refs
- **168.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b3363896c454400950d83aad92c8c8c
- **168.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0bb886bb1c794696a146bb283e5ca5e9
- **169.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb29c324ef5445d69f3bd7466017b4af
- **169.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72eb136f228342e88057cefccc89695e
- **169.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 896c4b71a8c64c2b8bced2dcc3120756
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7829ef1333bb46938d8926aad1749805
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7199c292c57a464d8e6c1b7351a1e05a
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 704}, {"buttons": [], "duration_ms":; visual=unclear; refs: 864676ef48474ea299e52d6e89147e68
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 709}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a9d1fb6c93341f4849ff1ca167fcb5f
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 709}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c0ffad00e7841afb20311c87ffd7154
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: e719f557f65d46ab8868f117f69304f2
- **173.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec49f3aa3c694d70b4eff8b2f6303e8f
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 601, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1acb186fbf7340f7b33c2e5a715e0d77
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc51ef1352454c389e2ae951c7adee93
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5601d105467a4715b7d07f4ba38f8414
- **175.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [597, 699], "release_at_end": false, "star; refs: 8da344d0dec9469ea9073c7051812d7a
- **175.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 986669f25e404a01987a991b70187715
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bb9040f6cd34b2d9507ddb9a3260208
- **176.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d1ad3dd1d3854a7e908f73a1f4bda888
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: 802238d8006d4dca8847ded4e2d3e426
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cfb9c815a2943af858d4fa11a3830cc
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 592, "y": 690}, {"buttons": [], "duration_ms":; visual=unclear; refs: c09bb6cb9ab842f8ba0a67441a150d9d
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 779938ed889a482c8c1f0861c3968f13
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: aee5d6368af946ddb48008adcdf1cc63
- **178.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [586, 699], "release_at_end": false, "star; refs: e0286c67d9e04e70b52a83934482f64b
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac7d6cdb517e47be8b6e0369c5e2f5fa
- **178.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: b94c3fd0d4ec49aaae5801838f886142
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 182.2s; refs: 0ef5d2deaacc4ba091c263fc23e7fcdb, fab89562fd38407092e595ef421b568c, 507a541d2a4c4870af7fc649bc1801e5, +6 trace refs
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: 256c5b5618634ef7a6810197f82656b4
- **183.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [586, 694], "release_at_end": false, "star; refs: cabca1b516234093b5b7181e65f7f84b
- **183.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99e10906dc854f4ca43105221b072402
- **183.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 586, "y": 694}, {"buttons": ["left"], "d; visual=unclear; refs: 1609115d48454d22b6396ee0432d5d5e
- **183.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7b4b516998e4430a2740f17fa28e7da
- **185.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 592, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08937e66fa3149e1b5c9dfd9eed50b57
- **185.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ca26ae6b41b49b289c413413d38f2c6
- **185.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 186.2s; refs: 4c320e2474284acaa6bb307cb405da81, 15f550d8fa5c4060a4525a941cf951f9
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97346bf327dc4e3d9410c03aca658001
- **187.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [593, 691], "release_at_end": false, "star; refs: 69e8c191ced44625b82999864d4c3330
- **187.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e7b18b0874204204ad4021971f48340f
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 593, "y": 691}, {"buttons": ["left"], "d; visual=unclear; refs: 4a68b6a62fd94ed0a17b66445fc63f67
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36fce7395d95454bba2c9700ed14ed8a
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 188.4s; refs: 365ba1b9950640e0b657231a80858e1c, a1c81fbde7204a1297238d7f48e965e1
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: bde812296d08443996879e97c64380bf
- **189.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4275789806a440bdb351cedcfc52a0a8
- **189.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1fd671ad155e4ac48831b4f4e3e8a904
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 579, "y": 693}, {"buttons": ["left"], "d; visual=unclear; refs: 80cfb084aea44c00a872c656bcb32f0a
- **190.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [579, 693], "release_at_end": false, "star; refs: 810fb1d7c1a349c08b4b91bcefac2bdb
- **190.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 195.8s; refs: 54257c1587ce4422a9d179ecdd7d186a, cc3f5fffacaf4f71986af48c950658ea, aad86743b7df4085853cf2c167fbeef4, +8 trace refs
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: b48741d1d5a74be387ba3333c2a0bedf
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 582, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 633792614cde49ea8e3204fd031c2c39
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 582, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 198.2s; refs: 0ee7a2391f8e40eb98e1af8be40af485, 66baca14a63c4d509e9fd0205b0a48fd, 0c81a1c41a5d4bf498eb56eaf04aa5ac, +1 trace refs
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 471ae7745f7e4c69934c2531aea84b86
- **199.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce92a880365f4522b232e981ee7ab8c9
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 697}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1cec4121d304678ab04a20c12484c5b
- **199.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24c14185a7e74299bf0d94e23f56cb3a
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84da171365a8492d91eb88c0b14e4d17
- **200.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0b1b5e72d5e4d16b2698783414e8b3d
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6d0b2c0f9264149b43167e61e41047f
- **201.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [596, 701], "release_at_end": false, "star; refs: ef6bd6cbdda9467390c91e5c4f127176
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4028; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 596, "y": 701}, {"buttons": ["left"], "d; visual=unclear; refs: 4b6ebc41641e4766a1436b572829b488
- **201.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2aafa62fe534a2699e8738b6ec6096e
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4060; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 596, "y": 701}, {"buttons": ["right"], ; visual=unclear; repeated 2 times through 203.8s; refs: 1dd23c4a6ebd4a1b90854987a60fbc20, 2c3343f55cb5434a8e1957ebd13ed2a3
- **203.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [596, 701], "release_at_end": false, "sta; refs: cda4588cd0c54ed2b91f96da2f4d5bc3
- **203.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee717cb93c0b4c6194660e200f1d13ba
- **204.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6117b0a45d4d4c4bbc11c7071644146a
- **204.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cf420dfaaa9d4816aa8ebeaeab4f046c
- **204.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4088; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 597, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: 6133cdf5a1534300aaacf4012383ebf6
- **204.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e38948db5b594c0d8fedee9353fc7897
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4092; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 603, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: 29df418167014946934a2ba71b4599df
- **205.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 82acfa7d2aec4ce19b271b06465bdb0b
- **205.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4108; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 609, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: 8b94b28cacec49c6b2eb12ca385fb3b5
- **205.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bcbc8fab66d149a697b14db8737b6238
- **206.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 051bd3883e7c45bfa807975a592dbc23
- **206.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4120; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 618, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: a2920a025e904c53b1d955fa2dcc9ac7
- **206.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb0a657b73fc4a89be9f83a1a57f2195
- **206.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 46604c5776454b7f8b62f12354599de8
- **206.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4132; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 627, "y": 706}, {"buttons": ["right"], ; visual=unclear; refs: d72b86f251084207be1c868109828247
- **206.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c37ef18d17574e2189f98628b0e87da4
- **207.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 73d18734c62b4b1388cfa84f10e68ecc
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4144; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 631, "y": 710}, {"buttons": ["right"], ; visual=unclear; refs: 87c510c0088c4c39a5c39834bc271696
- **207.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c8cdbeecf864631b296dee55832eab9
- **207.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 392121f9483940d7ad6e910cb625e5b5
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4156; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 639, "y": 716}, {"buttons": ["right"], ; visual=unclear; refs: 072caa7b298c4b7f9699e296cffc2159
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bda0ce7f30e7411d9e67656bed5798b4
- **208.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 44a6f1dfdff643388028118d51c4f88e
- **208.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4168; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 639, "y": 722}, {"buttons": ["right"], ; visual=unclear; refs: 3f3e37fed35043268c97e213f495c4ab
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8d23fee3be14d7bafbf979a4f588751
- **209.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d63a47d614b84757b1304a4d33eaeb32
- **209.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4180; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 639, "y": 722}, {"buttons": ["right"], ; visual=unclear; refs: c3c399746e48482e80d0cb37cdcb025b
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76a592ec50254ccba305d1a39d86cd8a
- **209.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a3e370fa55ca46229151434c39558e9a
- **209.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4192; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 639, "y": 722}, {"buttons": ["right"], ; visual=unclear; refs: ebd624cfc38b4bc4a2f90d08709603ee
- **209.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aef0528be740432cb36ee2d3eaf8e741
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 639, "y": 722}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 211.4s; refs: 0b2b07506a304ac8b9a145ecd0083513, 5bce7cc052ed419fadd76c55cef73dd8, 59e2971136d041fcab5eda7fdb881f07, +2 trace refs
- **213.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 720}, {"buttons": [], "duration_ms":; visual=unclear; refs: f71065994acf474f9b254a5af0fa5cce
- **213.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 720}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 213.8s; refs: edd8431f04bd405db320a1e535b07a52, 0b61faea9f874173b7ccc32a580242ab
- **214.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 719}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89639d803b5f461399b1aacfcab4cf41
- **214.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc8623654302452c9e2eaad84bb54d95
- **215.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 712}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf8c9d5328b04164804a03048386f934
- **215.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 555, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64191a15761641bd9838313ec1ba6978
- **215.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 705}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ac80f71428f4899865b4b2ed778935f
- **216.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 705}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64ce6a20acc442438fe34bbc2e327173
- **216.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [551, 705], "release_at_end": false, "sta; refs: b3493db8a40e48d3941417038a3fd063
- **217.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 35c23673a68d4559ae3f3996ae950f63
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4344; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 551, "y": 705}, {"buttons": ["right"], ; visual=unclear; repeated 10 times through 222.6s; refs: 8e026d06dd274e58a7b5e3cc0aaf80d0, 4ff062b10cad4a5e93987b53bace008d, e5bd00f2b814419782c157c216dbb892, +7 trace refs
- **217.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65ffebe355f745b884f9a8e1b4e6f1d6
- **217.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 45980ec7efcc481ea311ff6eff134b09
- **218.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a9f59c307e045af95d035c5bb0ab9ab
- **218.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d6358d0a0bba424a8b54880213a783ae
- **218.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25865a7270914b05919876364948d296
- **219.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7dd6109c949a4a369d82cb4f0ed2677b
- **219.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8232a3ab6d5f4496a0a2e5f6c3e36a2f
- **219.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 26cd54d9c8624832992376f9e8879118
- **219.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: add49dc449f4407a822887c0f56eb561
- **220.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: af6b3a1b72894c0c820a050348cf384f
- **220.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 645df05237644738b83a774165c3dbd8
- **220.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 28a6dfdb98cb4a23b31bf5afecebc5c1
- **221.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0030cd963ad48eea28e3861913a5135
- **221.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3b35360f01d54df4aaef4aff4106ff7c
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 912beb43bcd84d85ba65aa56099437dc
- **222.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0417a450c5a54d79a5cca564dd9a23b2
- **222.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d24fa5e66b96443a96f9e13d0a26626d
- **222.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c310a34187a9482f8091c57487703c47
- **222.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 605b4d4883c24c2bbf9039c753f1775e
- **223.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3cac57c92eb04eafa7030ce00e5d093f
- **224.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4480; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 541, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: a794e179d30143dbad7f81845fcd909d
- **224.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8964ce4c81f14c2faaaf276b694a694e
- **224.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 407c29e17b2a4e268232494836789555
- **224.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4492; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 541, "y": 701}, {"buttons": ["right"], ; visual=unclear; repeated 2 times through 224.8s; refs: 0403594e81844b77818dcb3bc8f44cb7, 8cf4b7c8d27a47bc9a4368d66d52223c
- **224.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc4d4232d67846e09e897aa788a596f6
- **225.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fc3e69917bfd40f7bd67c5ebf8ae05da
- **225.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4512; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 541, "y": 701}, {"buttons": ["right"], ; visual=unclear; refs: bd4057e6022c4bcc864cf62e45f4a865
- **225.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45158ed29a3b428fa2e6d77c3be0fca6
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 541, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 226.2s; refs: 2ad2b0898e974da5bd113ad39acd7def, 028ef0125f18461e948a5e1e33a98f9f
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72e1d36d611f428ca89fa89b6b846a32
- **227.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c078e8d3d8d4c22ad9285b8978528a8
- **227.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 530, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51d39dd94fe646d9a0c89b7fbb89cac9
- **228.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0f1a8e8f36e48f28e7e04076f2eb414
- **228.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 520, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a9f2f233eb647659312cb0ee6db1f75
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 520, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b95495eb3274d5c8a521f0119be01b7
- **229.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [520, 683], "release_at_end": false, "star; refs: 69334f4ab55c4003b75f52891e317642
- **229.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4588; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 520, "y": 683}, {"buttons": [], "duratio; visual=unclear; refs: 7975cd12e6b34d6d980d3cfd50440b0a
- **229.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 520, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64864d98635f4ed4a142e74f3018a565
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee055722efc54982b09bb99f8192c64f
- **230.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 545, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88885460c3f04ba69e6f3aa29e207b11
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 556, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a859cfd94914f8e986271e742097a9d
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 558, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9fca7fdcf90e455397b1d69b0e9ebd32
- **232.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 543, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bd719aa576f4de7b0285e6008800c38
- **234.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4680; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 472, "y": 670}, {"buttons": ["left"], "d; visual=unclear; refs: c41a6f3610b04733af8fb53bb5874996
- **234.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [480, 670], "release_at_end": false, "star; refs: 95b53cbda7af4c9984a14abde32d29eb
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 478, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ece67d6fa334044a7e772658aef8654
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 478, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 235.0s; refs: 64ff486455bf4590a2800b8c1810c322, 88682830af29455a9102e91a1b8a6b76
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 672}, {"buttons": [], "duration_ms":; visual=unclear; refs: b86e874c59824a21af84c306ebcb909e
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 512, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 335ce0c063b84b3e99d871fdfd5d06a3
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 512, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 236.6s; refs: e658a8f115224682a4c322eb2596edbd, 72a927e385c0414fafa8d79d3e0681f6
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 477, "y": 655}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b967c93a57b42818161c86e336e8aeb
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 477, "y": 655}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1db717e56884f339e508d6f5f4bd0e2
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 516, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: de0bb870eac7445b855c4efd61f4181e
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 527, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67a521bab0134d67895e613139ec8a64
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca19a2c059bf4800b33471e98fb25cbe
- **239.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4abfa8e40744d0daed84c48deb94a5d
- **239.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [517, 679], "release_at_end": false, "star; refs: b7b7d210f8ac445490618826822347ea
- **239.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 518, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78cf2d96fd26471180142eba79e8ea51
- **240.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 518, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15793a4550aa4387b9a3728ca41acc60
- **241.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 518, "y": 685}, {"buttons": ["left"], "duratio; visual=unclear; refs: 9e195e5912ce4576a61fcc737b4c975a
- **241.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [518, 685], "release_at_end": false, "star; refs: a5756d9e35db4469831b06288556caf6
- **241.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: c00d7c6d2bee4025b992c971f0b0bd0f
- **241.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 556, "y": 704}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9e6bf54485449fc9a17bfc1bd151a30
- **242.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 747}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71dfbc4105d5477c9d40459972162f35
- **243.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 675dcaddcc344a928358cb6aa4e453d8
- **243.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 669, "y": 743}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49988fdf83524b9e8ad5d0647429211d
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 742}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82f8164635ec40ebb6025eb461197af4
- **244.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 742}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 244.8s; refs: 5f9b0cbcca0b406eac89f516485e7f77, 46964b07ae584a458148a13ebaee6eb0
- **245.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 742}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20bb7033e57a4a02ac54b1a310dfa422
- **245.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [674, 742], "release_at_end": false, "star; refs: 6a957d30b6284718bcd765d291ced9aa
- **245.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 742}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58bda298ddd148358257c86cccff88d3
- **246.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 741}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ab6b1103e5c4ecaa7016c16e50a7085
- **246.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 741}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 247.2s; refs: 91180a24f6214a54b41c53950fa318a1, 1dab21bd061042348a23ba96844c801a, d746a81dfc2649f581beb1bf180a0ebd
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 741}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49c9d7ca59cf4e1ebee8231290c7563a
- **248.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 739}, {"buttons": [], "duration_ms":; visual=unclear; refs: fef967bbe5c44f02bcb7fcef6495553c
- **248.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 652, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61fd68b36dc0432a8e3e17a797570c6f
- **248.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 647, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd056f86383f4887982d69f52806b6cd
- **249.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: c734e6b72c9d40fc9d3eb90c07dbdda9
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8f1cf09ae9048cab3cca048bfeca901
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 251.8s; refs: b3d8a66eee0b46739ec3cb49de63b750, bc1067e75e6c405aad45d66f6405170f, 6a4d44b69e9e47ff81ef743bd288d3d9
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 643, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bc663bc7f294bebb58d5f3e410f820d
- **252.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 738}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9f05d3cbdf64a5190c62b5385b12057
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 738}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1b19c2a6128426eac70fe6f80c5124d
- **253.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [655, 738], "release_at_end": false, "star; refs: 2793ff00d1a6489aafca4620240184e7
- **253.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5068; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 655, "y": 738}, {"buttons": ["left"], "d; visual=unclear; refs: 38a460f646e34c19934f91430d72ff96
- **253.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 738}, {"buttons": [], "duration_ms":; visual=unclear; refs: f266386fcabc484aa590ddc5693d6894
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 657, "y": 736}, {"buttons": [], "duration_ms":; visual=unclear; refs: beaeec03723d4e5eb2f82e2233d90620
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 658, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: 513eec9fcc27472bbd2312db1c1b5912
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 746}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5b5ae9d627c4ab692e3b054380a3834
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9227ea47d19b489986675db018f65b9f
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a49838b6d384c5f8ac38d97dcbafd09
- **256.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [660, 750], "release_at_end": false, "star; refs: 269c8b98cd1f484499dcba02a5a301ec
- **256.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6038143a3382411393bd1e032b4ae3be
- **256.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5132; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 660, "y": 750}, {"buttons": ["left"], "d; visual=unclear; refs: edfa2a7362b84b3f9795c3d07a81543f
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5328a8cadf14e1ea42ea59dcf8d51ee
- **256.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 744}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85ae153e44cd46f58497f1889c9f49fd
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e60ff022f764cfa84f586419cf037fc
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c0b2a17caff48b1819dffb9da4f0f2b
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 734}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf8868060ed449f28c28fd4df7b957a5
- **259.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 732}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04dedf10d3d744f3b42b1894c21967cd
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 727}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d303b1ca6ff44e68cc79e784e110520
- **261.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 650, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b14fd23176f4c3fa4b00a55050f5780
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1385bc01c9e741e6919257e488ebbc66
- **262.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35190d90a13845fdbd2f6ddf581f501b
- **262.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0248bd03bf464e93af03467848942fb6
- **263.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [656, 707], "release_at_end": false, "star; refs: bd1ffdada83d4796957ea9798e039293
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd4dfa396a924c42928c249692c264b6
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 708}, {"buttons": [], "duration_ms":; visual=unclear; refs: d71b533cea7d42279224fd05d92d2694
- **263.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0660f9fc17444e81adc04271db996b30
- **264.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8e43bd9cd1384b43939622b71ea37239
- **265.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe8c728a61b0462498c8698e9cde7a19
- **265.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [655, 718], "release_at_end": false, "star; refs: 52c30a02a5af42d8b5bf96d6cf61f2a0
- **265.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86be421a272348c8b3078cf0fbf8046f
- **265.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 720}, {"buttons": [], "duration_ms":; visual=unclear; refs: 112f55670b1d4292b9b3b040e28adb74
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 721}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3ae0592bfea4abab5f77c492a5bf109
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 721}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7cb51c3ee394ac4b23e660d763b62f4
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 720}, {"buttons": [], "duration_ms":; visual=unclear; refs: 80ea8dea1b0045e0bc77eb8573ad3359
- **267.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 720}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48c4e201df924752b62ac47a9581ce54
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff09446bcaf84f52af7a411ba1554207
- **268.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16bbf53759214a49b66903fe2325ec26
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bfb77effd3e4b33adb6d64a85622143
- **269.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [662, 716], "release_at_end": false, "star; refs: 3a05edaa2bf9485baff0eb6946aa9288
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 717}, {"buttons": [], "duration_ms":; visual=unclear; refs: de8981fcfa4a4229b8d8bffb231b188a
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 611, "y": 709}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4df03388bae94175b00b004dc94967e0
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bb948bf0f154b4f8d099b19a773ef3c
- **271.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 697}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d4bb85bd3104b9b9abdcbc7a07a8b93
- **271.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 697}, {"buttons": [], "duration_ms":; visual=unclear; refs: 606acbe156f84dc8b10f299dc2f87d4c
- **272.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: b02969a65d8b4acaba54827f05bd09e5
- **273.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 583, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: fad369c8eee445d9b6a33150b0ca600b
- **273.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 574, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5898ee8072094d1ea68a955e8d388391
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 574, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a891d895e49421db55afb547be88bf4
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 575, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a1605828468451cb00f98d9099f2f5a
- **274.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 575, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d27fec8c4a54a99a66833ab246ca123
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 575, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13b2e7b768e3412586afab30b568ad43
- **275.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [575, 642], "release_at_end": false, "star; refs: f7f12f31dc3042b4b4028249f8436754
- **275.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5512; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 575, "y": 642}, {"buttons": [], "duratio; visual=unclear; refs: 02cb7a6c80a249298a9cdbc9c903eed6
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 575, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 276.4s; refs: 2fbc0d2dfd5e428dae8ba0b06b1c5921, 8f171b0d2f3f4aafb0dee93992c26ed8
- **276.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 576, "y": 650}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3a24d100ffc4619905ad241e1bc5587
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: 164d3ce20cad4eca9fa3348ed6a4480a
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0fb8b1aa79542fda17cb4ee6e3bc641
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3ed3faa2802499ca4f9f7114291f5d2
- **279.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7e649c845fc4d63ad4dce21f46e2644
- **279.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [578, 671], "release_at_end": false, "star; refs: 3900ab7b49944f8696dfccb106786ae5
- **279.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: accf7f631acb42f59325860803f0ecf7
- **280.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 583, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: e06ea7a561b547b09812bf1f16cfca68
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f99d5a150beb4b45a2d20c02288f531d
- **280.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ae81df44fde47c08b591772c1966dcc
- **281.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 671}, {"buttons": ["left"], "duratio; visual=unclear; refs: bdd92cce159d4c9a8f0baab1ea7068cf
- **281.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [587, 671], "release_at_end": false, "star; refs: 473c97df70844c7ca73dbb485ce08091
- **281.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58b670e24f394687bfcb34169ddbd69f
- **282.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 583, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; refs: 339ad55baff149a38896cdcf54c74162
- **282.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: 995758f4cb0547048929dbf13a34f478
- **282.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: e33c612d267148bc9cf8f332c5492f5f
- **283.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [577, 683], "release_at_end": false, "star; refs: 5e449aadfe614fea93e0c4de44cd71e3
- **283.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5664; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 577, "y": 683}, {"buttons": ["left"], "d; visual=unclear; refs: 1af89118b7694d4db6fbaa9a09278336
- **283.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 286.4s; refs: f2f2fdbf86a64bef97d151d9e1d2f800, e874eab8570349069305e1196ce2bcaa, 703c428f980649c1869823c03fe64e84, +5 trace refs
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ff37d6ab49b437d9601b9a873885705
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 289.4s; refs: a35928d75db8450d93ccfa75316e703e, 3f60bc02fbfe44a79a889d143892aa10, e3c3823db778404b89baaae56e168a79, +1 trace refs
- **290.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; refs: 756c2fb0ace14a86b40bbbbcc9d5e015
- **290.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [579, 677], "release_at_end": false, "start_f; refs: 2d9b7e98446a41ec8cb3f0287d40a8a3
- **290.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dacedbaee8ee4315b6780f50bdaa7d18
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 579, "y": 677}, {"buttons": [], "duration_m; visual=unclear; refs: e2476e64dfc04b14ac659da998950074
- **291.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19e2d03bcc4b40c48558d76c4b859c28
- **291.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 579, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06c5c6fad85e41b494cf8e4e0a19a74d
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 583, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cd57efe5c554affb94f7f836d028dcf
- **291.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 584, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: eb21a151feb8465ead569d23f477fb96
- **292.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 584, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2aed5b6a4bce49bb8f1b5b6353e25733
- **292.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 584, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 22f3bd6db11f4ead89a2f8f84cde1f63
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 588, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fccd8a073374246b8c255d89c7effdb
- **293.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 589, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: cdd3a519b0f749f0824c92f8ccf22751
- **293.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 923d2d1dd6eb498e8181402c2b3fe0cf
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5843a0c8c9044cde910589dd107c20a8
- **294.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 864b5757b6de40c88dcb0292f8d34e6b
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 295.6s; refs: 37c5b5046e384e6f992bd1d0ad713cc3, 8b64b6c8f1044905adfd30ead2a36946
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 596, "y": 685}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 297.6s; refs: 7ebc6bfaa44746ddaac8457737c8697c, 0019b29bf7874e4c9b2fa596f3c0a4d2
- **297.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [596, 685], "release_at_end": false, "start_f; refs: 1b2676f5b67d4effa3545ad3ce357637
- **298.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 596, "y": 685}, {"buttons": [], "duration_m; visual=unclear; refs: 3e63385d764e455caee2c024cae9a318
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 221567841f984bae81c0c8dc540488a2
- **298.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 93b9d1f44d744c378c5fadfcf4e64f3b
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 596, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 299.6s; refs: d2f217f2d7f84e0f8bbcbddafe5723f7, f2e7959ac2ed44c59b70591fd841bf36
- **329.67s | G4** Inputs released during interruption; refs: ee8cc3b318ea47749718c6a3601d24f9

### off_line — lumine2_four_games_300_seed67_promptfix_01_r01_04_off_line_off_line

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 8.6s; refs: 8e1b6b10fe81432db80229349639f7a3, f541c3058e314457a08c76a328764118, 16cf17f8641642d59df0483bc3f717ce, +34 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 589d6b8367f2438686801311b32280f4
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a37f30578e2d4cd099ee70796d1295a0
- **9.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 90b54d08712c490080da4d8f21709751
- **9.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebecc3387c8f44b0836331f3d87bb23c
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 10.4s; refs: e957d659ef86405f9e21bed19e9dcb20, ddba74fef262400087b7cfd28b9b8467, af7972f2658c477eaa49d086545a3c8c, +2 trace refs
- **9.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f05e9aae5653408dbf68bb094f9f4aa9
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 888b0db520574cb49668bb7fec12caea
- **10.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 47e45e8995254547b517386ab485a58e
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 5f36df90d0ae447594c194069a4aa533
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b826c3e912264805a0988bec829adc84
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 13.2s; refs: 7010f5d2b20a4368bc399af86ce8f78d, a8babc01a59d4e3d873e3185e92c94de, 04cb7c2255da4e63b52e83cf3a5036e0, +8 trace refs
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 14.4s; refs: 50631e81858f4242a17248fa81b193ee, ede395fc70f8435e851df28eb988a66f, c1737e2296634e848e0accb0019fa0a2
- **14.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 989c0f5d7bae475eaad772f93a24e012
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 38801f82e4d54f6281230a98ee0805da
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 16.8s; refs: 700ddb0003424ef8b04f2affbacda067, 9b00d0f8808d4abeaaf713eefa9037df, c9a4b046670641edaa57243c69d370f8, +8 trace refs
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 7fa9d0ccca2e4bd78f2fc7801d66801a
- **18.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3f96071cfc194df2bfde4a1f099dacf8
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 23.0s; refs: cb9a879dafe94a6e98a626f132321918, 836c4f2c3e09493d954e3802a95c3103, b1085dcf6d714bbdab3b8a61f5e04b65, +20 trace refs
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a90ad9f610e4c80933d61bf3de9fc1f
- **24.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 3d77293e04d84e27b2d65c07b60540d4
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 25.8s; refs: 5607bb39b28442e299650c6d31cc5ab7, 088c986b425840308dfded4f0b7ee5ff, a50a6247e7364623945aac84c2549ba8, +5 trace refs
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 1635022292b24aadbe6864e07f7ee73e
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 26.6s; refs: 272fe3a036ff4478b7fe4d5380ca6096, ebbc6fffab3f4a0593a7e9322797bab1, e90fd26f84464e7a8fe144082503153a
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 46a17dce98384643a4f12b17cbf3eb1c
- **27.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ffddcb4e3597431da0ee0bfe63053d5a
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 33 times through 36.6s; refs: 11656a42db48485d93668b7ab576778c, 572bff7a37454992a595b7fd0d73656c, 0534d52024424773a957aa4c321b496d, +30 trace refs
- **37.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c8e78b386074347901aecb94950ed38
- **37.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5be97cd41c1043208a38e55e06b7fced
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 9d2d425c34254699afffbc65a6044b7f
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 39 times through 47.6s; refs: 66e76416599640e6b73231ada38ce8d4, 309a100e1b164ffea0b56396fcffefcb, 6c16b49d29df4c67af3cff6fd88671e6, +36 trace refs
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f08cbc3788b045a797e2b89be45a3f25
- **48.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c0bbf01783894da38f16449a74049307
- **48.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5e47182b5bf940f08de18c57afbb8dd1
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 29 times through 55.4s; refs: ca4dee6f57f64c25b90f4bb87094404d, 2f5b46c6c562405ab19e4886f1540cc1, c24f61fb950b40ec847b941b35fa4c58, +26 trace refs
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c0ace7168f36430eae53b935ae16ce5c
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca174ff7194b4e65b82173c5bd409253
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 58.6s; refs: 7874624ea76c4e6e8609a6e3832f6ce5, 4d5e3075664447b1883da6d6fc1ed9c7, 39200603d3e045e0a1a244b1a08e20e7, +9 trace refs
- **56.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: eb92b9764a3c492090979947410f8def
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7f047af826464786aa2f6badd95f674c
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f2926b1faaa4a41b12d59b8b08fee41
- **59.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 321], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c7b019d59bcb44c3bcd84e51c27b03e0
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 321}, {"buttons": [], "durati; visual=unclear; refs: b1601c66672144babed32abb4447dac8
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 60.0s; refs: 1b39c1571aae426aa8566bf5f28b65ce, e9f4a13a7d3d478787fb5b6941cacb19, b809e3365d964fa6bf7336a02810a4cc, +2 trace refs
- **60.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e8ad452d8b64444b53484363f1bcaf5
- **60.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 321], "release_at_end": false, "start_f; refs: 3df10d55ee9d4021a8fc3e9317ab7b10
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 318fa58f76a84262afe006aac9029927
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 62.6s; refs: 8c957d66613c4ef4bd9a009fa8339ce4, 7aa0db33e5114152bc080e5e1af67bd3, ff3476bc8c4940679881b57461cbc376, +6 trace refs
- **62.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e2ebaf60fd64003a6944bf9dac5922c
- **63.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 321], "release_at_end": false, "start_f; refs: f36a56fc3f9a42b3923d086985cde29a
- **63.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 611deabe66714c95a02255be04b33f22
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: b333e40c9247454bb83cde246910843b
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 22 times through 68.0s; refs: 3124068b33e4485084812f8177919fb4, aeeb17e2f8074c32a4f654d26b9e0161, cff813cbc9c14c45b1e526d732c8c558, +19 trace refs
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 321}, {"buttons": [], "durati; visual=unclear; refs: 98fda3797a054aed87fd2a9d0f8f0464
- **69.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 321], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: dbb2256456314c5ca25c4bb77d143919
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 32 times through 76.2s; refs: 042de80930df4b12b09005f929bba068, ce9ed979a6a645fea0e8b62acb70bc80, cd6b9598ec1a404d95bfd04e519bcf04, +29 trace refs
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 788c2f28cd51492fb05881d1f2456392
- **76.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 321], "release_at_end": false, "start_f; refs: 93cc4501991c4b13a76bf011891d685c
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 8e6abd72b07a494ab10792b0a835c9e0
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 77.4s; refs: 08b0dcd26cc745268555a84231cc4365, 41d44d9efd554f428efee739224ee23b, 887b47476387415082d86377406c631d
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 321}, {"buttons": [], "durati; visual=unclear; refs: 70993c7938194c61a6f0c2570ff1fec1
- **78.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 321], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 75db00fd1a8c4d5987dd53b6a0d71100
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cd67cd13ef44bf0a479ec161c52e17e
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12c39a87a1554f95a9d96deea41f48bd
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 16 times through 82.2s; refs: 54a51d69e6904b239b74222c99fe8bbb, bf39c5547e574799b90bb53a833a8f87, 067f099f93544ed890c709763018ea7f, +13 trace refs
- **82.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8a6a5b44dea941d88a44020e7de043da
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 1441d38d96f3417d89490cebd10afcbd
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d4f43f7d673409a94cf4f4731ee4a4d
- **83.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 9d57438bca7347c29f6a68b7d84c177a
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69207194220643d6b932b30f90408906
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 86.6s; refs: aaee5fc0b5fd4523b3b5dd2dec0d26b7, 5669b6173c524c73b360ea066230dd72, c6d0778c3741491fb3201b4565731d35, +11 trace refs
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: ff10c908790045348669457cd4f9febc
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a288577b39349d18822ccfbb71924b5
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 321}, {"buttons": [], "durati; visual=unclear; refs: af9dcfa4be384668b38df7bbf83851c1
- **88.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 321], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5d72949aab674040ba4d5fe3caeb9fc4
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67cfea9d2b004f32a17f214b9826bae4
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f45c73ce6ab48c783cebe60fd8f6468
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 16 times through 91.6s; refs: 063a4e62c5b14811b171e7ec2c860e80, 3e25096500474a41b12d88ed0cd09ee3, e39c3ea09ff445a38e9b95e0ce23a3df, +13 trace refs
- **92.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2d767bbc4cd34724822f8f018bd91c0a
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 321}, {"buttons": [], "durat; visual=unclear; refs: 03bd1e96caee4d71ab4a0de894a165af
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9cc1e4789f941158b151050802f2577
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 94.6s; refs: 0576ed510741480fbf2b4ffc6819d5ba, e6c8891aa6b0407d9b323d98156d7013, fbd7bb8d5c7b4c0aa6507cc405644ed3, +7 trace refs
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 321}, {"buttons": [], "durat; visual=unclear; refs: 802c84f58b4043da86aeaa5ae5b01692
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 96.0s; refs: df6ecee25b644ee2a3eaa1a37bb550ef, 781dc3d7bc4f4f1095b4319b6cc11ba7, c30f6a3376364a1590d29a37e3d04ffa, +1 trace refs
- **96.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: e4365aa1dbdd48e8aeccea3010336476
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 96.8s; refs: 9a821c95499a44fcb2ecbde00a86d01c, fed43e4246c54e9dac3162b0f9e5595d
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 321}, {"buttons": [], "durati; visual=unclear; refs: dbddf6d293ac4c45bf81486e85488794
- **98.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 321], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6eec838fe34d45448ea5602d0bb98cb3
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 103.4s; refs: fd3ddb7e14454ed996d6bffc21025682, 091bd9a05ec64b008ce0b5a18ccbe2e8, 782ad8ec29bb4e86a37cf43d9ab62553, +16 trace refs
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 9 times through 105.2s; refs: d2a957b4c0f14ff68d263a5b1ec24dd4, c415b690f649462a8fab895b6aeb9b0f, 8d0f23b58d8d4c63bff51faf3b09fd69, +6 trace refs
- **103.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 321], "release_at_end": false, "start_f; refs: 2b9c424d73414a428ecc49e35be5ac4e
- **105.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: a7e7d527bd86433393e036166ee0fa8d
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 321}, {"buttons": [], "durat; visual=unclear; refs: 205ba0af9d594779bfdf080fc65763a7
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 106.4s; refs: 5159621d533c40e3a1119c1cdff54b28, d005f0e0d73943f0b5e0630322415243, 1a0993e38467411a9ea68358a95f0078
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 321}, {"buttons": [], "duration_m; visual=unclear; refs: 99e2760378e048868eb69a0e93739784
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; repeated 35 times through 115.0s; refs: a1f737aa1b8a42839df32b60b5bb6682, ccc5ba8eb6aa4fbb80eafb5a6cecfeb3, 57d9b4bf356a4c01879ec5119eadd8d8, +32 trace refs
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 810a830fb06246c1b72616c496dce821
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 116.0s; refs: 7eb426b9d86941a78e53ec1e1c00ac4a, fd0d88c964954be59809c89014b3b8a2, 0963a98454264fa18cc6e5b9cbb557c9, +1 trace refs
- **115.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: b57da69181384792be3ace8f8a357cdf
- **115.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c4379344c6fd4f84824906703c914f7b
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: c437eca9003042bda799f8c4b3c5e408
- **117.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 06ef3ec221144e6f97b0819f57aa78c2
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 117.2s; refs: 5fedc4c39d914d0e894da1a29855a251, d2dd297df208493fadebd55f45cd7c73
- **117.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4256f118a4e4b6c8d9f61b4bfd647fe
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 319}, {"buttons": [], "duratio; visual=unclear; refs: 16da85831c2443e49bfbcf3b09aef090
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d71995f21c843afbcaca24f9f8eb4a3
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["left"], "x": 320, "y": 319}, {"buttons": [], "duratio; visual=unclear; refs: 66379d9e0f994e6cb2a0fb7899569a58
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0fde417f1d9a4758a80abdf878b0b376
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 045723e3a2ed4a42910e6c7b5919c30b
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 120.2s; refs: 824d9f48a44441bfbaabfeb0b7ecc410, a070223d316d433abbb095626fe4bf9f, 7d4c8fa1123248d7b4e0106d69e88134, +6 trace refs
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: fd6ba07e72b74cde810ecc38be0a2cf8
- **121.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6124a976a02144e4833e4a246ebdcd07
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 122.6s; refs: 00b2247ca3e246d2b77fe51940f9e309, d17ced0924b24e9095914cd07d2a3bdd, 86885cb0fccc494aaa863d8133d4a346, +4 trace refs
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: 99ed0d7691f443139b9d3283f2c1c06c
- **123.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: da1ec42515ac41dda9dbc9ecf84a7e2d
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 35 times through 131.2s; refs: 50ec6b941bfa42bea8c5523852c614ac, 3bdc742de3ac4bcc92a8cd8d781ba44e, 3aad0e235aac474faabc039da1540a77, +32 trace refs
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: d4446c3f0092478fad75743f0c53edf8
- **132.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6076a44bd2f349d4a54512ceec4dac7c
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 95 times through 153.8s; refs: 67d206c9809e4385b0fb40fea2215b85, d0f55759d6044e8abfd5730582dcdc6c, 2b4bdf046a444facacbc5e43a81d9fb6, +92 trace refs
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2532b5ebec0146a989471f52a61e59d1
- **154.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a23eef9f728e4468a42d6972ecbd0e4e
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: c01b7b7d984c464b885a2022972f7f38
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 162.8s; refs: 49966dd2b8ce48ee98e3165ded42f3b8, 2fb91662728e428c839f5d22d9dc8c89, 4957f070f72949399297619dd8197b35, +34 trace refs
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1ac1234bf7e4b438042fadaeda33d6d
- **164.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9dbc52adebe049ba9b22151e85637cf2
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 909d103e4fbd48048db8711be35af37a
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 55 times through 176.4s; refs: a812a255fbec4af1bb28bc5558ff8cd7, 6c555508afb44e59a30f62a694851da6, 704229d33276404eb6fe334120927de3, +52 trace refs
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: db2b885cbbb941f0b0602ad65e0566ca
- **177.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1ccefa1523ef4c40a001cacac00de907
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 43 times through 188.0s; refs: a4613614c65b4ce79014a0593cc5a644, 6d934143c6e24460b7cefb688754d857, 2190396107994edca058b53bca988390, +40 trace refs
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2424b9e2a96b4da9b389eed8ec0f3b5e
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 27 times through 195.0s; refs: 8cd4a3e9a5e5421b861a9ff0159179ce, 2908b2636a004c9fa6ca8f4adbc4be39, 3d5997ffe28a43a0a078db60a45c6fbc, +24 trace refs
- **188.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 28b1417355f64cedbacdf118d3ca147b
- **188.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 663187bfd59949ff813450385dfd9eaa
- **195.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16c43f6dfe8f43d28662558e936abe2f
- **195.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [322, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: f2b41d73b6b04e06a60585ce96b6b671
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 48ae29b8f2584c81906d0baa1be5d3be
- **195.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 38 times through 204.8s; refs: 6c7a1283b4c94a608f9c1611b857f76e, b9956fca245e453e94eb5278971180a9, acc99db381df42319bb2956c9e2740da, +35 trace refs
- **205.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 277db60f4f5647e58d5093345b286307
- **206.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [322, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 0c4e4bacd1ef456abac4047242029f0a
- **206.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 214.2s; refs: b4371b9d86814409964233140cf7b6c2, c5a4afb3a06749039d292bac9da39f67, 9314dfccd97f468690018740937fa106, +34 trace refs
- **215.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 0f9586fbc06e4ff1acedcdb2afcf2ce6
- **215.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [322, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: aa55432212a945f08225bd0b4ba11c2d
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 56 times through 228.0s; refs: e1865bcd2249413d8ff81ae635b1b0b9, 53b2759693bc423a8ce8d3eb2ea10765, ee8ce6e4a2d14115af48d4dceefd130a, +53 trace refs
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 5172d55fc9404f91b2a7d022e51c8eed
- **229.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [322, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 276989be810b4c28b3d38a5ebf345e15
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 322, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 102 times through 253.0s; refs: 8899e85c412a4e7fa37c8963c595872b, 304e486c05a04e54a7624412f7551e1e, 189155689d954b2a8ae7887d3dca96b9, +99 trace refs
- **253.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 321, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ce99661509e40e8baea5a471387dd68
- **253.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 321, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9ab23f1246b4cddad5167dbe5477d02
- **253.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: b41aacd76b1d4d29aaad548a0387af60
- **253.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 315, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a61efe93a1e4b828abf14078f0801cf
- **253.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 44c431d20ebc48a38789eeb79e04a598
- **253.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 315, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 255.0s; refs: 039b0de815f641aaaea678fe4554d776, 7096d1b5623c4e31aec95b345a55d881, a4cf6320f6134a08a702c8645742e180, +4 trace refs
- **254.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: fe7923ff7fad470fb2f68be232c698ac
- **254.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 425524710d7b4a60a511a9643120704e
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 315, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: d9a0e9e0cb38428bb4bc9bb48a8feb43
- **256.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [315, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 64292305e4f34cf28082707c1ed2bf74
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 315, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 258.4s; refs: 74d56be8388848708394f600842c5b6d, f263acb7b3294706b28e697af342d917, 045ae0c99b3c4b369ff7a3f22e5eb352, +5 trace refs
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: b53fa4d8d9fc4699bf30cb65b2436226
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 63 times through 273.8s; refs: f59e03ffbef5428c970c970c0086a1d6, 3363b97513e04eabbfb52bfa7e528c84, c822b5d63c2f44329516ebe578f191f7, +60 trace refs
- **259.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: f6fb9641b92448f18f74266d77e401dc
- **259.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7886d5aae76c4d098cc112e94131035e
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 305, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: b31a184935f2497eadeaf36119d7a686
- **275.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9dcf2dd21f8649af8a478202fc9dcdbf
- **275.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 275.2s; refs: 7f336cd078094fecb3208c965890b3c9, 6b42a04a4ecf40fcbca196eeaafc6d3c
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 305, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: 5ea1fd75cad342dc91181064250fc574
- **275.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 668bb89b23d14816948ff0f23a43b91c
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 305, "y": 319}, {"buttons": [], "duratio; visual=unclear; refs: 42e7f425622e4e1ba910dd57ee65c76a
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 277.2s; refs: 7ed673ad21dc488db437a56cbf7eeee8, 24b5f27fa5d74150941450644338e142, 854b666cfea0451688643d6621637015, +4 trace refs
- **278.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 305, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 5b8a9612ed4d42ab8480e08e479c488b
- **278.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 31f3d90b006949aab38bb4bd2329534a
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 280.6s; refs: 3d5a33f4dbf9477c832f697318064193, b3ab338a653b4d22a653cce19f249cb7, 4beebc5c36904bc58f3cb456c8f2c8a3, +6 trace refs
- **280.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: d13f6cddedff48919c84c10d1c574950
- **281.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 057020a6350842c2bcda2523aa13e81a
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 305, "y": 319}, {"buttons": [], "duratio; visual=unclear; repeated 3 times through 281.4s; refs: 3bae216690b54f0db52dc274875bb98a, 01c39c9f867a4c3386dd7a558f31da95, 617a227d5cea47a88bdc43fea6e97b6f
- **281.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 305, "y": 319}, {"buttons": [], "duratio; visual=unclear; refs: 9e46038cf5504f159fca575389cc2b5d
- **281.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 283.4s; refs: ac320869c51f4aa3afd8ed8e8e726e49, 5c7b530948d14b1d984c622c1127aea6, 9bd3b9bc1cef4b389cf49ce6d231087c, +6 trace refs
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 305, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 8e5d7090530f478e97883817337b96a9
- **284.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d46f956dd28a426a9c3401026cc6234b
- **284.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 37 times through 293.0s; refs: 4f3eec59c5c7404580d16adc1f6b075f, b1757ef68ad7434d80ed37d02b4f2bbe, 13b44a07f9d14eb58b7238b25cfc08e4, +34 trace refs
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 305, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 2a04141ccb9c4a8e96d2bc3c4452ccd5
- **294.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6375fb0ffe6f4888844ceb5fac7f06a5
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 296.6s; refs: a7ed57d4bf6546e1a25622b7ac3e50d2, 2ab78d8fb8b44b99996255b54ef3d9a4, 88a020d8b2e149eba6086ae9fa0f4bc1, +8 trace refs
- **296.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f9fc63458854f0799dfef8cb86109e4
- **297.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [305, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1499528c40914df08cc3b127fdf8659b
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 305, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: 9d04444bef68496fa0c864d7ad97537f
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 305, "y": 319}, {"buttons": [], "duration_; visual=unclear; refs: 04703b3872164b32b9a0063d9dc013a9
- **297.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 298.0s; refs: 89de0efce4ef4d35a7ed9e88d16da55c, 2725f775dff94da6849a3199564e17be, 047dddea75084fd4a516c77a3874bb18
- **298.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: dae20f6cac0c4c258b4cf24f76462338
- **298.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e053a7ff7985485ba2f5bc519524c79f
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 299.8s; refs: 820bbbd8cfee41bfbc57e84ea3ec285a, 0860cd87bbef4430a0d870f9e3186265, d1f5c7d1a6704743a08e1ba215479e6c, +2 trace refs
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1f9c1ee18be847aba7d0d76700bbe11c
- **300.36s | G4** Inputs released during interruption; refs: 2d927a0128d242949f5d11aa7641e8fd

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `34.997s`; investigation duration this resume: `402.917s`; cumulative investigation duration: `402.917s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1340.165s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| LUMINE2-REG-01 | incomplete | incomplete | 111.827 | 200.0 |  |
| R-09 | incomplete | incomplete | 87.626 | 200.0 |  |
| LUMINE2-VIS-01 | incomplete | incomplete | 120.333 | 200.0 |  |
| R-05 | incomplete | incomplete | 83.131 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


