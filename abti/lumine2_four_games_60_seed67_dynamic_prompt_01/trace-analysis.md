# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.68-lumine2", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_60_seed67_dynamic_prompt_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.05371265471617584, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.05371265471617584, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.67-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 7461, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 128, "inference_events": {"count": 128, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.250213838997297, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010787481995066628, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2620480259938631, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1632652300031623, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007580978999612853, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1711783920036396, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.14992470300057903, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005147257994394749, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15529162299935706, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.15123482400667854, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005341683005099185, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.156839271003264, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.47159693800495006, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005759919004049152, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.47768228700442705, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|thought_start|>At the title screen, I read the game's background and controls. I need to move the mouse and click the “Play” button to start the game. Next, I will move the mouse and click “Play” to enter the game.<|thought_end|><|action_start|>25 -50 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 128, "tokens": null}, "bytes_written": 4165627, "dropped": 0, "dropped_essential": 0, "events": 2471, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0010888749966397882, "instrumentation_overhead_s": 0.12003130067023449, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 146, "saturation": 0, "serialization_s": 0.04096621021744795, "total_instrumentation_overhead_s": 0.12003130067023449, "trace_bytes": 4165627, "trace_writer": {"bytes_written": 4165627, "dropped": 0, "dropped_essential": 0, "events": 2471, "flush_complete": true, "flush_duration_s": 0.0010888749966397882, "instrumentation_overhead_s": 0.12003130067023449, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 146, "saturation": 0, "serialization_s": 0.04096621021744795, "total_instrumentation_overhead_s": 0.12003130067023449, "trace_bytes": 4165627, "write_errors": 0, "writer_busy_s": 0.0899762049812125, "writer_terminated": true, "written": 2471}, "write_errors": 0, "writer_busy_s": 0.0899762049812125, "writer_terminated": true, "written": 2471}, {"agent_metrics": {"inference_attempts": 137, "inference_events": {"count": 137, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.254057981990627, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.017419417010387406, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.27302984400012065, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16386965999845415, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010775689006550238, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17497879501024727, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15534044099331368, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008458837008220144, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16403710401209537, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.1664328439946985, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008429292007349432, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17509084500488825, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16510549100348726, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009757327003171667, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17536942899459973, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 137, "tokens": null}, "bytes_written": 1828826, "dropped": 0, "dropped_essential": 0, "events": 1434, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0005447830044431612, "instrumentation_overhead_s": 0.06632271950365975, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 126, "saturation": 0, "serialization_s": 0.025517239366308786, "total_instrumentation_overhead_s": 0.06632271950365975, "trace_bytes": 1828826, "trace_writer": {"bytes_written": 1828826, "dropped": 0, "dropped_essential": 0, "events": 1434, "flush_complete": true, "flush_duration_s": 0.0005447830044431612, "instrumentation_overhead_s": 0.06632271950365975, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 126, "saturation": 0, "serialization_s": 0.025517239366308786, "total_instrumentation_overhead_s": 0.06632271950365975, "trace_bytes": 1828826, "write_errors": 0, "writer_busy_s": 0.06540780726936646, "writer_terminated": true, "written": 1434}, "write_errors": 0, "writer_busy_s": 0.06540780726936646, "writer_terminated": true, "written": 1434}, {"agent_metrics": {"inference_attempts": 113, "inference_events": {"count": 113, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2591188990045339, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014532995992340147, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.27438592301041353, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1770750779978698, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010134393989574164, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18747770600020885, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.16489891801029444, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00992799700179603, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1751318869937677, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.17877559100452345, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009670943996752612, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18868818899500184, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16222369400202297, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.012048599004629068, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17460947600193322, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 113, "tokens": null}, "bytes_written": 1642250, "dropped": 0, "dropped_essential": 0, "events": 1341, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0007347909995587543, "instrumentation_overhead_s": 0.05943441015551798, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 110, "saturation": 0, "serialization_s": 0.0252171737520257, "total_instrumentation_overhead_s": 0.05943441015551798, "trace_bytes": 1642250, "trace_writer": {"bytes_written": 1642250, "dropped": 0, "dropped_essential": 0, "events": 1341, "flush_complete": true, "flush_duration_s": 0.0007347909995587543, "instrumentation_overhead_s": 0.05943441015551798, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 110, "saturation": 0, "serialization_s": 0.0252171737520257, "total_instrumentation_overhead_s": 0.05943441015551798, "trace_bytes": 1642250, "write_errors": 0, "writer_busy_s": 0.062378694012295455, "writer_terminated": true, "written": 1341}, "write_errors": 0, "writer_busy_s": 0.062378694012295455, "writer_terminated": true, "written": 1341}, {"agent_metrics": {"inference_attempts": 233, "inference_events": {"count": 233, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.19378583900106605, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.178701005410403e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.19438417299534194, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.10912095499224961, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.8152993763796985e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10941443601041101, "observation_id": "gga-1:off_line:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.10924568999325857, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.5336994440294802e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.1094637289934326, "observation_id": "gga-1:off_line:20", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.0983771969913505, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.143999154213816e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09865484900365118, "observation_id": "gga-1:off_line:24", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.09945884899934754, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.2102001821622252e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.0997606549935881, "observation_id": "gga-1:off_line:28", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 233, "tokens": null}, "bytes_written": 2340342, "dropped": 0, "dropped_essential": 0, "events": 2047, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0010794069967232645, "instrumentation_overhead_s": 0.0752518231747672, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 155, "saturation": 0, "serialization_s": 0.03465105494251475, "total_instrumentation_overhead_s": 0.0752518231747672, "trace_bytes": 2340342, "trace_writer": {"bytes_written": 2340342, "dropped": 0, "dropped_essential": 0, "events": 2047, "flush_complete": true, "flush_duration_s": 0.0010794069967232645, "instrumentation_overhead_s": 0.0752518231747672, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 155, "saturation": 0, "serialization_s": 0.03465105494251475, "total_instrumentation_overhead_s": 0.0752518231747672, "trace_bytes": 2340342, "write_errors": 0, "writer_busy_s": 0.09885399906488601, "writer_terminated": true, "written": 2047}, "write_errors": 0, "writer_busy_s": 0.09885399906488601, "writer_terminated": true, "written": 2047}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 784, "mean_s": 0.056959, "p95_s": 0.0705, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 549, "mean_s": 0.19263101133147045, "p95_s": 0.4656233770074323, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 784, "mean_s": 0.183565, "p95_s": 0.2695, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 148, "trace_errors": 148}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ec9e9e7e2a1747cca48dbfe2e79a107d` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `36f368f88d404897afbf38bb337987ab` at `2.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `74e6427587484476a9c9f1a31f6c718e` at `3.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c15a70195d9e45a89160abb5ce0925d2` at `6.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c5ad070f9e0a4659898215386814dc73` at `9.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f3cd362b4caf4a39aeb66185aa472ac3` at `11.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d87e489cb11a4d0cb45b8f5719e1212d` at `11.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `da0084af85f14379a66ce657c312930d` at `15.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5bb64d8779d24ed0b7c9e375704423d0` at `16.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9c370789a2c049878ea6eee93cc64c13` at `18.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ccdf3cadc935494b822822bf23fdca86` at `19.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3ff87378292643f1a2ac63f6dd8377dd` at `21.8s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 611, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 611, "valid_empty_actions": 326}`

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
Value: `{"count": 2, "samples": [{"duration_s": 12.0, "end_s": 12.8, "first_observation_id": "gga-1:blarglike:16", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:252", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.8}, {"duration_s": 8.4, "end_s": 21.6, "first_observation_id": "gga-1:blarglike:264", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:424", "lifecycle_owned": false, "preceding_execution_id": "813fef3fa32948a98f46259392abe556", "start_s": 13.2}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fd902dbfe7d6498aa23e8ef9d3d4da67` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d578e96782ab437b87b1e95b5302c9bd` at `13.2s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 115, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 124, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 98, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 212, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 23, "completed_programs": 2, "completed_without_physical_dispatch": 2, "cpu_opportunities": 115, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 61, "effective_actions": 28, "physical_inputs": 1314, "selected_action_decisions": 115, "selected_decisions": 115}, "blarglike": {"completed_actions": 5, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 124, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 25, "effective_actions": 5, "physical_inputs": 291, "selected_action_decisions": 124, "selected_decisions": 124}, "cavebots": {"completed_actions": 6, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 98, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 19, "effective_actions": 6, "physical_inputs": 262, "selected_action_decisions": 98, "selected_decisions": 98}, "off_line": {"completed_actions": 2, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 212, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 36, "effective_actions": 2, "physical_inputs": 136, "selected_action_decisions": 212, "selected_decisions": 212}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 2, "interrupted": 10, "started": 546}, "terminal_executions": 2}`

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
Value: `{"episodes": {"lumine2_four_games_60_seed67_dynamic_prompt_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_dynamic_prompt_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_dynamic_prompt_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_dynamic_prompt_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 549 | 121.793 | 0.19263101133147045 / 0.4656233770074323 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 141}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 115 | 0.24432846952125978 / 0.46193886100081727 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 61 | 0 / 0 | 64 | 3 | 0.0 | 0 |
| 30.0–60.0 | 54 | 0 / 0 | 1250 | 20 | 0.0 | 0 |
| 60.0–67.3130484209978 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d1407f32ca764227b267be2db0f80d15` |
| 1.8 | 0 | 0 | 0.0 | 0 | `e417db10716443d3830fa0b2c756e533` |
| 3.6 | 0 | 0 | 0.0 | 0 | `8882f3e67af344d789e56799469762b3` |
| 5.4 | 0 | 0 | 0.0 | 0 | `35ad6e5434c6456fad6995aecbd1ca2b` |
| 7.2 | 0 | 0 | 0.0 | 0 | `a6761b4673ec44fcb8c4113418bcebc2` |
| 9.2 | 0 | 0 | 0.0 | 0 | `d1d720890b64410c814b8e5adab29741` |
| 11.0 | 0 | 0 | 0.0 | 0 | `1d17b422aa07489d8057be8f1fa7e272` |
| 12.6 | 0 | 0 | 0.0 | 0 | `a60885fd1df043be95f9a9a1bcf4c27f` |
| 14.6 | 0 | 0 | 0.0 | 0 | `52ac349756c54d5198fac3c1275805bb` |
| 16.4 | 0 | 0 | 0.0 | 0 | `5d6fd1aa62704759b5448490426d1aed` |
| 18.2 | 0 | 0 | 0.0 | 0 | `807a02f3af5544c2b2dbc5670a2461ae` |
| 20.0 | 0 | 0 | 0.0 | 0 | `193f3f65fb524288a930299cc83cfd65` |
| 21.8 | 0 | 0 | 0.0 | 0 | `228a22a8be294f0ebb158fd64b2740f4` |
| 23.4 | 0 | 0 | 0.0 | 0 | `f7525a2932584cba929ac381f3c884f4` |
| 25.4 | 0 | 0 | 0.0 | 0 | `3cf5e77986e940419e33e571744ba888` |
| 27.4 | 0 | 0 | 0.0 | 0 | `c3b446dbd63d409ba807ae4a77571648` |
| 29.2 | 0 | 0 | 0.0 | 0 | `cfd0aa63921b42ce91d512c4ed5b442a` |
| 31.2 | 0 | 0 | 0.0 | 0 | `c06e2d9d7ef14411861cf74c55956191` |
| 32.8 | 0 | 0 | 0.0 | 0 | `f631bd2b85614352805b2432f57ec3ae` |
| 34.2 | 0 | 0 | 0.0 | 0 | `12bc31ebc38d4c5fbb0c68dab0251db5` |
| 36.0 | 0 | 0 | 0.0 | 0 | `e074264a57874ba5bf31f2b0703c603e` |
| 37.4 | 0 | 0 | 0.0 | 0 | `642c826d7480417d834973cf42f71ed7` |
| 39.0 | 0 | 0 | 0.0 | 0 | `05765a5f548341a69538bc6c2b876b4c` |
| 40.4 | 0 | 0 | 0.0 | 0 | `9d38a28364814631ba8cd0a508d05c11` |
| 42.2 | 0 | 0 | 0.0 | 0 | `11261cf0edea4116900728d7dfd64263` |
| 44.2 | 0 | 0 | 0.0 | 0 | `13e0a2edb0cf4a639ed278288045917f` |
| 46.0 | 0 | 0 | 0.0 | 0 | `c3a8178debe0431f9c61acd0559e6874` |
| 48.0 | 0 | 0 | 0.0 | 0 | `8e251e1cef224247879f1c4145f08fca` |
| 49.8 | 0 | 0 | 0.0 | 0 | `f181464d64bf40eba7b609b20c79828b` |
| 51.4 | 0 | 0 | 0.0 | 0 | `e073c1e9663244f3bc9fbe1be3ba12ed` |
| 53.0 | 0 | 0 | 0.0 | 0 | `db5f784c7af94973b1f70aa1a7a7113d` |
| 54.8 | 0 | 0 | 0.0 | 0 | `c7ebeba18ae94d33991b15ac5ad7730a` |
| 56.2 | 0 | 0 | 0.0 | 0 | `d091b659f2214ad38181aa12bbb3035c` |
| 58.0 | 0 | 0 | 0.0 | 0 | `50f15759856d4b5db9b8e736a8c1fa34` |
| 59.6 | 0 | 0 | 0.0 | 0 | `90f5d40c5f554423b2ddbeb519b32238` |
| 60.0 | 0 | 0 | 0.0 | 0 | `da0c76e7d1b64a51a9b7cd9cbf55285a` |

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
| CPU | 124 | 0.1987005589997411 / 0.4998219830013113 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 66 | 0 / 0 | 39 | 0 | 0.0 | 0 |
| 30.0–60.0 | 58 | 0 / 0 | 252 | 5 | 0.0 | 0 |
| 60.0–77.10772733201156 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `88823747f85f46b7b2ef9d2b89966da4` |
| 1.8 | 0 | 0 | 0.0 | 0 | `7d8eda967ce14f92b3814df9bdda55f0` |
| 3.8 | 0 | 0 | 0.0 | 0 | `a56e4e1d0d114e9388315eb39d811bb8` |
| 5.8 | 0 | 0 | 0.0 | 0 | `79a7d42728454f448fb39899f22d6be3` |
| 7.8 | 0 | 0 | 0.0 | 0 | `09a2ae8eefc44532a9ffe5c03977124a` |
| 9.8 | 0 | 0 | 0.0 | 0 | `22886968ddc14528b8dd0348aa676d23` |
| 11.8 | 0 | 0 | 0.0 | 0 | `5b5f181ce7b34efd98f88a930d9abed3` |
| 13.6 | 0 | 0 | 0.0 | 0 | `f91771805fb6496e924b1cc6f2f394af` |
| 15.6 | 0 | 0 | 0.0 | 0 | `1044d3c6506d491da9dde676bf2ac462` |
| 17.4 | 0 | 0 | 0.0 | 0 | `2fa0bc7de94545c6b8b11437d92f482e` |
| 19.4 | 0 | 0 | 0.0 | 0 | `c04fbe7bd3474e20a5b3d83df0474883` |
| 21.2 | 0 | 0 | 0.0 | 0 | `a94cb81b8c9342f6b90b26c9b6b583b5` |
| 23.2 | 0 | 0 | 0.0 | 0 | `3242270c51064b44ac5a60c0aced0d02` |
| 25.2 | 0 | 0 | 0.0 | 0 | `d0ab135c008743b79075e8de72d328de` |
| 27.0 | 0 | 0 | 0.0 | 0 | `0ebb4a13502a4b2a9cfb2c06c819965e` |
| 29.0 | 0 | 0 | 0.0 | 0 | `e1ac53b68bd940a0beb1d63fdd3d1df3` |
| 31.0 | 0 | 0 | 0.0 | 0 | `985f88c54e3340989ee68e2f25414f48` |
| 33.0 | 0 | 0 | 0.0 | 0 | `55a781363f0548298350d22e1e0f4666` |
| 34.6 | 0 | 0 | 0.0 | 0 | `4199feb71a264dbd8b7021b4a51ef56e` |
| 36.4 | 0 | 0 | 0.0 | 0 | `f08763e7322f4a07985fb65c5021e418` |
| 38.4 | 0 | 0 | 0.0 | 0 | `310f04bf5524407696335ea5af8253fb` |
| 40.0 | 0 | 0 | 0.0 | 0 | `fced7e0e503e4f1e934539198aba4b4b` |
| 42.0 | 0 | 0 | 0.0 | 0 | `93f10ac72a72467092d955405622c469` |
| 43.8 | 0 | 0 | 0.0 | 0 | `a02a76c1e61046a0b771630939df0a8d` |
| 45.6 | 0 | 0 | 0.0 | 0 | `6d12061cb7ce4b338d8dd11299bc468d` |
| 47.6 | 0 | 0 | 0.0 | 0 | `2eabfe930f3f4a169f069a2611542a56` |
| 49.0 | 0 | 0 | 0.0 | 0 | `219b79eba8564f87940455c5450c45ef` |
| 50.6 | 0 | 0 | 0.0 | 0 | `0f69f1cb0fb542bd8e311349bfd4f12d` |
| 52.6 | 0 | 0 | 0.0 | 0 | `8a0bd1bba5b34d1399c654c95e8eca1e` |
| 54.2 | 0 | 0 | 0.0 | 0 | `f86d18d4d41a4ab5abcd8aa551fd295c` |
| 56.2 | 0 | 0 | 0.0 | 0 | `3d853e0dccee4965a3894d7ad12c5455` |
| 57.8 | 0 | 0 | 0.0 | 0 | `284acec7a51943b281be1a93a2091f24` |
| 59.4 | 0 | 0 | 0.0 | 0 | `7121a9ad753348059f36809a37597421` |
| 60.0 | 0 | 0 | 0.0 | 0 | `e0fa8f7bfa3e434fa815194c8511aa6b` |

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
| CPU | 98 | 0.2905429604290141 / 0.47212667200074065 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 48 | 0 / 0 | 16 | 1 | 29.0 | 0 |
| 30.0–60.0 | 50 | 0 / 0 | 246 | 5 | 30.0 | 0 |
| 60.0–65.87575140799163 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `8bda54e0eebf4917b200464e6f9951a6` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `bd2cb7d526414a259c391c53f31811f9` |
| 3.8 | 4 | 4 | 0.006666666666666667 | 2 | `f2a7c8bf79c94c7d806bdc35ac55479e` |
| 5.4 | 5 | 5 | 0.008333333333333333 | 1 | `eefd8afdbbc74ee8b55156c49e284ae1` |
| 6.8 | 7 | 7 | 0.011666666666666667 | 2 | `28003e5d5c95405ba28e0ee2ecebe8fa` |
| 8.8 | 8 | 8 | 0.013333333333333334 | 1 | `06c9bbcbca3f4942b3ce730261434e71` |
| 10.4 | 10 | 10 | 0.016666666666666666 | 2 | `1ea035a31a2f494d835f4138f2af2053` |
| 12.0 | 12 | 12 | 0.02 | 2 | `9a2ba5e44420405195f60004befc7724` |
| 13.6 | 13 | 13 | 0.021666666666666667 | 1 | `17ea38d8b9174413a81821108d66b73d` |
| 15.4 | 15 | 15 | 0.025 | 2 | `6ed604b9ef954f90bd59fb27210a17d8` |
| 17.2 | 17 | 17 | 0.028333333333333332 | 2 | `d79114ae54824c79836517c8e8495296` |
| 18.6 | 18 | 18 | 0.03 | 1 | `fa53b8cbe15042b9ad0a6956f99ab636` |
| 20.2 | 20 | 20 | 0.03333333333333333 | 2 | `b71c55bf5200487382c52acd24eaaf25` |
| 21.6 | 21 | 21 | 0.035 | 1 | `0280c080458d4d4e9486ed10b93c7cf2` |
| 23.2 | 23 | 23 | 0.03833333333333333 | 2 | `bdccfd9ea4e04b3c9a02266091f1fb00` |
| 24.6 | 24 | 24 | 0.04 | 1 | `ab4d24c1aa564d82a07b5ab0461330df` |
| 26.4 | 26 | 26 | 0.043333333333333335 | 2 | `2db37a4e56f54a6aba189deb0c14026e` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 2 | `0081793e68364ece88c1e253b9884ac2` |
| 29.6 | 29 | 29 | 0.04833333333333333 | 1 | `c4bc2e06186143b5b50b63b0ee8f973c` |
| 31.4 | 31 | 31 | 0.051666666666666666 | 2 | `3cb0fed6ebf448239d031d8c894701c3` |
| 33.0 | 33 | 33 | 0.055 | 2 | `d5f5d7dab5914cd182dcc4824b13f8c5` |
| 34.6 | 34 | 34 | 0.056666666666666664 | 1 | `f43261f8f80a49b8b15546bea31896ae` |
| 36.0 | 36 | 36 | 0.06 | 2 | `83431e7bcb4d4e79bb794a70086ece0f` |
| 37.6 | 37 | 37 | 0.06166666666666667 | 1 | `909d8888b945472a852db5306851c429` |
| 39.2 | 39 | 39 | 0.065 | 2 | `5aed2621aebc4b0f80b320c62849b692` |
| 41.0 | 41 | 41 | 0.06833333333333333 | 2 | `d7050304c2e946b89d6ce67b35c49c00` |
| 42.6 | 42 | 42 | 0.07 | 1 | `dd384595d688458a939ac98fb0af74d7` |
| 44.0 | 44 | 44 | 0.07333333333333333 | 2 | `a7ea023c487b420395fff97d89d88b73` |
| 45.6 | 45 | 45 | 0.075 | 1 | `a2f072ea741a401aa5bd1dc13f01a1dd` |
| 47.2 | 47 | 47 | 0.07833333333333334 | 2 | `1d4fc190cb8a4e3b9c438f0d120e0a22` |
| 48.6 | 48 | 48 | 0.08 | 1 | `1c19a65b6204432faf71535b691aa87c` |
| 50.2 | 50 | 50 | 0.08333333333333333 | 2 | `b16395f331ba458d8907531d6fee5977` |
| 52.0 | 52 | 52 | 0.08666666666666667 | 2 | `b35cb4a2d95a41c9838a1ac39f8876a6` |
| 53.6 | 53 | 53 | 0.08833333333333333 | 1 | `e188dc10bc7540f993fffd8693eed2f3` |
| 55.2 | 55 | 55 | 0.09166666666666666 | 2 | `1c7193679e464f099dc7813a8288a703` |
| 56.8 | 56 | 56 | 0.09333333333333334 | 1 | `a527739f1a3b448eab5b398d36786618` |
| 58.6 | 58 | 58 | 0.09666666666666666 | 2 | `4d7d06e604134146bab59b257485ac57` |
| 59.6 | 59 | 59 | 0.09833333333333333 | 1 | `cea56fb993564b4ebdab94683732171d` |
| 60.0 | 59 | 59 | 0.09833333333333333 | 0 | `073d5e0f3b4a481f8ab76c379ef498bc` |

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
| CPU | 212 | 0.1157762820189676 / 0.13385855499655008 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 98 | 0 / 0 | 51 | 1 | 45.0 | 0 |
| 30.0–60.0 | 114 | 0 / 0 | 85 | 1 | -22.0 | 0 |
| 60.0–60.16303997600335 | 0 | 0 / 0 | 0 | 0 | 5.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a4d39e44896c4422950d0cfef2d22d2f` |
| 1.4 | 0 | 0 | 0.0 | 0 | `b0612ea5a149459da47e04af3843d85d` |
| 2.6 | 0 | 0 | 0.0 | 0 | `bbe3b3d13bc34b92b2b0c1b582404070` |
| 3.6 | 0 | 0 | 0.0 | 0 | `06420ff25b11438db6e2d200dbf7fa8b` |
| 4.8 | 0 | 0 | 0.0 | 0 | `fdb93ac3261a4f01aaac04ef9e3ce214` |
| 6.6 | 8 | 8 | 0.010243277848911651 | 8 | `4ea28cb62e6d44fca0c800c21e658b20` |
| 7.6 | 15 | 15 | 0.019206145966709345 | 7 | `513c258f5dfa45b2a7e333693ccdfe6e` |
| 8.8 | 21 | 21 | 0.026888604353393086 | 6 | `d2e60cfaaf2e403881d773f168ff3f62` |
| 9.8 | 27 | 27 | 0.034571062740076826 | 6 | `b9f54d0131e24a2491e5fe6ef7fd65cf` |
| 11.0 | 34 | 34 | 0.04353393085787452 | 7 | `34239bbcf5044e0b84ea7e0bc3442e8c` |
| 12.0 | 40 | 40 | 0.05121638924455826 | 6 | `0ad5cb11441844d3ab4ee6aa42a2e107` |
| 13.2 | 41 | 41 | 0.052496798975672214 | 1 | `3e807ed0f9ba447098f14c14ee4d3a6e` |
| 14.2 | 4 | 41 | 0.052496798975672214 | -37 | `9b86c9a5c8454fa1b2132c1794c8e545` |
| 15.4 | 11 | 41 | 0.052496798975672214 | 7 | `467f7a2fba8e47a0a3902f0fc2961cac` |
| 16.8 | 20 | 41 | 0.052496798975672214 | 9 | `8f20fefa22f64df1a80e17acd6e3c766` |
| 17.8 | 26 | 41 | 0.052496798975672214 | 6 | `150cb6f9797148ec9682e32fac0a74db` |
| 19.0 | 33 | 41 | 0.052496798975672214 | 7 | `9d343c7888e74182811a8c742d9f0f71` |
| 20.0 | 39 | 41 | 0.052496798975672214 | 6 | `502f03bc3bf64e26acb89735ea49463b` |
| 21.2 | 46 | 46 | 0.058898847631242 | 7 | `a27be9acbb454239b219c8ef219129e5` |
| 22.4 | 4 | 46 | 0.058898847631242 | -42 | `4874d3de6ead4aee9b0852c967749462` |
| 23.6 | 11 | 46 | 0.058898847631242 | 7 | `c66ca9bd59a544fe9751bab557d5d2eb` |
| 24.6 | 17 | 46 | 0.058898847631242 | 6 | `93efc7f325904c73b23e1d83bda955a6` |
| 25.6 | 25 | 46 | 0.058898847631242 | 8 | `7c6bdbe5ef524a58bfca623450033d0a` |
| 27.0 | 32 | 46 | 0.058898847631242 | 7 | `cc74312285ed4b5c9e95d123493ddcb6` |
| 28.0 | 38 | 46 | 0.058898847631242 | 6 | `94b7b8bbd5a44c0e93e75d1e396a231b` |
| 29.0 | 45 | 46 | 0.058898847631242 | 7 | `6ffaa954461849499befb8ecb77fc8da` |
| 30.2 | 45 | 46 | 0.058898847631242 | 0 | `a200fad8c11844199185b6a81458578d` |
| 31.4 | 3 | 46 | 0.058898847631242 | -42 | `8c3a9d3237b1403b81f6782dce33fc2b` |
| 32.6 | 10 | 46 | 0.058898847631242 | 7 | `25aaaf4f81cf4c4facf5bd9aaafb9dee` |
| 33.6 | 16 | 46 | 0.058898847631242 | 6 | `39db0d2e825149f7bd897bb2e021ea1b` |
| 34.8 | 23 | 46 | 0.058898847631242 | 7 | `ad16e1a504fe4252a4ebf52d356383b2` |
| 35.8 | 29 | 46 | 0.058898847631242 | 6 | `f9faffb2a7524f568a6706418985044d` |
| 37.0 | 37 | 46 | 0.058898847631242 | 8 | `6eabe73775db47f3b7d55a25700a6946` |
| 38.0 | 43 | 46 | 0.058898847631242 | 6 | `c16a0de07acb4df2b6b80393bef5b68f` |
| 39.2 | 46 | 46 | 0.058898847631242 | 3 | `4bb97335a8404d63bb343427df139aed` |
| 40.2 | 4 | 46 | 0.058898847631242 | -42 | `5cca8114a3724998a33870a80c0cd0af` |
| 41.4 | 11 | 46 | 0.058898847631242 | 7 | `2fdedef629dc4c638c131774232a2360` |
| 42.4 | 17 | 46 | 0.058898847631242 | 6 | `47d9abad51ef4f04a0e513a25cb4686d` |
| 43.6 | 25 | 46 | 0.058898847631242 | 8 | `aadde5fc7bd948b5b2131d3199f9d917` |
| 44.6 | 31 | 46 | 0.058898847631242 | 6 | `05996bdf56b74d019dd344d1be346bc6` |
| 45.8 | 38 | 46 | 0.058898847631242 | 7 | `78813069291a4e70ae5bff5a4205465b` |
| 46.8 | 44 | 46 | 0.058898847631242 | 6 | `91b5368f977a4bcd82a3c9b61e0566f6` |
| 48.0 | 51 | 51 | 0.06530089628681178 | 7 | `450d323926424c048157bf66acf0e2c0` |
| 49.0 | 57 | 57 | 0.07298335467349552 | 6 | `4fbd0f12995f4c59b3f7a5363cc88d8b` |
| 50.0 | 64 | 64 | 0.08194622279129321 | 7 | `1351a351486c4aed82fe0590b59c9d15` |
| 51.2 | 70 | 70 | 0.08962868117797695 | 6 | `d7725a6464234015baf1a3ec3746a798` |
| 52.2 | 76 | 76 | 0.0973111395646607 | 6 | `04cda49946e64f24a21228d7bc0442f3` |
| 53.4 | 83 | 83 | 0.10627400768245839 | 7 | `dbcb0bfc2b6c4fcf873a148139ed8bf5` |
| 54.4 | 89 | 89 | 0.11395646606914213 | 6 | `d35fac4fcff943668b27c896bdf39b74` |
| 55.8 | 91 | 91 | 0.11651728553137004 | 2 | `55f9c5f12738403d8fc4bf0d9e3f57f5` |
| 56.8 | 5 | 91 | 0.11651728553137004 | -86 | `0122a3992cb74d208735829fa0d4fdcc` |
| 57.8 | 12 | 91 | 0.11651728553137004 | 7 | `f3e9befdb214478890237644124632f2` |
| 59.0 | 18 | 91 | 0.11651728553137004 | 6 | `e8ead9d1b0774b5ba3ce899d3df1de62` |
| 60.0 | 23 | 91 | 0.11651728553137004 | 5 | `89cf6b2b16cc4a2297d63e82a7a81a8e` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 106 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 35 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 77 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 53 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=106.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=35.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=77.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=53.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_60_seed67_dynamic_prompt_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 1.8s; refs: 1969854df3ce4b7aa15202f5888988df, c577f978eebb42169e17df0811a2c303, 2d79077f3a004d45bc25ecad33cceb03, +1 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f321d0c9e0784176865936e2db84de4e
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: 427865be63ef450ab924211a97787961
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66a0d8ea38d3447f820f263db3be56fc
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef996bfb996648d0b419ff6f17837dd9
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aa51fba1342437d8b7336776f65150b
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 5.4s; refs: 008557a66bb44e4ab0c66b61fe063554, a4d74f11a3474dc0a7d71754b9857748, a80a4855044a42378572151635328268
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 769, "y": 524}, {"buttons": ["left"], "d; visual=unclear; refs: 0166b0c35caa4db6a0fe61b1eb49bf8f
- **6.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [769, 524], "release_at_end": false, "star; refs: e7b108ddf59e403187a920e9393c1b29
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bb83f19c4164b2183e7262951b8d029
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3484bcf28ee14fa19ebf64ea819286c1
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02e68f12c81148a3b6d86f29e073ddfb
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a6fb777b01a4a1a9e68033de17b712b
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13e50c9ece7f4dd998fc19944e5e23d6
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: c97f6de52d064f76a15099d94386ee60
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: b087a8c3acf64870af639ed992b62cd3
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 515}, {"buttons": ["left"], "duratio; visual=unclear; refs: bc305e432bc345b0bb16318113d09037
- **10.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [811, 511], "release_at_end": false, "star; refs: ca6bc1dda66a4051976d5cac2c563047
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aa02c001cca47129005bc7f20340c97
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: a28af3dce99c4ed4939d686d86e9383e
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 363, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: 715f74d8ca954919bdef67ca3a42fdfc
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48778971e1594bfcb2c80ee3d04bd22d
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 299, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3868b2c56fd1464a96d9626f4482282b
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 289, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21c0f596fe4f4b078c21e0e19fb022db
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 268, "y": 400}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4459c39b162425997e238a14bdcbb56
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 271, "y": 400}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bb8e86dc81c412b8883d19fcbf2a654
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c2ce9fe4c79439585a8a06578932c78
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 342, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ff2f5693a714e2689bb12969b9fa780
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 395, "y": 289}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09dccb67aa5d4ded9dc733b33be86959
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 654, "y": 114}, {"buttons": ["left"], "d; visual=unclear; refs: 8b755a6bd6514562b41024f271281ce4
- **16.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [654, 114], "release_at_end": false, "star; refs: 8b1cd4731b4040d8b98f979a644a8259
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 114}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f0f3e1a22ec4a169fee70ccc7b559cb
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0b909cd77cc64cb7b8a7f3c4201fd9a0
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 71}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ce316c1beefb425dab5ba83cf70aafb2
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 79}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6623a605fbf94f28a5bee648741df038
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 720, "y": 118}, {"buttons": ["right"], ; visual=unclear; refs: 633f04aa57a64bc3a7cb3c594d18daff
- **19.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [720, 118], "release_at_end": false, "sta; refs: 05e23e1700c7491ba8a7f1dea204dc2c
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 119}, {"buttons": [], "duration_ms":; visual=unclear; refs: b34e8dbd99d747a8936df2ff91af40f4
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 147}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd11bcc4720a4bd3be0eeb5d66916598
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 173}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1630d6d656349a89f27173e69a4752d
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 212}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcaf7854c5984f258c022866918b8829
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 150}, {"buttons": [], "duration_ms":; visual=unclear; refs: 049e97d7d3b34843ac84efe071a97a35
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 132}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8f34e1a4ab1495191d617e38b2b1dfd
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 132}, {"buttons": ["left"], "duratio; visual=unclear; refs: b7bc45d4b3df48e0bcfdb3e2631412ae
- **22.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [698, 132], "release_at_end": false, "star; refs: 38ab5fef19f24463a90950da31a9e828
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 132}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18424d00ee4c420e8b9d16a859286fba
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:464; action={"params": {"dy": -4, "x": 703, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 7a73826ee2704b798a513ac3b42759f1
- **23.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [703, 127], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 637326414a0d497c9b771603fc87cf6d
- **23.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0cca2749412342f0b4a021c0eda1fe9a
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 23.8s; refs: 999a119bb6724764993b960c5364ec16, 2daedae5494c4c21be5a9fd9d0312125
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9a310bbdc7c843d7817597fd1c37f19a
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"dy": 2, "x": 703, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 5b8ab746ce3749fb9a1d867e1215aa73
- **24.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [703, 127], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 88458896ae934cd3a4ef9f7e25a837ae
- **24.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 01dd60944fe4465890b31c97d5a1f845
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"dy": 3, "x": 703, "y": 127}, "tool": "scroll"}; visual=unclear; refs: e34ad84fa9c44a649f2003fe34772638
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10b90bd0b8fc4622838001a833e3a145
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4f41c89af2fb43ceae25efcd7f1bb587
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 133}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d08cd9aea9b4f73a5cbe9e6e40645b7
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 133}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 26.2s; refs: 433d5b13f291457ba801bc2cd5341f09, facdc609ea5f4ed1b337a8862311dbff
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 140}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4364beae8f814c62b7b8f3ed40d6028a
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 228}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b1b998b2d5e42f2b0842016f76edf33
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 132}, {"buttons": [], "duration_ms":; visual=unclear; refs: f643c86466e04649a752ebda1bbab54b
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 168}, {"buttons": [], "duration_ms":; visual=unclear; refs: cafe414c213a409cbe0db0addd8084bd
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 150}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38e98c7e840344499235aa2dbf9b6a1e
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 150}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 30.0s; refs: 1fb483569ac740a3aba0d51887d53cd9, 63e61ff819ed47bb9b71ef080f28a7d7, 00413f947754423e8f86be3ad4290eab
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 151}, {"buttons": [], "duration_ms":; visual=unclear; refs: 855f081a95f745c0b43218d4ee369c99
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 109}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31681cdd440042338106b2292fd964a2
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 797, "y": 7}, {"buttons": [], "duration_ms"; visual=unclear; refs: 56ed0750a9104a45a411a1e179f985c5
- **32.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [843, 37], "release_at_end": false, "start_fr; refs: f5b60b9bd7f042279d4648c192fe084a
- **32.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cf0e143521fe41228a0a6bd2e34afe4b
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 797, "y": 7}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8b8b6da3009149a4b061b790e9df654d
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5552ee2cb637405197dfd0f00e35b425
- **33.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b935373f141340868451fdd464c40cfd
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d"], "x": 779, "y": 15}, {"buttons": [], "durati; visual=unclear; refs: 68a7630ed4df4f6ab152ac9073257a39
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5956335e01394dd38fb8cc4d5e070623
- **34.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 61ccfdc11ddb4996b7e674e5412e1613
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 15}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c0b125dc66494c9aa92aacca30c29018
- **34.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0890381d8f794dd8ac672ee3c74b4e8d
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 16}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 93953b5dab21435682b446a7147a28e2
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 16}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8926b0d5ba7948a7a6b18fc76e0e44a6
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 795, "y": 16}, {"buttons": ["left"], "du; visual=unclear; refs: 78037e3a8e7045caa13606a296fb981e
- **36.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [847, 16], "release_at_end": false, "start; refs: 14673f6ce1904fa29a86f93d70c0f758
- **36.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 05c5fd66694943f58996fd74e7d9dafb
- **36.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:732; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 789, "y": 16}, {"buttons": ["left"], ; visual=unclear; refs: 5aff239ab1ac47c89c40d43c7f2d95c4
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fcd83db627504b02bbbe0673267a8589
- **37.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bcbe12e603014b1bbd3945fe914ed20d
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:744; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 777, "y": 16}, {"buttons": ["left"], ; visual=unclear; refs: d7f4e255f67c4d89b85a13c048e68c54
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf2783840acd48efbcefbb350b469b09
- **37.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d5a77b9574354be0bc037f2b5dedd684
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 788, "y": 12}, {"buttons": ["left"], ; visual=unclear; refs: 565119706bb5406c99315676578e1521
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d65f8fa6618d4d8aa9c802db1d10d443
- **38.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6fcc4f62009547f58e42dc58417555a9
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:768; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["s"], "x": 767, "y": 12}, {"buttons": ["left"], ; visual=unclear; refs: a2dab91e74854a249b3c9aac47bea06a
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83c874f8e7f74d60862715a24632a130
- **39.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b927afa700a3467ea4cd068e96e01003
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 749, "y": 19}, {"buttons": ["left"], ; visual=unclear; refs: d519349fe4424300b833b3e05f48a197
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 106f6ce43c0b411b9a9ebfada6d4659e
- **39.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14f6a61d23ef4fa3819d1669899978e3
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 777, "y": 12}, {"buttons": ["left"], "du; visual=unclear; refs: c01525c558a949ecb3567d7600a79500
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d803c076379f4617964979725c388bbd
- **40.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ed27eadeaf024710bfac5f3b7a09059e
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 830, "y": 12}, {"buttons": ["left"], "du; visual=unclear; refs: 4cbc7e4e1819412fa3758987d9de09a5
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d04c59cebcd94430aa3123e3a71db986
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 826, "y": 12}, {"buttons": ["left"], "du; visual=unclear; refs: 066c2484f094438e9615dcab53303515
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 12}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 26596fb4e0d744a9adbf0426c64e57d5
- **41.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [809, 12], "release_at_end": false, "start; refs: f6ca0f8f9c4a45f7b8de985bb1bfe7c1
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 809, "y": 12}, {"buttons": ["left"], "du; visual=unclear; refs: a32ed92575c14f838d899418f600b1a6
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 12}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2f730de489334e14a31386884cb6e1b7
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 12}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6c674ec9c2db4448b079bd6ade69a623
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:860; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 810, "y": 12}, {"buttons": ["right"], "; visual=unclear; refs: 30027ad45bdd4008baf518f94c72989b
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 19}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 967b5ccd50cb4c798460977da095e3cd
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 11}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e4f44686aa034b20a2c860d481b65aa7
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 12}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 97752dadbc9f464db2a3f8df7d7ccac5
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 50}, {"buttons": [], "duration_ms": ; visual=unclear; refs: bf32c4b1d3fe4945ba4bf119225b17b2
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 230}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a4632466f0945388b0507c981a61c36
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 216}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7fe3fef3eba4f52bc52b369e282546e
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 213}, {"buttons": [], "duration_ms":; visual=unclear; refs: d805518282a3449881f5987347ba6f9b
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 227}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36087a0595af47b5a5e41db89da7c04c
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 235}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c5d00d908c040099d58d2d0a977036e
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 231}, {"buttons": [], "duration_ms":; visual=unclear; refs: d288ed3155f3415eb7a062f96c3a07d6
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 227}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fee763d0cb84b748e7164ddbda2d3ee
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 226}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30b00571156f4057a1fd99c34887d7a8
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 223}, {"buttons": [], "duration_ms":; visual=unclear; refs: 347a8beec5ff4c6eb43eb6768290424b
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d", "w"], "x": 719, "y": 212}, {"buttons": [], "; visual=unclear; refs: c48228ffce7343a68177cea06baa14f7
- **50.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "d", "w"], "mouse_endpoint": [684, 212], "release_at_end": false; refs: 5cfaa61fe5fd4dcd91496b7d558450d6
- **50.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7c8ab1dbccb14553a5d842897ae2fed1
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d", "w"], "x": 718, "y": 212}, {"buttons": ["lef; visual=unclear; refs: 6a953e0f546a48e4b35238a1724a996d
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: daa37549b05c432b9b0d89022b021d2c
- **51.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bfb6f445fbb746008d06dbb1706a10ef
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1028; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": ["a", "d", "w"], "x": 714, "y": 211}, {"buttons"; visual=unclear; refs: 139d0bc07158483eb2f0cee0e4165e97
- **51.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82b5da2559e3473c8f4d7642705d21f2
- **52.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 07a69753518049878791d3c01cea9c6f
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "d", "w"], "x": 711, "y": 210}, {"buttons": [], "; visual=unclear; refs: c97c37bd0ada481ebdd043bd306e41c1
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fbe6f38e1694dcd92ea3d4402658cf5
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 207}, {"buttons": [], "duration_ms":; visual=unclear; refs: 763d399bb9fb4cbe8a6a84b8c2e7157e
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 207}, {"buttons": [], "duration_ms":; visual=unclear; refs: eeb570098867465b92b03d6b399e533e
- **53.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fec48ae2187b4652a2570f8d487206b2
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["`"], "x": 703, "y": 200}, {"buttons": [], "duration_m; visual=unclear; refs: 65671d92bb2448f0a240f235c68aba55
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35d9bafd7b0941a9a7009558f1634287
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 196}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5265286c00c84c05aaaa4087bd0b85cf
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 196}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a21ec8b88be47cf889d101621ba927b
- **55.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3d52d5de6f364edda04fe0ac1d42ae0a
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab", "capslock"], "x": 699, "y": 189}, {"buttons": [; visual=unclear; refs: 488cb2e783e54a86823241e0fbb21f04
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c60650f6ef841648ceee45940bd893c
- **56.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 59baaeb0d17546028332580c32292cde
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 699, "y": 189}, {"buttons": [], "duration; visual=unclear; refs: 20dae2856d784b988dda891bc670bbb4
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1fecfd7f0f944de8a5247873e45e65b
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 699, "y": 189}, {"buttons": [], "duration; visual=unclear; refs: 745e79a5caed46e6a281f9688cf8d389
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 699, "y": 188}, {"buttons": [], "duration; visual=unclear; refs: fab46df77f3b43bba767abe154d1fcea
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 696, "y": 189}, {"buttons": [], "duration; visual=unclear; refs: 0dd3812b67e144dd8449ea9899587222
- **57.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c46aa12daf804883a21ea7b53c9afefa
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab", "alt"], "x": 693, "y": 189}, {"buttons": [], "d; visual=unclear; refs: df8a1f949a9a4d8abc45b10914abc350
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e412f7d338e4de7a77db931bdee9ea9
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 693, "y": 189}, {"buttons": [], "duration; visual=unclear; refs: c35cbc7295854b1ead88d2a3c561cdb1
- **58.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bd7e16252d4d4854b71613421385c4b6
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["tab"], "x": 693, "y": 185}, {"buttons": [], "duration; visual=unclear; refs: bf7ce203e79e455b83073360da4e4058
- **59.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 037294f4e7e147a6b79a27aa4954ac47
- **59.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4ead4e214ce64ea1b1ef6ffafe9cec29
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space", "tab"], "x": 690, "y": 171}, {"buttons": [], ; visual=unclear; refs: 154c2bfd46684ea595dcca92b3016957
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2143b3e56dae4bc3850406b4e40b9e7d
- **67.31s | G4** Inputs released during interruption; refs: 2f40eb1964fe4e24af5952da77ccd34a

### blarglike — lumine2_four_games_60_seed67_dynamic_prompt_01_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 27 times through 11.8s; refs: fd902dbfe7d6498aa23e8ef9d3d4da67, ac86196e0e124e4a9f206a66e8a3353f, 5dd211ad9ab84529a8045463b3922057, +24 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 968501bc568645d293d268c2db2870f5
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c5cc41de65647d1b1b660fd08f3f578
- **12.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c714fa37ebe14ea497d0c191f3bedce3
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 20.2s; refs: b116c805acaa45c49ff25b6655b76acb, d578e96782ab437b87b1e95b5302c9bd, 2d6b8d43b9414cf0802c2826f628f69b, +15 trace refs
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 217d35f8274b4879910fde94ec9a2467
- **21.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 45b381d3e1fd42d2b56b4d6293d6210d
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: a649aa8503e64758934edd70be959c17
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 28.6s; refs: 2d35a8128d7b478eb9c24b1cc7ac3c0f, 87267e0efa724caa96141ab0dab57c88, 4ca67bba349b4b1d8d616257571d0943, +13 trace refs
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: c5cdb0e287cc4d2c8264f9cbed3a64b4
- **29.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 5fac42a2d7b84aab9f8debecde1e56bb
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 32.2s; refs: 1993af773bd6469ea165c65f402348dc, d580c2559fb540ce8607ec86ee04b547, 08357242a5c74767817f7f536701142c, +4 trace refs
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: c29e4df6e46b4762afc11097c541fe0a
- **33.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 9a868ec31ecf4649bc69001f2427ea03
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 394ff50d1b2d43fc99c9d713cd3514eb
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 36.8s; refs: 2512f3f504fd45de955c348941a44003, 9075c8e497e847e7b4a4e48c74af8fac, 03b12a2a399a4df09af98281cd5576be, +3 trace refs
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30c6518fb3e044cbaa31f72f8abac77d
- **37.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 0659314217864a5da30f95d03c06747c
- **37.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 56512693e9a647e09519830e1c94a6f6
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 38.4s; refs: 47911181bbd34e7e9eb5c7ce387eca54, e10e50822f8c47d5aae583364d14db86
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 393683a805144d16be12f1d705ddc774
- **40.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 40225d35fb5f455e8fbe914c5bf95610
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 42.8s; refs: cd7b8434c31f4afe93b032b8a8b0a8dc, 3d2fb8864936493eada878eb6ce67f22, 7bdc35d8ce1d4d4b948ab1d35cc6d210, +5 trace refs
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 002eeb2c6af447b1ab44803f43728347
- **44.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5bd2d0870e7341058b168cc6d908adac
- **44.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e2c442e46bfa499cb3d796000a559011
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 2c851e1c7b39452699271bd504260927
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f17c801ffbd41f682a18c5c5f35ae34
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 47.2s; refs: 2b1470a7400647c5a30ff5b10c4bc16c, 16332ec5750949e5a709ef9471219d21, 8a02c7d1651245adbcf59efe7309da94, +4 trace refs
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: be1cab0aa35649b4ad2faffcf1b5eebb
- **49.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 7f9a4cd5bc554dcdaaa71ae56c1fb9d6
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: fea29862b92e470a83547e377940e875
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1955925e6be94dc190c98bb736235819
- **50.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae914f46c85b4a0aa47796ea7aa2e7f1
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: bd23d269b2384db6b1162c26f9f16354
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29c2d98ec65a43a985cf70528be63486
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 8d5f1384b4cc472b8e3a104c7cdbde1d
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 52.2s; refs: cb610e28f9c34ecab7224e7646afeedd, 0e8acc5c85d94bc68f28e88d9469d19e, a26649146e314f2a8b83376f9471ff82, +1 trace refs
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: ff0f229a272441c4a50ca29c6ed96e91
- **53.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 8cf378e3ea5e4c2998268251dd9af661
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 55.0s; refs: 576ece5b855b466cbae7adc8eb09449f, d7bc6a782377411fa531723996c88cd1, 71cae826c8fc464392105741a3eff0de, +1 trace refs
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea0fe51afea34fd7860dc2577edf7795
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9478e2384b1f4d608eecd8996d510eea
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1225fd72414243d4b78c49bf47f4093c
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67781ee884cd4cacbcf663c86d7b1fba
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 937, "y": 609}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e11e2991b80422295cd62abb1a69f3d
- **58.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [937, 609], "release_at_end": false, "start_f; refs: 4a435abf93234a089ecd51c95be638d3
- **58.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bd828682e3724e838080980cf65f85ba
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 937, "y": 609}, {"buttons": [], "duration_m; visual=unclear; refs: 88354260889b4b44b122084e0c4ae1c3
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10e47dcee15740b5b83aea32b2b62093
- **59.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9e074e89142c47a8a69a6c3302f9562d
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 937, "y": 609}, {"buttons": [], "duration_m; visual=unclear; refs: ea80da929a68400eb17724c00430db7f
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96ada85cdde540d4b9307bb44813212d
- **59.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ce8bc930c7c74d4ebb30c2e04656ec93
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 937, "y": 609}, {"buttons": [], "duration_m; visual=unclear; refs: 96bc0d4b46ab4947bded89e2aa6cc120
- **77.11s | G4** Inputs released during interruption; refs: 48ecc8baedb941ef9ee30faa9a86b348

### cavebots — lumine2_four_games_60_seed67_dynamic_prompt_01_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 3.8s; refs: f331b0dfe46e4444aad5fc9adff8225c, c2a9e991a06d49b9bbdde275a622dba2, 0ba446c9078b45e9991d0d813bfe5240, +6 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: aa40fef417184f8686f3ce1d4370d796
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2793539fa4ac4422a5f428071c530e1c
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e1038d2915745afba652ba8796b74b2
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffd9f9ebfef6487d9ef1fd6b91fd9e46
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: 658e6cbbabb24eb8b5919871a50b9777
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e9cce74b303422c94de02c1c451e69f
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62d74bc3503446f39b4c658efbdb7cf5
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04a2be1ef32c459188f6140a5418f5fd
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46ba17d17fca4142a1a90a0fe8955606
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc3f0955fbfe41eabf3a7ce5309d8bd2
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 1475, "y": 690}, {"buttons": [], "durat; visual=unclear; refs: bba69415cd0c4e3dad6e3160a0a92867
- **11.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1475, 690], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: c1c3ad3012274b218ef2f88f071b8834
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1477, "y": 696}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9b87ad312f614561a49cd2f6253e325f
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1486, "y": 721}, {"buttons": [], "duration_ms"; visual=unclear; refs: 98cef43a14914fd692253077dd789a77
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1486, "y": 721}, {"buttons": [], "duration_ms"; visual=unclear; refs: eedbb9444fe14772865818349f125250
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1490, "y": 723}, {"buttons": [], "duration_ms"; visual=unclear; refs: 51d467a26a0143d1b54a1e54305d84a0
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1492, "y": 728}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5aa7bb5870944b89be439a10e5414798
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1492, "y": 728}, {"buttons": [], "duration_ms"; visual=unclear; refs: afe9fb11691b4b168f967f97bc6761c4
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1492, "y": 728}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0a159eed38794fc3ac84ebdf22f56b46
- **15.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1492, 728], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 51e870a065894376a25c765ba96a23a3
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1493, "y": 733}, {"buttons": [], "duration_ms"; visual=unclear; refs: b2b1ff4a9e614d82ba1cda9ce05d4ae6
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1493, "y": 735}, {"buttons": [], "duration_ms"; visual=unclear; refs: fd26c4073b54475daf7f0573e2a2e4a2
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1493, "y": 739}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7173255a5a6f461b9d2f5dbbe2a2e58f
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1475, "y": 747}, {"buttons": [], "duration_ms"; visual=unclear; refs: ff63661c2efa451c8f420f1f5e1792d7
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1455, "y": 737}, {"buttons": [], "duration_ms"; visual=unclear; refs: a9866d57ad5e4243a0a3f6eb64d1a6e1
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1397, "y": 699}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2bc71237fd0c48ec9fe3167a0bd58890
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1345, "y": 654}, {"buttons": [], "duration_ms"; visual=unclear; refs: fb9eafff80cc49e0a7746d1c32c61856
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1307, "y": 623}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3487471bc50f4ea4b9dacb31bde7bf1a
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1283, "y": 609}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4634ec08899b4d7b8be928991d662d21
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1239, "y": 590}, {"buttons": [], "duration_ms"; visual=unclear; refs: d6961c4063a94d8489b903fe9d1ad226
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1219, "y": 585}, {"buttons": [], "duration_ms"; visual=unclear; refs: 438ffa7e0eda4635bff2d3e4cd3134e9
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1191, "y": 577}, {"buttons": [], "duration_ms"; visual=unclear; refs: ed4d3ce6626141e6a77ca16ce8a7847a
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 539}, {"buttons": [], "duration_ms"; visual=unclear; refs: 01c49e1c4804445590f813aafa6d633e
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 549}, {"buttons": [], "duration_ms"; visual=unclear; refs: e0eda20d549946eb9b9f1bd0bf5dbcbb
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 550}, {"buttons": [], "duration_ms"; visual=unclear; refs: ac9fe9ee223149b289f8826479e9c192
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 550}, {"buttons": [], "duration_ms"; visual=unclear; refs: 278ac553832f42719209f9ab499db949
- **26.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [1065, 550], "release_at_end": false, "st; refs: c4ab911d57dd45548220007c26089720
- **26.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 760abb8b043f408aac225a5c9dece82b
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:528; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 1065, "y": 550}, {"buttons": ["right"],; visual=unclear; refs: e47bfbbc99f7446da92f25195a9b7177
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bb840937f42425d95d25c4810c87e91
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1065, "y": 550}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 28.2s; refs: 82605eea2a7641e1b05d81736ed2d87f, 17806a19d3c34a05be7f7eee06d76916, fc70c2b5b1534179a629ebdecf2608ff, +2 trace refs
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1023, "y": 535}, {"buttons": [], "duration_ms"; visual=unclear; refs: 92278702e22c4a14b2e60e429694d6ce
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1013, "y": 533}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5187f0396c7444a593658dbecbe23682
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1013, "y": 533}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 31.0s; refs: 3811c7d67ab141678694d92b71221172, 14108c4cbd2a4d6398c38e6c82b7ce8f
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 997, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c7d44eba7464886ae1ede4e00a4c61f
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 996, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24eb950edd2b433eaf435e410d8be20c
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 980, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c973091627a4c31b1504622ade5c4d8
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 974, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78d719be5d174a98b7c8323c26f56f25
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 970, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: d48cb2490af84288840f47ca6736778f
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 956, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 35.6s; refs: 552af8eb85644a0d8a528a9362ffc6a0, 9c42a7a741c24537907c09da9f5a783f
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 952, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56f439c9c1b246b9abdbbd57b6b43d54
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 943, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54e2b748f5844f8d9aa0e71cb65fcaf9
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8a3a97535ce483c88c00a631fdb4af3
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3d2219baa5d44c0b0e46171dc934d85
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8bb4dfd775b46a9b5c5f77c6763024d
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ca0e087bb7c4d77a02942390c05728e
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: d625df657b5b4dbdb0ef878f8d5a7b5c
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73c22e71db0a4c86abf78bdb5d0c576a
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 890, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: a817e746b08c4bb08c45258091cb5871
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 890, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2be606460c9474a87953c5a8b22245b
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4ff9e884cef4d63beee47473cbe794a
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 880, "y": 488}, {"buttons": ["left"], "d; visual=unclear; refs: 9622a888e8da47d0b77a4dcb8696a717
- **43.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [880, 488], "release_at_end": false, "star; refs: c0bb9f0d56564bf5b3d8db94d40e9ef5
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: e323ce594e984465ac08ec9a6155a050
- **44.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 875, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: f02d573b3d0743569134e560f27b7a4c
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fb0ae7184634a16a4372dc650694fcf
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: 005534d8f0724795889f8d1ebe50e289
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc6d430cc5b7436aa1ca403252abc0d8
- **46.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [893, 487], "release_at_end": false, "star; refs: 89e7b5edb9484c979a5e98b690d9cd29
- **46.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9219f6fb07184ee4b58115d5f454f1df
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:932; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 893, "y": 487}, {"buttons": ["left"], "d; visual=unclear; refs: cd69c64170a74fb7a8f96041be87a296
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c8d1faa429c497aa683c98dbcf1bcdc
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0412c47251cd42988eed55d87f5ec463
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 49.2s; refs: 2b0db9461aff4f7c9f4990e68c80b77d, 8b8a3da724c94ed89c84b5a4b8cf0950
- **49.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 912, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58c123abddb64747abf6a44d4903b7dc
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cc3580910794b19bdda183d05c023ac
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0b40993360e46a88e24af039d434bd3
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7366e06f54344a2a844a4987a21c4a9
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9e972e1f2244955b1c5b44517d76211
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a2c5d92bba54da09dd09a95c4811264
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: 409ace97d16d445f8fb48ec7618f7dbb
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 901, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd128dd0e27a48b598261987b91823a5
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1076; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 876, "y": 469}, {"buttons": ["right"], ; visual=unclear; repeated 5 times through 56.2s; refs: 6fe2837ee599447a8189b9d080097db4, 4ddad2aaa3c340e88ec3eda63af07c09, 72239ff2341f41a6a10f7fb12144c803, +2 trace refs
- **54.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [876, 469], "release_at_end": false, "sta; refs: 021161842e4b4bf69e3aa4b580234871
- **55.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f8b80a24cc6049119c007e8a5dc5426f
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a87ffca66b146f1a203670a338a210e
- **55.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e86da21fb72a436e93a7af81152335ea
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6aa218526cb044b48c2366e1b84ceb8c
- **56.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 059b3d65b8e6475f8df7f43ac187dd5d
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24248ddbff874c5fb65fed52c7669fb6
- **56.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e747a39eb22341d5988f06ca5f86d745
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1136; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 876, "y": 469}, {"buttons": ["right"], ; visual=unclear; refs: 5918e2a4192446a2832a81e3c141cd15
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ca92543fae0406fa6d2af5c3492172b
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 57.8s; refs: 05b5e984df7a47d391fe6f58ad19af3a, c721d8c5916140b78937804f4a6eade7, b1af1dd7a9a74ee2ab14d01d4db7c093
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 870, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: c191de819f234c3abdde6a92252f237d
- **65.88s | G4** Inputs released during interruption; refs: 0612e3843f8849acacf143116cd71388

### off_line — lumine2_four_games_60_seed67_dynamic_prompt_01_r01_04_off_line_off_line

- **0.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 3.8s; refs: 46920481b0e14c6589b21f4923ffd98d, 24232b17b07e445494540d7e9f7920c8, edfcad81d9c347138620a263fe515684, +11 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7ce03d1b6c294d088f9e39425a49162d
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 321, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: b299706f98924136a6702d9fc3736352
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 321, "y": 314}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6f03196ee78441cab53fa9906cfdb1f
- **4.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 0923910b1e764c11bf23b388db4ad555
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 321, "y": 300}, {"buttons": [], "durati; visual=unclear; refs: 8e3aeb3306d14572bf4c1f5278aaf596
- **5.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [321, 292], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 08acc731618440cd9fb01fcbcd9525b9
- **5.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afd58f3956e745b3a3e10d35a286a89a
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 321, "y": 301}, {"buttons": [], "durati; visual=unclear; refs: d9354dfb3c1b44df8da74e8dee3bbd3c
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 321, "y": 302}, {"buttons": [], "durati; visual=unclear; refs: 4555d9d9211842b0a85fbf5e24ce300d
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 302}, {"buttons": [], "durati; visual=unclear; refs: bac18b14312940a9846b7bbfa51a49a6
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 322, "y": 297}, {"buttons": [], "durati; visual=unclear; refs: 6718c96ea5e04a88836f065217b7533e
- **6.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: cfe852d7bc1b43779ed031fe95aa3c17
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 317, "y": 281}, {"buttons": [], "durati; visual=unclear; refs: 84937bfb2aee4e03a38082a25834e2b8
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6b903d0fe0641a792a9ceaee2e92250
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 333, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72e7179e2d434e69b3b7845893bd1dd6
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f2482492b2a41e5b4f89b0f2007038a
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 343, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 9.8s; refs: 67437f207a4d480da50d06aee6c7cba7, fd02a362f91141a39d84c93c3dbd66ff, 3dc14b3f1fce41369212134aae688a85, +5 trace refs
- **8.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ccbf8cd3362f443f93c0d068cb07af4e
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 343, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16e92ffd7e2648bda429df2669ab8b44
- **10.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [343, 252], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 246276c426254432bcf6e3bf7d124b24
- **11.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d394bba4e9fb4ba1824c361d5bd1ab7c
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 354, "y": 256}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97b4d10eb93341e39bf85a704f1ed61f
- **11.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 59f4e594c2414efab8aaa69eb1b9a974
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 350, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53ead96593654ee881907c38ad23bb6d
- **11.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: ae9b676019b84492a997bbffa92735e5
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 345, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ae7cccec7dc42c18041473f01182d61
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab728f97f9e5491da87bf80056443851
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 12.6s; refs: e5ea1730fc6b47958a392c07a7876c0f, ab2edfc6a9ff41b18cf65721cf888a38, 1b44a31ec8d44e8ab589094a389afe4b, +2 trace refs
- **12.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d092438326643e7815b0304ac6798b0
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 344, "y": 245}, {"buttons": [], "durati; visual=unclear; refs: 2e549946bc7c49f79f9a033dc22d2a48
- **13.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: f80704cf99a348249ab54eb4e366251f
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 14.6s; refs: 70768b229bc7413fbbc182fc209f4750, 6da4bd7bc4c3438f9c68a7aaba0631d1, d1600c8a3a9e412c8b2a1246c3c7fb83, +3 trace refs
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["left"], "x": 344, "y": 245}, {"buttons": [], "duratio; visual=unclear; refs: 912f608612954dbab66223f30cf0d0d3
- **15.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e9abd088b9194813b1625111a7806a5d
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 20.6s; refs: 58f72248fb30455186d8decac0437d75, 948d0d93b4dc402c921250724cf73583, 6a00949b8fa542e7bf8cf56c5c8d53df, +15 trace refs
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 344, "y": 245}, {"buttons": [], "durati; visual=unclear; refs: 6b52ab47f1e44cfd84ebf5d5c297f038
- **21.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a3f41f5f87214a02bf75582192aca57a
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 22.8s; refs: ccfb7ad0f1bb4f91afa7dde970fae339, c4448d5e6d0242ed91ec7af2596c9a32, 61ffca458a5b4017a0bbfe5e40101a0b, +3 trace refs
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 344, "y": 245}, {"buttons": [], "duration_; visual=unclear; refs: 9ad977f6a467466e847abba5501ba4a3
- **24.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5db2ce2094d84b22bdb8430dbe962ab4
- **24.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 24.2s; refs: ab3e2de9d37049d58857d0e0620b7390, 5b401eeb669047db96344e7d72dcdfe0
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 344, "y": 245}, {"buttons": [], "duration_; visual=unclear; refs: 1df18a843312419eb3dc12a41bdcb464
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: b79f4431438246dfa05fecac5ee7d9ef
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 344, "y": 245}, {"buttons": [], "duration_; visual=unclear; refs: c485f49f191443ed925507d657e22c28
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 17 times through 30.0s; refs: 0cbd5ac2ad1647f680513fac53d1cd14, 6ef2405990ec4a968d79e28c698403da, f74ee0761d0f4199a067356f26f04fc4, +14 trace refs
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 344, "y": 245}, {"buttons": [], "durati; visual=unclear; refs: 7ca7298a86fc437bba4814dd43c3716a
- **31.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: f94546069e9a40aeb9c4a1149d944fea
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 21 times through 36.2s; refs: b63cc419637542778596cc78d1812c2f, 2dd3260257cc45e1af98b4e34ae0060a, db392fce8d7e4014aa66babd243c49d3, +18 trace refs
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63970a8468984eaaaec33feb7eb6aad4
- **37.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d1b1a820a4da4adb88f1cb4f04cb5a02
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 38.6s; refs: 3065d5e83bb94c19b265f22e2fcd7d9e, 0feeb5598fc2416ab0673d447a511292, a5c17cf3d6aa4e3aa3ef383e188fd471, +6 trace refs
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 344, "y": 245}, {"buttons": [], "durati; visual=unclear; refs: 160e51d481f04e2a8badd8f19013bfb8
- **39.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 82064de26a7b4e8daf369f789bb70b97
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 40.2s; refs: a6a318d8169847d5ae1fe033f88c7a89, 2f42b54a3bca437499816d85c6741a7b, 3cb710854f2e4c23b51fc04aec61421b, +1 trace refs
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: b98c2630d72e45b8947d2184d75c6585
- **41.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3a7dcfe21c2f41faa90cc50ac1d8b3cb
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 344, "y": 245}, {"buttons": [], "duration_; visual=unclear; repeated 5 times through 41.8s; refs: 905ae5cd7d3943a29320ef9364ac1a21, aeaae3b325a14ffeaa5eefd898248d6e, 46c29713e24b4f9baf461969c12426b0, +2 trace refs
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 344, "y": 245}, {"buttons": [], "duration_; visual=unclear; refs: 47e32c08f59743a7a5d2e815a8f21b6b
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 45.8s; refs: 78876371e4a948d5ae16ba548d2e03d2, d312902994d540828a5aabf66f2311ad, 7fd413cf0939424aa9693af75f4377d3, +10 trace refs
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 344, "y": 245}, {"buttons": [], "duratio; visual=unclear; repeated 3 times through 46.4s; refs: 0de56d393e1441fd9fe20cf90a31a9e6, 0402dbe2eb954171b753f22a68367afe, 74f61a256c474e3c8addd05010784469
- **46.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 92ff54fbb8914d9ab85b0fe1d404610d
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 344, "y": 245}, {"buttons": [], "duratio; visual=unclear; refs: 09c0317cf8aa4b34b5f4980ca62f91fa
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 47.4s; refs: 60e8eb2f31874afe8f0da81420f112ad, 9e430362bbe64d4ebbce4489becf668d, 2098041d474a4c22ae02fff3b6c15b2d, +1 trace refs
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bb4333847ba44c683d072a52c72c745
- **48.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 2 times through 53.0s; refs: b3f39b6b2c0346a190d1635c87a0b981, b8be41803c564970800428b610f43379
- **48.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 52.2s; refs: 0990e3db7b624684af5475da2a35d764, 0cd859101fb0489ab2137948ede78aaf, 2b5c005a19034c5abde56be322e5c76f, +15 trace refs
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3096249c63654592957a04dba4bbb56a
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 344, "y": 245}, {"buttons": [], "duratio; visual=unclear; refs: 9114623373d7440eb1dd0e52b3e5702a
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 54.6s; refs: 8efa991b04044327af38f7c8b32faa44, 81b3261a544548a4aaa4b5f22fd6cadb, 41b456261d1841b2a2a1ee83a13982df, +5 trace refs
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e65a917276f4815975b10acfd5e12e2
- **55.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [344, 245], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7839f8b44c24484d98a33af833bf53e3
- **55.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84cd6bf263f04909b63e144e8da3ad9b
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe4a3bd3f36245b4a29bf8fc2c4ac32c
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52dd92fa4b8b49bfa915f163a066c960
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 344, "y": 245}, {"buttons": [], "durati; visual=unclear; refs: 70092de2ea8a47e28c9261afd4048233
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 59.8s; refs: f04300c80fec431f825b8cf539f61e1c, 9231c0f56fb54694a8695e569590c6b1, bdf181b62f8e43439f22a8b510545a78, +13 trace refs
- **60.16s | G4** Inputs released during interruption; refs: a863d54d2c72453e81f8409b93b2ad43

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 3, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `43.975s`; investigation duration this resume: `297.641s`; cumulative investigation duration: `297.641s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1333.191s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| NEW-BLARGLIKE-STARVATION | incomplete | incomplete | 122.334 | 200.0 |  |
| V81-02 | incomplete | incomplete | 86.451 | 200.0 |  |
| V81-05 | incomplete | incomplete | 42.125 | 200.0 |  |
| V883-01 | incomplete | incomplete | 46.731 | 200.0 |  |
| V81-06 | deferred | None | N/A | N/A |  |
| V883-04 | deferred | None | N/A | N/A |  |
| V889-01 | deferred | None | N/A | N/A |  |

Codex reported 7 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


