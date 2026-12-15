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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_180_seed67_force15_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.08987131437615592, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.08987131437615592, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 33811, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 333, "inference_events": {"count": 333, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.4377372790040681, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01813722499355208, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.4570313160074875, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.6100850660004653, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.012018840003293008, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.6224095610086806, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|thought_start|>The title screen has been finished reading, and I now understand the mission setting: I am a mercenary for a mining company, and the next step is to return to the solar system, destroying enemy ships to earn money. There is now a “PLAY” button on the screen, and I am ready to click it to begin the game.<|thought_end|><|action_start|>-15 50 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.17153860800317489, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00525611599732656, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1770442120032385, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 2, "raw_output": "<|action_start|>-15 65 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16092412400757894, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005042203993070871, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16623181800241582, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 3, "raw_output": "<|action_start|>-5 25 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.6, "http_request_latency_s": 0.14921798100112937, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005400737005402334, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1548936750041321, "observation_id": "gga-1:asteroid_capitalist:52", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 333, "tokens": null}, "bytes_written": 27696111, "dropped": 0, "dropped_essential": 0, "events": 14473, "finalized": true, "flush_complete": true, "flush_duration_s": 0.003957559005357325, "instrumentation_overhead_s": 0.7500891289382707, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 438, "saturation": 0, "serialization_s": 0.22259016789030284, "total_instrumentation_overhead_s": 0.7500891289382707, "trace_bytes": 27696111, "trace_writer": {"bytes_written": 27696111, "dropped": 0, "dropped_essential": 0, "events": 14473, "flush_complete": true, "flush_duration_s": 0.003957559005357325, "instrumentation_overhead_s": 0.7500891289382707, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 438, "saturation": 0, "serialization_s": 0.22259016789030284, "total_instrumentation_overhead_s": 0.7500891289382707, "trace_bytes": 27696111, "write_errors": 0, "writer_busy_s": 0.4365874036011519, "writer_terminated": true, "written": 14473}, "write_errors": 0, "writer_busy_s": 0.4365874036011519, "writer_terminated": true, "written": 14473}, {"agent_metrics": {"inference_attempts": 379, "inference_events": {"count": 379, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2549523250054335, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.017852892997325398, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2734911860025022, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1541628670092905, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00996033800765872, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1643922700022813, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15584267101075966, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010520859999815002, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1666227469977457, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.16794481899705715, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008645209003589116, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17684125900268555, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16793750500073656, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008555249005439691, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17675041800248437, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 379, "tokens": null}, "bytes_written": 6333886, "dropped": 0, "dropped_essential": 0, "events": 4695, "finalized": true, "flush_complete": true, "flush_duration_s": 0.003034716995898634, "instrumentation_overhead_s": 0.2106106722203549, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 389, "saturation": 0, "serialization_s": 0.08344786455563735, "total_instrumentation_overhead_s": 0.2106106722203549, "trace_bytes": 6333886, "trace_writer": {"bytes_written": 6333886, "dropped": 0, "dropped_essential": 0, "events": 4695, "flush_complete": true, "flush_duration_s": 0.003034716995898634, "instrumentation_overhead_s": 0.2106106722203549, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 389, "saturation": 0, "serialization_s": 0.08344786455563735, "total_instrumentation_overhead_s": 0.2106106722203549, "trace_bytes": 6333886, "write_errors": 0, "writer_busy_s": 0.23689253597694915, "writer_terminated": true, "written": 4695}, "write_errors": 0, "writer_busy_s": 0.23689253597694915, "writer_terminated": true, "written": 4695}, {"agent_metrics": {"inference_attempts": 377, "inference_events": {"count": 377, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2661712859990075, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014480864003417082, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.28142091300105676, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16444126500573475, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009337940005934797, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17403363200719468, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.17431113299971912, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009533837001072243, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18446849098836537, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.17627381801139563, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009243050997611135, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18578680598875508, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.1745407639973564, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.012446734996046871, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18727754399878904, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 377, "tokens": null}, "bytes_written": 5372924, "dropped": 0, "dropped_essential": 0, "events": 4277, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0031058809981914237, "instrumentation_overhead_s": 0.18824251148907933, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 384, "saturation": 0, "serialization_s": 0.07893304778554011, "total_instrumentation_overhead_s": 0.18824251148907933, "trace_bytes": 5372924, "trace_writer": {"bytes_written": 5372924, "dropped": 0, "dropped_essential": 0, "events": 4277, "flush_complete": true, "flush_duration_s": 0.0031058809981914237, "instrumentation_overhead_s": 0.18824251148907933, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 384, "saturation": 0, "serialization_s": 0.07893304778554011, "total_instrumentation_overhead_s": 0.18824251148907933, "trace_bytes": 5372924, "write_errors": 0, "writer_busy_s": 0.21811474493006244, "writer_terminated": true, "written": 4277}, "write_errors": 0, "writer_busy_s": 0.21811474493006244, "writer_terminated": true, "written": 4277}, {"agent_metrics": {"inference_attempts": 736, "inference_events": {"count": 736, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.19667051499709487, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.2418996347114444e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.1971915330068441, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.09737012999539729, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.7080997824668884e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09762295499967877, "observation_id": "gga-1:off_line:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.09789433500554878, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.680000034160912e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09813267200661357, "observation_id": "gga-1:off_line:20", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.098169049990247, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.610900264699012e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09840980199805927, "observation_id": "gga-1:off_line:24", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.10986257200420368, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.731100539676845e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11009101101080887, "observation_id": "gga-1:off_line:28", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 736, "tokens": null}, "bytes_written": 14522026, "dropped": 0, "dropped_essential": 0, "events": 9868, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005351913991034962, "instrumentation_overhead_s": 0.4038572784047574, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 693, "saturation": 0, "serialization_s": 0.14924639655509964, "total_instrumentation_overhead_s": 0.4038572784047574, "trace_bytes": 14522026, "trace_writer": {"bytes_written": 14522026, "dropped": 0, "dropped_essential": 0, "events": 9868, "flush_complete": true, "flush_duration_s": 0.005351913991034962, "instrumentation_overhead_s": 0.4038572784047574, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 693, "saturation": 0, "serialization_s": 0.14924639655509964, "total_instrumentation_overhead_s": 0.4038572784047574, "trace_bytes": 14522026, "write_errors": 0, "writer_busy_s": 0.37118940758227836, "writer_terminated": true, "written": 9868}, "write_errors": 0, "writer_busy_s": 0.37118940758227836, "writer_terminated": true, "written": 9868}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2430, "mean_s": 0.054738, "p95_s": 0.0703, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 1684, "mean_s": 0.19640436467928463, "p95_s": 0.4660512819973519, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2430, "mean_s": 0.177629, "p95_s": 0.269, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 426, "trace_errors": 426}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3337ed9fc39f40a4a71b5ab59214207f` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9bac2773086d48bf9f9021219af9a724` at `1.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `19b254a024f648e6a0f37b236c90dd2b` at `7.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `baffbfd91347404c8d551d7c5d5f374d` at `13.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `aa86e99aa0424e22a3e5055f92c046b7` at `14.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `83f003eab9214a268399e12da8a08626` at `15.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `06368f28c3df453e8c464d40ca17a22d` at `18.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f3d7f4cc401f452ca5ee4a6cf39abc9e` at `19.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `65fc3880d29e4040854a08952a351ea5` at `20.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `735fda3975764253898efe515f3fd0a4` at `21.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `07666a463a294b9099e9d5d05684066c` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `91c7da109bb3464ebb6a1f637c892fac` at `22.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 1825, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 1825, "valid_empty_actions": 863}`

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
Value: `{"count": 6, "samples": [{"duration_s": 8.6, "end_s": 141.8, "first_observation_id": "gga-1:cavebots:2664", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2816", "lifecycle_owned": false, "preceding_execution_id": "33233d3bbdbd4111a3e93d18399882b5", "start_s": 133.2}, {"duration_s": 8.0, "end_s": 43.6, "first_observation_id": "gga-1:off_line:712", "game_id": "off_line", "last_observation_id": "gga-1:off_line:868", "lifecycle_owned": false, "preceding_execution_id": "6bcccf6674664939be8522989c098c2c", "start_s": 35.6}, {"duration_s": 9.6, "end_s": 101.8, "first_observation_id": "gga-1:off_line:1844", "game_id": "off_line", "last_observation_id": "gga-1:off_line:2032", "lifecycle_owned": false, "preceding_execution_id": "42c621c619ed4d57b9d280b7bfd0a72c", "start_s": 92.2}, {"duration_s": 11.0, "end_s": 135.0, "first_observation_id": "gga-1:off_line:2480", "game_id": "off_line", "last_observation_id": "gga-1:off_line:2696", "lifecycle_owned": false, "preceding_execution_id": "7ac4eafa825b400c8c48d7fb29927a54", "start_s": 124.0}, {"duration_s": 9.4, "end_s": 144.6, "first_observation_id": "gga-1:off_line:2704", "game_id": "off_line", "last_observation_id": "gga-1:off_line:2888", "lifecycle_owned": false, "preceding_execution_id": "83b2f59517674c28bb80a7f4d01d2c22", "start_s": 135.2}]}`
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `5bfe92f5aac94fde88c0a577c600cf31` at `133.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `51a820c5dffd4fd6b37ee82dfa63232b` at `35.6s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `7b7c841c8b3c4056806bce046b7bea4d` at `92.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `f6a619fde3bf4ad09fe7ced786d0a52c` at `124.0s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `4b2726d9505749f4945fdf087fd87edc` at `135.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `ac901e3433b54842b9989e3b2d87bd0d` at `144.8s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 307, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 349, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 349, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 679, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 150, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 307, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 358, "effective_actions": 150, "physical_inputs": 10951, "selected_action_decisions": 307, "selected_decisions": 307}, "blarglike": {"completed_actions": 40, "completed_programs": 8, "completed_without_physical_dispatch": 8, "cpu_opportunities": 349, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 123, "effective_actions": 59, "physical_inputs": 1331, "selected_action_decisions": 349, "selected_decisions": 349}, "cavebots": {"completed_actions": 20, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 349, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 74, "effective_actions": 20, "physical_inputs": 883, "selected_action_decisions": 349, "selected_decisions": 349}, "off_line": {"completed_actions": 10, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 679, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 167, "effective_actions": 10, "physical_inputs": 3896, "selected_action_decisions": 679, "selected_decisions": 679}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 8, "interrupted": 1, "started": 1673}, "terminal_executions": 8}`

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
Value: `{"episodes": {"lumine2_four_games_180_seed67_force15_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_force15_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_force15_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_180_seed67_force15_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 1684 | 127.497 | 0.19640436467928463 / 0.4660512819973519 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 722}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 307 | 0.28269622277472045 / 0.3989043330075219 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 56 | 0 / 0 | 1163 | 12 | 60.0 | 0 |
| 30.0–60.0 | 45 | 0 / 0 | 3015 | 47 | 240.0 | 0 |
| 60.0–90.0 | 54 | 0 / 0 | 1383 | 18 | 40.0 | 0 |
| 90.0–120.0 | 55 | 0 / 0 | 692 | 7 | -340.0 | 0 |
| 120.0–150.0 | 49 | 0 / 0 | 2054 | 27 | 420.0 | 0 |
| 150.0–180.0 | 48 | 0 / 0 | 2644 | 39 | 130.0 | 0 |
| 180.0–182.0054232229886 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `11d0d6896c5d4e7cb789719d98510fc6` |
| 1.6 | 0 | 0 | 0.0 | 0 | `9863b02ad8204cfd86d91a0ac86040db` |
| 3.4 | 0 | 0 | 0.0 | 0 | `1db5d6187bb349adbc323b0f676bf773` |
| 5.4 | 0 | 0 | 0.0 | 0 | `6c445a07c74544f3823a4d1a4626208e` |
| 7.4 | 0 | 0 | 0.0 | 0 | `dc56f9fe5ea8440e86fb0dba00128bea` |
| 9.2 | 0 | 0 | 0.0 | 0 | `290c80b8ff284356a267bfd0979ff153` |
| 11.2 | 0 | 0 | 0.0 | 0 | `f576389c40364e6faeb24a3d03135c6f` |
| 13.2 | 0 | 0 | 0.0 | 0 | `e640e4f8619a433890e3689bed057b4a` |
| 14.8 | 0 | 0 | 0.0 | 0 | `d9090e4f4d5744009d12fc1efd78f69f` |
| 16.4 | 0 | 0 | 0.0 | 0 | `d0dc611ad9854362a4b69617218f9fad` |
| 18.4 | 0 | 0 | 0.0 | 0 | `36175a53c482498a812cc7ba7a6adedb` |
| 20.0 | 0 | 0 | 0.0 | 0 | `76266094a6df42d4aff95d304a4d3192` |
| 21.6 | 0 | 0 | 0.0 | 0 | `90c99d46a9c041bf8c5809e976ac206f` |
| 23.0 | 0 | 0 | 0.0 | 0 | `d05a1ee646a64808abce432a45249094` |
| 25.0 | 40 | 40 | 0.006944444444444444 | 40 | `be438dfd911a4255a2f55d759b286ef9` |
| 26.8 | 60 | 60 | 0.010416666666666666 | 20 | `d8d5ea919a954a199187347ae1fe8e5b` |
| 28.0 | 60 | 60 | 0.010416666666666666 | 0 | `b71422ddf9144895a53e0a5c8ee33f7e` |
| 29.6 | 60 | 60 | 0.010416666666666666 | 0 | `15045beb908849d38c4cf1c8178f5d2a` |
| 31.0 | 60 | 60 | 0.010416666666666666 | 0 | `f59fee9663014807bee066b77de26bac` |
| 32.6 | 60 | 60 | 0.010416666666666666 | 0 | `f44dff939d1b425a906f8bd87f8fcd37` |
| 34.0 | 60 | 60 | 0.010416666666666666 | 0 | `b3ab9e9309df4b1c99c03bae9f4f28ac` |
| 35.6 | 100 | 100 | 0.017361111111111112 | 40 | `cfefd8e003134715b4ae09ca243b945d` |
| 37.0 | 130 | 130 | 0.022569444444444444 | 30 | `5fdd7baced2a4087979dd20adf39cdb0` |
| 38.2 | 180 | 180 | 0.03125 | 50 | `835518f7a9fa4e7b8b14c26cb05f6cdd` |
| 39.8 | 180 | 180 | 0.03125 | 0 | `3937f0f49f2c4f56b52f2decffa75ed1` |
| 41.2 | 180 | 180 | 0.03125 | 0 | `7f0fda495e3344958d3cfb6e3200b8f4` |
| 42.8 | 180 | 180 | 0.03125 | 0 | `5410596fdc4c4fc7b216743b3e9a6f6d` |
| 44.2 | 180 | 180 | 0.03125 | 0 | `9fad1ac69b774f6c9e663518fdfb91c3` |
| 45.8 | 180 | 180 | 0.03125 | 0 | `baad04c02bac4c328a0cc7445d3f347d` |
| 47.0 | 180 | 180 | 0.03125 | 0 | `1fc042a70fb7445fb8d65a24651710cb` |
| 48.6 | 180 | 180 | 0.03125 | 0 | `5b5dc8661b1440dfa49c1bad24cec709` |
| 50.0 | 210 | 210 | 0.036458333333333336 | 30 | `6eb52e68d41248a6ace7b5cd7918ae09` |
| 51.6 | 230 | 230 | 0.03993055555555555 | 20 | `f2df987221ca444c9d2cc6ec6b417136` |
| 53.0 | 280 | 280 | 0.04861111111111111 | 50 | `b4afff13aea846a2864b71d773218a99` |
| 54.6 | 290 | 290 | 0.050347222222222224 | 10 | `a54640f12abb41cb8c0ce49b3fbf50fd` |
| 56.0 | 290 | 290 | 0.050347222222222224 | 0 | `33a76c10635643e88f51d049f17963a2` |
| 57.4 | 290 | 290 | 0.050347222222222224 | 0 | `c9d476ba453f4deeb2758e9ee3aee0e3` |
| 58.8 | 300 | 300 | 0.052083333333333336 | 10 | `8ea1d9acc1384edf9eb8f62dcd8134a1` |
| 60.4 | 310 | 310 | 0.05381944444444445 | 10 | `1eb62e610eb54a4bad69201c95d3e317` |
| 61.8 | 340 | 340 | 0.059027777777777776 | 30 | `8e1862333b5f467288b5683231ad509e` |
| 63.4 | 340 | 340 | 0.059027777777777776 | 0 | `f190478df77c4d799a6b8a184ee2f05b` |
| 65.0 | 340 | 340 | 0.059027777777777776 | 0 | `6cac1288f444423c9e0a3f2c2e698ff8` |
| 66.4 | 340 | 340 | 0.059027777777777776 | 0 | `4f315ae8eccb4193a2984e5d244b055c` |
| 68.0 | 340 | 340 | 0.059027777777777776 | 0 | `6cc16ea3ed434c818a2f65a5530e4264` |
| 69.6 | 340 | 340 | 0.059027777777777776 | 0 | `c8a1ff6053474a11b3b1b189a6245160` |
| 71.2 | 340 | 340 | 0.059027777777777776 | 0 | `ccfcf2af5f0a4e538e48c767f721144c` |
| 72.8 | 340 | 340 | 0.059027777777777776 | 0 | `00f3e3e47f8141b9b93a096792f6147b` |
| 74.0 | 340 | 340 | 0.059027777777777776 | 0 | `33da454232ae4667b7736cbe0f5e0047` |
| 75.4 | 340 | 340 | 0.059027777777777776 | 0 | `e06a4eed12434255986435214768fc3c` |
| 77.4 | 340 | 340 | 0.059027777777777776 | 0 | `f83a53b3a9134801b5963f3dce44ac4b` |
| 78.8 | 340 | 340 | 0.059027777777777776 | 0 | `9f7d744e05a24e5b9e0f90a2dbe5fa1b` |
| 80.6 | 340 | 340 | 0.059027777777777776 | 0 | `519e3b96d9b54936a9c03c9fbb7e0e42` |
| 82.6 | 340 | 340 | 0.059027777777777776 | 0 | `700446eb279e450cb7b76e9b32d16cf4` |
| 84.4 | 340 | 340 | 0.059027777777777776 | 0 | `4999cd7d576247e3852bc85e6284cffb` |
| 85.8 | 340 | 340 | 0.059027777777777776 | 0 | `b388ce77c1854fb49f21d2d5baad0573` |
| 87.8 | 340 | 340 | 0.059027777777777776 | 0 | `626a3e7319fe443ab549dad303135a0b` |
| 89.6 | 340 | 340 | 0.059027777777777776 | 0 | `20c2256256324f638ecde01622fd0a2d` |
| 91.6 | 340 | 340 | 0.059027777777777776 | 0 | `ee6f1dccb3394ce3910131fb87973081` |
| 93.0 | 340 | 340 | 0.059027777777777776 | 0 | `57a74a864a9e4674b1dda919c876d273` |
| 95.0 | 340 | 340 | 0.059027777777777776 | 0 | `b03b47f706f7453da3007159a2180165` |
| 97.0 | 340 | 340 | 0.059027777777777776 | 0 | `aa11d99cf55f492d96279e12a2f96671` |
| 98.6 | 340 | 340 | 0.059027777777777776 | 0 | `c6a9aaeceef047539a792c1108cb5fa5` |
| 100.0 | 340 | 340 | 0.059027777777777776 | 0 | `f65a734ca4ee4d56b2c324fa33ee5505` |
| 101.8 | 340 | 340 | 0.059027777777777776 | 0 | `77fe3c81f7bc408883bf2d7d2ec4decd` |
| 102.8 | 340 | 340 | 0.059027777777777776 | 0 | `7805bcbbd5934d56b0fc36ed8ecb7c68` |
| 104.6 | 340 | 340 | 0.059027777777777776 | 0 | `56576305e69345d98ebcf01e642ae464` |
| 106.6 | 0 | 340 | 0.059027777777777776 | -340 | `9d25e5b32b4b4155aa52cf1918367698` |
| 107.8 | 0 | 340 | 0.059027777777777776 | 0 | `4c15949472224b75aaf9082a455aca7b` |
| 109.4 | 0 | 340 | 0.059027777777777776 | 0 | `a27f9b7ceeaf402da929e45780fdee52` |
| 111.4 | 0 | 340 | 0.059027777777777776 | 0 | `76203c4dc4ca47c19c412799d4c93e94` |
| 112.8 | 0 | 340 | 0.059027777777777776 | 0 | `c804168c7d0c48068f20bceb62e5ba66` |
| 114.8 | 0 | 340 | 0.059027777777777776 | 0 | `c232e2e54c5640d5800ec28a1bc7f8ea` |
| 116.0 | 0 | 340 | 0.059027777777777776 | 0 | `5db69e5f616a44c8a640e353902317ba` |
| 117.6 | 0 | 340 | 0.059027777777777776 | 0 | `7207eec5e0f24412a78c17fb3dc772b4` |
| 119.4 | 0 | 340 | 0.059027777777777776 | 0 | `863e2847366d41fbb74b72ebad74f0c0` |
| 121.4 | 50 | 340 | 0.059027777777777776 | 50 | `dc5030f597524a1aaacc40069556c87b` |
| 122.8 | 70 | 340 | 0.059027777777777776 | 20 | `fe832507e1354c50893e29e5254e70fa` |
| 124.2 | 100 | 340 | 0.059027777777777776 | 30 | `8426de1313d843369ea949bf2b18a71c` |
| 125.8 | 160 | 340 | 0.059027777777777776 | 60 | `659cfecec5774b68951b8047b6338d84` |
| 127.6 | 180 | 340 | 0.059027777777777776 | 20 | `23e41e435f194f228beccf6e31037eb3` |
| 129.2 | 190 | 340 | 0.059027777777777776 | 10 | `97d3231e493b45549d0abe7a195e7f27` |
| 130.8 | 190 | 340 | 0.059027777777777776 | 0 | `07302f44b9cf4be2bf863ea14ab542ba` |
| 132.0 | 200 | 340 | 0.059027777777777776 | 10 | `d6d77e48ce274230937c5e2d29e447bd` |
| 133.8 | 200 | 340 | 0.059027777777777776 | 0 | `0127e7b5be71495f89d23164f5e74835` |
| 135.4 | 200 | 340 | 0.059027777777777776 | 0 | `12c6ef5f0ac8421ba045298bc5f903e8` |
| 136.6 | 200 | 340 | 0.059027777777777776 | 0 | `1954b68d15d841dab1bf5fdccc24eb7c` |
| 138.2 | 200 | 340 | 0.059027777777777776 | 0 | `b5df11eed8aa495bb91280a4f819f677` |
| 139.8 | 240 | 340 | 0.059027777777777776 | 40 | `ab045780162845e29b0468c548fceb9f` |
| 141.2 | 250 | 340 | 0.059027777777777776 | 10 | `0674509f48544af3a4fa4efa3e723d07` |
| 142.8 | 310 | 340 | 0.059027777777777776 | 60 | `bca3bc6183c44bbfb8267729d21a174a` |
| 144.2 | 350 | 350 | 0.06076388888888889 | 40 | `27884dc0d6e944e5b0ca6d84c59e20da` |
| 145.6 | 390 | 390 | 0.06770833333333333 | 40 | `72da8ceb238f457681e5777cb2d27bf7` |
| 147.4 | 420 | 420 | 0.07291666666666667 | 30 | `302faf6143c0438a8da9e34aed6ae88d` |
| 149.0 | 420 | 420 | 0.07291666666666667 | 0 | `958b8c23e14d4b8da96d982a3e430740` |
| 150.8 | 420 | 420 | 0.07291666666666667 | 0 | `f7d577e9ae7d4b4eaa3a8c92f2c031f6` |
| 152.4 | 420 | 420 | 0.07291666666666667 | 0 | `3f8b60718ff84edeb5d6a8835cf3c877` |
| 153.6 | 420 | 420 | 0.07291666666666667 | 0 | `d28219e07f5246878c11e26c72c67db8` |
| 155.2 | 430 | 430 | 0.07465277777777778 | 10 | `d4e4dbcd97064841a6557f8c47b2fbf4` |
| 156.6 | 440 | 440 | 0.0763888888888889 | 10 | `f113f291e96b40848c2a6900876f66fc` |
| 158.2 | 450 | 450 | 0.078125 | 10 | `4f344f12405843248b73a0066a56dff9` |
| 159.6 | 460 | 460 | 0.0798611111111111 | 10 | `8db05433a0074fc093374796bc21f217` |
| 161.2 | 500 | 500 | 0.08680555555555555 | 40 | `7c754be1bbba4a31a54bec4a8a86a3b1` |
| 162.4 | 500 | 500 | 0.08680555555555555 | 0 | `97e2b7e5319b445ab0c506a3aa3f53e0` |
| 164.0 | 500 | 500 | 0.08680555555555555 | 0 | `7ebd1f8a6b2745299b2218dce6ed4031` |
| 165.4 | 500 | 500 | 0.08680555555555555 | 0 | `ea7f3bc14ffa47febae2a2ee974856ae` |
| 167.0 | 530 | 530 | 0.0920138888888889 | 30 | `541f7cc9e1a4495dac745a55ee334e3d` |
| 168.4 | 530 | 530 | 0.0920138888888889 | 0 | `68b218a9d9074c879cf16344b1adc6fc` |
| 170.0 | 530 | 530 | 0.0920138888888889 | 0 | `0fd03da666eb4bfc85239d48ed125f20` |
| 171.4 | 530 | 530 | 0.0920138888888889 | 0 | `9c8595a1f0f8430f86f88fbe699650f3` |
| 172.8 | 550 | 550 | 0.0954861111111111 | 20 | `05fb86e8dc0d46a586508eca800b1997` |
| 174.2 | 550 | 550 | 0.0954861111111111 | 0 | `3ba1a4469814436b8a66faf6b2824fba` |
| 175.8 | 550 | 550 | 0.0954861111111111 | 0 | `7a643fe5be994139a1a94b22c287a9a5` |
| 177.6 | 550 | 550 | 0.0954861111111111 | 0 | `afbe9ee15af6411588d409dfd35a3f4d` |
| 179.6 | 550 | 550 | 0.0954861111111111 | 0 | `aff5945a8ba446ee809b978119f79277` |
| 180.0 | 550 | 550 | 0.0954861111111111 | 0 | `4820d4a4c79e4768bced46ca559f1d32` |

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
| CPU | 349 | 0.228836689026123 / 0.5602022070088424 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 66 | 0 / 0 | 16 | 0 | 1.0 | 0 |
| 30.0–60.0 | 60 | 0 / 0 | 18 | 0 | 0.0 | 0 |
| 60.0–90.0 | 66 | 0 / 0 | 292 | 4 | 0.0 | 0 |
| 90.0–120.0 | 59 | 0 / 0 | 97 | 5 | 0.0 | 0 |
| 120.0–150.0 | 51 | 0 / 0 | 865 | 21 | 0.0 | 0 |
| 150.0–180.0 | 47 | 0 / 0 | 43 | 10 | 0.0 | 0 |
| 180.0–210.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–236.22181364499556 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4ecfe4710d304471bbbdc76c45942535` |
| 1.8 | 0 | 0 | 0.0 | 0 | `5a98cfa63cfa454ea1fb9ff4953fc9d4` |
| 3.8 | 0 | 0 | 0.0 | 0 | `5e7c8eeb2d5b4299871fc8103d8e68d6` |
| 5.8 | 0 | 0 | 0.0 | 0 | `cad090e239434648964c726e7cd54d33` |
| 7.6 | 0 | 0 | 0.0 | 0 | `5b87f661a9d442e4bb4f43540de990bc` |
| 9.6 | 0 | 0 | 0.0 | 0 | `0997ecdb1d4547509a53026632bcd537` |
| 11.6 | 0 | 0 | 0.0 | 0 | `11f923b9bb7542eb92832680c7da1ab7` |
| 13.2 | 0 | 0 | 0.0 | 0 | `1041528dae514a17872b899e893ec00b` |
| 14.8 | 1 | 1 | 0.0 | 1 | `a6ec259c1d3e43e198521348d5e815ba` |
| 16.8 | 1 | 1 | 0.0 | 0 | `a28483cdcb8a436fb1394a4fa20c5317` |
| 18.8 | 1 | 1 | 0.0 | 0 | `10be39b804f64ccca18edcd96b6f1ca2` |
| 20.4 | 1 | 1 | 0.0 | 0 | `10afa021196d4bb39371a7d1aeb18fc9` |
| 22.4 | 1 | 1 | 0.0 | 0 | `dfb63c978a05476a9d6cb0ef7d6e4ca7` |
| 24.4 | 1 | 1 | 0.0 | 0 | `4868839e9906497cb8e068a8f9967cc1` |
| 26.2 | 1 | 1 | 0.0 | 0 | `573484da8e764301a1f6d3a76f23db03` |
| 28.2 | 1 | 1 | 0.0 | 0 | `cdcfecbfbbe44761b0657dbb5cf45c6a` |
| 30.2 | 1 | 1 | 0.0 | 0 | `2ead4d94bc714447bbf3a11d322d1f49` |
| 32.2 | 1 | 1 | 0.0 | 0 | `ddbcbf434410412bb9450ff6852997fd` |
| 33.8 | 1 | 1 | 0.0 | 0 | `16427668ad744711885ecfc95e9a1211` |
| 35.2 | 1 | 1 | 0.0 | 0 | `1ced8afc5b8e4622aeff234208d95a90` |
| 37.2 | 1 | 1 | 0.0 | 0 | `090d79375ba84361a608b03149cceef5` |
| 39.2 | 1 | 1 | 0.0 | 0 | `cf9b80c15ad44d6f99cfa16f7d40a14b` |
| 41.0 | 1 | 1 | 0.0 | 0 | `caa8af8bf1a4499f9f47ad392b1fddde` |
| 42.8 | 1 | 1 | 0.0 | 0 | `10663abfec5048548aa784810bbf5511` |
| 44.6 | 1 | 1 | 0.0 | 0 | `4be80a8b1ad04b2e8011c8197c25c5da` |
| 46.6 | 1 | 1 | 0.0 | 0 | `463e7ddeac4c481d817b9a2343db0c3c` |
| 48.6 | 1 | 1 | 0.0 | 0 | `e28474c8173048f1a1ab8379f6d50115` |
| 50.4 | 1 | 1 | 0.0 | 0 | `cc32cb2ac6294f81b2520b4d842da112` |
| 52.0 | 1 | 1 | 0.0 | 0 | `14794c4c4ecf471b9706370a76035e20` |
| 54.0 | 1 | 1 | 0.0 | 0 | `f055aa8e193040d482b7f50b05d4f022` |
| 56.0 | 1 | 1 | 0.0 | 0 | `5820db84f7ad4d0d8756358919784da5` |
| 58.0 | 1 | 1 | 0.0 | 0 | `7801edce627f46f197d942485c3f4e64` |
| 59.2 | 1 | 1 | 0.0 | 0 | `b46e58f3032d4b3b8b6f59b91ed9e9e4` |
| 61.2 | 1 | 1 | 0.0 | 0 | `6f064a8b1e814921a628618adf464b83` |
| 63.2 | 1 | 1 | 0.0 | 0 | `3f24e4d5eff14fb7bc44cab4f317fca3` |
| 65.0 | 1 | 1 | 0.0 | 0 | `5cf4e4ea8ab844ccbe71aa99c1d0e22b` |
| 67.0 | 1 | 1 | 0.0 | 0 | `60a54e87c3da436e80151138333ffd50` |
| 69.0 | 1 | 1 | 0.0 | 0 | `9b17d5a8282f454195b84c87f02aea79` |
| 70.8 | 1 | 1 | 0.0 | 0 | `633444da62c44571924135f57e2e8424` |
| 72.4 | 1 | 1 | 0.0 | 0 | `86afe1c7e7b64ac88b24cdda2d6d3b00` |
| 74.4 | 1 | 1 | 0.0 | 0 | `68d8c5c86dab4376ad9063285f30d632` |
| 76.4 | 1 | 1 | 0.0 | 0 | `4109c3f7dedd4cb2ba236385eed215da` |
| 78.0 | 1 | 1 | 0.0 | 0 | `c03b876e3ae24643822f1b23f8cff0a1` |
| 80.0 | 1 | 1 | 0.0 | 0 | `cf7f03f78df7414caf78b1d921ecd953` |
| 82.0 | 1 | 1 | 0.0 | 0 | `65eddc62537848d1b1b960952adac371` |
| 84.0 | 1 | 1 | 0.0 | 0 | `556dd5c3825c47b496e273f8e57295bc` |
| 85.8 | 1 | 1 | 0.0 | 0 | `748cce7fc5614773a4e8689b1744fb01` |
| 87.6 | 1 | 1 | 0.0 | 0 | `35814180a4ac432fadf9372bbc4702c6` |
| 89.4 | 1 | 1 | 0.0 | 0 | `43f15f1a780a4eeeb6adb66bbb939629` |
| 91.2 | 1 | 1 | 0.0 | 0 | `aab2bc8a2f004f179ad228fb318cff5e` |
| 92.8 | 1 | 1 | 0.0 | 0 | `ffccb16a2af94ce8b542c8e639fa3a3b` |
| 94.8 | 1 | 1 | 0.0 | 0 | `532d824fcb864f809c961a96294e372a` |
| 96.6 | 1 | 1 | 0.0 | 0 | `e2a6a57ea2ad4c229a72709f2923f14c` |
| 98.2 | 1 | 1 | 0.0 | 0 | `be708b796f1643ba854f6e193739bf2c` |
| 100.2 | 1 | 1 | 0.0 | 0 | `c4dd2d76085f4f548c7e835dafca9f18` |
| 102.2 | 1 | 1 | 0.0 | 0 | `67ef7ca40f6542ca958f8ccfffcbb8c8` |
| 104.2 | 1 | 1 | 0.0 | 0 | `a2a1b8986e08417c82d4e27079a994ac` |
| 105.6 | 1 | 1 | 0.0 | 0 | `48c3cf407a8a40f4850480007e78a606` |
| 107.6 | 1 | 1 | 0.0 | 0 | `c0daf1e3bafd4a7fac1c200018b867b4` |
| 109.6 | 1 | 1 | 0.0 | 0 | `0097c4bad60045fca9391eb4d3027893` |
| 111.2 | 1 | 1 | 0.0 | 0 | `59e79d58bfc142b1818bf304981cf0c9` |
| 112.8 | 1 | 1 | 0.0 | 0 | `1cf1ae0f06574cf1a93ecfee3c654497` |
| 114.2 | 1 | 1 | 0.0 | 0 | `06a630cd2bcf4624933f8f5de963ab98` |
| 116.0 | 1 | 1 | 0.0 | 0 | `46592db125914f24b67c6e6e9aea1ea8` |
| 117.8 | 1 | 1 | 0.0 | 0 | `9759480343ff4b879605a02a311ada69` |
| 119.4 | 1 | 1 | 0.0 | 0 | `56b7fddd794c4b6b850b8afdde629bff` |
| 120.8 | 1 | 1 | 0.0 | 0 | `0537613286544840b1d8ba9fb8c47298` |
| 122.2 | 1 | 1 | 0.0 | 0 | `8eeae280446d43cd81fbe1d56be4dd65` |
| 123.8 | 1 | 1 | 0.0 | 0 | `ab61b595659a4a4ea2061693a0ed6917` |
| 125.2 | 1 | 1 | 0.0 | 0 | `eb809e959feb42229e07ec6d1ce5555f` |
| 126.8 | 1 | 1 | 0.0 | 0 | `81f92b0b0cb84853b21a523145a71dc7` |
| 128.6 | 1 | 1 | 0.0 | 0 | `6b42a51c82964b8e816948c864efbf3f` |
| 130.0 | 1 | 1 | 0.0 | 0 | `0a3c1a5a954d42c3973f04aa778aea06` |
| 131.6 | 1 | 1 | 0.0 | 0 | `5f326b9401dc45609ea27f1bd8dc88d2` |
| 133.0 | 1 | 1 | 0.0 | 0 | `73d6c29596cc4b2a92f3bb6fba6c5f4c` |
| 134.6 | 1 | 1 | 0.0 | 0 | `dc6c765d80694006833aafdffc9ac6ed` |
| 136.0 | 1 | 1 | 0.0 | 0 | `d48ad490dedf426caa6b3dabe8a1c087` |
| 137.6 | 1 | 1 | 0.0 | 0 | `fdc35796067a40a8a3d3694c66a37fae` |
| 138.8 | 1 | 1 | 0.0 | 0 | `3665da38e69543a8a6bb18a9a1551e05` |
| 140.6 | 1 | 1 | 0.0 | 0 | `99df327e1e404ed7b6ba32c6c7054f59` |
| 142.0 | 1 | 1 | 0.0 | 0 | `46f136d3f16e43cca03d61444696db16` |
| 144.0 | 1 | 1 | 0.0 | 0 | `2a01219f4e504bb18f6ad4abf69816d6` |
| 145.8 | 1 | 1 | 0.0 | 0 | `20eea6ec91aa482b90a1639a4258f710` |
| 147.0 | 1 | 1 | 0.0 | 0 | `9cf828817c974866af04fdb1a67440a5` |
| 149.0 | 1 | 1 | 0.0 | 0 | `1db9896a52dd470eb969dc3b9be874f0` |
| 151.0 | 1 | 1 | 0.0 | 0 | `1f64df1bd13d4ae2bff649133e66fbc4` |
| 152.8 | 1 | 1 | 0.0 | 0 | `14230de63fad4392af0359d3216a7066` |
| 154.6 | 1 | 1 | 0.0 | 0 | `d15cdc9f9af84debad79deea77385cc6` |
| 156.4 | 1 | 1 | 0.0 | 0 | `3ca57ad1643e41c88e3967796ab6e216` |
| 158.4 | 1 | 1 | 0.0 | 0 | `ee245beeff454dc8bf41b00c3ce5e877` |
| 159.8 | 1 | 1 | 0.0 | 0 | `157485e1932b4ba884fbf6b97050a335` |
| 161.6 | 1 | 1 | 0.0 | 0 | `65e9a6fffa354ad1bb246d03c9772411` |
| 163.6 | 1 | 1 | 0.0 | 0 | `456019ea2b1247b59f6a640f5b119ccb` |
| 165.6 | 1 | 1 | 0.0 | 0 | `eb08b8c8e458449b89954c93ea712015` |
| 166.8 | 1 | 1 | 0.0 | 0 | `148a907ce5c4491da511ee4301d80c7a` |
| 167.8 | 1 | 1 | 0.0 | 0 | `11b8e24336a141fbbac9cd1d008c15b7` |
| 169.2 | 1 | 1 | 0.0 | 0 | `869cd84f85264085832c139456e3439f` |
| 171.2 | 1 | 1 | 0.0 | 0 | `538c2859d561401698f0a61b3dd67981` |
| 173.0 | 1 | 1 | 0.0 | 0 | `3171f94c099947f4aa2017a2dff51b19` |
| 174.8 | 1 | 1 | 0.0 | 0 | `6bdc2d75d771429594b39ec63726226a` |
| 175.8 | 1 | 1 | 0.0 | 0 | `37d77b80f75e4ec0b61bdc8906bad889` |
| 176.8 | 1 | 1 | 0.0 | 0 | `5d25f4a137634720a9a4361b9ec39592` |
| 177.8 | 1 | 1 | 0.0 | 0 | `809bc8c787f74ba49bac1c8ba1ac3032` |
| 178.8 | 1 | 1 | 0.0 | 0 | `b0a796954e314f7fa5063785abb55942` |
| 179.8 | 1 | 1 | 0.0 | 0 | `d17e5993d8be44e7872bcfc9dc4048b5` |
| 180.0 | 1 | 1 | 0.0 | 0 | `910ebd50af5e4872a94e2f3411e3ba8b` |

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
| CPU | 349 | 0.25298439907991654 / 0.4696267010003794 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 59 | 0 / 0 | 31 | 1 | 30.0 | 0 |
| 30.0–60.0 | 59 | 0 / 0 | 31 | 0 | 31.0 | 0 |
| 60.0–90.0 | 56 | 0 / 0 | 94 | 3 | 30.0 | 0 |
| 90.0–120.0 | 54 | 0 / 0 | 618 | 16 | 21.0 | 0 |
| 120.0–150.0 | 59 | 0 / 0 | 27 | 0 | 0.0 | 0 |
| 150.0–180.0 | 62 | 0 / 0 | 82 | 0 | 0.0 | 0 |
| 180.0–193.9704166159936 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `700e7665cbb341109b80e87115830b19` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `ac8d34f9a06f42cb989d4d68ffb60428` |
| 3.8 | 4 | 4 | 0.006666666666666667 | 2 | `6513b492ebe54313835ed292c53c46ac` |
| 5.8 | 6 | 6 | 0.01 | 2 | `31abaabf9be748a9a83f5f0a6e679d24` |
| 7.4 | 7 | 7 | 0.011666666666666667 | 1 | `ee91fb8e4ca446d6be9b3b465be95d74` |
| 9.2 | 9 | 9 | 0.015 | 2 | `7ae2e9dbc43743588c8f51897e79b6af` |
| 11.0 | 11 | 11 | 0.018333333333333333 | 2 | `1d61cbb759dc4df99e28dc537905c1e4` |
| 12.8 | 13 | 13 | 0.021666666666666667 | 2 | `a0ff49f2fa6a4208b602bf6005548a1c` |
| 14.2 | 14 | 14 | 0.023333333333333334 | 1 | `215ccd9bc00445a7b12f95f5435ef59d` |
| 16.0 | 16 | 16 | 0.02666666666666667 | 2 | `3a82e7e1cdcb48a9ae958dcfd72ceb3a` |
| 18.0 | 18 | 18 | 0.03 | 2 | `76221eb30c3f4066a6fa3ccfa43fcc7f` |
| 19.8 | 20 | 20 | 0.03333333333333333 | 2 | `da612d0c28ce48f28a5a55739c7fdefd` |
| 21.4 | 21 | 21 | 0.035 | 1 | `aa6f9cc1ffff46dbbf3a933b194911d0` |
| 23.2 | 23 | 23 | 0.03833333333333333 | 2 | `918602f7ce7a465685efaf787c82bb39` |
| 25.2 | 25 | 25 | 0.041666666666666664 | 2 | `6eff87cd11864ec2bad2f7a9ebfecd94` |
| 26.6 | 26 | 26 | 0.043333333333333335 | 1 | `9d9001583c8043069f015fe2fdeebd61` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 2 | `3b257b85aaec4279b23e12c6064f97de` |
| 30.0 | 30 | 30 | 0.05 | 2 | `2933512c73c94617be3cd44ec96e2fab` |
| 31.8 | 32 | 32 | 0.05333333333333334 | 2 | `b714efd931f94654aec935ad1d5212c7` |
| 33.4 | 33 | 33 | 0.055 | 1 | `0af2b3c98907466183f3d16949ea872f` |
| 35.2 | 35 | 35 | 0.058333333333333334 | 2 | `08ce79c97cf44173901579939ca0cfd9` |
| 36.8 | 37 | 37 | 0.06166666666666667 | 2 | `63329152b78b43e5b143eb3ca4f4dc3f` |
| 38.6 | 38 | 38 | 0.06333333333333334 | 1 | `48ca047e3de74dd98acfa6bcdd72359c` |
| 40.6 | 40 | 40 | 0.06666666666666667 | 2 | `86765869e70746aab2377c28aeed15e0` |
| 42.2 | 42 | 42 | 0.07 | 2 | `08ac93632c5648f9b16f0125aaa4c2de` |
| 43.8 | 44 | 44 | 0.07333333333333333 | 2 | `7fd04733459b495fbf8fb0aae1aa01f0` |
| 45.8 | 45 | 45 | 0.075 | 1 | `301918d0880a474dad2f3a53c3b023dc` |
| 47.2 | 47 | 47 | 0.07833333333333334 | 2 | `ab52e16127b74ac494ba405dcf17a2bb` |
| 48.8 | 49 | 49 | 0.08166666666666667 | 2 | `797a47faead941e0a35b3d70b7e9156e` |
| 50.4 | 50 | 50 | 0.08333333333333333 | 1 | `dbe7ee87b95a46bbaa08514774ddeec1` |
| 52.4 | 52 | 52 | 0.08666666666666667 | 2 | `d0e89080e9b5454ea546b803da3a370f` |
| 54.0 | 54 | 54 | 0.09 | 2 | `ac465343f02e4285b7f9157c25fca6ec` |
| 55.4 | 55 | 55 | 0.09166666666666666 | 1 | `ad5932a361d24d89b0b3ba5a295ad743` |
| 57.2 | 57 | 57 | 0.095 | 2 | `c78e34a736c04aa39b215ba8353bd2a5` |
| 59.0 | 59 | 59 | 0.09833333333333333 | 2 | `f1d9c13231514c969aec3e26757bbb10` |
| 60.6 | 60 | 60 | 0.1 | 1 | `cde15c3b7bb7470eaf3121fd1d4d266c` |
| 62.0 | 62 | 62 | 0.10333333333333333 | 2 | `ed42a7ee89f6404d8b2037b608fa8460` |
| 63.6 | 63 | 63 | 0.105 | 1 | `09b81b7ff1c340f094f79550e3acc3b8` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 2 | `ac2bf586c0d84f85b93ac78b6dab30f8` |
| 66.6 | 66 | 66 | 0.11 | 1 | `64f5859e87114334bbd2f11e66b9b062` |
| 68.2 | 68 | 68 | 0.11333333333333333 | 2 | `8435642078d64ea99080930a4d6847c4` |
| 70.2 | 70 | 70 | 0.11666666666666667 | 2 | `257e39461a234ac994cd4dac49446e44` |
| 71.8 | 71 | 71 | 0.11833333333333333 | 1 | `280e5d975298490090c27f2389468a54` |
| 73.4 | 73 | 73 | 0.12166666666666667 | 2 | `1d221671927c479d8a245172c4cca162` |
| 75.2 | 75 | 75 | 0.125 | 2 | `90f7ef2dcb73433682599e885d048d51` |
| 77.0 | 77 | 77 | 0.12833333333333333 | 2 | `fffb0006510e4bda86477d743cd06acc` |
| 79.0 | 79 | 79 | 0.13166666666666665 | 2 | `0b64c9e0b4ca41d88e2738c9e951228e` |
| 81.0 | 81 | 81 | 0.135 | 2 | `8ba97ab652fd430eb46729004b5c9847` |
| 82.6 | 82 | 82 | 0.13666666666666666 | 1 | `294f7c89f151441f88978f493153cd15` |
| 84.2 | 84 | 84 | 0.14 | 2 | `03cea487cca74a8b963826809a03533e` |
| 86.0 | 86 | 86 | 0.14333333333333334 | 2 | `9d4f7241f3b44ec2b35c27d69d24dd22` |
| 87.8 | 88 | 88 | 0.14666666666666667 | 2 | `7ea0380e1d6c44298fbf827e0f058bcc` |
| 89.4 | 89 | 89 | 0.14833333333333334 | 1 | `7c36d47c364a46939eec14e9f732f71e` |
| 90.8 | 91 | 91 | 0.15166666666666667 | 2 | `a130b344abaa4ee3a6e3f22979e84cd9` |
| 92.4 | 92 | 92 | 0.15333333333333332 | 1 | `f52aea1335e54250afaf5d3320d1d9f2` |
| 93.8 | 94 | 94 | 0.15666666666666668 | 2 | `a4891676c20946c796c98c2655c516d4` |
| 95.4 | 95 | 95 | 0.15833333333333333 | 1 | `1255cfeb37be43fcbd7b3689d3ab82a0` |
| 96.8 | 97 | 97 | 0.16166666666666665 | 2 | `d55f533689e84cce8a8b0d225c3569f1` |
| 98.4 | 98 | 98 | 0.16333333333333333 | 1 | `3d88693f5af34f95a9377ff942dfcca5` |
| 100.4 | 100 | 100 | 0.16666666666666666 | 2 | `d5fed47f26b741ab9e1d715c0519127f` |
| 102.0 | 102 | 102 | 0.17 | 2 | `e75f2ce08bbb4568bf98b036026ab2b0` |
| 103.4 | 103 | 103 | 0.17166666666666666 | 1 | `8c0bd711304e4f94a2d3cc34c8c76c25` |
| 105.2 | 105 | 105 | 0.175 | 2 | `c3e99f8627604b17b6e69ac140f73d45` |
| 107.0 | 107 | 107 | 0.17833333333333334 | 2 | `c1f8ae3690dd4db8b6fc36a37237065d` |
| 108.8 | 109 | 109 | 0.18166666666666667 | 2 | `3d30099edc98463791bcb1519d488ee1` |
| 110.4 | 110 | 110 | 0.18333333333333332 | 1 | `494f42e3b4b243aa8ce3a1d101bed0f5` |
| 112.2 | 110 | 110 | 0.18333333333333332 | 0 | `eb25f2b34e8346c3b7683d1c61cb0b42` |
| 113.8 | 110 | 110 | 0.18333333333333332 | 0 | `d5454f7ebfd3448e95c301c002c5413b` |
| 115.4 | 110 | 110 | 0.18333333333333332 | 0 | `0f5832a3e8d244228e92001e6e489a8a` |
| 117.0 | 110 | 110 | 0.18333333333333332 | 0 | `7f3761a7a3de41428101ad35e02bc9e9` |
| 118.8 | 110 | 110 | 0.18333333333333332 | 0 | `ccc215dc28f04b298e83e7debc9b1700` |
| 120.4 | 110 | 110 | 0.18333333333333332 | 0 | `9961db4b00e8421785017aedfaa8befe` |
| 122.4 | 110 | 110 | 0.18333333333333332 | 0 | `2b04a252b8d74599a95088d0dd4f29dc` |
| 124.2 | 110 | 110 | 0.18333333333333332 | 0 | `5b4add1138d042af9ed71a02895e3bd8` |
| 125.8 | 110 | 110 | 0.18333333333333332 | 0 | `e898b3c49df642438f697892c4852b9c` |
| 127.6 | 110 | 110 | 0.18333333333333332 | 0 | `403a77944d94498aa96b155365d8016b` |
| 129.0 | 110 | 110 | 0.18333333333333332 | 0 | `50b1eb97fcc348f18a048ec901957e60` |
| 130.8 | 110 | 110 | 0.18333333333333332 | 0 | `a1f3724388cd43de82958635f3abef0e` |
| 132.8 | 110 | 110 | 0.18333333333333332 | 0 | `39eea0fd22364bde85b04ae403f086b2` |
| 134.8 | 110 | 110 | 0.18333333333333332 | 0 | `db3f535383814bfbaf4cf0c75b8c5cd5` |
| 136.4 | 110 | 110 | 0.18333333333333332 | 0 | `4d27c39e9ee44fb5ad6b8721c43cd1c6` |
| 138.4 | 110 | 110 | 0.18333333333333332 | 0 | `b13e918a77264f2bb5398d48119807fa` |
| 140.4 | 110 | 110 | 0.18333333333333332 | 0 | `f2e517bc0f664f51a3c24f34ab283738` |
| 141.8 | 110 | 110 | 0.18333333333333332 | 0 | `280d74b09179410f9be3b750c3fd90f5` |
| 143.4 | 110 | 110 | 0.18333333333333332 | 0 | `94867b59b36c4b07b76f49c8a11ebd7c` |
| 145.2 | 110 | 110 | 0.18333333333333332 | 0 | `faf52146259d47a38913b9a4a165baae` |
| 147.0 | 110 | 110 | 0.18333333333333332 | 0 | `1761715dd018446db583d88d04a1beed` |
| 149.0 | 110 | 110 | 0.18333333333333332 | 0 | `c673a980c60a4c5da64b0183693f199e` |
| 150.4 | 110 | 110 | 0.18333333333333332 | 0 | `c799eb4652f34b8ca8ccc1d37c22e9a9` |
| 152.4 | 110 | 110 | 0.18333333333333332 | 0 | `7e9fe9608d374bc8b4eff7d6c941934a` |
| 154.2 | 110 | 110 | 0.18333333333333332 | 0 | `3bd9f662b9d141e88476cf79894122d9` |
| 156.2 | 110 | 110 | 0.18333333333333332 | 0 | `b5ae7080725143ee8ccd1ecfd0260da9` |
| 157.6 | 110 | 110 | 0.18333333333333332 | 0 | `84b6c70551104cbd99d95475937d514e` |
| 159.4 | 110 | 110 | 0.18333333333333332 | 0 | `851d3935b6e64b06b8ec632e2982dea4` |
| 161.4 | 110 | 110 | 0.18333333333333332 | 0 | `f5c1bf3c4cf047a5848add0b293b07c3` |
| 163.0 | 110 | 110 | 0.18333333333333332 | 0 | `669e0a04a3c8417d9076d55b3ac16085` |
| 164.6 | 110 | 110 | 0.18333333333333332 | 0 | `45567725438c492aad47cce6d1668b09` |
| 166.2 | 110 | 110 | 0.18333333333333332 | 0 | `f20136aaaf214562a490fa69e94bbd5c` |
| 168.2 | 110 | 110 | 0.18333333333333332 | 0 | `47719138579b4fe981ce1e36e164b7e0` |
| 170.2 | 110 | 110 | 0.18333333333333332 | 0 | `b9ad466a755c41ddac8baa9c92f89c61` |
| 172.0 | 110 | 110 | 0.18333333333333332 | 0 | `b21605b4b15643ac8354e3e18159305a` |
| 173.8 | 110 | 110 | 0.18333333333333332 | 0 | `18c8a539a1b442c0aa153322838a204d` |
| 175.8 | 110 | 110 | 0.18333333333333332 | 0 | `a18f650c99074f00b759beee5070b124` |
| 177.4 | 110 | 110 | 0.18333333333333332 | 0 | `73b8e634d239485295e60c8ec9744026` |
| 179.2 | 110 | 110 | 0.18333333333333332 | 0 | `46be9ec05613440287f1027e33050055` |
| 180.0 | 110 | 110 | 0.18333333333333332 | 0 | `adb83562331f42da8188bfc1d1c243af` |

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
| CPU | 679 | 0.11163718700893714 / 0.134270092996303 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 116 | 0 / 0 | 877 | 2 | 46.0 | 0 |
| 30.0–60.0 | 113 | 0 / 0 | 153 | 1 | -13.0 | 0 |
| 60.0–90.0 | 106 | 0 / 0 | 50 | 0 | 33.0 | 0 |
| 90.0–120.0 | 114 | 0 / 0 | 50 | 1 | -39.0 | 0 |
| 120.0–150.0 | 116 | 0 / 0 | 6 | 0 | 5.0 | 0 |
| 150.0–180.0 | 114 | 0 / 0 | 2760 | 6 | 12.0 | 0 |
| 180.0–180.2934503419965 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b241ae2d96cd463dacab26a5bf020ec0` |
| 1.4 | 0 | 0 | 0.0 | 0 | `6cba34ea25754f68ac36e158599663e0` |
| 2.6 | 0 | 0 | 0.0 | 0 | `95bd8d5fe95745d791e2e32e663bb39f` |
| 4.0 | 7 | 7 | 0.008962868117797696 | 7 | `db3770319dfb427e88daf36685500a9a` |
| 5.0 | 13 | 13 | 0.016645326504481434 | 6 | `76c698fdf6714720a06e70107933a4e0` |
| 6.2 | 20 | 20 | 0.02560819462227913 | 7 | `6b20875a2fa547469eee58d430adfc9b` |
| 7.2 | 26 | 26 | 0.03329065300896287 | 6 | `fcdee0b652ab4c729dacdce9680e557a` |
| 8.2 | 32 | 32 | 0.040973111395646605 | 6 | `203af58e94264ebea4023c2e3fd1c476` |
| 9.2 | 39 | 39 | 0.0499359795134443 | 7 | `9d92987e60bf4da5857fa1b04289c265` |
| 10.4 | 45 | 45 | 0.05761843790012804 | 6 | `d6879a84c22e40478a16deae1d7fd73e` |
| 11.4 | 46 | 46 | 0.058898847631242 | 1 | `a3ff91c0ed464e1bb6a76e0e1e8be6ef` |
| 12.4 | 46 | 46 | 0.058898847631242 | 0 | `65cac2351ce54c399405edf7d10698c1` |
| 13.6 | 3 | 46 | 0.058898847631242 | -43 | `7eb4e47f7fdc4b84bc23c2b5ceb990d6` |
| 14.6 | 9 | 46 | 0.058898847631242 | 6 | `7f2fa7e0be5f43bcad0e60b795d8e739` |
| 15.6 | 15 | 46 | 0.058898847631242 | 6 | `8a41d4be4ca048a780bf74f281ca87c7` |
| 16.8 | 22 | 46 | 0.058898847631242 | 7 | `93a5498a7ca249599ccd98bd8a041686` |
| 17.8 | 28 | 46 | 0.058898847631242 | 6 | `99b7873af72442d9a5918e2599765e7f` |
| 18.8 | 34 | 46 | 0.058898847631242 | 6 | `9ab1927de0e24e7ba9af9adee4000284` |
| 20.2 | 43 | 46 | 0.058898847631242 | 9 | `baf3e44ef5414e76abd93ddbd8a590fc` |
| 21.2 | 46 | 46 | 0.058898847631242 | 3 | `a2020877b1244922aba32c3482fd901f` |
| 22.4 | 3 | 46 | 0.058898847631242 | -43 | `6bbb93abf4164812b242a99aff259aca` |
| 23.4 | 9 | 46 | 0.058898847631242 | 6 | `0c60f0368929403f86d48dfc448a13a1` |
| 24.4 | 15 | 46 | 0.058898847631242 | 6 | `335b4c0edb9946248a4c8466c2e0276f` |
| 25.8 | 23 | 46 | 0.058898847631242 | 8 | `6a6f1be95cf344728c9000d49ee4e9f4` |
| 26.8 | 29 | 46 | 0.058898847631242 | 6 | `d7299b9532bd4c97b028ab85744e6441` |
| 27.8 | 37 | 46 | 0.058898847631242 | 8 | `391be4642ce8430f9a03e17e0b96bd49` |
| 29.0 | 43 | 46 | 0.058898847631242 | 6 | `a206b0d90e6b44e7b4b19ffd9e1e7d27` |
| 30.0 | 46 | 46 | 0.058898847631242 | 3 | `0f0dfb3d8c5641429c11d32e884bd00a` |
| 31.2 | 1 | 46 | 0.058898847631242 | -45 | `947afbdf1d86416183581c582801d394` |
| 32.4 | 7 | 46 | 0.058898847631242 | 6 | `ce0bfffdb2da41528c8420e7e75832bc` |
| 33.4 | 13 | 46 | 0.058898847631242 | 6 | `d8eaae8ea0ae416d9550b4f227466b84` |
| 34.6 | 20 | 46 | 0.058898847631242 | 7 | `d64bf64c66004f16a3a847fd0ab06890` |
| 35.8 | 27 | 46 | 0.058898847631242 | 7 | `c1aaf69fc80b453abc246cf746c5ddb3` |
| 36.8 | 33 | 46 | 0.058898847631242 | 6 | `f51ff1f37c5e4e99b2edea54a45376d0` |
| 37.8 | 39 | 46 | 0.058898847631242 | 6 | `fc39b3b9790e40e8a57dcc9dc601ed83` |
| 39.0 | 46 | 46 | 0.058898847631242 | 7 | `5f2caa09878847248465e39e8941788a` |
| 40.2 | 46 | 46 | 0.058898847631242 | 0 | `7230a7997665480791eb425173a5da63` |
| 41.2 | 46 | 46 | 0.058898847631242 | 0 | `5f65be05d7814683aa03d6ee4e007dfa` |
| 42.2 | 46 | 46 | 0.058898847631242 | 0 | `a74236c6d88b4539a39c6581ba47edca` |
| 43.4 | 46 | 46 | 0.058898847631242 | 0 | `f939d20a687a4aab9e5b9ceec56c9851` |
| 44.4 | 5 | 46 | 0.058898847631242 | -41 | `ac5e2f7d816f4ee39037e9b2e6c99869` |
| 45.4 | 11 | 46 | 0.058898847631242 | 6 | `76f36baa232a48dabfd13728801a100d` |
| 46.4 | 18 | 46 | 0.058898847631242 | 7 | `74248213ebbf46bfbd872fe8b36d55ee` |
| 47.6 | 24 | 46 | 0.058898847631242 | 6 | `df82549d4d204a73b7604303c8f6e7ef` |
| 48.6 | 30 | 46 | 0.058898847631242 | 6 | `6046e718ea3145d6849c11173eb3c7a6` |
| 49.6 | 36 | 46 | 0.058898847631242 | 6 | `b9f3c74dba0a41f5b106a5c43e021735` |
| 50.8 | 43 | 46 | 0.058898847631242 | 7 | `0ed95afdc28744cc97e6c43108825eaf` |
| 51.8 | 43 | 46 | 0.058898847631242 | 0 | `5078000ff4864457ba57c6b70edec062` |
| 53.0 | 43 | 46 | 0.058898847631242 | 0 | `90ca83c8f68948ecbd4fe4aaedcfe887` |
| 54.0 | 43 | 46 | 0.058898847631242 | 0 | `fa63c67a45a346b2a2da966ed91604e1` |
| 55.0 | 4 | 46 | 0.058898847631242 | -39 | `a8ea1f1c94f848cba0598d2cc0303f19` |
| 56.2 | 11 | 46 | 0.058898847631242 | 7 | `1c2395d3c5b044e680edf34abea23ccf` |
| 57.2 | 17 | 46 | 0.058898847631242 | 6 | `7f0d1e3447584ebc852d204cabd90d2f` |
| 58.2 | 23 | 46 | 0.058898847631242 | 6 | `013b38e240f24798ab87d2277042e0b1` |
| 59.4 | 30 | 46 | 0.058898847631242 | 7 | `a9a662390878414891adc830847409eb` |
| 60.4 | 36 | 46 | 0.058898847631242 | 6 | `aa9cc4821d3645319c89cc347e485151` |
| 61.4 | 42 | 46 | 0.058898847631242 | 6 | `b240d6e00f204c4bb2ae6207edd6980f` |
| 62.4 | 42 | 46 | 0.058898847631242 | 0 | `56c7e0bac1ad4ddfb8938511c91a718a` |
| 63.6 | 2 | 46 | 0.058898847631242 | -40 | `09995e9962ef4bfbaf613f5242bcdabc` |
| 64.6 | 8 | 46 | 0.058898847631242 | 6 | `0957cf60482544a6977a4242752aeb6c` |
| 65.8 | 15 | 46 | 0.058898847631242 | 7 | `6fe51ab2bfff480b8fcc73580649da31` |
| 66.8 | 21 | 46 | 0.058898847631242 | 6 | `7ce9355d13d04087842850f37c386561` |
| 67.8 | 27 | 46 | 0.058898847631242 | 6 | `5bb1d4c9cb6a497e8391d350cc9f7974` |
| 69.2 | 35 | 46 | 0.058898847631242 | 8 | `21dfaafd9ebe49dd9cd035ff09855466` |
| 70.2 | 41 | 46 | 0.058898847631242 | 6 | `297d7808323e4d90b6da8afc7f263abd` |
| 71.4 | 44 | 46 | 0.058898847631242 | 3 | `3e2e9b74434b4c6bafb1ec6ef96c4ba8` |
| 72.8 | 44 | 46 | 0.058898847631242 | 0 | `fbe79a0b1c6b44818d859d658e801d7b` |
| 73.8 | 44 | 46 | 0.058898847631242 | 0 | `8880306bbcec4a05abd18b9c86db3c3c` |
| 74.8 | 44 | 46 | 0.058898847631242 | 0 | `c9de9cacda2a4eb7abc232f136967133` |
| 75.8 | 44 | 46 | 0.058898847631242 | 0 | `d14adfd5e9204d0e8cbb4906d2f0a51a` |
| 77.2 | 2 | 46 | 0.058898847631242 | -42 | `ee93daa7052d44dd8feb60266d327cfe` |
| 78.2 | 8 | 46 | 0.058898847631242 | 6 | `1c02f5792f8a4a67a7ce1ec17810e3a1` |
| 79.2 | 14 | 46 | 0.058898847631242 | 6 | `3ab43fa26fec407993097a6c1feb831e` |
| 80.4 | 22 | 46 | 0.058898847631242 | 8 | `dfb939eb574e48439547438790a196d2` |
| 81.6 | 29 | 46 | 0.058898847631242 | 7 | `3a0e8367f5df42509d9d80e877baa685` |
| 82.8 | 35 | 46 | 0.058898847631242 | 6 | `12d166e93cea459aba0a36f53000a75c` |
| 83.8 | 41 | 46 | 0.058898847631242 | 6 | `e5c9deb37a5c4f36a5bf5ccf0eac043d` |
| 85.0 | 49 | 49 | 0.06274007682458387 | 8 | `a17b6c041ff24e04aee9a47f82d27f70` |
| 86.2 | 56 | 56 | 0.07170294494238157 | 7 | `31085e99b1b6492fbfa9c09652d75008` |
| 87.2 | 62 | 62 | 0.0793854033290653 | 6 | `0443a3f181744b64887cc136828069de` |
| 88.4 | 63 | 63 | 0.08066581306017925 | 1 | `46a439eaa06f4603849ad7992433da79` |
| 89.6 | 63 | 63 | 0.08066581306017925 | 0 | `75993cf31f7c4b62b7e8b33e3d40ad61` |
| 90.6 | 5 | 63 | 0.08066581306017925 | -58 | `0e8be0641a24429eb2e5f8dd4dfd0f41` |
| 91.8 | 13 | 63 | 0.08066581306017925 | 8 | `e7064f75ba14438094a6f4cd05f5d7f9` |
| 92.8 | 19 | 63 | 0.08066581306017925 | 6 | `3e488b270c374b0f81f61e547d291b88` |
| 93.8 | 25 | 63 | 0.08066581306017925 | 6 | `53c7ff562ff34f29bf461adda0c615fb` |
| 95.0 | 32 | 63 | 0.08066581306017925 | 7 | `c91cf5d33995446883454907c2963d7e` |
| 96.0 | 38 | 63 | 0.08066581306017925 | 6 | `8b9f055871b84958bb2a69a90bf367f3` |
| 97.0 | 44 | 63 | 0.08066581306017925 | 6 | `4e850e5d91014f2eb27b8d4aa8682b31` |
| 98.2 | 51 | 63 | 0.08066581306017925 | 7 | `d9b21187bb11476288b9b9ba45522280` |
| 99.2 | 57 | 63 | 0.08066581306017925 | 6 | `cb62466ae2f24541b6a308584c11576b` |
| 100.2 | 62 | 63 | 0.08066581306017925 | 5 | `f0be20fde5714913ae1182ddd92cc5b6` |
| 101.4 | 62 | 63 | 0.08066581306017925 | 0 | `86b460587a024d7ea73a77bcb68c70c7` |
| 102.4 | 4 | 63 | 0.08066581306017925 | -58 | `609250fb95ca44ca8ff93dbc4425e3ea` |
| 103.4 | 10 | 63 | 0.08066581306017925 | 6 | `84111253a7134973bb1fe69b41765702` |
| 104.6 | 17 | 63 | 0.08066581306017925 | 7 | `0ea6cbb8309b4efc94f39730cd1012dc` |
| 105.8 | 24 | 63 | 0.08066581306017925 | 7 | `835f4c8420a6464c8f99fbb2a65e4dbd` |
| 106.8 | 30 | 63 | 0.08066581306017925 | 6 | `8ea596b52f9c48f7bedcaa227f1adf03` |
| 107.8 | 36 | 63 | 0.08066581306017925 | 6 | `3a4089ed049748aea6579146ee7835ad` |
| 109.0 | 40 | 63 | 0.08066581306017925 | 4 | `52bf133e4bef4bd3b84a532436d8dc84` |
| 110.0 | 40 | 63 | 0.08066581306017925 | 0 | `735120c763594e2d8bf1f49191a73c3c` |
| 111.0 | 40 | 63 | 0.08066581306017925 | 0 | `66ccb3cdfd014fe585dff1705f461e4a` |
| 112.0 | 40 | 63 | 0.08066581306017925 | 0 | `f389087dd9b942cfb0b5895b3ad6771d` |
| 113.2 | 40 | 63 | 0.08066581306017925 | 0 | `6c68ae16c09544a5a2b2bbe4447ca085` |
| 114.2 | 40 | 63 | 0.08066581306017925 | 0 | `4f691920e45b43d8bfd4591ff625c17a` |
| 115.2 | 40 | 63 | 0.08066581306017925 | 0 | `5600a73b678845a194fae8c2c26292ba` |
| 116.4 | 5 | 63 | 0.08066581306017925 | -35 | `76561da7dbeb4b47975cd309d25fe880` |
| 117.4 | 11 | 63 | 0.08066581306017925 | 6 | `eb7539d286714dcb96b04afab6699d70` |
| 118.4 | 17 | 63 | 0.08066581306017925 | 6 | `99414f591bea494abbe9d2fc2fc7a97d` |
| 119.6 | 24 | 63 | 0.08066581306017925 | 7 | `b3682c95bccd4e38b18d1f0cd0cc2467` |
| 120.6 | 30 | 63 | 0.08066581306017925 | 6 | `ef67ba799b26477592fc095f6a7ceb06` |
| 121.6 | 36 | 63 | 0.08066581306017925 | 6 | `ba4954b2d37147198b5f1ff06329c800` |
| 122.6 | 43 | 63 | 0.08066581306017925 | 7 | `7019a9e853114a5ba939f3d7fdedc277` |
| 123.8 | 1 | 63 | 0.08066581306017925 | -42 | `7138e5806f3b493f8dad3b7048f3180b` |
| 124.8 | 7 | 63 | 0.08066581306017925 | 6 | `13f367dd1e214df8b09787c0a6dfba91` |
| 125.8 | 13 | 63 | 0.08066581306017925 | 6 | `7a1b4d9e37f748e8b80a856863c9666c` |
| 127.0 | 20 | 63 | 0.08066581306017925 | 7 | `8460c3d299cb4161bc89b8ea2736aae6` |
| 128.0 | 26 | 63 | 0.08066581306017925 | 6 | `dd23afee6e924389808815bd31adf544` |
| 129.0 | 32 | 63 | 0.08066581306017925 | 6 | `c61cbbf160b54fd38b9e28e81ae8cfe1` |
| 130.2 | 39 | 63 | 0.08066581306017925 | 7 | `84eeb8c6d7074fb28f757140719d7889` |
| 131.4 | 46 | 63 | 0.08066581306017925 | 7 | `e474be724e044981915c9f6b65f55b17` |
| 132.4 | 46 | 63 | 0.08066581306017925 | 0 | `a01b60590fe34870b631bd0bd706dd5f` |
| 133.4 | 46 | 63 | 0.08066581306017925 | 0 | `3d86123536cc4062b97f7e064656ee41` |
| 134.6 | 46 | 63 | 0.08066581306017925 | 0 | `572a3a4ee24e41cea5b7b59f177e9a12` |
| 135.6 | 4 | 63 | 0.08066581306017925 | -42 | `6c30f2c59fe940eebdffaa3305632ab3` |
| 136.6 | 10 | 63 | 0.08066581306017925 | 6 | `4c10949d2b7440679ca688f3e9cbc74c` |
| 137.6 | 17 | 63 | 0.08066581306017925 | 7 | `308f6e44e2ce41b791e72fa23a790555` |
| 138.8 | 23 | 63 | 0.08066581306017925 | 6 | `75554f31103c4993b2a72fd2355a42be` |
| 139.8 | 29 | 63 | 0.08066581306017925 | 6 | `aafa89ac9f44431eaf01aca62535b42d` |
| 140.8 | 35 | 63 | 0.08066581306017925 | 6 | `f87bcb8d7f1e4c8ca2d8fbc77bddf458` |
| 142.0 | 43 | 63 | 0.08066581306017925 | 8 | `217e77665f54470da4216a9f81ae8c44` |
| 143.0 | 46 | 63 | 0.08066581306017925 | 3 | `d3b4478f86184da780a983f198b3ee74` |
| 144.2 | 46 | 63 | 0.08066581306017925 | 0 | `e30470a63f064abba2410834e4497964` |
| 145.2 | 4 | 63 | 0.08066581306017925 | -42 | `8a2c1dda0b5345a79018ab15f5692853` |
| 146.2 | 10 | 63 | 0.08066581306017925 | 6 | `3f33c7319948436dac699235a4ca18ab` |
| 147.2 | 17 | 63 | 0.08066581306017925 | 7 | `b277526454d741df8b0876fd24b3bacc` |
| 148.4 | 23 | 63 | 0.08066581306017925 | 6 | `ce315721d63e406595a500940263db38` |
| 149.4 | 29 | 63 | 0.08066581306017925 | 6 | `048efd6775144369860739b6df82d721` |
| 150.4 | 35 | 63 | 0.08066581306017925 | 6 | `4827500bcc134117a126379747a32475` |
| 151.6 | 43 | 63 | 0.08066581306017925 | 8 | `af3e647ddf8d41cfa0464a650b00656b` |
| 152.6 | 46 | 63 | 0.08066581306017925 | 3 | `71bdbceddfc24dcea74ef5571d0d006c` |
| 153.8 | 46 | 63 | 0.08066581306017925 | 0 | `37e2674114eb4fb2aa8b264ad544acd2` |
| 154.8 | 4 | 63 | 0.08066581306017925 | -42 | `0356412abe2f465191a126aca62373fc` |
| 155.8 | 10 | 63 | 0.08066581306017925 | 6 | `d005a87b87484135acd229b4bd3d5c89` |
| 156.8 | 17 | 63 | 0.08066581306017925 | 7 | `368ffdb8a4064b86af0f55b425deaae3` |
| 158.0 | 25 | 63 | 0.08066581306017925 | 8 | `b0b4dbf946c6403ca16cb6a6d2411fb9` |
| 159.4 | 32 | 63 | 0.08066581306017925 | 7 | `dd5d8a07577641d389a2a753fef5676a` |
| 160.4 | 38 | 63 | 0.08066581306017925 | 6 | `06057a329d484858b2b8b4fe1aa8f412` |
| 161.6 | 45 | 63 | 0.08066581306017925 | 7 | `9b4e061e3af64dc8b5e477a3de4d8413` |
| 162.6 | 46 | 63 | 0.08066581306017925 | 1 | `18065a593da0427e93cb3292ea0d1e95` |
| 163.6 | 1 | 63 | 0.08066581306017925 | -45 | `4b74f2ee21e44df19d15196c2db09346` |
| 164.8 | 8 | 63 | 0.08066581306017925 | 7 | `7f7a2cdac51d4379b0f9f4bf93fd7255` |
| 165.8 | 14 | 63 | 0.08066581306017925 | 6 | `4244954906bb4196b6582af0fbdd9a27` |
| 166.8 | 20 | 63 | 0.08066581306017925 | 6 | `c2359c3c96ad42459f4bde27a5a28f1a` |
| 168.0 | 29 | 63 | 0.08066581306017925 | 9 | `e5f406719b31432fb89f50aad2c556c8` |
| 169.6 | 37 | 63 | 0.08066581306017925 | 8 | `ff976bcb04fe439a87d91f9637ce001f` |
| 170.6 | 43 | 63 | 0.08066581306017925 | 6 | `e77dd41a4f9d47ac81aa771ae7806280` |
| 171.8 | 46 | 63 | 0.08066581306017925 | 3 | `cf6851a894314dca82911ba9cc30a7bb` |
| 172.8 | 46 | 63 | 0.08066581306017925 | 0 | `f0f1f4c57da444f5a5ed25b95b77f862` |
| 173.8 | 5 | 63 | 0.08066581306017925 | -41 | `9f72524a90f2467fbb5b2437aa4c718d` |
| 174.8 | 13 | 63 | 0.08066581306017925 | 8 | `bad8dcfb0228454c91674ee98f6acb55` |
| 176.2 | 20 | 63 | 0.08066581306017925 | 7 | `6b16eba03c4445ffb6d580510b48153c` |
| 177.2 | 26 | 63 | 0.08066581306017925 | 6 | `0bbc955526d245b28438dae47288e4a8` |
| 178.4 | 33 | 63 | 0.08066581306017925 | 7 | `9d4adfd28343409b8fdd42bbfa7eb02a` |
| 179.8 | 41 | 63 | 0.08066581306017925 | 8 | `383a04ced4894ddab9aed507e2b1111d` |
| 180.0 | 41 | 63 | 0.08066581306017925 | 0 | `571eafef5c964608aa152baa7aa0394e` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 260 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 177 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 290 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 136 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=260.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=177.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=290.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=136.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_180_seed67_force15_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **1.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab1c8967be40471b851a32bc36acab16
- **2.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: aa6c571dd06d45e28aa4c91d6c227946
- **2.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc0dc9078c1b4a408271c85e02c205f9
- **2.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 3.0s; refs: f7ba5ad4e7514f8ca2a6de6fc529392c, 53a76a72be6a48b299c759b8d1c40c22
- **3.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: c12fffc8c02c43e2a98b071e2100081c
- **3.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1631db23c937482b82143080e3394acc
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 632c28e9740d4078b75bb43e6d91f50e
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: da937d95f3ae4ebea2ba94a1e321ba7b
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 552}, {"buttons": [], "duration_ms":; visual=unclear; refs: 788754f1cc364348a8da34688da510d6
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4217547d050246d385925b4f49c228d3
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0e499c0762a42939f0228efbbe86463
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 75fba0ef101244c1ae9df6f8e0d0b194
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbb458ee536c47afa082cfe526392926
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bb45896340b40d5a632dd87f47ed94c
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 819, "y": 554}, {"buttons": ["left"], "d; visual=unclear; refs: b17af021faca4c4cb59a7f752f4cf07f
- **8.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [819, 558], "release_at_end": false, "star; refs: 5e4336e3b6fc4b75b260be488d9987e7
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 554}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 8.8s; refs: 86597fe7bca14bd884c39fc76cddf141, bc1e623e1fa44d4bb5a853f5cf8c07f9
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bf9c3cd4eb24204bcfb85aec49da8d2
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d782e09d4d54f7cbbca4b6e875092a2
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 615}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c265052381d482cb9da320e656fe2b5
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 614}, {"buttons": [], "duration_ms":; visual=unclear; refs: cad46f8fd1ab4df48191189087c1ed05
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 615}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6e742327cf34f5096f9c0b45619aea9
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2e0c854cae74ec4a9e66efdf5403023
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3671b9fe52c54e269a57db43c3b185ae
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 852, "y": 617}, {"buttons": ["left"], "d; visual=unclear; refs: 398631c3863441d98d3cc0dfe574af0a
- **12.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [852, 617], "release_at_end": false, "star; refs: 2270a3bae0244104bd45acf593bcde8b
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3498e5a53fcb4108b486d17e386ea121
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 613}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59cbcf78ddc24df19eaf25be14e657a4
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 606}, {"buttons": [], "duration_ms":; visual=unclear; refs: de89445096584f0786266da5fcfcd85a
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 841, "y": 570}, {"buttons": [], "duration_m; visual=unclear; refs: 2d2af736393742bbb57af2912567486a
- **14.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [841, 566], "release_at_end": false, "start_f; refs: 10bdce9f42c14133a6cd94b9571878fb
- **15.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a8189ba7397542ea9cde450407f94088
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 841, "y": 567}, {"buttons": [], "duration_m; visual=unclear; refs: 930883793ffc4b41be6dc730df82af27
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5ecc2e8d46142038a531108da59b959
- **15.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 200a674a04ca4b0abfafd913b394f3bf
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 841, "y": 563}, {"buttons": [], "durat; visual=unclear; refs: 4924bcafd67c4336a2d31309f6990a24
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 096613221a554208b253caea2fc41bd1
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 841, "y": 560}, {"buttons": [], "duration_m; visual=unclear; refs: 323420da7a0243f39847850ef0545e66
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 841, "y": 553}, {"buttons": [], "duration_m; visual=unclear; refs: 597277bd82ed434d90a2f8bc9f807be5
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 838, "y": 552}, {"buttons": [], "duration_m; visual=unclear; refs: c0f7266e0fd54fedaa67189a82a2c942
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 819, "y": 552}, {"buttons": [], "duration_m; visual=unclear; refs: 7f1869ab1ea04c8e8e64c37c99fcc882
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 804, "y": 587}, {"buttons": [], "duration_m; visual=unclear; refs: 4ee3203e03a1406bbf431cba1bffac9a
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 860, "y": 599}, {"buttons": [], "duration_m; visual=unclear; refs: 8a3a82c766af4b4db4199117e6d7d59c
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 860, "y": 571}, {"buttons": [], "duration_m; visual=unclear; refs: 9cac48c84e8b4f5e929b7d100ff3ff89
- **19.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3b7858eda48d4d14a82f0378bd859205
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 836, "y": 564}, {"buttons": [], "duration_m; visual=unclear; refs: aa4c553a3db8488da10d64490e422249
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83ddc50999464fd3ba87cdf6c9642962
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 720, "y": 535}, {"buttons": ["left"], "d; visual=unclear; refs: d0c8139f0b59464c8555c7871e26800e
- **20.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [720, 539], "release_at_end": false, "star; refs: e07292dbc5eb416d875228d8dbf8c427
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 720, "y": 536}, {"buttons": ["left"], "d; visual=unclear; refs: 819f809e15ec480990240fbac84e5fea
- **21.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 83540472a7f54e5b9a0be36313ee41f1
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 720, "y": 537}, {"buttons": ["left"],; visual=unclear; refs: dc337f0e84bc446d920747514133194b
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 066b0de760e5436b9a51e8ed3ed1aabc
- **22.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b35e3fb1a84349e3883e90100e8edbbb
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 716, "y": 540}, {"buttons": ["left"],; visual=unclear; refs: 14b82e25ac7640679789fbd90b1b0d45
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d93e7bffc5d748f08c48b33ff4273552
- **22.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: def59c20e6c14db9ba2628229bbf5df0
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 715, "y": 540}, {"buttons": ["left"],; visual=unclear; refs: 068b3c30969549748ad62082a5b9f87d
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5396eba8c3894d33baba2471bff3c773
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 715, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: 449be7f2a33c41409dfda4d03e5b6e13
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 715, "y": 540}, {"buttons": [], "duratio; visual=unclear; refs: 63e2758febc8461eb68da68abcb6fb4a
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37427546a8884e0ebe36f31346e68a5a
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2816b2a41bc434188c093b0422daf32
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 713, "y": 537}, {"buttons": ["left"], "d; visual=unclear; refs: e53ea746eb584adab9d20cdfa2312b0c
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 710, "y": 537}, {"buttons": ["left"], "d; visual=unclear; refs: 43580aefc8d24b8e8a3ea1c85fe1ec72
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 704, "y": 537}, {"buttons": ["left"], "d; visual=unclear; refs: 6364f1bdc3db4e12af0dac2298d3604d
- **26.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6d5c4efb7a494040a9e22af6ca46fa45
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 697, "y": 537}, {"buttons": ["left"],; visual=unclear; refs: b610fff4baa84e0191bbd364e642c6ed
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 187dac450f1c4495933dda4efcbcbfa1
- **26.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 663185d5ad18463b92f88ca352e65946
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 693, "y": 537}, {"buttons": ["left"],; visual=unclear; refs: 65dbd30df302472fa2c0b0613b16fc66
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8ba1c8484914490bc161ec7c80e8aff
- **28.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 560, "steps": [{"but; refs: 4bef255893264168a1921f9067605053
- **28.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 557ef80b767f486abbb0ca8f9024be66
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:568; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 675, "y": 537}, {"buttons": ["left"], "d; visual=unclear; refs: e6cadd9f26a243c6918078d03c28e35a
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6972685747e24fd8a3afe937f644ec3b
- **29.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b802bd4dc954441d911a6ee30a66262c
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 667, "y": 533}, {"buttons": ["left"],; visual=unclear; refs: 4e8d94520d6748a59b8cc3bc215656cd
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 923ce503f87840bf9a0d0bb20b7de385
- **29.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 33bfa39992cd4754abb74ada52de2be7
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:592; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 660, "y": 530}, {"buttons": ["left"],; visual=unclear; refs: 4621e1cc297e4ff99d1edc57a42e0ad8
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9cc75b2d8834cc7bec963c77b1d558d
- **30.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 533475d1299b4b18a7ee8580e00c1ebe
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 649, "y": 526}, {"buttons": ["left"],; visual=unclear; refs: 9c0b0989ef8e4ffab301f400df210acd
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 653e97e7c80c48e78f86c0722e13a82d
- **30.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6a3a66777e1d4600bc86822f66677e68
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 642, "y": 522}, {"buttons": ["left"],; visual=unclear; refs: 91ab1134bcb24e71bc367b8293efdf83
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f53f77ac3dbe4df1ac4743575c531d26
- **31.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f15fd7046b547c98492af7fa5a3e627
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:628; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 631, "y": 518}, {"buttons": ["left"],; visual=unclear; refs: 49b16c343c8640858ef117cce8d8fb93
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27f560f4d12e4a93a40f0b2a4a07eb83
- **32.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9b086eefc8d44349a2582794f26fb136
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 620, "y": 515}, {"buttons": ["left"],; visual=unclear; refs: 7820a3bcdf374a1780cfa308d4ec66f8
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5dbe151eb0234373930d354acdd75519
- **32.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8f014a54326641ad9b5862e0009a1fd2
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:652; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 608, "y": 515}, {"buttons": ["left"],; visual=unclear; refs: 64974d35261346e48252596b71fd1060
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f72b291a325f4095b7de362d9565fc8d
- **33.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 86d9ac4c7e1e4c2bb1502229ceff1b03
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 594, "y": 518}, {"buttons": ["left"],; visual=unclear; refs: d91fbc48942d403baf58964325ef3646
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ec252ecbff3479c98c7b37beb31055d
- **33.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 033b4e04bc46418f881ecea1f2481ffa
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:676; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 586, "y": 521}, {"buttons": ["left"],; visual=unclear; refs: 7f84dd86cae748e980f93530cf8f2fce
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c0c99a8d0324e01a360d59fe0008f49
- **34.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 968aecce72f5428ebf14d0062d6a5052
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:688; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 578, "y": 528}, {"buttons": ["left"],; visual=unclear; refs: 58cf5419eee14b6eacf6e81d49ba5485
- **34.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eeffd29baed94638af85ba33967d2bfa
- **35.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8be0bc05d6124554b015236afebe2060
- **35.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:700; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 571, "y": 534}, {"buttons": ["left"],; visual=unclear; refs: 69e48a9eebb74a528d982451a8bca842
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce97ae5d707e42c3b9a1b22accaa0613
- **35.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d1b07ecffb4b4d8fb22800e73b6c7322
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:712; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 565, "y": 537}, {"buttons": ["left"],; visual=unclear; refs: 0bdd7163a9cf407694d765d271466243
- **35.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45dfb999d3934e82875e448491bba6ca
- **36.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7f622e204d6248409ebd0b43fe186e3f
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 561, "y": 537}, {"buttons": ["left"],; visual=unclear; refs: 8b7643c2e70043a0a50c8b11c13c5657
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec579590f24d45578f7402f416e49df2
- **37.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 756, "steps": [{"; refs: 848c9d5889d445fb8605681317d5827d
- **37.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3896fbd5f2ae4d24b70e2c3b84b57b27
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 561, "y": 544}, {"buttons": [], "duration_m; visual=unclear; refs: a11634ac512649978e65a071f163dec9
- **38.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aeb971d168964642825e77e7a25337f4
- **38.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: effe400076634753b0ac77bdcba4569c
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 593, "y": 573}, {"buttons": [], "duration_m; visual=unclear; refs: 7bd9629e83ba4fd987a194f2e71df559
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d14755a14b6454ab32b6b78b16a6dd8
- **39.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c458b6e16f064d99ac49b7288d5f8d8d
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 661, "y": 565}, {"buttons": [], "duration_m; visual=unclear; refs: 3b75d94462bb43d7a67822dc5988a4dc
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81b92d16e608436e947e788e99a89f83
- **39.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c6b2ba87e7eb4b29a02e45c7ff2a6456
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 669, "y": 532}, {"buttons": [], "duration_m; visual=unclear; refs: 03ed5a9e7d9346fa89ae0c3978114612
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 026b3393fe7340d2b1910c696245b491
- **40.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2bb1185e6ae6498996489cb32289be19
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 659, "y": 549}, {"buttons": ["left"],; visual=unclear; refs: 01d8d8e859194eb1aff8612c3b0a44ac
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 703cd7b0dd374c9f905e894c4448267f
- **41.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8cb185b3f7e64f4ab4cf0fe1331a7f2d
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 656, "y": 556}, {"buttons": ["left"], "d; visual=unclear; refs: 5b96dc66a7e54e52a4d95104336e9686
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3a08ac2b33642f0a06057b07db7c939
- **41.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 24994d945f704e72be4041ffdf5c5b33
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:832; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 656, "y": 556}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 42.2s; refs: 8e7ba811fc76404c939705b1f4ea84f9, f998b91c445a45219f6191fe2648f3b7
- **41.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16934694632b4bbf9e78e001ab758de4
- **42.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6d923684a4c94ccfa7c3736c63473b06
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94496eef341a45879c0bfecc9bc5c4fa
- **42.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2f57da3efa314088a8f544fedd5a4e0e
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:856; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 649, "y": 556}, {"buttons": ["left"],; visual=unclear; refs: fabe0a8bffae490db110547dc266a89b
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9a94ab6512e4196b9e2899fcba64479
- **43.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee19b14352584d278aa85d7a1401a54d
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 635, "y": 556}, {"buttons": ["left"],; visual=unclear; refs: e4851f8a7eed4cdaa2aae1a7cc8ec1c2
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d6a3be1d1844125abf7f0c1b643afaf
- **44.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 71dfb5aed814469cb32894ed51928a51
- **44.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:880; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 617, "y": 555}, {"buttons": ["left"],; visual=unclear; refs: 0c0f3d39a95b40fea0ac6877bf3f4cf8
- **44.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffdf439f42924f81aa4a60386e6059a2
- **44.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41e14fe905b143d5b581e55f3f18064e
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 605, "y": 555}, {"buttons": ["left"],; visual=unclear; refs: 622c91cae735427f9d5419993d8c85ef
- **44.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b85a4dbf0321471f94f424154c4ad41a
- **45.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9471bcc4fa2444e58fe77d1fd69f46e1
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:904; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 605, "y": 555}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 45.8s; refs: d9fb7d84cb174856bb7076639c92d25f, 1da75850c97444e49c30d06d8b528df2
- **45.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a454e58eaa1a481588dc453aa63ce80f
- **45.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e9e9accacbc84a5384a30efe8fc1aafe
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5b0f446d1f840cbb6cc7aa6e94854df
- **47.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d"], "release_at_end": false, "start_frame": 940, "steps": [{"; refs: faaf229d44cf495bbf8f5faaf6a101cd
- **47.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 95f6ac2167854470904198f9f8fe7a0a
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 612, "y": 548}, {"buttons": ["left"],; visual=unclear; refs: efee22911ea7414ea6853532f71a7f01
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4397a5cecfcb4109bcb0751ef8ca9128
- **48.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 691f59b89f8c41e38f0c7d703cc625da
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:960; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 615, "y": 541}, {"buttons": ["left"], "d; visual=unclear; refs: 47168e6c134f4fb095b2caf8b24c98f3
- **48.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdd20d40b970407195abba98ca6c3879
- **48.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1684122ac5994f188144b7ba508c069e
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:972; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 615, "y": 552}, {"buttons": ["left"],; visual=unclear; refs: ada69470b83e446e9f569119500b70b3
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80ef29114b46499892405acd74b8afc8
- **49.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cebdf87ed22d470cabb7997cbc715c64
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:984; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 616, "y": 558}, {"buttons": ["left"], "d; visual=unclear; refs: 8f5ccda8fb0048f7b603a9581394ddc2
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: beef9bf27ceb4e52b0101ae65f89ebf0
- **49.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 040f58f7703f41c6b561f6e1962d2482
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:996; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 619, "y": 554}, {"buttons": ["left"], "d; visual=unclear; refs: b9ef91c8d2c64451bb5785535ba4eee5
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5da134404c54458da6ff5ae08b142bab
- **50.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f76dcf3d9de3436f9bef8bcd86dbf147
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1008; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 626, "y": 551}, {"buttons": ["left"],; visual=unclear; refs: 27f03d75e0ed47ab84c38fcec2502b82
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27b000f6f69d41aba37e336f3c69f44a
- **51.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 53ec05ef99fd452ba4171b20d7b0fb83
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1020; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 640, "y": 547}, {"buttons": ["left"],; visual=unclear; refs: bf1fa592eb924d16b908b2d53cad867e
- **51.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e965b6b0b8454012aa4e809000faff80
- **51.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1b95cc10f5dc444d8b077029b08f910d
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 647, "y": 543}, {"buttons": ["left"],; visual=unclear; refs: 08394ab1df904b87b375ec0384178028
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58ba878ae3c14893be724113a3e9f8c9
- **52.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 51368c0eef2d4910b390c5b0edc2b7f0
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1044; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 651, "y": 535}, {"buttons": ["left"],; visual=unclear; refs: 06119f291a6a4a7fbd65b7193df33731
- **52.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f6c6ac3089a4812915a06b9001e9c70
- **52.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ad0eb9a09e844502b852bc9388c25f2d
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1056; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 651, "y": 521}, {"buttons": ["left"],; visual=unclear; refs: 80c3b2eab629466baa1bf1fe26db0e97
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e16bcb23a4db4619b1b78fa6796bf215
- **53.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d1e805b39f1b4c7ab82b534de37379d4
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1068; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 650, "y": 513}, {"buttons": ["left"],; visual=unclear; refs: 75ce3b500d7b4abe83de7e4285237425
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d39912cb498f4d1696653843cc04aec3
- **54.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8f6a11bccab040fb823abaf1efea669f
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 639, "y": 505}, {"buttons": ["left"],; visual=unclear; refs: 85e30a79a7f24ceeab367bf19862a22a
- **54.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3b553413e484fe9a09b8daf15e88474
- **54.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 61e7cb23d49c46c0a569f094bd88e9ec
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 628, "y": 499}, {"buttons": ["left"],; visual=unclear; refs: a97530ef71014f869728c14df7da62f2
- **54.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c995f18cf2c1483eaaf0ffaebe478ca1
- **55.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 12b29f38417342cd96bcf77d9906273a
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1104; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 621, "y": 500}, {"buttons": ["left"],; visual=unclear; refs: 74d77019f7db4057ad52b816c235ed5c
- **55.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd3989d79c0946b79e56aa0c91c2596a
- **56.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d"], "release_at_end": false, "start_frame": 1128, "steps": [{; refs: dc330dc4e0a34def816ffb47596c5cb5
- **56.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: af0d810ca1cc427cbcb1f19740af5f01
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1136; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 591, "y": 490}, {"buttons": ["left"],; visual=unclear; refs: 3031e68bb7a74f2c9ef1edd88bbeb345
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df4aaf11b2bb40809341463c6329c31d
- **57.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: be56b16e809d483a878cbe30bc234905
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1148; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 598, "y": 482}, {"buttons": ["le; visual=unclear; refs: 8e592cac7b524cb586b6f4725b0a8013
- **57.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f52b9a9745d24479a893fb426d4bc072
- **58.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dd9e805faca74241abb29126ec7c732b
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1160; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 598, "y": 481}, {"buttons": ["le; visual=unclear; refs: e1a315aea37649b2a2c117ecef812fae
- **58.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4bcb25a13d845299b823b08af5688f2
- **58.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: de625f4b8a6e4c0eb0feff0b40c0dbb2
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1172; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 597, "y": 482}, {"buttons": ["le; visual=unclear; refs: 69df12a3ddd84f47a3ae1fb56ace8d30
- **58.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b0f3b70677f44a3b5071d039c719e34
- **59.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 30f2929f02444d48a15016e42533d4b6
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1184; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 593, "y": 489}, {"buttons": ["left"],; visual=unclear; refs: a1b9edc72d4346868a342a35487a854b
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91409609af56411a913d74cc2ae74d11
- **59.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 69db76c7eba74acdb1805cd70d50b9b8
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 596, "y": 493}, {"buttons": ["left"],; visual=unclear; refs: bfb58e51bbb549949b0646638d6ce631
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 713a372dfb8647feabf9bdec139ccdda
- **60.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 93ca20773b364deeb03e5dc50b34cbff
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1208; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 597, "y": 492}, {"buttons": ["left"],; visual=unclear; refs: 1d4f8d9a06c647258d52408678e0db25
- **60.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 364d2226d6e14330a44161f27a60d9f8
- **61.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3489bc68f523447e82256b336ea960ae
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 597, "y": 492}, {"buttons": [], "durat; visual=unclear; repeated 4 times through 62.8s; refs: e889db8eb40d4942af7b7efda4da8bd6, 85e3d849fa9b4c088d73ee2082b328fa, 566b66213bdf4aeda9a5cc82a08df2a8, +1 trace refs
- **61.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a734ce6c277541f694e5efd7a8844fc4
- **61.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cda9cb63064b444190431cd55ccd0762
- **61.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87118a029f3349c3aaed913df1e2d91b
- **62.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ef8d68b3ee164954ba322b7e2d12fb84
- **62.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f9aa9649d1540e68f15193210d32962
- **62.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e8deee0d52ba40209f530281d79643dc
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c48fb973e1fa4ac6aa2b7b6d0662c3df
- **63.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 22b883a68b0249008dc3b9fcd4bfbfaf
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 597, "y": 492}, {"buttons": [], "durat; visual=unclear; refs: 9bd80005c18e4853ad038968001442f7
- **63.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1991b2efd9634b97b6707876f352117a
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 597, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: ccc3c29184c74f81be82b13a9f44a912
- **64.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f021c839e3a4c51aa389a6becb13b5f
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 597, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 5a7d51877323446182ff6d127548e138
- **64.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc92c48d24d34dae87a5788e17087e38
- **65.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "release_at_end": false, "start_frame": 1312, "steps": [{"; refs: 286c9c5c9cd0442db2d50cf95ea16f35
- **65.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f560a35680014bfab5c5b32f1d825f83
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 597, "y": 492}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 68.2s; refs: bf3612aea24a4acb907b14a688a03fe7, 9b657e2f036f4b04a626c2f71de1a88a, a2c51a573d6c4378a08812b2636758c5, +3 trace refs
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac729b55f2ba491fa2208d63ed65dc9d
- **66.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a6ae20f09b624a3c8a4ef52e005a13dc
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7732ec924ea3467ab0afbad0ca556f27
- **67.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 20b780243d344edd8e32fa9fecacdb5e
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba3a1887acd04d1a8e67fa08a695c0e9
- **68.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 08431797b26049afa335ad90d42b82f3
- **68.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60a3fc967160497997c1ea10240b0bf4
- **69.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: db58c0839946431e88ba8abdfaf7fd38
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 597, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 0a5831d402c8431bb790c54301bed0d7
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2d508829c0f4250939106e50df6df48
- **69.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: addfc13ac39043b3a6c3a6904daee058
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1392; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 596, "y": 492}, {"buttons": ["left"],; visual=unclear; refs: ff7a90a2ecc1454eb9ae75cfc48fd3d8
- **69.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0fe3cea5d95848d69e901a0f40679276
- **70.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 65dbe903a8d34ddeaae94734eb09fa3b
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1404; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 595, "y": 492}, {"buttons": ["left"],; visual=unclear; refs: 57997491f5e242b1b161590acd2b8df4
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f30689ffa24c4b7cb4c77fd0911791b3
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 595, "y": 492}, {"buttons": ["left"],; visual=unclear; refs: 914c0767544c4dcfb5f7086905b254f0
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 595, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 338b6cb1ac0d4725b11d38ba09fe50a4
- **71.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 88388ba77109476ea4733ce83e1108f0
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 595, "y": 492}, {"buttons": ["left"],; visual=unclear; refs: f9de939a292c455bb7721414245353e2
- **71.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c58a6814a03495da37fccb8993cbff8
- **72.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 594edc9d5b3b4d30826381da11dfe1a7
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1444; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 595, "y": 492}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 72.8s; refs: d6643c4f43b54a49b6dae2ab0f072518, 12db8a8d9e9942cfb3fe02b6db7502a0
- **72.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92476b21f31f4bdda0354d30d3eb6e78
- **72.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 90d4b67335e641229bbcb013ec83fcd0
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87388c0b81bf44d1b2e2b67663cc2d98
- **74.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["w"], "release_at_end": false, "start_frame": 1492, "steps": [{; refs: dc8b0dc69bd245c0ae1529bc550ce7ae
- **74.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9272405d41e40b6b0fec9a4cb0d2ea5
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 77.0s; refs: 15a5de1461754fa1bd95a387f9fcec9e, bfea7b3c62744be7a02042fa38dbee83, c79502d0ce1b467ebc45132d0b644dd9, +4 trace refs
- **75.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0dfe07f193aa462fb28d737f99ece8db
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1576; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 595, "y": 492}, {"buttons": ["left"], "d; visual=unclear; refs: 4ee80a2cff6a4afa8d1556c8db49bac9
- **79.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [595, 492], "release_at_end": false, "star; refs: 611fe932a8a94df1a2844d0699595295
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 588, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ea29ac3ad9d41f4b43314637892acc8
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: f14787a2cc174b8cb3ddb2786d9ccbc1
- **79.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 624, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15203119de6d4a2e8b835dbd7e333484
- **80.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5c058c925134f30a95c40516f8df443
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 656, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0ba129ee8ec4c918fef0b03056e5c86
- **81.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: f469000b1c51436ab675e8257fdba8a0
- **81.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 614, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: f30b2588474c4d0f8dee03a23c6fe318
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 545, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff34eb07e2304c429bb65bfa10ba4358
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 507, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: da19465da7f743729da06925348179a9
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: f84ed724f1f649f9b6de755b22d2f323
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 559, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: bde1ff2fa1114dbc94561d8b2ddb14d7
- **83.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: b28b1414a62e4c67b86955a913e2c2b5
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: 894f65b281e1465c9bb3fe62584a6cba
- **85.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1708; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 607, "y": 394}, {"buttons": ["left"], "d; visual=unclear; refs: 50cd863508c14fd4990732d1a5d3600b
- **85.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [607, 394], "release_at_end": false, "star; refs: c720a7196cf346ee99925d2e972004d1
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 394}, {"buttons": [], "duration_ms":; visual=unclear; refs: 544283fd7384440abc58653d8739db09
- **86.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 624, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38943b9bb7174b8fa0f00a3466c5b4e4
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8c47d766f3b4f5397ea691718e720cd
- **87.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [629, 454], "release_at_end": false, "star; refs: e8d5a7ad45c44046b3919ef56852f892
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 625, "y": 437}, {"buttons": ["left"], "d; visual=unclear; refs: 59b741e35b8e47b99ef890fbb005dc3d
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: c05090b3aba64f37a0249cd50f3dd73c
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: f411ba04d805420c81b6a4a5c5a290db
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2aca30bdd4c4d0c8246d258a83a0041
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9686fe62ac74cfb9a29be949ab2d358
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11a3fafe3d0d45a59710cdd510641b12
- **89.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [663, 466], "release_at_end": false, "star; refs: 920ec45b2e944429bc3d60681d6c1326
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a92327157884b88b03f77114a1fd216
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86ea3dd37c784596b4859f6613ccff9b
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0598f0b959454810820ad0771d76c9bb
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45168b014ff84220ab1bf8b0a1787f83
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf335ea0a93644d18c7e3e002540b3c8
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: 755c860324c74193b9df41c7a96511a5
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11e80c31beff4a01ad86abdc613ad0b6
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5d09d3a4015413cb71e106f77283dfc
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffa9d63f4e1944fda313eb041eae35c2
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 664, "y": 526}, {"buttons": ["left"], "d; visual=unclear; refs: 43bd89ee1f22434a85354978c0ccdc42
- **94.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [664, 526], "release_at_end": false, "star; refs: 7aacdb26ff7048a589ce03d61b190de0
- **94.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5edb85dfa19445dabfb9cd3c52803e5
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 678, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 387195c5454345cbbbc0eb3dfb3d427e
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b1220bacdda4eadb73c92d72238b89c
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4115a214fba84ea5ae3ea4708b8c103b
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5443fda3e694148a64040612d6cfb6c
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fd2d33600f24fe08b3c9d9d6e72a8db
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 696, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: 6271f3e7109045fd8e7985924fffca29
- **97.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [696, 540], "release_at_end": false, "star; refs: c9bb4570d7ce4c98bc3cbe1ae496bdfe
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3caa2efbc2d47489b632c30901dc6de
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1988; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 696, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: a43ff6e3a1554af1ababf1c60b2bc598
- **99.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [696, 540], "release_at_end": false, "star; refs: 9092dc72ed8e4401bcdb2ba276d6b534
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95d6f6420df04f31b8b9fdc9164e54db
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 699, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7f7754693ea487680cfe9377bd9de42
- **100.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10da4a79cb61481a85ca34aaaae0f953
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: e763c7dd8101425da44ec31e163a7d5c
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 225a71d563164c26877469dd43f684be
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 108f78b873c6418ba5ad1fbc1c43ad68
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 629}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5992a63b8fd746cbae176476d3f76ccc
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 318f425294234cbd9a673032d565c9ae
- **104.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb693eab71ca41daa3c09535194d1dbd
- **105.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [743, 641], "release_at_end": false, "star; refs: 6a532d309d6a4ea39c9c21f071637134
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2100; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 743, "y": 641}, {"buttons": ["left"], "d; visual=unclear; refs: 72e7b3815e8c444490693a97d32e5454
- **105.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 648}, {"buttons": [], "duration_ms":; visual=unclear; refs: d137f2393eac40b690b76bdc8b17d3b4
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2db63dda19a4b2590d858fc0a3c581f
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 619}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50f7cc3b12ac48dd9728cf4d9695ca37
- **108.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: faf5cfc58d324b8b9e18399c6c525a1f
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97c46947cb314e8daabf7a7339ad3b65
- **109.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15d84c60da6c484e9ee5201b8c052642
- **109.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 109.8s; refs: 1be4fdbdb46e48d2a2d57f91fed9446a, 2e5ad943d3f843d2a960f2d5dbae55db
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: deb87c5cb5294fc88a12f2683e3ec7ed
- **110.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [747, 528], "release_at_end": false, "start_f; refs: 18a027efd9dd4691992ac1b284d7edad
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 747, "y": 528}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 111.4s; refs: 61cc7d27ecdd4a5aa3f6ccde67163454, b0623582448b47a78a01166c179596d3
- **111.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbae102e3ab34144a8d4eaead6e8ba74
- **111.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eefc60ad32104a339ff756c06288ad1a
- **112.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f1dc2ab13f6497d92afdc5392fa327e
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 746, "y": 525}, {"buttons": [], "duration_m; visual=unclear; refs: 49f95627b62a4fa78ef1ca59bd641282
- **112.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2db9eb24ca534b3a8fe5f08b62e6cf1c
- **112.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bb628e99556a4080b3b6883d22707832
- **112.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 745, "y": 519}, {"buttons": [], "duration_m; visual=unclear; refs: 58a03ca8465d4b4da8dafab5d5818727
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66c6c847ba2543b489c269110d14ad73
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 735, "y": 512}, {"buttons": [], "duration_m; visual=unclear; refs: 9da9954e4c5e4b92b6d4bba6b86b4ce4
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 735, "y": 512}, {"buttons": [], "duration_m; visual=unclear; refs: 6f7052a3e53e4f7cbe06100737a64954
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 727, "y": 508}, {"buttons": [], "duration_m; visual=unclear; refs: c81e741d034c4721966a3995e4fa0fd7
- **114.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 726, "y": 508}, {"buttons": [], "duration_m; visual=unclear; refs: 94029e18a01b414f8a06c95829a9f904
- **115.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 2312, "steps": [{"butto; refs: e378b04563424d52b0dd15855d7b0008
- **115.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b4b37febaf0c43ba9bd89903bb18c114
- **116.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 714, "y": 504}, {"buttons": [], "duration_m; visual=unclear; refs: a7849babc9144333acbe88952467aeea
- **116.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5137a44a25724e71b11b2f8232fd47d7
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 702, "y": 503}, {"buttons": [], "duration_m; visual=unclear; refs: 4223807374f04f11b827549b23cac758
- **117.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e7e6e0fbe9824d7faf7bc9a4dd61c2b2
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 674, "y": 496}, {"buttons": [], "duration_m; visual=unclear; refs: 5c15acfdb77f4a3f830c2d9a123aac75
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 769f2d39523d4232bb391913101809ea
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 653, "y": 489}, {"buttons": [], "duration_m; visual=unclear; refs: 4050c1d84b48494294bb476a6948ca98
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 639, "y": 483}, {"buttons": [], "duration_m; visual=unclear; refs: 6b8098bcbbf84cf58644d433d1f3c796
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 636, "y": 483}, {"buttons": [], "duration_m; visual=unclear; refs: 730815fa7df144048639eec8f9ccfd42
- **118.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f9ff12a259874fdda1f3bd63b79f94a8
- **118.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2376; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 636, "y": 483}, {"buttons": ["left"],; visual=unclear; refs: 5187fec4163c410b83fe319a342e1c93
- **119.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cc94ae1a08745ce98c9324b74c4cdec
- **119.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2380; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 636, "y": 483}, {"buttons": ["left"], "d; visual=unclear; repeated 7 times through 121.4s; refs: 7fa012e9176e47cebcd18ee4378ff978, 552a176f678440c0a9176c680b6c8b0b, 851c236babe84582b007d00d0202484f, +4 trace refs
- **123.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2464, "steps": [{"bu; refs: 2b5010ee879c4f3997a69c9616bdca7d
- **123.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fd16e6e720194d329d01a5c3bd72e100
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2237a3567284456cad5603b88f34fd2f
- **123.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3048691095d147269e9e75e992ed192f
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 622, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: af8cb1d50f384b648a31fa82128d9baf
- **124.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 37b3ba886f3b4c3db1f1042e81f7335c
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2496; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 608, "y": 474}, {"buttons": ["left"], "d; visual=unclear; refs: 284869f884a546fa819b7de70df820e9
- **125.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 403a97dde1ce48e4b9ca3d7ee2854b2f
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 602, "y": 474}, {"buttons": ["left"], "d; visual=unclear; refs: a9e883390e6e44898170a53f072f5cae
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 601, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 310198773b384dde923f1a1d65406b3a
- **126.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 601, "y": 480}, {"buttons": [], "duration_m; visual=unclear; refs: ed729fa93e5743a0ad076d6918839c61
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 601, "y": 480}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 126.8s; refs: 97beb616641d4952bcb3726c656bc500, 12852afbf9884fd585a518bc5056bb1c
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 616, "y": 476}, {"buttons": [], "duration_m; visual=unclear; refs: be65be1207ff4c2494a05c70f7e66348
- **128.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 96d7e5a38fc545ccb0fffb4729a2d8a1
- **128.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 631, "y": 462}, {"buttons": [], "duration_m; visual=unclear; refs: d79e5d528a1b4c199bac9e0e50f344fc
- **128.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24d5e998ab934f40847000da62ce785f
- **128.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 624, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa5c514ce60c483591fe4b2603b967a0
- **129.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b861a3ac13244fa49bd02268517c8ae8
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2580; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 618, "y": 451}, {"buttons": ["left"], "d; visual=unclear; refs: 303e81f0afff491297199380b6bd108b
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53e958d5340d48a5af00c95d57b65dfb
- **129.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9cae808e1f74970981bb59babb8eb5d
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2592; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 611, "y": 458}, {"buttons": ["left"],; visual=unclear; refs: cebdad31a09d475dbdafdb35895bbf6d
- **129.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d58a768af24841ee8c743585859057f9
- **130.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 572c3856140d43b8a52dbf47d479179a
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 607, "y": 468}, {"buttons": ["left"],; visual=unclear; refs: e64f1a5fa93146ed86779cbc72713265
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1163970fa39e40a5bec9ac13780aeeb1
- **131.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2632, "steps": [{"bu; refs: 1000ab9225b2416faed185462895e806
- **131.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6a5fa12c7f2544f0b8ed0424de8b900f
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 639, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e86f7297a8f452bbab4bd415a8c09c0
- **132.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5bbccea7c23e4be8a9a6ad8dbd0779d6
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8565bc6646604a1bb39c591b4cc7b3af
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0998d8216782400cac61793b185b3436
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 714, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e2bd6bab5834bf891567c94a3281ac7
- **133.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [718, 522], "release_at_end": false, "start_f; refs: c7fa9ecd62ca4f38846d171555f14670
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 714, "y": 522}, {"buttons": [], "duration_m; visual=unclear; refs: a9586fb382124f49be6342c628cdb710
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24180ce48b504b6aaff0a8986a5c95c9
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 716, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 35a2a060fa7b41968efb7bd39804e81b
- **134.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [712, 517], "release_at_end": false, "start_f; refs: b708fb12ee224a72b5e702b605300f55
- **136.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "release_at_end": false, "start_frame": 2720, "steps": [{"butto; refs: da7c4c4be31141f69c0e80c33f53be23
- **136.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 967dbef635dc400283e39145f67e1ca4
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 690, "y": 513}, {"buttons": ["left"],; visual=unclear; refs: 0f71586fd80a42afabd155e3884dbad4
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04067f633b4942bb80b4b3fb0b1b257f
- **137.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c0e4e1bce1bd40d693ce906f211acc00
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 671, "y": 513}, {"buttons": ["left"],; visual=unclear; refs: 68db22617d874866a80c222631de41de
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28d5732e503345bb827541cd649ee896
- **137.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4b82420b47a347a3b11f73cd13861b27
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 654, "y": 514}, {"buttons": ["left"],; visual=unclear; refs: af96f0d121cd4172a4836c799ae12863
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67ba02a2354f47bc97b3fa16bdfa75b5
- **138.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2350cda4c9b943419df4b6bb38e94cdd
- **138.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2764; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 626, "y": 514}, {"buttons": ["left"],; visual=unclear; refs: 37ff5aba6df2464b83352e1ed673bf5a
- **138.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce8e7f2d6ca4430fb09a90337d604a5d
- **138.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8e2f875c88f34cacb9634a627dc0ab96
- **138.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2776; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 607, "y": 514}, {"buttons": ["left"],; visual=unclear; refs: 1ff2b4d85c3745bbacf38936bb0208ca
- **139.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f7f03f3e1534934b43fe0c1c68e36c6
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2780; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 607, "y": 514}, {"buttons": ["left"], "d; visual=unclear; refs: 47e573b24fcc4788bd01552c808ac741
- **139.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0af7c57ff723432e9235bfcbd7d70f07
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 607, "y": 514}, {"buttons": ["left"],; visual=unclear; repeated 3 times through 141.0s; refs: d754bc11ed0445b7a4075941bc852767, 2a2ab1f25c334e52a66cb11915d7bf50, ba620fa992af476ba2a36d8cbeff13d1
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bd11bdffb8b40fa8f81d8d83d174b46
- **140.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 75cb0cfacaa94132bcaa8f479ab3ffd0
- **140.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1dd4184df514aa09b4cc29d8fb3c5a2
- **141.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b17b259e248a426abe270d9caea2d5d9
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7937018a0c6a43468c48f45641668725
- **141.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f5c2b2609dd6441a86c0fd26f3d96448
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2832; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 621, "y": 520}, {"buttons": ["left"],; visual=unclear; refs: 2eb15109a1d04f47ae535a9b60f68a07
- **141.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fbce23e617a4ca080795a24aa9d3008
- **142.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7ec4f5cd1a764d44a39e336004f0bc01
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2844; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 649, "y": 526}, {"buttons": ["left"],; visual=unclear; refs: 3fb2b537be9f497bb7e1347873d13f08
- **142.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8a238e3988e470d9e00bdb685b50f0d
- **142.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7f5bc03a2d264e6784d51084bbb37d39
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2856; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 664, "y": 527}, {"buttons": ["left"],; visual=unclear; refs: 0c9ae121613d490b88dd8106f18889a0
- **143.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a018e703668a4e02919c7a5c3fe08468
- **143.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 76505aa9a500431a9d47b9ee213cc816
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 676, "y": 524}, {"buttons": ["left"],; visual=unclear; refs: fbc9e328c97e4e0c99aef31911556d0d
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e2ff31a022043f782f69c32e352c418
- **144.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 074f469e4c7242ef8e7c6525b5fc282e
- **144.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2880; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 684, "y": 521}, {"buttons": ["left"],; visual=unclear; refs: 70f4a8dbd592438d9592539231927516
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04b6c2ffaad94223befeb45c29bbcf0e
- **145.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2904, "steps": [{"bu; refs: 2bfd075c567a4d429a133676bf86b9a4
- **145.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c77a0a8b628347e79eb8fc0eaacd4f9c
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 724, "y": 496}, {"buttons": [], "duration_m; visual=unclear; refs: a0a8b3d57fdc4a0d87d87d97c0872999
- **145.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 457659f9ae494b36a27f70ab54697b72
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 725, "y": 482}, {"buttons": [], "duration_m; visual=unclear; refs: 9c44b0fe2fd34d85a1559b3f2f5194a0
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 740, "y": 483}, {"buttons": [], "duration_m; visual=unclear; refs: 44add4d6b83345d8b83afdb2a10fd18e
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 728, "y": 454}, {"buttons": [], "duration_m; visual=unclear; refs: 88872b0604c2404bb327b12eae8dfe01
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 749, "y": 464}, {"buttons": [], "duration_m; visual=unclear; refs: 94b9dba62edd450391a3cf153fefd7ab
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 646, "y": 488}, {"buttons": [], "duration_m; visual=unclear; refs: d0aa8a7cdcd64b6491166fe2a671bb9b
- **148.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2882ba1dacd14272a94489d0632f7ac8
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 625, "y": 481}, {"buttons": [], "duration_m; visual=unclear; refs: c616533c5b044173a2c078b8873d2467
- **148.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3641068fc2214c779eff2c008b40cfc0
- **148.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 12f827bd2de94ae4b8686d14cbd69cf8
- **148.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 619, "y": 481}, {"buttons": [], "durat; visual=unclear; refs: 773530058ed04f468459d0a625a58b34
- **149.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a16e97b0c8414931bf547212c137ec3b
- **149.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7c8e05ed103742b78bc43de7441cf741
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 591, "y": 474}, {"buttons": [], "durat; visual=unclear; refs: f7446e44d61e419bad5bfc8b2fab62c3
- **149.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89db0b727d3f44dba9d4eebcdae0a54e
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 584, "y": 473}, {"buttons": [], "duration_m; visual=unclear; refs: 6f382ea918e34a818d3257282158f260
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 560, "y": 469}, {"buttons": [], "duration_m; visual=unclear; refs: 6f432b3b19364cd9a64db28749869695
- **150.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2148633a5e8444b182dffef1e2f66638
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 553, "y": 469}, {"buttons": [], "duration_m; visual=unclear; refs: 457122e6b09a412491def2c53725fbcc
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7551ca6cef1e4be49ac28cf5c2499d06
- **151.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 432f9b2b94ac462f96d7ffe4a780eaaa
- **151.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 599, "y": 463}, {"buttons": [], "duration_m; visual=unclear; refs: c1f8799b12e64b839abaaf745090ccd6
- **151.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 407ea32035834a5581cf9d5504226804
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 618, "y": 463}, {"buttons": [], "duration_m; visual=unclear; refs: 50cf4e85696f4d3c9ec2cbb1a8f9f4e9
- **153.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "release_at_end": false, "start_frame": 3060, "steps": [{"butto; refs: e070ae1215cd4ce181ae40f5ff7ff84d
- **153.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c10381e092414c5b8b2000b48cb7fba9
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3068; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["s"], "x": 709, "y": 463}, {"buttons": ["left"],; visual=unclear; refs: 5f62db6168b747e6b02b98710492eeda
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bc5b87b4db84137b8e0d0bf3dcf2e05
- **154.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 986bc3b43027465da1f2ec21160216b0
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 713, "y": 464}, {"buttons": ["left"],; visual=unclear; refs: 1cbc351b1b474369950f4d1ba9848784
- **154.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5ab36a6548840a4b2b19d083ded13df
- **154.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 024869cec7eb4054a0ca37f1a432b141
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3092; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 713, "y": 464}, {"buttons": ["left"],; visual=unclear; repeated 3 times through 155.8s; refs: 3df26efa4a814a9c84cae87e2ab78bd0, 64110e2942c84adc89369d9cb05a910c, dab2f17d02ed4381b5c5d0aad4be3f74
- **154.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc42c0624f7a4f698d09896dac971a66
- **155.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0964741fbfa247c6976945010fc9a436
- **155.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64fddbb29b0d4bbf97b70140ba479169
- **155.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a7fcdd86117b408aa9aaccc88adba4e5
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4441db14d12d4a2587d7fc314c447d13
- **156.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2fdb93c2985a42afbb7723d1e9d6e6cb
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 720, "y": 464}, {"buttons": ["left"],; visual=unclear; refs: b9db26dd5aca49e781af96486f21eea7
- **156.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9df712969b644cc7b54801d76f3a666d
- **157.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0abf1cb06ab74ade8b240db8a208f754
- **157.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3140; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 720, "y": 464}, {"buttons": ["left"],; visual=unclear; refs: 1fe72a1ed6d543ef98eea13ce23e8e5d
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20607978b49a453b82d408924f3ffacb
- **157.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2c9b3b52451b4cd69f3b0021e1d04e7b
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 720, "y": 464}, {"buttons": ["left"],; visual=unclear; repeated 3 times through 158.8s; refs: 38084566dd054e63bfd3591405f51739, d7990d073b264e7b92d86e5cb83f9afa, f0180c59bdaa42628bc62aa8f840edf7
- **157.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a39ec1049861404198705207c2d97bb1
- **158.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 67c0573da8114aff86afb6aa8a3d227b
- **158.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b38c622397ec4dcc8502deafcd9bb375
- **158.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ca2fe9e930b247b5be59363e5ee6d79e
- **159.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f935db6d4a744e893d594513cf2470b
- **159.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 047f0b510f25460892e545d4df7683db
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3188; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 720, "y": 464}, {"buttons": ["left"],; visual=unclear; refs: 56a82596aa8148de91e9db42597e3a3e
- **159.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54085d66483b43239aa6afa6cd3266a6
- **160.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a1318b766168422b97a1acc18a8a3101
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3200; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 720, "y": 464}, {"buttons": ["left"], "d; visual=unclear; refs: 79dc308a001648569471e8a4eec632a6
- **160.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e1813af2a664b2a99973874c9795339
- **160.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 94fc86c71dcc4ae483527306c54ff4a6
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3212; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 720, "y": 464}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 161.2s; refs: 3563e835cb2f451fb38652bffad7266e, 3852c162f2614631963a541906a7f8f8
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e29837d55644372bf1562c42aa9953a
- **161.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0ac90509d5e944aa8ce0f4595616533d
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed74b5b4e3524e34b875f3160402ac2b
- **162.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d"], "release_at_end": false, "start_frame": 3248, "steps": [{; refs: d1dc4f243b454b87a2c5d4ba56cfd7d0
- **162.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dcfdb4e69ffa4d5bb0f851e924fdc77e
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 713, "y": 465}, {"buttons": ["left"],; visual=unclear; refs: 9673141096014966b7ca83aead2a66dd
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 188e2df75b37405eb90998e006cc44aa
- **163.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 714d0cabfb7347a99852a11fcb749217
- **163.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3268; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 713, "y": 465}, {"buttons": ["left"],; visual=unclear; repeated 13 times through 170.6s; refs: a2f3fa28e5bd421ab484bcfde53ade7d, 75b9872cb22344b5bf4ba21aace52d3b, 2787f1d066c4400584a3282ce7391713, +10 trace refs
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e307189bbd7407c9f1df709a0ab0215
- **164.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a82247c3e116495abf881ca108c031f5
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3ded310df82424a9714ab3884201b51
- **164.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e66dd758a15e46b2ae4946a02680059d
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6c95293de7048e780186cb7eb0db39c
- **165.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1d63f6b428664c58b4a2f6f272172e60
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d68cfd337f484daa95202e490d5839ec
- **165.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 88d1fd2c1c9e415b974ab8029a5a4224
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc56f2aad508493c9a123e0ec58d5ce4
- **166.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae225e2dffd744cbb12db75b860a7859
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33e1ea12be8c4e99ac8a93900cf554bb
- **167.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c78d6cb4375947328b4d670501a458f3
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b977a38429f04cf6bcd5760af4322e51
- **167.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d2d361632b81407e8b8ccc595a196109
- **167.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58c62bc3c11b455aa496a197a6f50f17
- **168.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 870e877a744d41238a865e6a80c303be
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d0b63b3cf0a458bb140b3226c601024
- **168.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9b11f4ac60d0461d94e18097212af53f
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 459b4cf560594cab8c2a45dff32d9e53
- **169.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: daffc8f6c5e5475ba8db7b8d43e42860
- **169.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3529daae18a0493db26bdf38705e5767
- **170.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee18ef86be3749009f30095e16612df0
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02eec35794394d518e851357816721b0
- **170.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5663201897ec4b649d8f1c5755291e9d
- **170.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 150c3287ce994f28b4c002fd500812f9
- **171.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d"], "release_at_end": false, "start_frame": 3436, "steps": [{; refs: bd6a96e2ef37453d9e2483b335563aa9
- **171.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 80d3bbdbdfad4b6598b7177796913bee
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3444; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 706, "y": 473}, {"buttons": ["left"],; visual=unclear; refs: 269983225c304a83ade49769513d60d5
- **172.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17d8c94ef09f44a0b9dae45fc33a537f
- **172.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c5156ff0838642c3a4b4a8587a94efc2
- **172.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3456; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 698, "y": 484}, {"buttons": ["left"],; visual=unclear; refs: d76182130f8f4d90b8659b7f1093421d
- **173.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 431db86011ec4bbaa9d60566fbc33ebc
- **173.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d9e4ee0c70f14ae897bac168e46d2007
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3468; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 687, "y": 484}, {"buttons": ["left"],; visual=unclear; refs: af54acb9b36546feb54e3e2cbb88ff7b
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4ce4e87443c4768aa47e20d23e953dd
- **174.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ceaef6de1c1545c49d4be46b3e56badf
- **174.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3480; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 677, "y": 483}, {"buttons": ["left"],; visual=unclear; refs: ddd22057cc484bb59751e8b8e1703d69
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4ef23cfdb494a699fc30a6210a630e4
- **174.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eb6774e5b9e54f25ae243a525003e291
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3492; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 667, "y": 483}, {"buttons": ["left"],; visual=unclear; refs: 7288a808421f4d25888fea88a91c2d42
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 932bd560417e4a6588f0960c315f9244
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 666, "y": 487}, {"buttons": [], "duration_m; visual=unclear; refs: 8743cd97e282494db35c662ea3e52d62
- **176.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7424c186a7eb40ba8196031c620e68bc
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 708, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e821d221c284561b1527568f8148a0f
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 794660010e034814813db51fe1eb8a5b
- **176.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18e1c0e8b24e4818959bc985deff07ee
- **176.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: a15466067d1b497e8acf1ca4a2d2ab3a
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 630, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96f31a2bd3d442e89b104052073ba820
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 602, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fb6d93920b2435d9f25cf93256197d0
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 552}, {"buttons": [], "duration_ms":; visual=unclear; refs: f635d5616e4245a3a5c0993ce6c3e4ab
- **178.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9542f5312a874affb8ce59c9f2985749
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 614, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: b466d1c2eeca4c82bdecf79e5ebee5f1
- **179.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad2cbfffc6d24cfa8d12eb305e837ecb
- **179.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [619, 536], "release_at_end": false, "star; refs: 9b2489e0a9674af581e46c8848ae07f0
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 615, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d1131f9ca824173ac7bf45f295cd670
- **182.01s | G4** Inputs released during interruption; refs: 882bafe9f1834440993fa616a462d0e2

### blarglike — lumine2_four_games_180_seed67_force15_01_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 5.8s; refs: b16ae953cbcb4b1ba86d168c0c0b5589, bdf824fb5329400b9715e082fcfd81f8, 9b83bc64462441e99e590822b0f76895, +11 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e42a3dd26c314a8fa298debaaef5a2c4
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 8e2ea5974b4d425fb58a6f11a3d4af4f
- **7.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a53aecbdd86a40d5be6f81df451c92c2
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 12.0s; refs: 346de3346e0649d6adb9ef3f341724a0, 1f605e80597f4791819c65b8e633d605, 6a7929a7a8d54b92bbf0c651495297f9, +10 trace refs
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: dfa1919b7dec489d96446bc61454b7e2
- **14.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 2 times through 20.4s; refs: 5fbb99f26bf94e92bd887b86e8c9842e, e52ba57cea674da38e8c3c0be3f04379
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 18.8s; refs: beb2125b48e34150a77aa7337f4411b6, b86ddb2505e14b6eb5285473b6e3f89b, c7f6c6db04504fe1bd89b207c14d482e, +10 trace refs
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 0a920d1a20a4421a82200b678d447733
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 22.0s; refs: 3ff07a0151b34b8796efbf554f8c2927, 71939b5c7f7243c1a7219e2994ce303c, 054ecc9740a347f68742f5dc3ffe442e, +2 trace refs
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6106eaf140eb40b3b4603b5284438fad
- **22.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 8cc50b78eb6449f0b9e2eded60e2c683
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 94a68aa9d05046b181243cc02b2e37f0
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 25.2s; refs: dc0859d687544e2a8a6e9058fbbd2714, f317bd913e284368aca601dfe531283e, 4ec07320355f49bfbf89f9451b672898, +3 trace refs
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 2b2c3596185546fe9b7df0b2f5f13caa
- **26.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: feeaed96de8549c5840b7d730d9a61de
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 32.8s; refs: 794f8a71b3884c549bbaaf76346e18e7, 21ba82548c9345ad96f8ba6c03887032, 0093d20c6b784c38934b2e0d892aeb4f, +12 trace refs
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 6bffec9ba9aa4e78b241b6e62ed500ee
- **34.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ebcfd17d248e4cc98b05e4c17146f006
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 39.6s; refs: c74a9351d71a4ae68854d969a561ea38, 0b1d5ff3c20440b2a10b87edc640efd7, 1ad98e4633224e3f8736c46a7c1d5f7f, +10 trace refs
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down", "right"], "x": 800, "y": 500}, {"buttons": [],; visual=unclear; refs: a706c2d30ab048418220618323586cbb
- **41.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: cb060c9512ef45a89dd7707e573f3a76
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 42.4s; refs: a3e70d4e61144d80871a72a548e2220e, e9f19b24ce674845ba74ad59673ed456, 216d313f15df43b98b684336d8b236bf, +1 trace refs
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 692988747a92450986a9ce26813b86c7
- **43.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e24cb91b1c3541c8b2eb95ff3bb19bfe
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 48.6s; refs: 46f2af7d14a14a2ba8c5b1c06d0119e3, b241b3c214624a5ab469cf3c7bf89f47, 0563420f23914093b048a040f83e7b80, +10 trace refs
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 800, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 4e498c050bc445008abc2c83cc5db4ab
- **50.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d7478ff8e06e425c92fdf0071d5c6d3d
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 50.8s; refs: 7448b49fb85d4322bdf2a8ceb955cb68, bd3dc9b7dabc4385b6443b3f9efadd38, f56d419df9f643ebb25cfe964d2e0cd9
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 85c9a1fe3063435d90484c563a632fda
- **52.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a97021110c75419a89ff4d7a5efb877c
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 57.2s; refs: 6f05832570bc4abb9ff5a4c6d3472bc9, a084f9a22bb9458188901011a4710977, b5dad531a9a247389688e63649f4f57f, +10 trace refs
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b0e6b881a6b4eaa90187ebf577c3984
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1dda56430eda44bcbfa7b5ff538b6bec
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 867e3489b5c04150aebfd83152d1c6ca
- **60.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7349031238b4d0491c11310ffb4ae3c
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: c06c422ac74941daa226d788eda257ed
- **60.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [801, 499], "release_at_end": false, "star; refs: e63495499eab412ea622210d3e623ab1
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1216; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 805, "y": 488}, {"buttons": [], "duratio; visual=unclear; refs: b1e107baf5ee423086190bc66154f78c
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 64.0s; refs: e3b3c76ecdb64d87af87b1ae8786bff2, 1a0cc1ae491d432a9215828157a351b1, 9e311a6963b543408b5a051ce4176912, +5 trace refs
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["g"], "x": 805, "y": 488}, {"buttons": [], "duration_m; visual=unclear; refs: f1c74ad6c44f4865828c6fbab895e613
- **65.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["g"], "mouse_endpoint": [805, 488], "release_at_end": false, "start_f; refs: 07f2e6da96af41a2a1def1941e995d43
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["g"], "x": 805, "y": 488}, {"buttons": [], "duration_m; visual=unclear; refs: ec09090b1fbe4a999171472ee2afed23
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fa91139a1c24a38bf4b265e7bba20c0
- **66.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48f43e267bb44b2885ab38fa61ee5214
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 168e86d47f0a41fcbe07fba080f17f39
- **67.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 67.4s; refs: 7ead5f20791f493f9799cd8103531e99, fb3c77675cca40b4a2249ac2036898da
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e23553f6d0f4019bf21356ce1d43a80
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 69.4s; refs: 08e7595f7489454a9cec52ba38b9f734, 4b36daa0daa14286b75b81f25b5b3c56, cd95b0da5c8745198b8629f865a5a1ba, +1 trace refs
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5680433ac22444eb9bb4c737e9f28401
- **70.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [806, 492], "release_at_end": false, "start_f; refs: e4eaf347d9444207aa9343a54c946616
- **70.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9c3581bf7eef4efaa118895d7c8e1553
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 806, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: 6389f1f81f9648e4a14a64a84d351d98
- **71.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 195ca7e7d1af4d5f8a6eb7aa0321cb43
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 806, "y": 492}, {"buttons": ["left"], "d; visual=unclear; refs: 8d8b88ee9a5d4c6b8fd13bce130ec06c
- **72.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [806, 492], "release_at_end": false, "star; refs: fe7322512465422982f359099ab81b27
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34abb2b5550141f79f6acc1a42839015
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: e96010773af145ef9d86726ff324b603
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 222f7d88c62949d5a0fa29fec99e0de0
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 75.6s; refs: 0e96f134a32b4c0cbd91ac804ebf2001, ff5fe8807b894e91b0c44e4421ca55a9, 38eb849996fa4b3eb37999d41e8126a0, +4 trace refs
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd4984a5b818421da6504a6fa7669223
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1528; action={"params": {"dy": -8, "x": 811, "y": 459}, "tool": "scroll"}; visual=unclear; refs: ffa7269a9c274b20915de126c942a4bb
- **76.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [811, 459], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6c4de61ba888464eaabcdb92d0d92329
- **76.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7a546cc69af94a46b19a2fdb7d6ee708
- **76.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 81.6s; refs: bdbc55e1cdc6420eb4c0ae61ddf407b1, d9972c0167b74640a370c71ec0641c55, 2996fe25ffd44b188a62caf891517968, +8 trace refs
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1fea661186174dc19fae01b99f6b3607
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: d78fcdc4af674426bc99b2486c318aa4
- **82.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [811, 459], "release_at_end": false, "start_f; refs: 5d9a8468a5654846a4001a832f6c4809
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: c5a388a24402475bb47376336f4e86b5
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 83.2s; refs: c0b96e5e71e44f8a9a5cf4d709afaac1, f4780cee31614a1ea155a8ae2dcfb040
- **84.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: 643b2b21f2d24d4e9f0be91f9711a178
- **84.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [811, 459], "release_at_end": false, "start_f; refs: 3a117f0d25ae4a70a3df5ef0a9130f91
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: 62157dd975d34623b785c92052e84d7a
- **85.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: faece5609f4e47a9b2b0a6d933ab4cdb
- **85.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9c1bd12affa74418bdfd25dfa84540c4
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: 20c19b72894941d688e33c899c695d62
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd391b4e93db49e1837a2c09571f5238
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: e7399ec1b7b6431f9c9f95c7235fb67a
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce9a82b228ad409cb973f9d78c5effb0
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: eb1c870806a14544abb0a3b3f6d23b44
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 601adf46e5d049aca88893fca3068fc8
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2aa0640025a49e68f04987eff9357a6
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 811, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: 8fef284eaead400d8b57cd8962be0a37
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 03d40e1f3922403ba91ed0715f5d307b
- **89.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: afe1b51ecabd462f8b12c8347e1644a1
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 90.2s; refs: 53b508cfdad0412ab28c498dc8972685, d90cdefbf53844acb98bbac77d6310df, 3d5295d3912047239dfbc99a3b610242
- **89.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f15a3205742d46e384590353773d4720
- **91.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46c803914b10405491f5dc0b8023cd02
- **92.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 614, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30334923a366435f9a78fa8f41e57b6e
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 618, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72a0fa37376748acb0369dc15b7e8b1e
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 471a6f112fa542f581938f9f3a6e64fa
- **93.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1753435527da4074b2a4c33d01e34d2e
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 639, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d9d9182ba324c67b880784c2ff23a1c
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: bdd869e686c54449b9b242fbbec03f22
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 367}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0654244faf8449eb8b40518bfc7aa8d0
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14096886a09b4fe6b8d88ceeb6cd0761
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 603, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: c52d2ad1e01d465eaf90e759c2d6868f
- **95.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [684, 427], "release_at_end": false, "star; refs: 0f070c60cab946cfae0757911534e163
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1916; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 618, "y": 388}, {"buttons": [], "duratio; visual=unclear; refs: e91de8a72961447788485c78feadd03b
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a97141d1435474d957774aaab27a57f
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ce40ef8080d4c10aea7f12e448a3b3f
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: d783ac4f84d448a5b43a2f88f91939ee
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["t"], "x": 757, "y": 451}, {"buttons": [], "duration_m; visual=unclear; refs: 614dd4fe655e4dc69083505eaa4b9e1b
- **98.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["t"], "mouse_endpoint": [757, 451], "release_at_end": false, "start_f; refs: c352464e6f5a4f57937fe51550b30c55
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 103.4s; refs: 23ca722ba3d3412c94ba60c9cad79991, 503a16735923460cbfcf817832660ba4, a7cfec7e6dc148b7a92cf3b9999406a3, +10 trace refs
- **104.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: d83da07e600249ce9ecb75e2301b4982
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: f36ec6062d4b4cb68a2ed884b803c006
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 902, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74d72021c5754bf79ec90e72a19e7435
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 938, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eb77ca34b964b8eaea0322456c277dc
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 938, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 110.0s; refs: bd92b66ee9084e0f95e0693fd5415c0b, 6ab263dd91c84deb912b86d7e396d7da, 7df8806df8ab4ff08f8f5f359fcec163, +7 trace refs
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 938, "y": 456}, {"buttons": [], "duration; visual=unclear; refs: ee171623738c4ec0aadcfa2916871f5d
- **111.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [938, 456], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 140767b2009a405bb976d89244b3849b
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 938, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c896a8139a3427bbc9501280377342d
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 938, "y": 456}, {"buttons": [], "duratio; visual=unclear; repeated 8 times through 116.6s; refs: 6809c54d755e42278b6973c456d8dcc6, 10ac3bed6a6b4743bdbc1ae13c082e76, 873a3993650b4bb9906802b16c302cf8, +5 trace refs
- **113.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [938, 456], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9d6cfd54c27d4f53bc09e55221c4421b
- **114.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 89aa6bdd5a4648a0a76c2dae5809a97e
- **114.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fa72b9f9ff9402d8ac7f07c48d1bcd1
- **114.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8ab0ee6de5b842f2a179f687e2655dfc
- **114.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7036733e1a34457b03258628f887063
- **116.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3c89768d476a4c1caf866745a39df3e4
- **116.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0425576b353048ac848f4ce41d9ee738
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 938, "y": 456}, {"buttons": [], "duration; visual=unclear; repeated 3 times through 118.0s; refs: b162eaeb6721468580e7a8b59c380f8d, d1b5ac57a0cb4474911b12325fdcd68c, 1782db3232c541818ece3c0524755b68
- **117.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ec38e043c87245169adcaa22ea54a054
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 294b59eacd7c4c3da425b24abac7878e
- **118.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14bc4758bc274f05b58f0b94d97f821f
- **118.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 941, "y": 456}, {"buttons": [], "duration; visual=unclear; refs: e2362e277fb1419aad8099f0b73afa68
- **119.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 055f03267b50495b9117d9d8925fe38d
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 976, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 767bc5ebd98c4e3f9eb4d8b6d559ac66
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 977, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3bf2696a411456f8bb71693b3e183b3
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 981, "y": 617}, {"buttons": ["left"], "d; visual=unclear; refs: ef65b0fe1fe24dbca012315a3d71f781
- **121.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [981, 617], "release_at_end": false, "star; refs: cfa16b3d6b7148e889b2ca67f675f918
- **122.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 613efa4005714d85973c8c6076b15e1c
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2444; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 974, "y": 617}, {"buttons": ["left"], "d; visual=unclear; refs: 93d449e06ae44257bc021c91eae14b9d
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98913ee57604479a9774c60574f4119a
- **122.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2448; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 953, "y": 617}, {"buttons": ["left"], "d; visual=unclear; refs: a53f4a9307314c659e8f7ade0ed57bd5
- **123.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee29cbf706e0491b812920b3b7b80f8b
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2464; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 957, "y": 614}, {"buttons": ["left"], "d; visual=unclear; refs: 4e5add47e07a40b0a1e98f0299c3a8fc
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe0b5dc96bab4f4a842843265688f5f1
- **123.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2c62f2eeced94d328f41a7aabbb48768
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2476; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1007, "y": 608}, {"buttons": ["left"], "; visual=unclear; refs: 4c010c54463d497d9dceba109859c5c4
- **124.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d545cb3af0446a3b7dfcd36ff1857eb
- **124.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a36b2daa3e6f452998ed650d9d859658
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2488; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1001, "y": 608}, {"buttons": ["left"], "; visual=unclear; refs: 57ff02adfcdb4d19bb3e9e57dac4e8cc
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cdec0648f72b4274bc76c60c8c57e2d9
- **125.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 91eab8baa69d41298673415f5dcb5112
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 958, "y": 604}, {"buttons": ["left"], "d; visual=unclear; refs: 07b1db07946c452eb7fc4812a676b080
- **125.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7feb89c482844882992ac442c553b1e1
- **125.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 43e4cb00dc4e4814954b840da7821c18
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2512; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 958, "y": 590}, {"buttons": ["left"], "d; visual=unclear; refs: e59fde9d6b054a02af1f91fae11c345e
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b27eaaaa1e8045dea716e96325499300
- **126.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8f7cb193963f408abafd96219a08be43
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2524; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 958, "y": 589}, {"buttons": ["left"], "d; visual=unclear; refs: 3401ccb2eb4b492680ef23e08116d728
- **126.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afdb51021d574de9884f61c7f535296d
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 958, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 126.8s; refs: 7839825b615340b4997991a995b15fbe, 089fbecedd0849ee85066b5596833ba0
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 959, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcacc298ed044dcfaeab83bb250ecc1d
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 985, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: be091a314deb4c60b6ef5e9af0713133
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 991, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a642fb637db4661a1484c45793b4bda
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2596; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 992, "y": 589}, {"buttons": ["left"], "d; visual=unclear; refs: 3fee9bd970c74a458e4d588a3a2e0837
- **130.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [897, 694], "release_at_end": false, "star; refs: 22381051f3594bfcaf969f188945f4e9
- **130.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 673f3f3151e34416ad64f45887fdbc0f
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2608; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 952, "y": 647}, {"buttons": ["left"], "d; visual=unclear; refs: 94b875aaf27642baa0a92f99e574424f
- **130.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dfcc4929467426793f90e270080474d
- **131.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e93e1173a40b42e781ef735a95bceacb
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2620; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 916, "y": 700}, {"buttons": ["left"], "d; visual=unclear; refs: 83e041f637cd4c2db508bce9a6915877
- **131.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10043cf8a74b43d38e71acf215e63a4d
- **131.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 80f0e7fe534b42edb1e75a9c0bc3109b
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2632; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 878, "y": 782}, {"buttons": ["left"], "d; visual=unclear; refs: 681ad424a7394bfb800bf79084965eba
- **131.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64781120919a48c1a1e04c084c5c8d86
- **132.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9353b7f8f9ef472192e81cf28b36f265
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 864, "y": 851}, {"buttons": ["left"], "d; visual=unclear; refs: de2b475509154cb3a67e26e42c3896f0
- **132.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e39fa882c2174c59aaa31bb8fad96cdb
- **132.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3cf16f0b40a645089117e97ffe818b9e
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2656; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 872, "y": 882}, {"buttons": ["left"], "d; visual=unclear; refs: 2289aec5a26b48bcabedd3512a6d2d71
- **133.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b95b00f88e0445319e76cf9db1e63f7e
- **133.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b9fdf928c0ac48b1be63bec6a971f197
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 925, "y": 906}, {"buttons": ["left"], "d; visual=unclear; refs: 3fb382a5d5bf4b8492b7ba9733f66b6f
- **133.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 851d17b921bc4b07931d13755148e55d
- **134.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e8cd8d6c5d294213904b3bc8d4e490ad
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2680; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 993, "y": 913}, {"buttons": ["left"], "d; visual=unclear; refs: 54a082776da446f7831b5719acbb1275
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efd1e340bb03424c974817c6a7d210c7
- **134.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7428decf3df2488a91a07e2e4cd15597
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2692; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1051, "y": 905}, {"buttons": ["left"], "; visual=unclear; refs: f401beea5275403696cefab7e5bd72ee
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c44cc5afc7c04f44a39ecf6d1887df0a
- **135.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f84005ff57db47ec85b9742292fe7b24
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1095, "y": 879}, {"buttons": ["left"], "; visual=unclear; refs: b5adf4106f264b9cba0c647fb3060f70
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54d1b88a583e458390eb32bf6ecaa94e
- **135.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3eff5fbf1ce44b2498dad221b6f7c8f4
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2716; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1121, "y": 836}, {"buttons": ["left"], "; visual=unclear; refs: 5b3262197c0c42a5b4dbf8778ec1b3ad
- **136.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f1838552e3847d4b8eeff2e9fd87213
- **136.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5b62868304c94b2ca41b031b24054a60
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1117, "y": 787}, {"buttons": ["left"], "; visual=unclear; refs: e7a9ecade75344b380f327a305ffbedf
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df15e16545c94a7dbade01cc658377c4
- **137.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e3570a03052e4ed7be731aadc6ffe89b
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1075, "y": 758}, {"buttons": ["left"], "; visual=unclear; refs: 7e618939fa3049a88c1cb8d383e4941b
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9929be4b35e74048bc37067868ca6548
- **137.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9d541fba58d647bfbe717ff6cbc2399a
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1011, "y": 754}, {"buttons": ["left"], "; visual=unclear; refs: 214c68d02eab4955abc44f94db32294a
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f99b23499ce4707b3af83164373a66f
- **139.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2780, "steps": [{"bu; refs: 403f1b1280154833b81745a8f580eff6
- **139.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3c6c340d36874e21bc5fc212d76c65f0
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d8136c18c5942a694be1f0c7706fcaa
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a63f57c77a149e1a0fc2af912f00117
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 657}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d766a0aab03409a8e78f46c3d0ad7b8
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 722}, {"buttons": [], "duration_ms":; visual=unclear; refs: cdc8ec80adc94d46b7bdc66c50a0648f
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 821, "y": 734}, {"buttons": ["left"], "d; visual=unclear; refs: 500e5ffa2e5d4706a6f9f0afc08e28e0
- **140.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [677, 790], "release_at_end": false, "star; refs: 42f3b56e140d487f8758bcc53c86af55
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 740}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ff522e0466c4aafac19ce205888aa3d
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 739}, {"buttons": [], "duration_ms":; visual=unclear; refs: 257ed0af7d70436e86f61dc13b3dc16a
- **142.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 736}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89e9c43d1b524f7abbe3c78ab5a105af
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 739}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90033752e7fe4f31b973a991c3de1cbd
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 739}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 144.8s; refs: acd799632cc140448a71146dd8607197, 72921bc258b941f88f821a1220807843, 61278eae29324c34b1955f4b4c99af02, +3 trace refs
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 791, "y": 739}, {"buttons": [], "duration; visual=unclear; refs: 3881aa96af574c528792436e09691771
- **147.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [795, 739], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 0bd922ecb5a044e0b9198a202714c1e6
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; refs: d990f65302b740af9513fa99741c5d3c
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; refs: a10248e3283a4b309285e92cdecaace2
- **147.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 744}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77b2a95ea8494a64af0d1cf7c64c905d
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc43e203a56e400bbff2339492f2c1da
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; refs: 91b61db48be0443587be30e4ec87dbd3
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 752}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05c77384b67f4a8e86de74e6887a3994
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 752}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96df4e40fd7e4aa9ad5b0d7349355c31
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 753}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab3fad6490b7467693d22b2fcdd5a622
- **150.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 757}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6df211829374488286f5aa2359acef72
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 757}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 151.8s; refs: 083bcaf8cb014f4a93d8c441a13a9662, 72315ec68ebf4aa2b02f4be6149facb9, ba015c0575464f93af779e532905161f, +1 trace refs
- **153.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 735}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae7312e832774ad09224856ee007b233
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 746}, {"buttons": [], "duration_ms":; visual=unclear; refs: 833981ddc7ff4bf0ac5b79e1cc92dcf9
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 896, "y": 790}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39aeed0c58344b67a78f1d80909972d5
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 802}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65e4c7fde98b42f7905c0a8fb6a63185
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 802}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf94334c4e154a16b2b0bc2eaf9eee34
- **155.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [844, 802], "release_at_end": false, "star; refs: 9e653fe241054e37bd93a6e11d51bee7
- **155.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3104; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 848, "y": 802}, {"buttons": [], "duratio; visual=unclear; refs: 9fe07c7d1fdd4e499db9938000031881
- **155.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 795}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a5a1a7a3bf545ef89b2204390a0027e
- **156.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3120; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 848, "y": 795}, {"buttons": ["right"], ; visual=unclear; refs: 85d51861241c4d4eb7553e9cf0f51c3e
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 798}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2708ae9728f4e5b803774dc30065f77
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 798}, {"buttons": [], "duration_ms":; visual=unclear; refs: c55d0a55c7f64f04b5eb98101262578e
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3144; action={"params": {"dy": -8, "x": 845, "y": 798}, "tool": "scroll"}; visual=unclear; refs: d4a16a34cf854a3195d0aea80bf00890
- **157.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [845, 798], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3c46e0bec5094aaf9e24eee7506fd4a0
- **157.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 201b3418c4f549b8bfef7bb426372142
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 798}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cb3145cce7642669e63149d030db3b0
- **158.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fcdf5561e5314c1baa42745d8f094219
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3168; action={"params": {"dy": 8, "x": 850, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 68c1e06856394b2a9a7ac7e395e910b2
- **158.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [850, 777], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a3ce38380ecd45de82d45966d1a7a56e
- **158.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 712db09d9bdc4022b30ae4787dd3a10e
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: 928453595b674e779e1643ceb0f859d1
- **159.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e0d54ee66b9748c3911ad48e8ac451c4
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3200; action={"params": {"dy": 2, "x": 855, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 560256b4e9034a9bb8700644adaaa6e3
- **160.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [855, 777], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b480932debe944c299873f4f624840f1
- **160.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1d28056e1c1748ab8dd9bf158ddbd41b
- **160.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3208; action={"params": {"dy": 5, "x": 860, "y": 777}, "tool": "scroll"}; visual=unclear; refs: a7eecbc5c9b44d18bf97468547966f11
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a57475e796c4c378d72dd4f91eda618
- **161.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8d7eff32dd75468bbfe948c7ba3140bc
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3224; action={"params": {"dy": 7, "x": 860, "y": 777}, "tool": "scroll"}; visual=unclear; refs: afa9d58890fa41e582fcf0b8b6840a3d
- **161.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 922d5a81e37d4ce8a30fe9dc62d4474b
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3232; action={"params": {"dy": 1, "x": 865, "y": 777}, "tool": "scroll"}; visual=unclear; refs: d2285b2e5a9e436480345ca5b2acb0ed
- **162.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3240; action={"params": {"dy": 7, "x": 865, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 03211ea059ba4f33aaa306e535f4fb03
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28f9293c81c04630bbd5b5ff3515143e
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4f8829788d514707905dbb6f8084503e
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3256; action={"params": {"dy": 8, "x": 865, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 2604589879e9465cac94785dcb1bf5dc
- **163.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5eb139b6d81f47608239dd24ad9cbd4c
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a3e1d794efd47069810e88e6cc7929b
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 36e33156990e438686c229a42df0e631
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3272; action={"params": {"dy": 8, "x": 865, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 71c00ad8a1134fa8a8e058f7134ab2bc
- **164.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2d22f8ec6e8c477a8cb9aeb7c4fecd1c
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21206708f3404fdcbc6bb320699d0d6b
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: df23129ad58f448dac516542778bfe18
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3288; action={"params": {"dy": 8, "x": 865, "y": 777}, "tool": "scroll"}; visual=unclear; refs: 4009ce74df4d4799a93b3c86629a988a
- **164.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a8a798b86d474535af45d00ab28484f2
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 168.6s; refs: 2a4461d9cbe34da6aec7160251037c16, 98239618465c4af6a1ef9a952eabde2b, 7ace2fdee1dc40f8ad7deb09d096003e
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 699a2b1bf76c4878a210613cd261336c
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 866, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf1717d8d85d4dec86adfb2c53ba38ad
- **169.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: e10fb2a7a1c7493faa1932fd8b9f910f
- **169.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [871, 777], "release_at_end": false, "star; refs: 7b144ed424254b6bb92ff965d58d61d4
- **169.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3392; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 859, "y": 777}, {"buttons": ["left"], "d; visual=unclear; refs: 05b5fd7faf13424f9189dd3338491f8f
- **170.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 773}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4258f445e02748bb85a79ccdb6f646c3
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 769}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60b30a7c0f4c45b3956c76126b4abd61
- **170.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 765}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5fb0ec26aa94b8ca9b81c957a8eb3f1
- **171.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 766}, {"buttons": [], "duration_ms":; visual=unclear; refs: 957d4a14f6d04c909a7caa3e208eae1a
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 927, "y": 772}, {"buttons": [], "duration_ms":; visual=unclear; refs: badbeca74f9b4ecdb9149d6cf9023436
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 948, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3045dc8dce7744009cf21bf55f9340e5
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ee7cd3fe0ce4073aae5a5d3b7e9627b
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: 714e2270c41f4e1f90f0da26cfeb2ce2
- **173.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [949, 771], "release_at_end": false, "star; refs: 6acde645cabd4051a35da46504497f5f
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3468; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 949, "y": 771}, {"buttons": [], "duratio; visual=unclear; refs: 57aa5bada9724653acf7f8e428a321eb
- **173.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: 246ce34d977d48a6a5b5984f2a8d2c21
- **236.22s | G4** Inputs released during interruption; refs: 5eb3b9ef176a4012a00d8accc5ef5b16

### cavebots — lumine2_four_games_180_seed67_force15_01_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 5.8s; refs: 08f8e4341fc0447faa382a8962676b9d, 1c0c87d538394ee1a90d880a8c143035, 9862da8e603d4e328f272cd3a5ed540d, +11 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6d96f0b7bd0a4450951cdb05cf39af10
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3cd2d8e0f5647d5beed8b1ac3e8e52d
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77eae7dbfd9d4bc2b611408f580fa6f9
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ae920dd1fe94e6fb42245ab7aab5b77
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01bcf7cc210a43bbb18fa3127fdefb67
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2350fb6a20a0495783e8f80e2ed1c9dc
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65adcf1b3ed34e448e74b309c1291e8d
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 81beb3e79dcd43138aa27c58eaf0ca91
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e233855926343c2aacaa9ebe07fc72a
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79cb3fe39ac041169a5654472badc322
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: defeaf33ce204f3eb611b8d61ba71d41
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7b3dee7380c46a895890415c1a1ef66
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d26e702f4954b938266553e79994d72
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 697da9f411304217bc41df5605fee572
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6acaa59c22d4719a299d1edb09169bc
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8f9fd7a8750475db51b2797bd6b67ae
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11d6934955dd4be2aceef9ec456ccc4c
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 18.0s; refs: e6e5518f0ba344599f452672e68d172e, 2285cff1ed45487499c726aa6a8b0298, 10f53bcba6c24520bc6762494a5d4e61, +5 trace refs
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:376; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 711, "y": 438}, {"buttons": ["left"], "d; visual=unclear; refs: b0438af3d86c45deaa1bb6e753d40d2c
- **19.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [711, 438], "release_at_end": false, "star; refs: 2945a7f75a9f472289f78d44b5ab2fdc
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 19.8s; refs: 654f6199231c4553886c786e4574cb44, 3fbe36dfe00d43b4884a8ae9c05dec94, 64000827c07b48248341bda6b085bd2f
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8961501b8f84a5997e8657d2a4e59a7
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:436; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 722, "y": 409}, {"buttons": ["left"], "d; visual=unclear; refs: ab5f5a8edd6141bca3801c1bdb8d2a5a
- **22.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [722, 409], "release_at_end": false, "star; refs: 799ed7d973f44bb1bef8914a8a432b4c
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef3c37cdce8c402980aaa5b625266ee3
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac15955840594a749f00c38a0c0255ce
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 23.2s; refs: 920b142424ef4aefa77d602c45f3575f, a229a8ccf25440ad9b7d5f90f8f2ef85
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e8e580a3883434496a483698fb3f001
- **24.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: e22758e0b0bd40e69bb5234db668a401
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 866eaae664494ac791731be313273adc
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cc1d55f66f34f5cb33c1f31375c5a7a
- **25.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8dc9ef75d4543c9bdaa34286b3e3663
- **26.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [777, 412], "release_at_end": false, "star; refs: 0ed2213cdac44d54923305d4db8f834e
- **26.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e1dfb3ca33a84afa9bc54678f4770a59
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 777, "y": 412}, {"buttons": ["left"], "d; visual=unclear; refs: 8b15130bdbc24ef099fa675d5f444137
- **26.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb077ce907204d4abd61ae8e56831e06
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 27.0s; refs: b8d5a4ee5c404dde93ea06c78c0bd0c3, 2ab577a8835845fd9b9275a8a110673e
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23696ea933c34edaa1df0ef6592a5b86
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: 247a9cda16d247dbbfae2456709f6562
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1af438016f8343f9a297ca9615d97e34
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: df2c6f5472e5425e973810186d93b687
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3044a825657f444e969014b2bed2fbb1
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4114640efc44fb0adf8e8e7a24e86c3
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0f18d4ac7154c209aa78e751621fe66
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 408}, {"buttons": [], "duration_ms":; visual=unclear; refs: c22251e679854f5f84b498cdea0d8ccc
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: a75bcfa1bad64e7abf4497fb6c0a12b8
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9089ba41fff64070a47568584c05a42c
- **33.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [770, 406], "release_at_end": false, "star; refs: 31641a8dfb37407eaf6b874f56715b0d
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:660; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 770, "y": 406}, {"buttons": [], "duratio; visual=unclear; refs: 3834dfa8065246c4982fb384229635e2
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 411}, {"buttons": [], "duration_ms":; visual=unclear; refs: d42b9bdc683c4058aa507bca5abc780a
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96f6da6d7f8e4a20b67eaf3ee30f43ef
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73edd8bb6c6e4d229ba181f832fa868b
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: daa507be0f8642f0bf85e97f9bf62696
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: e24f57f571234fa6b4979344e8fe80a4
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9811876963f45f2a34d64b8cc740e5c
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3a45fe504f046c7a4ec45c1c5b63255
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12ea6e61454e43448cd7e64bbb0d722e
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f9bdc8d62df4ed4bd2042fe26470e46
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 288d2000874b4db1b4d8ef27da216af4
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: b76cabfc80b145e1b6a12947e881a2d3
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19d7252ca7c642e0a7eba93a641e55d7
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6d935674f494c778625d9c2996ad589
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ccec104e29f4fe18ee0191a3aaff030
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe95819801254972a2b0308e3688c155
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55277b71ae9f4db5bd70ce84439f0c32
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 207b889f1c904c8abe0d7b5a279e8a76
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d2e1dd80d73414099fac6b701a93564
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: f48ad4e2d989405782a6dbfbedcab8fe
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 399ed9f8008e4010a4165448d588fd82
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29c4bf1235e74667abb726c804f731fe
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d53536d7ba048be996a4ef777cf4974
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1c6ea324e3a4ba6ab5f80922c1d04e9
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4e329d795d640f4a6250a5095777bab
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cb7df3e547940398185180462764911
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: da40ffa4a510404fb4e726b2d644edc1
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0cd945c978144983bd9047e90906f4df
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: b95e0676b1214057809feca8ba68a70f
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 355895989de44d608617d72d4ff0f5d2
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: e39c21a36d7f4737a54bba18ce4043cd
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2948791092b84703acdc6d26adfa4a0b
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05e881b72b6949a2808519a5db38c78e
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3da7b88568f4e09ad6313ceca5c3f17
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aba242d9ffb450baed16588c7823266
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f87f807e5124e5da03550a769f169ab
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 324e953d65264019bb2e38800440cfd3
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 363aae5db8f841e38c3301c56b2a98b9
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e00d2f5a0d14f038f2a1446a99494d6
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: af298f0b62794beda4e938999b06d6d2
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28327088cc5243acb87298492ce5dada
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 399e1df1c58149c2a9f524edad6a98d3
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: fce321a80a7c42e8b4dd662add66a964
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10ab1b9cbded4f11836897ba01bd168a
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b552ee9fda5416cb93421ca398863f2
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02ab2d1b25fc4a1d90063de10e3b748a
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: db1a642dc2b44458ae7166ea91f1222b
- **57.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [731, 484], "release_at_end": false, "star; refs: 8f7822e4fb8441b084ec8ea9f54aba05
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1148; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 731, "y": 463}, {"buttons": ["left"], "d; visual=unclear; refs: 24626850daa44a2d97464613fe934ad3
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4023471fbcfe4674beea5fe687d71a9d
- **58.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1272e979ff3549cbba0c3edc7c523d20
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed08d71d9c3648d4994840e6a9464d45
- **59.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [738, 467], "release_at_end": false, "star; refs: af05382ca0584fa592d9a2b482502aa5
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73961b75957b43608ff12e64208c5dfc
- **60.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 444}, {"buttons": ["left"], "duratio; visual=unclear; refs: 8749a29a51b44fc58c858e280da72859
- **60.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [734, 440], "release_at_end": false, "star; refs: c231601cb7a343aaa2de22094cffcdd5
- **60.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b0c2e21812849c1aa54c5b8e1f0559e
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 525f4a5f3a064e72830710a5209f2c79
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 432}, {"buttons": ["left"], "duratio; visual=unclear; refs: 87ca4576265c4f17b4f6e92e3f9491e5
- **62.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [741, 432], "release_at_end": false, "star; refs: 7bd78f140379433f9dc906f3f45d78b1
- **62.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2a813501f394df7acc6b73159195962
- **62.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc297eaa05444954811df9d5399966da
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: b140ae38368146c297feb269ddec08f3
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19ea4ec9270b4a6fb2e757a3858889d5
- **64.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [729, 454], "release_at_end": false, "star; refs: 18d73c82c2a042f1abe5005b907e0d9c
- **64.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 249420112293469caae20410d66e7ffa
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 721, "y": 458}, {"buttons": [], "duratio; visual=unclear; refs: da4a73a17a3f4ecab8eb7b65aa11a3a2
- **64.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a45c0b2b2612446bab2fccb7dcaff8cb
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5100558c0b974f41b5eb2682514a1414
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1332; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 721, "y": 456}, {"buttons": ["left"], "d; visual=unclear; refs: 9f94cf8032734367b4c2c78b926d1dcd
- **66.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [721, 456], "release_at_end": false, "star; refs: 16a27abca57a494a99a9f2830c728f60
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 67.2s; refs: 17ca3584346943e58fbfb37374461051, d88b7dd450dc4bd6bf1ce007e65fd48c
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95cc0288bfc14f1886544d3a729552cb
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4db3abdf830f450fb6bea1803d8c7d62
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3dd38ca756564cbaa2c468a71bf155a4
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d436c19910c4d5fb7e679f43d9cfea5
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1d3e23bd83544a58d43543d587a9d25
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d33df059f5b497aa3de2c8a4a28f9af
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: ded6eb3739f341aa94db356c471f2817
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad446e27ad6b49298bc6966fcef918fc
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3642f21808704a66b30a478c9edaab34
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 071d02b69f994ad3a1d1434f2d1fd8df
- **73.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 74.2s; refs: e9f702b9426740298449da957f756d19, feb6466f70fb41f3bfbda614c17c9874, 59fd0d57f1164467a6d77845b4585384, +1 trace refs
- **75.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c80d9c4a5924cfbaa0208bcb7d7d7f3
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 78.2s; refs: 00fb113ae8a142529797198ebd41aa1c, 962914cb4630435081d7ba5574d1022d, e3a46acb62c24257a3f1f8735786756b, +4 trace refs
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4723f6a53e8b43d9ab1ecd3879f672ff
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1452acf7cde844ea92656ad11a49b115
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 80.2s; refs: 47fb216211db4c1abdf488d39a1873ee, 01da67240afa45c7a5a64b826ff7a8a7, 74eb54b7e2a045f6ad048402ad14b806
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8eca5ede48446c7ba853696242c66d3
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3413c43a267c45c5be7e70543ab07dbe
- **82.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c40553f66974efc980e8b46f1af3429
- **83.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 511cf587706741a6b291e4118ff840fe
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 095001ed45354dd7b5aef6b25ece6fde
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 732b587ecd02407c930404b7b8687671
- **84.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fdd42e3d5e54048bef15572dc63d60c
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 168c2a0b1ce64ad1a407e1ba8762ee8f
- **85.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3ad5953920549759822ea25028a6361
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b49906a3e2b49c9906429e4079a7440
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39e3d119dd3a4d068fe9da16ec9e98b6
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3484df752c9f4231adfff28eebbd1b12
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc4fbe64c6c24df4bf1cec3ccf413dfc
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c81b01625f6450aba861af4a97db879
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd122be9e39b40888b89b9391c5aa536
- **88.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [756, 442], "release_at_end": false, "star; refs: 5575eb3b184b4af5b17f0a061239c83b
- **89.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 26ddaeaa1d2f4e8f8eb3311ee675e632
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1788; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 756, "y": 442}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 90.0s; refs: d1681941207f4a65a019e5e47a05971c, 118e9424c9314d66ac0da20d61056b5d
- **89.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: daf9b86384324ea88b399cef901f3084
- **90.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8bf1b95d93834194afaa1211735086bd
- **90.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5bc35ca571014308ac7a843c34bbad02
- **90.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dbcb1704289f48778aa0e7491f63e91d
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 441}, {"buttons": ["left"], "d; visual=unclear; refs: 9c54ae2715b34588888c15c1cd1a091f
- **90.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80f9d059f56440e6accdf3b898a825c7
- **91.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eb7ed999af794c85bae7994f6284a6d7
- **91.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1824; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 766, "y": 440}, {"buttons": ["left"], "d; visual=unclear; refs: 42698f6b4e474f4d9878d5c85bc34fc3
- **91.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5243af00a9ce4d3b9d129ff32e37d569
- **91.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 03c7be36edab468692e658e71329200d
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 766, "y": 426}, {"buttons": ["left"], "d; visual=unclear; refs: 5ff05c5f915144278b079b3f3a3d639f
- **92.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46d1abffb5494c769c4002170086ad82
- **92.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7568f0b1d56146f5b6a2357a39532f9d
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 756, "y": 415}, {"buttons": ["left"], "d; visual=unclear; refs: c991125e94f442a9b00d01fd55fba44a
- **92.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c4d9d0f3ad7450088e1d6a66f8a3389
- **93.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c03498e0fac24c20a7cfdcc2a9f6ea73
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1860; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 754, "y": 434}, {"buttons": ["left"], "d; visual=unclear; refs: 590183521dcb42259f912e291fa3a1b0
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2fa22641a3fa4a5f8736b4b46413f0a7
- **93.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: abf47c46df8046d59772da7931477431
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1872; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 769, "y": 429}, {"buttons": ["left"], "d; visual=unclear; refs: 937be7d4a9fe44ff9cf13b8e99d01693
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6340c38950f46d8a95689ace68bdb80
- **94.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4dfd204c539840eab3113acb44a85e5f
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 763, "y": 424}, {"buttons": ["left"], "d; visual=unclear; refs: c77ec4eda26a4833999434bb53196752
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e2625aa9fcc441786305ff0a94451cc
- **94.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eb53107777d44e8e98facb522a575e64
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1896; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 424}, {"buttons": ["left"], "d; visual=unclear; refs: e793abe4042d41bebfc213047659b66a
- **95.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bff22cb2cc1046d0a2631387b73eaa74
- **95.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a8106232dd147a298debfc28aace4fb
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1908; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 424}, {"buttons": ["left"], "d; visual=unclear; refs: bbc961e86c3545b49f40091c92762408
- **95.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8011953a655e4467a0df31ad3a11608b
- **96.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3677d5e59bde40f6984a5b9a1c0a3f66
- **96.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1920; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 755, "y": 418}, {"buttons": ["left"], "d; visual=unclear; refs: 9d57b516f7414e33b5f132d75e5a9d5f
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ae3af37bbc843baa016c55922c952e9
- **96.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bca33fc9e67c44be940f9ffab972b2b3
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1932; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 755, "y": 417}, {"buttons": ["left"], "d; visual=unclear; refs: d35cf061d72c4798a934df277b116637
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80e46ba231bb46d19d0ae9c5e28030a8
- **97.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 007f0c9280cc42dc98efb4410a29c5ee
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1944; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 755, "y": 421}, {"buttons": ["left"], "d; visual=unclear; refs: 07915c2343d442c2a2838f735d663135
- **97.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f6db76a3c5d4a019dd67cdab1d2fe8c
- **98.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d243630009714c17b0a8f508f51705df
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 98.8s; refs: eb74231c804e4503a633530cda33ad6e, 59016b455b9c4952a567ef969922e592, 98568e9aac84449e9cd94f98ca2946fe
- **98.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c9091b0c59c84e79b97c1fb4b9acbac5
- **99.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a7e53a01f5b4a6ea46133b5900024a7
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70ddff2dd2184dd59e9f5f9c2d14c575
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: b776e308123d4a5f9fed7486d6c45ab3
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: de691dc44b08488daabb9c3c754a09d0
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cc329ee64c64371a0a6e12f580839e5
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24671c929a014d019d8f164db9fec527
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bb90dd34c784110b9018c8564a4aa6b
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a3fa7ba4f5548b99ee5c399a1717a9f
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d377905bffe4712ab559c1fe7246db3
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac1de1a992834ed68048f110e68d6904
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38afd3adf5f6412e8fe7fc4fbffbb112
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c24aaf9d8314df3b2fdf029e6cf1570
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fad3cd6f69d44ffa51c1214d109e25b
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8d9b0c3fb5746a2b19c86f9f43556cb
- **106.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4f41cda4cf04ba3b2ba25c59f504e7b
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 186ca98d31be4270a93357aae6f96f21
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 670393f3101f4712ba7a8f47d77f6452
- **108.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: de2d9106b8e34977adf36e662af0909c
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea7f6cc838fe495cbf4220d9803b8128
- **109.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2188; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 735, "y": 451}, {"buttons": ["left"], "d; visual=unclear; refs: 220843eef91e4a1785c687bca103bf43
- **109.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [735, 451], "release_at_end": false, "star; refs: 3275e08212174759859a8f4ce30951f0
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: e58065f4d5534c9daad537fdbadc521a
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: f10e101185c0432e8c6b4992a338fcb8
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: e477c5042bfa4032ad7b609dcf9842ad
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61645842c3f44f8ca50f88b45d013aae
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 112.2s; refs: baff0f669eb44eb280703f690aa6cd53, 5823f465d73845fa8d5d2751c7c16af3
- **113.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2260; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 741, "y": 443}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 113.6s; refs: d1839512a87443d78cfd6b31cb3f6b73, babdb2bf781f41c68ab060dc33c08855
- **113.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [741, 443], "release_at_end": false, "star; refs: a4b730ac82c94459947d3d2f44d2366c
- **113.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f09ece2fa43a40b1a0cf866fe9079493
- **113.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 003fd4703cda430c800ff61690baf64f
- **114.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ecead8201e6545d9b6a623de9fdc49f0
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 739, "y": 452}, {"buttons": ["left"], "d; visual=unclear; refs: 08dffa3c19c240b6b3e4dbfd9cce0410
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 787c4eab8e384e77a70384a6fb768600
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 739, "y": 454}, {"buttons": ["left"], "d; visual=unclear; refs: e1512996db444de1af38e4501386579c
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 102cdaf9f93240e7a5d2df4768901796
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88d9cc19e3cc498c96dd79ddd3919068
- **115.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 16f823c0b64c4964a4792301cde4acb8
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 739, "y": 578}, {"buttons": [], "duratio; visual=unclear; refs: 7e5c8b6f3789494ea121fcaadf65a7ff
- **117.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [739, 578], "release_at_end": false, "star; refs: 12914f5bc4074efeb7b993b57438562f
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 510c45c9db9f4007834ff0e79e1861bd
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 574}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1ca220c29214ba7a60f3913ed21eaf0
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78d5b969ee8844d8a86121a399e5d9ce
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 120.0s; refs: 66b60ae61bec44309c11befb1031cf30, 991e5b3e3f684427a65aead4668e78b1
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c6654a8788348d6a2c2f4de7b9bbdcb
- **120.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [748, 530], "release_at_end": false, "star; refs: 9ab5b3a1a5c5484d89774d3dc2b14f57
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 121.2s; refs: 10ed1efffe3349c8a8c1c91fe8226061, 72cf89c05455409f83c75721d6452480
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c1b49ba094240e9bf73af753fd88753
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92e597b219234b19929465810965ede9
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 156ad1b04c3c48b29ada6170d3bbcbeb
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 123.4s; refs: efdbef316c4843a8bcb531f1ae0909f1, 1c2ab62033e44e7f9b3cdf0788e7b374
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c85cdc944ca43b3832b6237dd87dc62
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc592cb651a341c4834d96bce46a74b5
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57d830d4b30f4166841dc2125f46f9cb
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 996343e5e4d143ac9274a803bb514053
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45ddb4fc2d1a46a6886830520616f4aa
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 541}, {"buttons": ["left"], "duratio; visual=unclear; refs: a4f9a8b948734388bdcae696f53401fa
- **127.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [694, 541], "release_at_end": false, "star; refs: 341bd40adb314f5288818d442ddfcb48
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b9ce193739f4b50aa50050b861ea830
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 530ee091cbdb409fba05b75e060e867b
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0682afd5f454f30b6d588968ab946f7
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aba291e94834d4290dca361d834b4e2
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6047374ea80a462ba5e9e4f66e70768c
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d09a27a3efd4d1187af2b0b12f85219
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0e840fe4d184ad69699705f4b359b42
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4487f146b1f84afd83f1df98d35272a2
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 305e7d9921484f598ab010dd49e07092
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: 061665d1c83f437081073a7bfe4cbc8f
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 493}, {"buttons": ["left"], "duratio; visual=unclear; refs: 37838adc50ed4034935a40a2f8b54423
- **132.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [729, 493], "release_at_end": false, "star; refs: 15d31f67dd3d43eeb03dc906cc42a4f2
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0be359fc3ad1452f9db4181177047938
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bfe92f5aac94fde88c0a577c600cf31
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90ce0cb0697c4d5db41ed3eb64f38ebe
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e87e38ca84b24a6ba8351957904681ff
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 915, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06937fd5aa5840668cd6936809056f89
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 890, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07f7cc958ff5494fb7aef423173aafd5
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ab647dabeff425084f9346940b7a514
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0ff29b164114cfb9da5614b01b95fd1
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: f29d46e9ed7841069ccaf5c5e683e888
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0a53ef8da684f698a315b693ac4ca60
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1d36fc2d353a4ff7a430799092ccccf8
- **138.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 894, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4d12a67a3324fc2a57e6e24849deb97
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 894, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f0bd761057248d6944ab9576600d03e
- **138.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e3c688a2e1642cf9f885743b3d8cb23
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a7607e73772462ba03386f0b5b68d9f
- **139.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: acbaa5eb7ab6488eab8ade8337c14ee7
- **140.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 984, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76209b462919490e9d9622d3228e5ba0
- **140.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 934, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: de4f06ba585148a886fbe4a71e1838ad
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fafd26192564e49a913537316b11211
- **143.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 384}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e47577aae304290981a27bafba3317e
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: a62d65bae5f64ea988f7c14fdd65804f
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: bddf56838dad4a78aafbd36f535cb1ae
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 649, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ef5f96a1c5d4224b2439d6d143b8b4f
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 618, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: ddea9c1559c64ca4800876535704477c
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: dac89919ae0940458362f75827aec896
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 630, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1558127d48b743e7a1effdaf49f6ae74
- **146.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7cdbc922a4d483ca860ced01972e2ed
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 657, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00da74a5a793406e9eeb1b41704d7c4c
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: f22d81e81d5f4bffa51727f80b62f28c
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 380cf87d2f85422791803cb681880eba
- **147.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2006d77ec34a4af7a92fa5a032c6c2ca
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 80a7dff2cf684bb5becededf66d1424b
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4edf2c4193bf46b183ed505f1b1783fa
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 560, "y": 370}, {"buttons": ["left"], "d; visual=unclear; refs: 502770825c81491a8f7b91f5c56105ef
- **150.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [560, 370], "release_at_end": false, "star; refs: 8bc08dd3cb2540e8b4557c678368e7ca
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 556, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 317f49aafc9949eba002461a5ffc7295
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 228083d49ae74b8488909216603135e0
- **151.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 536, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fe90e64347e4837a13d5a697a9656e0
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 536, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: a05e795e09244ba3b8feccfe351b46eb
- **152.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40588015bf5b462dbb67cc63710007c5
- **152.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [531, 463], "release_at_end": false, "star; refs: dcc06a1fca2f4735a2267315042ea366
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 153.0s; refs: 3a22c71aaa964486a1fa80bece344eb8, 975808038f7043be8ed220f8a402b924
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 648967fb57334605b0673b8615aa57b8
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 543, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b4b34eb77b444c6b990fb3a7fd22eaa
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 553, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37f256eea906431fbdf3a549117d9d1d
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 543, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab4c17c83a784cb1bdc36d70c41fe75e
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: f21b3ac57cb54e2e89664057f4fd74b6
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 527, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: aee0755857c7409882d3ed4e093b6818
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 489, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6becb1283d9e43bc8e7ce5973136d897
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 483, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99f2e4956503489cb9289b9097752db6
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 477, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff4c012e40c64e48a44876c1eab2bd35
- **158.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [447, 500], "release_at_end": false, "star; refs: 1d136598e9b846478eadc2cd959b1d00
- **158.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3164; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 477, "y": 486}, {"buttons": [], "duratio; visual=unclear; refs: 918b64cedf4c4679ba8af4486a7181d9
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 463, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8464417e41e49d5a96c9fe950f84296
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 458, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: 591dbab898814de4b84b25e454cc03a3
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 458, "y": 492}, {"buttons": [], "duration_ms":; visual=unclear; refs: eff35ac5f80241669dbdf4219b0cd58e
- **159.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [458, 492], "release_at_end": false, "sta; refs: 648de7a283414c649845a0c65f49efcb
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3196; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 458, "y": 492}, {"buttons": ["right"], ; visual=unclear; refs: 41eea24bb79d4f61bc0e81befbc2f754
- **160.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 444, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8be06d72a574ef6856cb12007410997
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 412, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1db51f3a38d84e6b80a2f13d05484fad
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 390, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce5761f6a16440d2b3c6147c638945ff
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 489, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9350d14c7d945b297e4bcb29887541e
- **162.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 513, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49e629c79cb64d148f76539c02b01642
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: db81cc0ba7674590a27cea7251d1c852
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 164.2s; refs: b3ccc127405e4370beebe7532c871dcc, 24696c5e6a274d949b76f52236a1d1e5
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f11"], "x": 161, "y": 322}, {"buttons": [], "duration; visual=unclear; refs: b234d62979074878a908e9b4ab72faaf
- **165.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [161, 322], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7406bd59365840759ac6a132eb7deb17
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 170.6s; refs: 29bad7a7a8a843a587d63bd7e212fa0d, 592ce8707e6945cf92e620388642d415, 7d2478e4b1804bee8b38a50a81b9bca9, +10 trace refs
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r"], "x": 161, "y": 322}, {"buttons": [], "duration_m; visual=unclear; refs: b1a7b50e1dce461fa293b1ef5f478489
- **172.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["r"], "mouse_endpoint": [161, 322], "release_at_end": false, "start_f; refs: 6d7f2e4052c449e590c6454000a62685
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 172.6s; refs: 3cff0fb7e35b4c6abf44fa0b72591e5c, 0d6808dffebd4d2c9598b3ec2db71a77
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0870ae0090124194bd534a6346d5a58b
- **173.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["t"], "mouse_endpoint": [161, 322], "release_at_end": false, "start_f; refs: c888e32297b84feca0ac77b9b4cbbcba
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["t"], "x": 161, "y": 322}, {"buttons": [], "duration_m; visual=unclear; refs: 52e5eeaab60146e2961ebb7711b00b02
- **173.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a243329e46145aab340aac189c40ce8
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["y"], "x": 161, "y": 322}, {"buttons": [], "duration_m; visual=unclear; refs: 4b90112fa0aa461f87db2c17e93c6c9a
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba825172e6f64442994041ec02353fec
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["u"], "x": 161, "y": 322}, {"buttons": [], "duration_m; visual=unclear; refs: 7bdb163f098e4e8aa0d24233cbe71db3
- **175.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3ef876903164f98b3f911de53c4ca1d
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 161, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55fdcd87ca324f7fa5b5c1f6f63fa83a
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["i"], "x": 161, "y": 322}, {"buttons": [], "duration_m; visual=unclear; refs: 9608daca98ee49ba95954210708ab90b
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 136, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c6832614a264e0091085398af45c38d
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 121, "y": 286}, {"buttons": [], "duration_ms":; visual=unclear; refs: a37b6d2f3f834d26825433dddced768e
- **178.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 79, "y": 267}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7a43b2b7e5c547f7b52ad7dfe94d7257
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 103, "y": 237}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d51cb184df84f388631bd6bdb3d6e5d
- **179.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 109, "y": 239}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7cc22dfaeb5b4d08be18909a56734aef
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 101, "y": 254}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b8f00b14d1f4569991aa315a713278e
- **193.97s | G4** Inputs released during interruption; refs: a0db07f21ffd4ac3a7178dd327b52132

### off_line — lumine2_four_games_180_seed67_force15_01_r01_04_off_line_off_line

- **0.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 1.8s; refs: 7e0942a4a811455cab8ebedf56bd1ec2, 3a8fb8025e94420dabcc40e80ecd34f6, cf101087ba3243f79340258b380da4de, +4 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7d8a24cb74f8499b9a31982dfbcbac05
- **2.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 6ca4dd50eabb4611a7e12385683e3536
- **3.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 21d11fd121f74ebd8981f87f5aa5b685
- **3.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 27 times through 9.0s; refs: 07a0e5cec43546b583adf72ca94c84eb, 7cfd47ef840a4b528c1549686f051dbb, c47a504c83414f1cb4bd8f367d8f0dbf, +24 trace refs
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a94e2651139c4750939d10a43ac0076e
- **9.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: eaa9d7cc84f445649bb838204c31047d
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 10.8s; refs: 0fa84eab1388441b8eaa942775da1e57, de0a6135a06544c7b5d5c1061a3d3986, 72471e19f01c4b61aa8ddd756358a180, +3 trace refs
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 96598dfb28fc4b3e80c48c08fc2ce1b1
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 12.2s; refs: 088760e837ff4869b0f97c9f85887683, 53244caf2e664b57907604baa1f70ccb, 728bc7f5ea83403e9ad2281eeede47a6, +3 trace refs
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: a0049b4d9f3642cb980a24f9657025e4
- **13.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 32071d47e46140ff81938f58a654a772
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 16.8s; refs: 12d4e86c749a40788dafc18b9c486b11, 1c9a934bc6f34b9c835bddb4730619ab, b9f78eb4c64c44ca9f6066e229d56573, +13 trace refs
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 407e15d3925b46cfad973e5b280ad9b7
- **17.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: f3f17fcd7f8644d8ad0598c8e671bcad
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 16 times through 21.0s; refs: 2955cad0a42a412ca6b47e8aae83616f, 35ade847c81f4c65b0c1a338affb8c16, dc6cc4cd79d74fafa498c9eeb662f0e4, +13 trace refs
- **19.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fbd3664033ef40878c90d24d6411b864
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 928670546c2146ba930424da6633154a
- **21.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6a9b7e1c233d45f498f5d17eee934d39
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: a2668d72f6d84526bc2bc7d3e3e41b2e
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8752f10d22342a88e3cb2ad04d680d9
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 27.6s; refs: e6da05d3bc6c4490917fc66344511171, 2eea78c20048470da1e6c7997abc8793, 1f163c6355554ee9a80fae014cd8ca25, +20 trace refs
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bb33519dec34ca29d314559595791ab
- **28.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 867728c4018d463aa58cb13561532dd8
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 28.6s; refs: 440e732e8f56421795589c70dbef0eb3, 6f69d017583a4d86b5e92254ba613c5c
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba72405e84c7469294b2f900f3097eeb
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54b6ea01cc984864b98e1bb631001126
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52d8b2a9646544a4bcf68ac577714b69
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3c0b3bc42ce24c0a871e225d595277cf
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: beb79f841dd9465fb2754158817c9fba
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: adf57ab3bede49bc9ee138c65c26dfdc
- **30.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3139222dd9dc4e25bc3111289199ba2a
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 30.8s; refs: f02e314346a94b3fa2109af28172e47e, bb00b420c5874ceeae6de590d318811e
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c724119adff44716a8a4e30628a304da
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7725a4fe95141428f15272b39b4b603
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 0914570387484aa3812d8041b0fb4fc2
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 33.4s; refs: 74dfae9bcc0c43b782a6c199b9d3b7b9, 9a5526113002482bb244e03efd3316d5, 48744e4426f8483992c952796b43d751, +7 trace refs
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffc811b748fa47b2be2eec9153f31892
- **34.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: ce4f13ec017b41b9bf78716a5f3e96ab
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2e66e2df8b784e2d9376dcc018172ded
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 31 times through 42.8s; refs: 26fa6dab78fb4b2f9c3b6a019b1bc696, 51a820c5dffd4fd6b37ee82dfa63232b, 06f9f4cc7f6d46e4a9a4e641b5a07b2b, +28 trace refs
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e107f2f798a41c4ac559d532b2e915a
- **43.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 913032534faf4b12ac766b71cf3b022e
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 22a6f81f2e3c4d81b11872b15913d74f
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 47.4s; refs: edda7e74e3df4773b4772776a8a22171, ce15269f8c224d7893f3785e8c465ea0, b1e3c293d30e4e238d5004d1e757f2f2, +13 trace refs
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee321e50e96f49459517d96713dfafcc
- **47.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 9407d878bb5046a78e41766e2dca79dd
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: eb10981674c5488782fe21c2ea362ee6
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 49.6s; refs: 29c5ac5aabdf44159e029e4553030c3f, 31f02d6cd0734c7c9b3bc18abc9fd10b, 96ce305979b448efb6ddf6e5e178e3d0, +6 trace refs
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: a16e1f9095cf4215bae5227312e6166d
- **50.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 319d53f4109a4184b8fe084dd9f89047
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 54.0s; refs: fe064837f5824faf9b7d961c945e89b8, fa5799b5780c43cb9bf1731c2015efc4, 9b9364c9b5b045c29247de8844c4e1bb, +12 trace refs
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2af47a2cc88a45fa83cf2f276cae8116
- **54.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: dfb08cf1a8b14cf9b09ca97bea7e7e53
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: dac09005240b41839f3e155c7f301a5c
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 55.2s; refs: e0457aef6dd4424f87a88ee70bd0428d, abb52cb0dc8b4860bfcd63faf9b739a7, 82ce6f9f78c1471aa9b835d9efd4c114, +1 trace refs
- **56.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 827c4541e93a45c0b92fbf9bf766ffb2
- **56.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7c96ac045dc745259f58a91f34c63372
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 46b77d86c591412697bfa195b9d5dbf3
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 57.4s; refs: 37a597934eaa4730b71f3a07def56ac8, 33aa9eb722ae4c429223c90a0751558c, ae4a7c875833426ca59e4d9976d390a5, +2 trace refs
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 050dccbe218246039c27ef63325ef51c
- **57.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 3c8c2e71db584816a4d827f3f47f2fc4
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: f62fe3a8e78e4e568a76a657f2c3434b
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 58.2s; refs: 258943f0551b45eb8f8aa7ac7edac853, c2c9a2412cbb425abd0640cd0c3f7dc6
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: adb83b3307fd473cb8166081c0abfce1
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: a9188d2a48944e27a7b4aac3421b610a
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 62.4s; refs: 9230205668c94cecacf48e10aa169e9c, 73344c013e00470fa1b2777ad8389d0d, 6822af4b0b0844a2bafc1c67c6b53076, +12 trace refs
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 8d5c95fa1b3f4a9091e51bb4f1a7b374
- **63.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: db36b9db218148c8a1d24d30ce8fbe65
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 21 times through 68.0s; refs: 96bedfbe923f40c38fc0661d7c73dc2a, 7c70d136009848a6977ad10edc159ea0, 69a0cdf92eb347bdb3af42c864caa7f6, +18 trace refs
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 69.6s; refs: 16aec1876c5d4e63972dcfccb5c34e13, f142fd4f8cd743598a355215dafacb87
- **69.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 4d4c16e6fb0d4a0d810d8ee57719cb66
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 75.6s; refs: 1149f32c65364faa91566134559d4f39, 231e92bc896f4a0e9e6477f6be447169, a76997b1fe364736bb030abc47a339b6, +20 trace refs
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 360a922b23d6477c992f47f3a6dad35e
- **77.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a2a99a1d0221460d8a16354c31eecb0f
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 79.4s; refs: 09aeafd6108f4d5c826d64613fa4f47d, 669b00b539e847de9b6c87414b57a238, 6eadd02938ab4bd3851b8d94c79f9d7b, +10 trace refs
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: ddf1acaaa303421998221944be1f5323
- **80.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; repeated 3 times through 83.8s; refs: 3521f7f79e2a488587cc593f7278fb1f, 0c7432dad3c2445396df3f2ecedd2abd, 760ea0893c3b448cb8ff9fb3faff6ec8
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 81.4s; refs: c3ab0e0fa5b94c9c9bdf0683907aed12, 8523feeba615432d92bdbf26f701ed7f, 288c5b07ee1a47498147ca1f87ee6e4d, +1 trace refs
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 799588359061415c9c25277346f002d4
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: c19982a952fe40468b8c272fd9a4935e
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 83.4s; refs: 0076ffd21e4a4d6bb7ea6aa1943818e9, 241e7b36ed4449a980cfd0f5f2f82629, 2ac75cb8abd740398ae9c332010e457d, +1 trace refs
- **83.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 3c0674a9223548d39a391d0bd97e6d7d
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 9ef8d73d7e6c491c94091fd0f104ca95
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 85.0s; refs: 4c297ed8388e4db19278782c25569ee5, a5b4d42658bf4e7581b60d12f5486d29, 97acd4f9b21e4ddaae6d7d08662c6a1a
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c755e2b7584c4eb89d26626247fab0ba
- **85.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7c08322ca5694becbc22f9f1c19fd20e
- **85.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 320}, {"buttons": [], "duratio; visual=unclear; refs: 12def5d1db17450594d720dba372b2d0
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 320, "y": 320}, {"buttons": [], "duratio; visual=unclear; refs: ba2187bd1ffe4beb9ade4d21df6545c5
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 88.6s; refs: 1c78e5f742b8475ea2e77be577a37209, 933cf4bbfcc940029fb530e5e8ce8637, 1d0cb53719124538b3e932c5cdde0ca3, +8 trace refs
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 5872cc13c47c45cc8816841c2e5482af
- **89.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6e25ca5bca7d468cb1e560ac7302f7ff
- **89.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 90.6s; refs: e7af092fbc5148a3bfd6af98c8e30d4f, 47e428edd4b246418b34341fb0da5b6d, a65b07d315d54b78adc78d589f5e56b5, +2 trace refs
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: adcbb54ecbc440a2ad467b34b7330f8d
- **91.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 85afe093cce04b21bf6a6909c8efd9d3
- **91.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 8a2fb18ff61540399aa17549bfb6a3c5
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: 078942bacd2247df855fd7ce2f043304
- **92.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 38 times through 101.4s; refs: c92f22b7eef047309c2dcc81c5b6f362, 7b7c841c8b3c4056806bce046b7bea4d, c211bce613e24dbc9beea2c4f2ea8eed, +35 trace refs
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa9e1bea8e2c4c509763eda0b1b8ef22
- **101.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d4d67fe82c2942b59ff19f28fb290992
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: f756190882ab4983b1180ea9c6888ba8
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 103.8s; refs: 916faff628d94a4a87a9d234add1d777, e0135dbf1cb34b8ca444e77bdd30492f, c98a06247338491fb63e8c166b5a7359, +7 trace refs
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 106.0s; refs: b100f68ba7214ff69830a5ca06eb1bfe, 556c310756de44029fdadf7e1d6b08f2
- **106.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 4b6e22bf0d4f4f82824112b8a6e90c53
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: fd82b9da416541b3bd78c54ba31217ab
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 107.4s; refs: 641fdb129a574e298fed3e40c9aa4f4f, 98f417daf7bd49d1bca45966c9ccf247, e559e7acbb9446fa98e51cd972f578e9, +3 trace refs
- **107.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72683cd56f8d4de2a59c544ce6843e79
- **107.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: cbaa58cb95b74ee3ad07c7789eef5d34
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 108.0s; refs: d389e239a3d84bc1b052b1e8e249f65f, a48bd7eb236345058f4a38ea97c67c6a
- **108.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 29 times through 115.2s; refs: ea2f89325d1142cbae5b740345c2ca5a, df649196091b4dffa7aa206bbe698296, 2e954089845d49e78516db81b74ebc2a, +26 trace refs
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7403201997364fc78917a543a13ddd06
- **115.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 04ac3c9fb8ed4216b0d523770c1b2f25
- **116.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dbc86fe1afdf4720afbde4d6d455e05b
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 28 times through 122.4s; refs: a283e154aa6d4ce78d85d71080ce552f, 422f676a58ba48e883b97420c6a0a8fa, 6f8865d6561e4f65845ff531d99ec0b1, +25 trace refs
- **116.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b57a4f4c101a4199adf62b4deaf57a94
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 4c5e452e54db4034937da099b36fe38f
- **123.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7213770845244ba9ac62095e54500c38
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 41 times through 133.8s; refs: 78b63ae21d2c45669a215e3cfb50d938, f6a619fde3bf4ad09fe7ced786d0a52c, b7d86b0de859427291cd1270f8cee945, +38 trace refs
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 0bc5443c10a7449b9d9c5a67d563ecfd
- **135.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ec7dfa50af404b38a3384c8032a47b10
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0cdafc76ef1f48c2a20d9b5fe6f3a1cc
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b2726d9505749f4945fdf087fd87edc
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 34 times through 143.6s; refs: 55e3ab84f7d24deda54aed173cdb8b0d, 935a19cea9a24b668614c28fca7d3fc3, 808bb66b08364e769037f859a71f00ce, +31 trace refs
- **135.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: b6bce92632d042e6a07db0748ffa16db
- **135.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 36a455286d5d45e98d7cb5cefae9c720
- **144.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 313, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 7811fcc791a6421192f27f7f77f61568
- **144.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [313, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e1844cdad8234ae7ad1aef3a06ceccaf
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 36 times through 153.2s; refs: a9e5d13c96464c78b7ee79c841366643, ac901e3433b54842b9989e3b2d87bd0d, 2a9be14db695494a9be323b57339afc3, +33 trace refs
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 313, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: b5f5da74ab68492285becd0c80a402d4
- **154.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [313, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5019df2ba19a4c8a92b753a4d7340563
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 155.2s; refs: d48cb489ed744aec9d34c7da3d996745, ba7574a2e62d44cdbc10a627cea61984, 12e356aaa248451aa89b17a92c627f78, +3 trace refs
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: d53191b3b5564f448c048f35e602fb80
- **155.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [313, 319], "release_at_end": false, "start_f; refs: 572e18795c874ab88fba19fb9c78f736
- **155.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 157.6s; refs: 9369a0aee0494541a44f42063cca0728, f83eddac41f448c38021c610af1893fd, e482666eb0c7401fa8d8a85f624dc9f4, +5 trace refs
- **157.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 404177263cd64059913e2bc59c14e272
- **157.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10ff6f0bd9f94eaf8c7d659f1df5b8a0
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 819cf2957b9f4260abb7a247fc413169
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 70ce83e1b4514db7b6db2df95c0860ee
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 158.8s; refs: fcd1f23413e64dc191570442b484c7fe, e34c5df03dd54d17ae7a2e39732d0e25, 4bd08224be1049e8896c9d8f23d3790b
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 3d093b553e4e46e2a65d74f5c308bfa7
- **159.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 162.0s; refs: 36ea39af13104b879fbebebdf420e4ab, 907400a6cfdd45c2b29c5b308a5123d0, 4d17b97712a64badbb404341d69963f8, +8 trace refs
- **161.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14d274da7a4947dcb9e5f5032aab3bd9
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54ebbb222cde4a7cab7d308f21ee0d63
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: c77c09cf643b4bd1941dcadf450c774a
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 163.0s; refs: c63f88cf3a5f44c087a7dc4964ed7532, aa5b3283c21e4fd7b4b9427fb4ba5107, 6cbd5b5cf0c9415fa6f6f0f6657ea81b, +1 trace refs
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29ce293d53ec430aa3061d457f4fe064
- **163.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [313, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 445ec9f564bb4a48bb48226fbc1fba98
- **163.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 313, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 24d9bcfba0454deeb8f0513a287270ac
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 163.8s; refs: cea6f212b52a4b54add0f76c96b6c9c3, 1ad7b6d55a504684b8ef0222cfcb928b
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: a764777085a74969954380a44f8906df
- **164.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [313, 319], "release_at_end": false, "start_f; refs: d466f314d85243beb773f634783f656a
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 165.0s; refs: bbc2cdea5ab24b03956060506e3763b6, b82cae5e064843d293b0edb03263875d
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28a64af418c0420398a4a91d54c2a392
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 34b14e8c08bd4e649de88890b3239043
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 33d0591279554eb5a90ef2df7d4da781
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ba8445a3ec44aa08ce05f1ae365a7f2
- **166.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35d157e79c4f43339d3229917d269fc0
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 0f4aef0961b14b3fb06c02051b7c9526
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aaa5c2847834c0098353dce0cdabb43
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 167.2s; refs: 417af4d38cc445deb1b9639c51532689, d70dd7dd619649a0b43d3b4864fea64d, c132f4babb7b4222bedb3d69b3c3f231, +1 trace refs
- **168.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7e387e4a08624672a968b6ad4ddf7fd3
- **168.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 7360e21e5c1e48198369bdd2b8c75cf2
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb2c79515c15453ab351f120b4b5c81b
- **168.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 168.6s; refs: da6789079ea54f0cac40acbc4b3ec4e0, aa1a15f16bea42418b82707bdf6358b3
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 0be0e10a741e45c1bcfbdd313c30c4bc
- **169.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 71b204b1fcbd404aa7041169a13f7bb7
- **169.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 170.0s; refs: 150c74de6a474f3e929d58b67d83bb2d, c9821e22cee14d46ade7de5445abc468, 58507e2ba68744a8bea19dabe3660e3e
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: af20da26845b41a28f8b65662ae86b48
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 77e8a361815a49cfad13a2a02bb0443e
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 171.2s; refs: ad47b66b3c6641c6a01d8bbdd41beeef, 938abe9bbd2f4c25a58d7a2ef3c5d7ef, 67491c3debce4a2283cf3f1b896fc783, +1 trace refs
- **172.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1a3bf261c5f74454892e05e7d1d42056
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 172.6s; refs: df1c8b8919be4a7eb8874656afeace54, c57b2e6058fc4b88bb07e343203a370e, cfbfd60e3110430f9d99169db94cf9b8, +1 trace refs
- **172.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 961c036d63b14ea680f9cb6ab120a4b0
- **172.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 313, "y": 319}, {"buttons": [], "durati; visual=unclear; refs: 516d7eb0daac45f2bd8c31d7e15954cd
- **173.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [313, 319], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6b7f25c974594542971ced212b698612
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 173.2s; refs: 180803d0951046afb353f217fa388363, 08d4c669c4e44fd7ab88f5f2d612a1cc
- **173.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 313, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: 099bf1da87634475af0f385d5599c569
- **173.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 174.6s; refs: 6c42e2aca4fd400497ff6fee1fb5735d, 33da128b887141eab315993a1210c7c7, 2bdda4bcba974ffe8021163cf2f9ded3, +3 trace refs
- **175.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc5dff85d6814a60821d2a31810600e2
- **175.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 3cf490b281884129b7a0c2782347b528
- **175.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54de71d5aa0b49a7bd4a32ee15bae3f1
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 033583e36388489e8bfc1e6882eeeb63
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 177.4s; refs: b1457f7fcc22481b826ce4f71888f139, 88316aff8fc741018ef0d1f73668c0d3, d72aaedc72ec4d718343c8dc9d987b6f, +5 trace refs
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 1245514c8a1a483381d419dceba3a84b
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 4bf24ae040f14b7f81a671831c34f259
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 178.4s; refs: 29aa9e7c486b4416b027a5e276b252d3, 230475d61f1d4e8da6c894eff5f3f550
- **179.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2f46be1070874020919c2be7e6ce0bcd
- **179.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 313, "y": 319}, {"buttons": [], "durat; visual=unclear; refs: 2599f2dd84264e178e2649d3f2ff7c94
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8bd54de4c642447e820c2c81b6d4b29a
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 313, "y": 319}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 179.8s; refs: e512dfd7dcd14fc096f6457d3a6cbff6, daf2510017b24c21bbb76fdb9d74a488
- **180.29s | G4** Inputs released during interruption; refs: 2e4c7e7d61ae474388337775914c8a07

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 11; Missing evidence: 8; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `28.245s`; investigation duration this resume: `146.561s`; cumulative investigation duration: `146.561s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1389.938s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10.2.67-lumine2-R09 | incomplete | incomplete | 80.359 | 200.0 |  |
| V81-02 | incomplete | incomplete | 66.202 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


