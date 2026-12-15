# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2", "benchmark_version": "V10.2.67-lumine2", "duration_override_s": null, "duration_s_per_game": 60.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2_four_games_60_seed67_gameprompts_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.03974207301892161, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.03974207301892161, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "historical_context", "compatible": false, "reference": "V10.2.64-lumine2"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 9315, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"inference_attempts": 140, "inference_events": {"count": 140, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.42028632800793275, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.053476985995075665, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.4743052919948241, "observation_id": "gga-1:asteroid_capitalist:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.16144430200802162, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010664708010153845, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17239024699665606, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.15601211501052603, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00525549499434419, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1615759190026438, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>5 -10 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.5157783369941171, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0050052949954988435, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5210545209993143, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|thought_start|>I arrived at the game's opening screen, and a notice explained that this game revolves around adventurers in a lawless solar system. I want to start playing, so I move the mouse and click the “Play” button to begin.<|thought_end|><|action_start|>10 55 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.15420320999692194, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005178319988772273, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15961775300092995, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 4, "raw_output": "<|action_start|>55 210 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 140, "tokens": null}, "bytes_written": 4788975, "dropped": 0, "dropped_essential": 0, "events": 2773, "finalized": true, "flush_complete": true, "flush_duration_s": 0.001080998990801163, "instrumentation_overhead_s": 0.13734918473346625, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 147, "saturation": 0, "serialization_s": 0.042669435060815886, "total_instrumentation_overhead_s": 0.13734918473346625, "trace_bytes": 4788975, "trace_writer": {"bytes_written": 4788975, "dropped": 0, "dropped_essential": 0, "events": 2773, "flush_complete": true, "flush_duration_s": 0.001080998990801163, "instrumentation_overhead_s": 0.13734918473346625, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 147, "saturation": 0, "serialization_s": 0.042669435060815886, "total_instrumentation_overhead_s": 0.13734918473346625, "trace_bytes": 4788975, "write_errors": 0, "writer_busy_s": 0.0924966930761002, "writer_terminated": true, "written": 2773}, "write_errors": 0, "writer_busy_s": 0.0924966930761002, "writer_terminated": true, "written": 2773}, {"agent_metrics": {"inference_attempts": 141, "inference_events": {"count": 141, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.24803283700020984, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.022050729996408336, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2706992640014505, "observation_id": "gga-1:blarglike:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.14879236900014803, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.015271755997673608, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16440573599538766, "observation_id": "gga-1:blarglike:20", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.14904713799478486, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00875105599698145, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15808169599040411, "observation_id": "gga-1:blarglike:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.16362117300741374, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0107570910040522, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1749626920063747, "observation_id": "gga-1:blarglike:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.16199705499457195, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009226538997609168, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1715135980048217, "observation_id": "gga-1:blarglike:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 141, "tokens": null}, "bytes_written": 1792905, "dropped": 0, "dropped_essential": 0, "events": 1426, "finalized": true, "flush_complete": true, "flush_duration_s": 0.001235137999174185, "instrumentation_overhead_s": 0.06399120869173203, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 145, "saturation": 0, "serialization_s": 0.027140267498907633, "total_instrumentation_overhead_s": 0.06399120869173203, "trace_bytes": 1792905, "trace_writer": {"bytes_written": 1792905, "dropped": 0, "dropped_essential": 0, "events": 1426, "flush_complete": true, "flush_duration_s": 0.001235137999174185, "instrumentation_overhead_s": 0.06399120869173203, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 145, "saturation": 0, "serialization_s": 0.027140267498907633, "total_instrumentation_overhead_s": 0.06399120869173203, "trace_bytes": 1792905, "write_errors": 0, "writer_busy_s": 0.07297938500414602, "writer_terminated": true, "written": 1426}, "write_errors": 0, "writer_busy_s": 0.07297938500414602, "writer_terminated": true, "written": 1426}, {"agent_metrics": {"inference_attempts": 133, "inference_events": {"count": 133, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.24799079800141044, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.02172645200334955, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.27052670999546535, "observation_id": "gga-1:cavebots:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.18116060299507808, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014054531988222152, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.195496592001291, "observation_id": "gga-1:cavebots:20", "observation_index": 1, "raw_output": "<|action_start|>-25 -10 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.1798041060101241, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.013277322999783792, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1933145460061496, "observation_id": "gga-1:cavebots:28", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.1682061559986323, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.016480395002872683, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18496614600007888, "observation_id": "gga-1:cavebots:36", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.1708864879910834, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.015463777002878487, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18660210700181779, "observation_id": "gga-1:cavebots:44", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 133, "tokens": null}, "bytes_written": 1372718, "dropped": 0, "dropped_essential": 0, "events": 1228, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0008398659992963076, "instrumentation_overhead_s": 0.05321710498537868, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 117, "saturation": 0, "serialization_s": 0.024117997571011074, "total_instrumentation_overhead_s": 0.05321710498537868, "trace_bytes": 1372718, "trace_writer": {"bytes_written": 1372718, "dropped": 0, "dropped_essential": 0, "events": 1228, "flush_complete": true, "flush_duration_s": 0.0008398659992963076, "instrumentation_overhead_s": 0.05321710498537868, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 117, "saturation": 0, "serialization_s": 0.024117997571011074, "total_instrumentation_overhead_s": 0.05321710498537868, "trace_bytes": 1372718, "write_errors": 0, "writer_busy_s": 0.06643667293246835, "writer_terminated": true, "written": 1228}, "write_errors": 0, "writer_busy_s": 0.06643667293246835, "writer_terminated": true, "written": 1228}, {"agent_metrics": {"inference_attempts": 268, "inference_events": {"count": 268, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.19637524700374343, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.341799209825695e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.19694512699788902, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.09763665399805177, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.8574009775184095e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09791433600184973, "observation_id": "gga-1:off_line:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.09792917300364934, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.745099482126534e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09820808700169437, "observation_id": "gga-1:off_line:20", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.10976390900032129, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.624899207148701e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11000927900022361, "observation_id": "gga-1:off_line:24", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.11040401000354905, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 2.5196990463882685e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11062438299995847, "observation_id": "gga-1:off_line:28", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 268, "tokens": null}, "bytes_written": 5616724, "dropped": 0, "dropped_essential": 0, "events": 3724, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0023000869987299666, "instrumentation_overhead_s": 0.15998413189663552, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 264, "saturation": 0, "serialization_s": 0.05699172224558424, "total_instrumentation_overhead_s": 0.15998413189663552, "trace_bytes": 5616724, "trace_writer": {"bytes_written": 5616724, "dropped": 0, "dropped_essential": 0, "events": 3724, "flush_complete": true, "flush_duration_s": 0.0023000869987299666, "instrumentation_overhead_s": 0.15998413189663552, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 264, "saturation": 0, "serialization_s": 0.05699172224558424, "total_instrumentation_overhead_s": 0.15998413189663552, "trace_bytes": 5616724, "write_errors": 0, "writer_busy_s": 0.13086692718206905, "writer_terminated": true, "written": 3724}, "write_errors": 0, "writer_busy_s": 0.13086692718206905, "writer_terminated": true, "written": 3724}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 761, "mean_s": 0.056065, "p95_s": 0.0703, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 663, "mean_s": 0.17466328908159218, "p95_s": 0.4001367519958876, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 761, "mean_s": 0.199128, "p95_s": 0.2662, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 71, "trace_errors": 71}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `832dc1db92474bd68e684f293f4c8774` at `0.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0718bf57cdff43ae840261d85a9ecced` at `1.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ef501d8b3e68413d9dbdbe572941cd9f` at `14.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `696696f0a65248a8905c69c1733d2298` at `16.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `39fca591c5eb4417a9d59ff1271473cf` at `25.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7b7a116a78f34c368762c95f477fdbb5` at `26.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2a2054ed8d1e4afc9009684efcc313f0` at `29.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `7f752ed8f8934b9e8c60fed2fcbc4871` at `38.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bfb23a3736c747b0bce1ddef5424e49a` at `46.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `8354decee32f446b8c62810292ece24b` at `47.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `3d8ad5b1816441dcaf8fbba1feb0ab09` at `51.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f4007093b74a4dcab25e3b5f8aa96c8f` at `52.2s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 682, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 682, "valid_empty_actions": 368}`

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
Value: `{"count": 6, "samples": [{"duration_s": 10.6, "end_s": 41.8, "first_observation_id": "gga-1:asteroid_capitalist:624", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:828", "lifecycle_owned": false, "preceding_execution_id": "39240797783543dfadb513bb8f4402a5", "start_s": 31.2}, {"duration_s": 22.4, "end_s": 30.8, "first_observation_id": "gga-1:blarglike:168", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:608", "lifecycle_owned": false, "preceding_execution_id": "bf567fdd8e404339949a7fc91772cbe2", "start_s": 8.4}, {"duration_s": 9.2, "end_s": 43.8, "first_observation_id": "gga-1:blarglike:692", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:872", "lifecycle_owned": false, "preceding_execution_id": "a07a82658d6f450c914b456f0b27afdc", "start_s": 34.6}, {"duration_s": 10.0, "end_s": 10.8, "first_observation_id": "gga-1:cavebots:16", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:208", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.8}, {"duration_s": 9.0, "end_s": 27.2, "first_observation_id": "gga-1:cavebots:364", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:528", "lifecycle_owned": false, "preceding_execution_id": "c6c5f704eb414b79b67844aadd05a510", "start_s": 18.2}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `128eaadf0e9446f6ad3ad5d8cd2ec6bd` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5029491e4d0640d786940d39431ca55a` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b0156c0603ba42988d9fb16b623d2300` at `34.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `11589fab0bc14b809716449ebaa1d6e0` at `0.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `b93b3b08db1d4b93b465ff58af61b90c` at `18.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `04384589f826481da6dee783e817b4ec` at `19.2s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 135, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 138, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 128, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 262, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 7, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 135, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 57, "effective_actions": 7, "physical_inputs": 1594, "selected_action_decisions": 135, "selected_decisions": 135}, "blarglike": {"completed_actions": 3, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 138, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 21, "effective_actions": 3, "physical_inputs": 248, "selected_action_decisions": 138, "selected_decisions": 138}, "cavebots": {"completed_actions": 4, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 128, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 18, "effective_actions": 4, "physical_inputs": 72, "selected_action_decisions": 128, "selected_decisions": 128}, "off_line": {"completed_actions": 0, "completed_programs": 0, "completed_without_physical_dispatch": 0, "cpu_opportunities": 262, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 58, "effective_actions": 0, "physical_inputs": 1548, "selected_action_decisions": 262, "selected_decisions": 262}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {"interrupted": 23, "started": 663}, "terminal_executions": 0}`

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
Value: `{"episodes": {"lumine2_four_games_60_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_gameprompts_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_gameprompts_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2_four_games_60_seed67_gameprompts_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 663 | 148.781 | 0.17466328908159218 / 0.4001367519958876 | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"lumine2": 154}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 135 | 0.19913093395621723 / 0.3979265009984374 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 67 | 0 / 0 | 421 | 1 | 0.0 | 0 |
| 30.0–60.0 | 68 | 0 / 0 | 1173 | 6 | 10.0 | 0 |
| 60.0–63.278583945007995 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `c4a94b854efd4535bf877fdab1fbded5` |
| 1.8 | 0 | 0 | 0.0 | 0 | `7cdb49ae261f447484d3ba0f5746c368` |
| 3.6 | 0 | 0 | 0.0 | 0 | `d772f5fe8ccf4820b4ff410877f64c43` |
| 5.6 | 0 | 0 | 0.0 | 0 | `3f2b8b17eaca4d7097e3de2410cb2b33` |
| 7.6 | 0 | 0 | 0.0 | 0 | `fdde46eb4a4546d58f9bcaa1356ce481` |
| 9.6 | 0 | 0 | 0.0 | 0 | `a776fa13d44946929361fc1921f7723d` |
| 11.6 | 0 | 0 | 0.0 | 0 | `eba50ea1f0a04c3b9260e15b5b0afc7d` |
| 13.6 | 0 | 0 | 0.0 | 0 | `94913a0703e74ffcb4faa851815b4c56` |
| 15.4 | 0 | 0 | 0.0 | 0 | `b67b3714a1e54e5d8c76a9a7dfa7b6be` |
| 17.2 | 0 | 0 | 0.0 | 0 | `e453a10a0fe444d194a0fbf5cc341c5e` |
| 19.2 | 0 | 0 | 0.0 | 0 | `6bbb1b55b9d143c291425086445a4195` |
| 21.2 | 0 | 0 | 0.0 | 0 | `33430c66f494453db61633d7ba8d6e12` |
| 23.2 | 0 | 0 | 0.0 | 0 | `e2ff130480b0445ea0de3f8ea76f693e` |
| 25.2 | 0 | 0 | 0.0 | 0 | `bdf5762b51a24e0eb7e6f2ac15d3a3e2` |
| 26.6 | 0 | 0 | 0.0 | 0 | `2be5da29d1534acaa0e0d05605fa0d61` |
| 28.6 | 0 | 0 | 0.0 | 0 | `49808ebdfcc547ab860c52f443e0b4af` |
| 30.4 | 0 | 0 | 0.0 | 0 | `6e8918b615334c38a715b68319019206` |
| 32.4 | 0 | 0 | 0.0 | 0 | `b6908735bce2449e88394025cc762286` |
| 34.4 | 0 | 0 | 0.0 | 0 | `ae30f370ed8d4a3ba8059b9c5971fc40` |
| 36.4 | 0 | 0 | 0.0 | 0 | `42c36ba409564cf2b984d88d0f6ed3ff` |
| 38.4 | 0 | 0 | 0.0 | 0 | `5f40416026eb486da821ded2a9b4b49a` |
| 40.2 | 0 | 0 | 0.0 | 0 | `06e0e94a8f824e86a66ed9ac5d8449f3` |
| 42.2 | 0 | 0 | 0.0 | 0 | `3a0a1f5ff7fe4f769b8fd07ca3a3ddbf` |
| 44.2 | 0 | 0 | 0.0 | 0 | `b9036d77bb3f409981c1dc4b0670317b` |
| 46.2 | 0 | 0 | 0.0 | 0 | `a368fae8964d4c6b9f2be443aafd3e22` |
| 47.8 | 0 | 0 | 0.0 | 0 | `4f3ac95870634adf9e5d87f7d1d037ce` |
| 49.6 | 0 | 0 | 0.0 | 0 | `61e4f9019b2c4bbc80900fedd26616d4` |
| 51.6 | 0 | 0 | 0.0 | 0 | `4b47fb36d54145b5b278c3ad92d4bae3` |
| 53.2 | 0 | 0 | 0.0 | 0 | `053be49bfc764cca8276c74da50fb97f` |
| 55.0 | 0 | 0 | 0.0 | 0 | `b213c790a6144a47a9ae2a50cad495a3` |
| 57.0 | 10 | 10 | 0.001736111111111111 | 10 | `36c0ebbeef3f4b5a80c0ea5861f2c411` |
| 58.6 | 10 | 10 | 0.001736111111111111 | 0 | `fde3e6ef09cc4dd6a398046e6426c8f5` |
| 60.0 | 10 | 10 | 0.001736111111111111 | 0 | `1e62589b5af5422788277a75609026cd` |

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
| CPU | 138 | 0.20651766640514616 / 0.5206893290014705 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 72 | 0 / 0 | 3 | 0 | 0.0 | 0 |
| 30.0–60.0 | 66 | 0 / 0 | 245 | 3 | 0.0 | 0 |
| 60.0–78.09508226500475 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e630baed833e4e578e4186a3d4a5fd82` |
| 1.8 | 0 | 0 | 0.0 | 0 | `f412a364df0c47f6a3a3975b0f73f77b` |
| 3.8 | 0 | 0 | 0.0 | 0 | `88341d656e754c888109e2488700efdb` |
| 5.8 | 0 | 0 | 0.0 | 0 | `3470eb74e2f2487cbca6bccd755d5a5a` |
| 7.8 | 0 | 0 | 0.0 | 0 | `409ddc15557e4697b1bf20fb656be547` |
| 9.6 | 0 | 0 | 0.0 | 0 | `4d8f91390ed5452f9a26db0676b2bed0` |
| 11.6 | 0 | 0 | 0.0 | 0 | `41e06c53212d4fb0bf48c092c19eb411` |
| 13.6 | 0 | 0 | 0.0 | 0 | `afbf8b7939b44b2ebfd03882ff015b80` |
| 15.6 | 0 | 0 | 0.0 | 0 | `21421df464b24e478b3643267bd526de` |
| 17.6 | 0 | 0 | 0.0 | 0 | `d48d068aa5d048ef94af975905a8fe99` |
| 19.6 | 0 | 0 | 0.0 | 0 | `17462910af9d4c8cb2a51cb4e7c86abf` |
| 21.6 | 0 | 0 | 0.0 | 0 | `5540db815da8407d9ccc21f9572fa247` |
| 23.6 | 0 | 0 | 0.0 | 0 | `6969393d3cd440cba4d8ca70cad44ebe` |
| 25.6 | 0 | 0 | 0.0 | 0 | `294745c6d295474b8969eff5b7c4d822` |
| 27.6 | 0 | 0 | 0.0 | 0 | `9c22831b498e432690f438393f190109` |
| 29.6 | 0 | 0 | 0.0 | 0 | `1b847e54482947cda96232bd66572592` |
| 31.6 | 0 | 0 | 0.0 | 0 | `b5d2000e5320493c8e26102c1f9159a4` |
| 32.8 | 0 | 0 | 0.0 | 0 | `d547e7fb4eff44d0be918f31d7a01a01` |
| 34.6 | 0 | 0 | 0.0 | 0 | `df0d3b03a6a44418ad3fd05febc29a0c` |
| 36.6 | 0 | 0 | 0.0 | 0 | `b334e3c8ca0d478f8fd51be67a9a0cb5` |
| 38.6 | 0 | 0 | 0.0 | 0 | `9a56023e86124f9ca4ddad73710326bf` |
| 40.6 | 0 | 0 | 0.0 | 0 | `75128345b8094d06be82da457b1c4696` |
| 42.6 | 0 | 0 | 0.0 | 0 | `a053254f0a124d9395249dd613d08c1f` |
| 44.2 | 0 | 0 | 0.0 | 0 | `d9d7a896a5f24619bf9e9ac93521c5f6` |
| 46.0 | 0 | 0 | 0.0 | 0 | `456a78812ef44b84a7ba324f940a1578` |
| 47.6 | 0 | 0 | 0.0 | 0 | `7500fe50a8844b21ba668610ce63cf7e` |
| 49.6 | 0 | 0 | 0.0 | 0 | `6a045e4e35334361af81ab9c63a3deee` |
| 51.4 | 0 | 0 | 0.0 | 0 | `2939b5a4d12c40d1b571bed801221504` |
| 53.2 | 0 | 0 | 0.0 | 0 | `57a4af1058b140799561404dba8bdff7` |
| 55.0 | 0 | 0 | 0.0 | 0 | `b115444acd964bbb9bf50f5bf9d1354f` |
| 57.0 | 0 | 0 | 0.0 | 0 | `1147320c54b74e6d8b8a68a817ce321a` |
| 58.8 | 0 | 0 | 0.0 | 0 | `1c4b0a559e834a2a8207ea00091fe007` |
| 60.0 | 0 | 0 | 0.0 | 0 | `900f7d21cee340d784a0323ed409ddb6` |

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
| CPU | 128 | 0.23280962315675424 / 0.4039009999978589 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 64 | 0 / 0 | 18 | 1 | 29.0 | 0 |
| 30.0–60.0 | 64 | 0 / 0 | 54 | 3 | 30.0 | 0 |
| 60.0–65.8773872610036 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `95dff9c079724c52bdcae64b4eeb6ca6` |
| 1.8 | 2 | 2 | 0.0033333333333333335 | 2 | `14f2af3c67b1498fb7c522a258b485c1` |
| 3.6 | 3 | 3 | 0.005 | 1 | `2dee85449083419ca572753511d21acf` |
| 5.6 | 5 | 5 | 0.008333333333333333 | 2 | `a5fee8661ce047fab32ad4210ac76c38` |
| 7.6 | 7 | 7 | 0.011666666666666667 | 2 | `1cd8190f83ec40f7aeef4f43c0345294` |
| 9.4 | 9 | 9 | 0.015 | 2 | `36c696c6eb3f4299a4bcfb0cedf2f658` |
| 11.2 | 11 | 11 | 0.018333333333333333 | 2 | `5df3d46fb0ab433d8be6a52c3766fbff` |
| 12.8 | 13 | 13 | 0.021666666666666667 | 2 | `a8a57788fa2e45bb8157c5703c4c485f` |
| 14.8 | 15 | 15 | 0.025 | 2 | `f89dcd75f0c042aea8032ddbcd6ddf67` |
| 16.8 | 17 | 17 | 0.028333333333333332 | 2 | `83eb6d1e38f244d8bfc17aa6afc9e534` |
| 18.2 | 18 | 18 | 0.03 | 1 | `8f662101a15a4600937b2cde07297149` |
| 20.2 | 20 | 20 | 0.03333333333333333 | 2 | `fe3ac9b9dcb343bfb146540351bfc1fc` |
| 22.2 | 22 | 22 | 0.03666666666666667 | 2 | `541217257a6f420cb0cb684ad0ac0efc` |
| 24.2 | 24 | 24 | 0.04 | 2 | `9c593a4fb98749c1a4a0371f49d9cf26` |
| 26.0 | 26 | 26 | 0.043333333333333335 | 2 | `f0f25db92a49469aa02cc4e63fd36ccf` |
| 27.8 | 27 | 27 | 0.045 | 1 | `887f939280104e3ebd811d39e977f21e` |
| 29.4 | 29 | 29 | 0.04833333333333333 | 2 | `fb9a17aa1cd04ba1a173817928d6534b` |
| 31.0 | 31 | 31 | 0.051666666666666666 | 2 | `0c5c5875a1f84c9393d4548152902d25` |
| 32.8 | 33 | 33 | 0.055 | 2 | `2198ea5f52ca4aabbb728c7823678d5d` |
| 34.8 | 35 | 35 | 0.058333333333333334 | 2 | `aeb05498dce44beca8c05d2f3fda29a3` |
| 36.6 | 36 | 36 | 0.06 | 1 | `7cd0e691376e4bfdaab69c9a17ef0b34` |
| 38.2 | 38 | 38 | 0.06333333333333334 | 2 | `b616bb5ac5504757ae26fd1968c4fc9b` |
| 40.2 | 40 | 40 | 0.06666666666666667 | 2 | `e96c2cab8ab84201b2cbf20c2701da40` |
| 42.2 | 42 | 42 | 0.07 | 2 | `59e497f889964748b742e8179b96a827` |
| 44.0 | 44 | 44 | 0.07333333333333333 | 2 | `121caa6659614a1d936448b5edbdc955` |
| 45.8 | 45 | 45 | 0.075 | 1 | `785a63d5865d4f61ba55099df1bba46b` |
| 47.4 | 47 | 47 | 0.07833333333333334 | 2 | `546638a5570b4c7395241445a1c7b874` |
| 49.0 | 49 | 49 | 0.08166666666666667 | 2 | `cbcb05aa22ca4b098c1cdaed42ab27c3` |
| 50.8 | 51 | 51 | 0.085 | 2 | `ea0890c979bb4ba1824cf32340afacc0` |
| 52.6 | 52 | 52 | 0.08666666666666667 | 1 | `3802f318fa5843c69eef25741aa5b219` |
| 54.2 | 54 | 54 | 0.09 | 2 | `c9b1a7f5465e4bf69274180a37e252c4` |
| 56.0 | 56 | 56 | 0.09333333333333334 | 2 | `1339798baea04bbc89ca9cefd4f534cc` |
| 57.6 | 57 | 57 | 0.095 | 1 | `8c8249e2e34d4e2598bbc518c308289b` |
| 59.6 | 59 | 59 | 0.09833333333333333 | 2 | `4ed2ac8b0b374615aaca71c5fd099667` |
| 60.0 | 59 | 59 | 0.09833333333333333 | 0 | `b16038fa2ae8490a92fac9bcc18852c4` |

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
| CPU | 262 | 0.11687028568332664 / 0.13560348300961778 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 135 | 0 / 0 | 157 | 0 | 46.0 | 0 |
| 30.0–60.0 | 127 | 0 / 0 | 1391 | 0 | 0.0 | 0 |
| 60.0–60.12201122500119 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `0a385335da7a426cb41a233739a6d5a0` |
| 1.4 | 0 | 0 | 0.0 | 0 | `46c6cb12eece45f0b3d6b6991f8b9734` |
| 2.4 | 0 | 0 | 0.0 | 0 | `c88f9c27074c4aba888228f3ce54e386` |
| 3.6 | 0 | 0 | 0.0 | 0 | `f08f3dc20bfc4afda236ffe11ec6ee30` |
| 4.6 | 0 | 0 | 0.0 | 0 | `78369a21e9324a2fb01ee13e87e2208d` |
| 5.6 | 0 | 0 | 0.0 | 0 | `9f18098d9f1e4e65aaacdf9ac9a2ce1c` |
| 6.6 | 0 | 0 | 0.0 | 0 | `46c219cae3da4402ba1e376557148d9b` |
| 7.6 | 5 | 5 | 0.006402048655569782 | 5 | `2ce64f63d0b042579b25cc22202c826e` |
| 8.6 | 11 | 11 | 0.014084507042253521 | 6 | `9b0e80e459e04a219c2ac3bb0439f96c` |
| 9.6 | 17 | 17 | 0.02176696542893726 | 6 | `62db040b75714f8cbbc5af6a5dba9074` |
| 10.6 | 23 | 23 | 0.029449423815621 | 6 | `4d51cdb8d06c41f3a45d84394309db52` |
| 12.0 | 32 | 32 | 0.040973111395646605 | 9 | `39f99debeef94f3faf1ece1068c3a16d` |
| 13.0 | 38 | 38 | 0.04865556978233035 | 6 | `468cf524699940d697ed2d3470c4920c` |
| 14.0 | 44 | 44 | 0.056338028169014086 | 6 | `896f2f4d9a5442bdac8747a61e7e7b28` |
| 15.0 | 46 | 46 | 0.058898847631242 | 2 | `84f3073dd5eb4d408cfb83834fdf34cd` |
| 16.2 | 46 | 46 | 0.058898847631242 | 0 | `04eb7a9c89184a5b86186045193b4e65` |
| 17.2 | 46 | 46 | 0.058898847631242 | 0 | `3f6a22d9c2234d8fa691a48324a3b236` |
| 18.2 | 46 | 46 | 0.058898847631242 | 0 | `279c6cbc102d483483fdc264206374ee` |
| 19.2 | 2 | 46 | 0.058898847631242 | -44 | `5a36d5fe21234ab0983c8bffe0c7d295` |
| 20.2 | 8 | 46 | 0.058898847631242 | 6 | `9fdbc4056955476c9c256a0b97e7f650` |
| 21.2 | 14 | 46 | 0.058898847631242 | 6 | `8577b975388c4761923aa14ea579820c` |
| 22.2 | 20 | 46 | 0.058898847631242 | 6 | `95632ddf2be0489ca7fcc1d025710501` |
| 23.2 | 26 | 46 | 0.058898847631242 | 6 | `26e078f725184c8f8c674e481aa682f5` |
| 24.2 | 32 | 46 | 0.058898847631242 | 6 | `0e1ad385571d4775be5dc4e09ffebc15` |
| 25.2 | 38 | 46 | 0.058898847631242 | 6 | `e2e46659dd7444cf81c4cb8aae43e48a` |
| 26.2 | 44 | 46 | 0.058898847631242 | 6 | `b74386ef4a614318ae76364db32698e2` |
| 27.2 | 46 | 46 | 0.058898847631242 | 2 | `f29ddfc5648e49848146969a634d6e55` |
| 28.4 | 46 | 46 | 0.058898847631242 | 0 | `353d460d0d1d4ef2af78c106ecb6bf92` |
| 29.4 | 46 | 46 | 0.058898847631242 | 0 | `718d5d86e3974bd390df718ae15836ee` |
| 30.4 | 46 | 46 | 0.058898847631242 | 0 | `1d22edbb0b9342f5b05c518757e67c1c` |
| 31.4 | 46 | 46 | 0.058898847631242 | 0 | `0fe26b2cdc024cfdb67b0e7923537fa8` |
| 32.6 | 46 | 46 | 0.058898847631242 | 0 | `76169cad10c94393a03b2c54964a9ac2` |
| 34.2 | 46 | 46 | 0.058898847631242 | 0 | `79e166f1febf47ffbca288345310655f` |
| 35.4 | 46 | 46 | 0.058898847631242 | 0 | `6842520dff7d4f69b75c80dab113475c` |
| 36.6 | 46 | 46 | 0.058898847631242 | 0 | `92fb178ac8414a2fa03d2887e9ad15f4` |
| 37.8 | 46 | 46 | 0.058898847631242 | 0 | `f71a0eff4fb845928e8b82a7a9087db3` |
| 38.8 | 46 | 46 | 0.058898847631242 | 0 | `893bb6166e8544659482f2fcd0a4e71b` |
| 39.8 | 46 | 46 | 0.058898847631242 | 0 | `46427b07d41b470080713ac2392e518c` |
| 41.2 | 46 | 46 | 0.058898847631242 | 0 | `9430a1480b43446d8baffd09cc025497` |
| 42.4 | 46 | 46 | 0.058898847631242 | 0 | `2519f3ad28a948a1b45d9093a669f8fa` |
| 43.6 | 46 | 46 | 0.058898847631242 | 0 | `ef8262d535464e269d49018669d2a252` |
| 44.8 | 46 | 46 | 0.058898847631242 | 0 | `c8b77c3cd5c642b89ea06228d4a7da96` |
| 46.0 | 46 | 46 | 0.058898847631242 | 0 | `f505a36f43f8454b8a97aa393370c70c` |
| 47.2 | 46 | 46 | 0.058898847631242 | 0 | `b6bb9c4439e649e794affc27bdf4db1b` |
| 48.2 | 46 | 46 | 0.058898847631242 | 0 | `19f4ef1d1b6f41888453da92ea3de5f9` |
| 49.2 | 46 | 46 | 0.058898847631242 | 0 | `ca331973c8ec432ba7407578d60bd7f4` |
| 50.2 | 46 | 46 | 0.058898847631242 | 0 | `53087190c1984d84b9120766d52f34c2` |
| 51.4 | 3 | 46 | 0.058898847631242 | -43 | `1fdd78f02d9a4a37aa7a59b019e85a14` |
| 52.6 | 9 | 46 | 0.058898847631242 | 6 | `21f6cc2fd37147838182a86c5801a536` |
| 53.6 | 15 | 46 | 0.058898847631242 | 6 | `5ffd720eb92d45389ec544769aec8b8c` |
| 54.6 | 21 | 46 | 0.058898847631242 | 6 | `8e923d2c140d40dba0e78729d75e946d` |
| 55.6 | 27 | 46 | 0.058898847631242 | 6 | `6bbdb36d55b94a6c8eec0fb726d96621` |
| 56.6 | 33 | 46 | 0.058898847631242 | 6 | `717b011f2bef48ac995e01a74bb89035` |
| 57.6 | 39 | 46 | 0.058898847631242 | 6 | `d2da03fce89247d7bf30162658f83d65` |
| 58.6 | 45 | 46 | 0.058898847631242 | 6 | `105ac8f932db423c85d961900e8341a1` |
| 59.6 | 46 | 46 | 0.058898847631242 | 1 | `3b7903e7cf5341bb905f9619e638c2cc` |
| 60.0 | 46 | 46 | 0.058898847631242 | 0 | `5a8b2c3230a84a96844db12bc297cf24` |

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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 95 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 48 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 88 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 73 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=95.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=48.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=88.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=73.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2_four_games_60_seed67_gameprompts_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e93619c9667041b0a9dc5720be1f48ca
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bb119d48b35e44c3ae32fa2441fd5ed0
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28ec131096aa419aa84445324e427ef0
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a09719fa8fb458186a6193eeff1a782
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 588}, {"buttons": [], "duration_ms":; visual=unclear; refs: 061bf8e0717e415e8fc108b752e3a16c
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 607}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88ba020b85eb41fcba76704a73375dcd
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5757c9a73d1e4db1bb5027be89d88f48
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36e887bfb47a4b0f81fd04ddb64c6ff5
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bf5af3c29fd4900a9b872b25624a0ac
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: c12bd903ba8142caaa80de5e44b5a645
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: a68ef4e00e1b4193a3cca628a1e915ea
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0087ea7f5eb0420ca37d0bcb265cf0eb
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 757, "y": 534}, {"buttons": ["left"], "d; visual=unclear; refs: e09adff196334884bec2919deb6a5c12
- **6.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [757, 534], "release_at_end": false, "star; refs: b8df838eff6848b5af8515a34de915a4
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3f7e169066a4ecda071c86384ffe98d
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d9415249d374dab8509767bd2a0db37
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50bafd13e263431bb5ede05b45eba6fe
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: e90548a878094489a845aebf0f91201a
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: 612915a1ed1748c197681ffb630ab630
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51f8812648914fc99e285977e3592d5a
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30788a6adc754fd880dab523aa111bbf
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: db283c8605054d6198a6b18b0698d79e
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 627, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e6410ad410849679e39359a0ba9ff4c
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f822f82a65a4707bcc4d4dced6f7e0c
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29ac1ae686e4448cb01c506df09309c9
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98c50e76bcf44708b745ba5fda4b50f0
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef3b7f18c5824b65821a4b5b4a3819ae
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e1daffa75e34d0ba373d4630156807d
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ed2f5b715e6475faa5c06f97de9b6c0
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6aefc5511a84fcd90f4488ce5566701
- **12.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [739, 489], "release_at_end": false, "star; refs: 1fa9b8b54208432fb2d804c76bd376af
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 740, "y": 494}, {"buttons": ["left"], "d; visual=unclear; refs: 1769049a91b44440abc8a99b379e4250
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ec72a896732474f8dc13cd52835bc85
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: c09c71e87f604e13a1501ac6c2aa7d09
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: 498237753ad84c908b6d839460f8f21a
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ca2adce132e44e29e55184372109888
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21a308da0af44895b9e7a729c62f231e
- **15.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [719, 516], "release_at_end": false, "star; refs: bd51b585edec45dbbc239af1faa36679
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 722, "y": 528}, {"buttons": ["left"], "d; visual=unclear; refs: 3890ba6fff0d43a59aa7f55f94a086e8
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42e37caafea44ceeb6af2bf140c209c8
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 856494c4e0e441e9bcaf75bcf2c3e8fa
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85ec9ae9229d42d7a5854cad8037807f
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4591fa71edd484f812d4cd349d63c33
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 718, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: 550a86a2240946b5b9635ed62fe842ff
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: bce6edc2a3b94464bcd3fa77c1955efe
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: 937b6400c0f74effb11f062df7c6beef
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: add55e60a56047dbb5db6047beafd0ff
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27390be9ba0a4b8bb788732c43d8dcc2
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b4fe6f150594a068a203f38147e162f
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:400; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 689, "y": 589}, {"buttons": ["left"], "d; visual=unclear; refs: 29cc3bbf310842119a603d244d17368b
- **20.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [689, 589], "release_at_end": false, "star; refs: 894739fc7df64a50ac0692ee29c9e8ac
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 24.8s; refs: 9353c59b5e8a4593980366f1f983f7a8, 0f4e418b1b374f90bba8028cc1acb749, 539acddcf5e048218a1d4ebff4428d47, +9 trace refs
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 27.0s; refs: 8aaaf12a485d44b895a32f5c46293967, ce44a5d1b9bc431eb1b86f5702f3424f, 2437705638b440668ab44a61e4e7863f
- **26.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [689, 589], "release_at_end": false, "start_f; refs: f2f12e8eef5244c49d8a8c44214d4407
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; refs: 225947955e1446d380d9d80a57ee7a02
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 689, "y": 589}, {"buttons": [], "durat; visual=unclear; refs: b89804aa0dd44bb685844403396d748d
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; refs: 3374bbad75f34bf19afc3e01a2cff237
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; refs: 5830f5aafb4a4142b0382a764caded21
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 689, "y": 589}, {"buttons": [], "durat; visual=unclear; refs: f0b95a95992245eea18f9fed14807147
- **29.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c0bb7fb9cd8d4d3999762c3f931c2485
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 689, "y": 589}, {"buttons": [], "durat; visual=unclear; refs: f1ac293cc7774098a2d965879ac65e5d
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c227d05e0ba4c9ea7fb52d91932dac2
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; refs: 661d9ec24c93492e8c74b540b54b122b
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 689, "y": 589}, {"buttons": [], "duration_m; visual=unclear; refs: acfade9a92c14915b18d2fa5db35bf05
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5dbb070ac95d4de7abd170343b3b2af0
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 128eaadf0e9446f6ad3ad5d8cd2ec6bd
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 177a224c31bf428a9adca829408faca3
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 33.2s; refs: 9dc501cf71d748d392f8877f18b14bb1, d6cba193be45428396ace1b3ff52df4a, a6a08f80576648a0bf4e4236bd650b5a, +1 trace refs
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 712, "y": 588}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ff19978909f4c46ad30aecb936069dc
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 588}, {"buttons": [], "duration_ms":; visual=unclear; refs: d834ffda6cf54ff59fcd466669a90839
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98d96d56d3424a6381acd27c7fd72f21
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21f7a7263c804b87bb9432d46b6d53a8
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 678, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5ce8cc4ea31491abfce7cf549495f0b
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 409b576f927a48a3b7a5dc38388484c9
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 167aa9d24d114c20b0e7d2f7fbd4adc7
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6e6f3eecda5413e85e61bc42045f076
- **36.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 664, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41072e056409465e837451af2c8fecf0
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2173fd9aaf564f05a3f6546a47fbd6a3
- **37.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6578be06f4c470ebd034fa2012ee09b
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1057a934b1eb47f39153ad36a180856a
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: b82aac1c6c044064885f8c89132cf4d4
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 582}, {"buttons": [], "duration_ms":; visual=unclear; refs: cad1b9564a9b4558a72719cce02deb1c
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73653703cbda4636a2d29199bd28bf25
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 588, "y": 573}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2848e9448e044204ba45261c3b4408d3
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02726c99f5d442b683e3ad531a6627a5
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 41.0s; refs: cc1e7a9409024e7ca3f8d9ab1f900ab3, 85abc8569bec4bef87ee13b306002c5f
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2dadba1f8bf649caa297e8c8679f5cbd
- **41.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [580, 567], "release_at_end": false, "start_f; refs: 1c563c5ed8474cb3804b09f2532736af
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 45.4s; refs: 54b6f6f7baab4b85bf433f972076c6aa, a3cdde245341498caaae38146d2dd404, 27193de4a9184cfeb8dd7e9787729d42, +7 trace refs
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 46.2s; refs: fec942e731c148689d37b48441e6e886, 342184bf470e4c36aa22bdc8d7555a6b
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; refs: d535933ff73c4c679e9b3445ab6b8990
- **48.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [580, 567], "release_at_end": false, "start_f; refs: 2b1a16b4356f4efb9a2afa1dac8a1ae8
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 580, "y": 567}, {"buttons": [], "durat; visual=unclear; refs: e72ed37371ef4c99a09c4a4d9a7accb9
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 811c6bc078984d9db6bf21060a7a5fde
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40678fe021c3442a8b07624b328ab69a
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 49.6s; refs: b3d2b63f6932450f8e988705e75ba29d, a64eb71963ec45c7907507bd1452acff
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ca7c153f2ae45cfa6c69935eb048c28
- **50.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [580, 567], "release_at_end": false, "start_f; refs: dc0e3184422f4914afcca60a4eee9b9c
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; refs: bcad0cf3ee324dd7b23649bdf0c8b4a3
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 53.4s; refs: d68bf6886a9c47a78eb8a130167486d5, e2b4c9d7f65f40618bea2d811ca5473d, ae7d1a741b6c4c6f96b3801f53eadd79, +3 trace refs
- **52.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6c62ba9fb67841cda63dd055eb911ad8
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4af7500ed9d40e9998e8c70e50e30af
- **52.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0a0908c641b44a38b0e29ef7e8ffe72d
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a66933354706475c88aafbcb36b77dfd
- **53.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7edc28da19e446078ce40e65f1309017
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2eff1f9376640e5b2fa64de4f1a5384
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; refs: 29a4f5fd37a64248babcf7ea84154b06
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 54.6s; refs: 47c7563f1af74f77a224cd198e4a32bb, fcf60de4c7f44cc8a836007f74ac0485
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 610a8204fd854a359759b481bbc9a97a
- **55.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [580, 567], "release_at_end": false, "start_f; refs: f462ecc2148c4e719367d30bd43048f3
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 56.2s; refs: f38c0d767abc4e989514dca0c8aaf619, ed35695c45a04b0bb192da962d7bf319, 57ad5f658a7c46a8bb98dc590d0a31ef
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; refs: 05c82cba61514dfdba37d8f854223928
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 580, "y": 567}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 59.6s; refs: 5b229f11ed7540538644bae282859ecf, 197f1c6f79384452976dd736119ab1c8, ea2599c551fd4c1385dc6424dc438c3a, +2 trace refs
- **58.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b4362de92a12462189c7bdccb68bbbc8
- **58.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 927152e86db148b884d4ee41501bbe24
- **59.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c3a6255ea6424b92adf8b57c155ed416
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9023da324e8f46f0b69654137e858197
- **59.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: faefc4faeaaa4d9e88f4a777590c4376
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 526aec3e9bd74b27b46de4524e2aa021
- **63.28s | G4** Inputs released during interruption; refs: d537b3d5cde545cbac73ed7a5059ee7a

### blarglike — lumine2_four_games_60_seed67_gameprompts_01_r01_02_blarglike_blarglike

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 6.6s; refs: 3cb9ec6427ed4c1386aba1e6009bfb6b, d52dba2163664bf1aee5c676b840bc1d, cc6a655fa6a240d59bdcf6d5fb5f5527, +13 trace refs
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9efff3486e4444e0badc315babe1ae0e
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 800, "y": 500}, {"buttons": [], "durati; visual=unclear; refs: 64c9e840b6e94891a5fca0dd42507560
- **8.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1a8885b6ebf046f49928c4721c60b056
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 45 times through 25.6s; refs: 5589de889f254334b3f3aedd9f75044e, 5029491e4d0640d786940d39431ca55a, 8085eaff4a0e4bfb866ef29a6e20b20a, +42 trace refs
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4656e86f12e4ea99e1cf3d390462d1d
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: b44042464082431a9c81c1a9c4a20a0d
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5760e5838ed44277ac70254921399bae
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7599c815a60a45f59bc42f27666ed24e
- **27.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 634a02e5dddb485db7b6a1fbdef1fd7c
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56398a300e134005a1145d9f281c3f4e
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 29.2s; refs: 518e65e4985f418c9c8c63bd74a80dc3, 20d1f3db7bf8403a8d094bfbbdcc0444, 5e451bb3ab50443885cc59a191d70de1
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcb963e9942a4272b52cd51d9a0e012f
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 30.4s; refs: c28ad2b44e4c445fa44b5b73958cd2ec, d2c4d53fb8924f688635016f9de528f3
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf31673e482b45d8b13cf3cb857a72c5
- **31.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [840, 542], "release_at_end": false, "start_f; refs: 630f2569e2f24d45bcda9f3e29d660f3
- **32.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "release_at_end": false, "start_frame": 648, "steps": [{"button; refs: 82a70440c5674029afe9e8dbc9bd898d
- **32.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a6f45a237114754981345dbf899a4af
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 830, "y": 539}, {"buttons": [], "duration_m; visual=unclear; refs: 0043c460878940b3a34a5c076878bc19
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2396eb34e61944b9bb0e2ffec6b69830
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 830, "y": 539}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 33.6s; refs: ca13019b389940dca44833fadb41f6e4, 1f45deef26544e00ad3bc5bf9ad61d31
- **33.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bb1d84b44cf34865a613c3a1900c03bc
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4e06e54c954429eb0947327f25eaa03
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 830, "y": 539}, {"buttons": [], "duration_m; visual=unclear; refs: e8c91e9a846049a8bfafd48a3a167e49
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; repeated 20 times through 41.8s; refs: 9d4fde487c484ac4aa68915cbd5fcbb3, b0156c0603ba42988d9fb16b623d2300, ebeac8a3ea984aaa8f9a8f0603e047dd, +17 trace refs
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd89ce5cbdb34674ab86fa0e75ae28aa
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f2c2afde582419db58c71a94a6a66cb
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a3ac6d17f314144849319beba2bdc6d
- **43.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [835, 520], "release_at_end": false, "star; refs: 4e065d05337c46dba889f2ad75e7d3c4
- **43.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d5396d4130d4b249846a02fbfb10285
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa39fb1800064c6eb67635982591db4d
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57c31102cc374dde911a87a73bcb55a9
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 856, "y": 520}, {"buttons": [], "durati; visual=unclear; refs: 9f1f6112e2034d05aa5a44a986a25209
- **46.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [856, 520], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ccc89304f8514cb581fa31bcccd09ff2
- **46.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 856, "y": 520}, {"buttons": [], "durati; visual=unclear; refs: 21e6a84b00294ea1a15e9e30e71a1f6e
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 522b41014b044ba6a03363009833f298
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f5352af21d8418ab22bf596c88e5bca
- **47.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [856, 520], "release_at_end": false, "start_f; refs: c4bd277984884930b83561ac1b6663c3
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 856, "y": 520}, {"buttons": [], "duration_m; visual=unclear; refs: efbe632bb2674279820cf5f8a7c06ffc
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 856, "y": 520}, {"buttons": [], "duration_m; visual=unclear; refs: ebcfa3060f194376bf8bf3e4419ad299
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: d82451c68c3747058beba8f1058def21
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 870, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9755904550a2411dabfdf6f93d9355e2
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: df2da4eb8e9b4b19b0eaa0f6ab209332
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5eaa90108010474a86bae60017f189d0
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 50.4s; refs: eac2024ab8a640909def5f8217f74dfd, 90c133ba58ba42ada4e9f0de9fafec91
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47b2dec811394be19b055ac441bd9f10
- **51.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [864, 471], "release_at_end": false, "start_f; refs: a10060ab100247cbaabe82ace56ebead
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 864, "y": 460}, {"buttons": [], "duration_m; visual=unclear; refs: c05bf1b54f614079b95809432c851fbe
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0bd57e115b9c4457a3da117db0a98313
- **52.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c8ae5354b3f643c0adb468e8f0e88940
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 864, "y": 460}, {"buttons": [], "durati; visual=unclear; refs: 213c8c04d5704f85bb018033187c7776
- **52.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02d1ad1e125440eaa9f9dc66cb8847d6
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 871, "y": 452}, {"buttons": [], "durati; visual=unclear; refs: 108ca24349d046a0a1c08f574586754e
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 882, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 549214844cbd4c1b80e46f3d0741c341
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5227df8434e463d94da8a9ec3db40e7
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c91c8fee7b14bf6a8d7fbcb66cfeeed
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 881, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: f91f832de308465b8a846f3f8ec12a8a
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 891, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 146e07ad864a4cd88a0687a777cc768a
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 891, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 58.6s; refs: 81accbbf798941e7a7f7b49fad28ac6a, 615da1e835e0464d9f423b2f3c50cf19, 685d75c7e862492fa69a41d03652c9cd, +5 trace refs
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: b894c232654c429189631ccf7baa11ee
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 869, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63cd48bf7fbf48e1bb38a1c5a003abdf
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 393ab0ad90eb44b88e8bf9a5f62473f0
- **78.10s | G4** Inputs released during interruption; refs: 8b9fad9149cb4a43aac42cdc98ef90ed

### cavebots — lumine2_four_games_60_seed67_gameprompts_01_r01_03_cavebots_cavebots

- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11589fab0bc14b809716449ebaa1d6e0
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a6af803e222a44109ece7a9cf0ceb571
- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 739b8ed91e644934a96e2ddbd06fbc49
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 2.2s; refs: d5b520f248b54e8e9d540dc6fc41c605, 4d7b967f742044cab2202f0b9dd5167c, d703353f31ab4ed8a84ec8a203b71cf2
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd0f49785edd4ff79d3d3aead2e0dbac
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32720747ede84d868f90456519e5bb90
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: ddb1cb1be840487a9ac04c4b8e7fa58a
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 5.6s; refs: 7523b35aee954979967a5666a99cb8b9, e2fe6106f68f4ba9b124efeeadd5d4ba, 248ee9dc11a144749596201a230dde1f, +1 trace refs
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25af9a3f824e481ca02e9333b3f8c6ef
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90d2362448d84d7588b6e706a32dd545
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 404}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23bc64438791444bafa201bdad96f8bb
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8249e0d96a364da6a24803cda80675d1
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 10.8s; refs: fc850d59d8a444fa873ace2caf6073c4, 7ebc63ca4b884edbabd0a66a654caaf5, 6311fe9156f54ea2bd5ecb14bca0ca29, +5 trace refs
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:240; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 742, "y": 410}, {"buttons": [], "duratio; visual=unclear; refs: b9ea687d11cf4f1f90477f6b38a03902
- **12.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [742, 410], "release_at_end": false, "star; refs: 0397f92cda524cd3ae80ffde92c8688c
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 16.8s; refs: 0af4a1045c194c16b6b7b6c63ebab99e, b04b4ea49f4e42f4b48d3a1c7b50d912, 2ff658f9a7e849b4821be2ffed6d720a, +9 trace refs
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: b93b3b08db1d4b93b465ff58af61b90c
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1d8080fc3fa4a67976d43dc4c25ccc3
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9e339eaca8a43a7b29958ba4c423ade
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a9889b05db64012a77cd0522960bc6f
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 712, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc7e7ab5fac74c7385e5d3a0beb6879b
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 712, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 261c334018764d6098717dfa410f4c14
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00901e38036145f3a07dd9d41c6133b2
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b50a8a947ab40529b2861141c1e5a62
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: a11f304d69a54f878defe1775e938225
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0beb48c96f5a425183b4588ace9b43cb
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d6436f03be34f7782ffa4cff7db1fe1
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: adc61b805ffd44b49a16cc5f5a45e0dd
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab1a9b57b60c486296cbba6908e75f7b
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61200bf32d554f6e9a172207a4c26893
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 717, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: f322fd7bf7784574ad6bd3203acfb839
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: eefff6a317a04e66ab9edfe59084a2e6
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46b44183f69044989fed7a6bce679ce5
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2be9c0dee1c4fc384381900078d1c53
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 26.4s; refs: bba53f6ce5c647ebb81431c23ec8c06d, 59f841ee0d6b45aabf2369475eb16038, 1e32898f58f44805ad2849098ba67fb1
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: e915591997e94bbc810374f1bff821c0
- **27.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [690, 402], "release_at_end": false, "star; refs: 3315074091154888aeba15e247df512a
- **27.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1b25285b847743938caa4619ad1198c0
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: ece35d7415f84dd1bcaf81dff45abd65
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ca380858aeb44fd5bde86cf1755dd769
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f44762cbbfc4fd3a9eb6ef717da1280
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63ebf7ef10b040a9a5d256ce4bd1bc27
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 398}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1ee13b064634830a9b9cd65d03949b4
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a72b5275a574f748f7714bc05092155
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b1de99ccf5d4e8983d25872fd68779e
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a4615d5899043cfbdc182f92aa0f7bf
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0076239a31b14619b1ac17351e9c261f
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: de3038283e1f4adf85dae04ced0be703
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca9a914ce72a490e9387b1e90b78f7ba
- **32.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [696, 405], "release_at_end": false, "star; refs: 4f6b64fe768c4101bcc580745ff028d2
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:648; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 692, "y": 397}, {"buttons": ["left"], "d; visual=unclear; refs: 9b7ed820fac34740a56668e267cbd83b
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: 260f20b2d3ee451791e9c6979bcb1590
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f28c102bcbc4d6587a453957804d1fc
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ebecbf6a92346ffa86756f9cb9e2d73
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ff80c96939242818c0e0e4a1711a436
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: b38269877f1a4aada855892ccc5cf33d
- **34.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [689, 387], "release_at_end": false, "star; refs: 52ceed71dc4642348defab415eb9d5d5
- **35.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ec34d964616d48468e88292d96dafb44
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 689, "y": 387}, {"buttons": ["left"], "d; visual=unclear; refs: fee9bb0f68d8442b91aa77df36710f5b
- **35.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b03db811374c4f09a9d5a458ac13bbe1
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 36.6s; refs: 49bd661ac51d4d84a2725fc601195089, 9a20cdf133e74748a85190d5fddd549b, 10e929e61b8d47568e91f544d5895f25, +1 trace refs
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9650ba00210441b2aa5e84dcf7067de7
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b065017eea94a5685b1b6741b340b09
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2773b021a3414d6d838b1e16cfdd6aaf
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 39.4s; refs: 26dfba59a97d4157b5d6c50838b48b51, 5723dfa4d44b4d19b8fd2abc1e387b72
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 368}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbf2ef8b1b994f4281286c723d25b1f4
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 93d0d4c08cd54c00ba931349358a5f28
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b15e4b48e904850bc9ed6ca91e00994
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 532251e35fb14c60ab501d3ad93e186c
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: f49fccc472184ef3ae8b9a6a7b663e20
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9e9576d0f6b47a0a714b842a2d76051
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 42.8s; refs: 844f74fc2d714c7d973bd15ead8a4e93, f81f9d2462e6426ea5f73062fbb2ecf2
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76919062ea0541f5b917238c5703f89f
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eaddea678fd47309f1a1b2133646e9b
- **44.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc6ac4a268fb4d95bc0df11380ef1fe8
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 45.0s; refs: b44ad4c4dfe446bfbbd5f50913949631, f47e9a03a8444597ae900b1f13eff1f0
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: 901df5c900b74169ab76d2d15d91243d
- **46.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [667, 343], "release_at_end": false, "star; refs: aa6175559cc44ece9ba0a44ece9a8581
- **46.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ba9bf22957e64df1b67900c479767881
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:928; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 667, "y": 343}, {"buttons": [], "duratio; visual=unclear; refs: 1234de4a645149338e156f4bbba9866d
- **46.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28c3ae9a1efb4a8bb776512bad6441ce
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 50.8s; refs: 926df969796f4daabb6c23fdf3b033bc, 1b62e85a1bb64386b097dc0f9892cf1c, 8794431a743c43ca913b2ac320e15753, +7 trace refs
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d3b619f4b5a4a0f93aba597b32145d7
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: d71dbfed42644ecfbe25bfc14f77ad20
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: 841ffcc17de4469a8ea90413e666b995
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7393b36676f54b46921ac8c660d50285
- **53.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [667, 364], "release_at_end": false, "star; refs: 2898b4f7f0a24ebdb75976656bc5da97
- **53.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41190d6cfc5842f1a6399fb0ebe6301b
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1072; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 667, "y": 364}, {"buttons": ["left"], "d; visual=unclear; refs: 9096ceaf366f49ffa629b84d2c80fc9d
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f0b88ab366549739675e5c1c0448592
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51a74264be6942138c1eb20b021baa89
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: a591816d9060499cb9c57150f0ab642b
- **54.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [735, 342], "release_at_end": false, "star; refs: c7e3c2ae2225498b8223af0c385320ae
- **54.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1096; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 684, "y": 356}, {"buttons": ["left"], "d; visual=unclear; refs: bf880982c6374a47953b3919744201f0
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 357}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcd30102bf23465fb5d60d8e26cdecad
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 353}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fa2096985874c6a8abaef0c162276ce
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf27df771fbc40d9a3c05c74790c5598
- **56.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [708, 348], "release_at_end": false, "star; refs: df7edff8418f4d7fb6666107087db87f
- **56.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1132; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 704, "y": 352}, {"buttons": ["left"], "d; visual=unclear; refs: b362c9bbfe774e37b25aa90964548719
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 718, "y": 351}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcfe24a3fde84202ac96d6f50004b6d0
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: 009295dfa810482cbbf522bf99fdd149
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: caf8b48614d245769499270707eb8a73
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: daf8ce7aa52f42fd9be2a34459e48104
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eb8e2bde0784e1baf652ac57b40b842
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cf3b1fbfc0a4446b056eeb652b0416f
- **65.88s | G4** Inputs released during interruption; refs: 479c9dd1fc0548a2a73685a398f8bb57

### off_line — lumine2_four_games_60_seed67_gameprompts_01_r01_04_off_line_off_line

- **0.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:8; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 27 times through 6.4s; refs: af32f542ab664a85923c30cc8702ffe4, 31ec24709c2b4cec953e925445e05978, de900ca98fbc4c20b30e0f6bc28c2181, +24 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb82dad9df0d4fd7b0a26b73e5530653
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84297b896203482b8aaf3584981f83bc
- **6.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a65f1863a1614f77b310fdcc272cbdbe
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 37f49bf7f6864e648f9c728425812a11
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 3ff9b21ccba64f80bfcf6ff475594087
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 10.6s; refs: b2fb61cef0604eb58edbb394b340e921, 8d23feb3554140a9ab25f951f9e6b8fa, 1d7929773c9b48669e545913c14240dc, +15 trace refs
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: f6cfd2ebab3d48038fc9db2696abdbac
- **11.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: e19259cabdd94c8392300c581802d259
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 1601c3adfb644a7ebf56b6709b721171
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89a20d909cde48f7b67eb1cbc26745c9
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 12.4s; refs: bc027252c7f147408bb63fe74114a977, 57073c4f65534d28946b9c5383d3eace
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 39ac2b4f93394329b0230954e8e38a46
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 14.0s; refs: 546f51d68fba4153a3cb40a256789ea8, cf7fbb3d9cc8435db4db519eccb90528, 55838ef4003f4f2a953cec13bc386069, +4 trace refs
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 714a5f43cae345a38b90f4e3f5e6165b
- **14.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: a9ab01e0dca143fa9ea8d117bd016b3d
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 8a6e7e21302945009264740e18f4ab32
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 17 times through 18.4s; refs: 4fcfa13c1bd840fe909b4f2235bf46c8, cb34c18429bf4fdba869d1d94e5c1c3c, 51e2ce76316349bebc78105a539de3d7, +14 trace refs
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73a816df05fd4030b36464dced2b8587
- **18.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 5bf36642aa0840abb1e9bd0d304f2614
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: 6fe9fd79b35a4a15b542b448ca3d8de5
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 45 times through 27.8s; refs: 75d6b57212314ca6b1b96463fd1fcce8, 04384589f826481da6dee783e817b4ec, 916fdf7c41a24cf0854e0864937c66e2, +42 trace refs
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 246059b34fd2413d94c7bca65baf9d60
- **28.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 4d0e5d11dbfe4347aaa656dc580b8f6e
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b6b0440d56bf458aba6eea8b70ad7493
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9a7ddb04ab68416eb3f19ebb8d759723
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 31.6s; refs: fab5b72a95b84a5ea1d93daa3b222635, 2d41e3916b084a109eb4bb6264e5e116, e5180d51ce4740d3a6792407f5de9b5f, +11 trace refs
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 293, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb9ca81f9b3b487bbaa4a4c7c038057f
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 280, "y": 282}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56cc82d9fab1410f9304610e6936e0c6
- **32.60s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 64ec725739f04377996c16435fa5b01d
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09bf717ab4a24316b7b845129a6f8e39
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c9bc45152274261b6b048780d41adf3
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 272, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10285ff71b624d1bb87bb505f3640506
- **33.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [264, 254], "release_at_end": false, "star; refs: f3eceac2a3da4006baccab6d70345d53
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 272, "y": 270}, {"buttons": ["left"], "d; visual=unclear; refs: d48fe8a60f414f6d81259d9f37454765
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 275, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6307184a08a4d7495e5b4b8c419e880
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 303, "y": 290}, {"buttons": [], "duration_ms":; visual=unclear; refs: dab950bc8b864caea7e5e71631f21089
- **34.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 7fefe8ae25454f2d8d3a44ce60c181b6
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9031d59838ff4e5ea73048e67b740edf
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 306, "y": 293}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95aa6b76cec246e89df4d397741f0c53
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 323, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59759d5b7f6246b1a8762146af6c46e9
- **35.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 31d79912510d4cbc888521320c7ce43a
- **35.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 347, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bb656c16bfa41ac8ade2beeb0349025
- **35.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: d58b88943b1c46b7a62c968ddd00eb36
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 372, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a66d56d92eb4e2b9f2954ea746ab206
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 372, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6761ce8bfe0487e8cd64d1f04b5ccaf
- **35.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 202e0e0a90194691953860b7880285f5
- **35.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3020477d183d4e5b87771bbb7bdcf2fd
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 354, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cab7e0e27774ad882a3d76114e9afce
- **36.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 948ad04f03c64556852d7189c43fa419
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 349, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ce3466559b14e5593fc1adf2c84bcf3
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 349, "y": 339}, {"buttons": ["left"], "d; visual=unclear; refs: a6ca2e8bf1d54c16b12fd3fbc28ef758
- **36.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [349, 339], "release_at_end": false, "star; refs: b6adabd5dd4b4b07b82d51e044962ba8
- **36.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8640b12374fb4feab720a282aa2acfbe
- **36.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 349, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 37.2s; refs: f520ab734ed74692af6c882717cc6b78, bd3761962dfd492fa60b13e502610f6c, 4937a0711d234e818e09229a2ccbf1f9, +1 trace refs
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 345, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52ab786abf484330bac5572ab4ea0c1f
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 340, "y": 322}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa2cdb615d0f4c35b690c4fc49004289
- **38.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 6e664c0cb9544183bf7f6a9cd5ba4ef5
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 334, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8ccdcd2e05b4943b066ebcf21251877
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 332, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60001b83b5b84dbb9f0d9b82c0d559cb
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 332, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 39.4s; refs: 2374cc744ebd49c3a7fd1422439d987d, d171caece58f48f2b608a51d5c586c07, ea62bb71eb464e17b2cd0020dc1a2b78, +3 trace refs
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c695c84b8ed0497a93a61eb100a51c4a
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 332, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7abe7042d4cf463692f0c4fac66b5638
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 287}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9bf4c42032fd411fbd2aaeaf11482835
- **40.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: e3a36a0d7a7443df96dcbe2db35bfdd2
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 265}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8682929c55db4638b8d0acf458156450
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 265}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9556bdd78ec44e0cb874fbdf3a4b92a6
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 625b0c2722dd47d7ba5b6e7c15e2eeff
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 314, "y": 265}, {"buttons": ["left"], "d; visual=unclear; refs: 5df5344e2ac54923a80e7efe13bd3e41
- **41.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [314, 265], "release_at_end": false, "star; refs: 12f75d1db838434eb86974ddb7c05b2c
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 265}, {"buttons": [], "duration_ms":; visual=unclear; refs: a14882247d394a41863956eadd42fac4
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 333, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e4bb5ee61d945a6b5cbd2e82d60666c
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 353, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78800ada8c934d4f9d0ab3e299d37194
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 358, "y": 279}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ab9671ef3044da88d272ff7828401da
- **42.00s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 2192fef8477e4182afc889e7f791f6e4
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 358, "y": 279}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 42.2s; refs: 7469defd0aba4792971e2a8c8448d512, 8db250af669e4609b8ac7d1ebea900ea
- **42.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8e6d8f1687ae4acab4361a9e00376380
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 356, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa74355c4b4e4e5792febd88b3d9f7ee
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 355, "y": 271}, {"buttons": [], "duration_ms":; visual=unclear; refs: b670a259ab744897bf4a860c2d0c9605
- **42.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: b80696f8c5fd4ae4adb378412be64e13
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 354, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60e2c2d65a554fdeb13861665bb31f08
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 354, "y": 267}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19941b4608254b579808768f319a527f
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 350, "y": 258}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8771b5d525df4aeda53bbb9855ad8530
- **43.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8665361ad5d74db29f94ad3dac3b79e1
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 350, "y": 258}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 44.8s; refs: 4b79dfb4e378486bbc801bc8c939b340, 388fe7dc23844a208509d1f398a4a9c6, c9e092af29af48e584ecb964d7d4ca28, +3 trace refs
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 353, "y": 273}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23aad581be434276917b78b3ed947531
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 371, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: f75eaaefdceb41c3b9eb190402b22d69
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f5a2cb1dfe34c49a943a81f0b218863
- **45.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 0852171feb6942f2b2f74a6e49e8e58f
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 089ddf2ac2e84cd7bf04ebc676d2b752
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 47.4s; refs: 3d65112fd50e49a39bfefba51fd6a5aa, 679884b5c67142718fc06fab05a14584, 7502ee1394e545cdad0fa2b1d458f2ff, +2 trace refs
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9037f6d8eb9340f1a5d0ff180884b046
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf7b6b2b7d534b9d877fe650537e8b39
- **47.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [382, 335], "release_at_end": false, "sta; refs: 5ce36ea82d00442db5a94b1e75dd2fd8
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": ["right"], ; visual=unclear; refs: 5d052f459f98422aa953c2dd6b45453a
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 50.2s; refs: 692128c81c7441569ed90e3f8eae5307, 606e49827d5a482390ff1889454ab6be, 447fc8932bac49f3ab48c9256e948f5d, +9 trace refs
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 382, "y": 335}, {"buttons": [], "durati; visual=unclear; refs: 23129c8cd4594689aa6be2f5795c1ad1
- **51.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [382, 335], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6fbf675c25bc4e95a894aba222fe4c8b
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94c32b8172cb4891b8beb991b96e4223
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 382, "y": 335}, {"buttons": [], "duration_m; visual=unclear; repeated 36 times through 59.0s; refs: 4225bdeb02d746b68bf6f33ddc0d8159, b4b876e075f344b9984eca5891528ed2, f46aa8b93bf4460d8a1028936688c231, +33 trace refs
- **52.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [382, 335], "release_at_end": false, "start_f; refs: 4586b2d5bf6e46a4a595942f1cee545c
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 382, "y": 335}, {"buttons": [], "duration_m; visual=unclear; refs: c806e91a603b4d2b8218060486fdb84f
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 382, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 59.8s; refs: 57b805f8210a4f6795dc3d979cf214d5, 77c1c6a904b14c548459f3ecaae07557, e244bdc9380e400a83d0a5e4d6716071
- **60.12s | G4** Inputs released during interruption; refs: 05cb74070a314adc924a4939160b9639

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 2, "timed_out": 1}

Classification freshness: `current`; classification duration: `26.433s`; investigation duration this resume: `335.823s`; cumulative investigation duration: `335.823s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1272.609s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-04 | timed_out | timed_out | 200.339 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| asteroid_capitalist:visual_quality_not_assessed | incomplete | incomplete | 57.707 | 200.0 |  |
| lumine2_score_regressions | incomplete | incomplete | 77.777 | 200.0 |  |

Codex reported 3 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


