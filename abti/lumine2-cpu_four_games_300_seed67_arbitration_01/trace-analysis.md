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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2-cpu_four_games_300_seed67_arbitration_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.06247321365059041, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.06247321365059041, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.74-lumine2-cpu-force15"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 49397, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 377, "inference_events": {"count": 377, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.8380084959790111, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010005716001614928, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.8489148039952852, "observation_id": "gga-1:asteroid_capitalist:4", "observation_index": 0, "raw_output": "<|thought_start|>I see a screen introducing the background of the game Asteroid Capitalist, explaining why space mining companies have been fighting in outer space for resources. Below the introduction, there is a “Play” button, along with instructions about which keys to use to move, aim, and shoot. These instructions should be unimportant to me. To get the game started and keep moving the story forward, I decide to move the mouse to click the “Play” button in the center of the screen.<|thought", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.17211196600692347, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008620432985480875, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18101289600599557, "observation_id": "gga-1:asteroid_capitalist:24", "observation_index": 1, "raw_output": "<|action_start|>15 100 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.17372081099892966, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006556793989147991, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18071181001141667, "observation_id": "gga-1:asteroid_capitalist:32", "observation_index": 2, "raw_output": "<|action_start|>0 35 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.16241547098616138, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009001367987366393, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17194077500607818, "observation_id": "gga-1:asteroid_capitalist:40", "observation_index": 3, "raw_output": "<|action_start|>0 -90 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.1624096199811902, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007737673004157841, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17053633500472642, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 4, "raw_output": "<|action_start|>-35 20 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 377, "owner_transitions": {"count": 53, "samples": [{"from": "cpu", "observation_id": "gga-1:asteroid_capitalist:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:760", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:860", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:964", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:1064", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 15616776, "dropped": 0, "dropped_essential": 0, "events": 12538, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005236401979345828, "instrumentation_overhead_s": 0.5194090139702894, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 826, "saturation": 0, "serialization_s": 0.20693173626204953, "total_instrumentation_overhead_s": 0.5194090139702894, "trace_bytes": 15616776, "trace_writer": {"bytes_written": 15616776, "dropped": 0, "dropped_essential": 0, "events": 12538, "flush_complete": true, "flush_duration_s": 0.005236401979345828, "instrumentation_overhead_s": 0.5194090139702894, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 826, "saturation": 0, "serialization_s": 0.20693173626204953, "total_instrumentation_overhead_s": 0.5194090139702894, "trace_bytes": 15616776, "write_errors": 0, "writer_busy_s": 0.597644787398167, "writer_terminated": true, "written": 12538}, "write_errors": 0, "writer_busy_s": 0.597644787398167, "writer_terminated": true, "written": 12538}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 101, "inference_events": {"count": 101, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2652037199877668, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014609423000365496, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2803251240111422, "observation_id": "gga-1:blarglike:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.15178584898239933, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007767795992549509, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15983533300459385, "observation_id": "gga-1:blarglike:32", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.1620454539952334, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006703327991999686, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16938293201383203, "observation_id": "gga-1:blarglike:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.16764658197644167, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.03124445999856107, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2092806209984701, "observation_id": "gga-1:blarglike:48", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 3.0, "http_request_latency_s": 0.1541086910001468, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007370450010057539, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16176997698494233, "observation_id": "gga-1:blarglike:60", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 101, "owner_transitions": {"count": 23, "samples": [{"from": "cpu", "observation_id": "gga-1:blarglike:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:16", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:32", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:92", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:192", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 9727101, "dropped": 0, "dropped_essential": 0, "events": 9473, "finalized": true, "flush_complete": true, "flush_duration_s": 0.002228336001280695, "instrumentation_overhead_s": 0.3925749752961565, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 268, "saturation": 0, "serialization_s": 0.17196700756903738, "total_instrumentation_overhead_s": 0.3925749752961565, "trace_bytes": 9727101, "trace_writer": {"bytes_written": 9727101, "dropped": 0, "dropped_essential": 0, "events": 9473, "flush_complete": true, "flush_duration_s": 0.002228336001280695, "instrumentation_overhead_s": 0.3925749752961565, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 268, "saturation": 0, "serialization_s": 0.17196700756903738, "total_instrumentation_overhead_s": 0.3925749752961565, "trace_bytes": 9727101, "write_errors": 0, "writer_busy_s": 0.5071552750014234, "writer_terminated": true, "written": 9473}, "write_errors": 0, "writer_busy_s": 0.5071552750014234, "writer_terminated": true, "written": 9473}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 305, "inference_events": {"count": 305, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2815790860040579, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011199999018572271, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.29331942001590505, "observation_id": "gga-1:cavebots:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.16020682398811914, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00747286801924929, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16795374598586932, "observation_id": "gga-1:cavebots:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1608832549827639, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006303109985310584, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16743443100131117, "observation_id": "gga-1:cavebots:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.16265315900091082, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007049973995890468, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17003528698114678, "observation_id": "gga-1:cavebots:32", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.17533019400434569, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007440646993927658, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1830241369898431, "observation_id": "gga-1:cavebots:40", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 305, "owner_transitions": {"count": 63, "samples": [{"from": "cpu", "observation_id": "gga-1:cavebots:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:56", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:96", "reason": "visible_progress", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:200", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:208", "reason": "visible_progress", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 10110214, "dropped": 0, "dropped_essential": 0, "events": 9769, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004653913987567648, "instrumentation_overhead_s": 0.4564593785617035, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 612, "saturation": 0, "serialization_s": 0.17316430420032702, "total_instrumentation_overhead_s": 0.4564593785617035, "trace_bytes": 10110214, "trace_writer": {"bytes_written": 10110214, "dropped": 0, "dropped_essential": 0, "events": 9769, "flush_complete": true, "flush_duration_s": 0.004653913987567648, "instrumentation_overhead_s": 0.4564593785617035, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 612, "saturation": 0, "serialization_s": 0.17316430420032702, "total_instrumentation_overhead_s": 0.4564593785617035, "trace_bytes": 10110214, "write_errors": 0, "writer_busy_s": 0.5820354040188249, "writer_terminated": true, "written": 9769}, "write_errors": 0, "writer_busy_s": 0.5820354040188249, "writer_terminated": true, "written": 9769}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 521, "inference_events": {"count": 521, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.20808790100272745, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.984198651276529e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20870417999685742, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.0, "http_request_latency_s": 0.09737506101373583, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 1.091999001801014e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09769246799987741, "observation_id": "gga-1:off_line:140", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.2, "http_request_latency_s": 0.1096672469866462, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.953989552333951e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.10996538700419478, "observation_id": "gga-1:off_line:144", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.4, "http_request_latency_s": 0.10980638797627762, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 8.425995474681258e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11007309900014661, "observation_id": "gga-1:off_line:148", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.6, "http_request_latency_s": 0.09839324399945326, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.172988262027502e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09865627900580876, "observation_id": "gga-1:off_line:152", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 521, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-recovery", "observation_id": "gga-1:off_line:3136", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:3180", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:3256", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:3280", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:off_line:3340", "reason": "lifecycle_title", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 19762391, "dropped": 0, "dropped_essential": 0, "events": 16575, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008244000026024878, "instrumentation_overhead_s": 0.5851079052081332, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1118, "saturation": 0, "serialization_s": 0.2416155806859024, "total_instrumentation_overhead_s": 0.5851079052081332, "trace_bytes": 19762391, "trace_writer": {"bytes_written": 19762391, "dropped": 0, "dropped_essential": 0, "events": 16575, "flush_complete": true, "flush_duration_s": 0.008244000026024878, "instrumentation_overhead_s": 0.5851079052081332, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1118, "saturation": 0, "serialization_s": 0.2416155806859024, "total_instrumentation_overhead_s": 0.5851079052081332, "trace_bytes": 19762391, "write_errors": 0, "writer_busy_s": 0.7131616506667342, "writer_terminated": true, "written": 16575}, "write_errors": 0, "writer_busy_s": 0.7131616506667342, "writer_terminated": true, "written": 16575}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5157, "mean_s": 0.054525, "p95_s": 0.0709, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4760, "mean_s": 0.04772010598225424, "p95_s": 0.19475095300003886, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5157, "mean_s": 0.106812, "p95_s": 0.2605, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 232, "trace_errors": 232}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `966add0dee9c453a84f3faf48a9b20a3` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bfad7ae1a58a475a910b42f66b8a82c7` at `4.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0769fdfe079b42429d9a3eed83f50877` at `7.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `62f5ed89850e49a4b0f6ef4cdf4c1e26` at `13.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `39fdb2bc4a2e48bd9f4247247d4a8475` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e443eae7ea62417c8738abf0fceebf98` at `17.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `af2e18e67d5149d9ad08a9a4d134f821` at `19.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e1a3995b4a2a4fb995ed56abd7ce4dd0` at `20.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `14e72ad7bd5343d9b9f2c03397ffabd1` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9156d759d71542b583e99fef18cb5b7c` at `22.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6f7d76afae04498a889b2dfd03e3dc06` at `28.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0be43f78b2a54e41924f76b84dc1f1a4` at `30.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 1304, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 1304, "valid_empty_actions": 671}`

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
Value: `{"count": 10, "samples": [{"duration_s": 10.8, "end_s": 12.0, "first_observation_id": "gga-1:asteroid_capitalist:24", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:232", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 1.2}, {"duration_s": 215.8, "end_s": 299.8, "first_observation_id": "gga-1:blarglike:1680", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": "14e1678e434d46deb24b759ea64cf85e", "start_s": 84.0}, {"duration_s": 9.8, "end_s": 135.6, "first_observation_id": "gga-1:cavebots:2516", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2708", "lifecycle_owned": false, "preceding_execution_id": "14b70b17150c44789e0e1f3e6fd24e82", "start_s": 125.8}, {"duration_s": 10.8, "end_s": 146.8, "first_observation_id": "gga-1:cavebots:2720", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2928", "lifecycle_owned": false, "preceding_execution_id": "8ce6fbe4ea854f7cbc02ed33f55aff3b", "start_s": 136.0}, {"duration_s": 34.2, "end_s": 188.4, "first_observation_id": "gga-1:cavebots:3084", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:3764", "lifecycle_owned": false, "preceding_execution_id": "5be5abf91f204572935d06465bb6ae52", "start_s": 154.2}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0bef43fef0dd44c9a9854d9ca5cb5278` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `15bbf8bb200c4bbdb394682e5751b2da` at `84.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `15608f1746c9493d9cf910c43a7aa328` at `125.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `ac8dbf30db9e4455a491e880deb632d7` at `136.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `e23e4e43dd2d4009b54a04bf8b029204` at `154.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `81319b4ee3874b4e90a5d0a347df5255` at `188.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `7e7d83fe28de476abb5efad26805e738` at `222.4s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `d6316a37f9cf4f9da02c6deb52c8e86d` at `235.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `4381014c3c5749aeaac8ec0eae00e2bc` at `264.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `116ebb15c1594bb4850162619c54e460` at `277.6s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 991, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1366, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1057, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1346, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 1157, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 933}, {"effective_actions": 357, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 265}]}, "asteroid_capitalist": {"completed_actions": 616, "completed_programs": 59, "completed_without_physical_dispatch": 7, "cpu_opportunities": 991, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 678, "effective_actions": 1157, "physical_inputs": 2024, "selected_action_decisions": 933, "selected_decisions": 991}, "blarglike": {"completed_actions": 186, "completed_programs": 9, "completed_without_physical_dispatch": 4, "cpu_opportunities": 1366, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 201, "effective_actions": 357, "physical_inputs": 755, "selected_action_decisions": 265, "selected_decisions": 1366}, "cavebots": {"completed_actions": 260, "completed_programs": 39, "completed_without_physical_dispatch": 5, "cpu_opportunities": 1057, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 282, "effective_actions": 491, "physical_inputs": 628, "selected_action_decisions": 546, "selected_decisions": 1057}, "off_line": {"completed_actions": 452, "completed_programs": 235, "completed_without_physical_dispatch": 23, "cpu_opportunities": 1346, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 514, "effective_actions": 657, "physical_inputs": 2734, "selected_action_decisions": 906, "selected_decisions": 1346}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 342, "interrupted": 30, "started": 1503}, "terminal_executions": 342}`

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
Value: `{"episodes": {"lumine2-cpu_four_games_300_seed67_arbitration_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_arbitration_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_arbitration_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_arbitration_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 4760 | 219.221 | 0.04772010598225424 / 0.19475095300003886 | 0 / 3559 | 3559 / 0 | 0 | 0 | 3559 / 0 | 1144 | 0.1970883791546704 / 0.25201834400650114 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 3559 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1128, "lumine2": 229, "lumine2-cpu-recovery": 16}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 991 | 0.07761956826966622 / 0.19996777302003466 | 0 / 645 | 645 / 0 | 645 / 0 | 543 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 645 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/645 | 0.0% | no attributable action-effect or objective-progress evidence (645) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 61 | 0 / 0 | 26 | 0 | 0.0 | 0 |
| 30.0–60.0 | 95 | 0 / 0 | 155 | 14 | 0.0 | 0 |
| 60.0–90.0 | 106 | 0 / 0 | 262 | 60 | 30.0 | 0 |
| 90.0–120.0 | 103 | 0 / 0 | 237 | 70 | 40.0 | 0 |
| 120.0–150.0 | 102 | 0 / 0 | 142 | 59 | 0.0 | 0 |
| 150.0–180.0 | 105 | 0 / 0 | 526 | 77 | 0.0 | 0 |
| 180.0–210.0 | 103 | 0 / 0 | 297 | 68 | 0.0 | 0 |
| 210.0–240.0 | 106 | 0 / 0 | 147 | 73 | 0.0 | 0 |
| 240.0–270.0 | 105 | 0 / 0 | 99 | 70 | 0.0 | 0 |
| 270.0–300.0 | 105 | 0 / 0 | 133 | 67 | 0.0 | 0 |
| 300.0–307.1172949610045 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `60de78890a3a4590a3ac3f206aca220b` |
| 1.6 | 0 | 0 | 0.0 | 0 | `f369a41072c74f6da8a4a9f8a8e6e7db` |
| 3.6 | 0 | 0 | 0.0 | 0 | `bfdffbf3c7954611ab6a1c0b6919e049` |
| 5.4 | 0 | 0 | 0.0 | 0 | `186cd3437d434f978177ed941c128cbe` |
| 7.4 | 0 | 0 | 0.0 | 0 | `65994a9d98bc4929ad4e9928a28a260a` |
| 9.2 | 0 | 0 | 0.0 | 0 | `2b95fca71b2c44f394a89a669b5e8515` |
| 11.2 | 0 | 0 | 0.0 | 0 | `974554fe69864dbc91ef2f18e9522e5d` |
| 13.2 | 0 | 0 | 0.0 | 0 | `e7660eda5bb04b6d9e29b19fc6474832` |
| 15.0 | 0 | 0 | 0.0 | 0 | `2f08767ee3814bce8bc30a535de1e11f` |
| 16.8 | 0 | 0 | 0.0 | 0 | `b29eeae60a2147c7a405a0f3acd03829` |
| 18.6 | 0 | 0 | 0.0 | 0 | `ed3d646e33094032bf445991fc9c548b` |
| 20.4 | 0 | 0 | 0.0 | 0 | `5af9696e59be4774a5e84b861273497c` |
| 22.2 | 0 | 0 | 0.0 | 0 | `90d5139918d4456dbab86a2c2573b92b` |
| 23.6 | 0 | 0 | 0.0 | 0 | `03e50c5693e842828e239262961c3dd0` |
| 25.6 | 0 | 0 | 0.0 | 0 | `60ccf87fe5d743a28859ee2ab52e0b67` |
| 27.6 | 0 | 0 | 0.0 | 0 | `63fb8f770d8e434b9ac8aa792d017eac` |
| 29.2 | 0 | 0 | 0.0 | 0 | `cc3f6b4f9efd4c219430ab1c61f74212` |
| 31.0 | 0 | 0 | 0.0 | 0 | `24199080301b4e3cb7eff0e179f81713` |
| 32.6 | 0 | 0 | 0.0 | 0 | `dbcc767ad6f24d8087916947856f1968` |
| 34.4 | 0 | 0 | 0.0 | 0 | `ccd6224f3b4e4436b7f51afef5df6cd7` |
| 36.2 | 0 | 0 | 0.0 | 0 | `cf9e8edb8e3e44ec986bbef25f1f9a4f` |
| 38.0 | 0 | 0 | 0.0 | 0 | `d00b353b5cd04ffca996e3c466fac67c` |
| 39.0 | 0 | 0 | 0.0 | 0 | `126740bd68fd4716a9693c82627ee252` |
| 40.0 | 0 | 0 | 0.0 | 0 | `0b30248969814903af49b2ea2278e042` |
| 41.0 | 0 | 0 | 0.0 | 0 | `fd5b69960555438795941272b02dda5c` |
| 42.0 | 0 | 0 | 0.0 | 0 | `1b8246ba9b0f4ad1954c6b941252e2c8` |
| 43.0 | 0 | 0 | 0.0 | 0 | `b8b0cb781b9d4ab29f059f035f448255` |
| 45.0 | 0 | 0 | 0.0 | 0 | `d4035f76491d49a3987ec9a44a075659` |
| 46.6 | 0 | 0 | 0.0 | 0 | `e0009d30e8464b40be5aae2819cb639e` |
| 48.4 | 0 | 0 | 0.0 | 0 | `7d7e8c09e0ab46df9640c64259a7e899` |
| 49.4 | 0 | 0 | 0.0 | 0 | `9590962ddb694038bfa657af978bb0a4` |
| 50.4 | 0 | 0 | 0.0 | 0 | `00b42e531b44475a8934bf43e40af6c3` |
| 51.4 | 0 | 0 | 0.0 | 0 | `0b89d7192c9749c894376214761176d6` |
| 52.4 | 0 | 0 | 0.0 | 0 | `9709181749494a00a1ec4724d0ff7697` |
| 53.6 | 0 | 0 | 0.0 | 0 | `7441079523474a4e8e1d72da8f12ea86` |
| 55.4 | 0 | 0 | 0.0 | 0 | `16fad20f8e0b44158fd6997c68f81177` |
| 57.4 | 0 | 0 | 0.0 | 0 | `7cdd769876d345e39584f3ed8bfd9766` |
| 58.8 | 0 | 0 | 0.0 | 0 | `384c6757044546aba17013af6112aad9` |
| 59.8 | 0 | 0 | 0.0 | 0 | `bf5180115b994946a1223a022051eb12` |
| 60.8 | 0 | 0 | 0.0 | 0 | `507535ee7a0141e3899d4a97a81d5c28` |
| 61.8 | 0 | 0 | 0.0 | 0 | `7a15b971d5074818965b97e435a59bcf` |
| 63.0 | 0 | 0 | 0.0 | 0 | `a7c9b79ea0754c0a8e9a9e6da4dd266f` |
| 65.0 | 0 | 0 | 0.0 | 0 | `b2da4f0027a94c41a1c6f7d268c6aa02` |
| 67.0 | 0 | 0 | 0.0 | 0 | `97d2ce04e70e46dfba7e153ebfd9f9bf` |
| 68.2 | 0 | 0 | 0.0 | 0 | `1869199508794da892a7132e6f6a89ea` |
| 69.2 | 0 | 0 | 0.0 | 0 | `4f3b37c1fe49402ab7af9c3d44b3005e` |
| 70.2 | 20 | 20 | 0.003472222222222222 | 20 | `537ee19715644040a9735f918313f7ed` |
| 71.2 | 20 | 20 | 0.003472222222222222 | 0 | `ddebddb6cba143229398f60586dd02cb` |
| 72.2 | 20 | 20 | 0.003472222222222222 | 0 | `e04e49cf878145328fb9af795ec111d6` |
| 73.6 | 20 | 20 | 0.003472222222222222 | 0 | `f3bbbfcbf493440b92b37dacaf293d5c` |
| 75.6 | 20 | 20 | 0.003472222222222222 | 0 | `154edf6fe69942a2a7ab4887d80a9629` |
| 77.4 | 20 | 20 | 0.003472222222222222 | 0 | `2571d630049444a2ba819b29c5544977` |
| 78.4 | 20 | 20 | 0.003472222222222222 | 0 | `bd356135c23c494b9d54afc38ae97899` |
| 79.4 | 20 | 20 | 0.003472222222222222 | 0 | `a54253be507c4af094d3361edd2f7c57` |
| 80.4 | 20 | 20 | 0.003472222222222222 | 0 | `7af3e77a805244a6937eae9b4960d75a` |
| 81.4 | 20 | 20 | 0.003472222222222222 | 0 | `43f09ff9479f4aca95cdb0df165b8b03` |
| 82.4 | 20 | 20 | 0.003472222222222222 | 0 | `8ba88405d7114450bdcaae2893b92734` |
| 84.4 | 20 | 20 | 0.003472222222222222 | 0 | `4dac894f6e1b4e6098d7917e195f900f` |
| 85.6 | 20 | 20 | 0.003472222222222222 | 0 | `13a427253c504f47b96c4a0ccdc5e187` |
| 87.4 | 20 | 20 | 0.003472222222222222 | 0 | `f5f85d0332c54c77adfe4eaa688bd4b4` |
| 88.4 | 30 | 30 | 0.005208333333333333 | 10 | `f06574f2c00141579fb0bfd0cd0ae32e` |
| 89.4 | 30 | 30 | 0.005208333333333333 | 0 | `ac8446816bf54fbb929baceff385aee0` |
| 90.4 | 30 | 30 | 0.005208333333333333 | 0 | `456cad3832404d7a9418ace4cdeeb2b6` |
| 91.4 | 30 | 30 | 0.005208333333333333 | 0 | `c118ecff90b542978ce7552dfd69ffbc` |
| 92.4 | 40 | 40 | 0.006944444444444444 | 10 | `446205da9b364856ab5d133f54700712` |
| 94.4 | 40 | 40 | 0.006944444444444444 | 0 | `215fc5d7a15e4fe49aac580c3607d3ed` |
| 96.2 | 40 | 40 | 0.006944444444444444 | 0 | `810ff0878305405a9327e21c776771aa` |
| 97.8 | 40 | 40 | 0.006944444444444444 | 0 | `2e1923971a71465f9cc0d66571186721` |
| 98.8 | 60 | 60 | 0.010416666666666666 | 20 | `eeab3f4fa5784fe3b659b727115351aa` |
| 99.8 | 60 | 60 | 0.010416666666666666 | 0 | `4cc264ed26f04084a61bf3f945abcf29` |
| 100.8 | 60 | 60 | 0.010416666666666666 | 0 | `dd71fbb61a1c4762b7b21540ffda9bb4` |
| 101.8 | 60 | 60 | 0.010416666666666666 | 0 | `754e111b855048228df0a528509e329e` |
| 102.8 | 60 | 60 | 0.010416666666666666 | 0 | `5a8354b2c7ab45a78ffd463098c92ae3` |
| 104.6 | 60 | 60 | 0.010416666666666666 | 0 | `eb08c694707d4032ade1a4ec136c9269` |
| 106.4 | 60 | 60 | 0.010416666666666666 | 0 | `a307438e60fd4b1498615c2d20ef4aef` |
| 108.2 | 60 | 60 | 0.010416666666666666 | 0 | `097f3963d08742538ad91a15bfcfab75` |
| 109.2 | 60 | 60 | 0.010416666666666666 | 0 | `f796aa99abf54982bb460f5431bff661` |
| 110.2 | 60 | 60 | 0.010416666666666666 | 0 | `6d1128b66ff54eaca6c2495cc5603acd` |
| 111.2 | 60 | 60 | 0.010416666666666666 | 0 | `4971ef236f7f45369b02ecfafe735c0c` |
| 112.2 | 60 | 60 | 0.010416666666666666 | 0 | `e9493ad046c54be29d112a0351d74f00` |
| 113.4 | 70 | 70 | 0.012152777777777778 | 10 | `0a8a0afd293c4a40afd0968bbe5beee8` |
| 115.4 | 70 | 70 | 0.012152777777777778 | 0 | `ffb218fd2f9a4143a56b0b9ac9f91125` |
| 116.8 | 70 | 70 | 0.012152777777777778 | 0 | `a9ff6f4474eb407a9893d0c986294b67` |
| 118.4 | 70 | 70 | 0.012152777777777778 | 0 | `41f95294f93849119c6abddcedfdbe91` |
| 119.4 | 70 | 70 | 0.012152777777777778 | 0 | `84be56df1bcc42ee83fc503d64d90d90` |
| 120.4 | 70 | 70 | 0.012152777777777778 | 0 | `48d17f1f50794bb1b917ea7f967a261c` |
| 121.4 | 70 | 70 | 0.012152777777777778 | 0 | `8b4613a01f5e4878b929522c14ef3d77` |
| 122.4 | 70 | 70 | 0.012152777777777778 | 0 | `8274689fc19e4de19c198c7443c8e198` |
| 123.6 | 70 | 70 | 0.012152777777777778 | 0 | `95cd62370b8e4763a853f901435bbf33` |
| 125.2 | 70 | 70 | 0.012152777777777778 | 0 | `e54f0e3ce4544baabc85d8f2753cc714` |
| 127.0 | 70 | 70 | 0.012152777777777778 | 0 | `1094dfe4e84541b58730a83868f70d2d` |
| 128.8 | 70 | 70 | 0.012152777777777778 | 0 | `055cf91efbf146f787fcabc6dd6b2b90` |
| 129.8 | 70 | 70 | 0.012152777777777778 | 0 | `6255c658cb224c58b4efd880fb23274e` |
| 130.8 | 70 | 70 | 0.012152777777777778 | 0 | `63020db91ff14f9184e9b65f4762deb3` |
| 131.8 | 70 | 70 | 0.012152777777777778 | 0 | `cd4eb6e1bdde4f13b5a509ffb98ee98a` |
| 132.8 | 70 | 70 | 0.012152777777777778 | 0 | `a3925a87c0244180a55f351864392448` |
| 134.0 | 70 | 70 | 0.012152777777777778 | 0 | `5fc67e537067434380bad4f7344b6703` |
| 136.0 | 70 | 70 | 0.012152777777777778 | 0 | `26b95187188e428ab96cdd4217f33fcd` |
| 137.2 | 70 | 70 | 0.012152777777777778 | 0 | `9a241aded2914c8e8d8051632828600a` |
| 139.0 | 70 | 70 | 0.012152777777777778 | 0 | `ad7b5724ce994abeb7c8660239e35239` |
| 140.0 | 70 | 70 | 0.012152777777777778 | 0 | `5440992db4e64ae8a7a1f5c0701470d7` |
| 141.0 | 70 | 70 | 0.012152777777777778 | 0 | `7b834ed3c63040b8a7f3450bca2f072c` |
| 142.0 | 70 | 70 | 0.012152777777777778 | 0 | `5b4e0e2f555548b6acbf73c119cedeb2` |
| 143.0 | 70 | 70 | 0.012152777777777778 | 0 | `4a1c4f606f214b8cbd08ed11bd69230f` |
| 144.2 | 70 | 70 | 0.012152777777777778 | 0 | `ec8b156497174f21a38c85c4b705cca8` |
| 145.8 | 70 | 70 | 0.012152777777777778 | 0 | `61e0a918de934ebe9d4ccb73ef678775` |
| 147.6 | 70 | 70 | 0.012152777777777778 | 0 | `b773d3be27894f2d86b30629c98574b8` |
| 149.2 | 70 | 70 | 0.012152777777777778 | 0 | `be6a35a360e943abbc8ffaeb322f7e76` |
| 150.2 | 70 | 70 | 0.012152777777777778 | 0 | `f5b5f1bd3bc04dc580a51383d70e8ea4` |
| 151.2 | 70 | 70 | 0.012152777777777778 | 0 | `80bb9c1707f040c393cf463064d5bb66` |
| 152.2 | 70 | 70 | 0.012152777777777778 | 0 | `6e234b05fa884a74a5bb860fe99a8914` |
| 153.2 | 70 | 70 | 0.012152777777777778 | 0 | `aa3ef287c79246f892342f80b7754c3f` |
| 154.4 | 70 | 70 | 0.012152777777777778 | 0 | `237555cd499e4c48a108084e548fb7c5` |
| 156.4 | 70 | 70 | 0.012152777777777778 | 0 | `01c598a33a1d4f7e8e87a732286626df` |
| 158.0 | 70 | 70 | 0.012152777777777778 | 0 | `01d31b94d02042b7b80bea699d9628a3` |
| 159.4 | 70 | 70 | 0.012152777777777778 | 0 | `e367eeae9f1144eb9a573cf703f158fe` |
| 160.4 | 70 | 70 | 0.012152777777777778 | 0 | `68d53e379cf64ee8af5492f6256ba5a5` |
| 161.4 | 70 | 70 | 0.012152777777777778 | 0 | `020cbbfa31dc44338d22fb1bbba6e122` |
| 162.4 | 70 | 70 | 0.012152777777777778 | 0 | `e42bee9c01564b87a285a09d5b600964` |
| 163.4 | 70 | 70 | 0.012152777777777778 | 0 | `c19c12e5b51e449f91da4b2411638db3` |
| 164.6 | 70 | 70 | 0.012152777777777778 | 0 | `fe2146d92fb947359c10e8673ba13bc5` |
| 166.2 | 70 | 70 | 0.012152777777777778 | 0 | `a0bb1044f8f644038fbea998e2b3760d` |
| 168.0 | 70 | 70 | 0.012152777777777778 | 0 | `a66145cd261440799b7005b440a2d1ae` |
| 169.6 | 70 | 70 | 0.012152777777777778 | 0 | `21c9d501efe54c5696c44e121cb31314` |
| 170.6 | 70 | 70 | 0.012152777777777778 | 0 | `3987796f54d548729ba70a14788adb03` |
| 171.6 | 70 | 70 | 0.012152777777777778 | 0 | `e73cb71d0e244c8e86265543b199d3c5` |
| 172.6 | 70 | 70 | 0.012152777777777778 | 0 | `c05a469362f344c4a517305236a85a60` |
| 173.6 | 70 | 70 | 0.012152777777777778 | 0 | `c683be9b20534335911f69cd50dad145` |
| 175.0 | 70 | 70 | 0.012152777777777778 | 0 | `c603fd9e5ed745e69831847471b3ed44` |
| 177.0 | 70 | 70 | 0.012152777777777778 | 0 | `68966b021d4e4044a15fbbbd6578f5c9` |
| 179.0 | 70 | 70 | 0.012152777777777778 | 0 | `f5e535177b0f4622bd3e1e6db9d9bab0` |
| 180.2 | 70 | 70 | 0.012152777777777778 | 0 | `d26336c9b81c4c63a8cd9dc134616717` |
| 181.2 | 70 | 70 | 0.012152777777777778 | 0 | `e1107d33aea54b4c9438664f4a6755f6` |
| 182.2 | 70 | 70 | 0.012152777777777778 | 0 | `b6ec92243d9a48c28ad429cc993725bf` |
| 183.2 | 70 | 70 | 0.012152777777777778 | 0 | `3c389638ed8443038b506f69993c712b` |
| 184.2 | 70 | 70 | 0.012152777777777778 | 0 | `9724bc18d672446fb28ba22e123aadf6` |
| 185.6 | 70 | 70 | 0.012152777777777778 | 0 | `a9ac0e3bf9e6431bab66195f4ed5a96d` |
| 187.0 | 70 | 70 | 0.012152777777777778 | 0 | `802625940965409e94007813b62091c6` |
| 188.4 | 70 | 70 | 0.012152777777777778 | 0 | `ffd9e1bcec1a43bcb6b7b992d5e636bc` |
| 190.0 | 70 | 70 | 0.012152777777777778 | 0 | `fab5e11f199242ef8721fc6bc5c11849` |
| 191.0 | 70 | 70 | 0.012152777777777778 | 0 | `31bd4c3003ff40bf828a93f78dfeab44` |
| 192.0 | 70 | 70 | 0.012152777777777778 | 0 | `3f88042c6b5b47a8a1d0b03e97fb1595` |
| 193.0 | 70 | 70 | 0.012152777777777778 | 0 | `641dedec141841ea9bfb4ba939c01818` |
| 194.0 | 70 | 70 | 0.012152777777777778 | 0 | `8e283eadf5bc465a92a3eb071f26b90f` |
| 195.4 | 70 | 70 | 0.012152777777777778 | 0 | `976bb5a7ab524d02bcd13842c80d361c` |
| 197.4 | 70 | 70 | 0.012152777777777778 | 0 | `1024ffdecd2c4719804b73117c53f5c1` |
| 199.0 | 70 | 70 | 0.012152777777777778 | 0 | `db30459def084ebc81e24834a5cb7a43` |
| 200.4 | 70 | 70 | 0.012152777777777778 | 0 | `d6a28dcd827245a4844880f603520c7e` |
| 201.4 | 70 | 70 | 0.012152777777777778 | 0 | `f94ecd47da9a4a9ba5d4508a1f62f6ea` |
| 202.4 | 70 | 70 | 0.012152777777777778 | 0 | `4f5c95cafaf24d4782d40f22e5f38e5f` |
| 203.4 | 70 | 70 | 0.012152777777777778 | 0 | `f61eb4a280c34407a5e4d9597d20ce26` |
| 204.4 | 70 | 70 | 0.012152777777777778 | 0 | `56a53d4174774087b7d68c1c1ed043f1` |
| 206.0 | 70 | 70 | 0.012152777777777778 | 0 | `21c1b6595d964ce5bfa65708cacc5c64` |
| 207.6 | 70 | 70 | 0.012152777777777778 | 0 | `64d7054a7d4047759afea1640c4ca821` |
| 209.6 | 70 | 70 | 0.012152777777777778 | 0 | `21d5368150ee4f0fb3ac97663afe7df2` |
| 210.8 | 70 | 70 | 0.012152777777777778 | 0 | `1ffb47ac073d4d33983bbc6ffc95de72` |
| 211.8 | 70 | 70 | 0.012152777777777778 | 0 | `060ccebbdce345d797dc1063f95dc010` |
| 212.8 | 70 | 70 | 0.012152777777777778 | 0 | `2586f0fd2f724a3d83eb2e367ced13af` |
| 213.8 | 70 | 70 | 0.012152777777777778 | 0 | `bc89967d2f624f6e865939a5a4e5cdf7` |
| 214.8 | 70 | 70 | 0.012152777777777778 | 0 | `9c9f5a49a8f94d278cf49f787b6042a8` |
| 216.6 | 70 | 70 | 0.012152777777777778 | 0 | `a7088d34a5de4dcb8a05820cee58909c` |
| 218.2 | 70 | 70 | 0.012152777777777778 | 0 | `5cf8c4bd7d9c475585e147dffc6349fc` |
| 220.0 | 70 | 70 | 0.012152777777777778 | 0 | `014f26bd9e1e4c6f9c21dcf255110007` |
| 221.0 | 70 | 70 | 0.012152777777777778 | 0 | `21fcba8e8d7544ce870f68027a4d22b1` |
| 222.0 | 70 | 70 | 0.012152777777777778 | 0 | `af52c4768f5441168278a25d8f5e2fc0` |
| 223.0 | 70 | 70 | 0.012152777777777778 | 0 | `a1084931e47546aabc77d8d1f5621763` |
| 224.0 | 70 | 70 | 0.012152777777777778 | 0 | `6041a6cfaeb640a18b44459893c8c009` |
| 225.0 | 70 | 70 | 0.012152777777777778 | 0 | `6134a8d62bea4bc3ac44a421ce9944e6` |
| 226.6 | 70 | 70 | 0.012152777777777778 | 0 | `8b5a66582c1945739345711e8e5dd716` |
| 228.6 | 70 | 70 | 0.012152777777777778 | 0 | `2c597f33998a4f60b16246baf72b5ea3` |
| 230.2 | 70 | 70 | 0.012152777777777778 | 0 | `91c21960d9c3413d8fb546abe2c07bfb` |
| 231.2 | 70 | 70 | 0.012152777777777778 | 0 | `13e4463f38a147d88bb499131668cab6` |
| 232.2 | 70 | 70 | 0.012152777777777778 | 0 | `6e40bdbbe12942ed89bc9bbc7a29a0e8` |
| 233.2 | 70 | 70 | 0.012152777777777778 | 0 | `666653e840ae44f1b32bfda08752cf67` |
| 234.2 | 70 | 70 | 0.012152777777777778 | 0 | `c80b46a251d34c8db3d9f6ade5ce657f` |
| 235.4 | 70 | 70 | 0.012152777777777778 | 0 | `9e355e8f93a043a38da3984bdf8ec876` |
| 237.2 | 70 | 70 | 0.012152777777777778 | 0 | `8f7b457fadea425a8e55997b1e49b181` |
| 239.0 | 70 | 70 | 0.012152777777777778 | 0 | `9ba5171c7868408aa1ff7a2523e08fd4` |
| 240.4 | 70 | 70 | 0.012152777777777778 | 0 | `1dfa00d079974b7f8e6a46e4e15929a1` |
| 241.4 | 70 | 70 | 0.012152777777777778 | 0 | `b8b63cf362214bfd8a5aa471ba3051d3` |
| 242.4 | 70 | 70 | 0.012152777777777778 | 0 | `a9b390a42cbd41df9d05d82868c05ea5` |
| 243.4 | 70 | 70 | 0.012152777777777778 | 0 | `1cfa1240c26f4608a8d4a972db793e76` |
| 244.4 | 70 | 70 | 0.012152777777777778 | 0 | `8ac86f2e2e1c465692b14f3d762fb007` |
| 245.8 | 70 | 70 | 0.012152777777777778 | 0 | `6a984e33666443479748fdcff9dffd23` |
| 247.2 | 70 | 70 | 0.012152777777777778 | 0 | `292e2d566fd242a3b36b72fafef1d37d` |
| 249.0 | 70 | 70 | 0.012152777777777778 | 0 | `dd67f592e99449dfa050ebd154ad3ffc` |
| 250.6 | 70 | 70 | 0.012152777777777778 | 0 | `68e27c56be554261ac23fb8297aeb078` |
| 251.6 | 70 | 70 | 0.012152777777777778 | 0 | `f80f727546ab452fb3bdb3a79fa6f074` |
| 252.6 | 70 | 70 | 0.012152777777777778 | 0 | `3c1f5156b55b4c7c98e0f1becc4b4ae5` |
| 253.6 | 70 | 70 | 0.012152777777777778 | 0 | `3e4123949baf4eae985177f5612992a0` |
| 254.6 | 70 | 70 | 0.012152777777777778 | 0 | `e7572d9ea3be4380bb66afde9b54a67f` |
| 256.0 | 70 | 70 | 0.012152777777777778 | 0 | `3ce03b732b244b67b64d4ec1260d8ea7` |
| 257.8 | 70 | 70 | 0.012152777777777778 | 0 | `04ee6a70e3314eb2b9d1d1a6c6d98157` |
| 259.4 | 70 | 70 | 0.012152777777777778 | 0 | `b096af7159bc45e49b1f66d3f286b9f2` |
| 260.8 | 70 | 70 | 0.012152777777777778 | 0 | `4b01c78df63e4df088f42f925ebd0b58` |
| 261.8 | 70 | 70 | 0.012152777777777778 | 0 | `52137f68d98245109e694749fd726efe` |
| 262.8 | 70 | 70 | 0.012152777777777778 | 0 | `a838c423389840b091289c4bd10ba6af` |
| 263.8 | 70 | 70 | 0.012152777777777778 | 0 | `85fb8fe807194a6497c56413156072c8` |
| 264.8 | 70 | 70 | 0.012152777777777778 | 0 | `4d8c79e4c3fc4973974faa32d596e464` |
| 266.0 | 70 | 70 | 0.012152777777777778 | 0 | `1eccac4158f14e01909bb39ac7d340b0` |
| 268.0 | 70 | 70 | 0.012152777777777778 | 0 | `65b1db4e0d034ac5bc724037afc31be5` |
| 270.0 | 70 | 70 | 0.012152777777777778 | 0 | `25e00dcdc3f744059f157b84671170b7` |
| 271.2 | 70 | 70 | 0.012152777777777778 | 0 | `7dbd8d2d3b444ce9963dbc531818e8e5` |
| 272.2 | 70 | 70 | 0.012152777777777778 | 0 | `c97f638c461e46f99d8bbd67b7817e87` |
| 273.2 | 70 | 70 | 0.012152777777777778 | 0 | `33453376fe724376a5bbae376c151367` |
| 274.2 | 70 | 70 | 0.012152777777777778 | 0 | `5aa49c3a0e1a41479b6aaeee7a1a93c9` |
| 275.2 | 70 | 70 | 0.012152777777777778 | 0 | `5ead74c8e9b240c7be29a0c63b10e344` |
| 276.8 | 70 | 70 | 0.012152777777777778 | 0 | `2c5bd18bfac044cf92ea3233a2ef5d17` |
| 278.4 | 70 | 70 | 0.012152777777777778 | 0 | `8712b0da31534af9afea4e9ba23dbe77` |
| 280.4 | 70 | 70 | 0.012152777777777778 | 0 | `301d07895d974b6a937afe7885e42db8` |
| 281.4 | 70 | 70 | 0.012152777777777778 | 0 | `51b19ebb2b6c40cea7e31f6a0dfe7c1a` |
| 282.4 | 70 | 70 | 0.012152777777777778 | 0 | `b1155ba742f04227905239a5044e4114` |
| 283.4 | 70 | 70 | 0.012152777777777778 | 0 | `ee78ccbaa1c94feb8d6d6be9160dc2ae` |
| 284.4 | 70 | 70 | 0.012152777777777778 | 0 | `db93a65195374a0eb2d890864d4bde9f` |
| 285.4 | 70 | 70 | 0.012152777777777778 | 0 | `5b12af151b67427e87286c551466d38b` |
| 287.4 | 70 | 70 | 0.012152777777777778 | 0 | `e9317c0bc3eb4d3bbc54adeb92c22db4` |
| 289.0 | 70 | 70 | 0.012152777777777778 | 0 | `8dc7914d2be744c2b972a9fa5b84ee9a` |
| 290.6 | 70 | 70 | 0.012152777777777778 | 0 | `8d6a42e56589435f972519f6d884931a` |
| 291.6 | 70 | 70 | 0.012152777777777778 | 0 | `d1a2aa82740a4bafb926e784a8e2d956` |
| 292.6 | 70 | 70 | 0.012152777777777778 | 0 | `a4796674821a4586a532ace3bd965006` |
| 293.6 | 70 | 70 | 0.012152777777777778 | 0 | `a7737ef582954029906676c77f566ef1` |
| 294.6 | 70 | 70 | 0.012152777777777778 | 0 | `bf242e7a43ac4a40b332eb6c3dba793d` |
| 295.6 | 70 | 70 | 0.012152777777777778 | 0 | `f7769e0941434a3b970877dc2ad1296a` |
| 297.6 | 70 | 70 | 0.012152777777777778 | 0 | `3ddd60acf91d4200946be0004ea99308` |
| 299.2 | 70 | 70 | 0.012152777777777778 | 0 | `fd4e6d9414e64b04943eb2854b66c2f5` |
| 300.0 | 70 | 70 | 0.012152777777777778 | 0 | `b633fe8b4dec492698689f0c6a40d991` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=645
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1366 | 0.017162240715254247 / 0.17615897301584482 | 0 / 1272 | 1272 / 0 | 1272 / 0 | 170 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1272 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1272 | 0.0% | no attributable action-effect or objective-progress evidence (1272) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 102 | 0 / 0 | 97 | 56 | 0.0 | 0 |
| 30.0–60.0 | 100 | 0 / 0 | 199 | 61 | 0.0 | 0 |
| 60.0–90.0 | 114 | 0 / 0 | 459 | 60 | 1.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–388.22106443400844 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `523ca5645220408b8a902359d1dd1a84` |
| 1.4 | 0 | 0 | 0.0 | 0 | `c48224eb855b4fbb860330c150ac2057` |
| 3.0 | 0 | 0 | 0.0 | 0 | `e68a303cc761421a88eeb42403cde8e1` |
| 4.8 | 1 | 1 | 0.0 | 1 | `9b31efb385e14f7c8d9139fdec20a791` |
| 5.8 | 1 | 1 | 0.0 | 0 | `6616bd984b6c41b095c86a8d50477811` |
| 6.8 | 1 | 1 | 0.0 | 0 | `eb87c66de0dd4b5891b74bb14886abc8` |
| 7.8 | 1 | 1 | 0.0 | 0 | `94dce812657541c981951a41b80395e0` |
| 8.8 | 1 | 1 | 0.0 | 0 | `76ebac6d369346c19f5bbf21289e7549` |
| 10.0 | 1 | 1 | 0.0 | 0 | `541688cfe3df4b43add15e37a3af1b11` |
| 12.0 | 1 | 1 | 0.0 | 0 | `a119f1b286e34632a951221342f46cb9` |
| 13.2 | 1 | 1 | 0.0 | 0 | `e78da527c4c04da897e2088913458103` |
| 15.0 | 1 | 1 | 0.0 | 0 | `c391226d64a74c32b1b479d889e716b2` |
| 16.0 | 1 | 1 | 0.0 | 0 | `d0ac8d9a279048879d1b81b243311c72` |
| 17.0 | 1 | 1 | 0.0 | 0 | `10de9bff42324296a138f71c93399f2a` |
| 18.0 | 1 | 1 | 0.0 | 0 | `f92566d775a845038ab9e05d9dfea98f` |
| 19.0 | 1 | 1 | 0.0 | 0 | `df31e10e88d64d59b892388e5f5c3f29` |
| 20.0 | 1 | 1 | 0.0 | 0 | `394c162c847247ce9583237bf6b4b33a` |
| 22.0 | 1 | 1 | 0.0 | 0 | `6961ceb310b443b697192b9663314f6a` |
| 24.0 | 1 | 1 | 0.0 | 0 | `d9e4237ee8db4fd6a419be2610c339bc` |
| 25.4 | 1 | 1 | 0.0 | 0 | `c38d080ed4c345059b1983f3bb8b108b` |
| 26.4 | 0 | 1 | 0.0 | -1 | `682ffc53977e4b5a8c832593fc78107f` |
| 27.4 | 0 | 1 | 0.0 | 0 | `996928dee92947b1b29c37c41ee20d3d` |
| 29.4 | 0 | 1 | 0.0 | 0 | `e9873b4eeffd4556bdb1168d5b492d2c` |
| 31.4 | 0 | 1 | 0.0 | 0 | `09d7d7cd8f1948dc8c628a069afb8c03` |
| 32.8 | 0 | 1 | 0.0 | 0 | `9e0b8a14055a4e7b8fbb9afb0fb288d2` |
| 33.8 | 1 | 1 | 0.0 | 1 | `fed72b13263f4bfb903e9fd872d275af` |
| 34.8 | 1 | 1 | 0.0 | 0 | `280296404b8a426c94e44bb7948545b0` |
| 35.8 | 1 | 1 | 0.0 | 0 | `03fe8c23f51849dab4d46fe83f619ee2` |
| 36.8 | 1 | 1 | 0.0 | 0 | `24d3718508ae463494f27df51b6cb291` |
| 37.8 | 1 | 1 | 0.0 | 0 | `02480aec235246a2836997571ee11f7b` |
| 39.6 | 1 | 1 | 0.0 | 0 | `149acfda99604d2ba259a3f6c10e72ab` |
| 41.4 | 1 | 1 | 0.0 | 0 | `afe2150fd9e8472fbd1753049ffc8ed2` |
| 43.2 | 1 | 1 | 0.0 | 0 | `8c060f5ee37b4b0481954a8c3a52c1c6` |
| 44.2 | 1 | 1 | 0.0 | 0 | `09180973a1a04f8388284ba42dee0754` |
| 45.2 | 1 | 1 | 0.0 | 0 | `18190e75ca5e4fcb8afcceefc13ae56a` |
| 46.2 | 1 | 1 | 0.0 | 0 | `d6d44a6899064a3381a4d8ee6824f544` |
| 47.2 | 1 | 1 | 0.0 | 0 | `a671801a982c465cbe6fc4c336dedce2` |
| 48.4 | 1 | 1 | 0.0 | 0 | `ca62831890ab4269b201edf19418957a` |
| 50.4 | 1 | 1 | 0.0 | 0 | `0581b5082663498d8bf5a661bb00e500` |
| 52.2 | 1 | 1 | 0.0 | 0 | `aca11ebd9aab4cf6926e688267b902d2` |
| 53.6 | 1 | 1 | 0.0 | 0 | `568f79f0810341f4abc5118efc58c763` |
| 54.6 | 1 | 1 | 0.0 | 0 | `ccc2b40703b0487aab745efb8e209628` |
| 55.6 | 1 | 1 | 0.0 | 0 | `399815b98c5a40cb979d606233686eb8` |
| 56.6 | 0 | 1 | 0.0 | -1 | `2adc22983f4e439f8986af383dda75a0` |
| 58.4 | 0 | 1 | 0.0 | 0 | `909ccd2b9335479ba41effae7e1b87df` |
| 59.8 | 0 | 1 | 0.0 | 0 | `f7e360e9242c4dc3a50d48d3fd94914e` |
| 61.6 | 0 | 1 | 0.0 | 0 | `9682711b7c8c497aa4f481c19e361365` |
| 62.8 | 1 | 1 | 0.0 | 1 | `97fcfa4c5a59435aaee9dfd803d457fe` |
| 63.8 | 1 | 1 | 0.0 | 0 | `b26be843a6084308ba226132ada134b5` |
| 64.8 | 1 | 1 | 0.0 | 0 | `7509bb6118494d26abad5481619c00e6` |
| 65.8 | 1 | 1 | 0.0 | 0 | `11199800f03042378fe9c49eb58fb03b` |
| 66.8 | 1 | 1 | 0.0 | 0 | `9e0ee4ee7f5a42aea1be0d9fc1d60b34` |
| 68.2 | 1 | 1 | 0.0 | 0 | `81276639a34b4f78b148215335eae750` |
| 70.0 | 1 | 1 | 0.0 | 0 | `e044ecda60e740d7a708aee535910a71` |
| 71.6 | 1 | 1 | 0.0 | 0 | `9dc2b90b5e0a4f4b92bc6cffb3c0ca5f` |
| 72.8 | 1 | 1 | 0.0 | 0 | `1451335aa8e347a295f31b984009279e` |
| 73.8 | 1 | 1 | 0.0 | 0 | `686abe61cecf49a697ad4594de98a5ed` |
| 74.8 | 1 | 1 | 0.0 | 0 | `85ed9b72485b45d2a16e502b4c892bbf` |
| 75.8 | 1 | 1 | 0.0 | 0 | `cf4814fc92dc4a2c8f1cf7705a037acd` |
| 76.8 | 1 | 1 | 0.0 | 0 | `c003f32682ee45e89763270f377d97b3` |
| 78.4 | 1 | 1 | 0.0 | 0 | `4a457310cc374cc5bf7db366b3cd07b6` |
| 80.4 | 1 | 1 | 0.0 | 0 | `071c8e4c6ead40618317dc911d0e1593` |
| 82.4 | 1 | 1 | 0.0 | 0 | `3fe5867180074351ab651e520c81d9d6` |
| 83.4 | 1 | 1 | 0.0 | 0 | `7d7a5a2659e54f88ab68584d5b6cda4f` |
| 84.4 | 1 | 1 | 0.0 | 0 | `6f17eaa75c5f4798a7873c241b3475fb` |
| 85.4 | 1 | 1 | 0.0 | 0 | `5e5d64867ce0484b8365a24f3e754e4f` |
| 86.4 | 1 | 1 | 0.0 | 0 | `e85c46f88b97492c916fdcf91f886369` |
| 87.4 | 1 | 1 | 0.0 | 0 | `7f70b4944a32473db0923c867e299567` |
| 88.4 | 1 | 1 | 0.0 | 0 | `2fee9ae6f6564e988b443634cb682327` |
| 89.4 | 1 | 1 | 0.0 | 0 | `a728d08c32af4e4ca6ab93977f113a76` |
| 90.4 | 1 | 1 | 0.0 | 0 | `5f1ff0d3b2cf449e8a3c5267e4f60ed8` |
| 91.4 | 1 | 1 | 0.0 | 0 | `c5bae050fb374050b4c1d60b6e84e7a4` |
| 92.4 | 1 | 1 | 0.0 | 0 | `b6effb19724940f4aede89449f2da0dd` |
| 93.4 | 1 | 1 | 0.0 | 0 | `75350d8f469f4dc0a86c6d0d67197377` |
| 94.4 | 1 | 1 | 0.0 | 0 | `8cae9158381b43b98fe6fd5efee2c6a0` |
| 95.4 | 1 | 1 | 0.0 | 0 | `c8c0e0e62e3a4ecfbf4ffd5106bb91b7` |
| 96.4 | 1 | 1 | 0.0 | 0 | `0d0935749b4146cb89b10c441f7d9bdb` |
| 97.4 | 1 | 1 | 0.0 | 0 | `d194236d463f429eb272f4ac07e31ef0` |
| 98.4 | 1 | 1 | 0.0 | 0 | `2b1c9c0ca7104dd6a88f6fb771b0818f` |
| 99.4 | 1 | 1 | 0.0 | 0 | `4418f1a4d24240e2b9ad8156b697d810` |
| 100.4 | 1 | 1 | 0.0 | 0 | `4d88a7c955c145d982b3408bfd96e292` |
| 101.4 | 1 | 1 | 0.0 | 0 | `bcb5c4cf02a74d86857e98f08cdc1d4f` |
| 102.4 | 1 | 1 | 0.0 | 0 | `1efa7145aa8c478d8f3e10fabacb432f` |
| 103.4 | 1 | 1 | 0.0 | 0 | `6deb998d64cb467d8bad0ac65c517263` |
| 104.4 | 1 | 1 | 0.0 | 0 | `4b9a93b6981c49988e5b474c49e06f00` |
| 105.4 | 1 | 1 | 0.0 | 0 | `815df0234ca0478b84e06d00b0f0b0db` |
| 106.4 | 1 | 1 | 0.0 | 0 | `c1ca57506c5f4cc4ad6e533392a3ee48` |
| 107.4 | 1 | 1 | 0.0 | 0 | `8756af644c404a22b00e30fe17d726fa` |
| 108.4 | 1 | 1 | 0.0 | 0 | `af9641a893754859865fb6cd4b654892` |
| 109.4 | 1 | 1 | 0.0 | 0 | `79433d3f186b4cc3ad5a39ac781c737d` |
| 110.4 | 1 | 1 | 0.0 | 0 | `100099e5d1ec43fa805e9adcddab67b6` |
| 111.4 | 1 | 1 | 0.0 | 0 | `c5ec41f426cc427eb07deb725c695791` |
| 112.4 | 1 | 1 | 0.0 | 0 | `6b7282a870054cebadfc2673d79af4da` |
| 113.4 | 1 | 1 | 0.0 | 0 | `1f1459ab69374cdda8d64662ca3aadeb` |
| 114.4 | 1 | 1 | 0.0 | 0 | `81042145a6b54ab4b8ae23356918d126` |
| 115.4 | 1 | 1 | 0.0 | 0 | `46ccd53c5f7c4989a4fe9db4d04f3f5c` |
| 116.4 | 1 | 1 | 0.0 | 0 | `eda85191daaa4a5e98c1a6a0e8861b5a` |
| 117.4 | 1 | 1 | 0.0 | 0 | `9c94bffeb9f44d14b483e0b74763b444` |
| 118.4 | 1 | 1 | 0.0 | 0 | `a75c26ed0267492f8be9130ac27fec5f` |
| 119.4 | 1 | 1 | 0.0 | 0 | `32fbb57cd5924e4489eeda5cafdccb58` |
| 120.4 | 1 | 1 | 0.0 | 0 | `d416bd32a8774420ad1f025219ba8501` |
| 121.4 | 1 | 1 | 0.0 | 0 | `91afa2cb969743c2b4d163ce6849fd60` |
| 122.4 | 1 | 1 | 0.0 | 0 | `6172a4f9b94840e19c83526ec76cd93f` |
| 123.4 | 1 | 1 | 0.0 | 0 | `d309d274b31b481e8e90b383359fc556` |
| 124.4 | 1 | 1 | 0.0 | 0 | `87a6b613293d479b83dcc6bfc08186bc` |
| 125.4 | 1 | 1 | 0.0 | 0 | `1ea7553fd35747c9a497d4c02e5ee282` |
| 126.4 | 1 | 1 | 0.0 | 0 | `b8dd440aecb94b20aa8649e5973eb767` |
| 127.4 | 1 | 1 | 0.0 | 0 | `a5a232ae7a3e477d980c2ee829be44f6` |
| 128.4 | 1 | 1 | 0.0 | 0 | `c4675a43525f4108be8409d70474750f` |
| 129.4 | 1 | 1 | 0.0 | 0 | `37483f9d9abc4ee1af4993e5bd6faeaf` |
| 130.4 | 1 | 1 | 0.0 | 0 | `06f4c065365f4f9da4485605327fa5ac` |
| 131.4 | 1 | 1 | 0.0 | 0 | `60286fe5a0ac4baba00752cc3482621a` |
| 132.4 | 1 | 1 | 0.0 | 0 | `1ae77dd2f9cd4d7d9212b49a1c24a37e` |
| 133.4 | 1 | 1 | 0.0 | 0 | `91fcd46ca2ba45bea5fa77d11b36553a` |
| 134.4 | 1 | 1 | 0.0 | 0 | `d2e166ff52d940bab6b5818124444cb4` |
| 135.4 | 1 | 1 | 0.0 | 0 | `22e7d7b12ce34d34985f154b2a6f20fc` |
| 136.4 | 1 | 1 | 0.0 | 0 | `65027846a61b47a4838edc9eec575a79` |
| 137.4 | 1 | 1 | 0.0 | 0 | `d7c60d9b34f4408ea5c67df35b8c315d` |
| 138.4 | 1 | 1 | 0.0 | 0 | `9a2da60b406742949c0289a5045834f4` |
| 139.4 | 1 | 1 | 0.0 | 0 | `b44898192bd94655b88a339681d4c8d3` |
| 140.4 | 1 | 1 | 0.0 | 0 | `f834250246904a16bce26ade0970e4ac` |
| 141.4 | 1 | 1 | 0.0 | 0 | `cc02451174cc41a899f2bbe2a066e02d` |
| 142.4 | 1 | 1 | 0.0 | 0 | `748ceb12969e4cc2a6a81957e3cba123` |
| 143.4 | 1 | 1 | 0.0 | 0 | `1b8f5d193d344cf195755fe4fb770401` |
| 144.4 | 1 | 1 | 0.0 | 0 | `564b4472fdf840ce9484127002cf0345` |
| 145.4 | 1 | 1 | 0.0 | 0 | `3d195fa92336491bac00d7f91112d0cb` |
| 146.4 | 1 | 1 | 0.0 | 0 | `4d7de5ad5cdb4eaca785e30cd61cf38d` |
| 147.4 | 1 | 1 | 0.0 | 0 | `7fb86dd619034a09b893d72da8cd4b30` |
| 148.4 | 1 | 1 | 0.0 | 0 | `03cecb557aa842ce904e0fee34159381` |
| 149.4 | 1 | 1 | 0.0 | 0 | `52a7ddb70b704894a154b6d4c5fb08a6` |
| 150.4 | 1 | 1 | 0.0 | 0 | `b5d0820cae1742aea91c8c6da066f69b` |
| 151.4 | 1 | 1 | 0.0 | 0 | `cf48580b03f94a6cbac934ce0ab232a9` |
| 152.4 | 1 | 1 | 0.0 | 0 | `65c42c2e7e164bffa7995280773910b0` |
| 153.4 | 1 | 1 | 0.0 | 0 | `65359c9c93c241a18fd0b8884854b97b` |
| 154.4 | 1 | 1 | 0.0 | 0 | `aafed009b25c4bc9a6217043f327919f` |
| 155.4 | 1 | 1 | 0.0 | 0 | `9ea0cdeb75ca44219b816013746d7525` |
| 156.4 | 1 | 1 | 0.0 | 0 | `b47cbcaea42347a4b94328c31b591c6a` |
| 157.4 | 1 | 1 | 0.0 | 0 | `7efb8ae0b7854d538c688b25ac2494d2` |
| 158.4 | 1 | 1 | 0.0 | 0 | `a8e9514cae4a40509a6a564b301328a5` |
| 159.4 | 1 | 1 | 0.0 | 0 | `a880ccaca17642a791dc9651a30dcbf0` |
| 160.4 | 1 | 1 | 0.0 | 0 | `55c96d4a56e349eca02af50210603d87` |
| 161.4 | 1 | 1 | 0.0 | 0 | `8fc04699dedf45a2995c3df74894cfca` |
| 162.4 | 1 | 1 | 0.0 | 0 | `0f55b38e41314f24b1f24b71c0d26380` |
| 163.4 | 1 | 1 | 0.0 | 0 | `dc7de918ba7c4fccbc28733ad237d3e7` |
| 164.4 | 1 | 1 | 0.0 | 0 | `8bdeb9179f5b47a3b9dc2c3fcdb8bb8d` |
| 165.4 | 1 | 1 | 0.0 | 0 | `84f2279d43fc401b949e228b27048031` |
| 166.4 | 1 | 1 | 0.0 | 0 | `b5189030092b4beebf63334117437aae` |
| 167.4 | 1 | 1 | 0.0 | 0 | `aa2171cb187a4d89be3a0bc7894af6ca` |
| 168.4 | 1 | 1 | 0.0 | 0 | `190e84a5975d4ebb9dcfef311483f382` |
| 169.4 | 1 | 1 | 0.0 | 0 | `3a1c4cd2b5c84951b36723db57d50143` |
| 170.4 | 1 | 1 | 0.0 | 0 | `a73cf71a3a384247979c5e5893ea0527` |
| 171.4 | 1 | 1 | 0.0 | 0 | `558b6e2db5134ac4949f124d57e8f785` |
| 172.4 | 1 | 1 | 0.0 | 0 | `eea73fe43d494477bff9ddb0bf873a7c` |
| 173.4 | 1 | 1 | 0.0 | 0 | `4ef5ecc97b054b6ca0e89acfb816ba8d` |
| 174.4 | 1 | 1 | 0.0 | 0 | `a25c3f63cf8f430f9dfd37580e93e41e` |
| 175.4 | 1 | 1 | 0.0 | 0 | `cd21957ded5f47748ff202e1c388b66d` |
| 176.4 | 1 | 1 | 0.0 | 0 | `3e97d71e17a34e5b990e06f225b978d6` |
| 177.4 | 1 | 1 | 0.0 | 0 | `56ac032b3e794d11b4e65b08412de938` |
| 178.4 | 1 | 1 | 0.0 | 0 | `034848aa9db64ea9b7597bf99b59c7f8` |
| 179.4 | 1 | 1 | 0.0 | 0 | `68ba385f1bce411fbabe5b8fcfff9f0b` |
| 180.4 | 1 | 1 | 0.0 | 0 | `876a3680bed1425abcd81f946eef97cf` |
| 181.4 | 1 | 1 | 0.0 | 0 | `87fcfd9e79ee4677b3d6880bd69754f1` |
| 182.4 | 1 | 1 | 0.0 | 0 | `0b36ec98187e4f02aef9e7a3871da7ee` |
| 183.4 | 1 | 1 | 0.0 | 0 | `bbd8d6f6fd664ef78682a5cef9a79222` |
| 184.4 | 1 | 1 | 0.0 | 0 | `e6e5aca36ad747dcadee51febf2d45af` |
| 185.4 | 1 | 1 | 0.0 | 0 | `6119479d7a6047dfb5cf69d1901d8ce8` |
| 186.4 | 1 | 1 | 0.0 | 0 | `63cfc612393f4674a4754bffd580cf4d` |
| 187.4 | 1 | 1 | 0.0 | 0 | `a072a684840646d4bb998b5afe77334e` |
| 188.4 | 1 | 1 | 0.0 | 0 | `6474f0cd59384fdd8ad7ff4347ad09c5` |
| 189.4 | 1 | 1 | 0.0 | 0 | `7f639d0aeed44cd5900df073556b11ed` |
| 190.4 | 1 | 1 | 0.0 | 0 | `8d7707286e214cb7a97d85aab7b8c4b1` |
| 191.4 | 1 | 1 | 0.0 | 0 | `37a8bc9ec80a4e34afa393b35590f15c` |
| 192.4 | 1 | 1 | 0.0 | 0 | `dd7fcfcf397343d7ba9303ebd033a036` |
| 193.4 | 1 | 1 | 0.0 | 0 | `9b880814ca324a6d896d6a200b896dde` |
| 194.4 | 1 | 1 | 0.0 | 0 | `348dec5db1f94bf7993b9da6f7ba7aae` |
| 195.4 | 1 | 1 | 0.0 | 0 | `ceede6e87aa142e4ad35c704a06f4e61` |
| 196.4 | 1 | 1 | 0.0 | 0 | `899379eab4e847ffaa9a93269b87f134` |
| 197.4 | 1 | 1 | 0.0 | 0 | `72e7f3bd372f4aec9dcee2381cfba21f` |
| 198.4 | 1 | 1 | 0.0 | 0 | `241454d959ac4c7d8d745a1c2bab8650` |
| 199.4 | 1 | 1 | 0.0 | 0 | `c07e4d132fdc409b928fd9567c35b55d` |
| 200.4 | 1 | 1 | 0.0 | 0 | `6966980d6957419280cf1fbe0c147440` |
| 201.4 | 1 | 1 | 0.0 | 0 | `622f0901d644438ebf99fc6f665ad1aa` |
| 202.4 | 1 | 1 | 0.0 | 0 | `cc174e1ed09142dc971e39da0b50c360` |
| 203.4 | 1 | 1 | 0.0 | 0 | `4a6cbff172944d04a9c06440d93b599b` |
| 204.4 | 1 | 1 | 0.0 | 0 | `28ef77e2ee904859bcf39638ac34f329` |
| 205.4 | 1 | 1 | 0.0 | 0 | `1f3e5e4aa5d04159911479a3b3a663eb` |
| 206.4 | 1 | 1 | 0.0 | 0 | `d74889199e7142a48eb9452c404d57da` |
| 207.4 | 1 | 1 | 0.0 | 0 | `b89eae1610cc46bc872c645de0e36aee` |
| 208.4 | 1 | 1 | 0.0 | 0 | `20c556d3df1248a8ba6d0b7f7dd68245` |
| 209.4 | 1 | 1 | 0.0 | 0 | `3096ff7cf0f3432d9c03f317a642d707` |
| 210.4 | 1 | 1 | 0.0 | 0 | `ce5f35be4845414286287b37e7d02c2e` |
| 211.4 | 1 | 1 | 0.0 | 0 | `2c74cc4e48ef42c8a9958dee0ea2529c` |
| 212.4 | 1 | 1 | 0.0 | 0 | `e64d29a8d4124281a80afabd2134531b` |
| 213.4 | 1 | 1 | 0.0 | 0 | `614c920f08b7412ba3f2fde9b26d4f13` |
| 214.4 | 1 | 1 | 0.0 | 0 | `d5ed7a97245c47d599a9da78319f333d` |
| 215.4 | 1 | 1 | 0.0 | 0 | `9789a0db75724bf9b5a1b666b6ff85b4` |
| 216.4 | 1 | 1 | 0.0 | 0 | `3bed73616c7448559ae5dbe13a50655f` |
| 217.4 | 1 | 1 | 0.0 | 0 | `516d549b8e5b4eefa0201cbd6d572eb5` |
| 218.4 | 1 | 1 | 0.0 | 0 | `098bd40405c44e96b75586dc02c4b2ac` |
| 219.4 | 1 | 1 | 0.0 | 0 | `6a673d242658435688e6a61872fa1a6d` |
| 220.4 | 1 | 1 | 0.0 | 0 | `9bcebbbf599a4aff944d477a9b916453` |
| 221.4 | 1 | 1 | 0.0 | 0 | `d5d4a1093fb846a49d2c49c625788f89` |
| 222.4 | 1 | 1 | 0.0 | 0 | `3cfdb6ac76714a19bb0bf3cc27e28929` |
| 223.4 | 1 | 1 | 0.0 | 0 | `f51b730bbbe247dfabb37d8553a6ba06` |
| 224.4 | 1 | 1 | 0.0 | 0 | `f62bac416bc24e26afa974c40d75ddc9` |
| 225.4 | 1 | 1 | 0.0 | 0 | `71783f096ce54fccafdac82595fa9e86` |
| 226.4 | 1 | 1 | 0.0 | 0 | `716cc062296843d6b655d24fa21b5e24` |
| 227.4 | 1 | 1 | 0.0 | 0 | `accc231cf7fc4d188ce56e7e6795b516` |
| 228.4 | 1 | 1 | 0.0 | 0 | `0b0f4a17b2e44f7d9ab706b9c9c44297` |
| 229.4 | 1 | 1 | 0.0 | 0 | `c42d2b2a32b74d9e83688c09199c88c5` |
| 230.4 | 1 | 1 | 0.0 | 0 | `b2446dd4c41e4d0483f4744a2e4c5733` |
| 231.4 | 1 | 1 | 0.0 | 0 | `9d8f489105e242f5af27569e715e2c06` |
| 232.4 | 1 | 1 | 0.0 | 0 | `9dbf71017c744db995216ac51fe65865` |
| 233.4 | 1 | 1 | 0.0 | 0 | `79188aef25dd4b8eb640c8394cc7d6c0` |
| 234.4 | 1 | 1 | 0.0 | 0 | `5c2bd999ee884baca14c8920ffaaf75e` |
| 235.4 | 1 | 1 | 0.0 | 0 | `ca1865047f8b49008be1c54ef5e115e1` |
| 236.4 | 1 | 1 | 0.0 | 0 | `4fa1072c8d7748e39e67e5f7597d33a9` |
| 237.4 | 1 | 1 | 0.0 | 0 | `850fb9f2a3ca4e7aad8fbbddf5367e1b` |
| 238.4 | 1 | 1 | 0.0 | 0 | `cba9ce09521948ec801befd1eac10cbc` |
| 239.4 | 1 | 1 | 0.0 | 0 | `e0d771f0d25c482890dd14578ad3d041` |
| 240.4 | 1 | 1 | 0.0 | 0 | `ccf12a618366499195760e2032c44156` |
| 241.4 | 1 | 1 | 0.0 | 0 | `f4914d53e29f4796b9a7d69da3eb45b5` |
| 242.4 | 1 | 1 | 0.0 | 0 | `d238925c7c0a480caa2ef9ec63275366` |
| 243.4 | 1 | 1 | 0.0 | 0 | `219131f4cff84516ae681eda480fce43` |
| 244.4 | 1 | 1 | 0.0 | 0 | `70c37e934d80456f8203799cb94c2a8b` |
| 245.4 | 1 | 1 | 0.0 | 0 | `e49706a9aa004d6bbe3f6cfee68ec8bd` |
| 246.4 | 1 | 1 | 0.0 | 0 | `e97ad295d1ec4ba49640a22b25ac21cd` |
| 247.4 | 1 | 1 | 0.0 | 0 | `7f80d0b60cb048339eaada1028ef422c` |
| 248.4 | 1 | 1 | 0.0 | 0 | `2507c8c89f254cfc857e7254029fcb7b` |
| 249.4 | 1 | 1 | 0.0 | 0 | `453bb784511f4864afdfd7a3c99496d4` |
| 250.4 | 1 | 1 | 0.0 | 0 | `c78e51efea1b411f880d17e71eeba9d5` |
| 251.4 | 1 | 1 | 0.0 | 0 | `9e4c8b53062245d1892ab15178513067` |
| 252.4 | 1 | 1 | 0.0 | 0 | `648fb6821477427990ca596e1c367db2` |
| 253.4 | 1 | 1 | 0.0 | 0 | `7dbd2fbd510c4fd0b9985474ab1785fa` |
| 254.4 | 1 | 1 | 0.0 | 0 | `65a82ebab2bd46e79560d05779f3b515` |
| 255.4 | 1 | 1 | 0.0 | 0 | `7afd85ed96d54fa3a163c5299fd1fe99` |
| 256.4 | 1 | 1 | 0.0 | 0 | `1d8ffb192a7542b590e3220abdde0dea` |
| 257.4 | 1 | 1 | 0.0 | 0 | `6cc1301ac8fc4a0bac2606120d862c1c` |
| 258.4 | 1 | 1 | 0.0 | 0 | `2feaf76468d04c39afc7fd4d6cf7807e` |
| 259.4 | 1 | 1 | 0.0 | 0 | `0dfd1b9ff7b444edb02cb8b46d8cb279` |
| 260.4 | 1 | 1 | 0.0 | 0 | `4113ec8691ed47838fe3b69253f72ff5` |
| 261.4 | 1 | 1 | 0.0 | 0 | `be15e40b755d48b5bba5292d6e6764f3` |
| 262.4 | 1 | 1 | 0.0 | 0 | `f65bee4c965c47ddbbd238d08e250860` |
| 263.4 | 1 | 1 | 0.0 | 0 | `3d6e379324994f539c93f22a443970c5` |
| 264.4 | 1 | 1 | 0.0 | 0 | `6f932c59005c4c0b854a4f97888b1192` |
| 265.4 | 1 | 1 | 0.0 | 0 | `c34b638d67864c8da29ed4dde1b3f24b` |
| 266.4 | 1 | 1 | 0.0 | 0 | `f075e0b08fb34d249f2cf23583244309` |
| 267.4 | 1 | 1 | 0.0 | 0 | `f8fca18b28d34fcdba84a60a43c39f73` |
| 268.4 | 1 | 1 | 0.0 | 0 | `07da30099c0d493d80c818e5d466fa46` |
| 269.4 | 1 | 1 | 0.0 | 0 | `f7fc4c7b5e3a42cf80a09fb35236a025` |
| 270.4 | 1 | 1 | 0.0 | 0 | `21cf5b25d2e44c9fb7c17df0e59427b2` |
| 271.4 | 1 | 1 | 0.0 | 0 | `370ae59e6bd24894924e7e36f4b8853a` |
| 272.4 | 1 | 1 | 0.0 | 0 | `9d79877be3f9438ea2bc352692d62dff` |
| 273.4 | 1 | 1 | 0.0 | 0 | `bbfefef55a3947d1807dd2d7297f8575` |
| 274.4 | 1 | 1 | 0.0 | 0 | `f64971af726f4c879eeabb82f301d4dd` |
| 275.4 | 1 | 1 | 0.0 | 0 | `fc9a495fad2c4d4bbec82fdd974fc2b4` |
| 276.4 | 1 | 1 | 0.0 | 0 | `0259dbbfbdf8451eb7c994eeda0196e7` |
| 277.4 | 1 | 1 | 0.0 | 0 | `d5b282b2a4f445bdad2e497ba91b62a5` |
| 278.4 | 1 | 1 | 0.0 | 0 | `6d0bb64f3f334f07b66716c50ee477d9` |
| 279.4 | 1 | 1 | 0.0 | 0 | `f9b54d33e8d040158c803eb4dd3ece5f` |
| 280.4 | 1 | 1 | 0.0 | 0 | `a6ffba28385143f4b9d31a12c5fca57b` |
| 281.4 | 1 | 1 | 0.0 | 0 | `b1ca43e96a6846d3a3c0a8babfbee462` |
| 282.4 | 1 | 1 | 0.0 | 0 | `2b10015634eb40698d84260bfd10e96a` |
| 283.4 | 1 | 1 | 0.0 | 0 | `0235691f8ead4ad3a7a38c5fcc828d5a` |
| 284.4 | 1 | 1 | 0.0 | 0 | `ceddaf0aab8b4c2a81536fb917f17dea` |
| 285.4 | 1 | 1 | 0.0 | 0 | `c4e562a883b64b9c84efcbefcb1f1f77` |
| 286.4 | 1 | 1 | 0.0 | 0 | `e0c2b94f41184f2ca4f96b741312ce3b` |
| 287.4 | 1 | 1 | 0.0 | 0 | `39c8ebc085b44b01bbddcc4f7e9428e2` |
| 288.4 | 1 | 1 | 0.0 | 0 | `4426760f90084ee9aba7c8682d2c3a51` |
| 289.4 | 1 | 1 | 0.0 | 0 | `6d129b27b6f149a6aae4309738693ef1` |
| 290.4 | 1 | 1 | 0.0 | 0 | `c3fd18415e814ebf9153db52c85c902e` |
| 291.4 | 1 | 1 | 0.0 | 0 | `fd1160d5406a4879a2000614b10a9592` |
| 292.4 | 1 | 1 | 0.0 | 0 | `c54b341fab0f42f497dc3a54c0f47f8b` |
| 293.4 | 1 | 1 | 0.0 | 0 | `5089b44bd0364386b0418460af962fdc` |
| 294.4 | 1 | 1 | 0.0 | 0 | `b2ffdf08a91640029ef847efd70864a9` |
| 295.4 | 1 | 1 | 0.0 | 0 | `503eef48c47e4faa8a2349fa47fcfba4` |
| 296.4 | 1 | 1 | 0.0 | 0 | `191a7ff276b44879a62ece3482b68c50` |
| 297.4 | 1 | 1 | 0.0 | 0 | `5d529a062aa8470fbe0e9bf5d2ca5ff5` |
| 298.4 | 1 | 1 | 0.0 | 0 | `e5da4889c64b4c6e9f8cc015b8475e90` |
| 299.4 | 1 | 1 | 0.0 | 0 | `ccceab7f44374592af2d0dd2de4c9e9f` |
| 300.0 | 1 | 1 | 0.0 | 0 | `e6a15a57989a49aea899daf4c096f1d4` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1272
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1057 | 0.06796409421036607 / 0.3943933470000047 | 0 / 775 | 775 / 0 | 775 / 0 | 215 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 775 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/775 | 0.0% | no attributable action-effect or objective-progress evidence (775) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 87 | 0 / 0 | 72 | 12 | 29.0 | 0 |
| 30.0–60.0 | 101 | 0 / 0 | 89 | 63 | 29.0 | 0 |
| 60.0–90.0 | 101 | 0 / 0 | 69 | 63 | 32.0 | 0 |
| 90.0–120.0 | 101 | 0 / 0 | 232 | 69 | 15.0 | 0 |
| 120.0–150.0 | 104 | 0 / 0 | 29 | 11 | 0.0 | 0 |
| 150.0–180.0 | 127 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 121 | 0 / 0 | 16 | 0 | 0.0 | 0 |
| 210.0–240.0 | 94 | 0 / 0 | 44 | 0 | 0.0 | 0 |
| 240.0–270.0 | 111 | 0 / 0 | 43 | 1 | 0.0 | 0 |
| 270.0–300.0 | 110 | 0 / 0 | 34 | 2 | 0.0 | 0 |
| 300.0–307.1110589989985 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `d36f58d7cc74452eabf6c2602b04bc9f` |
| 2.0 | 2 | 2 | 0.0033333333333333335 | 2 | `ad4dd20367c5464f95bc5b0c7d7028d0` |
| 3.4 | 3 | 3 | 0.005 | 1 | `a0ff3403fcb34e56ae4c9998d001ac9a` |
| 4.4 | 4 | 4 | 0.006666666666666667 | 1 | `2661b1031d83473cb6aa5fc740ec943f` |
| 6.0 | 6 | 6 | 0.01 | 2 | `7d34e15f8d8646079846017bed0c76b3` |
| 8.0 | 8 | 8 | 0.013333333333333334 | 2 | `d08abcc336c84bf7b2af3ad0070dbb3d` |
| 9.6 | 9 | 9 | 0.015 | 1 | `0f47c1ae79c24cb38e9a6c467ad3978f` |
| 11.2 | 11 | 11 | 0.018333333333333333 | 2 | `bda46ce524ef436cbd5aad7ac052700f` |
| 13.0 | 13 | 13 | 0.021666666666666667 | 2 | `6afac1b729274dfd91e7ae1afa71d313` |
| 14.8 | 15 | 15 | 0.025 | 2 | `4c08f46453a145b9aac9da70f194ac85` |
| 16.0 | 16 | 16 | 0.02666666666666667 | 1 | `29bd6b09fc0141ba9f09afc9d7b42896` |
| 17.4 | 17 | 17 | 0.028333333333333332 | 1 | `3488df9cb5f2411983871217c2f4b1b6` |
| 18.8 | 19 | 19 | 0.03166666666666667 | 2 | `b2773fcd94d647fc8ad2d8321de626ad` |
| 20.6 | 20 | 20 | 0.03333333333333333 | 1 | `3c20a21692bd4c5bb50d1d69aa97e954` |
| 22.2 | 22 | 22 | 0.03666666666666667 | 2 | `a92e1c907ef44878abbf893dbd5e8e00` |
| 23.2 | 23 | 23 | 0.03833333333333333 | 1 | `7960af8e0809494f87c875638c232209` |
| 24.2 | 24 | 24 | 0.04 | 1 | `c0109c30d5374f5789c4c9eb2efc7ecd` |
| 25.2 | 25 | 25 | 0.041666666666666664 | 1 | `bd0143ffe2c14dbf94a9ac458a7cfc49` |
| 26.2 | 26 | 26 | 0.043333333333333335 | 1 | `855866f19c1c4885b89bd666cd343bfa` |
| 27.4 | 27 | 27 | 0.045 | 1 | `2f5eae0f188745c4ae531dd2880d2655` |
| 29.0 | 29 | 29 | 0.04833333333333333 | 2 | `1575c6552127472b911e8d1f97ac69a5` |
| 30.8 | 30 | 30 | 0.05 | 1 | `235d7d0103544701a1ad7da03d0fe350` |
| 32.0 | 32 | 32 | 0.05333333333333334 | 2 | `c96ec6918e584afda2edced8366224a5` |
| 33.0 | 33 | 33 | 0.055 | 1 | `59343930b97a43f3818d4a9ac483f87c` |
| 34.0 | 34 | 34 | 0.056666666666666664 | 1 | `3cb2a3b4009a4f9f9dfd530352fb2e59` |
| 35.0 | 35 | 35 | 0.058333333333333334 | 1 | `fcd053b8d5af46f2b67ac695406386d7` |
| 36.0 | 36 | 36 | 0.06 | 1 | `4795546726184dd2b73a6b16c867c2e9` |
| 37.0 | 37 | 37 | 0.06166666666666667 | 1 | `6927d6c0a61e46c583da2896db76ef2c` |
| 38.6 | 38 | 38 | 0.06333333333333334 | 1 | `b28848d7fab74244a9b9dd16eb277692` |
| 40.2 | 40 | 40 | 0.06666666666666667 | 2 | `42232fe7d646434e9d8b8dc1a929fa99` |
| 42.0 | 42 | 42 | 0.07 | 2 | `0e7d98e5b0b343b08a49d0ce04c22bae` |
| 43.0 | 43 | 43 | 0.07166666666666667 | 1 | `b5329837388e42b482fcc7e77c19e2bc` |
| 44.0 | 44 | 44 | 0.07333333333333333 | 1 | `9acfad498fbe4b938e420cec82d182d2` |
| 45.0 | 45 | 45 | 0.075 | 1 | `0f64a5c2ac8a440caebfd10943909dfb` |
| 46.0 | 46 | 46 | 0.07666666666666666 | 1 | `4318cca1fdbe4fe5b0831fa6201815af` |
| 47.0 | 47 | 47 | 0.07833333333333334 | 1 | `26c847d59fa14fd99fb93025c1570c92` |
| 49.0 | 49 | 49 | 0.08166666666666667 | 2 | `4d28141b3ef84ca5b77725017e1836a1` |
| 50.6 | 50 | 50 | 0.08333333333333333 | 1 | `2f006d625f264ad18b8706a40bba67ae` |
| 52.2 | 52 | 52 | 0.08666666666666667 | 2 | `814f9ee99fe448eaa6c7c67b78d694a0` |
| 53.2 | 53 | 53 | 0.08833333333333333 | 1 | `179149352bf54d6aa21e816923f2c503` |
| 54.2 | 54 | 54 | 0.09 | 1 | `187a87afb4d04060980f45a5fe4008d4` |
| 55.2 | 55 | 55 | 0.09166666666666666 | 1 | `59f77cf5ed9f48ae91eac992688f776e` |
| 56.2 | 56 | 56 | 0.09333333333333334 | 1 | `df242c75ac1d4142ad58e6c6dc9c3cdc` |
| 57.2 | 57 | 57 | 0.095 | 1 | `16dd254fc3b14b4f9b2b5fb4eec3d5d1` |
| 58.6 | 58 | 58 | 0.09666666666666666 | 1 | `1315299609664a8d9ac5f9f03cd2016a` |
| 60.4 | 60 | 60 | 0.1 | 2 | `3c5504bcc518476b96debfc1cf4506da` |
| 62.2 | 62 | 62 | 0.10333333333333333 | 2 | `31fd62a8f8cf45d9968c4842d802600b` |
| 63.2 | 63 | 63 | 0.105 | 1 | `9eeda38a6a704ec590ef99884a0c9bab` |
| 64.2 | 64 | 64 | 0.10666666666666667 | 1 | `f34de34faacd49de8e3059833784d14b` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 1 | `afb6d8d2b733474f920f7118a2e38570` |
| 66.2 | 66 | 66 | 0.11 | 1 | `5dbfc5b74e68482783d1224b13ce7f7c` |
| 67.2 | 67 | 67 | 0.11166666666666666 | 1 | `6df976f3e83640c694d46865b89dc9f6` |
| 68.6 | 68 | 68 | 0.11333333333333333 | 1 | `1891d509be0f4622af4f9bdb6f3f0802` |
| 70.4 | 70 | 70 | 0.11666666666666667 | 2 | `e536c019544e4c6983a0f6351948d4c7` |
| 72.0 | 72 | 72 | 0.12 | 2 | `6e2a5970e18a4af981159345b90c41fb` |
| 73.2 | 73 | 73 | 0.12166666666666667 | 1 | `793fe3730e6b41c38d158e9c38ae0547` |
| 74.2 | 74 | 74 | 0.12333333333333334 | 1 | `5091cc0363804405af099175f6114765` |
| 75.2 | 75 | 75 | 0.125 | 1 | `736665d704404726b9ebcd01562ba805` |
| 76.2 | 76 | 76 | 0.12666666666666668 | 1 | `b21c5f7a014c4bc69793de6484094cf4` |
| 77.2 | 77 | 77 | 0.12833333333333333 | 1 | `0ca7f751933c431290b7547f3b1f13a3` |
| 78.6 | 78 | 78 | 0.13 | 1 | `090b2ab243ff4a31ad8c2b5283d6d45f` |
| 80.2 | 80 | 80 | 0.13333333333333333 | 2 | `3bac0acfc8464177a3561a59eaae2e53` |
| 81.6 | 81 | 81 | 0.135 | 1 | `e329077c1c1e4b75922df35277a7552d` |
| 83.0 | 83 | 83 | 0.13833333333333334 | 2 | `3584b1de381e41dd91e02b921ca69065` |
| 84.0 | 84 | 84 | 0.14 | 1 | `a2262c2c01a54f72a8cb00da62438cef` |
| 85.0 | 85 | 85 | 0.14166666666666666 | 1 | `433334ef6fde46109632b40198fef950` |
| 86.0 | 86 | 86 | 0.14333333333333334 | 1 | `6c0b28ca9bff4fc7ae84f4e563ef1167` |
| 87.0 | 87 | 87 | 0.145 | 1 | `c41cf28d5aec4a8580ef10e50565f7e9` |
| 88.4 | 88 | 88 | 0.14666666666666667 | 1 | `b293c2a84df941989d7bdcccade9ee86` |
| 89.8 | 90 | 90 | 0.15 | 2 | `d2e047f76f9d4f9eb509807054308007` |
| 91.4 | 91 | 91 | 0.15166666666666667 | 1 | `fc2a13b68cd844f4933c5d7e3263ec2a` |
| 93.0 | 93 | 93 | 0.155 | 2 | `761ba75cb97a4458aba222bae191bdbc` |
| 94.0 | 94 | 94 | 0.15666666666666668 | 1 | `82885760744545e39d2cbd3be9fa52d1` |
| 95.0 | 95 | 95 | 0.15833333333333333 | 1 | `c7dd8a09c4784e169d0f229859d155d0` |
| 96.0 | 96 | 96 | 0.16 | 1 | `a19ee10bb47e4257b5166c6c28e75547` |
| 97.0 | 97 | 97 | 0.16166666666666665 | 1 | `c7d0c96fdf36482bbf2d1239b6e1eb2f` |
| 98.2 | 98 | 98 | 0.16333333333333333 | 1 | `5d44d9f628874e3486761eec1b7da87d` |
| 99.6 | 99 | 99 | 0.165 | 1 | `d2e80d5255294df7985c41f507c7a92d` |
| 101.0 | 101 | 101 | 0.16833333333333333 | 2 | `590c29909faf4f858e318f52c9f2bf5c` |
| 102.6 | 102 | 102 | 0.17 | 1 | `3def88abc1844a85aa8373bb37023ffb` |
| 103.8 | 103 | 103 | 0.17166666666666666 | 1 | `5de57960b68b4ab1a48da1796b27a320` |
| 104.8 | 104 | 104 | 0.17333333333333334 | 1 | `0bd7b0303546478ab144db5e09cc0f8f` |
| 105.8 | 105 | 105 | 0.175 | 1 | `bf4f14957e9f4d86a9a074eebc7f6469` |
| 106.8 | 105 | 105 | 0.175 | 0 | `5f6e7b1f33f044fbb0599d346927eb37` |
| 107.8 | 105 | 105 | 0.175 | 0 | `13a12d5d694446a09e5556c73e88e110` |
| 109.2 | 105 | 105 | 0.175 | 0 | `a6b4cff470d8417699f7c995bde8aa93` |
| 110.8 | 105 | 105 | 0.175 | 0 | `c6ade7defef04900bd41e84cf03a47f7` |
| 112.4 | 105 | 105 | 0.175 | 0 | `c62ba627b76c48fc86999b05a99d0fd4` |
| 113.6 | 105 | 105 | 0.175 | 0 | `77b0c5ce675e46ac867a7e34716b0cf7` |
| 114.6 | 105 | 105 | 0.175 | 0 | `7c886f42380e47dd9f83269389cf9548` |
| 115.6 | 105 | 105 | 0.175 | 0 | `5a7a6aa5aca04ee7bb7a40fc0b2141b9` |
| 116.6 | 105 | 105 | 0.175 | 0 | `88c245f255d247e2b9fc71810ea98d62` |
| 117.6 | 105 | 105 | 0.175 | 0 | `d26095c08ed648c680d3ac252d315520` |
| 119.0 | 105 | 105 | 0.175 | 0 | `6fb58e3140b6431498cb8aa633b92288` |
| 120.8 | 105 | 105 | 0.175 | 0 | `d5343795584642a2b98346090972d9bd` |
| 122.8 | 105 | 105 | 0.175 | 0 | `c7af549254234a1db7ae2dcc35d5c5d1` |
| 124.0 | 105 | 105 | 0.175 | 0 | `34d202c2daa945b483c560a23a14dc47` |
| 125.0 | 105 | 105 | 0.175 | 0 | `ed8c02c00b614a8c88612fcb9e253b4b` |
| 126.0 | 105 | 105 | 0.175 | 0 | `2ce50734fcfe43e48f6dbb76b6043a52` |
| 127.0 | 105 | 105 | 0.175 | 0 | `354c4095fe814e2ba619ad14087c4cc5` |
| 128.0 | 105 | 105 | 0.175 | 0 | `d8bf5b39927649a39260220f533f529b` |
| 129.0 | 105 | 105 | 0.175 | 0 | `70230305b0934fa7a4b861002d39b2db` |
| 130.0 | 105 | 105 | 0.175 | 0 | `8e3f117e59324ae1af03af36da8f1974` |
| 131.4 | 105 | 105 | 0.175 | 0 | `a29008929e6249c6a4f8c696ec7d5f36` |
| 133.2 | 105 | 105 | 0.175 | 0 | `5abdda6ff8324f8c9f9de760aea26089` |
| 135.0 | 105 | 105 | 0.175 | 0 | `53f7de6c8b664f3cb32c6b9e87d6a20e` |
| 136.6 | 105 | 105 | 0.175 | 0 | `2fdec7031b0741b0b428f576be0bd1b1` |
| 137.6 | 105 | 105 | 0.175 | 0 | `aa681811934e4db9952738fd61c4da69` |
| 138.6 | 105 | 105 | 0.175 | 0 | `0a0270e86fd54d66a9414ee5873b5cdd` |
| 139.6 | 105 | 105 | 0.175 | 0 | `21d386a2d45344ec874311f1e0cc8d55` |
| 140.6 | 105 | 105 | 0.175 | 0 | `34d41fc0782b4e8f9fa7d042d52f048d` |
| 141.8 | 105 | 105 | 0.175 | 0 | `6203463b365e486cb13d50e031fbbc25` |
| 143.4 | 105 | 105 | 0.175 | 0 | `30265c6e951e495181b88316a32de002` |
| 145.4 | 105 | 105 | 0.175 | 0 | `42239a848abb4da1af2ababd720e4ef6` |
| 147.2 | 105 | 105 | 0.175 | 0 | `6273b22f2c1346d8b0869e8d0f330f27` |
| 148.6 | 105 | 105 | 0.175 | 0 | `d3ba7c262b6f4ab99892ef164c197fbb` |
| 149.6 | 105 | 105 | 0.175 | 0 | `20c6ba96564c4976b6e9ec5c91b11848` |
| 150.6 | 105 | 105 | 0.175 | 0 | `13b653e5e2474a85a94a9a1f4dfa3c53` |
| 151.6 | 105 | 105 | 0.175 | 0 | `28a31fb717ca43f38cb822ea0c066e78` |
| 152.6 | 105 | 105 | 0.175 | 0 | `3995ff9eabde45eb83eaf8a788886ea7` |
| 153.8 | 105 | 105 | 0.175 | 0 | `ffa4b50d93c440109de75d884956f9e5` |
| 155.4 | 105 | 105 | 0.175 | 0 | `1d7a0bed66ec437fa3480e364c628566` |
| 156.8 | 105 | 105 | 0.175 | 0 | `39352768845b446b821745a79bcde515` |
| 157.8 | 105 | 105 | 0.175 | 0 | `a94cf88c673248d7ba05c96bbf81d1f6` |
| 158.8 | 105 | 105 | 0.175 | 0 | `8cb19f0b37a1473690efe7c88699b081` |
| 159.8 | 105 | 105 | 0.175 | 0 | `8f0305dd4ca14cbcb82b5a7147668a05` |
| 160.8 | 105 | 105 | 0.175 | 0 | `80eedaa50140494aa2eaebd162763e29` |
| 161.8 | 105 | 105 | 0.175 | 0 | `8928007536f04392aee0b17ff5dc903c` |
| 162.8 | 105 | 105 | 0.175 | 0 | `ebe2619c887946b68b2131fda638a789` |
| 164.8 | 105 | 105 | 0.175 | 0 | `8472efea32b3471e873946b8845e6e2f` |
| 166.0 | 105 | 105 | 0.175 | 0 | `59d78be33a804041a54b39d8cc5b23bb` |
| 167.0 | 105 | 105 | 0.175 | 0 | `d3401d6958604c1cbe55e2d73d832409` |
| 168.0 | 105 | 105 | 0.175 | 0 | `857f8d8865cf47f48f1bdd4a50254b86` |
| 169.0 | 105 | 105 | 0.175 | 0 | `c90eb665f00b4bd6a6377d27a5c657b3` |
| 170.0 | 105 | 105 | 0.175 | 0 | `fb95f96057444253b78c9eef3c9a6cd3` |
| 171.0 | 105 | 105 | 0.175 | 0 | `4a1fcf65717240a48651359b1359078b` |
| 172.2 | 105 | 105 | 0.175 | 0 | `7919361e1ae041e2a755599ffec4bd52` |
| 173.8 | 105 | 105 | 0.175 | 0 | `5bf6a8f865674238badacb343d633cb9` |
| 174.8 | 105 | 105 | 0.175 | 0 | `b50d1a6a9064460982c87d9940a67983` |
| 175.8 | 105 | 105 | 0.175 | 0 | `e43111e8ea864255b9673a199a67074d` |
| 176.8 | 105 | 105 | 0.175 | 0 | `e126ddb7b3d749f6b92e48320976e595` |
| 177.8 | 105 | 105 | 0.175 | 0 | `d7bfdf676ba64f80b9687c5a930a3666` |
| 178.8 | 105 | 105 | 0.175 | 0 | `9b6c4ec351a84678afa8546994bf59c8` |
| 180.4 | 105 | 105 | 0.175 | 0 | `76c6ac2b903248aabda6031858e5851b` |
| 182.0 | 105 | 105 | 0.175 | 0 | `291c030563624fa8b3241bf6f72eb752` |
| 183.4 | 105 | 105 | 0.175 | 0 | `41f529ae365a48058044966ed16cdb9a` |
| 184.4 | 105 | 105 | 0.175 | 0 | `6f598539385e4a64982ba5977e71f559` |
| 185.4 | 105 | 105 | 0.175 | 0 | `ae21cc99e2dc433cb4f6f6eb4f10538a` |
| 186.4 | 105 | 105 | 0.175 | 0 | `67b04884080947b29f29831bbe888628` |
| 187.4 | 105 | 105 | 0.175 | 0 | `e4fac9808dac415e8ceeaf545b1cac5b` |
| 188.8 | 105 | 105 | 0.175 | 0 | `9aa1131d6ac547c083904797f9c08eb8` |
| 190.4 | 105 | 105 | 0.175 | 0 | `d4f287c30b1a471b814cc64aa95db0c5` |
| 191.4 | 105 | 105 | 0.175 | 0 | `92900db509994299bf851525f8a4a5f5` |
| 192.4 | 105 | 105 | 0.175 | 0 | `2d414c3aad6941cd8b00fbce46904ff7` |
| 193.4 | 105 | 105 | 0.175 | 0 | `c8246b8ceae44c25a05cf5acc0d5571f` |
| 194.4 | 105 | 105 | 0.175 | 0 | `5ac90e44e47b41648a332a169ccc07f9` |
| 195.6 | 105 | 105 | 0.175 | 0 | `b9197bdc69144ddb8e57f9b03d00f9ea` |
| 197.4 | 105 | 105 | 0.175 | 0 | `6c3dcf49fad2413f9f76349aadc4d50a` |
| 199.0 | 105 | 105 | 0.175 | 0 | `46df3ca7f3544cd1a73e5f7095b8ceab` |
| 200.0 | 105 | 105 | 0.175 | 0 | `7a959470bbbf4fbdbbd4b242b1fac2a2` |
| 201.0 | 105 | 105 | 0.175 | 0 | `d0a72d3ecfab4b44ae2bf6ed0f47f6f1` |
| 202.0 | 105 | 105 | 0.175 | 0 | `2ed53d2686fe42629618d13275f4e5f9` |
| 203.0 | 105 | 105 | 0.175 | 0 | `b4b93b6b4e3e4395a988390affed1548` |
| 204.4 | 105 | 105 | 0.175 | 0 | `7b6fe4a8c56c48a9889d1d330859db5e` |
| 205.8 | 105 | 105 | 0.175 | 0 | `ac37d8be77c8455888a82f6d6c53de44` |
| 206.8 | 105 | 105 | 0.175 | 0 | `5f77b94bcc7a4348b5f093dd0078e58f` |
| 207.8 | 105 | 105 | 0.175 | 0 | `d426a0b849a14b7f9d6c2f905e51808e` |
| 208.8 | 105 | 105 | 0.175 | 0 | `be8e1dfd64ac45fab42d7ee5beb035b1` |
| 209.8 | 105 | 105 | 0.175 | 0 | `11e3c8e9370e498bb1f40fa00918f42f` |
| 210.8 | 105 | 105 | 0.175 | 0 | `1b2c3b8bcf6841428301a07165773d91` |
| 212.6 | 105 | 105 | 0.175 | 0 | `d267b7dea6184f339c2c0871d7da8ad3` |
| 214.4 | 105 | 105 | 0.175 | 0 | `0fff90e593c44191969038c3d9bcfa17` |
| 216.4 | 105 | 105 | 0.175 | 0 | `d9a6197672af47fc990bc63f4b85d2ac` |
| 218.4 | 105 | 105 | 0.175 | 0 | `84b3bc18d09049e7b2372c7e187cdd2e` |
| 219.8 | 105 | 105 | 0.175 | 0 | `cfbad3fb8d7b43c4b7dbf1e91a198cbc` |
| 221.4 | 105 | 105 | 0.175 | 0 | `66fd12211d284785abd1bcccc283ded5` |
| 222.8 | 105 | 105 | 0.175 | 0 | `bc42d7ecd58c434382cbfdaaefba110d` |
| 223.8 | 105 | 105 | 0.175 | 0 | `8f1c634a34ff483f888be9f79c20863a` |
| 224.8 | 105 | 105 | 0.175 | 0 | `05a5cce2c62d4fc590d7198e55525c42` |
| 225.8 | 105 | 105 | 0.175 | 0 | `fbdd3427039645d8aef4efc02d4f7162` |
| 226.8 | 105 | 105 | 0.175 | 0 | `a73b638ecd9b4a2586b8c3aa3caeb668` |
| 227.8 | 105 | 105 | 0.175 | 0 | `4ca0f6af86124aad838f5345fdccff7a` |
| 229.4 | 105 | 105 | 0.175 | 0 | `7b10a6ae89ac4c05b7bc7a3076c0af04` |
| 231.2 | 105 | 105 | 0.175 | 0 | `306b94cce81b48fc9c3035ad818b940c` |
| 232.8 | 105 | 105 | 0.175 | 0 | `a5fe4771604e46c2a895ab8fb953f023` |
| 234.6 | 105 | 105 | 0.175 | 0 | `7ce82be4cf304ff4974ab5699eeeb76b` |
| 236.2 | 105 | 105 | 0.175 | 0 | `d09b84c72a3249f5a244b6a747ef605b` |
| 237.2 | 105 | 105 | 0.175 | 0 | `68393a78890542a3bd63355a85287311` |
| 238.2 | 105 | 105 | 0.175 | 0 | `f2277aa068eb420faf15b47ae538e1ac` |
| 239.2 | 105 | 105 | 0.175 | 0 | `2e3bf0658adc463c9358a7f3a6296af2` |
| 240.2 | 105 | 105 | 0.175 | 0 | `f81ced8540ac41bba8aadf720afc2d71` |
| 241.2 | 105 | 105 | 0.175 | 0 | `b2f49fc7e251421d86d53f05f8bc241f` |
| 242.8 | 105 | 105 | 0.175 | 0 | `658decea0fb041c9a8235f1f4c364472` |
| 244.8 | 105 | 105 | 0.175 | 0 | `5cd936f0c6c342b7ab120d1bbe0b3e63` |
| 246.2 | 105 | 105 | 0.175 | 0 | `d910815aa393400a860def7267048c2d` |
| 247.8 | 105 | 105 | 0.175 | 0 | `b34be5662f3a4837b3f9292cd6dc6b5f` |
| 248.8 | 105 | 105 | 0.175 | 0 | `b9d4486b5786424580dc1d2d488ee062` |
| 249.8 | 105 | 105 | 0.175 | 0 | `3fc348ea35c4424c9f1facef53070c6b` |
| 250.8 | 105 | 105 | 0.175 | 0 | `1675b4f590bd400dac6021e414a8e286` |
| 251.8 | 105 | 105 | 0.175 | 0 | `2fc042076b064e308d1d15f4d180ab7e` |
| 252.8 | 105 | 105 | 0.175 | 0 | `ce6758a734274742acdadcf90e2ebebe` |
| 254.2 | 105 | 105 | 0.175 | 0 | `366b6547444541469c7fe92c3248f242` |
| 256.2 | 105 | 105 | 0.175 | 0 | `ddede9f513254beb95240073b450c3cb` |
| 257.4 | 105 | 105 | 0.175 | 0 | `6cab739b0d1e4111806f0d854457f1aa` |
| 258.4 | 105 | 105 | 0.175 | 0 | `fb78d6591b0e46169f8961a8e8f3c680` |
| 259.4 | 105 | 105 | 0.175 | 0 | `f7193c791d574220abae46b9f67b2d05` |
| 260.4 | 105 | 105 | 0.175 | 0 | `3216b37f84614f97a4a5f809a97524e5` |
| 261.4 | 105 | 105 | 0.175 | 0 | `c61a52349ee447b9aa9c1f19e79ee52f` |
| 262.4 | 105 | 105 | 0.175 | 0 | `3abedbe8913d41a2a54d616fe5c7ba91` |
| 263.8 | 105 | 105 | 0.175 | 0 | `eac87c5d9fad4718b89b7bb5fb731dfd` |
| 265.4 | 105 | 105 | 0.175 | 0 | `74efdae9587e48e495e9f8890a2afee8` |
| 266.8 | 105 | 105 | 0.175 | 0 | `551db4e4dc5b4ec0a7ad7f36bd7ba54e` |
| 267.8 | 105 | 105 | 0.175 | 0 | `fc0b8d4597434896a82e02c69fc2ecc4` |
| 268.8 | 105 | 105 | 0.175 | 0 | `2187a40044984ac08eb703636f849e30` |
| 269.8 | 105 | 105 | 0.175 | 0 | `3ec52e1bb07a449287f4fdc18eecbe88` |
| 270.8 | 105 | 105 | 0.175 | 0 | `2c82e4974df54cf0b37eac55d3e7e5fa` |
| 271.8 | 105 | 105 | 0.175 | 0 | `27275b0a90a14954b73af2f89a9917e0` |
| 273.4 | 105 | 105 | 0.175 | 0 | `10ceb38795d949aaa9a124825e624c22` |
| 275.2 | 105 | 105 | 0.175 | 0 | `244e3e32758142b7bb52ac6cbf8ae96b` |
| 276.8 | 105 | 105 | 0.175 | 0 | `655ac2accdb04eab8dc03e63810a0ca9` |
| 278.2 | 105 | 105 | 0.175 | 0 | `273888b978dc4b6ea522261e10e5a161` |
| 280.2 | 105 | 105 | 0.175 | 0 | `f6670545592a4ec5b304463670af8c36` |
| 281.2 | 105 | 105 | 0.175 | 0 | `f1c65308fa21448d97557c9521122804` |
| 282.2 | 105 | 105 | 0.175 | 0 | `1b95573c837e483ab710e254f11f20a8` |
| 283.2 | 105 | 105 | 0.175 | 0 | `aa9c0d88803147b39b2cd266cf973767` |
| 284.2 | 105 | 105 | 0.175 | 0 | `37a1078132b9451383dbb1e98f5ce04f` |
| 285.2 | 105 | 105 | 0.175 | 0 | `ddc09d38fe5f4d2897effa1b55fcb1f8` |
| 286.4 | 105 | 105 | 0.175 | 0 | `d947b0216d2d45db85db5ea3004e221d` |
| 288.0 | 105 | 105 | 0.175 | 0 | `9d721e4836084dbfb01f7fcd85801055` |
| 289.0 | 105 | 105 | 0.175 | 0 | `1f018241733a48b89511f502770eb064` |
| 290.0 | 105 | 105 | 0.175 | 0 | `d52edfc0f1cc48af877cfd2609ab0f28` |
| 291.0 | 105 | 105 | 0.175 | 0 | `882b4fb3f5134fc3b58aba70e7068bbe` |
| 292.0 | 105 | 105 | 0.175 | 0 | `987beea4c2974ea6bdbe93433a869370` |
| 293.0 | 105 | 105 | 0.175 | 0 | `78ae1f15eeff423895249c09e30e4299` |
| 294.0 | 105 | 105 | 0.175 | 0 | `8b9748c8cab443c6b7853a84951e0342` |
| 295.4 | 105 | 105 | 0.175 | 0 | `3c3a956333d5464f824145a3ea68653b` |
| 297.2 | 105 | 105 | 0.175 | 0 | `00dd0c4e9cca451daccc72a76b21dbad` |
| 298.2 | 105 | 105 | 0.175 | 0 | `1f0516f13d4a4e4584ebb3c7de77f2f6` |
| 299.2 | 105 | 105 | 0.175 | 0 | `7ca4f750c7274e599645241393daabac` |
| 300.0 | 105 | 105 | 0.175 | 0 | `c78994a3ae6845bca7bd8de106edab13` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=775
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1346 | 0.04082098359799163 / 0.12332380202133209 | 0 / 867 | 867 / 0 | 867 / 0 | 216 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 867 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/867 | 0.0% | no attributable action-effect or objective-progress evidence (867) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 135 | 0 / 0 | 437 | 14 | 28.0 | 0 |
| 30.0–60.0 | 133 | 0 / 0 | 634 | 34 | -23.0 | 0 |
| 60.0–90.0 | 129 | 0 / 0 | 1018 | 29 | 39.0 | 0 |
| 90.0–120.0 | 132 | 0 / 0 | 87 | 21 | -43.0 | 0 |
| 120.0–150.0 | 134 | 0 / 0 | 54 | 21 | 4.0 | 0 |
| 150.0–180.0 | 130 | 0 / 0 | 100 | 21 | -11.0 | 0 |
| 180.0–210.0 | 136 | 0 / 0 | 230 | 20 | -28.0 | 0 |
| 210.0–240.0 | 138 | 0 / 0 | 56 | 32 | 5.0 | 0 |
| 240.0–270.0 | 140 | 0 / 0 | 50 | 7 | -12.0 | 0 |
| 270.0–300.0 | 139 | 0 / 0 | 68 | 18 | 0.0 | 0 |
| 300.0–300.34370462200604 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5521a6afa9244ff8aa9df0df32b4bab0` |
| 1.4 | 2 | 2 | 0.002560819462227913 | 2 | `905558a091f74ed4af08837d2ecd0bb6` |
| 2.4 | 8 | 8 | 0.010243277848911651 | 6 | `0ee27835a5dd49bfabf8affaaf8e57b1` |
| 3.4 | 14 | 14 | 0.01792573623559539 | 6 | `8b04eaec15ae46fb885254217b508f83` |
| 4.4 | 16 | 16 | 0.020486555697823303 | 2 | `07e4d25c7c974beab847993fe5c1ddc6` |
| 5.4 | 1 | 16 | 0.020486555697823303 | -15 | `06f12ed123ae42de90700c0c2b32bc5c` |
| 6.4 | 7 | 16 | 0.020486555697823303 | 6 | `9598849700ef47d0a7e386bb3dbbf21e` |
| 7.4 | 8 | 16 | 0.020486555697823303 | 1 | `dda70ae1242446bebc56288f194cb9a1` |
| 8.4 | 8 | 16 | 0.020486555697823303 | 0 | `24a46a0da880498c83199d7bd430b8b1` |
| 9.4 | 8 | 16 | 0.020486555697823303 | 0 | `3ca8bd1cf141492b8589a59282927ae9` |
| 10.4 | 5 | 16 | 0.020486555697823303 | -3 | `b29353c02e3541dc864bd2b395e6bf90` |
| 11.6 | 13 | 16 | 0.020486555697823303 | 8 | `3d10e38901ac423f87cdb2b769348101` |
| 12.6 | 19 | 19 | 0.024327784891165175 | 6 | `0a6d551872dc48aa85b22711504416f0` |
| 13.6 | 25 | 25 | 0.03201024327784891 | 6 | `8fa6097f94604cdaa72fa7346c82b378` |
| 14.6 | 27 | 27 | 0.034571062740076826 | 2 | `bd26a971536042d7abdf45918bd50d18` |
| 15.6 | 29 | 29 | 0.03713188220230474 | 2 | `bbf38c3a380c413a81317b4146a03a5e` |
| 16.6 | 35 | 35 | 0.04481434058898848 | 6 | `47d99654029f4c04b6d250319586a485` |
| 17.6 | 36 | 36 | 0.046094750320102434 | 1 | `54c9a78c82f745c2b9bfd3078067d899` |
| 18.6 | 5 | 36 | 0.046094750320102434 | -31 | `63d958dc95944409b382b2ac3455d707` |
| 19.6 | 11 | 36 | 0.046094750320102434 | 6 | `963e46ab40ec4be09d885abc9943573f` |
| 20.6 | 19 | 36 | 0.046094750320102434 | 8 | `2c0280a2d25b49eaa2884665b1238c33` |
| 21.8 | 25 | 36 | 0.046094750320102434 | 6 | `655a073204f64aaf8c34921115e245e4` |
| 22.8 | 28 | 36 | 0.046094750320102434 | 3 | `b8531d90011a41ca9d85303a0a573316` |
| 23.8 | 28 | 36 | 0.046094750320102434 | 0 | `604e744721644154931b5c84a3fb0790` |
| 24.8 | 3 | 36 | 0.046094750320102434 | -25 | `9247e1ad7be34e439ec03271a4bc59ec` |
| 25.8 | 9 | 36 | 0.046094750320102434 | 6 | `4246997563d34770a134a068c9deafac` |
| 26.8 | 15 | 36 | 0.046094750320102434 | 6 | `d888df11639042d0842bab3d9c1b0f09` |
| 27.8 | 21 | 36 | 0.046094750320102434 | 6 | `0c449578b9aa45139b544fa6b78c333a` |
| 28.8 | 28 | 36 | 0.046094750320102434 | 7 | `e3a1785786f44d6c963d6ba65373800c` |
| 30.4 | 38 | 38 | 0.04865556978233035 | 10 | `ed854f34226d41239e4b0cf93b455dcb` |
| 32.2 | 45 | 45 | 0.05761843790012804 | 7 | `a298d6f2bdd345ca9495772cf799a1f8` |
| 33.2 | 45 | 45 | 0.05761843790012804 | 0 | `24ddc1ff9362426bba14bfc1208646e6` |
| 34.2 | 4 | 45 | 0.05761843790012804 | -41 | `c947478b5e9343ca9d0c8126eccaf47b` |
| 35.2 | 8 | 45 | 0.05761843790012804 | 4 | `d99e5ed54428461f832a131f51f96170` |
| 36.2 | 8 | 45 | 0.05761843790012804 | 0 | `79fad3e796cf401c933a285498883a04` |
| 37.2 | 8 | 45 | 0.05761843790012804 | 0 | `955a40eed50d421ba27192324d733c5b` |
| 38.2 | 3 | 45 | 0.05761843790012804 | -5 | `734d74d0b66a404185ce451bbf9d287b` |
| 39.2 | 9 | 45 | 0.05761843790012804 | 6 | `36b55f2d259141188b2a71f068665935` |
| 40.4 | 16 | 45 | 0.05761843790012804 | 7 | `76434f4478e246c0bae69fb0dc56c48e` |
| 41.4 | 22 | 45 | 0.05761843790012804 | 6 | `159a999267504d75bf5268576ce15220` |
| 42.4 | 28 | 45 | 0.05761843790012804 | 6 | `4c78baf143f242e1890297e775fbbeb9` |
| 43.4 | 28 | 45 | 0.05761843790012804 | 0 | `bdd2e0b4e4064a0bbd1ebf214a325ec9` |
| 44.4 | 28 | 45 | 0.05761843790012804 | 0 | `9ac3ec186c7d4a9fa4273afe4a9534bb` |
| 45.4 | 2 | 45 | 0.05761843790012804 | -26 | `e2fee270ff5b4717bec309b3401e400d` |
| 46.4 | 8 | 45 | 0.05761843790012804 | 6 | `fbcd4226991b46bc9fe9e66546c1a690` |
| 47.6 | 15 | 45 | 0.05761843790012804 | 7 | `69feb16054304f14be09992947e339d3` |
| 48.6 | 21 | 45 | 0.05761843790012804 | 6 | `55903bba5673413ea53f0ae53ccf9be8` |
| 49.6 | 27 | 45 | 0.05761843790012804 | 6 | `c19824c3ea4b445180fef064ead6611e` |
| 50.8 | 34 | 45 | 0.05761843790012804 | 7 | `29f5d075fbdb453c961d7e78bf0b25ec` |
| 52.0 | 41 | 45 | 0.05761843790012804 | 7 | `2bc4e7fd3b954e7fad4e9d248c4f4253` |
| 53.0 | 45 | 45 | 0.05761843790012804 | 4 | `39f3ce79f4da42748b4d7e060470fdfe` |
| 54.0 | 45 | 45 | 0.05761843790012804 | 0 | `f0de73fc87f94507b6861abad8d47c37` |
| 55.0 | 5 | 45 | 0.05761843790012804 | -40 | `d236b2a78f7340edaf63f7326754c36d` |
| 56.0 | 11 | 45 | 0.05761843790012804 | 6 | `6d6973e7a31f4333bcee91e465d5e9c7` |
| 57.0 | 16 | 45 | 0.05761843790012804 | 5 | `8e94a38c8a0849d3a52d6e65cd2283ac` |
| 58.4 | 16 | 45 | 0.05761843790012804 | 0 | `9776390f1d3241d3a97f456e3eac8aa8` |
| 59.4 | 5 | 45 | 0.05761843790012804 | -11 | `a9c4bc677884475a8372984c16ae9734` |
| 60.4 | 11 | 45 | 0.05761843790012804 | 6 | `99e7a711892c4c8483b578dc7de45dd7` |
| 61.8 | 20 | 45 | 0.05761843790012804 | 9 | `125edcce14bf460fb7f1aae8d8433688` |
| 62.8 | 24 | 45 | 0.05761843790012804 | 4 | `d7410cc3026d4f7ba51b5e0bf65db812` |
| 63.8 | 24 | 45 | 0.05761843790012804 | 0 | `7ef9430cf9ef465ba0dc91b3d0b80f19` |
| 64.8 | 3 | 45 | 0.05761843790012804 | -21 | `54e1371203ab4762ba077e1f1c037ff8` |
| 65.8 | 9 | 45 | 0.05761843790012804 | 6 | `15de8d51c048455fb2b9205734a1fc56` |
| 66.8 | 15 | 45 | 0.05761843790012804 | 6 | `e4d098a802264a8dbf276bc1665fbbbb` |
| 67.8 | 21 | 45 | 0.05761843790012804 | 6 | `5776210a2fe64a6eae278bd2e9acea70` |
| 68.8 | 27 | 45 | 0.05761843790012804 | 6 | `b98675abf83945e28cd4ebfa6dfef831` |
| 70.0 | 34 | 45 | 0.05761843790012804 | 7 | `e21c25a6276f46ee95900274a169f74d` |
| 71.0 | 40 | 45 | 0.05761843790012804 | 6 | `9e5e65e9b97f446a9465cbd2d53d029b` |
| 72.0 | 46 | 46 | 0.058898847631242 | 6 | `fb942c4a32854c5b8f4eb956ebce92eb` |
| 73.0 | 47 | 47 | 0.06017925736235595 | 1 | `bb949e99af8e443f95b472552ce5d2b4` |
| 74.0 | 3 | 47 | 0.06017925736235595 | -44 | `bce25721401741bb96b6501e1724fadc` |
| 75.0 | 9 | 47 | 0.06017925736235595 | 6 | `e669bafeb7584aa888eb8f340874b9a0` |
| 76.0 | 15 | 47 | 0.06017925736235595 | 6 | `abb9790e62834906a3945a6f0b83397d` |
| 77.0 | 21 | 47 | 0.06017925736235595 | 6 | `b71dd3e21d8b4cf7a8f549772d094d8c` |
| 78.4 | 29 | 47 | 0.06017925736235595 | 8 | `780dc225b750479b8d1b2c00995f0cd9` |
| 79.6 | 37 | 47 | 0.06017925736235595 | 8 | `1f07d54fed7f47ee9791964fc24bea01` |
| 80.6 | 43 | 47 | 0.06017925736235595 | 6 | `4ca298da9adb4c039aa0414b6f0c6551` |
| 81.6 | 47 | 47 | 0.06017925736235595 | 4 | `6817321c8a584130a4d9081c0e629bc2` |
| 82.8 | 1 | 47 | 0.06017925736235595 | -46 | `c68a0fa19ac54fedbac2c8634d5b9ed0` |
| 83.8 | 7 | 47 | 0.06017925736235595 | 6 | `bcba69a3b4104f84ad23b9b79df62bbd` |
| 84.8 | 13 | 47 | 0.06017925736235595 | 6 | `5096445bf0624572a06003c51234dbde` |
| 85.8 | 19 | 47 | 0.06017925736235595 | 6 | `666a348bc7934b0ca0814dcab0697abb` |
| 86.8 | 25 | 47 | 0.06017925736235595 | 6 | `89ebed8e4b5541d48d0d0d6f19aa8364` |
| 87.8 | 31 | 47 | 0.06017925736235595 | 6 | `95f793d61c0344829a39cab81e6326a5` |
| 88.8 | 37 | 47 | 0.06017925736235595 | 6 | `bcac7a4074c745ce8e95e7886c6f6158` |
| 89.8 | 44 | 47 | 0.06017925736235595 | 7 | `dac85b23d889497198bbf826ce9fce9f` |
| 91.0 | 44 | 47 | 0.06017925736235595 | 0 | `34fc62d283f342bd869701deadf0e60f` |
| 92.0 | 2 | 47 | 0.06017925736235595 | -42 | `0e8a9b39f3924b8681706f5dc1df4ba9` |
| 93.0 | 8 | 47 | 0.06017925736235595 | 6 | `cf87be207cf54721b91d20891557b642` |
| 94.0 | 14 | 47 | 0.06017925736235595 | 6 | `537d485dcadb4f14b1f66763de9925f4` |
| 95.0 | 20 | 47 | 0.06017925736235595 | 6 | `197dbcbb85344e91b95eedb1f1b8f048` |
| 96.0 | 24 | 47 | 0.06017925736235595 | 4 | `5964597e75ec4320bc19537aecfa69ff` |
| 97.0 | 24 | 47 | 0.06017925736235595 | 0 | `3e3416ee1f0f47c2bb145ab49aa58cbc` |
| 98.0 | 3 | 47 | 0.06017925736235595 | -21 | `77ecc42cb8664226b3712f6933958c83` |
| 99.0 | 9 | 47 | 0.06017925736235595 | 6 | `450be86a184048e6b6bef6cdce96e9c2` |
| 100.0 | 15 | 47 | 0.06017925736235595 | 6 | `a20f694b199a44dd970b48ab3db8813f` |
| 101.2 | 22 | 47 | 0.06017925736235595 | 7 | `925ec9a9d23641098e216bde2a59baa0` |
| 102.2 | 29 | 47 | 0.06017925736235595 | 7 | `5d4195b5a83e482e925126eb24a70309` |
| 103.4 | 35 | 47 | 0.06017925736235595 | 6 | `100d7524958b428f9668b7d2dd52de81` |
| 104.4 | 39 | 47 | 0.06017925736235595 | 4 | `6a504a954ddf4e9b9c90c43af93f0650` |
| 105.4 | 39 | 47 | 0.06017925736235595 | 0 | `497db230f8234c5cac5eaf6ca70e6325` |
| 106.4 | 39 | 47 | 0.06017925736235595 | 0 | `202f35798c7a4aa98fcb3b04eab4fe1a` |
| 107.4 | 5 | 47 | 0.06017925736235595 | -34 | `8f01c0894aea43afa91c74b0a576eff4` |
| 108.4 | 11 | 47 | 0.06017925736235595 | 6 | `cb3494aeedc8446a90e08a06f4f12d33` |
| 109.4 | 17 | 47 | 0.06017925736235595 | 6 | `49173fefaece496ca95b2c6d77e502ba` |
| 110.4 | 23 | 47 | 0.06017925736235595 | 6 | `8241508a640244e58c6d50f8580e7cb2` |
| 111.6 | 31 | 47 | 0.06017925736235595 | 8 | `06e612510faa47aabe14fb463e055d31` |
| 112.8 | 38 | 47 | 0.06017925736235595 | 7 | `20504e5438f34b1999fad2581f6a051e` |
| 113.8 | 44 | 47 | 0.06017925736235595 | 6 | `33246e5c495b41b0885da3e5d5c45351` |
| 114.8 | 45 | 47 | 0.06017925736235595 | 1 | `f23d00539c1f4d209c31c64469d0274f` |
| 115.8 | 1 | 47 | 0.06017925736235595 | -44 | `5c4f8dd1206c4e7ea2b8d30ee53401e2` |
| 116.8 | 7 | 47 | 0.06017925736235595 | 6 | `fe30a2534f2145269257dc1fc634b954` |
| 117.8 | 9 | 47 | 0.06017925736235595 | 2 | `52d8a112e44c43f89a206af88701b262` |
| 118.8 | 9 | 47 | 0.06017925736235595 | 0 | `1e05a27c0593496a8b0eec1db546a50b` |
| 120.0 | 1 | 47 | 0.06017925736235595 | -8 | `3becf4d6f503415da436b225afc92118` |
| 121.0 | 7 | 47 | 0.06017925736235595 | 6 | `0de674ee55864867b03f1ffe6f02b6f5` |
| 122.0 | 13 | 47 | 0.06017925736235595 | 6 | `190d271688be44e98cdfb775b07bd16f` |
| 123.0 | 19 | 47 | 0.06017925736235595 | 6 | `1b044c198bc0471f8c2f0bc7e3961438` |
| 124.0 | 25 | 47 | 0.06017925736235595 | 6 | `53539295fcfe438abd50982796de757e` |
| 125.0 | 31 | 47 | 0.06017925736235595 | 6 | `4707583ca98d4161bf93cb3eb516cf3b` |
| 126.0 | 31 | 47 | 0.06017925736235595 | 0 | `4ea549c3604140f8ad918b2fbc6633c7` |
| 127.0 | 3 | 47 | 0.06017925736235595 | -28 | `2223316782674ab49ca124c8bf17c304` |
| 128.0 | 9 | 47 | 0.06017925736235595 | 6 | `228d195fc62c461fbd61ab9d8f3daa41` |
| 129.2 | 16 | 47 | 0.06017925736235595 | 7 | `f0c44cc16f014dc986282529fe515ea5` |
| 130.2 | 22 | 47 | 0.06017925736235595 | 6 | `0564a122ffb04eafb11025f94c450f9b` |
| 131.2 | 28 | 47 | 0.06017925736235595 | 6 | `748f60a876f6447f9cfc9ac808a51096` |
| 132.2 | 34 | 47 | 0.06017925736235595 | 6 | `aca98766cc7f45708764b62f87451f05` |
| 133.4 | 41 | 47 | 0.06017925736235595 | 7 | `aadfd33dc9394e3aa6d28442100cdd49` |
| 134.4 | 47 | 47 | 0.06017925736235595 | 6 | `415018e059c7442ca3e076e14445a082` |
| 135.4 | 47 | 47 | 0.06017925736235595 | 0 | `8c536bb6682c43f8b96b0cec9b2d0ee4` |
| 136.4 | 5 | 47 | 0.06017925736235595 | -42 | `d21e3efb365945b39148b642031b6960` |
| 137.4 | 9 | 47 | 0.06017925736235595 | 4 | `e704bfacc255433fb61c1c488471d8b1` |
| 138.4 | 9 | 47 | 0.06017925736235595 | 0 | `df468567550f47afbf3e258788864556` |
| 139.6 | 9 | 47 | 0.06017925736235595 | 0 | `7a10ea41963d470dacb31b746f3aac3b` |
| 140.6 | 5 | 47 | 0.06017925736235595 | -4 | `359f400c60704229a8e442c54bcdb5bf` |
| 141.8 | 13 | 47 | 0.06017925736235595 | 8 | `3ed862fe041d450fa6a4a74336fd8974` |
| 142.8 | 19 | 47 | 0.06017925736235595 | 6 | `0054667ad5574aa7b60dbdf7284f0f92` |
| 143.8 | 25 | 47 | 0.06017925736235595 | 6 | `2b46a93d8ff740448e021d3407e98905` |
| 144.8 | 31 | 47 | 0.06017925736235595 | 6 | `47fab0f904904ad48264de56b60f63d3` |
| 145.8 | 33 | 47 | 0.06017925736235595 | 2 | `b7c604e0584e406fa41779e5c5df5431` |
| 146.8 | 33 | 47 | 0.06017925736235595 | 0 | `0788581a958d44d8b679f19df855fc8f` |
| 147.8 | 33 | 47 | 0.06017925736235595 | 0 | `5aceeaf4ca484e3c911808ac9efef3e9` |
| 148.8 | 5 | 47 | 0.06017925736235595 | -28 | `7422aa73d23d4caa94bbd2698b392a50` |
| 149.8 | 13 | 47 | 0.06017925736235595 | 8 | `651210015eed419fbe7bfd38f614cd6a` |
| 151.0 | 19 | 47 | 0.06017925736235595 | 6 | `682adad334aa4b83b90f68b12e1bfaa4` |
| 152.0 | 25 | 47 | 0.06017925736235595 | 6 | `b1412e1e355c40f3b4c51acdc03a231a` |
| 153.0 | 31 | 47 | 0.06017925736235595 | 6 | `d85004685468409d9af529a6475aaf66` |
| 154.2 | 38 | 47 | 0.06017925736235595 | 7 | `70ff4a6af2134975bc5a326a0ebfddd8` |
| 155.2 | 44 | 47 | 0.06017925736235595 | 6 | `c81bffe34b1b4110a8caf7fde954d54a` |
| 156.2 | 45 | 47 | 0.06017925736235595 | 1 | `6d85d6e419264c54b3e11baee838a0b9` |
| 157.2 | 2 | 47 | 0.06017925736235595 | -43 | `a39ee7c50097498a88174667b4611266` |
| 158.2 | 8 | 47 | 0.06017925736235595 | 6 | `44538e84771d45579fd7744ff831775f` |
| 159.4 | 8 | 47 | 0.06017925736235595 | 0 | `f89d0605001f47c89790d56a1a7dacae` |
| 160.4 | 8 | 47 | 0.06017925736235595 | 0 | `ab87f67641a846f28d0e7758935ea42f` |
| 161.4 | 8 | 47 | 0.06017925736235595 | 0 | `1b307554749d4693a4ef55bbb45b6473` |
| 162.6 | 8 | 47 | 0.06017925736235595 | 0 | `ddab87fc148441008f8630b5dac427fb` |
| 163.6 | 4 | 47 | 0.06017925736235595 | -4 | `07d3c9a10e284a9d8e384ee8dd3e9b86` |
| 164.6 | 9 | 47 | 0.06017925736235595 | 5 | `72347eaae7bb44db9c3b4dfa452c4e5e` |
| 165.6 | 9 | 47 | 0.06017925736235595 | 0 | `a5abb24be7364827bc01ee3933f823ed` |
| 166.6 | 9 | 47 | 0.06017925736235595 | 0 | `72b5a37e45ee4eed837499b77521cc6b` |
| 167.6 | 3 | 47 | 0.06017925736235595 | -6 | `0d59375b34d845c5ba69e54cfd8ce2e8` |
| 168.6 | 9 | 47 | 0.06017925736235595 | 6 | `ff9c0154e9ff4ef6b99255a0b25ecce0` |
| 169.8 | 9 | 47 | 0.06017925736235595 | 0 | `ca48cd1a902245dc9f0a3bcdb4fb99b5` |
| 170.8 | 9 | 47 | 0.06017925736235595 | 0 | `c0111dca48fb475fb07fce4690d8e1d6` |
| 171.8 | 3 | 47 | 0.06017925736235595 | -6 | `01c2e413ab3641699014283f60fbda86` |
| 172.8 | 9 | 47 | 0.06017925736235595 | 6 | `b0e3f82c2ccb48cca5dcbc4867b3884d` |
| 174.0 | 16 | 47 | 0.06017925736235595 | 7 | `fe2de8c8851042fa84684c69f78c541e` |
| 175.0 | 22 | 47 | 0.06017925736235595 | 6 | `2890afd589bd4af68e0773dd49d18079` |
| 176.0 | 28 | 47 | 0.06017925736235595 | 6 | `4a7e64f80fe84685b51b14e14bca7463` |
| 177.0 | 34 | 47 | 0.06017925736235595 | 6 | `0f16c7519a61444ea68b4f170592ce2c` |
| 178.0 | 40 | 47 | 0.06017925736235595 | 6 | `f8dfd9084edb4f8097ee72f9332c51a6` |
| 179.0 | 45 | 47 | 0.06017925736235595 | 5 | `21e05890e5294d10aaccc12bd17c3f7c` |
| 180.0 | 2 | 47 | 0.06017925736235595 | -43 | `0b9ed96420dd43bbae0662186bd68033` |
| 181.0 | 8 | 47 | 0.06017925736235595 | 6 | `e6beeab89999415180e0621499adc2cb` |
| 182.0 | 15 | 47 | 0.06017925736235595 | 7 | `b4f3379aa007427fb22427a583710f1c` |
| 183.4 | 22 | 47 | 0.06017925736235595 | 7 | `741eae272f234318a88ae5fce484c707` |
| 184.4 | 28 | 47 | 0.06017925736235595 | 6 | `70c5859e13f04f0794fea29e5ea40111` |
| 185.4 | 34 | 47 | 0.06017925736235595 | 6 | `38c7bb3d41e74858a0bd5c4f94b5e860` |
| 186.4 | 36 | 47 | 0.06017925736235595 | 2 | `3bb470863e1340dbafbb8c74d714e24a` |
| 187.4 | 36 | 47 | 0.06017925736235595 | 0 | `9220df538ef548a0875d2e239fe964e2` |
| 188.4 | 2 | 47 | 0.06017925736235595 | -34 | `fdd123565c2b43d3a36059f9f5ed784a` |
| 189.6 | 9 | 47 | 0.06017925736235595 | 7 | `3ea1095ff38c473699f8f671d7fa4d6f` |
| 190.6 | 15 | 47 | 0.06017925736235595 | 6 | `2548a9e2b73b4b70a3f607fc00cf9cbf` |
| 191.6 | 21 | 47 | 0.06017925736235595 | 6 | `4f94510145af49c18697157e19e8f870` |
| 192.6 | 28 | 47 | 0.06017925736235595 | 7 | `5e9b04457b694bceb9b693c0916ddf5b` |
| 193.8 | 34 | 47 | 0.06017925736235595 | 6 | `7b4c35a235ba41c2a3e1fef40a6af94e` |
| 194.8 | 40 | 47 | 0.06017925736235595 | 6 | `e17ab216a42a42e5b6920d431d863d51` |
| 195.8 | 46 | 47 | 0.06017925736235595 | 6 | `b9dcd66721ed4951b975e57c83efcac6` |
| 196.8 | 46 | 47 | 0.06017925736235595 | 0 | `87a31d17f4364083a2e0a40fa39c82c1` |
| 197.8 | 4 | 47 | 0.06017925736235595 | -42 | `48f4659838ac436e92be7003d31e3bb0` |
| 198.8 | 9 | 47 | 0.06017925736235595 | 5 | `8ad5c516681448edb9ca776e8c375b21` |
| 199.8 | 9 | 47 | 0.06017925736235595 | 0 | `d3aefb02ba964ff594b9ece66f4132c5` |
| 200.8 | 9 | 47 | 0.06017925736235595 | 0 | `ceff9fd9369d4743b12fdfa65152fb60` |
| 201.8 | 3 | 47 | 0.06017925736235595 | -6 | `100225fb574b4b469217cb5b343639ce` |
| 203.0 | 10 | 47 | 0.06017925736235595 | 7 | `9cfba598d6b94495b668d6169ff52131` |
| 204.0 | 16 | 47 | 0.06017925736235595 | 6 | `7c62d6c5468f420c8bc2d750f7c30414` |
| 205.0 | 20 | 47 | 0.06017925736235595 | 4 | `1c82b9c6a2024462bc34d7dd0effab8b` |
| 206.0 | 20 | 47 | 0.06017925736235595 | 0 | `17b8f4a8fcdf4994a392c13e0cac31ef` |
| 207.0 | 4 | 47 | 0.06017925736235595 | -16 | `42ddf66e93d84ab89a32aff3deef73cb` |
| 208.0 | 10 | 47 | 0.06017925736235595 | 6 | `71aea914f9dc49678c42f8e652afc864` |
| 209.0 | 16 | 47 | 0.06017925736235595 | 6 | `0561b8ee484241cb953d59cd27e8632f` |
| 210.0 | 17 | 47 | 0.06017925736235595 | 1 | `058c2d752f7d48b294a7648a78a120f3` |
| 211.0 | 3 | 47 | 0.06017925736235595 | -14 | `add058f430394a0eb5f970df80aa9881` |
| 212.0 | 10 | 47 | 0.06017925736235595 | 7 | `74f0cac2d748495d8c7dca7926bad3b5` |
| 213.2 | 16 | 47 | 0.06017925736235595 | 6 | `8315a780ec764e0f98f1ad2cb0cb6fa0` |
| 214.2 | 22 | 47 | 0.06017925736235595 | 6 | `bd23ec2f1da048029f09f77c7dc38a13` |
| 215.2 | 28 | 47 | 0.06017925736235595 | 6 | `3c071f74376b4e03828fd5872f06652f` |
| 216.2 | 32 | 47 | 0.06017925736235595 | 4 | `7cd29219362b4bc0a36499a9bd15366b` |
| 217.2 | 1 | 47 | 0.06017925736235595 | -31 | `56d43c96b26a4105bc47d26832f268e4` |
| 218.2 | 7 | 47 | 0.06017925736235595 | 6 | `dd17aedc9df944adacee3923d323b901` |
| 219.2 | 8 | 47 | 0.06017925736235595 | 1 | `7c61f0193e454ce69f628c3d24ca98ca` |
| 220.2 | 8 | 47 | 0.06017925736235595 | 0 | `52d06dac2a304abeaf7b4e66bafde167` |
| 221.4 | 8 | 47 | 0.06017925736235595 | 0 | `ea2cc5cfb1a841dca15694b1c506dfb5` |
| 222.4 | 5 | 47 | 0.06017925736235595 | -3 | `031ce4a0cea64f398f27fed98b026fb3` |
| 223.4 | 11 | 47 | 0.06017925736235595 | 6 | `63a6b0b2b22f41a2bc100eb9944d1b38` |
| 224.4 | 17 | 47 | 0.06017925736235595 | 6 | `f5c741546e344497ad9d1d3f460ef317` |
| 225.4 | 19 | 47 | 0.06017925736235595 | 2 | `8635b3917f9f45eb903be90cf091d273` |
| 226.4 | 19 | 47 | 0.06017925736235595 | 0 | `2006128825f04c0fb844334e8eb2ad9c` |
| 227.4 | 5 | 47 | 0.06017925736235595 | -14 | `1d1ba5cec4bb473b91c696a872c5543b` |
| 228.4 | 11 | 47 | 0.06017925736235595 | 6 | `897bae41233448b49bebb10f64ec1f8f` |
| 229.4 | 17 | 47 | 0.06017925736235595 | 6 | `52668765e42c4106ba09137af08d4489` |
| 230.6 | 25 | 47 | 0.06017925736235595 | 8 | `61ff8d08e7c74656a2b815e279f701e7` |
| 231.6 | 31 | 47 | 0.06017925736235595 | 6 | `476e4f5f1118490d927e89ce5b1c6685` |
| 232.6 | 37 | 47 | 0.06017925736235595 | 6 | `ad2c8cbe41b4487592384abc30268ae0` |
| 233.8 | 44 | 47 | 0.06017925736235595 | 7 | `64d6b2f6ad994fa590d65a70bb422067` |
| 234.8 | 49 | 49 | 0.06274007682458387 | 5 | `85395c0755624be6b5bac2c08b7168b2` |
| 235.8 | 49 | 49 | 0.06274007682458387 | 0 | `953e85b2385241bbb2700f6fc4be7544` |
| 236.8 | 3 | 49 | 0.06274007682458387 | -46 | `a2e79bce42444b0e9aba957185e64fe9` |
| 237.8 | 9 | 49 | 0.06274007682458387 | 6 | `bcd5a1a4025f4b35aa00f9b5e0ae8b35` |
| 238.8 | 15 | 49 | 0.06274007682458387 | 6 | `429cd6f7ec4f4486b6c5b3cbe991502d` |
| 239.8 | 21 | 49 | 0.06274007682458387 | 6 | `d25d42a305014d33988f3255c7a0c6ee` |
| 240.8 | 27 | 49 | 0.06274007682458387 | 6 | `2d7f81ae8df8480194de4d1925254c64` |
| 241.8 | 34 | 49 | 0.06274007682458387 | 7 | `e4fd0bf8081d48b88aef346d098191be` |
| 243.0 | 40 | 49 | 0.06274007682458387 | 6 | `fd4ced4508254d04ae9790526d507dd2` |
| 244.0 | 45 | 49 | 0.06274007682458387 | 5 | `72b55840391447338b3e2a7949adae05` |
| 245.0 | 45 | 49 | 0.06274007682458387 | 0 | `cf4494682f204ac9b5370d8a54ffe8f6` |
| 246.0 | 4 | 49 | 0.06274007682458387 | -41 | `e108092678ac43698b06356255643da5` |
| 247.0 | 9 | 49 | 0.06274007682458387 | 5 | `5220d84cd9584881ad092fbf31cdb495` |
| 248.0 | 9 | 49 | 0.06274007682458387 | 0 | `a53b25f273364349abb6708b614e6bfb` |
| 249.0 | 9 | 49 | 0.06274007682458387 | 0 | `0f56895e7c6c4391ae53168ef300045d` |
| 250.2 | 3 | 49 | 0.06274007682458387 | -6 | `d7a71dee971044dc83f29fbc2c38213a` |
| 251.2 | 9 | 49 | 0.06274007682458387 | 6 | `cc897010b4104c7fa1ecdc17ac3a77f9` |
| 252.2 | 15 | 49 | 0.06274007682458387 | 6 | `60e5c6fa4f0c4f119d75710aef87f789` |
| 253.2 | 21 | 49 | 0.06274007682458387 | 6 | `00f4140e4ced490a922189ad7ea56d3d` |
| 254.4 | 28 | 49 | 0.06274007682458387 | 7 | `ffadf3b104f744928a219eb50763ad58` |
| 255.4 | 30 | 49 | 0.06274007682458387 | 2 | `be4cb719cb08419e91d183e5024b182c` |
| 256.4 | 30 | 49 | 0.06274007682458387 | 0 | `93ae84c28bc84792a27dd01a78bd26b5` |
| 257.4 | 3 | 49 | 0.06274007682458387 | -27 | `c1ce632ac29948c0a60ef6b5bd6583dd` |
| 258.4 | 9 | 49 | 0.06274007682458387 | 6 | `33f39953133c4e049a2d5945099f98c8` |
| 259.4 | 9 | 49 | 0.06274007682458387 | 0 | `0ab5e06819194c5980ae99a62a9b74b8` |
| 260.4 | 9 | 49 | 0.06274007682458387 | 0 | `8a0481fbf5274bbdb67d0182c4d9ec41` |
| 261.6 | 3 | 49 | 0.06274007682458387 | -6 | `1c47b7d00e1c4a23aa6a8435558a0759` |
| 262.6 | 9 | 49 | 0.06274007682458387 | 6 | `89451aacdfd64808bd78fdbf68abc30b` |
| 263.6 | 15 | 49 | 0.06274007682458387 | 6 | `7a954602056b4106ae4fc68500c33914` |
| 264.6 | 21 | 49 | 0.06274007682458387 | 6 | `e6d89d3d7b4d4890b7e3d8948bd7c535` |
| 265.6 | 21 | 49 | 0.06274007682458387 | 0 | `d5f45f234df2473fbff24f090da53b04` |
| 266.6 | 3 | 49 | 0.06274007682458387 | -18 | `6d38ee0b7bc94dc295d7c00e3cdf8724` |
| 267.6 | 9 | 49 | 0.06274007682458387 | 6 | `a565144447bf44788b61bc2946d88ef2` |
| 268.6 | 9 | 49 | 0.06274007682458387 | 0 | `1857e3ed6d694a69b398ac94ff1d643a` |
| 269.6 | 9 | 49 | 0.06274007682458387 | 0 | `c6d41cac5e4749748d95a02702510420` |
| 270.8 | 2 | 49 | 0.06274007682458387 | -7 | `22234cbda155440fb1e31cce0149cfef` |
| 271.8 | 8 | 49 | 0.06274007682458387 | 6 | `465092eb8b3c44d591880aa4421e9bbb` |
| 272.8 | 14 | 49 | 0.06274007682458387 | 6 | `47493c3c9d9e46c18df9867dc169806d` |
| 273.8 | 20 | 49 | 0.06274007682458387 | 6 | `2f62321071fd4e6db273d6394f2b1896` |
| 274.8 | 25 | 49 | 0.06274007682458387 | 5 | `7ca27f5f909d46c788d64f1934c8d9a0` |
| 275.8 | 25 | 49 | 0.06274007682458387 | 0 | `c495c0be8c124bfead227441f590c46f` |
| 276.8 | 4 | 49 | 0.06274007682458387 | -21 | `f038f94fcdf24141a87c149e319c046b` |
| 277.8 | 10 | 49 | 0.06274007682458387 | 6 | `6b45eda570ed4f9cbbca8d3a27719296` |
| 278.8 | 15 | 49 | 0.06274007682458387 | 5 | `d88dbb7440e34c1384bb13a65b5fc711` |
| 280.0 | 1 | 49 | 0.06274007682458387 | -14 | `8b8dc41351954ce29f5684aa6031e288` |
| 281.0 | 7 | 49 | 0.06274007682458387 | 6 | `0d949fcdbc054387867cd853e6508041` |
| 282.0 | 13 | 49 | 0.06274007682458387 | 6 | `c153622c366345eaba5275d576a12df1` |
| 283.0 | 19 | 49 | 0.06274007682458387 | 6 | `d2752fa4efea4365a6fb459499db6ce6` |
| 284.2 | 26 | 49 | 0.06274007682458387 | 7 | `dd5453d0ade54bacb35e76f8c9a25303` |
| 285.2 | 28 | 49 | 0.06274007682458387 | 2 | `ff82be487fed48a29dd331c12ffb3583` |
| 286.2 | 28 | 49 | 0.06274007682458387 | 0 | `85cc7fed84b04b51a429469134562725` |
| 287.2 | 3 | 49 | 0.06274007682458387 | -25 | `8288311acfa44986ab0f59551e06c0cc` |
| 288.2 | 9 | 49 | 0.06274007682458387 | 6 | `ec622c1b50c248e691c2ed76d775adde` |
| 289.2 | 9 | 49 | 0.06274007682458387 | 0 | `466d224fe0dc4454b5130b8cd4cef19a` |
| 290.2 | 9 | 49 | 0.06274007682458387 | 0 | `eaa5caa294bb49fb90393acecf8f47c1` |
| 291.2 | 2 | 49 | 0.06274007682458387 | -7 | `bcd3e05bf01f480195441ec31cadab38` |
| 292.4 | 9 | 49 | 0.06274007682458387 | 7 | `96b10b2b98d249569754868eb23df9d3` |
| 293.4 | 15 | 49 | 0.06274007682458387 | 6 | `bbe29ca91a9a441b971d36548b80c479` |
| 294.4 | 21 | 49 | 0.06274007682458387 | 6 | `127b06bb8e9f4cac997006c78d0adffe` |
| 295.4 | 22 | 49 | 0.06274007682458387 | 1 | `781dd6c93e274b1597dc834a6a380864` |
| 296.4 | 22 | 49 | 0.06274007682458387 | 0 | `2ece70501d494a1cb7f55f602918679c` |
| 297.4 | 4 | 49 | 0.06274007682458387 | -18 | `b505b79a0cc442bfa7c5c8f087fbb626` |
| 298.4 | 9 | 49 | 0.06274007682458387 | 5 | `c42236e9dce84070a84a4ec4388c5a20` |
| 299.4 | 9 | 49 | 0.06274007682458387 | 0 | `75ba7d852f6b46e48d87762c1b978ef5` |
| 300.0 | 9 | 49 | 0.06274007682458387 | 0 | `9d0d972fe3f7416497deafd358a89797` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=867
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 425 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 87 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 383 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 652 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=425.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=87.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=383.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=652.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2-cpu_four_games_300_seed67_arbitration_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 778fa60fa8264090aa0e14bcffad4d6f
- **1.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0bef43fef0dd44c9a9854d9ca5cb5278
- **1.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8ac7cd0fa5c84d4288ed1f49f82a2a78
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27a4b74016ae4f22af33714948974fca
- **2.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: c15734589f7740c795fc3ad8b05da802
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 072aa5ace18346239f8787f3be9060b2
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 067825432e4244b9951082ee27279095
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 524}, {"buttons": [], "duration_ms":; visual=unclear; refs: eed5cbb1ba4d44058d1fb8223c6af251
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 430fa253c83e4f9d989832f79d52d8fc
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f7634908dbf4535899f8f0c5ef62085
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36b3b768d704477192960005aa852a08
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4264c428b0449e2b9383a76f6f910be
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 7.6s; refs: 905bfc487fac489492ebe9a0bc2dfd28, 4689666468d842c0835be5ffe40fb2b9, ad08ca06afbc4478bba166b643742ca9, +2 trace refs
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c0b39216489457d911d7055c4047bce
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5310a9f6752745b8b3b933df89736f47
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c23a5f1e49c4f2c8bfc111ae0f0ef07
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: 770fad7b1f2d4b4395a4044328c973e4
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d94b7f5323549cd84871d853d888369
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7240f3c4667491698bac94ada1ce2d8
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: 917b3bbff27549e1a92b5fc9a45cbbaf
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: f038ee1b0c29418bb0760e993834eaa2
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0873fac6c38426088a61232cd9c7254
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: 87f78c621fab4a14a5e344a2cfdf4d4d
- **12.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [769, 578], "release_at_end": false, "star; refs: 110f980e70bc4d3c983e926be69a3176
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 769, "y": 577}, {"buttons": ["left"], "d; visual=unclear; refs: 34ad5eb49c7c4df290173470485bea8b
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: b01ffeb6a98242058d9d417a0a10fc90
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb6c2b9ae9094ef9853bf48942786ec4
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f824b546acf40d8a73fc4829ded5aae
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 862, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f8da8c5979e4f10876767562dc2c2c8
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 920, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef5b526796194bd4ad9f714b1938a8f3
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 941, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 805317f4eda34e3a83e8601632db2756
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 927, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3223585119504561b273c2add20c829c
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 901, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9871aa6e65e4e918aaf4db18790649e
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 509932efe50f43cc9d05dc84c92bcc59
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: eb796a62ca8647dab473b2d89f7dd800
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 547edd3938a54994b0d8fc51de8e7891
- **17.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [895, 488], "release_at_end": false, "star; refs: 411eb7e853474d5ab52273db493fd305
- **17.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:356; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 895, "y": 488}, {"buttons": [], "duratio; visual=unclear; refs: aa301e4390f6424aa27924e18cc79029
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 301f588583df4a67bb3a3a3b9779c8b7
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 790016d0d76c43fcb78620fa0272a810
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 930, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: e674dab91b5d4f30b56c0d55380a15fb
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 919, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7224059950c43fab9e98006ec81d778
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 867, "y": 419}, {"buttons": [], "durati; visual=unclear; refs: 60bc5addc4224bada0bb3928e7e1f9f3
- **21.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [867, 419], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: df75c0a4d13f492d9f516a51caaa2127
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 21.4s; refs: 70c5557d12de4546af4ec43f3e58f788, d7ff3d91ffc942f5a81d4bed0b88538c
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 867, "y": 419}, {"buttons": [], "durati; visual=unclear; refs: 1ac29a6e5407463cbc9fc43148952d70
- **23.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [867, 419], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 937672968cbd4b98b0c5a023c4a490f6
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 30.0s; refs: 2894601af21c4046999d1b4a65c00cf4, 9639276addd0436880c7a689d98879b3, 52925db225f84a3f80e96f4926ebc896, +13 trace refs
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 891, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: c14c908ca7724d5abcbd7f08fb1c13fc
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14f4d40c2f0d452bad3bb75167199afb
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3d37be237994cb6a93d4e1539fcf933
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 111839ebd5da464aaade81342a22ecca
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a369938309542799f29bdec8fa9a633
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca81425e827b4207b076c78f79ecacd5
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9aea5bd45b0441397d069a63e832c70
- **34.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [831, 437], "release_at_end": false, "star; refs: cfd01f6248b14cdfa70613f4d54eace7
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:688; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 831, "y": 437}, {"buttons": ["left"], "d; visual=unclear; refs: 96155a8d86c142b0bb6af282c585e464
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 433}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad8f6a09c5a9429089111db5c2934d65
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 377206aaaeb34bc7bf5d483bb218e921
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 853, "y": 429}, {"buttons": ["left"], "d; visual=unclear; refs: a44778377791415c9194d6b206dbb7c5
- **36.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [853, 429], "release_at_end": false, "star; refs: 5f85fee05ed74008a1283f98c153e84e
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec7803b6aca64f41a645920484c89dcc
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef744fae786d43b5aec9e4e71ae816de
- **37.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [874, 429], "release_at_end": false, "star; refs: a1935c929c7a46d0b7df1c522576c1be
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:744; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 856, "y": 429}, {"buttons": [], "duratio; visual=unclear; refs: 8a353a301c92400182b4d56a9bd3ffa2
- **38.00s | G2** Lifecycle uncertain->active; obs=gga-1:asteroid_capitalist:760; state="active"; refs: ae4df60afa2b4057883d1911dcaa6093
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:760; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3d6aaa95a99d49b8804f8f4e0868db6e
- **38.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bfe8e028a76342b8a5d6a42ea2bd4757
- **38.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4d63a1ab6cd04653a8b2557757e7e36b
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc31e10f28824ab0b6359253317e346d
- **38.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88fe0683bc32426abe8fa1183a0ea066
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cb5e72bfc4764430b7e3776aad7adf60
- **38.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 772}; refs: 724bfa9b8df649dcaba698b0d55e41b0
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 585cabdf424644abbd3da0730b41ada2
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 95502fd3048c466aa91d8af6fa03247b
- **38.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 032e428ea63448ae9d2edb35b6dac87f
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b4af1de042cf4d5391f2c95e602ae4fe
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 248087ca57654b65ba7a173552c1aa93
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3042d5dc6594234bef3a13870e1605d
- **39.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e2bb8f4b666a4855bfdfc5cf31d44e55
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ea3e0cbc89b94723b14973d74e30b317
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c66ebdf4a374d55a31331d85a43e42d
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d54694add09e4fcfbd38294a91033f10
- **39.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb4db6aaed4446e9b5b64b83d273d3ba
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:792; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 39.8s; refs: 24f4986305854e75906a4f8427618265, 81fb769e3fee47189ee40b4c803b5838
- **39.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 8c6f08b146464234a81687124f8b20c2
- **39.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e36029039556455ea18b7b0865af963c
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eb268f7f7395400ba571404d7e381af5
- **40.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 804}; refs: 3d1edc6012f44d7b84d9c2b96a74c745
- **40.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab3cfb6d79524762ab31a472792aed96
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:804; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd32944ef16c4ef7bd1dc14709ecdef3
- **40.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 067863588bef4a26a32761efbbbc5092
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 274419c8edd24ea49edd0713ea94845b
- **40.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df467bab42774fc8b8ebb9168a902557
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:812; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11eaa2f4a1ed494e87b0176691969eb7
- **40.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a30f8e044c15458fb988ae9554d43a85
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 554719716f0c4eedb81f3e5517eca41b
- **41.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd92909529484af7b77bc543f163f5f0
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6a52199bb3b41c0bbb8372fd987d4ee
- **41.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34819d3068b64f189c55f96278a4915d
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:824; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 41.4s; refs: 33b170a1b878496eafdbccfc75c8ee3e, e5b1243c722a473a9fbad3be66da3fe9
- **41.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: bb40f3e1bb81453ab8ea3334f48d7690
- **41.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 80567b48e8d847dcaf243400b1ed5de5
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: a1f11419d9874eb8bec6f2575231bb6b
- **41.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 836}; refs: f38be22bbcd346b4974c836a60c31ed8
- **41.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f52ab8049cd4af6910380a6501f4a18
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8353898d20954c5780e35a84686857a0
- **42.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb568cd74db247c4906685a29e9b0fc0
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 9323fa5fc0c04f1ba7b063ae6fc3eb19
- **42.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8291824a8044592a520444a38aa2cec
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 41404a899d554306841a90cdf6197382
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 167604a690e24dec962bf785d59deab5
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 924d0311caf34db5af39aad07d59b926
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6231ce488fd484f9be80ee83648de73
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ce357ccb61b407e8ece4828be35bcbe
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: deabc8f0fb774abfb2b3306aef1931aa
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:856; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 74a114a14c0f4452a9442f882acefc13
- **43.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 32fca20eeb7246049c30d158b82a2419
- **43.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 675a131d0e684f03abe6a04db1569705
- **43.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 769, "y": 429}, {"buttons": [], "duration; visual=unclear; refs: 364c45ca9811430ea7751c6568e8b8b3
- **43.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [769, 429], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d0fdb6006be444f4b5925bbb75732ea3
- **43.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44732ecd3dd24fc1a4d956644c67868e
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 43.8s; refs: 3a8f76e1b3f64d70bd06d744d75ae583, ea3230a8155b42979a78145598fb878b
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac60e69b2d284b5ba9022a2526a0ba37
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bb759c3ed9e4e7ca55720eb5e8b3a4c
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 077cffe06bad4100a910783639ac7608
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8aad27f932e84db39c3f911f0e0c5988
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 701, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cec2176879b4255a409e39143ce8078
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: efb8c335e55c4c7c9b668cdef3803770
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: e353e92d96c042fd8def1c94d7aa082c
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0cf5c98d1194792988daf7e4325af4c
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; repeated 2 times through 48.4s; refs: 98cf258e204c481594587fd2e0ef641c, 41c9469f9dc644328281b2972ce9b944
- **48.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 968}; refs: 025f82ce9647442dba9bf19523bd29d8
- **48.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 2f5307df6c724787b857f591dba8f5a1
- **48.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2825092872e94b1fb3b498781fb2fad6
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: def0badd5eac40038ccf8a3624f693c6
- **48.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afe9e3000010440cb11a9f3f96cb6790
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5fb2ce9b78b847bdabce86779f4b07f5
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0e4a06800ed427dad26937d987de0cc
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71695ccadcba4f18872d710bc0530bdd
- **49.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94c9c7574d3543ce9533680fb566fd36
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:984; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 49.4s; refs: 824a5e2c286143a185c6d14719f14b31, 1cecfd8dabac406b9e079cb768cc4ffa
- **49.40s | G4** Physical input dispatched: a; action={"action": "press_key", "duration": 0.05, "key": "a"}; refs: 3ad5e729964b4035b0e4036d8933efaa
- **49.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4aa62699609541a2a16b03b219082e7e
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: eb021c579d3d4775a413dbdfb4dbdb37
- **49.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 996}; refs: 2583171410c24539ba8bc3d94388e13a
- **49.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f8d2b4abf054cdeb6b7c9be0af64f83
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f830b89048994546a6a03741b167bdb1
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77ff3c1458f542dcb970d4d2681e0581
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 257295fae3f54857b120a647ac5ccf16
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14fc127bc956421fa71120819dfc52dc
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 197f36b85a56469ea3eaceb668ab54f1
- **50.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6097baa591d45ebade7de82cbd5dc6e
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a76ae139343348d98208eb3b56d374fa
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b4d94d8cbe24c5c998d5878dc46f387
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a115619d683428cb9569e6e85887961
- **50.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6febb1d5fe8749af9bc7a9a8c5fc03b0
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1016; action={"params": {"hold_ms": 50, "key": "d"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 51.0s; refs: 6aa61080df114486ae62c17103114938, c50733fa137a4129b44ddd108d09af04
- **51.00s | G4** Physical input dispatched: d; action={"action": "press_key", "duration": 0.05, "key": "d"}; refs: 312fe635238941c6a20c5b9442748bb1
- **51.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 32070bebda504820a7fdb682040f8d67
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: c55909a4042149a3834d3f0cea4ad8ee
- **51.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 1028}; refs: f13be19b83464a23957c1c92ba9ea9de
- **51.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af61775d4a404eadb15ee6eec78f1650
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1028; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e5c5a94a29d494ba6e18f8706ddf270
- **51.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e6cd086c8bf47048d7a0d28f2a67761
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 041a55990bca4d6d9166032d0586e011
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f56ab7375fde43699f2ceb7c160114c0
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1036; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3eb307f058c466cb73a2fb5fbffcb76
- **52.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b224b744ff6a4e02a3a4462a3a6e53f8
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a79be73ac3264477bd5d10ad7f6c9115
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c82ea7988ce47f2a5635d0b011c49fc
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ae8dc2b1a6c44d3b91776a84e6e994a
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f901c3ad9cfe4de5bfd6dd972dd20dbc
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1048; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 52.6s; refs: fe902ffd27124cf3885e854a03c15532, 3939890eab9f4ecba2e2e874d3f7410f
- **52.60s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: e3193bd6c77d483593cfb38c51ff6c32
- **52.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6e03a12ab8464fab963969b918de3410
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3032fb4b85fd4eaeac665b042cfecb21
- **53.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["s"], "start_frame": 1060}; refs: 73ff57f12a49462aa12753d1c5c3c4c0
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc4531363a5b46e18929ffc2f7dc774b
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e58a79be68354649825c22a8d680f0fd
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3cf9a25568243afa50f1a04e60b9bcc
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 959, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0ae38e02b5e46d1a15b6d7acdece6a6
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: edc089988dae4ac7a89484f95680ddc9
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 962, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: c95fe7a9dd004d6a893f1109523ab173
- **54.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [973, 544], "release_at_end": false, "star; refs: 1ceff3db95244a6cb9e4ece0927568c8
- **54.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 865a6108c053475da3aac36fa72f858c
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1088; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 969, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: 91b5ce6f4e554c1eb2ae38e756d4c7d9
- **54.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9fd5ac76d6f24ffc99434a443983d8ff
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 970, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97a41f6dc967481280f5f07b84e464c9
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 988, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: d62b054acd8c448884a8e6689a8be858
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 988, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 56.6s; refs: 405d7edcf20a42238023424e8eb87d51, 7293ebf955b444f1b148170d64a9ca71, aaa0a5ed302241d8859cb2c286d3de38, +1 trace refs
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 988, "y": 518}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 58.0s; refs: c0f926b730fd464ba51472e4b1298aee, f8732af70cc7471b82da7db1f406966e
- **58.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [988, 518], "release_at_end": false, "star; refs: 5b92668c588247a3bb06758ec66e64c2
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1168; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; refs: fc0dec2922a8484c91a25270615f0481
- **58.60s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: bda588117fe948f6bca2ed8456921037
- **58.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5b1949159fd347c09b2b0eaecc8f6f4e
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67d46f7fa60b4d5396245c13ee78e4e6
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f04ad86e5149487b9b5b3432280af542
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: c208ee3f978e4331ae7776e448341ab7
- **59.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 1180}; refs: 9ead7a5017ba4ff597f39b9cdeece944
- **59.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bcf6c9de9a3420d9c83d16516d21869
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: baa17a20870b48e4822155cbfc2787e0
- **59.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d884b33c99f46578942cae60bc13fb6
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 627e50e4aa234302bb893c52d2c4c523
- **59.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49e958cbd1a948948671c0a599f73e6d
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b321d1b09d474306bb60cabf7ac56bf9
- **59.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c315ae4548bc4dac9a352e58664ca753
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 515a1a4a9134484292a0a20f4520cca9
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9e6982cc661444d89eca4cc1ad87556
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d586413ef83948ee8a1fe9251d3a6989
- **60.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 434585e658c7451aa8e248ec55b30809
- **60.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0e04b49f6f4340359082b4f456155f9c
- **60.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b27aa9c114b49638a1436662da685b4
- **60.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d565c8aa3bf4adebf10fc049f811a20
- **60.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 366abe637e564ae0aa42aadce04a8e38
- **60.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ce5f7782e576466ebf33bff249600d50
- **60.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7019fb9205ec447fab6f18acf746424b
- **60.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c81cbafa85b041c0b3d4091db6e2be42
- **60.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15446d56201f491ba0576b65e154e05c
- **60.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 601b71d1869d4e84bf28e05cd4581a62
- **61.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d97a5e85cc384fb990832dae4cb3984d
- **61.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32474d48b1834b8bb4b647193d4cb154
- **61.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 480b9a801c1d460497db70f6db52fe5e
- **61.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1224; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 2 times through 61.4s; refs: 133a9a1118354695b06ddae2fd0b9f49, e8acb3fa22aa4126967447ce9c96b028
- **61.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 767d8c8acb204cf4b1dac6f9c93b9e8c
- **61.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ba8a11bc82d44ee8a83e6cd1414f6be4
- **61.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1232; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 2 times through 61.8s; refs: 9aacc509fdd24d28bcfab30e3b14d9ac, 07d921c9b3a44c2cb80518058b9a7699
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1240; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 2 times through 62.2s; refs: 932fc7c3634844ac886ac25e040669f8, b4f9bcacf4e14937bd7858625567100d
- **62.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 1256, "steps": [{"bu; refs: 84f8dd32178e4c24946f13925f607931
- **62.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a57caa21089415db255280efe763e8a
- **62.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": ["left"], "d; visual=unclear; refs: 28f5aae9c23f4a47a6eac9e7210a4ca2
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85ba404fccaf439783bb580f7a48016d
- **63.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1260; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": ["left"], "d; visual=unclear; refs: ee217d2d673046d8bf078e782f03e2b0
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3515f04ea49a4646a3c2a3a435715898
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 67.0s; refs: 4e54e03590be48f79ad2bab659639db4, 385fdad68c3347a38bd9022ae6526420, 64ec5115a816459e869f532ba4f70098, +6 trace refs
- **67.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1348; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; refs: e61fb0e48c714c889dbdd92481a82193
- **67.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: b0b0ba5af2d74d48a7c729ed1ec79525
- **67.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9787bf29d7684767a6499fc77a5e6827
- **67.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23b51bf272e74172a1c472cc7ffe5280
- **67.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dd01c0561f14d098ace3ace064843e7
- **67.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1356; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 2 times through 68.0s; refs: 7c97ee10469b4c899f37d5412c3584de, e45807b7d07b43b6a28a484c239d7f58
- **68.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 49c32915df514cfa90b6d6659122c963
- **68.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1364; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 500, "y2": 500}, "tool": "drag"}; visual=unclear; repeated 2 times through 68.4s; refs: b95f74f3384f4c7f9dd8133d6ddb0174, af34b04d7bc847c788ff9e0da7e1029b
- **68.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 500.0}; refs: 1da30c50ea444c5ab03123007d224ea8
- **68.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1372; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 2 times through 68.8s; refs: f77d0aabf6cf42c28e00f6cb40f510fe, 0dc1f0450629416f864a146cebd24eef
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1380; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 2 times through 69.2s; refs: 9c60e0c937b9481aaac610d503a0c847, 5b37b4015f294bb5a09a07da57834b82
- **69.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1388; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 2 times through 69.6s; refs: 4c5a310d0738446ca2cf2f06d529c7cb, 8276e22ac634469081a4caa246fba116
- **69.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1396; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 2 times through 70.0s; refs: 2de0e2cff42f47ad864721f88626b071, a0bb4f95452e4e09a7cb0cfbf775cfed
- **70.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1404; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 3 times through 70.6s; refs: 8bf249c80a044ef79f4a3bbfef7f2328, 33dc11317a0e4df28f4d2805b2f688d2, d69e7e3e253a4f22a69be834f3774968
- **70.40s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 887bbbe57a5b497abb7f83fb4f5d4d58
- **70.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1416; action={"params": {"x": 400, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 71.0s; refs: 0d2cb9825ff64529a8afdaf7a35b6a30, 71b72aa39117481a969bb27583ece5ef
- **71.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1424; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 71.4s; refs: c93587f289aa4966a1dac38a36c76c3e, 902443c457cf404d83e505cf310a066f
- **71.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1432; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 2 times through 71.8s; refs: 25f49e0c723746cc87bc9f999b19f702, 1df51fa47ff84626ae382aba3b3e20d9
- **72.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1440; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 2 times through 72.2s; refs: 8f72ab3384944eb3bfe578aca2bf7920, 6315b62d60ba4af18a78124278580b6c
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 799, "y": 625}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 73.6s; refs: ea55d18954084ef5b0077f0514ccdafb, e0660338c5524c6bb34c1ad3cae85f45
- **73.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [799, 625], "release_at_end": false, "start_f; refs: c559503a606545649a61b80868982942
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e2470ed684e453f840fa22c8075c709
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 799, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 4f819cd2dc2c46519636b8e601b4817f
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 76.4s; refs: 69119b255388446eaab6fa1715bdca8c, fdf4c8a677e8406182b397efbdfada86, f179f7dd8f334e82a3bfa6d1ecf51d77, +3 trace refs
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a95aa5f72f040a39281506d1b70f0b6
- **77.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [799, 625], "release_at_end": false, "start_f; refs: 5d43935888db435d80e159e76891375e
- **77.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1548; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; refs: 9dcda0ecac7f440983fade9eb814450b
- **77.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 850.0}; refs: 553ead6c6cc94b8d8a906fe1723e07c5
- **77.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2576d41136914edca6f72e4b7cc9c11a
- **77.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3184dbc8180d4032870d566399d2673d
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5ad831496294e87a76f05194ff206af
- **77.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1556; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 23 times through 82.2s; refs: 2dc35d56919245ac92857a518145f10c, ec73952d3b8c45dc9f9b7350e9f68523, 8b5ff1d8f2674bbcbd14f29db97f8615, +20 trace refs
- **78.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4489741c8db04d15bacb5a0af4fd8604
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 850}, {"buttons": [], "duration_m; visual=unclear; refs: cb8933e70cbe47e29cd407e752b8e987
- **82.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 850], "release_at_end": false, "start_f; refs: 66c47e99369b43b894ca1aaf6915bcfd
- **82.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2bd7ebeac5b4303b3bf46539b0471c6
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 850}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 83.6s; refs: 88eed6b7d1cc4784b7d04465e6607cf8, 0dc1daefe773491c89dd526c068797aa, c8a66d6c6b8243a0ba0fa73e2c838ad9
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 844}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65ea167562754ecc8f5f58ec99db35ee
- **85.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 822], "release_at_end": false, "star; refs: ce44cf83c0c848cea69cdfeb1b9c3ea5
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 844}, {"buttons": [], "duratio; visual=unclear; refs: a1056619aca0428ca704cf614b65e43b
- **86.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 844}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 87.0s; refs: 19a0bce3320448a1862bf13b44f6948e, 8e17001a78f448bea42952cb9543f092, 4b5d5c34c87344e093932cf90ea5f7a3
- **87.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1748; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 7474a10c522942eaa3912565c2829d2f
- **87.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 625.0}; refs: 6a6f64cc265c444aac0cc84f5d1a4d28
- **87.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4bbe3be698fb483c815c956b07acf815
- **87.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 724043834c47413f86e8ebcc143e8ee8
- **87.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01b842607ff34a8c81de50b3ebcf1a33
- **87.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 070c746d59cb409ab4a52e46b2f98a59
- **88.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 1760}; refs: 41fdcfbbba68485995da429bb9937ed8
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b514e00a4c5464495bac060ef8861ab
- **88.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2864e700abaf4f31813aa08e6dd8bce8
- **88.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba574b37c6df43aa9d81c04370ded845
- **88.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: c47dc195e5ac41afa0447df54c02596a
- **88.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60021fdc5fd545969ea9bc8f6e81f7dc
- **88.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9797aed862554362b5e845f9e325fec1
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d6d285c2dbe46f79568f3e4dc48cd26
- **88.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2a4ddad7995d45329b17dd00310abe0f
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f817131e63548cebd0bd4f593c3567c
- **88.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af27504a17474099840d7b97eda47558
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48354e7b88e64e5f90cd4ae22852a1e6
- **89.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1780; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 92.2s; refs: 6f152fcc18574500a177cf48769af58b, 9ca9190243e242cb9f5e8b8c4561528d, b078390507da4606bdb65c130f68458d, +14 trace refs
- **89.20s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 9e663085f67d419ab1f3e55a09ae67f7
- **89.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2c08829d994c49738d898879bfd4aefa
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 95.2s; refs: ce5b4fb0b0824c45aa9c4ba77715860b, 25fc3c8d168f4cf880afea6ce431a482, 194b1c5354774b719f1836a2dbb2fbb7, +5 trace refs
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 46aaf09734a844f590d27113cd25aeda
- **96.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1651ef5821c4b248fb44681c651407b
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 615}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6125f43c8fa45e290df63d6d763cae8
- **97.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [715, 604], "release_at_end": false, "star; refs: 94c55f1fefb74ba99dc5dad1ffb657ff
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 615}, {"buttons": [], "duratio; visual=unclear; refs: e6d72d9eb6a84db1a28a03e6801abddd
- **97.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1956; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 25 times through 102.6s; refs: 652e3422cf5747fab5d4fabb6ecf5f42, 56ac39e4e4524dc78627ffe5ec3c7ad8, 6cb5605d12734585971cd921abc0d8fd, +22 trace refs
- **98.00s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 0f4c7ef629fc4f219dc7fb219d5872a8
- **98.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 67915bd500ab454a8d39161ba4405c02
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8358671c541b4d709b80d24f62ec7891
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d798fa6c6b60400da352219636673669
- **103.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c3195b8cccc4fab80dfd28cdbb6d040
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a32c5dbc4d6467aa3c993a942dd6805
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e75ccbd2011475583f58195358646ae
- **104.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [746, 432], "release_at_end": false, "star; refs: ecb59cd6ec7c476a9d254c3bec231eb8
- **105.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 683c68812ad740659291977c2d567725
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2100; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 785, "y": 478}, {"buttons": ["left"], "d; visual=unclear; refs: 978f8a2cce164baf9e36bce535572377
- **105.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 546bff4d9693448fb9f18ff6c5373c71
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56e1e924caaf4a418ea80943827c976e
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bb74445adbc48239a9f9bc2ae226cab
- **106.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 492818fe6d554f20b05ca6eeb7a74f92
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ca1d38b299d4bbeb7ef501805722ba8
- **106.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [764, 476], "release_at_end": false, "star; refs: 3c0ddfff686d48c499931ccd5ef84cc3
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 764, "y": 476}, {"buttons": [], "duratio; visual=unclear; refs: 616426b77dc948f8a004329acb80314f
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: b55582265c6d4d4ca35a411775e64506
- **108.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2160; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; refs: b08c6f0ec6d54b7385ec687599bdea4a
- **108.20s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 69a18c102984478f96b2068948f4cc29
- **108.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bd1eb9ea86b440f2920574914552fbfc
- **108.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 44b9174113ca41e782a110d37c966d70
- **108.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6be405ae92564e7e80ecebe114bb4898
- **108.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2168; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 112.8s; refs: d63abaa584a644eab2833a6282d87383, 8ad11cf30e24415ba2c70ad98ca560d5, 6db481aba7be45868b1cd7e31683e992, +20 trace refs
- **108.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2196e1cc5bed49f0a8eeaa2662a03d4e
- **113.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b753a3f04a94544b0505a45feb53444
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fdd7e3a694054849acb77247f04de1a5
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: 375bdc22711a42aeace58dc7a88433e0
- **113.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f4e42e570be4d5db4fc48fdef55beec
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 115.0s; refs: f5d0aaf92a0c41e9b544a13e04dae378, 5aba0c50eb344686a6c6859be87cde16, 15225476e0b64045ba22d00600619e3d
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 842, "y": 473}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 117.8s; refs: 160074ce062f4120a2a9c02a1123075d, 25b89629d6a6433a93967e1e6bca6575, 57afa670e8a141288d4e00a731d74d9e, +1 trace refs
- **117.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [842, 473], "release_at_end": false, "start_f; refs: ec8ccda666304e34ae08db33949a2a65
- **118.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2364; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 853c951513a5496b9736dd56f18f3420
- **118.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: b8dc9d1fd3b44804a4f45da7586caac4
- **118.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb9ce9182d874cd7bc95e8ce7e5ec9ea
- **118.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75d40c671c444cf4ac9ad4590ffcd4dc
- **118.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38c8f85a6de7453a85e416049178e383
- **118.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2372; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 123.0s; refs: 5f14fd440b734773a730c0b9374c5e36, 45ee2a22e0434584b2b2cede42987640, ee7c69617c2f4c7f9b8a8db713c387cb, +20 trace refs
- **118.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cd95babc8cdc48da8b967181732fabe5
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 842, "y": 473}, {"buttons": [], "duration_m; visual=unclear; refs: 218ae66f89fc41fb8b5556af6555e5fc
- **123.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [842, 473], "release_at_end": false, "start_f; refs: 692d51d0cc0a431587751ce2a853d465
- **123.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e07d33e4b3914d93920237e53f0f12f7
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: be363b936a9e439e9eee05c4d75ea31b
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15bcc9d7639749bf854dc6d64917f8ae
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c0231ff26b04409a5e94b0b6e87b17f
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 370be5898ad04d91b22c227c90ba5486
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6ed0fc119ec44e1ad55be9a9fb51480
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11f2e9804a0748e4963c7b73cb6ca317
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc0e04282dff43c688c41a16cd709bfe
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 128.2s; refs: 49b3ae5807534793a1f44d943a50cd50, 6b62212b1e2f4d04b9c138afa0abca44, 0b62542a7bec47bb8cf752909cf56e0d
- **128.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 206479f15c864b8685690d3160850c8b
- **128.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 2576}; refs: 10f9afa0248143409717cd3891a55f01
- **128.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcd887917f3c487f878cafb7770350c2
- **129.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1717727790242289485c29f26bc01bc
- **129.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 00dc8cdd76604acbb2988aa7ad2055ac
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0bc26b513e4d485fb7f8581f46ff6281
- **129.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f11e66d4b6bd4abe9e484436c4a8e9da
- **129.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 23fc57d8d09a426193ddf4d64718db7e
- **129.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e6276a8e690f452cae5934bbcdfebb94
- **129.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f400821393241e982380cce7ee6ae4c
- **129.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc7a0a1c7b1d4528b95eb03c2f6b90a9
- **129.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 18180efca32f4cce988d1c881f16e7d6
- **129.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2596; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 19 times through 133.4s; refs: b4cfd468388349bf804284927e69e72a, 5cdcfe95e6fe4e15b9d81cd96cf0701f, 4f1c0ad3594044d8960b4f1b6253d3ed, +16 trace refs
- **130.00s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 1200.0, "y": 500.0}; refs: f3230dbcefe1444b99bdb94f34faa1c2
- **130.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 114f81de8a044439a5c31e728179dad6
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1200, "y": 500}, {"buttons": [], "duration_ms"; visual=unclear; repeated 6 times through 135.6s; refs: 955412f3c29440d7aa16df97edd796ad, ad459e49e8e246df96642bcded00be48, d74e96d601294960aee1789b8d1301eb, +3 trace refs
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 171caeb34e8048359e465609e1dfe34d
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2744; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1200, "y": 500}, {"buttons": ["left"], "; visual=unclear; refs: fb1c063c5ef04f0dab6ac2d6814c4596
- **137.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1200, 500], "release_at_end": false, "sta; refs: 65d0269ded4640c0bf8708820b0aa32c
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1200, "y": 500}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 138.4s; refs: 53d85da819eb41ae987530d0513d3a20, def4bc57a0c14ab29d528d65eab64a4c, ea81c58e1b0f4fa9b3fee2e567735943
- **138.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d72b7f69c24e400ca53fa784134423b5
- **139.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 2780}; refs: d16d3d3984474143876e1f77adae8222
- **139.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b55f612d0fb4be087a8e6210b1042b1
- **139.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b07753d10944e5484029294a2a317dc
- **139.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: abeeeeceba2f420691bffc3561a38680
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bcf2b66c8fe340a59074bc6c3e94be20
- **139.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 618cbc390742400694048999dd26460e
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31ffad7979a64758a507832a493358ce
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0f1410585d9e4092961fdf85ba103e2b
- **139.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69515b2c488f4a7dba53e2a0ee2c5948
- **139.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aaa84e08ce3f4413b6b6acd93bbd9bc3
- **140.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa9794e71c3f49838bfb502599a9d779
- **140.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2800; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 500, "y2": 500}, "tool": "drag"}; visual=unclear; repeated 19 times through 143.6s; refs: a50ba092bd2d4fb09cc7b0b98d937941, d983fe79e61d49e7a5c85c1f0c50d823, 31f2dae4e5a84f9694356fa68ff30817, +16 trace refs
- **140.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 500.0}; refs: 4510716914b542c0bab1273ba90c8ddf
- **140.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2786200707f2443da41ef038dcf79b64
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 144.6s; refs: 82310b63886f402a9f54a08f937d764d, a01880b467d6498588e8c9fef5e1fee6, bba06002499c464bb20c2cce5ca72526
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c2ff1542da2f42e291741b2ca57c03d7
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2628cfeb0eee448fadfe2951add83244
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: f70d4f29d98c4127a25c0b218fe6fc72
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcfc2df3b4b0453fad11f8539fd6262f
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3645204fd0574ae2ac926afe6d508d70
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 540}, {"buttons": ["left"], "duratio; visual=unclear; refs: adf9b731b92f41c0a316282ef609bf43
- **148.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [768, 540], "release_at_end": false, "star; refs: 5db35a9f749b43fd8dc538741748cec8
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: e274858271554bd083391f1b14534881
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e6bd36805c44e3ab3a297648d078e21
- **149.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2980; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 3 times through 149.4s; refs: ac0a0d4e8fc84bec88f6cd5a4551c0e2, 2f9e0fac138e48c2b04bb79295607795, a6c73052309d4a4e94af5aedd7b1e658
- **149.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 41b178ce46e24978958866db15216755
- **149.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0da5a9ebde0947dc9efd5cae94d290b8
- **149.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2992; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 22 times through 153.8s; refs: a8ef03c6559c458b9f4a558f187e85f5, b24cecffae7e4cb5b2bbae6caf7e9ba6, 511a5f82671245e0a45a14dd5953da55, +19 trace refs
- **149.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: f1fc2de369a34692bb2a43d7ce78a332
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 890, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: 87cfb2ac5470407ca8fbc59753143ccf
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d249f9759af47c6a61e91677bd8185c
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 918, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eafc1eace8c49afa21cb5d4a4732a56
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 847, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: c306ebd50f5144baab771354b32bd685
- **155.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28542274be9949b79b0c496741140d48
- **155.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd434aaa59ae4bf7b1c5d2830aa10a4b
- **156.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c8d4a1f5f3740eebeb8f79542756602
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fc7ad9f65784e89991aca1a7c1a0205
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 861, "y": 347}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 158.0s; refs: 99db659f6f8d4d3c939c457856deb1b0, edbf39c1bf6148008f8f0a5d1a98bcc2
- **158.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [861, 347], "release_at_end": false, "star; refs: 22e54800b5c14f449455b015cecb144d
- **158.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 40244f4a6f49458fa983033af181335e
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3176; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 858, "y": 359}, {"buttons": ["left"], "d; visual=unclear; refs: 48a027d32e0c45788d15097ad3d17c82
- **159.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11ee93bc024c4c6aaa64cc277b0387c4
- **159.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3180; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 25 times through 163.8s; refs: ef611fee34c9466a9451bb546793ca1a, f257937855264349b6a262ab18f274d1, 7ac51990052d4dfa8d1488a9342c6145, +22 trace refs
- **159.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: c4383b6b471549beab4ed21e7a643ad1
- **159.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 978de168feaf4a258d1ecb1779ed31e6
- **164.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 3288, "steps": [{"bu; refs: 95be33ae840d4353812d370b4e73b0d8
- **164.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d02e3e53b48d48888bea59605f7e808a
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 774, "y": 715}, {"buttons": ["left"], "d; visual=unclear; refs: 43c2c953b7a24394b1f90b82eb2c1d18
- **164.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1e0d8a5ab0d4caba043d42105538874
- **165.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2250bb3cf36c4ee6b98559658bcdb80f
- **165.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3300; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 767, "y": 716}, {"buttons": ["left"], "d; visual=unclear; refs: 373d13d3b6bb40879c9eaee5dbb83e70
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f846e703653c4805a37eaee328eb29da
- **165.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 00e30992801c4db48f59d8feaf4ecb47
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 782, "y": 697}, {"buttons": ["left"], "d; visual=unclear; refs: e383c026fc6744d68de5893d8454be64
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46c8d12c959b44239e49ad3ae55ec9cd
- **166.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d8de0224471b404ab9b5f291a34cd03f
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3324; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 782, "y": 676}, {"buttons": ["left"], "d; visual=unclear; refs: 96c4a605cb144052a47f1aec0802f591
- **166.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c0967de8f214881928302db254632b4
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 782, "y": 676}, {"buttons": [], "duratio; visual=unclear; refs: 40bd85c147d4428c86174ca0cea61ace
- **166.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 168.4s; refs: 8e8ea67815eb4f1bbfb4e727dfd15521, 3e35469c07364e3d968a7585b25f42db, c723696011ec42c39f9119379fb52c30, +2 trace refs
- **169.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3384; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; refs: 3636158548944349a42f888b1a54c816
- **169.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: 109112ffc7924397b3b74cefa00f15d0
- **169.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55e3d31a4efa4f8dbbb94fa81523c13e
- **169.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9806da1893f245aaa34df2e1c677885b
- **169.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d097c808a224aedabfd74f0e93259f3
- **169.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3392; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 23 times through 174.0s; refs: 0906389930e94a11acfe8d729ebbb2d8, 78eea1a8b9234ad8b5557a79899d8621, 94fc9f44b65b4f3280d1202fb677ec4f, +20 trace refs
- **169.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cbb20995072f4225b474ce07faf049ff
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 850}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 175.4s; refs: c6163e96f78c4a8f85cb915e9b605ddb, 1c9a97df0a224750ab1f6449088f1a0b, 02162b2357f342d3a1c2f3cdf2ce5e86, +1 trace refs
- **174.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb30c8ac61fe4ae18108cbb49b279b67
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 874}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65eb9ff5a6824291838165c2d94081ef
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 895}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2d5e2d8b6424a5083de4613cc87d1f7
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 917}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e7f8d42eb634de6a4eb69a7d62eae51
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 918}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c78ed158d32483ea4032175080a7d48
- **177.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [779, 922], "release_at_end": false, "star; refs: 3feed93beb3346bc93920a4d503bbe60
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3548; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 779, "y": 918}, {"buttons": ["left"], "d; visual=unclear; repeated 5 times through 179.4s; refs: 02ac5dc51d604d378a7c5c6a04c826ef, 1406fb7aadca4473aa32e2bb0af38cc9, d9fff87249c148129cad7861687e1081, +2 trace refs
- **179.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 429f5f5ce6e749e2bd8dbe4cf646de21
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73715da480e748cf89e4d52141b56236
- **179.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3592; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: ca4eee293acb476683379b8c60c6e870
- **179.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b982826d50c64d81a5cd9316183b4cbc
- **179.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ecc83a69331b47d99b622e53fe2a5670
- **179.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d5c449ab18e4ab78bf458951c478cff
- **180.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34c22690727846bfb78dac300fd698c1
- **180.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3600; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 184.4s; refs: b85345bb49db46c2b4f6cdb7578f7d41, 473e1e4c51c142d0aadb2058d924ed3b, af8c3f8d833048a58767203257bd3f5f, +20 trace refs
- **180.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fd017a3fe01940eca86f568e1a7fa067
- **185.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 3700, "steps": [{"bu; refs: 807d723d434c4354b59e86139f80ddde
- **185.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 79718ca514b9468e8d1a052ec238c37a
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3700; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 779, "y": 918}, {"buttons": ["left"], "d; visual=unclear; refs: a24b618609704336aecc72258301f0c5
- **185.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e79d4a503a434401b86fcfe596ee63c2
- **185.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 265bd7923b024824baf99a07127a8b32
- **186.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 783, "y": 901}, {"buttons": ["left"], "d; visual=unclear; refs: 8187432198b94159beec38f2f62a648e
- **186.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74d1feb174054cea8cfc8d4f62d83fda
- **187.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d0bb79ccc25845e282e5e1ecdf174b28
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 765, "y": 915}, {"buttons": ["left"], "d; visual=unclear; refs: 728bebbb776c45b9a5a4366a4a58f550
- **187.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f306c38a57c42639759bec2bb185505
- **187.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bb8d896f988046afb9d40c9d2e6d824f
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 779, "y": 908}, {"buttons": ["left"], "d; visual=unclear; refs: 932a2dffc5c44e1c937cfb51b76a33b3
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b25a11611ec434e95232a616873f4fe
- **188.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: db03b46eead54ca2bfffc210ee2a82a5
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3764; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 790, "y": 876}, {"buttons": ["left"], "d; visual=unclear; refs: bd3b52f2b20e42c4b8e65cad46d4fadd
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 25fb8f729e464e2c9f37098332b47183
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 890}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f616eb35ec94f958826c0f59963f99c
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 893}, {"buttons": [], "duration_ms":; visual=unclear; refs: acc6dff5f87b4fe785eb9b74e3afb340
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 893}, {"buttons": [], "duration_ms":; visual=unclear; refs: b607fdd328134f6c8b5987e7c3d67ff4
- **189.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3792; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; refs: a3e11a23ec824e1bbadf9290ab2ec538
- **189.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 375.0}; refs: 20f66420df98497b96f1c694f933c486
- **189.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0ab89d7c57fb4116ae36bba906f5c1a2
- **189.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20cf416bd35c4d829346040ef6d0e191
- **190.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ee6751aad8b4eeb847257c5b25c068e
- **190.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3800; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 23 times through 194.4s; refs: fe1214355aea4137aad7806bb22bfcce, 935b59f18a2c47a4a5f431bc09039e02, d36ad906cd904b9380a5bef41f6fd57e, +20 trace refs
- **190.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 7a5764837e97471dacf4f3f9c9b226d7
- **190.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d7d172487ef84451a5a6949b2ea11988
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 250}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b839081481049cc97f99c06cb9fd2de
- **195.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1f23da0d1f844edaa6f4f9074ebbe45d
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 260}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c99b066ccfe49738effc423c6606102
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8e524a50882e4a45914719c9a313e1de
- **195.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5531294936b4840b4a4ca89727aba46
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f99210900dc49478bb102fc68d4e537
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6a94d254ea44fd18eccad0b9253fa50
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57259dd4f1904b2aa834316c4873dcb6
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 592, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d4789ae04924cd583c94e2066267290
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 585, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a116180a6bd46c39e4597ef7bfd299d
- **199.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 581, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cc8aa48c945499281ffa1773d63c751
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 581, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31b608d55eab4df79150a773a671b44c
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9aabc145c543459687d2e20277eaee30
- **200.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 4000}; refs: d9cae572031642ff9c56bb183d4e8c58
- **200.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c106282340f40c39aefbc6926fdc65e
- **200.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45242fac49a0406299648bdc3a406aeb
- **200.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: bef0519844fd45ed864e236fd12e36a5
- **200.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 000ac2cabedd42b6933342421a1c85e3
- **200.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 021ce68a172b49b4af9c2000b29763c3
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4363dce9949496baabd4a976e4c8fce
- **200.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4aded1b5baee4785a87b37a5cc322650
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f136e34db11496597983fbf22ed345c
- **200.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d141a6be2da424faa3e73d921930e72
- **201.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dec67a9898e4402aa3994f49f18432d8
- **201.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: bfee076cbaab482a984aa7113233e517
- **201.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 633889a871a34e6dba620907456001e4
- **201.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4024; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c13918456c224fe6b1896133363d085b
- **201.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d060537fd9c463a8497d51fda1d9b26
- **201.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a18c485a501842a58f4405a9a87f5832
- **201.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26fa9d78f918435f9a0365b9053402e1
- **201.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 107c735758c342999f7aeb27018c471b
- **201.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 68ebf09841564055af809b09baf4b510
- **201.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 834faab7a51c489d821a62f2184fa936
- **202.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb22a8a5f3594fbc9abb3343b10ec325
- **202.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4040; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b714dea24b348539d2033b9d42d1513
- **202.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf23e1b6ae554be99154b65468fc2dd9
- **202.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4044; action={"params": {"hold_ms": 50, "key": "d"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 204.6s; refs: 8f477cdef1854716907e4b5ec517ae97, fa174f182f43455f8d5fe9b36b086cd7, 0ffbd5a501bd473ab833ba7b32fa5ab4, +10 trace refs
- **202.40s | G4** Physical input dispatched: d; action={"action": "press_key", "duration": 0.05, "key": "d"}; refs: c6915633f64843119f43c44e80ab32a7
- **202.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: aa03f4978cc646e4a9bc4464762abfe1
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 581, "y": 396}, {"buttons": ["left"], "duratio; visual=unclear; refs: 2c75e468a92247b3ba2fb2ff79a44ad1
- **205.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [581, 396], "release_at_end": false, "star; refs: 9b1bd9e1aaa943a3bb4c63200ac9434a
- **205.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0f649106a714a3594b07376d6753391
- **205.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4104; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 581, "y": 396}, {"buttons": [], "duratio; visual=unclear; refs: 5b38d28d73644a44bb1705f85bab84b1
- **205.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 581, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: ddfb60d82af4493c8a94fb137cd5a7fd
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6ac7ba317034d4a9c22d8247bbdda2c
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: b55f2f6544cd41f9a06ffcdacedfc90b
- **207.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [571, 425], "release_at_end": false, "star; refs: e1409861ffe74c99b60e5fcdd23c05a9
- **207.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 571, "y": 425}, {"buttons": ["left"], "d; visual=unclear; refs: 5573762f24ec4fb89d909d4cf6434a39
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffcdbe6e7f994f5d81d98c61d9dd9cd7
- **208.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 564, "y": 440}, {"buttons": [], "duration_ms":; visual=unclear; refs: eee0be811976491084d36bfa6051eacf
- **208.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 837793db169f44579f1c1b849b987b64
- **209.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: f98beba107ee4fcb8d08cdf9edd426e4
- **209.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [549, 452], "release_at_end": false, "star; refs: 3d21cf3f996c4549ad94c83effebf589
- **209.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4192; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 549, "y": 452}, {"buttons": ["left"], "d; visual=unclear; refs: 1c2d5e9efe92462fba2fd67840a9f6a1
- **210.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4200; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: bd1998503b174841be6d7a661e18cfcc
- **210.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 29e4f9069fbd4a8da60c46ff00eb718c
- **210.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1d9e945fc6244aea94749c2a865a68e3
- **210.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1226b32fcd14b83934915a6bac8459a
- **210.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df8a2d6cef2f468fbe6fbbec1e7bd9bb
- **210.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4208; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 214.8s; refs: 524aeacb1ddb4914bc21d28cb71d0298, 77413774712846daa00bb11c308db635, 8dc1f4532cfd425d98e8f27253c1fc06, +20 trace refs
- **210.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 44f91df6c9514d209ece456c5856cf37
- **215.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55f3e2cb39cc4cbbb964d4c412e630a7
- **215.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d336f45afeaf4e77aadf3d6862e9f69e
- **215.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 548, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4a043dfdb874e58be02ac2299114d85
- **215.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 551, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 408df3d581984222b8cc519d23dc4ad5
- **216.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 555, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc2b31bcd0074d3784962acabc01ae7d
- **216.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [572, 477], "release_at_end": false, "star; refs: 972efd9c8c9f4137ad84c36410df7935
- **217.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ab771863c9df4bceb0b71e1c3b67d646
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4340; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 558, "y": 477}, {"buttons": ["left"], "d; visual=unclear; refs: f10f3f7a64f247f588c7689ccb4f3ec8
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ecd32a7d34e4440a13af5e6c23d1c7e
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 558, "y": 477}, {"buttons": [], "duratio; visual=unclear; refs: a470847b17d6489196abde7f8d923f85
- **218.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 555, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b91bed8adbd49368f263b3e8b5e69e4
- **218.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4ab64f8eedd4d3f93929de0199f4c13
- **219.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 541, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: b2bea4710ed14932a5bc856096727f93
- **219.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4392; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 541, "y": 480}, {"buttons": ["left"], "d; visual=unclear; refs: 0ee83ffd0f9f485d9b337ccf2be34280
- **220.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [541, 480], "release_at_end": false, "star; refs: 6e0119da6bac4a21ac22a34e1aed24e7
- **220.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4400; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; refs: 92997f2b5d284d6f8d3734d8df2b2266
- **220.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: 293e9d6a30104f4396dcf144c3b6a4fb
- **220.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7e3e9211697645698853235af519d917
- **220.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f54b0efb19e84a568f3e4067c755e5ef
- **220.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b67adb7c817c4fbea8ce6f65a512c886
- **220.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4408; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 23 times through 224.8s; refs: 820c9775eacf4353826e74aa816cd844, 377d11cbe8204502a09c9d1e565a37f3, 2ce108a7dfc0434abfc801cd746c360b, +20 trace refs
- **220.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fcfeab6d2ea440efa8c4c3361a82be8c
- **225.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15108a0223944fab838f22e015ba0468
- **225.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9665df9069874ab69496c1c71f4127f3
- **225.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e3f6a34aea644b5b131b7f194ac90ef
- **226.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 367}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49a36a8be2ae4812b73a69496cbfa518
- **226.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 532cc6dc9cbe4223bc9bcdb3dc15fe44
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 341}, {"buttons": [], "duration_ms":; visual=unclear; refs: a13e9bf72b8949d785b62a143be2930b
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 341}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 227.8s; refs: cb9e59bd1aa64ba294f66f4b2ea7712e, 5040d49903d14857aec4d8270595422f
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: be6e44de5a4242fdaa3e9d708df7049f
- **228.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: 091a1f5ff12f48d1913e98e16c8e8dae
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: 727bffce03724cbe8310302c9e8499e6
- **230.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4600; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: c3bf42d522b440ddb9345a3bbe622fb2
- **230.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0e1ee85b93964bf69e4b15369227c10a
- **230.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fe2cac9cb10a4cf09390f6951a211e69
- **230.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 821cdf0e970a48dcb97851c3fd935089
- **230.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1510df56ae624ef7bb90ad14046a64c9
- **230.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4608; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 234.8s; refs: aa3082303a184471bdf5f63476bc1551, b13db47cd39d4afea8861d31bfa4b737, 30833b0145f643e38a3335b7ee1172d0, +20 trace refs
- **230.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 938c1ccb025a448daf52086b98b9522b
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d92d99398fd428dbf8906b682c312ea
- **235.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ada7e04d293444d4acef9b43670c4be9
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55482c56919348d69fa1ec9adb252370
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec53931fe423480f9f5cebf9425703c7
- **236.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 257e0c4ec4b141f38019a9cb36cbe996
- **237.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9685c51622c41aab31007ce6a159fd1
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bc2ddd8a9b64068bbd38eea1979295c
- **237.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0936164c1c4647f799909b5d153fb9e8
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: 286f4c5574e24d58aa730b71493fb8e2
- **239.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 371}, {"buttons": ["left"], "duratio; visual=unclear; refs: e934db9def2f4a2b8e5005deb7435634
- **239.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [816, 371], "release_at_end": false, "star; refs: b31c5103efda4785a2710665d6e3bc37
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: a913dd0098eb467ba1701570c1c29b70
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 386}, {"buttons": [], "duration_ms":; visual=unclear; refs: 844492e540d247208fc35c6aad535d3d
- **240.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4800; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 240.4s; refs: 755d2380547c4817aa5e56fe405e1298, d32f9519b05243a9bff37c2e745738af, 7241e4ebda024c13aeb862c8512b781b
- **240.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2c987beb9cf94346ab3f7b9194dff0eb
- **240.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a5dd62ae62e44a3a84cdb09c23dad18f
- **240.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4812; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 22 times through 244.8s; refs: a28d85990af94f1a93381b802cb6143f, 57d2602fadcc463e8baae01d970f7f12, bcd5b34aa2354c1bbf4dadbaa04fd2e6, +19 trace refs
- **240.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 1200.0, "y": 500.0}; refs: 1a2b53d0d6024a21ad90ef213f3462ac
- **245.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1283, "y": 422}, {"buttons": [], "duration_ms"; visual=unclear; refs: 49de314fdf6d48738c370f6b5cea6dab
- **245.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4246bb1574cc47b48012dbf74c7bc014
- **245.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1234, "y": 482}, {"buttons": [], "duration_ms"; visual=unclear; refs: d5005d0546134126a1f8449ff4ae093a
- **246.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1220, "y": 496}, {"buttons": [], "duration_ms"; visual=unclear; refs: f40243a5cc2f445ebd54618428f60ab8
- **247.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1140, "y": 575}, {"buttons": [], "duration_ms"; visual=unclear; refs: b90ee6196c434a5aa363dd507765959d
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1128, "y": 601}, {"buttons": [], "duration_ms"; visual=unclear; refs: c7a835234e4e4756add89ce8aa5d1bfd
- **248.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1121, "y": 615}, {"buttons": [], "duration_ms"; visual=unclear; refs: b7118be70ff64e99aea39cf3554c960b
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1117, "y": 619}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9e55015fcbe043e8af1ab535e3bb22a9
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1102, "y": 634}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3134618578364395a3ce032707c9ceb6
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1099, "y": 640}, {"buttons": [], "duration_ms"; visual=unclear; refs: fe70ee11a3e841d08038d3fa70625aca
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1095, "y": 648}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2fd6267aad424eb385fcc9b0bfbbb1aa
- **250.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5004; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 255.0s; refs: 7c7b50a6f4424de4972f18ead3bfb71a, ad42484164ad494cae8947e8d8955ba9, f8887319c40c4de298d62cba91403238, +22 trace refs
- **250.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 6148046911994a7fa28c22f1146bac01
- **250.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a4b20de453574c25b23a94bef18f13b2
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1084, "y": 673}, {"buttons": [], "duration_ms"; visual=unclear; refs: 21472702835745f195679f1481492d52
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5029804b547749a8899ef3fd4c882991
- **255.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1077, "y": 690}, {"buttons": [], "duration_ms"; visual=unclear; refs: acd33f32cdaa4f9799f6339bcdf6b3af
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1070, "y": 714}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0653b0eb45aa43f48376d6d2dcfb2450
- **256.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1060, "y": 724}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1a90df407361464ab8a86c6d742d4c76
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1052, "y": 734}, {"buttons": [], "duration_ms"; visual=unclear; refs: fb06725c87a54adb935e6e2c1d03f0fe
- **257.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1041, "y": 741}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1da8dc068e5548fca7b111b25c04011b
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1037, "y": 744}, {"buttons": [], "duration_ms"; visual=unclear; refs: acdb9c1654f1486d83cd866411628312
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1020, "y": 755}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 259.4s; refs: dd607dd365444297b8f07e5f3b31a3c8, 87ee8b93276f4a68b3727b0687811837
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1008, "y": 790}, {"buttons": [], "duration_ms"; visual=unclear; refs: 96f2ad658cf24f81a66d41231d6a6557
- **260.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 260.4s; refs: 5ec0638177bd474fb412b6b0de7143e5, 6da0165d0a9d40c1995b9863357f7da4
- **260.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 5208}; refs: 3f11875533804f0598b8b467805c2549
- **260.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: c4a4d9fb37104c44a38b9806877d9aa8
- **260.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5db16061ca8475e81b77f50c9bb900e
- **260.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e4f5cc7aa5342db8acb97b2d076e6a5
- **260.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 894c2ab6b7a34bccb15172705cf9d384
- **260.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5216; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a86b0282e19949d9a6b9c5d1fb6c9779
- **261.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de88d204878645059d8d996df4fd3c92
- **261.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5220; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fcf1bc5eb824be38ec63bb5c9e9d092
- **261.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01f019d09bf14352aba95a13035f8b3a
- **261.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5224; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 265.0s; refs: 5346eaba43a2482c96f22075e0a91273, e17494ef12884d3a94a6380ad1a5632a, 30eb599f4a2f491eac7f7e9f7b360f8e, +17 trace refs
- **261.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a740b85f251a4d34bbfb1fd819c810c2
- **261.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e6549de1a5134517a73911d39e6780b5
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 942, "y": 989}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8820da5027b44b458fa644b603c81a54
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 812a09bb50234f78aab7c1ca26160b58
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 942, "y": 989}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd5e98025e9443e5835fddcd6c8a1002
- **266.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 942, "y": 989}, {"buttons": ["left"], "duratio; visual=unclear; refs: 8f9dfae73a184e24939c919e7f94ee68
- **267.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [942, 989], "release_at_end": false, "star; refs: d481d3b9d8b34e5faf91dc3a19d9f3d5
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 942, "y": 989}, {"buttons": [], "duratio; visual=unclear; refs: ca2dacb733014a0db5fe4f32ae9d10d7
- **267.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 942, "y": 989}, {"buttons": [], "duration_ms":; visual=unclear; refs: 344b233086f2405e8c3ace2b03a5de56
- **268.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 946, "y": 983}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72e3764894554d50a51e3bb56cf5fbc8
- **268.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 957, "y": 961}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f76a711cc4741a589ff94938d69e2c2
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 957, "y": 960}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f6ce9a084ed47bdbb7075ddfebad44f
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 957, "y": 960}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 269.6s; refs: f8643ff289ff40d4acb4f91d0fa25ac0, 342d4340d1ef4fd9865310a87b4578ae
- **270.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 965, "y": 957}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d2d45564d964ee3a1d103a29d715431
- **270.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5408; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 3 times through 270.8s; refs: 34739b6503674050adc43caced678687, 4ce43366a76a4ac3b86fa29267af5534, 2d9812459a8646b7a379c49dd54e6fee
- **270.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 70b12192ffb649ac875c52938309171e
- **270.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d01798703446478fb3c76ebc7a0cdd99
- **271.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5420; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 22 times through 275.2s; refs: b6c80d325fe94fb192b214becb829fdf, ce163ad9ae954983b8515506790cf3b9, d7bb57d1f9af4b04a05881b5216ce504, +19 trace refs
- **271.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 850.0}; refs: 664bc31a17474fa5aab33afb3b5c92b2
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 849}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1dd5810ed5e4cc694f16aaff57830cc
- **276.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: de699c2385cc48c9abdc7bff1efaca1c
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 849}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 276.4s; refs: 956377c2f9ad41e39e350076b4a16cb8, 2a4b7d15ffdd45acb8732fb21ec3fcef
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 870}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55ece64c59d14eacac47653633405418
- **278.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 903}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc9ca4ea4e3f41d19e42b4c37769587d
- **278.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 920}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73181b5bb890453296d13297347e5d45
- **278.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 919}, {"buttons": [], "duration_ms":; visual=unclear; refs: 366716913bae4f7bbc5dbf2aed2b8e73
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 919}, {"buttons": [], "duration_ms":; visual=unclear; refs: 917b2358a6a04ab1bf86b62b99e64b20
- **279.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [747, 919], "release_at_end": false, "star; refs: 19a279e3b2af4db8913cf561d34c203b
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5592; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 747, "y": 919}, {"buttons": ["left"], "d; visual=unclear; refs: 677634d6089040cea28728fc5314950f
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 919}, {"buttons": [], "duration_ms":; visual=unclear; refs: b85715c420de4a5da31bf3a581320e2c
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5608; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: fb34006a85184fc3b6454c1483afe455
- **280.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: dcdb4b0d067a4fa385c0216a8b6a5420
- **280.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ee788bb7c4b84fd6aead7704059236fc
- **280.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e21181f2e8c487eb4d9be6a18d41b0d
- **280.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06aea9a1a7d64afe986a75dfded7e5a6
- **280.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5616; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 285.2s; refs: 720fde6d70d3486e9895047d08d65cd6, 3e9164904f1c46eea9b3938b19f702f8, 8b1c5c2e45a94d2fba4ea1f485836a1f, +20 trace refs
- **281.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 315ce8d66afb471990b24f6d81ac935d
- **285.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 911}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bdcccc85dc248b4963d9ccd1620241a
- **285.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ac72a681068040c1909624c776d45c60
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 882}, {"buttons": [], "duration_ms":; visual=unclear; refs: e184cc7a2a5a44e2882cca7c6840b7f1
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 868}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcf2869c222c40768c39e267ac9e3fd6
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 868}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcc6e1c1910140b98e42dc7ac34818c3
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 858}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f037634a4a5472b8086059c310333ca
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 897}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bb81e3ac5b44d8b9b9d191df9c0ce99
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 886}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e1f31e1f82a4f33925d583e6388f209
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1152, "y": 877}, {"buttons": [], "duration_ms"; visual=unclear; refs: 98e5bffcde73496f902ac5fe75647407
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 917}, {"buttons": [], "duration_ms"; visual=unclear; refs: 014182657d244d888d8bd891a8d9200f
- **290.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1170, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6a62c85abcd546e889b78560ab7e64bc
- **290.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 290.8s; refs: 6b4e36f18ad846999b4b157d5bab2078, 526a652657584f5f8e4b0deec257aa45
- **290.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["s"], "start_frame": 5816}; refs: f1b5c4a7835f42f49f38c542b59357f7
- **290.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 633e1fa9ac3449ce9bf84941f4193e16
- **291.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a9883004a1e46229f71732e8d1224e6
- **291.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5820; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c61771d88019416db0537b765fe461a8
- **291.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85b9d86f38124b68aa64e7ed08531d58
- **291.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5824; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 4cadd7c6cae648889a64ecaf1249a31f
- **291.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddaca1bb93c64822b4d3d24d15d495ca
- **291.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5828; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bed2206bc48145f993b0767a1ae63dfd
- **291.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f72dc969fd4648c5a3473a3b77fc01a0
- **291.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 8032012acd0241b9b9fdd5423ec44f14
- **291.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c21c56ca1fb6475ca98b9eebaf72e3b7
- **291.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5836; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59a096c9c64d47969065bc8bb95b12e8
- **292.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29061b27824e431d9e0162c69f188057
- **292.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5840; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 18 times through 295.4s; refs: 91b6a3d0277b40b6a43b47576eb9f746, a05685c665a044deaf318a9da86d18aa, be65b638d653496197f7dee82029846d, +15 trace refs
- **292.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 6f9affd49e4b4997975d76c2c4d022e9
- **292.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e651151b569941988beb8960dbcf7949
- **295.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5582c93751a34dcc9f3b835bf018f124
- **296.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5fbee0e80ed2452487484a1ee9ac3489
- **296.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1f59ba56112042e29afc1975df542484
- **296.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 226}, {"buttons": [], "duration_ms":; visual=unclear; refs: e922d940c4d84f3eb3a333a90e4ea02f
- **296.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 244}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf9f170dabd849fbade441e6aa95504d
- **297.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 275}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f64ae15cc534521b8b52a8380f45301
- **297.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 278}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5d861ca97474c47b46cb07825c3fea6
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e028badc8584677a13a9a5b5809d275
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5980; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 754, "y": 284}, {"buttons": ["left"], "d; visual=unclear; refs: 5d7b58ba07c64cdd9d44c6e7dce2aa5d
- **299.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [754, 284], "release_at_end": false, "star; refs: ff0c4cd9cfdd4e9882a376e048657224
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 289666262a2f437588814c8b60251fbc
- **307.12s | G4** Inputs released during interruption; refs: 1602dff544204adb96066a7a61616a71

### blarglike — lumine2-cpu_four_games_300_seed67_arbitration_01_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 88bb35d3d14e4a2190b304be19f47cb7
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4e40f696fa044dc9662233c583cc802
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cd5d6dfed70c4915b2dc48e5dcfe620b
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:16; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 1f2440ac6d9447679253a9933cc946bb
- **1.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 003f7126282548a8a8f44f4a4a04765e
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: de09f9501c8b48e8b7347939cabf6398
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 1.4s; refs: edd154f165b04d30be2c543a2b28fbdf, 8ed497331cb0496ab223fd30148a706e, 7bd5b3bb296d41d28bab63ff1acb7e58
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3a778d262324237ae4f8809ae541f09
- **1.60s | G2** Lifecycle title->active; obs=gga-1:blarglike:32; state="active"; refs: 220f845349294c78b4a84d4dd256d5fb
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 4.2s; refs: dc2c0879594d48a898e6549a73d0c7e3, e1d2f4b55580498393a75cce4e9d726f, e77726d23bfb4ff1843c0cf8623c53a7, +4 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 15a149f71e3b40b9b34176c74708ae7f
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:92; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 053b5162a18741939774ce372a57df90
- **4.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: cd0faaffdd964281a2c38f7699d414df
- **4.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 901bc40bfaf94adab9a71eef8e38792d
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b6605bd82f4b42e696e313da276b9783
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 157baaffa7c34a939dbb2be099a8bd71
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.2s; refs: 32b3c5820823408195f59c6a14cbe6a5, 5428b75a42774045a76edce798122429
- **5.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 316d9daedfaf480c88af1e6c6c4e7320
- **5.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1cf620633a4461da00d2fe638921b3f
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:108; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.6s; refs: dfd77d1774df4f6b97a717225f30c212, cb3350deb4b34ab8932545427407397c
- **5.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 33f591ce7a0a469998130cc023ce7035
- **5.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:116; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 9.4s; refs: 25986e8dceb44021a08933f69c144654, 37fa63d87cc344f1aa545987eb53ed0a, 24a206a5a3db4d8e9f3dad9145a1fa21, +16 trace refs
- **6.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ce9732dc8d85458e9735fc1ab87ae67f
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 11.6s; refs: fa0f865712a14ab88132092a05aded5a, 6e508bafe30a48d2b331c5886211b25f, 3073044624e8404aa1664f623312d885, +3 trace refs
- **10.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6a89a651a9104cc5aa34f5aa1c6e7985
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5736312820384bda99f0eed4cdd62f6f
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ec15082ae2749aea5256dcb0649c8a1
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30b34458a76d4dd6aa54e4f4fdb67b8c
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 902, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: 993a46c29d6e4028ae51455866140598
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 15.2s; refs: 2549042228d54715bffd179268e18ca1, 7b3478cc42aa4b079a3868e473edfe53
- **15.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 76fedeb73713401c80f86711a007b44e
- **15.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dd5add9ab1b14df7b79d0056f7fd347e
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.8s; refs: 28e3394ebefc45c2b84553b4f8981185, 56592225fea040f1aeeb32013af2a488, ba2119ff8c3944e494c9fee86b5de891, +20 trace refs
- **15.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4dc5c60d3ab64c2ea4ba955d52656189
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1129, "y": 487}, {"buttons": [], "duration_ms"; visual=unclear; refs: 74593c116fbf42ddb543eb44d8374aad
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 86d75888a56c4421b8d8238c628cd91c
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1153, "y": 494}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6560e7d0aee04a03982bb04aba0a31c9
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1199, "y": 488}, {"buttons": [], "duration_ms"; visual=unclear; refs: d55235bf8de14f19828dc6c5ca8dda56
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1234, "y": 488}, {"buttons": [], "duration_ms"; visual=unclear; refs: 83c95a8151614cceb872cf15bc121758
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1234, "y": 498}, {"buttons": [], "duration_ms"; visual=unclear; refs: 09e57c47934c445695a40581d6a705fe
- **22.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1233, "y": 501}, {"buttons": [], "duration_ms"; visual=unclear; refs: 331861c50e0f42108376ddca2d2dafc1
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1233, "y": 501}, {"buttons": ["left"], "durati; visual=unclear; refs: ab34b7c2d4344367a2032f6c1c67b0d0
- **22.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1233, 501], "release_at_end": false, "sta; refs: f948f48c41ff44d0bfaf57f064f594dd
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1233, "y": 501}, {"buttons": [], "duration_ms"; visual=unclear; refs: 03ad128460c34992a2c83a57225a7d34
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1219, "y": 511}, {"buttons": [], "duration_ms"; visual=unclear; refs: f7d106e795a842f08555795419b9a9ec
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1219, "y": 511}, {"buttons": [], "duration_ms"; visual=unclear; refs: ded78d13cdf64e82afd47141e550507c
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1219, "y": 511}, {"buttons": [], "duration_; visual=unclear; refs: 98d348e01d7c4c9bb5a066603c9e6b88
- **25.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [1219, 511], "release_at_end": false, "start_; refs: 35bc9413bd134f55832b4b2dfc5677a9
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: b0cf478f4443412a8a04006d9c90eb66
- **25.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 04209bd3a2f14a8994ab5c755e1225cf
- **25.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3aba6f6eac264f108c1cfe01c1fca776
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87b53d7a41fa4eda8e1070d52faf7624
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38c4cf9796e34825a47b1b02722d7cde
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 26.0s; refs: af21d3c15c0b40db84cab2a781d27490, daad4392af45425090d4f54d83159622, 7c5a2bd1f8fa476eada54df1e5d30581, +1 trace refs
- **25.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 930add32df904e62bd4882fc31c9dbfd
- **25.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 041af583abf44f169a76c434dcc3001c
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 9397ce02c7974106a13d703fbcb4ac25
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a33bf61af7d24ab2ba8d3e6d28adb009
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0fd24e5f02a044bea7e362ac928e95f4
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: 14f50d4576984ff982016c9cf8b5d53e, 2f54c500a03a49169d4028e8a52f0d9d, 622dc9b19a1e48e3809c77a70f16fdaf, +2 trace refs
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: d5a75ef910034d44836b8bf20c7e6cdf
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1219, "y": 511}, {"buttons": [], "duration_; visual=unclear; refs: 7576b9c15eb54ea3a1b3ab4fe169e4d0
- **27.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [1219, 511], "release_at_end": false, "start_; refs: cfa9da98610444f7950ec31ea70c148a
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b916f084a6f64dedb2ccc5f70487f53d
- **27.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:556; state="active"; refs: 6a24356f4cb140658a3f98ed80791c8b
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1219, "y": 511}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 30.2s; refs: ad7517a5eb9743d9b0214a02eafcac62, 5ebe0f3a3a5a4f13a97dc4991a004f4d, cb3c07f902764c5c96785daf13530c06, +4 trace refs
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1218, "y": 518}, {"buttons": [], "duration_ms"; visual=unclear; refs: db9ad8e229514b75a382f6cf6ba81c22
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1217, "y": 524}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0a9f2377661e4bef8605fed5778b4173
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: ab8e78f5cc574489b83f575c1c9942a1
- **32.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [1213, 546], "release_at_end": false, "start_; refs: 9d399d3e20d04866a740aa08e945174a
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 54b8903b929f48d5a701ec7c2fd5fc36
- **33.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2506382122504361a7451408609d8429
- **33.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 51a9b88a30cf428d800ab321c4f483cc
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 992f4b0e73534afcae48d944849af1e2
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 454a7e71b23b45ce97034f52d2c5ec9b
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 37.6s; refs: 3a58786fa709437cac7197de6cb8c6d3, d793b927ccca419fa382fb03a2d1577e, c7c110517c3644f28fc52f515c7fb401, +20 trace refs
- **33.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e9185db2652c4c568362c54ee0829e2a
- **33.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b743a86a2328495b98ec7346eda2d584
- **38.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 764, "steps": [{"button; refs: fc55429b03414c2d9eeb03b858d445a5
- **38.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fee5b292538c43599c32d160126edc1d
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 32e511c88655412686275dd36a61f6b6
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90f62975003844d2b1dd22990dbc8e6b
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 39.2s; refs: b7e26f6dcf874cacb95bea23b80f6fa9, 4d8bfb1ad335485d9056d6aa526c72c2, 462ee2ecfce04e709b3e273da1b0b18f
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; refs: 84a3bdfa77574595a5a0627331b2abab
- **40.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [1213, 546], "release_at_end": false, "start_; refs: 740dcac96b76427dba8b3915bca19f16
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 5c90ac3bc1dc4f4db11c8e286ec3ce62
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 42.6s; refs: b2378adab57d4b3a872419004e8c213c, 7b266f758f69415bbcaa19a1b3ef4db1, c5f287be3e9144b1a32e5fd7054e89ba, +2 trace refs
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 21087f3e4bb84459b38e62edf701ea24
- **43.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0b348af628e5442fba2768f1f0be5eb2
- **43.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 990bf61dd6d14f6393e51e5cd20a6334
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 589206adaf3e4f1ba78a02b8c1651232
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34830518ccd64fc6be872f03be08e96d
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:868; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 47.8s; refs: 553a92e203194f139005dc3647163028, 3358c7e74c9147d1ab153cd12c09032b, 968eda1566c3406e8e502773de47b0ce, +20 trace refs
- **43.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f9d7541bd8d34c389322a52d84e1ef02
- **43.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8399c9ea1fd40fdb74d147ea8d81c64
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; repeated 9 times through 51.2s; refs: ec011fd13d5549f8aec1623a83e73e45, 6f6ac7421c17430b80aaac5ea1e5345f, 050a663c8828431faed3d15370682b9e, +6 trace refs
- **48.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 54ee1e59c18e494a9c1cfa6a571a9751
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 2887b1f65c724dfc815e3e6a73375bb9
- **52.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [1213, 546], "release_at_end": false, "start_; refs: 7e8347d5a5404c94adadc9e22968389d
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: a1c62fdd0af840f290089e342f95d354
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: c4663fd8ecf14c688732a027abd71c05
- **53.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c8fd32ad05724c41b69850d76d01adb2
- **53.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2befb84ee81240e1857a835818d40fab
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f7d12b69b7d4cd69b38e9eab08ded73
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a7795b3adf174df8b260f398a524b8c0
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 55.4s; refs: 30ac0a357f8048409cf5a06c7130cb73, 68950bf9777b4a6ca56f53a014d84bc9, 9781935f2703429284677e4c458c766a, +7 trace refs
- **53.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: da72b3005d7a49d38f9d229f0852325d
- **53.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 415901615b2445ac963c575addaa5092
- **55.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:1112; state="success"; refs: 171126e76aa644bcaba5e2e7a8f607ae
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1112; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 30815df8c71c480aba13a16f602e36a9
- **55.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 01d10c09f2ce478cb34b240a427baa93
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1116; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 56.6s; refs: adac5e0beea74e629475b9f08997487d, 618f5c112e4a4ab89668413f07e6cdb0, 122f38e585f242c09de6af7c4e2dcf42, +2 trace refs
- **56.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1136; state="uncertain"; refs: 4c6c28cb6a21421ba26f3562a86aae45
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 58.4s; refs: 73bde3ea406241b28c42d0d4d63569b7, 7eadfafa90ab4ebb9c59dbdf128fe5fe, 01f9454fc12c420ebc2d4a6c24b1c562, +2 trace refs
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 765d3c61d50a44c8895aacb91d43cafc
- **57.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1144; state="active"; refs: 29e245e03e6646d29e93f1d2d6c9713a
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 60.6s; refs: f3e84a71ff7947a1b58f27f699d61421, a6aa3d1557644e9eba8c2eac53f9dbd0
- **60.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [1213, 546], "release_at_end": false, "start_; refs: fd9d52833d264939a8246defb9bdb5e3
- **60.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b2d5dcfa40cb4725b69cb1df0c227652
- **60.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40489964f70640f289c2d1e602547228
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: b605b0577bc742cf9ab766e28005e5d6
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; refs: 510e350c424d419d981be31561e96166
- **62.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 35491bdffd2343d388cf47f5ee563d64
- **62.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: ee04ab3da8c94d59a3543ff7d0233594
- **62.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c06ca09bf15d414888c54be7fd7b2e4e
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1244; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d4913f239bba49cab529ad3c3052eab4
- **62.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 90d1585e2e3f46f18136f516f67ee664
- **62.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 163fe09721f34d0483e61d27fd7e4667
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e498e5b6f224ce09a32597063f6907e
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d14a8dbea99749fb8640da2b2897fe1a
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1252; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 67.0s; refs: 0b3a5c49cd32492797d680756a1c9c82, 9866d6fc319246fb89561d0d1c6f38ac, 8ed3c6e8f1e745f7a2b54dcd48c40400, +20 trace refs
- **62.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 097f762f9dba4f8ca7fdb945e8b6fff0
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 68.0s; refs: 464d6b994e734c21a9f03cfa448828d1, ca2f15dd1d4542e99377e59ac2f88699
- **67.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [1213, 546], "release_at_end": false, "start_; refs: 211b040f644e41e48e85c86607e7825b
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50a2cf3d514a43bd86aa94ac3938918d
- **68.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e7dbe38afbf14f67ab50a1f7632f8605
- **68.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c125bcfa66944a7488d75aaaa6012593
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 4af95db3121247a08c86de8941bfc747
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; repeated 3 times through 69.8s; refs: 0fac3d4022584fa6947f052c2ca6bddb, 8e0f0e3fdc784d89ac4a1a52978235b2, c6c96ae0bbaf4a59a2765911e4fa39cd
- **69.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2fb3def3a12d4b7fb1cbd3d55e4584b0
- **70.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27be00ec24f04edea4299199df90028e
- **70.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fc25ec5ad41f4a159d7efdf43268c219
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: ca6b307eb9fd403b9ac482f62dab7212
- **70.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b68eb9a6d7d9415ab04049bd1a658074
- **71.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f1590c4824134847833dc7da069d144b
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 659839cd73444c75af333daef85f6f76
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f3722bef26843b2a8e4bd9ed888186b
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1213, "y": 546}, {"buttons": [], "duration_; visual=unclear; refs: 29f91bf698f54204aa3973aaec2f41a8
- **72.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1444; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 8b4bd0d9912b47539d646ee7bb79b350
- **72.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f7952fe846234178b1d3e13c123d5930
- **72.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ea349b0dce0343d59716f881b424a18c
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0b7bc528576d45ad942eb419e7659451
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de48d05bba2044479fd644f3a353bd73
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1452; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 77.0s; refs: 4ff7a21e979f496aae0a9f564a6474db, 3086c545430246dc9a700a5ba020a777, 70f9e6f44209449789d2932a0585d603, +20 trace refs
- **72.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 970fcba69cf0463c81e8c07199d99934
- **72.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ec3d9558e1d44b21a76c9254f0a7b8c2
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 78.0s; refs: d281d3bde680474eaaa7bc20c19de651, 878f100a1ff74ab4ad2dc17e3ad61a28, a7c4aac979ed4cfba6d2edfbe3adbc29
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 15e49dd7964b46e8b2400e6678c844c1
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1216, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; refs: e8519d2893564844ac467cc3b1431e98
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1227, "y": 552}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8af89b3490e4453b8a309405301ec48e
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1234, "y": 566}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1b305d15f52341349e844eeb943f44d8
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1220, "y": 581}, {"buttons": [], "duration_ms"; visual=unclear; refs: 08f24f451a9a421bafe1978faebc60b2
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1209, "y": 598}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2f11d4c53485493ea5cb26ef6e3bca76
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1209, "y": 598}, {"buttons": [], "duration_ms"; visual=unclear; refs: 244aa09663e64795b1dd8c44784b4ef3
- **80.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1209, "y": 598}, {"buttons": [], "duration_ms"; visual=unclear; refs: 277fcd5a6ab5409c913662fc30e0e0d0
- **81.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1209, 598], "release_at_end": false, "sta; refs: e66f60b923ae4e9a9af690661bde0875
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1209, "y": 598}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 82.0s; refs: 9f6e3554e93e492eb7642a81987583fe, 118c0281ca1f4ae9bee84417fecbf364, f48b3726b8ac4b28806f9856621ac213
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1648; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: bbb4424cc5614aaa86e11fc8bbd0a27e
- **82.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cf6ca03363d64fd1893abfc1041c11c6
- **82.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 513a6eb4748b4e548d5fa19e39e42875
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8457c128e844b1b94197d0b994e6047
- **82.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad940a2f92db42abbe3acb4a60b11fa0
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 83.6s; refs: 27093a21f8834f2a88b06c5eb094406b, 3b9d1611a02f41328df7cde043cda058, c9216045039049de88cb42984cb9167d, +2 trace refs
- **83.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1baa26ec216b4af392ee5d90884d4806
- **83.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1676; state="success"; refs: c6f15bd2694e46d6aa7d3fdb781556c1
- **83.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1676; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 29104ef49c2c4846b65fd014cc52c544
- **84.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1680; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 1080 times through 299.8s; refs: 15bbf8bb200c4bbdb394682e5751b2da, 863cf3728a3e4d9296aae7849bac1dbf, 11e0640e2c78409284d4b34ec616e903, +1077 trace refs
- **388.22s | G4** Inputs released during interruption; refs: d2ecfbbff29849998cd7cf49caf22742

### cavebots — lumine2-cpu_four_games_300_seed67_arbitration_01_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: e8b35be951894a1092a68673d63b72f1
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 2.4s; refs: 65d1a73bc0354a75b9fd3aa1ebc56566, f13444eb03744e018b03b507dc221a9f, 9e5105ea77354e2382300ea54c6fd177, +3 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bbd5b78bfdbd4fc5b9f9072d59e24327
- **2.80s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:56; state="active"; refs: 93c4df5b0f4c449f84979c45a42ac17a
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:56; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9e3b233f4a6243f3bc17747e0199ad33
- **3.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 615a45ec09b043d0b8249b315cb3131f
- **3.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 68f57ee26f9e4162b39bd8d930739aaf
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c58a51dd6e234ba083c10fc793afa128
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e714709cfcc4bb5a61adbc323eba421
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 78adb72392fc495fb50f3c7c1fb5fbf1
- **3.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 68}; refs: 4c09a017d7f249a595e01b3a39eb14ba
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc5462e5103448dc9f1b00dfea7b6771
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c2d149ed5d84311a7b251792790de78
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a0e2c0616e0466b81993831239dc258
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b8e676a58f174dfd9e1a1471354653c9
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88b6010b02cf41ed8567459f1c945e55
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cbb5ed9e012d4f39a61a41c379beed6f
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be85fc9f89a54b6ba0db8438c1a21e7d
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8bab53e353b1433a9353133bea1e664e
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 959e679a223a4062a2806fbe2ba161b6
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0973acadd65c47a9b7e9a7579d56d7e3
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 793f20fcf78747aaab58ed1f30655b4a
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:88; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 4.6s; refs: 4030c7dbd4f64cb480c347e7ab1fe9fa, 0fb90fc465dd46c48b9ccd4b98000c9d
- **4.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 33f5d23e9e56417f9ba209ec99ea8b02
- **4.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d93bbd4ae7844a9ca5e9376f431a448e
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 7.6s; refs: ec5b7e50295444209f3e23f08d82ebfd, b5552a7da8ac419883ad46a333939a68, d7d189bfbe1f4c62b1e3ded10e94d96a, +5 trace refs
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7a086a20e4124573ae4ee786c9f68514
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:176; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": ["left"], "d; visual=unclear; refs: 545517922e8b43899c31697fe63c20a5
- **9.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 335], "release_at_end": false, "star; refs: eac3b7f034bd455abb89213a0b75a0aa
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: c032fd282315467aa449f9fec26eda93
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 63112c0c3d3b40818b240e9f06f4c07c
- **10.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 204}; refs: 13510c64ba184af19408ef12ba70a33e
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e2da4ef16a674018bf3f298d24b2bb8f
- **10.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3114bbc1fb70444c8eb5b321cb5dc35b
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 575af5c70c464703996621b66c4e566f
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cb618752202d42b8a10ca2e6f8f7edf0
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1e1353482e049f08765396556d81677
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3747e846085e42709daade18697af55b
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0542607256a4480483068b78e1cdcc2a
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 617d4a9844b647dc8458dae440a72bad
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: f49bdd1726bd4294b975112471db0cd2
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fb2d50f4d4e494cb20847b563401ecf
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: d433184169714a999814b36357d589d5
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: b274652337ef4c5c825d3556cda8754d
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 330}, {"buttons": ["right"], "durati; visual=unclear; refs: 214c2fdf1ecd4a7190a237ef759309a2
- **14.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [835, 330], "release_at_end": false, "sta; refs: 6b64e5e6b0194ef2be314fcd27f49ae5
- **15.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 083cbd470f04403b9306b836e4e0956f
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 835, "y": 330}, {"buttons": ["right"], ; visual=unclear; refs: 517c3723074e46efac2634a1e315cf05
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 85349376fb064a4ba93877b365062076
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:308; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 6896534d4fa7409aaa02180766673ec0
- **15.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 12da12e5500d491281671c131550ce94
- **15.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: db69efb264084ef582be0b75d06f85ae
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39bc880ca5cd456fa0a45b616aa3d541
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67b9c9c6c826416ab6b6a17169d1eb5f
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: d33b6c9cfc144b8e8a1af8045b5993e4
- **16.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 320}; refs: d66e530987784196acd86eec76c3ec37
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6482b9fede24966b4a4b34a17c02173
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4715194f29904a239aec0def39ad63a1
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b66fcbd57a994fdc8de5c78894ae0a5e
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 72bce228d5d2490190d2133de8b4ba65
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ff8717a970f48e3a56e06d31b94ea6a
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af3580fe39914be4aacac2d0d1e252e1
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73fa918508584d759e958885d75cf0a6
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6123569859e40389baddf76eea5f4de
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 247770b503394051a457cdc2bfd9d07a
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35b4ba20fd56419483138f28bd75d726
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1d5e380f054a4c98a04a185ee0acbbce
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 450dcfb33d9e4a1c993ab76bcadd95ea
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 385e6ee8953d40c8b2c24f9e65f870f9
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: f520aa28d17d479480604b23b8196a18
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbd737140a1047748d17821adc23ffc4
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 21.0s; refs: da2a96fcd2684c80aca535c83ce168e1, 87b86ff987024319bc791f917ad269d3
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: 848817c99d8a4ada8bef74c1e9ae9e93
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:436; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 22.0s; refs: 45f0c884ec454895b1cb9195d651c8eb, 708a133524a146e8bd186da1ddafb18c
- **22.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3c57edd8c0fd4daab0095264513e1a40
- **22.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b089bb4a135143aaa1d9465e8f030834
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 04df60085f4145d4be5db4531958ef9a
- **22.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 448}; refs: a384018c4649443dbeafb5fed9294994
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2f3409652e6410e9923a553d4673bff
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a235ec85256449a2a16d60819b9bfee4
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6dce4b200e4446cab41d67416e90f26
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3d5dc35220c24016b01cff1e335f8feb
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d626c6c768cc43bdb3e89901e177210f
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18846424c28f4286b712f44a472faae8
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c1eac41c2b04f9aa2ace721684e18a9
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e9cde281b3b942fca325549616dbc11c
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69161c24de5349859b6169e0df0c4394
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c010fecc015b4ea2949f3fc8d3174ae8
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc643580e2a842d2904a0da6ea12c2a7
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:468; action={"params": {"hold_ms": 50, "key": "e"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 23.6s; refs: b2125a0f04f746f58f8bde654f168061, afca5d390f6b492e9c0c5dc61b8aeb1b
- **23.60s | G4** Physical input dispatched: e; action={"action": "press_key", "duration": 0.05, "key": "e"}; refs: f7b1c061e2a841b2b0fc59d71ff61aac
- **23.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5639ac1d63e7442c8c2d336f29b75bff
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 1ad89541a37a4390b7e39ed3f67440c8
- **24.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["e"], "start_frame": 480}; refs: 0e48313028734da3877fe9a84399cce0
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5dc4ffc1d6d45cf898aea331994e1e7
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae510e17b7534d889febdf3ecddd92c6
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 84c688f4388144e592b9bd6e4a9e17fe
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 8aeedb66de984a2da3b0969fdb64175b
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32c41a072c01435a91056944a78aed37
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbcd58b1404d4b7d8c1825b7d54ff709
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbc1ff6cb4df416ebb0edb55fc413407
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2a77a030ed4648fa91db87fb647b34ab
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b611de1a8c98498fab2dcbc148bbc744
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7953cd34e16408b92908ef1e8627100
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33e380544359422e94eec50ce0a56624
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:500; action={"params": {"hold_ms": 50, "key": "q"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 25.2s; refs: e43174fe3ea14299beb21f7a438addc8, 1e54a2e904354ce5b1f35ce9016fd77e
- **25.20s | G4** Physical input dispatched: q; action={"action": "press_key", "duration": 0.05, "key": "q"}; refs: b8d997a285b248bdafd515ac039bd9ec
- **25.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5eca31f05b5540dab2b371f715029b4a
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b0c84c2fc22f4117b865526a4fcee465
- **25.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["q"], "start_frame": 512}; refs: 2adc2e6fbf5c4df59957f04b9b242000
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a1a6ad1cac24bb58f5f9a5ad0aba32b
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 709d4e08d0c54d1fa89815a16a3fe646
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6933221232247ab8898a7f82a293266
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 30bfe5a82f30478797ee2f272930c887
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d78a8cdde2e42338c8981ad24972a4d
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cd2cc701e0f481bb486a7b6d5983a86
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3384f5f684a540f0891ad9787d3fafd9
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 752c0e4105c54cce8cfeff6fc8e83a27
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a4fae02007c423a9844d7b156451bdc
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 311af1c223d44bb2accdfaf66f7ece28
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9b32e8a8fc141ee8220bb3129197692
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:532; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 83f43389770f4ee28d66578c742e9a36
- **26.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 36de67cd0dd04b9a93746b3bc076e880
- **26.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c1e48e4ae84447d480419846f341bea5
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fa5a736a1a341c983ab83fffb1d75bc
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fddd1ba53f0148dbaca6f24232295b80
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bddbc6cab69443d8fe9ef1c8c461f1e
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 159eff3efc47404b8770e65c2a51d126
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 355}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3ac978f9e2b4a4c9738841bdc986df7
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97a38b89598242849eadff8259f50083
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: ceb85889155b4b68b97b84de9b715b5d
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c5175d8f7624f808293652e2da4b59b
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 746, "y": 432}, {"buttons": ["left"], "d; visual=unclear; refs: 092a141d7e7242f298f0b4de34efd5bb
- **31.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [746, 432], "release_at_end": false, "star; refs: c5eb4fe2a24b4b7ebb1274ffbe0c3a3a
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 9666b3e37e7a4837bef9be4cbdb0a466
- **32.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["r"], "start_frame": 640}; refs: 8608ed503fe24394b32c707e58eb8383
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:640; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5e7f39c8ff94f1db8a08584f178fae0
- **32.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f783a4932c964e6da6a5af80b9a930f5
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: cd0ba4e73d484087a3aba938ffea4d13
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb5718255d094385838515478580d55f
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb1e154f65fd4bd5845c8d33204a065f
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b08eb3ec0cf40d98e65e2b406bc8621
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3335c9f3f7fa4ca2b9607c1eaf137d7f
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82635def807449cea3cf24bec67f4fd0
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f55268bcf7a94eb288a2868c891ecadf
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1599e121b3c74b62b773a044f050fffe
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:660; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 33.2s; refs: e1c98f8ad9aa4d0584bb29e87a2cbb87, ba6711ad45dd4adf9288b76dba08f1e0
- **33.20s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: bac976c8dc8a4ad2ad4cfeefdb3b6164
- **33.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 502ad91fdab5409d97bb013722e865b1
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 725fff519cc842388581199d101384ee
- **33.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 672}; refs: 80b2ff1bdeb8492e8363ecc94c127d82
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73f0737543f247be93bb7fef7528938a
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cd897844773412583bfe85f3e4f1326
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f9690bb817cd497b99268db785915794
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5acc4e5c1b294aee867e2fb4579d4174
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdcaaa31f9c44b80a4175195454444a6
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce1269047a924ff1a8c851db9dcd0224
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46cc36b2aa23436a96fd8237b286e18b
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 21adb9bfc668453084c158764d5b7087
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4caf421780d4439a80b672a3570d3452
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a580284232c548d6a0c4dec76628718c
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c56e98b2981444b89e09459109041790
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:692; action={"params": {"button": "left", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 34.8s; refs: 1d2f4cd77e0741f1a1ef05fe49593caf, 423a54e794e44996b92cb8d6da8885ee
- **34.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: fff8d0ea6b934f93af2c49dcbfac297b
- **34.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1979b8f1dd884959bec955fdadf40931
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:700; action={"params": {"button": "left", "x": 800, "y": 338}, "tool": "click"}; visual=unclear; repeated 2 times through 35.2s; refs: b0d28d2e8e6d4084942d7d95b9d4b05f, 2ec81bc695a64084a7a7b18561e4dcf0
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:708; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 2 times through 35.6s; refs: c9a4c03dae38443f9e2b73c509c17ceb, 0776efaa8c0e4c56ba48b9f2e81cb441
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:716; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; repeated 2 times through 36.0s; refs: 8e3f0093709c4fbbb12218c44aa9946c, 907bf1210ab94c58b4a69a9aedabc7c0
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:724; action={"params": {"button": "left", "x": 800, "y": 765}, "tool": "click"}; visual=unclear; repeated 2 times through 36.4s; refs: 06c97a8eff014410a668ccfad1c81235, 5cfe1cd2672e499da81f5484a8e2d0e2
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:732; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 450, "y2": 450}, "tool": "drag"}; visual=unclear; repeated 2 times through 36.8s; refs: 75fef60a766249a590bb95d93969fc9f, e9b0901128ce45418cd75e71144614cc
- **36.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 450.0}; refs: afcf7e8b5de645d18f4b58e7c2f988df
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ad793ac04db41f0b8f2278c3889ce60
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8584cc424cfa4128aa7ad70d178215db
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7c46964a0e94746bbc274dd0dc91375
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fb8b04b0e6048c8ad4b2b94ac658346
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: c50cbad385dc45df917161153fcbad14
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85546fdf9eed4b6e84421384f608677f
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 41.0s; refs: edab2202765e4512841d2e669f8b0a55, 87f17fdfb099435a9f834ab9df50cc68, 55880f83970549839398ab37e1f68027
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 470}, {"buttons": ["left"], "duratio; visual=unclear; refs: 9932cf2b7ac24d9897722463c5171701
- **42.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [763, 470], "release_at_end": false, "star; refs: f56b404f75f54d4bb41439e6aa310be0
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:840; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; refs: 4d73c51fb4d54aa38e9259bfe8e49b22
- **42.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: 060ed2601b664d54ae4da7f61f752048
- **42.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0e4e72a0c667420d87fc3aca08539ffe
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 135d6a4a99b2449096980e54d5cc4d1b
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ebd4b174b0e4c1ab5b4000a5d1c7c25
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:848; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 2 times through 42.6s; refs: 08ae4786ec7145b4b6efd22bf016f57f, 366b68b8ac3f4cc6bba9c118ad5b1b95
- **42.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4297a2f9d168456e90599e582e826322
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:856; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 2 times through 43.0s; refs: 28d92405ab6d401ca358e9886880471a, 6fc765fc4d56415cac4a08aa46db4a29
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:864; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 2 times through 43.4s; refs: b2130a8d0c4e4072be8f2828f31b7828, 254481fabe6e42ac8922ac36ad67d125
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:872; action={"params": {"button": "right", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 43.8s; refs: f882ca340d3945a9b75d196abec91d27, f4cd778fbd684215bc98db8b16b5dd45
- **43.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 532cb4a56c55413c8a891c8df9657463
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:880; action={"params": {"x": 800, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.2s; refs: 950c8c8a7e50400ab8b3b34ccd0cdbad, 086952fba03e46f68fbabdb5ab016226
- **44.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 56ea33b2ffd14069887f5370bbbe7734
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:888; action={"params": {"x": 400, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.6s; refs: 6794528040094e10b8ae73e9b0959a72, c88b217c914348b3a6dfed3626147e62
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:896; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 45.0s; refs: 4054e063837f4fd6917a0a750f326e65, 6dcf3221d8b84879996f4ebc60816deb
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:904; action={"params": {"x": 800, "y": 225}, "tool": "move"}; visual=unclear; repeated 2 times through 45.4s; refs: 340c8cd8144a48deb8d5896584a220e0, 50eda36977f143f1adeea7546f3452fc
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:912; action={"params": {"x": 800, "y": 675}, "tool": "move"}; visual=unclear; repeated 7 times through 46.8s; refs: 024caf1c9b9f4e3c815eb1a82f29d51d, 1c7188c70cf2443198491f56f3d5d311, 6d461efba609411bbb82a7c7304c071d, +4 trace refs
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 49.0s; refs: 79453785efff460faadb741c7210c4d1, 47e4a426fe4c4f65b7bc63709ca0b8d2, 83a74f255f8245fbbb40b744d2e3f604, +3 trace refs
- **47.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4cee60106402476994c797a36c015e6b
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 657}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cd072ede05c4f858949933050066387
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: fae9ecf21daf441ab6fa0b1fe09f3562
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64137c9b849f4b648e179ea575dcbd3d
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 627}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a051a11ffa64822856ba33e94e6823b
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1048; action={"params": {"x": 800, "y": 675}, "tool": "move"}; visual=unclear; repeated 2 times through 52.6s; refs: bc90d4fb032c4ebd8d66dd7465d3f608, 700b56b380964834a8e0ff1563118a8f
- **52.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 675.0}; refs: 3dfcfee69d2c4192a345a04a54975bea
- **52.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: aaac804c0dc8488d8ba0db890183c2e5
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1056; action={"params": {"button": "left", "x": 800, "y": 338}, "tool": "click"}; visual=unclear; repeated 23 times through 57.2s; refs: 7a3a96d1b8954e83acbf8db7cb7bd9d6, a455cb04e3a945c4808b30809bfe0bba, d9ace4e6159e4ec893cb1713b73935c9, +20 trace refs
- **53.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 337.5}; refs: 8e00b95617aa4c42bfe6369f8e295f15
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0484487dbcf54ac2bc5275643993cc40
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fd9ba419da164ed28385a84836b887d1
- **58.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56243b9b897e4222afd0a3ae6eae925f
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 330}, {"buttons": [], "duration_ms":; visual=unclear; refs: 666cf91d24284d34acb767a13559e2fb
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 334}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbcaa11237a24514913e4cd063ba2e42
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 637ebb7b90464415b92f6c3f12658606
- **60.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0fe1109d22b3477b8bb01fcde5f6840b
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 355}, {"buttons": [], "duration_ms":; visual=unclear; refs: e26cbb73019141359e8d839c5cb029a9
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 994136479fe843afbd3ee255da68a3f9
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 370}, {"buttons": [], "duration_ms":; visual=unclear; refs: c682f9eb7af6434898e5ccaffbcd4a30
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7683fb76493411f96a889c9028fd0ae
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1248; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 62.6s; refs: 3c3a2e1889a04e32bf0101c26a22418b, cf79d5142627441297d654660f74d5fb
- **62.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4989baf9e90c4c97a787622e94999ebf
- **62.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cddc48e408b6407cb13ffc94f7e94883
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1256; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 23 times through 67.2s; refs: dd48100fe2d2449a95eec8440569f2ab, 9407c764704c4c4ca0901fb283cac36b, 3f878aa4dd1a4ab4b009e4fd12b0eaf8, +20 trace refs
- **63.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 765.0}; refs: c5677ccddda74c848bf5dcf3c7f150e9
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4adf1af656a54f74ba13ac7e0a98adb4
- **68.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 83aa27c6bfb247399e54c08482c696e9
- **68.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4d7ead218344a4cb791938e807f75e4
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0179071ac544b44b6ccdc5c345a307d
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96e9b9c8469b4ad0ac71f90d4a6487ef
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32049793e07e4cf68b6f993c1d29286d
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 436}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77249a81efa94d8c80974de1ee8d8d2f
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 816cc4ce21df4064aa9b9bf457ca3032
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 72.4s; refs: ba4e628121b247cb93d8f75eaf24ff53, 9bf0de327c274f48b95673dac4070f9e
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f8d4e6430ad64e88a163f5962b19209d
- **72.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 1456}; refs: e39addb4ae76469084295a791fb892dc
- **72.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 36af94d7fdd443caafbf05d5e2fb4e20
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d7e1bf2728b4134bfd38c1091737d07
- **73.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: efe73732671d495288d805be2940bc4f
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98f0bfe38e594236b41be74c834e2cb4
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a574726dd7a740a8a6fe097728ade44d
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e82b6e4e9b14777ad5070c50f6b2832
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 32e0e82f64644bc9b334b6a80dfde82e
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58dbfdfc78db47c3b98cf9b336866bcf
- **73.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 020e47e4a75f4bbca45b4919dc2fec15
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7276737dcd3461a91329a30718fec25
- **73.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 2068374db62b4c8180062f291c50aafc
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f38ce505ea0647398e5cc0dcf4710706
- **74.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f41dd5bd30f94b85a278e3e6945ae6ac
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fa89e6e08994d4185101d4f7621dfaa
- **74.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: ce8b3c05bb374e62909abb734215207e
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69a9f2813b894f37a17b381ac6602ce2
- **74.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 734edb37f73b41ddb5471e78b85d9069
- **74.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a77a32ef18a4409093731bcd08449a6e
- **74.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 41ce734695d54372bfc7d9a0d9cb886a
- **74.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4859d0b404914cdb8554678ed719209b
- **74.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3e2386a5b6b40edba25d7db7240cf5a
- **75.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 271b49dbc72e4cbf998df1aa3d7a6ccf
- **75.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1500; action={"params": {"button": "left", "x": 800, "y": 765}, "tool": "click"}; visual=unclear; repeated 13 times through 77.4s; refs: fdd55731ed8a4aafa352e3645eff30a6, 78f65e76736c412b87dd74be8a59d07a, 37778d9bc7c547d99bd356c251f36c4c, +10 trace refs
- **75.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 765.0}; refs: 91e115fb523f4146ae7d41c60b0627e1
- **75.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ca764f9a497b4e25ac439ee585cd1c5f
- **77.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 765}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 78.4s; refs: 89604cec6e7f42cb9a1d96354449f87f, a9a45a12b446447a831f3ad9aa3171d1
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c940ed0827b4cb8bd1f197ec4ed38cd
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 800}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40e6fdc3fe85485582132e2df237cf0f
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 816}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff95d5d886dd4da4ae20d13799649533
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 772}, {"buttons": [], "duration_ms":; visual=unclear; refs: deab514da15b4e26a07c74ca42dc4c33
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: 256d72c32bea435399021d5e4f9694a1
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4212288606124c63a699e868bcb2e604
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 534e52fe36ce4f36aef426d6f7f8439c
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1652; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 87.4s; refs: 2b173ed3dbc84af2b416d1f86d80740e, b85984406ab94b04b19be2ffaa42e73d, 64fe5287fedf49bc8f16cc788731732c, +22 trace refs
- **82.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d96807e867b64e06baeb3fb95cdd1b6c
- **82.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7a9eec9639dd4ab0bf383b6210c1c1fc
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 870, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a791f5e39a148368e6f6844e6eb1674
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 00a55e7ccd3c4f76821565a68da36a07
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28f85c14b75542adbd33ce9aa055a9e9
- **89.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: aff5654467fe44fc957e91625cbd47b9
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31a56ec319d14a878442a3dc5a24dd40
- **90.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: aefc15d4798e49df94d1f2cfb20d5f41
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 91.8s; refs: ead7ecace5484f35ae2913d59ecc6600, 24ae5cf8250649bbb26a1268acda1e14, 7ebabd6f0e364258ae6faa3d189cac91, +1 trace refs
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36c4159dc02b438687bc73b8f2c67c69
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1856; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 97.6s; refs: e32270d4a55244569252536b4c0b7971, be0449158fed4bc08c31b5218e2f8286, ba73b65c70014db3b57602de395926da, +22 trace refs
- **93.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 731b98206af74bb88267a3d230f14a02
- **93.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 37abd523e3dd4a8482ae69c1ceeb8b9a
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8544511df74d4e8f8f167feb64c6c9b5
- **98.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eaa794ea2ed1439bb0c1916e3dcaeee7
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 810, "y": 284}, {"buttons": ["left"], "d; visual=unclear; refs: 754a1a80d5bd4dd28dee96b624766855
- **99.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [780, 284], "release_at_end": false, "star; refs: fe3f68515ea141fe92dcede641894540
- **100.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 21221479f29447c2a5c1906f1da5298c
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2004; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 810, "y": 284}, {"buttons": ["left"], "d; visual=unclear; refs: d3ec5810655f42899ee0825fd2ee749b
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28a9e2b6c8e445c98b991baf08059fe0
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: a57719d733ec41b6ab13885867bb0812
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c6dee0bc7844c1dbce7550eeebaa00b
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 868, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd388332142f46a6afe6cb967ea13c6d
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2048; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 850, "y": 331}, {"buttons": ["left"], "d; visual=unclear; refs: 1557d491e3e74c4e886b1ab16d42aa51
- **102.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [768, 317], "release_at_end": false, "star; refs: 3084a595f4b64eab877a045e95ad3244
- **103.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 472ce8e3d30742ffacc1b6ca70cdfcdc
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2060; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 831, "y": 319}, {"buttons": ["left"], "d; visual=unclear; refs: 3700bb06c07b4677a9b38a7f5d8f9473
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c44331badbd4d8f8557ef1b0129e79f
- **103.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 103.4s; refs: 8e4da365cd844dfbb04c8923ae2845a4, e96aecb2904141179e00e89ef3e27ded
- **103.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 2068}; refs: 42e5435dbe914fdfa9eb1bb04e43ef4b
- **103.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: d80262b649e94166bc0533c00885a60e
- **103.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e855beb5a7c148eaa772b76b3f9c6900
- **103.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13ae4f0246ab4a2c94bd86762dbdaca9
- **103.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 789d6dc31dc04defa364dabf81c7b3f8
- **103.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ae492db90ec44d71b3d88b7a9840dad7
- **104.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce2f536de0b642dbbbf8ab40dbe50fc0
- **104.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 480fd0dd3218475e933170769d59ec96
- **104.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c5275fb205842448cc72224d09da653
- **104.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2084; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 20 times through 108.0s; refs: e26294612d5445c19ddb1bd2f32e786e, b26fda8c80a14dc5ab2d8a0c9d0581d5, 84e4a57380ec45e5952fc428c49b13c3, +17 trace refs
- **104.40s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 1200.0, "y": 450.0}; refs: fe3edda0432d4217b20edac0303215da
- **104.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 13373cc609e84049b137426c9545bf6b
- **108.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2172, "steps": [{"bu; refs: 421c3cdfa83041fa9a4b5f8a7cc83daf
- **108.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ca8a1c10b86440b49772186f46b0247a
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2172; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1125, "y": 415}, {"buttons": ["left"], "; visual=unclear; refs: 600f905b4205486cab6613316094b43d
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e03a43a947714848a1730d226d335346
- **109.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4a0034e4022d47eabcc33b82dd02f807
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2184; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1144, "y": 416}, {"buttons": ["left"], "; visual=unclear; refs: dcb7fa447224447d86bb9ef62c70e56a
- **109.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f87bdaf64e2d4ca68628c9d72fadc824
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1182, "y": 434}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4500a8373fc3433db56fa01596986696
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1207, "y": 442}, {"buttons": [], "duration_ms"; visual=unclear; refs: f3cb811d5cdd4fc1a3a4e54c4326e515
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1176, "y": 427}, {"buttons": [], "duration_ms"; visual=unclear; refs: 75f2e765f7834d699fc632c73c2f8355
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1128, "y": 411}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1d4b3db3fab4412aae4f9656d3c593ca
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1146, "y": 396}, {"buttons": [], "duration_ms"; visual=unclear; refs: ced29af098254f158b0939a86fda1667
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1216, "y": 367}, {"buttons": [], "duration_ms"; visual=unclear; refs: 83e56fbbf26c4b1e8a0472907dd3d24a
- **113.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; repeated 2 times through 113.4s; refs: 2cfafe4cd2834b11988cd1505fc3d04d, 30262469bacc4c44b458419324b6290d
- **113.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 2268}; refs: 772f2559a25b43b5ad6674e00dd92bf4
- **113.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: a4ebf5d4a37d4d0c86fc52306ab96254
- **113.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57f425ae659141c299fb96c97759627d
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a912b5563c9a4c06a4d1fb89e1d22e93
- **113.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0ab2d7f9b9741bd8deb194ef7c6dbec
- **113.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b04de381504a477b971746c0984faeee
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa38d2aae0464c5f997985882f26f619
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3d800f29c5049bca1ebcb5966602d0f
- **114.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f9cae32d4b243658b582bf734a5117e
- **114.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2284; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 20 times through 118.0s; refs: 06f087b743164773891cd10281de783c, 738601466d6146f7a164847a072ab3b6, feed493f2aee47bf927a99cfdf85486d, +17 trace refs
- **114.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: 567cb85b023a405482cd5be680ad0931
- **114.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ea72b55b24e64d37a2ffb07f849e2106
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: a54f6221e5a54e04a9d312b61360c373
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 130f0f4c6b924ac6bbc9b3482cfd27bd
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 337}, {"buttons": [], "duration_ms":; visual=unclear; refs: 119e99c0f2dc49b8aa609a1fd389ab54
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72b93f2a89e04782aa5161cc06067439
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cd84ee351134e29b574fd9822cfa06a
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: ebc40ebe29454028adb81472b158afc8
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: de9fd263bbc14607847b4417630ae6ff
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8c80ebd76fd4f7faddc3ed778427460
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: d40f8413501c45edb371beae7e20d155
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: d81fd5c63169454085ecce812bc38f78
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37d964eb63c54462973363f9aafe25e5
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 299}, {"buttons": [], "duration_ms":; visual=unclear; refs: e77de42c8f1d4b1db26adce7e5831765
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 295}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a0644b01725440fb3442d1c5a5333e6
- **123.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2468; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 11 times through 125.4s; refs: 60aa3fba031c4bfca8dd1132b10da6b4, 8833dbbc283a48f290bb6e10b3d8d99d, e4778f8c3ea84372953b6ec22a3bdfc4, +8 trace refs
- **123.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 562.5}; refs: 87db1e28c25d482b9fd189c6de6426af
- **123.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77815f1cc51a4a238c192779a3f86e3e
- **125.60s | G2** Lifecycle active->title; obs=gga-1:cavebots:2512; state="title"; refs: 52637b2b7f7f43fc91891521710e1228
- **125.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2512; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 2428ce7ed98f4536bed5e911fc03d26e
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2516; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 130.4s; refs: 15608f1746c9493d9cf910c43a7aa328, 187c58c1b9c04c5dbeeb4c99d149c943, 357b7e1a45b94e028bc2400a1b583f73, +21 trace refs
- **130.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: 995aaedefba6465287b2f8524f0d0ac9
- **131.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9d868a78358442afa6a9e77ec7ad5f3b
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 582, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: 448cbe7f93d9430dbc68f9c41e998c3d
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 563, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a6486b08bef46c68ca82e29c64fff4f
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 572, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: a659c7529b074b2495f44be60feb7821
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: 030cd5293d874b38bc7a7f2999553582
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 585, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3dace699fe8c44c9a1cc0720c857a6c8
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 563, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2faf3069d294392942f0d4f4c5d7907
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 601, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2089607e9cea4104923cd96b2c7c4957
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 589, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bb0d102169241b9bb48cce7c8fda66c
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2708; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 589, "y": 584}, {"buttons": ["left"], "d; visual=unclear; refs: 009fde61dfe4492c838d574d66f85f0b
- **135.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [589, 584], "release_at_end": false, "star; refs: 7a42ea2a75194d3e8adb851a3ec5968c
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fe73c51bec1445d947db6614f1b9ef8
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac8dbf30db9e4455a491e880deb632d7
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2728; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 665272245ec14cf2bb9e03b366132627
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2732; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 141.2s; refs: a3f047e6e96b49a5a89c27939b89ac99, b671b66cae914f5f8aae88a9b70f8c6f, 2ff8dce5643043d497c6a089b8aeab92, +21 trace refs
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: eba8cecae87e492893b7eedc0bcca068
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1631241c4b844b6585c77b0e2446ffdc
- **143.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92f4c71ba12e4430abf75c174f46da7e
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0acdac7f03b140ab98fd1556fdf74bd6
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cdc7d3bc8654394a3cecf33b08c65f7
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47ccb68076f542488e6af6ec57aafe47
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9adb4c1bc7ee46298798260d9fd7eb2f
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59dbe8a367364994aaadc5e75b33acd2
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a704fcc03f54a2184a02ef013a182ee
- **146.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: d30224472df84495a00bdd7097f3f940
- **146.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2928; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 775, "y": 419}, {"buttons": ["left"], "d; visual=unclear; refs: 6923381156e2450390d7f1704a72c197
- **146.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [775, 419], "release_at_end": false, "star; refs: 365b961e1d12462f8168aae02082d31a
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85f541e53f5c4ff8be2135dc97cd9377
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70046c0993ec45ed903ba9bde09a5fb4
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: e38340328a4748aabd6c60e84418522a
- **148.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2964; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ccbe75bf3e334ccab98e8e627e65cebe
- **148.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2968; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 153.0s; refs: 112cc87a58334375963f14fe444fc7d6, 9621133e4df44169a7c4a1743c9d0694, c6438008e1ac44efbd053ca3d5d640f2, +21 trace refs
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 618, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: e23e4e43dd2d4009b54a04bf8b029204
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb2b35cc12234528922d713ca36f00db
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d9b009bbb82405c90bcd7ca968d6e6f
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 648, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14be2c6893cd4c1b9005d02ad8824e87
- **155.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: b242ca42e1ec452798104471e2da71ab
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3124; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 8f34c83debd94f70978a1527a9a01e47
- **156.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3128; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 162.6s; refs: 92017502421045aa8812d743d5a0dbda, 067ef118aeb040c2895fc8b56453d591, 7c38916bc7e048fd86f8c773e672a2ed, +29 trace refs
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: e66eb8d399004a73a4e43f904082b6e1
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8004fcbd9bae4637885ebc74bced011e
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05a6573ad96549cea89ab7bba5ad09c5
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 617, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7365c0b9a3d408fb9c70b6238b67250
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 605, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d24caeb01f34b5c9cb2c10507c5b877
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70696642a1774eee835857a2214cd223
- **165.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3304; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 6b009f2fc8b64813a938fdf0d4765d96
- **165.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3308; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 171.6s; refs: 6be49306847e4f45825de4c58002c6de, 373fc63a7a804e12adbf43a9992888ab, 69d35e2ba721415991df86e0333c7c3b, +29 trace refs
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cc83a250cc84950832da5c9e75a5674
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9cf424601f8407fbffa5b6356333c1d
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1c1b7845e3d43be88e61275b99c18bf
- **173.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3468; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: db66a974e7b24c34bd064c504dcf7605
- **173.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3472; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 179.0s; refs: a2c12fa74bb549109dcff88310bce230, 083042d504574249b007901c0cde48ad, 4bcd68b1fe94428fa523a90e1358e710, +25 trace refs
- **173.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef418506f5364dc484dc812f5d7b9af2
- **179.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 474e7b03898c49ceac4892ec7012cc0c
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4bcc6aa233654a7bb9965c5828525dc3
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a1e7eae13f9456e90ebaf5cee1ac496
- **180.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 618, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6206b1e0eba4431da93be0a4ab3b30b5
- **180.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 606, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36ebd80dfa09453696e6a4601be15a5f
- **181.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4fd36c6259d4c62bf31b6bad033147d
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 583, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48bfa34f30e64d9381433847b4fd1b99
- **182.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 552}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23cad5b57c67491da62991744d0d9ba2
- **182.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0f628c1f1fe471eb847cba5204f85cc
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3656; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ee04ac500cfe4435a7b82f7d45cf999a
- **183.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3660; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 187.6s; refs: 7a34071eb2d94da7a132e1f46e3ee611, 74e9c8f312a04dab9e066c8612e952e6, a25e416c009f4c06a607b346f2a97bbb, +21 trace refs
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 544}, {"buttons": ["left"], "duratio; visual=unclear; refs: fcc067cef6344a1aa777d61e65aea161
- **188.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [577, 544], "release_at_end": false, "star; refs: 640bd4d6a35046439b60094cc7845678
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1cabf3c3fe5438aa7e6e00ae059d72f
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 582, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 81319b4ee3874b4e90a5d0a347df5255
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 603, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9189904764b42fdbaa329776dee0441
- **190.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 611, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4d9cd28a6e7427a9473ceb2d58e5420
- **190.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3804; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ed73faa7dcf34143b26f94f7ce336bac
- **190.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3808; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 195.0s; refs: 818f58af09604b7ebcb3dc037f98d0e0, ea1195d4b9eb45f188ef220dc268e066, a97eb957f41e4de486e47f5ff1cc517b, +21 trace refs
- **195.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 196.2s; refs: fb8422c42dc544e3bed1c1541808e13a, af7521b8b84e415385f6bc44a22a7e7e
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 626, "y": 555}, {"buttons": [], "duration_ms":; visual=unclear; refs: eb0f88b5e8844f2b9f49130a9465b61a
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4840ff968e34ca98904850f001ba80d
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 576, "y": 612}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13b33918d2d44b409fdadd510875782b
- **197.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 574, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a934f802ba940eabfe2d34e26580aa5
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 593, "y": 643}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6edb91b4586f44be89ae470d7f3ddf3b
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3972; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: fc6be2ca6dcd48f2ace6fb55f9e35b0a
- **198.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3976; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 203.4s; refs: 585b646e33d045439e786fa2e9b16491, ed1ebeffbc374dc187f0645ca1c8797a, f0da9ba93a72477c806f03a93651a723, +21 trace refs
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 657, "y": 697}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9af98cdcc0b44c99b14d40448cb874a
- **204.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 639, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90b2f6d4a53547229e0deb199f0355f1
- **204.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8e13da7d91594c4899582e87f4f2a71a
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39bfb7adad1e43649d18efcbe4b39c89
- **205.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4104; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: eb202f3673dd4a3892843df4284435b0
- **205.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 210.8s; refs: 034350e74b774176b15e994a393a98ce, 7016343568e84811834d66946e040a1d, c2fae650bef94eeda44a04c2c4e37ef5, +25 trace refs
- **205.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9f275db0c3a42eeb2bf34f4d97ab338
- **211.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4220; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 637, "y": 689}, {"buttons": ["left"], "d; visual=unclear; refs: 6380f28b17b541779a1bb9a277fe969e
- **211.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [637, 689], "release_at_end": false, "star; refs: cced8e51b0b64d8a9377659ceb30dde9
- **211.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72d56134bfd44f9daa031448ebd9e130
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 637, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 211.8s; refs: 5b1566fb8bfa40c38cd412e89c72ea84, fe25bb0d1d17415f9e9376c50e174dc8
- **212.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b50b7a0c2504b90832250503e8644c0
- **213.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e0515c22a92496da6ddf0f43e28f951
- **213.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 660, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8593fb8523e4c2f8f16b054f484b7e7
- **214.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57d925e1603241d89d19cd147255b324
- **214.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: f01972607adf4eec8b65ffc256060314
- **214.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 649, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: cef46e05f95d49c8b3dc6840098f5e82
- **215.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 649, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 215.6s; refs: fe5b727eaa9c4e7aa14b570db0855936, 8080dbb6bd5245aeaba4e7a7840436c4
- **216.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0eb08eb42c840ed9dd1dc9b2bbdada4
- **216.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b84722d839b4946a47d0808646e462f
- **216.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 690}, {"buttons": [], "duration_ms":; visual=unclear; refs: e92c20fa8a9f4d88a27a7709c0cd2c96
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: abf17c91a6fd4813b168730d2a308e4f
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 702}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4dfacac42f81414ca17425b62d3a0629
- **218.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: de49d9bb6f0948bca84741c8226fff2d
- **219.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf13eab6190444f4ba8f645367d1d0fd
- **220.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 643, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: db74803d1ca54646a81c08da2adf93fa
- **220.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc40866bc60c4c54a536a676289b5321
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: a074926f4d25486099ee8a9074097c4a
- **221.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [619, 686], "release_at_end": false, "star; refs: 18a4592777fd4191bd4c09c9e920591c
- **221.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 619, "y": 686}, {"buttons": [], "duratio; visual=unclear; refs: 063a3d0e713e40ec8c2761c77cb8f734
- **222.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 618, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4b060ea591b4163830baf2853cf6e8c
- **222.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4448; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 7e7d83fe28de476abb5efad26805e738
- **222.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4452; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 228.0s; refs: dea41e5558f34643b1ee8e3480186778, 6dd7fd6e8d924473a6a5c2fd453ce552, 6d9014ed038c415683ba0359ccfb42e6, +25 trace refs
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7328687498344e95b75f8a129ba8c38d
- **228.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89ecf69e2cbb405b9816aa4c27452442
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 663}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7390140562ff470d9a157b75e89d6f34
- **229.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 675, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc76b0947fb74247ae77b7d032fde2fc
- **229.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb87b5ef839d47ac922d352594bffa2a
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 668}, {"buttons": ["left"], "duratio; visual=unclear; refs: 9163199fcdaf4ad4b784fe92c88e796e
- **230.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [683, 668], "release_at_end": false, "star; refs: 964d92c2ebba4b05a1cf4b275ac4ffd2
- **230.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 683, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 231.6s; refs: cec985019cd74e9caef80798a86053f2, c2146e231c934ee79483e2d9f7e1cfe9, 4eefc64c92644946a3cdedfcf2379675
- **233.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52e70a0226da46dcb3e614727a734bfd
- **233.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: d300cf65d3f041dda271a670f9dcd097
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 695, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6f38b3764774d709d08294c840333fc
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbde44abb6a842bbb0addb8bb7f5835f
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fad5d012b3042dcb9dd5671b6de1890
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9668d71f0cc4babb37dad1ec0cc57f4
- **235.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [700, 686], "release_at_end": false, "star; refs: afd6d8b4c9bf4c51b9a47ba4d5769228
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: aeb20250ce1b4808bf0f8a3a9ba1f2cb
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4716; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d6316a37f9cf4f9da02c6deb52c8e86d
- **236.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4720; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 241.4s; refs: a8a926e555524db5a978332da9eeda51, 039c3da9cb124fe486340e0ec774de34, 5152adf596a04cafb81dc10c7c64e701, +25 trace refs
- **236.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d95ffebf611648da9482ba623321749a
- **241.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 242.0s; refs: 354053fd16614f11b391395dbc22187e, 2c7f87b2d05f4f79ac11a70d39635e2c
- **242.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6bb1999fb6a6479db1a7fdd8a734482d
- **242.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4eabf6ff9fe74d8f977308f1015ec896
- **242.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 243.6s; refs: 01e83d5432354abb809ecceb2a056267, 5e088d4f53374b0090885e94760eeb91, 2a4096efc6644f83b0becfebb05acd2a
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 687}, {"buttons": [], "duration_ms":; visual=unclear; refs: 341a4717e3924112956d7143096e299a
- **245.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 556, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3fe806ea205451b881f272b2d922f75
- **245.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 594, "y": 724}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd99052ecd314c65814a1a1b87a98df4
- **246.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: be0c8a6082184dedb0e6d56e3b1241d4
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 723}, {"buttons": ["left"], "duratio; visual=unclear; refs: 925b39b55d4842b197910efbf2001062
- **247.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [599, 723], "release_at_end": false, "star; refs: 06c94f4c7d904fffbd99f08bfdb0078e
- **247.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f7137b35c1e46b88edf306ac324a424
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4948; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 39d5866ea5e44c148651a986084ad9d0
- **247.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4952; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 253.0s; refs: bf47963a9c814207b8b9323f2af484d0, 2e84eab4617847f4a97839d4c0516bbb, 979b668deae74c94aeabc6ebfb63f89f, +25 trace refs
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 765bb6368749456894207a8b2479f87d
- **253.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 599, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2fd36077db5345af860f12590ba85c79
- **253.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [599, 723], "release_at_end": false, "star; refs: 648ea7e380384905893a0d3dfe6362fa
- **253.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60965cf978b547de999564f378816b0d
- **254.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae5d38adb5b040aabc6dbdad5db97dab
- **254.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 599, "y": 722}, {"buttons": ["left"], "d; visual=unclear; refs: dc1e8350e08e4be4921be7297cd67b77
- **254.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cc077385ac14302a107ace1fd7f9888
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 712}, {"buttons": [], "duration_ms":; visual=unclear; refs: d36f901cc2804799881421abd5b12284
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 722}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4ed146ae218486f8a4d283ee48e39a2
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: b03c3dd21426439f9947d1a2e2d03129
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 255.8s; refs: 056c6b920b234e6bbd3f289c7d99e5d3, d998b6e175e64717bc28b3e82d563bbe
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 723}, {"buttons": ["left"], "duratio; visual=unclear; refs: b8664d307de5419eb0b59ab99636de7c
- **256.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [597, 723], "release_at_end": false, "star; refs: 305a9ca1368f4b09878ab4f53b5dacfe
- **256.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5132; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 46cb455b4d2840459f71fbf4e68d8c9d
- **256.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5136; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 262.2s; refs: a2a61900bfb74d0397e4da9489be1752, 97097709d6cd469abb7f3f42e3543076, b8d2e0489c6144cb8d85572a0a398c6d, +25 trace refs
- **257.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4b6f4c6b42247f8972b4181350e5807
- **262.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 597, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3510ae88fc344f092535e26bbd5b3e4
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c50c2a903f2b4aec835b4692130986d0
- **264.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4381014c3c5749aeaac8ec0eae00e2bc
- **264.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f28171137564974b3017ca7a706e00c
- **265.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: 989e4a6440f44340b958775deebc9def
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 568, "y": 635}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0baa1f73ae5f4489bd57dc97d72de18d
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7eda0a775c9d4fdf9502f58bcd974c95
- **266.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5324; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 3cb67953dd3544509d3419e8c4c15933
- **266.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5328; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 271.8s; refs: 7b26f352a2a24046aa6a170b5722631e, 46b4793298994ebf8227deedab97beea, 8033464acba641038ac16e4bcba0cfc3, +25 trace refs
- **272.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 621}, {"buttons": ["left"], "duratio; visual=unclear; refs: cf61b21c198d4ed29498108f74942c0b
- **272.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [748, 621], "release_at_end": false, "star; refs: bde0523660fb4f4ba4a96bb1e75eaa15
- **272.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: e318441bf32b474596296ae1b9f5cba8
- **273.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23cbff50451f4217bde101bcc1865b5d
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e9cdeb8236c4ff8be6054a84ef1ecd2
- **274.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: b41e890d44644090ba779dbbf399dae1
- **274.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [777, 632], "release_at_end": false, "star; refs: b358f8477f7a4751a4157b7ca1b2b6ab
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 076438cfe0594a77bcc61bc23b745b4e
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b14c50e89ae437da57ca35d288fa022
- **275.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24ae566c8ba84a6086c25cc19669d042
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5520; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 758, "y": 639}, {"buttons": ["left"], "d; visual=unclear; refs: aef90d3381d44558b726623bc9cae76c
- **276.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [766, 643], "release_at_end": false, "star; refs: d88886f18abe4c89ba5b24edf31d5759
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 648}, {"buttons": [], "duration_ms":; visual=unclear; refs: 116ebb15c1594bb4850162619c54e460
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 649}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8f3b6f29a2843c8b74bc32243a7d424
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ca4c9c1bc374dd3b9da890b492a49a0
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c61d9aec0ee438ab54f81f94e6e56b0
- **279.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: a365fea7af73476fb12634ed82d2b46a
- **279.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffa3e9e3bd9f4b8782ed25c3433ff2c8
- **279.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1edf28596b974874a189dfc00ce63967
- **280.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5604; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: beac3fe481b441c0af1a4be94eff8565
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5608; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 285.8s; refs: 1f7b9e6caac947a4a244f27c6fee594d, db4da3f06ac5459aa82f0285c478afdf, 5c90fc4cd9aa4d69bac20d2f4019cb10, +25 trace refs
- **286.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 801}, {"buttons": [], "duration_ms":; visual=unclear; refs: c646109ec4364759a4e566e84f468c9a
- **286.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 816}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97581d722e604926aaa1ea4e8406b497
- **286.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 818}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5440a9e303ef44589c7e7c8d80c27e60
- **287.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 818}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63cbbd8786914438812d98c09833b00f
- **287.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5752; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d447f7d629b04939b399929deabbcf02
- **287.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5756; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 294.0s; refs: fad5343db8d64d2c8d1802cea433439a, 8d71f7fb04f643138825de3f4b81dc92, bad19a381d0b40c2a24ad8244c2b9ddf, +29 trace refs
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 746, "y": 818}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f9906c96f89445fb33cc076028e70fc
- **295.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5908; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 748, "y": 819}, {"buttons": [], "duratio; visual=unclear; refs: 31221b2968c54ea1a2038d261584ebc7
- **295.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [756, 823], "release_at_end": false, "star; refs: 2354274ca84f44a6afd3a0c45421503b
- **295.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 825}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1071785715c7498fab000e0bd0f5ad72
- **296.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f14972cb4be2498aa0f7dc4b363cb4ba
- **296.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 844}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b376631250c4a82a88caac9f678fcf2
- **297.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 66d117b9918e42cb961c1e3683308e82
- **297.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5944; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 754394f2a6134e9baeacd3dab39033df
- **297.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5948; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 13 times through 299.8s; refs: 5a098c3eecd3434ca59130a5fbdf49fa, 918c04c193af4de983d5c68462db4dac, caded82e3d5649308c9a3d7632ad5f75, +10 trace refs
- **307.11s | G4** Inputs released during interruption; refs: be9cff31168e47f28befb3d12f26d40b

### off_line — lumine2-cpu_four_games_300_seed67_arbitration_01_r01_04_off_line_off_line

- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:off_line:8; state="title"; refs: bdaca1d5576d4250ae5947e8531d23c7
- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c753235cfcb4378bbe98c45f877c76a
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3af49d3bd8f149208412ca9f55493576
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 218522ebaa704ab985e2fcd8340c1555
- **1.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 81483c56146c42e8b3f30f740ad50e1d
- **1.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9c270277622f4ef38d819f3df54740db
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 1.8s; refs: 8b97fc59c988424e9c1da7771c640598, bb35ca5a9f4746c296855c6fbaf00ac4, ef545685fd674c06bfa80c1f0d0fbec2, +1 trace refs
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8aee271ed484d8a993470a7c8a944e1
- **2.00s | G2** Lifecycle title->active; obs=gga-1:off_line:40; state="active"; refs: 8e3d08f202794a26b05cc00d43454703
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: d14196e392064d3f9b2d133140a2e99b, 2b298f9a1e8e4ce49dcdf65ef7f19440
- **2.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fe6ec055d7dc4fedb92b530d0e6e1a7e
- **2.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 83e03b305f8a4e2b80236ed1d655a1d5
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 508641e5fa62488184a51ad0876206d6
- **2.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 52}; refs: 2d324ba1b37b46108c624ba25ea14dd5
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5db252ca152a4035b0422b64b07b855b
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64039a33d3e4402298517e50e52c7849
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dd8da491b85a4e4ea83cfb2b3de0affc
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c97287d3474a42ac83cf9cb6e99ed8be
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b2224fa040b43c8ae17e36a5e93ef13
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9775858192054b49b24889e8a94cb420
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6afbee9ffc64857a66e0939450c13d4
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 167ccf4a265a4b3d99e7aeb75ec19da4
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d14cc05eb7a4b7eae7df543196f3603
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b112db5a80414d7c92f66b7abe4c4a9b
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5f489e294604c44b8858503d800a94c
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.8s; refs: 660f5c411ff24b3cbbb7dae31e9d404d, ba14aafe2503479c86bd4a0c428e162d
- **3.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 65fa20ff9ac24f478ede3498d582f8dd
- **3.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 51d3567293314481aaa70a063184b1fb
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a40a9406e66049bc8b573b3e37e43953
- **4.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 84}; refs: c651eb603c3647a08e3ab39cde90243a
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d5e79ed994d42f8b0b04539082bcfbb
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 569570a929fc43c3aeda818f8ec6cde3
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b0b3a81f8a441299496ac5f2e4f6d54
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c42acc9752c740e4a26379a151f47c80
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0005a77728a248e89c6f60440fb7285f
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 862767b70091466ab827184ac5e16d3d
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6056fb917da74879aec9c58bc1d9128e
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ce8dff8fb2de400a9d8f09902ae6bf3a
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4cc5ade0bfa4600b6b00466e7afda39
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7776a4669fb4425aa3b3bd268ad57bd
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e155fa676ebd4e3e9e20d7b2c8a0f00d
- **5.20s | G2** Lifecycle active->title; obs=gga-1:off_line:104; state="title"; refs: f84400c5007e4c8cb98daf7df8fa4076
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ee2f995d23834655b8bfec9d6096bafc
- **5.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: bf0ded864de9409c90c805ac128a8cba
- **5.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9669c8839dcd49669d366f214319411c
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 6.2s; refs: 3789bc60f80a4ffaa1118fb6cf661eff, a4f3a6bc49ff4bbb835dbf3c02a912be, 943df4afadca46b6afd2e7c446fe2af6, +2 trace refs
- **6.40s | G2** Lifecycle title->active; obs=gga-1:off_line:128; state="active"; refs: 885d3bbab989497cbe9407c566dc82ce
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 6.6s; refs: 2029dfd47c244a5f8ac75ca91f153101, 538d8bfe339b45eeb47e5e5ebae15f6d
- **6.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c5ab181614e742ec8cbdf00194669a2e
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: a8331dd5b32a4dc29631d7fac0547908
- **7.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 140}; refs: 129e57047f2c4e6ab78811f7a6912ca7
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d05eb94ce2b0490281ffed8f01ca0ba6
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 9.2s; refs: 22ca686c4f074deb939a9a55cca69176, e0008cb8c08341ad989b8bd3181afec8, dabc296c1d2740da9cf49d3b552f5c58, +9 trace refs
- **9.40s | G2** Lifecycle active->title; obs=gga-1:off_line:188; state="title"; refs: ab8ce83d6b4847178d8a3aa98a62b7ed
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 820e0d0f183446ebaf33dd6b94384963
- **9.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7502d13edf1243d9b8221747cc8bca1a
- **9.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8f50a52a9dc64c03840a5d48771fbd8f
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 10.4s; refs: a9227241d89c436d8d8380be245a3807, beed33cb6297433ea3f1e5d47bce8a23, 157c8f1722c7441db14cd013d6537e3f, +2 trace refs
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae8c669bfc814122827afe5f58b40c08
- **10.60s | G2** Lifecycle title->active; obs=gga-1:off_line:212; state="active"; refs: 0e3cbf59e1684efebc1bac9a652f36c1
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 11.8s; refs: dd130724617d44e4948e70214781fa1a, 84bcb20964244a75b212533aa3b2df9b, 57c4a8b1dd824552b3cd6f7fbaaed775
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 83b0f4e74bc84135bb4d3e67568d2ff9
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 66bf2cc265934fc9b3f069b94a253cbe
- **12.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: e6cf41ebfec84d66ae9d8a1b2f8016dc
- **12.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f860de8980f74479a9a7a23dcbff95da
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dab00068edf4c6fbabf59831c94b121
- **12.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a76e4a73bec4ecab60f6435f8ff0b7a
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 95792af7bc9b4d8c968ef20a94991ee2
- **12.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 252}; refs: 9edcad89a70e45af83da6300946cefa0
- **12.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db02440c091240398232eecfd36a1a01
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42587de36ce9474d9019193a86ad811b
- **12.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 296d3fa2221e442c911f339aa410d939
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: cacd0def623840b5b9f002ef24b41189
- **13.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ec13b054cd14df38bb79e715aa7e684
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94173e6cff4e4f85b681cc7c9ea619b5
- **13.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73f3dbd98b204a5a82eb0aaff87fc306
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 81180d497d404e5f9f5ec1183fe80254
- **13.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3710cf4a75184afb8ddc14c01aa013f7
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9aed82e7247b4f9196cc25c622d5dfbc
- **13.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38fcaffa71914356abafc837c73d6e90
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3bb99ccfcf3440a6b5530a0fb0b60d72
- **13.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7956e2b45e7e40d6aef016cac104f36e
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d92e9d43a6846918e7938ed57a67d4c
- **14.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a303421d0e1243898644671a2e45c473
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: eea45739068c4d4ab60f908d73b93746
- **14.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb34dc62a659498c8cc2560c0745da5f
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cece658ef1644e2bf41f9b50ff30b71
- **14.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c747895bb1d4a0aa8a9154a569f29da
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: a03f64e4b46144feb8affe587dae728e
- **14.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fbabb38983742c8a129b330e16b3e83
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84a629adec0b4f17a9e7bbad8d974f3e
- **14.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fda110b14b2f4201bc3a2467dc0eccb2
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d14865955aba41b584d440ce790ed859
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc1acd42c42442c4b933f7da40cf098c
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aff3ba8b8d96465fa1005b693e33e031
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffca014916d34777b567bd76af4c11b9
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d547353bc84c456db3f1ea0c63522769
- **15.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a9dd62270884a1ab64e1b61ad9a2d0e
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d4258dd39aa4c9ba950085f94730876
- **15.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07f8cc1cdea84c9b83396834fa9506aa
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: eac1074e958d48ce8c4659892f33f8b6
- **15.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b43816a1b7504a8a8295d50d27cbe6ac
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1a91a1a13a54c72880264ed3021d69e
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4ba66d8785d48cc9d861fd8f82bf8d3
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 298f77cf583b4f329785882c919ba352
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f1041012c30429cbe74853143cff62f
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e227fa240c8c466f8c29c1012510cad7
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5bf4d691c3cc478c97dd29323a8f8f8a
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1a29899295114253b400c72fcf8b201b
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d1d4450f65e426198311129016d09cb
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7381f7d2453147d59cc7b5a5710d90a1
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fa8e2399ce948f6b355f243d01f315a
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5f92c906c8a44026aa419fef1c0c811b
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 363c175663e14e7b8f3440ee4082dc1a
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 17.4s; refs: 985d6d90e08e495cb9b41a982f8c705e, 80a1a4eb418447bc80368f47a6d7d30e, 7e29a570ae8d4ee49955623674134507
- **17.60s | G2** Lifecycle active->title; obs=gga-1:off_line:352; state="title"; refs: 416570e607fa44428c8c39e1faf30dbb
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: db423e1ea91e45d18b33d8cf6fc99f23
- **17.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ec1eb2b3d655478eae46dea5bc9fee7a
- **17.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1cf91d3fbf8d426aa964523bf9ac43da
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 18.6s; refs: c2910f88c66b4d718a971f534826e586, 41d7e1f2329045a99d0cee2f045c5356, 9da0a37afe944d8ba6e43291c201f672, +2 trace refs
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 314b579cccb34bd0b4f68a25376ddc19
- **18.80s | G2** Lifecycle title->active; obs=gga-1:off_line:376; state="active"; refs: 163acc7b7634437b85c923f16a47dd76
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 20.4s; refs: a5eaaca8730d49cd961fae3f1843665d, 081c3b8e980c451184c6244e899fc9b0, 2208fd40b4ce4adfa1b7490134343970, +6 trace refs
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5e728deda8ca4a01ac0ac9aeee6f66f9
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f29f74c4740b4e44a0df1eff674090dc
- **21.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 5f66c34a75e44a309b2a31236a1156ed
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 21.6s; refs: 450039c2fc9047eb80093d81423cc3e1, 09649cbd645f4c80abefce0ad59c90f1
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2956fe5198824b2b9e95ffc5045ef19a
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: be0eb4bcf4a647fda10f14938d70ad2a
- **22.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 444}; refs: a635d195565041749833963cf8466322
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0afc0f6f04254a0dbd57be33a83e47da
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bb0003e8734496392eca323e917d8f0
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 6307b80d6f2f4b76bcab95b91a21b3e6
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0aab2b91d72491ab1f38853bc14583d
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c205d98e3c6940b6a362df3d50ca7182
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d604fc1e7684d998c91df77750912ae
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: ca026dfb6beb48099ac2300fab0b9bb2
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d9445a4fc004278aca6479de0a8390a
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 56e67ce3433c4ff1b806903a236e50cb
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 33737ea7c9d64d59bf16573a506c9cdf
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: da52f9a72c7346e39c355f13c9189dfb
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87f6e17fa44f440c8dd87a11dfb774e7
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db1d034f328640a48c23c65131e37dfa
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 62b395cc13fd4e419aaccf711bb9e7f7
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 99349e91700d4a81a83860a89fd6390f
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2677ef8ef2354ea9b889aedd1b6171bb
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d1ab0919618434ca95cc12f5e56c574
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b49c8d21dd264f6da52ee8bf60f11a1b
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4ad348a85a2645bc90c0182cf7b99d38
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2830b67d7c80402d9ac7e61488000bd7
- **24.20s | G2** Lifecycle active->title; obs=gga-1:off_line:484; state="title"; refs: a45ac6ba9bd244ea8e79d00f4aee73f3
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8220b93bcf7142d5951fda2a7ac91867
- **24.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a5d621f5c08c455988a7bfbec930d660
- **24.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 95fe2b348b6c49558444990ab3ee2b50
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 25.2s; refs: 48afd17069f04555bc90356cd1e81b6a, e110c2e66f004b5da5ff94b72c63c629, 5a6a202a154741dab3188ad2eada62dd, +2 trace refs
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fb022127d944a6fbf2adb6f2ca471d3
- **25.40s | G2** Lifecycle title->active; obs=gga-1:off_line:508; state="active"; refs: 8f0305747bd54a5dae7c3097e39b4514
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: e9a0830fdb0a47efb0a9e1514d095aa1
- **25.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 512}; refs: e8bf23d375e4440d8a327d184bf65812
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 670aff478a374a5f98ab9106add70e3c
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc9cf54011134284ada53db1add8ed9f
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 12d81da634484a48af0cfb312f679d96
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: ad4ae8b7ede4465fa29f9ce6e5edf8e8
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efc55e2826d5427ab05e43ea224dc796
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e8d52a476994d36866ada3412250e60
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fdc327f0c254e73a3824f301ee34a74
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 407e38f3f88d43db8e1d73710447e46f
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab5ef9d51a45437caa751bec6ee629c1
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d77e8c9d85f43f5bc672a3bfb76bf70
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35ccad3589da464a96258da13dddf28b
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ed09aff6b5bb450d8d1943867a704bdf
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1fed50ad47a8467bbb10c3cb3ef94a00
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c1e2b316a4ea41fab78b48802f1f5eb4
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3075976b92e146d4a4d400abb9c8b8b8
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d1508024fa84351824f5191bae9f232
- **27.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 8073c69b3471466cb2e56d7048d72484
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 201c4db1526f4d5ca3a41ef418090fed
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 28.2s; refs: d12a6ad30bb640eda373f9363f353e8a, 5fd2c07a251541ba8b714fd0b0f258b0, 54c142d5703e4cbb8feec2fd832c871a, +3 trace refs
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 26fa557466464e33b579842ff428b019
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 902e92a8ccde4ab18839a9d08f0b58cc
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 81f1bba5f27845a2b1f9267fff7a1cd2
- **29.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 91f42d74134d4bb181e14982b213ea89
- **29.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: d87bd7a892854923ac8d9a678fb2c97c
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99684915c2f64807ac655a4b3a93a03c
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: faf96064633941f69a8610ffb553dcef
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e5e206fad1624f62bf43c974ed1325ab
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 4e84110fe89d4c599b703bdc055923e0
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 05721b6bacad42c6a55802729bb03add
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b85ffaa8e8a044c09117ab698383fbb5
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3d62049446534ef6852986d9665cb88f
- **32.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 644}; refs: 6e69432b6bbe43c0bf51d9a5818d68b4
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8e52b875b3f41559b586ff93690b0c1
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 949751697183428c8938de9729521fec
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ea1357eccd064c5fa9568a1fb1c15b62
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b345871f2611430a92b42c91685ea58c
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c41bb5f39ab4aecb99af3e6408248d7
- **32.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7aef3736978f40da8718ddb705090982
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8be9acae5fae460a9071b2699ca2a947
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e375d95dcfe143299be569679d7e3c52
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e45f4a516744595a385c4f126e4bf11
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5414bedeb751494da96e8b3ba0b0cc53
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:664; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: a6a33d56bdd441ca9f9763637bd1a2ec
- **33.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: eeed92f705224e7ca5d3ca7222acadf1
- **33.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fe165fae9d604957b7ea972a762c7223
- **33.40s | G2** Lifecycle active->title; obs=gga-1:off_line:668; state="title"; refs: 2d704b40ec0f40118489ca67d17ba78b
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:668; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 00c91cb590604c34b9b0d43de8a9118c
- **33.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a5d01b2da6c8456facf5a1a7d00a1a63
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:672; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 34.4s; refs: e94db26786694254b73ea2d81d638e84, d2bd47268062493789041892f2fa79ef, dd8a21e456ee4ab2930dceeb7debf276, +2 trace refs
- **34.60s | G2** Lifecycle title->active; obs=gga-1:off_line:692; state="active"; refs: d52b37fd950e48738f0f9dbc594c7a39
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:692; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 36.8s; refs: 18c277650ea04d6e83e3816dbbb6eb7c, f229203585bd4cac92202ad455d9162a, 28782b65f1c34427bb206baf2e674da9, +9 trace refs
- **34.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0d6270edce534bef9e461ce86f914aa4
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 761f1af8c295410d81b9ff4e57326cc5
- **37.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 56593888993847329e7c2a5fc38947e6
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5cacfc9829e44ca9077c1300eda92be
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 37.4s; refs: c9647ea7a6ff45dba7b86f9da0b2aa51, a6298eec6804420abdfede1837edb1d2
- **37.60s | G2** Lifecycle active->title; obs=gga-1:off_line:752; state="title"; refs: ee3247012e634248b9bbc6d7b98395b8
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:752; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 65a9c397031b4a6e8713e56c5d271379
- **37.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a21176b0fa53467d9fedfe07bbdcd7be
- **37.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1bba95bdad24907bd6137b8b8bedf47
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:756; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 38.6s; refs: 1f5f75d1bfc34ba6a9e45807591fe043, 596e7ee246334709a65585d18b8c2fe2, bd0dff9105564d0fb822c308627dbbf1, +2 trace refs
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d14343edcfc14f23a46ddc58a5fa90b1
- **38.80s | G2** Lifecycle title->active; obs=gga-1:off_line:776; state="active"; refs: 55564c263e874f438d9e7249345deeb1
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 39.6s; refs: 7dcafb06a37f490ca1fa62467f037866, 06c71630b41e4fcc9525c234579a7eb3, d009511cd0024aff8005210b1453fd1b, +2 trace refs
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6af5a599f60942f585f8575c7e8fd226
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e7be734650b04ef785021b9d10b0d5ff
- **40.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: d7bbeb0700ad4d93beb23420645d3da2
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 37dce578d06e43b4b132d5f328275cf6
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 41.2s; refs: 4e2aab40f91544ef91678c75d5ecb75c, d422a1ec5e1f463bbf85ada0273f27b2, 1bfe7b3c0f1045b1ab907a18d90b0e45
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b97848a52f545cdba9520cc2cd171b9
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 41.8s; refs: 609d105b6b04473c92bb0774ee8f738e, 0b8062cfb68642b9aac30f40faf20ca8
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 218d57226a9a4424ac25c2b92ec6880c
- **42.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 176c501e8ae74ba9880f8b64bb58ecd7
- **42.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 12553460a9594ca8b460ef247264ec28
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9209f14325fe403bac3a9fb6e71884c6
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9abe72bcf24748378a6e3b3a6ef57b1a
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 44.8s; refs: a6e18a5e46c44de7a6fc4a0b5b09ef96, 9b64aa6228214343bafc6edd4ad795cc, bfbe9e799f9d4f9bae5f15efb04320f8, +10 trace refs
- **42.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9528aac677d5429b9301783998eb6bdd
- **45.00s | G2** Lifecycle active->title; obs=gga-1:off_line:900; state="title"; refs: 5227889b35d545dcba03d6c949994c7f
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e2d926cbfc4f4e298bd3af4147081881
- **45.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d2d92352ae2341748f435fa0487b86d7
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.0s; refs: 6280ba18fb174c379c2e33a2e49236b8, 376a8fc6a5194ca19a2cc814f48dff60, a21c88c917b74b3eaae80c810c21e5f3, +2 trace refs
- **46.20s | G2** Lifecycle title->active; obs=gga-1:off_line:924; state="active"; refs: 22224864378942a2b7d563b1e0f9ba38
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 69dfe69c34544b3c8305157a4bb3b6cf
- **46.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 928}; refs: 6997f4bbab57400a86998e068f65be27
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d8d16bbe99044666a60dfa09aa5f51d3
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c02b0b6e2f5f4a748ceb1e1a3a8ab532
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f23468b03eff4a428ed73e8e937c30ad
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b4961f8aec5842e08ffcecc432a9bd30
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2eb0ab3a718e4c58ac64241d9139a693
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 228838d43aba4295a94dfea8ba25b306
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7327becf0f6415c9602834032b1af1c
- **47.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 948, "steps": [{"button; refs: f7932175e69243d48a8aff670d31b877
- **47.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9d4d24c89abf4891b0e2d70a84556037
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d072f6657b9c4500bc1e1faa79fcf4b1
- **47.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb47986210a64fa098758e28a1609e2a
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e5ae202b00124a7898049a0c368e6619
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c090403c5b3e44738fe639381b8570a5
- **48.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: be4ee3ae7d3f4435a50bc4bb9c78f847
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 49.0s; refs: 6d7f033a338b44cf9f2023a9d080ed71, a32edb209e9f4287b5a794376364ca0f, 4e08a27db75a4602b89cfd48cdefb80a, +1 trace refs
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 585b38d3735844dba3eb6bbc002aeafb
- **49.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 358e41ef7ab04da59825d7860de0baf5
- **49.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a664e3be0e7e4deba7062da839e5b4fb
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 77cd8ebb414d4046b7511fead5d6056e
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 51.6s; refs: 5a6b447fe30c4fa583048fcda3b17649, 3178a73d9273415e893602aeacb9c0ae, 1915cfced9494e5fbc6fe7939662061a, +3 trace refs
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77b801849a4f489fa2df273e11aebdec
- **52.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 7043a758373f4c31a631fd713a510ce9
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8f030a7e2de64e17b66ea0bb2a9ca952
- **52.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 1044}; refs: 76201c9a818c4712a0fea42c08e997d0
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11ef4fc3d1bd4db0968c081a341accc7
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a135d2b9c57947f7a62a0a4a3f63c840
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7e6eea9881b64bd4911a7c0cb138444a
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf3e1cf906ba401f82c68761569a9d6b
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 192a5d40a09948de9996ef865455cdd1
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6e845e8d3734e4d8c7c46b1d507d27f
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 99bd2e94557045928ebe30369c879a5b
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f6f823edee445339a799888d7883a1f
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3cb7671a93944368e009cdb0a2dc84b
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99158a67c60a4429a963b2328a6d6b79
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6c6c1b5c2b5241829c036cbe42110ca7
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29da1191c166453486b38917149202a0
- **53.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6dbe645b600c4f06b0f8ad9b002ae5d7
- **53.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16f58d6314ee443fb7ccd04d0e3e37e4
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 11e23d74a266408eb87d8f3d203c46d2
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee7ff343ce7c4fbaa62db9f55357ef30
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0afe1c49c1b140168b383d1ce7c82fbd
- **54.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4308eec5b39f4cc78067b3532884506e
- **54.00s | G2** Lifecycle active->title; obs=gga-1:off_line:1080; state="title"; refs: 96841e82c43946ceb3d62cf2288bc2de
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 00fdfbd221bc4c14baafb4f422b9abe9
- **54.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: fed4322e80534537b93814da990a57e9
- **54.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3be0e4c2f5324d2598b7b167005a71b9
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 55.0s; refs: 86ae26e04e194a8ea62c1543d4bcd04e, fea5b4f3d7544b6384e6e748684c4a25, f08a15ed8caf48b9b31ecbb735023d4c, +2 trace refs
- **55.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1104; state="active"; refs: 48c0174a0b9c49b48e18c6ed9be409e8
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: f8214f399f4b4ef0800716c01cef5e0c
- **55.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 1108}; refs: daa55bfda9d24d1f98c407a035766a7f
- **55.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d8323121ecf4502bf86b55a172b399b
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7ca003fe20244899da3bcb6625a5a69
- **55.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae0ff630ec48433ea91a82645eee5f87
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 96388d2b8b254b8ba55ce2dfef5901d0
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77d86089e55242bd8736fa55e0cff81c
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef04b84647ec48e0aa11e15474fcd0a5
- **56.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 665bfa35b1f14b1c8108ee553735bfa2
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ed12c13151a34a8489c35e0c840043e1
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c571653800d14d20aea6e4194083a25b
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82c49da45e304bba988939781217bae9
- **56.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7824fd2320a448e3a84d5ea6f78bb9cb
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 061be302598543f1829ef67846986c3c
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 548ff0e861ea4d26b71a13d8f28e10fa
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38d26cd8e29741afa40280dc1bf9eed2
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 853f24134cc044f5a41397c366753bf1
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d6d9599d68e040bbae08a6926e4671fb
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: db0683cba6e846d2aa1ca27f53013e17
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl", "alt"], "x": 320, "y": 320}, {"buttons": [], "; visual=unclear; repeated 2 times through 57.4s; refs: 1a1231048e724bf4bb83cd74ad5199b7, d6fb7e1f88ee4599ab9ada32d6241223
- **57.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: e0160184ac17473cb3c290f07b97dcb5
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 58.2s; refs: b3d7ff1e76cf4289b5201a491a4b0197, 09ab44179fd44fae962147d55c5067fb, aa37666975db4fc9a1c86f67cdcb7924
- **58.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1168; state="title"; refs: 143adf35291241fea34c7e355a44f644
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5af890f88e674d5393902811354020c0
- **58.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 34b92a565d394d529fd431d1d2957802
- **58.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f53f3bb98b1142ea8f537bf985280f51
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.4s; refs: ee99e0c690a74a7a8ad3ea39e9c0bbe5, 8f9b74bca05e4189b4565b51fe814bf5, 6b61834217344584816bca6d6da88a79, +2 trace refs
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8976755fd104788b63a27650a8a2341
- **59.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1192; state="active"; refs: 2f173861bb364e5abe1d38e70c9d3897
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 60.4s; refs: 5521dc3c71694fb9ba20ed5382087663, 0d7176543dfc489988eb075a4d9acec2, 31f7e9381bdc4683981017e5962221af, +2 trace refs
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bc6fb95d58a045408068a404d9c85f70
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c162bd80daf44a80ad1faa8219bacf5e
- **61.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 668dc3a4762144a6aa6e33f8fd268aeb
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 61.8s; refs: 4df0f10ddb9b4bb79e8995f14df1e52f, 491b12b96c2b4f4d9a90facad94a6ac5
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 217703a154814c1c847113b0e492224c
- **62.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 1244}; refs: fae7128746d5404aac9ee5c727187a2e
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d104132c5f5c490899bd5f3f8a94ca57
- **62.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b59b0475f2364e01af2aeacb7c98c9c1
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: f21f94c4e2e5476ea410c66544f390fa
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 140f41250402457da6e9b8f58013b69a
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad4c28288501433e8e29e95cbb24f9d0
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31954810ce6441b88ee38f1f4e7c6a89
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 354dd5b8c6764632af7cef24c13b9026
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1aa5637374d4282a31b5733b3817f39
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fe84c7f3d5b4e479d786f9ddefccc3e
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fb94133cf0c443f9ee111b07c71d037
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: f79f771fdfd6400ea7614354cca0f8a3
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29357c368b184aeb8f38286eaa554928
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c55e8d807d2c43ad8f4f97eb506f8e5d
- **63.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba345c614cef442e85fde2ab7810dd28
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7b3a35dbd0aa4c1d807061e81e03740f
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8297f842eba54d19addf305c86a9a803
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 17a69fb8b22440bb9a1776f00d87551c
- **64.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bafde0ff8dc944d7baa3e4b847643901
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 3c85593c9cc84e4bb67e749e250594d3
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a81bbd8ba2741fda64ee0abc2d24650
- **64.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1284; state="title"; refs: 6258979fa85642b191b82907728cf172
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1284; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ca3f37719029453483e5e407af7666fd
- **64.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 5d9d563ae832473c9794fc408820589a
- **64.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6a819eee47eb4ba8b18f6b2e0274170a
- **64.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 65.2s; refs: 1507287cd0874b82926ff05d2a2e2616, 8a085bc47ff441399178f3e97f0811f3, ca8849f719624b8893f94006c5e3b15d, +2 trace refs
- **64.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 187c03953a20462586994ca1eabe7db3
- **65.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1308; state="active"; refs: e1e8816a890547a8ae0969e1c8b35a34
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 66.8s; refs: 5c481057c8754318bd3b188789c36876, c26ec5fc4ca841f7bd7b93bfc896bc26, 4cff4626500646729620e4123d64d9aa, +5 trace refs
- **65.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5453f5617a534e9fb4d080aa6fdf4185
- **65.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: db0c40e932674cc38936ebe95536db3f
- **67.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 69.0s; refs: 2ea0fcb629014765b0be8ff091258155, 34c59426902e4787a4b7426b85278258, a25a211b8223451790a4987a104bf2b4, +8 trace refs
- **67.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 9db47e9bccd64870b9dce5fa7a3b86ff
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6432f55db68d4979ad3c602301bc7209
- **69.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: efad3ed2da1345ef93e21ecc72ec4031
- **70.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a35806df01cc47ac9702bfe06065e70a
- **70.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b282aebfd22a46c4b0c8624a142f3db1
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 9 times through 71.8s; refs: 9ea748c5d8fa4b6ab2b17a3186528b21, 692df6377bdd42af8d963e3aa30f70b4, bbb76a13e2224c919e0373bc69c6334d, +6 trace refs
- **72.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: e374223341044aaaafe10f7206e61199
- **72.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1444}; refs: b7b3dd221c9a42b39afb83664b0ea46a
- **72.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 905e07277ad04284aa1b8bf69d7099af
- **72.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc569b21743b4c54992a2f3616d812c6
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0597ac6d168d43b7b029101ad1cc1ef7
- **72.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76a1903671dd4cf3a7baaf417d76ceb5
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e26f27387004d05935c34f3e671b302
- **72.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9dd3ad8dab1436e8f2ea5f07c981725
- **72.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9be9792265534820aad33d3f7d5fdb4a
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b58d15fba8f049eebee403b2c1ecaa49
- **73.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62ca925993a74c979c65a1b73bc3ff74
- **73.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6f20c4962144eaaae48760217d2f004
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 29c013cb8b4a4d8c9dfa7fde45dcf157
- **73.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be17013320d04b7bb3bfaa66f61a1dd1
- **73.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1468; state="title"; refs: 44adc31ef7e24a708f04b5ab466bc606
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1468; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 608da4e63bfa44e09466a157149ea053
- **73.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 59e6c7cd479344238ebbd6b54fbabcf2
- **73.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 65c7362142fb46d7ad0730fa61e2e6e1
- **73.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1472; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 74.4s; refs: 81d49df7b33e4c4bbc62c3497e7d98e9, 8fbeefa6470f49e2a719147cc51c9964, 08fc21d5853d4954a35c2a12ced5df42, +2 trace refs
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34f70970e090434e8407b2d6ab0df6b7
- **74.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1492; state="active"; refs: b0eec7b057ca42309c7a75fcbe17e049
- **74.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1492; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 76.8s; refs: eac75ca8238b42caaa278823b9806280, 0d7504b10da843358bed7fe0753cc8d6, eb16919ce778445eacf36ae0ca7594a4, +9 trace refs
- **74.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 598e9863ecf54f619c027cc1c3a215e8
- **74.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ade27fb06d5a4686aafa6e7daf1f6e16
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 77.8s; refs: e11e29274b534f34bc029085b82c0433, e4bc7411d2c84fb5aee3b3e2acb141f4, 487e09d5068543868efac4f034aec81c, +1 trace refs
- **77.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 9aee37453d0e43e388b2864070ef6f5a
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 450d68808857487e819c84e238815ff4
- **78.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3e4e4034de864c9c98009b28c12332e0
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 81.4s; refs: c8718f54c1a346da813fc50e3802c25a, 6ef1861c8150426abdae1b9e0361f6af, 879ea9171eec47eeaedb382c153dd356, +6 trace refs
- **79.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8b9140d0987a4cdcafcb7954d609686c
- **82.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 111b59b21ed8424088844bc4d54d9baa
- **82.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1644}; refs: 913991b288ed49bb8f80fc7e950a7658
- **82.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6685be2e3313462fb19610bf40e37f8b
- **82.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ef7451c59184721a39dd1f2f1fe2c1c
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e74adccfe260428a897e5cd032ad06d8
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57ad3d7172cd4c97af07e5b7440ecedc
- **82.60s | G2** Lifecycle active->title; obs=gga-1:off_line:1652; state="title"; refs: 737e64300c2d45b7a2d769b8f9c6fbe2
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1652; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: cd7c7570f724429090b614cc9e4fd1fc
- **82.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ace2a447f2804b3899e136a28d0761cd
- **82.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 602140682b294c2e9efb93400af2127f
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1656; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 83.6s; refs: 78ce8ac644e7434180fe6f1604894b3e, 3f504ffe32eb40b5a2a744f6083acd73, 975f5678953c420a9794e04f11d42875, +2 trace refs
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8abdbedb6ce4ad690906255a2305aba
- **83.80s | G2** Lifecycle title->active; obs=gga-1:off_line:1676; state="active"; refs: e0fa588faa9a4be6afc57ce622679747
- **83.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 069d09ec0203450783039c34e9ea0ba7
- **84.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 1680}; refs: 997b9df6c78741ea9f08ac9e50c0530c
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2369319a6181440e9e083945edccd4f8
- **84.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2235ff5dfea6491e81c4172a95d75553
- **84.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b7d5436b0ffb430f82427e661603ec76
- **84.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 905a5231d94645e2a271a354b83535d1
- **84.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 011a124f2db24806a10732cc963592da
- **84.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 897b4563c8c84187b0c23ffa5146ac56
- **84.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94cd68339b6c4dd7a1418b89818df2a6
- **84.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 50d7dc67881c4705b32f809a83e6e6f1
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea26099921b34fc0808aaf2211100bd5
- **84.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92fea520a79c4bd39f23ea34f35bfbee
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9435867036024720a8bd4a8dfc965ab6
- **85.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 75c5633dfea64d2c90524c855513c7ce
- **85.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b2128a02b53420e90ce650664ecdb57
- **85.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10a2662428be4139b1083c365225cf6f
- **85.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65407a7812254f0aa0d38a26978d1dd3
- **85.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0a4e850a55aa45bc8bd023b0d6eecb09
- **85.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 510712c64a8e4471a75296d6df288fbe
- **85.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1a1776f8374451db21c34c609beed0f
- **85.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b65292c4f6c24564a1b5e95e8b49eb94
- **85.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: f95f895e774b4b98bf10aae751b767e7
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f65763aa7334969ae1f39a2ce47193f
- **86.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce607cfbc96a49048c2b0647f68dfd74
- **86.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec7b7ff3191d465eb667e2ebae2b3ef9
- **86.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1724; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5865d48c690142259b215f361a71b3a2
- **86.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31d5eaaae4904dfb8d2680bd75cd5987
- **86.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b27f3048131843509579ae8269a7533d
- **86.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0537192d7854ca593b917f9b9dd3da5
- **86.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f052922ef06d4467a081c42046edb320
- **86.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b75ef3097dd4b18953c1abdbd08d06e
- **86.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 88cb6531d92a4319bef0b5108808ca52
- **87.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6667a1124541444ca16eb75a325848ba
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 91.4s; refs: 4a9b487be7984bd88ab8344e90defc9f, af3908248567443d8c1c7c764e3900ae, e596b5a26bcf4023bb526c8caf8842dc, +15 trace refs
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 377c37aa9b574567ad19e39d3d5a6cbc
- **91.60s | G2** Lifecycle active->title; obs=gga-1:off_line:1832; state="title"; refs: 81110f9826784c6cbd52755104b16acd
- **91.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1832; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 802449a90c8049b4b46e373069140a07
- **91.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a67ca09c58c3490295589c3feed09da2
- **91.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 243156d8fb884bf0be7dd4010464ecb0
- **91.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1836; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 92.6s; refs: 2b9c8afb92214d9fb24edef189267e46, f57496792e5d4d119ec5072c1e7bb3ca, 630bd3365b9b487dbcd36121c914e267, +2 trace refs
- **92.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ab31e1eba9c49a38fe677f6bad5f371
- **92.80s | G2** Lifecycle title->active; obs=gga-1:off_line:1856; state="active"; refs: ddd249625ed24008a631eda47605488c
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: a5be72eac1e14474bf1dc8b6727dc9b8
- **93.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 1860}; refs: d9a58a2ec380467598ade5b3d07f9cae
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2fa017323474497adc8957944f3136a
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 683fa22e807d4eb5a9248acb146f24ca
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6720e56f0df84ccb9b7fc2d1c6f1e5f5
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 933b857bc41c442281b39f09fff24cc1
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f03a954e21d4c4b906f2472c7dc3c5e
- **93.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 734e01b872f84cbd8fcdc955c394d8c9
- **93.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fc18a6b6663490fb94261acb5b1d222
- **93.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f90b0edc3a7e4f63b790e871ea44779d
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e397c2d21fd4f0fb086024c2ae22414
- **93.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac55a976282a476ea7476c0870462bb8
- **94.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f19193a1a694d5dafa89d73528f7427
- **94.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: cee69fcb126748a19bbe18c6605c3580
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 488ad4f456a44141a6fcaccbc586443d
- **94.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9e787563ce9144be9ab4cd82f5f9bdf0
- **94.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d844cd7ba604bb8984130e727f8219b
- **94.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b045c162e76c48f39a65f9a5aedede30
- **94.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa5e2feb370b4225bb466f5a5949ba25
- **94.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 270a030f814246629a70a50a3acbd0d8
- **94.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96affb96aa294ed98b95ed727e6e8860
- **94.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1dda7dc0784644a29599ee649a0969f8
- **95.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e26ea11fac8494daade3951f3ca41e5
- **95.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00d2097fce09464583e8ab30060320ca
- **95.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1990a12bb77c4af587689fba8db8e5e9
- **95.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0380683788c843e3a5a060f818a945b8
- **95.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f201f82b95104e9b96d0f595d8dddd40
- **95.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8bdb1b40cd743e1bfd42545cd2e788c
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a522f4aff43349d2826f56f17cae503a
- **95.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0507ef525aea4cbba1e2f1946ce88392
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a7322312a451481391c18d5a68a79ba7
- **95.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fea4af5fb3a14a39b3cff7ae026af955
- **96.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f352b89d91c8440fb06be03a46ec505a
- **96.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7a791850ec9041cd9783fae3a403f67d
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b1bcac3ec50c42009935ffdd192a7335
- **96.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a71967ab87c847ee977f7f42502ed1c3
- **96.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04a9addafa8c491b82370c2ffd36ec2c
- **96.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8135b451c1bc4ded852d382bc84dc515
- **96.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 444edf2a9f7942179086d90cca887236
- **96.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9875d82a0fb84f16831cf53b494c3c6b
- **96.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2945266bbe264d6a87bdaafd6c72694b
- **96.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3d29801411bf46229b461930041a88e8
- **97.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a591d281d54454288eeb45b9b07cec1
- **97.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b183c38316140bda69aa80fff0e0d77
- **97.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 276a8c75c7d24ec683c5c798486772e2
- **97.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: db3a938f64ab4186b2315b41db8c9a62
- **97.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 679d405d72a4452183732f981b4698a0
- **97.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1948; state="title"; refs: 305dd0bb02d7470fb4069cb7fff7ad3f
- **97.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1948; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b97bc4d66c7e470c870ecc1491ff36dc
- **97.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e6c3688afc4b4b2d8bd4e54756ca68b3
- **97.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0c0204b4f8aa4939a7b15058a55bfba8
- **97.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1952; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 98.4s; refs: fbac0d6d9d374867b9a35d5d09d9db09, 3abd01bf81334babb5024bf8ac7ad767, 87c6eb8eb81e4998809c7367b20565aa, +2 trace refs
- **97.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7620beb997b40a898e8ecbb6fc2aa15
- **98.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1972; state="active"; refs: ebb89d7b68c045ada9e2642703c7351b
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 100.4s; refs: 4231b5541dac42cebe5d22354981d19e, e459dce8f70d4e88bf9808a71a3be1b9, 243b912218c34afea2ee3e770f5d6aa2, +7 trace refs
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 566f3712384e4942bc008b6d901d458a
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7d83cba274a4415d97caec9c36f60101
- **101.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 59a2c698d21f48b88f44b3795f621280
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 103.4s; refs: 67dc50f93784496eb2e38ec710ae0221, 616ac0cfe7af406e99ada190effa21e7, eab978ac991f4101b130b5bb7f3cb84f, +4 trace refs
- **103.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2db266a729d6441495601b3930116ea0
- **103.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 2076}; refs: a69b928960c7419d8be5181c4c102aad
- **103.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cc1218e87ff4d65be67cc730b7dcda6
- **104.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c903b04b43584c0d8a0b44f862dfccf9
- **104.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 027300e136f847a69ad0be43c804ff44
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9de70a806d13487dad2646c1d3f65c82
- **104.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81d796c221e74f70879d33ee6bea40c2
- **104.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4dc3eabdbbd4180a13e7bd5966e5776
- **104.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 23d35453ed324dc49cfde24010ddec6f
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3960bdfb3e244c5eb747387ae3c3f353
- **104.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef08429365874999bc925357be1dfb9a
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1785bf0e73724f618887efaf451a31dd
- **104.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2096; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 106.2s; refs: 3a6daee676a340e6b619b21e8362747d, adf696c5d3a14347ae5338030ecdd08f, 6cabe3b112f64b23859062ef127aec19, +5 trace refs
- **105.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 17ad3f44999846909fee806a5825852b
- **105.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 44d6de2012eb49c191c039384457c532
- **106.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2128; state="title"; refs: d4d0df6ce83a4536aadc538957f912d6
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2128; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 54e01ddfbd6445679e4823926496470f
- **106.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7a1d7ee3c36b4b06a857e83c2078a515
- **106.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2132; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 107.4s; refs: 3a413506e9e54f54bef6f78328cab3d7, 5520411671bf4a03ab9f6b803fe814f8, 59cb8292150e476399f57356a97f7e0f, +2 trace refs
- **107.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2152; state="active"; refs: e630410515d845e5aa51cea774fccef1
- **107.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 40ca9470304348658092ae487c01a2d6
- **107.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2156}; refs: bc2fac04a0eb427e903e0070e66f8946
- **107.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 626371ffcfc9435491f11ef71ba8ed92
- **107.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2156; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e8faa6ff5a1491daeef77b740d4f991
- **108.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db32be8f18f64f849bee7f0be3e0d2b8
- **108.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9a262feb493f4cb3801cbed1863fe469
- **108.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 484c5036cad344f8a3fe479d84c37930
- **108.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3b7216e37b304e10863b84e6821902ab
- **108.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35b7e842bd6e4344890dda4baa61b608
- **108.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9492f98d5f8e47b989a32931e4e269d9
- **108.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: afb9aeee3f6442b192a65e6f1406b69e
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 111.6s; refs: eebf4a190b4a48439da5dfe959ff2074, 9c4b3a71fe04417180ac2e3cfc347ca9, 41f306c9eb094b79ab87f0264cadb99a, +9 trace refs
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6343330c50104e0d99ef17ff5da5f310
- **112.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 345dd14447be436aba74e75186900ae8
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 113.4s; refs: 18ca02da273b4765a1a068dd359a2167, a974b493dc4c4960bd3632bcda94c021, 36b8714e22724f35b5a66f762d799ffc, +4 trace refs
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2272; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 485e562385ab46f086a8aefb7715c6d5
- **113.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 159d068c2fe04c6ca81d21c6f3d28943
- **113.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e9b78c0c37ac4183b7cc5d384ef83aa9
- **113.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39b7e87649bc44e3989a42725d794317
- **114.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b87ec59021ea445d826b16df8bf2d9ec
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2280; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 115.4s; refs: 18fc8b1628df448fa15d84064c870878, b3ee9eef5b8c440da11d5053a5d4c481, 1bde6d09c7ea47b9855dc1b3d3118807, +5 trace refs
- **114.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9acdebb7ffb644f3828ec1ae82232477
- **115.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2312; state="title"; refs: d3c596f8d0c143b39e1498812c3d328a
- **115.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2312; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 14e356d0e4b440759abe1a6cde391903
- **115.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 67e8263b31fc4bb79fa687400caf78fe
- **115.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2316; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 116.6s; refs: 8514c2830bcf4c869f59fa1c136ea503, 0a61d06345c74c06b47d0bfd33c2ba43, 0fc000f26c0d461da8199b21a510909e, +2 trace refs
- **116.80s | G2** Lifecycle title->active; obs=gga-1:off_line:2336; state="active"; refs: fe54ba988d4b492495bc0a7ff8d0b3c1
- **116.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8860783816d9458f8f451c29773e26e0
- **117.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 2340}; refs: c00a2efd99254985a335e2df6b56fc16
- **117.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4eaf6ca6d5049078db17a58d14e8d2a
- **117.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ace1299421ab40b4ab66e71f6e12baa1
- **117.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 73cbe580ca6842a6a876b40c6629080d
- **117.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 24b7ca6598dd4236927cffefe6978552
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 001c130bf50340f1afd9b2868c323b77
- **117.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8e64040cd02499a8ca2f752071c117e
- **117.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a5a764709c249cfadf1b066b581a128
- **117.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: fa0e4da14f5e4698a7772ea515a32009
- **117.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52a632fd86fb4448b9a54f05850e3cf4
- **117.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3977a4e0770b4e4187afcf6e79c1d114
- **118.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59ab3ae6cdb640ecb1ac8af8a081997f
- **118.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4f0a3e70adc045e98c2ba41fda81b770
- **118.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4089747b93c04bac9cfdfd31bf107d73
- **118.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 45293206a41945f9a962fc84b4ef7a44
- **118.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecb9e02a8045438a971744df9bd63356
- **118.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5c53518cd1a8422381b4a9e47d07fecd
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aaed07b669db438785108f8b1b99a14b
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 119.2s; refs: 0394c3ffeea04b3fb87bf7c48157d118, a7b812a149d94e1da4715017d507504a, b2da2ddffbdc4cecabcde34a61add1a2, +1 trace refs
- **119.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2396; state="title"; refs: 59965efdb74c4933aa428944ddf0f10a
- **119.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2396; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f80abd3175534bc8a85dfc6969b1c337
- **120.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: de5f188d62ab483b9fb5ff0e6ec33795
- **120.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 628b77025def4724aaedece2170e2432
- **120.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2400; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 120.8s; refs: fab0c03789ed446e8cfbbd171aa4076e, ba39ca8a059c4a42b6f867fbd75ea24b, c16b4c638ce747228db963d6b05965d9, +2 trace refs
- **120.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4a4bcd5254a44d7b93d86e30dc49920
- **121.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2420; state="active"; refs: 18212b10a7534e54a6b85294e8317b90
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 123.4s; refs: b082fe16530a4d698049b653bba8ccf6, b04f6d3eaa2746c688933ae57fcff306, aa5f3e302b3e43bba623f3c805b9d020, +10 trace refs
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d4c602bff45f42a0bd1e172a67618b7a
- **123.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 172b38d9a02f4b289c4104937c396878
- **123.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2476}; refs: 3351610827f04c51ba0d7b6aa854f9ce
- **123.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1d12ed3272b44707920dad7d782959e0
- **124.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e400f46aba244efb92e0dc3a3e121d0d
- **124.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 022a067847d74cb7913a0a68e580b1ef
- **124.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdec3acb5e824d6fbd41b5a13bd372e1
- **124.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb824dc1f6f544d6a7ea82557316fbcf
- **124.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f788275d57543ab996c1b4432bf9fab
- **124.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: cec32402f5b144eb90c0885c28000af1
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fdfce2d0e6f445349266a2e32688f123
- **124.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c9e806ef2c5f45d4b963d3b159670867
- **124.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 53cc008b9dac4d2ca80e732085a2fc66
- **124.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2496; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 126.2s; refs: 393709d912a54d99a0368655a73ce1ed, b4a0dbe82e1543868a9bb27e8d3d4437, 9f4f005126f5484699739eff91f85fb6, +5 trace refs
- **125.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0e1ac0e831554651b69b915af2095286
- **125.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: acc8fae5088e4971a155ccb14e52ba57
- **126.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2528; state="title"; refs: b05670208ea543e09a070a529bf032ef
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2528; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f7a33e62f36a487eb9010a8991eac5d4
- **126.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: dd4b35808190458db22f318b37140488
- **126.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2532; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 127.4s; refs: 72422f113ed54b5e8d36765b41e53109, 0fd8afa839e84d06b5d31f751f3512a4, a6bd92da5d6c47b4aef200286c95fe64, +2 trace refs
- **127.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2552; state="active"; refs: 87b102659a8f4011a9612dc01e1c0ba7
- **127.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2552; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 128.4s; refs: 4f7fe47a3a5442538c194b74d7215224, 098a2b7490f64ebbb01ac168eca6b30d, 6ddc9bc85cae48c1b427e9321cb08c83, +2 trace refs
- **127.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ea6a9dfb3cb44c688b7eeccbc1e11dd7
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 17 times through 133.4s; refs: 5f0627439944472c89c7934e50602ca5, a31130e970824e32a6a6414d074225bb, 56b6c8638d65431a9c79367cc3e3d5e6, +14 trace refs
- **128.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a7f6b6d605f41f7b8d9fde73b23f783
- **133.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d031dc02137a44fc95eb131d024dc6bf
- **133.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 2676}; refs: 507db9d9894a4f3da29e5a90d0e3f5b7
- **133.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0643d08c920240898092024d4f3d9d50
- **134.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6e35e8c33c64c9a80df253776b95897
- **134.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7e3241941ebe4dd1a8f936cf2f67c75f
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52d1830d3235432b86795bfc01aa1efe
- **134.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5517657e38e04031bdd856b73909f1e9
- **134.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a338b97104f45b8bfc39b171b021992
- **134.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2688; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a9a9c033a5dd4bb280b8c9c29ec8e831
- **134.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29e7c4c1ad0240db8378f99fe49e67a0
- **134.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bca259d42acc48858c8cff4950aa6f22
- **134.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6f5805e11704720a9a430dc07a7bd45
- **134.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ca481e6d3ab8420cb106bce7fa4e738b
- **135.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5d47cd509394953855c542aa7b8023d
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eeb6c8e368d44ff5b62496aed42f7f12
- **135.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc6bc03c880c4f3188e619226ef91b23
- **135.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 273649a472184ff18bf36c10796323e9
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c3329b16307406f8aea38d683e1365c
- **135.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2708; state="title"; refs: 3302709a1a7a4bd4b05d66265b7c43be
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2708; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7456c85235a44de99fdb11bce8339484
- **135.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b63952a52dd04d22a6b9f136e994d600
- **135.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d48f0bacc7ea43ee8979d3313f3123e9
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2712; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 136.4s; refs: 5a9a9e3f43ab45c6b3c576ba69542caa, 45b5a6812a504b0d82a5aaf41ec81a0c, 6e292a6dd25f4e2d8663fff0e4a659de, +2 trace refs
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cf124c864224af79bfbb092a107259a
- **136.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2732; state="active"; refs: d6686a36451f44319f6162c5f60c3a2c
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 057fc48fc45b4fcaa0e49d7210dff191
- **136.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 2736}; refs: fbc715af79954bf69ee3aecb2baa5d4a
- **136.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe14e9df548f49cb9dfb318c171ce75d
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e62bd50f95248859dcc8eeec3882597
- **137.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c76bd832902d4b46a3ec04e4f49a9736
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f9c9e2d029b84856828f430d48653430
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95cac8c853cd40d3a13c399288892548
- **137.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11e031c50176488ba1fb402af45b66fc
- **137.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a3b118e34464bcd8e0025334c5e47f2
- **137.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4ab12bdf62dc48eab86cfaddd77c1298
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 176a1f982c7d40189c05d256d2f48abc
- **137.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d9bc65fa27c4812b55eae80139b83db
- **137.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c18cea0ed5364fdd8554520ae2057747
- **137.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 48e456252acd4a53bd9263704920bffb
- **138.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5807e06d588f4545a943566e303fd017
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 506192a2b1004e078be7bc15e8c7cbe0
- **138.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 745b46adbf434d4192c86af5f607573f
- **138.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2ad3ba9158e74ae3bba9849d755606ca
- **138.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03bfd1ac50b44facaf4b8423690f26f6
- **138.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce1f000ee78c4a358acc21d1250a3f78
- **138.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55a6ae5165844e3991d4c2708df637f6
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 139.4s; refs: 11a9696c56f14a389188947b76f67d59, 86eefa8df5ff4b0d9a90ce53f32e1357
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bd51d9ca9528463393ed8a2d48aa4944
- **139.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2792; state="title"; refs: 2694df99833a4eec86a00c06e1726d3c
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2792; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d1cc775e4a1b414ca904ce3d23738734
- **139.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 00eeee9b66fe48cbaaf9acfc3c507b86
- **139.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 534e9ac0a6eb4ea6adc44c0537afd898
- **139.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2796; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 140.6s; refs: 9f7c9104daf04d94be08555e0ac6b121, 18b8035072464d52a0f0c54b4dda6018, b6eac21142864ac1ad3f410a6a040774, +2 trace refs
- **140.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5fa1dc29bec4f2288358a8a2a60ff4c
- **140.80s | G2** Lifecycle title->active; obs=gga-1:off_line:2816; state="active"; refs: 700fa1f24dc84e3a85825ed8a8cdf9e9
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 143.4s; refs: c40f9015ece64b97b44d5c578b67fa6d, b848b43005a34053ab8e0e2d2cabc8d2, bade763dff70484fa66421ee038f38ca, +7 trace refs
- **141.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9ec3cb06c8994551b8ea57857b1ef5c6
- **143.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2872; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8cf4b70f357f498e9d638c83dba68da4
- **143.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 2876}; refs: 10a02d5167bb4697884f4944076108fa
- **143.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: caf7d8e29b6747f48ae0267cfff55a87
- **144.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c03d7ea4fcd94de48375ee092be8a5e4
- **144.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2880; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e0a7d9846fc4434d8d69c0ce39ae4d0c
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a30428ae9ef4a7786c9c7166b770fe0
- **144.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5c9729a4e64484b81c728646a52a885
- **144.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 540bfc2001da435dbb9373b2eed904a8
- **144.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2888; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9fb678059d7d4ae6809b3bff0b42e190
- **144.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: facf11152b6f4a449165c1b3c738ae07
- **144.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad0e3d80d90149de859de1bb1d92270d
- **144.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db17ad9e2cae4e238d18b3a7bcdde45d
- **144.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c74296cc453e4d87ba360a3d6fde3b4f
- **145.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e5e0722409944edb22ac088c3a1af02
- **145.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2900; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51736a361ad74205a953f5aa12e39afb
- **145.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b72a7cfa6174e8a9482e2887d11cb96
- **145.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d6765c5a7d60406aac10cee55f17e482
- **145.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c6e72328e164063bee422a5ee65e99b
- **145.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fd34c18ba7f4bfc975d40dde5aa00c9
- **145.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ee6a27ef8344802ba9b067cddca6815
- **145.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a6f9d114508d4c7b96a6589830137fa5
- **145.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 937835fcf7eb40b3b778cd050e2017b9
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc836f9d7d24470fa7203268fb021acd
- **146.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 96abcb28b4cc46f9b1c7430ffcdc9495
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 84b1404a72624de28da44ecb7c537bb2
- **146.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d00894cac9d542e4a4a359f630f5ed91
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77d518e31acd40d7b443358b4a79ca5e
- **146.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fb22ed849d24230b89c96dd99b4a92f
- **146.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0a81363059f24911962605ccdd212ec7
- **146.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28fc7cf979a44edca6c749caa23c0465
- **146.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dcfad4dc32c4549a7e3125ff724248e
- **146.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d25ebcda5efe4254b5677f14d20f69f8
- **146.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: a020989db24647fea0293132e8cc5daf
- **147.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e8ddb99c2534ec9b33f5f6b38ffb3d9
- **147.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55fa88acd0cb4e24bdbe92be122b0a2a
- **147.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89d5ab7f0e5943ecbe5b6a8b61ad3013
- **147.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2944; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 147.6s; refs: 66a19aab0d404bebb4b13d62c85292b9, 95f075f3d04b4c62936426b7a2845367, 698df860455340ff9f91c6ad4d21a5f9
- **147.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1a9e297d586e4b8596620d8c22100bff
- **147.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2d5df560a63449aa8d3af6fb9d07797d
- **147.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2956; state="title"; refs: b0beee3df63d4131ad87331c7ec0cdeb
- **147.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2956; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ee259ce8eeb5404f84db4559d46b00c3
- **148.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3a44dfb0633d406c95f7559fd567a01e
- **148.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2960; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 148.8s; refs: a7a1adad103b4089afde8b62da63cb21, 8819a5e335544506ab9576de4a37f97e, 5025c78648b64c2bb8158e2e86ee106b, +2 trace refs
- **149.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2980; state="active"; refs: 837cb9e209ee45aeac64d3468e770360
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 149.2s; refs: 756fbc337dcd4592b393572e079697db, 51140388ff1940fca108d116ae84230e
- **149.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6ca6907afa724999afc555f32366c3aa
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 321, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c8a0949e3b542dda84e19e6076f0b88
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 326, "y": 321}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7db0b2e0c914af593fc574e0ba3795d
- **149.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: eafd7dd1785b47f3a3f6fda6d0732c77
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 153.2s; refs: bf88ab7b3d7d4ddb9c95cb32c3a926ef, 85e3f92c0bdf47b784ff53c866b950ec, c0a3c5ad87a648ea9d908cfc57199fd5, +11 trace refs
- **150.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4431ce4a70594591ab5dd8a092f26fa4
- **154.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 720a006669a24974ac088f439007a633
- **154.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3084}; refs: 22a43e908dbd457b8fcf4d0c56b765ae
- **154.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6106884651c4a93a2f0fb4aae4963c6
- **154.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 204fe7381a47401f8813d8393cda8e38
- **154.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 90e854e74c214c92bd77c4aaae6e0a9c
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4475a97aea645ee89d3005f3983a630
- **154.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b800395f7764d429f877d8605c895ad
- **154.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39c6ad3a08cf4897a21bc2cd736b11f8
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0ff62431f0274f07967bb9a77981b9ff
- **155.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae1e0c8a32e04bd4b3b1f649e11ad2b0
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce672aa7773b4d928fd42e67bd0749aa
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ba75eb586c14d03bc8bfaf9996f3445
- **155.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3104; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 156.6s; refs: 25c296b1b25e4c1c87df87a5bff3cfc6, 6fe933a5331247c697c18ea2fbdf933b, e8ca18d80b7a45b1999b318a02fe5ed1, +5 trace refs
- **155.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 117541e2cb8c41469f720c9673e2cbb6
- **155.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2a47d746205747af8e1cf0fe6274a782
- **156.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3136; state="title"; refs: c5eaa219daf24671b4b4e93ef18d0dbc
- **156.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3136; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 60cab392680f48e28c2eb81728f9fa5e
- **157.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b9ea0e16d2c745a58f318d880b5a99ae
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3140; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 157.8s; refs: 390dd6b89bd2498586afeef30ea8189f, 2f127b9579ec4999ae5b0d6c29406eab, 47f8e9db6c7e4ea787c9d2e1c01ab54a, +2 trace refs
- **158.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3160; state="active"; refs: 107e1917bf9940d882e7531fc8f8d086
- **158.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 158.8s; refs: f90cb6a508b8483fae7dc036424a25f0, fce74f5e4ca24f5e91f186feb3d68ffa, b24503a38cce404c9f1555e2733fb55f, +2 trace refs
- **158.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c826965b9117459d8808e14a6bedaa13
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 162.6s; refs: b3d7f55391334a2bb43fcc3d7fbfcacf, 9a15d02c85b34adda28f0a06cc017df3, 929abc28b2fb4f1397ac4e3a4077925e, +9 trace refs
- **160.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 05a58376bf5b4f3daef58c10e86bfbce
- **162.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3256; state="title"; refs: 3aa976a002c74fe7ad543684769cc442
- **162.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3256; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5781b81b638545948117db39fb0e5d3b
- **163.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: c5b92dc75d414ec99eab7d8881fef6bf
- **163.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 75a9c90180f044babadbc80f69c68c34
- **163.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3260; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 163.8s; refs: 915f4f6cea224931883fcdd7a9334786, 95efd81c17634440b23780a57b7ef838, 76f5ff16f6954bcbb982b851d795dcd3, +2 trace refs
- **163.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 232fe875636e491a9f720299116d1b48
- **164.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3280; state="active"; refs: 530aab3f96e34c55ac6e0fd04c6aec28
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 063fc904a7ec4165b38be96f6032e2cb
- **164.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 3284}; refs: 96edebf41c4e444a86f72b07e976810f
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: acb649f10c9941f7a28de32964be549e
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99b8a11bf8bb44f88997ab0dc23c8ee4
- **164.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9025248226b4707936a83f428319c17
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8e61b33613b844c6a79580da8fe2ef75
- **164.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 825e35f4533340af993d018bdafad83c
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6e8dadd126b488dbf3780036071fdab
- **164.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da13b9ab09354277b5129de371b3d62b
- **164.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: d229bfbfe6724b5fbbac7f0bf65cf2d5
- **165.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49900ca404554f2d8d8dc25f9f9d5cc5
- **165.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12d5d4b74b974ff98fc3246dbeae4bf0
- **165.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d2d022cb938437081c10a9bf6520246
- **165.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 9785853d45a0476fa591d021c0bb4c99
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a3af6faded441bb8c76b7ffb612c434
- **165.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc9e8e9d4d0b4f168c8a2219739894c5
- **165.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d1b4bc08ce84956974d106f96e1f75d
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: efb4d741f0944b4188592e43d6ef09a8
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a1e8fd713914f538dc910e3e651d182
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd1f5ace68ab47a78c297f5b37893b00
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a374a3bf80c4d1bab4b6da9c73e6d37
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 083dff4238f64fd8929900f68c690c74
- **166.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa8a3aa3e81c4f28a4681203c634ce9f
- **166.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 064d547eb705455fb547037e9901e9eb
- **166.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: af8b4fff384b4b9ebe564cb395c93fc7
- **166.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3328; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 166.8s; refs: f28002e08a0745d18f65e165e5609e2c, d13cab0e7a9844009ea40d5e33249a4b, 8ef245114a6c47c19b7fc0e292ba88a2
- **166.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9b3a1e22b8a44c889068c1396cd2a92f
- **166.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7fd4d312472a40159286dcea828dd167
- **167.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3340; state="title"; refs: 6256dcf680e048c8abac6c34f1cdba8f
- **167.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3340; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 0d3fed2d54824474973532117ae38bab
- **167.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 40edb2f761e842a7a70a5659527bef4a
- **167.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3344; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 168.0s; refs: 07496e46c44a40c5b7c5c972aad95bdf, f9b95acf423941c1880e70cb762b39b2, 7122491a504742dbb9a4ac0220bfb077, +2 trace refs
- **168.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3364; state="active"; refs: 544866d7d66f44b4a1d0d94d975dfad7
- **168.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3364; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 96ac057f3f04446fa1e2229c2bd13e2f
- **168.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 3368}; refs: abdb9819de624a368912643d785600c4
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fef4ef8332249d0bfe5ddf48e5e1f7e
- **168.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f2f165f663d4ba3b472274d8015e5cb
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47abd885bb934d5f9839a98a8a608c25
- **168.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c072365a2c084d11a22fd421df7323ef
- **168.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1bc84e13219742e6b3738dacef52ab27
- **168.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 68717f983b034fe3a9924c57d13b082b
- **169.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 008116cb5dd44b6ab060d52dceb083d5
- **169.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 169.2s; refs: 325822327b534fe3ab370b71d2ac1cab, a0d6f40375bd4c7fbf3e2d89734250ab
- **169.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 936f362c845e41ebbfae3ceae861d4ff
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 346, "y": 325}, {"buttons": [], "duration_m; visual=unclear; refs: aecb12e857874e2c9e7e9f8933a03212
- **170.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [346, 325], "release_at_end": false, "start_f; refs: 4b83870eda194d45a183fbb1bd5ce553
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 346, "y": 325}, {"buttons": [], "duration_m; visual=unclear; refs: 3b85ff3322a54fbc82db4e601e5df397
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 171.0s; refs: 791e1091223d49f6820d9223a40b0149, 0c02cfd4236b4d308dcecb6df2299408, 54e4bbedce8a498fb723386bcbab6421
- **171.20s | G2** Lifecycle active->title; obs=gga-1:off_line:3424; state="title"; refs: 071bce744d5849c8a0edb2bf6f05d1be
- **171.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3424; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d751801464844f58afe86d8d04073dca
- **171.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 61e8db70d3994b60aa7767e2c787d3f6
- **171.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 640d50ea6b92448f8a676c548a2b02ce
- **171.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3428; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 172.2s; refs: 781eee75a77b4dffae2706e25fb4a633, a9cf699e43314909b14b5fcc1f4471f9, a7e953ae01684c308d8a115bc8db79e4, +2 trace refs
- **171.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 101b30e1d1a7417bab7a5f809b666e87
- **172.40s | G2** Lifecycle title->active; obs=gga-1:off_line:3448; state="active"; refs: c31648bd379b49348e671e4a2ca14518
- **172.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 173.8s; refs: 9a9118679d4c453f8ab886d451d2b3a7, 1bedd5a553f043f0aef54c06098975d7, 25f85445d66a433c86de893436602f7e, +2 trace refs
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a128e23fd6e5445b9c104bee7596e30f
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 67d9b93b14074520a67a33eef6b0c014
- **174.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 3484}; refs: 5b3b3845f2d24b709249015162515638
- **174.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49526eb1eecb44c0b6b8ab5254e9fd15
- **174.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64592e8863e04b77ac9e6d01bf66cd34
- **174.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 0dc9114c79534c99b5286936bb9d0156
- **174.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fcf3a0d0ef34893a82733865fc85c28
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03d27ddbc12647669844142f775475a8
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae4d675f09114f22ab4a1ac017e9d348
- **174.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: d8da5f48e36449f29adacc0a9eb897ca
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5356a407730c4f8a85015f926f09d2a5
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92e0195b62b44b8c952b136f45d4fc22
- **175.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecfdea42c9e541328e6e7267964b1423
- **175.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 38239c20e42748f7a6c177a95613b05a
- **175.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53759ada857743048d5b7d2a1a442dcc
- **175.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eaf7e195218c4142883ece9f7114df7e
- **175.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be7b3bb1616b48949621876f5c0f4893
- **175.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3512; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e30d799f1c7e4a5db76f3c80ac39aefd
- **175.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b4b3944e29b48a4ac8ca92e5138524b
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77c6914a56934b3989536fb7b5af4b18
- **176.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35f24e5e74ca4b94abac5636f75bb0a0
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: a247d636428b4620a0887468e4d50ac8
- **176.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a399c229f0e4625ab19b052e8a79666
- **176.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 358d728ce55042059d66a71960cec460
- **176.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e758e0af8d204532bebf40a2a65e4e44
- **176.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3528; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: eccc2e465fa2485d9213bdd615a6fddc
- **176.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c25ffffbf2cf496a860e3d504415789c
- **176.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efef46de5c7f44789de63276aaeeb8a4
- **176.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffcee2ddbd9141d4975866d45610aac5
- **176.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6e407f64f956432f84e1c29f3e9e6fd1
- **177.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c5d96178ecf4da58186ad437532f9ab
- **177.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a19eeb91d68b40daa79568cc75ef255f
- **177.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ed1cacd7085493d900846a662516a5e
- **177.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 147b7aa95c8447359cfb55f7aeabfe6d
- **177.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 978f84b6c4ac4f80a5d05c06bcf7427b
- **177.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9be22a1aff3f4306a53a3b259574589c
- **177.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43940432b036401fba9b7f937f6e373e
- **177.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0d1b29f251db43a9aff6e56d4ad26a53
- **177.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3673aed996c14cdc833536917252d7f9
- **177.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5bfe9f00ca1a4ec696e7e511c7fdce96
- **178.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5972fc0429a4f2e99193ee777a6679d
- **178.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fc1b708381574a21912c0703ccd4d86a
- **178.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ef3a60aaef84df18c834d8c0405169c
- **178.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e6a703e35af45a7afc13e78460903d6
- **178.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8508992de2b4299b335f2fd3a4ba290
- **178.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3568; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 713858d67dd04948a3f4e321095eb954
- **178.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a6b58872a5e429999650a5cf2896deb
- **178.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8851cc111a28414a841b81733b1cda5c
- **178.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f6a4b4b06fb43f49880e20bd2c9de30
- **178.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 41becdcf433c45948fa4f9e314484d78
- **179.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d863f30a0fe46ee9b091a1568da7aaf
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 179.4s; refs: d37728d469d045f6a9540df41b44f09f, c66104c610ea4689b4b6f65705f6343e, 0391535028554d3082acf6312abbdc9e
- **179.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3592; state="title"; refs: cf7211dd74074a2c8b3b1bb8179a8e48
- **179.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3592; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c527932eef104755ab5ebed7b839612b
- **179.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: aa050b7cf3f643b4af3236ad0ef77d4b
- **179.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55b59fe7bd8f42a0a177ca0e25992934
- **179.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3596; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 180.6s; refs: c652b86eb9924a71887003e955ead038, 89b4d8d2c90749dfaefc9b45042e1a47, 15e754dcc0c749db93236c29d2f4c794, +2 trace refs
- **180.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87071c348a154632a49ab36012de9244
- **180.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3616; state="active"; refs: df74728e276f4be18fe2acd986ed562f
- **180.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 182.6s; refs: e8400b976d834b7e831d20002980ef6f, 78ef84a5a5fe4f1085a093d52be8ec93, 6bf308e55bfb4b13b274e452b3bdc2e0, +4 trace refs
- **181.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e8a2aa8a3b1b4c5e92e21cc67e993f17
- **182.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: c102ff5ce61048669426d49074b5f660
- **183.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [346, 325], "release_at_end": false, "start_f; refs: 105efb762f5c49f1bc7d09ad38da12f4
- **183.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 346, "y": 325}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 183.8s; refs: d130bac7bf7743c9942cd2f8c9b32035, 66815f59260c4c7ab0b3bc4d7b3fd264, be33714565914c56a5a119735381a90a, +1 trace refs
- **184.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3680; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 552a6cc1d7d64516b6bd9492e1a00b5a
- **184.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3684}; refs: b17af75dc39949feb6cc4e8f337b13a8
- **184.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8b7d443764340ecac333543d7089946
- **184.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 266439fbe8664d339dea76b0d47ef2cb
- **184.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9c195bec787c430dbe48ceed0430fc3d
- **184.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bddb1d2667da46b7895363c29ee72a7a
- **184.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 014e06b6372c473ab25af3bab9c88ecf
- **184.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 11a8cb4719be44cfbca7b611368d04c5
- **184.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3ee67c1417954ce1a142ce40b30ed233
- **185.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9c0c1b2c0264d8da9a6a8730795ceb6
- **185.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66f8331c4ae046ca95bc61e5b84fd022
- **185.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29cf369ba7164ad482b934489299c8fc
- **185.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c2125e1aa825449691f27f05127c4c21
- **185.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8aafc8172db54637858450ec2ee4923f
- **185.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a874fe3c47f745718bc7106fc84ef65f
- **185.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51b241248e164692af418c1b3d5bfac9
- **185.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0cfa66e85fdb4a8080afc5ea547adddd
- **185.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da9cea4ac7374cbdae5f668d7ffc9cba
- **185.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24037f6e5d8245dc8e48d6640733128a
- **186.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e475fa7891494cfba3936da8c2ecbeab
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 572148ee794244c2abcee40cdb7e2d39
- **186.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72c15784c2e14305904606b3afcfc393
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 187346d3e3d34ebd9aa0300be885e1d6
- **186.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8631fe4539a04484aeea62c62c434436
- **186.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3728; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 187.8s; refs: a13864f36bc641a481a01d1ea5f33254, c96a005d9fce4d67bf6016f708e99b29, 9c16cc9e60e74af5b5f34c1c9f4f8450, +5 trace refs
- **186.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0d1d4ffea07c4596ae3b336885c4cd4a
- **186.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 25e1885f847441a7ab161e559901c78f
- **188.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3760; state="title"; refs: 43935cf9cf9941f68b454b9447439787
- **188.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3760; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e7c14817a0d843e9bc513584fcf32ed5
- **188.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 00e79fc9f5b24131bca30baa6233d9a9
- **188.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3764; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 189.0s; refs: 4a11d55ef9dd4198bc4b98e4ff42f99f, fe4408bc6c02427f80396d68c2ea8e2d, f01bb93e7b10426ab10e997d5c958bd1, +2 trace refs
- **189.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3784; state="active"; refs: c469f672c8ec48418573d631190bc957
- **189.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 3792, "steps": [{"butto; refs: 01669ed086b947b2b0cd8ec5f13111e8
- **189.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbe28233ef70417f8c45ece9b16c7b00
- **189.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 194.0s; refs: 91ac99d4c86c45189d9209d6ab1ffc64, 1a929accb8c34210ad29d19c7d835a9b, 74cd0c9c3b404d2fbc0bbda70a7fcc01, +15 trace refs
- **190.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 216db119e6384c8d9ae9e1c7569b1daa
- **194.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3dfee1ff3cbe401fbd24a6337dd34354
- **194.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 3888}; refs: 74255ac054b7441baa65bcf962236dbf
- **194.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4c6c4716cb043fea33898ac77522db5
- **194.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45e89f780b014cdabbbac59182bb823d
- **194.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 86b87517bd4a49a1badfc2fd1230f3c1
- **194.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75e170f929df41008ec3499126112d76
- **194.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ebc671843d74e53a0e895cbecf5c7be
- **195.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 777d5fa5eebd4ecfba83901eaa8fa292
- **195.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eb7d8985a3c44e5483436f0fec7757bf
- **195.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ceaeac6b43043c79185df5c1f13cc68
- **195.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d6aaa18ee8df403c942ad0187af0c6ed
- **195.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4df08cb45f87426993a6e99910676711
- **195.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 614851562c7d458fa5115422f4d7e7e2
- **195.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3dc17994ef654e97a1c92ff556fc4678
- **195.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23c411361caf45da9155646e0c420466
- **195.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a0fe3d2490341dc87171ecad093b2fa
- **195.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 14424fca4c514e89b2e742902c2fc986
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3dd2c826617a4b8f82939e8d0d2e7012
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ccb22f0d3a274ebd8c62f37d404ffc54
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c5f9b800c61402b8327832d36b254ee
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 78bd962eeb134b87bec977f6ea5ba4d0
- **196.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6479f670e564855806d1c6f4b25241a
- **196.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ae3d27321c7475ebf3a66e54a8f36b7
- **196.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 976a323ca83546bba12ec08f8369d6dc
- **196.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3932; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 196.8s; refs: 5ee32e155fc64fa69b9c3b7ce28c5900, 16c1890efdf94cc299d5a05ef71cc5f4
- **196.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e0e804dea5004cf4901495d05d226a7d
- **196.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3a414b3c7df644628f40ef648d457efe
- **197.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3940; state="title"; refs: 733ba92771a2418ca329b29e31436648
- **197.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3940; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 55956a62464a46aea1ddfe86ba247478
- **197.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7f42a98ebf994df7b3809ad48c1a78d1
- **197.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3944; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 198.0s; refs: e8d6c80c937e4b599c44b555ee5673fb, 4d02a9f15b4f4859b54517bda4d79934, 8244d23baa494773a3c250d514c4ae3d, +2 trace refs
- **198.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3964; state="active"; refs: a4604f85218c44039d960cf3083e24db
- **198.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 790c67acac0f4acb916ba45039671282
- **198.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 3968}; refs: a57c4bce76a84511bc38b3fbe3760198
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54fd56a4f0b84abea51217451d05f45c
- **198.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76887d8fd7a94ae688a1a72fc2bcbd10
- **198.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f257e4ab57284ab286b80cd4ccb6b65c
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 58870bb9bde14ca780d05ba723308fa9
- **198.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7abb69c11edc4151b9f58f439ee87c04
- **198.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e81000533a104affbb217ff9e54c2a08
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 210f765ea3e44aa89de381aac3f1b117
- **199.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 90afbee0568242ffa01f1ce8b5be7896
- **199.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4d8f202093447919463e38ea923b26a
- **199.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 201.0s; refs: ec53286fbe874ae2a1890b821cdb9d4e, 23e40693cf9344d3b53465765b13a76a, 0efe4ee45f31462da50a3083b2da7b24, +7 trace refs
- **201.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4024; state="title"; refs: bae7a09f519d4f149cf803c93c217151
- **201.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4024; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8bb2b24f972e480493d357298b635d07
- **201.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e9bb154e232347d2a2b5055a371d2b4e
- **201.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: df91712b4dcc4da2a28042f9382bec36
- **201.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4028; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 202.2s; refs: 79688fca9b6f4d5789663d90ec89624a, 3a4e7deb7d3942b784b314b7980a5bdc, 8ce71c40618a4eb0aa9b16e0359886d3, +2 trace refs
- **201.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0002721738f84d6b932d794b021c0cc8
- **202.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4048; state="active"; refs: d2d82b590af34a22b9c75aef99e62640
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 204.0s; refs: 50b87a7eb3124e459ac395d02c48534c, 1449dbcb86f94846abc73990bba46c40, dfa1d27849e146d28d871e95f596dc99, +3 trace refs
- **203.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e23413d58d8a41b4bb5d26c6072e54e6
- **204.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 4f0391ba8b0a46f4a803905dfd9fa6cd
- **204.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 4088}; refs: 17153a4265aa48d3a620f9e81281c284
- **204.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2124cce44284869ad2cb956be35c04e
- **204.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 446c12e6b2254e89a50d466c40a4ad51
- **204.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 90ceaf18166a4979b8577b11dc008165
- **204.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb3fbdf2f49348c78584c0cf2976881c
- **204.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2894fc2872574692a8378db1948fa2e1
- **205.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 136a2f2f8da8451ca3cfc89c479c19c9
- **205.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: dbb5a8ffba0a48a4a17ba8e29318da4c
- **205.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4ff4ea4344e4e70b9a993aea858b73b
- **205.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bfb038c95554eba946ddfac6b384715
- **205.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c040b6d123d2467d9e60d7fe5597270a
- **205.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4108; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 206.0s; refs: 64e124f77b4644d098b5ff4e2972dce5, 2e3edabad4bc4bc498abe7d468e26d43, 18cb31bfd5ba457dbb7f6558ed041f50, +1 trace refs
- **205.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d011e1ddfa8a4393b73f55151f431ddc
- **205.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2dfdcaede77c4ee69dca9219b050ac88
- **206.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4124; state="title"; refs: b5fc317cee05422ba3c8fbf65f20c858
- **206.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4124; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f7c0ae5ca7fa4ccf9f1f0639db41b6a3
- **206.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 4f95d60b0c1b41d09c9dadf5f131dce4
- **206.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4128; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 207.2s; refs: 9208a2833fa04cb2b23e3fb70244a7a8, 4ea541c793ae4cb49dac4fe892a81d17, 9e8f203ac8ab4073b29fddb9a064927b, +2 trace refs
- **207.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4148; state="active"; refs: 542a622c57d24a279eea25225ffc411e
- **207.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4148; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 48296fbde7b941e795b636bec7f15a64
- **207.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 4152}; refs: 871d0ec2a4114f7da7b28a41e9c222a4
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7ae5d9c3e224170bc6a53983e7682ad
- **207.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4152; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 75a2d758288e474ca1bb81bca33fadc4
- **207.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2844152e2b04d119784c9fc8fcdc6f2
- **207.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b1e0e1f2d51e4d3cbefaaef06e7e84d5
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7899716a5f4542899838bdfcb7426db3
- **208.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4160; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c9a9c3be1e448679e430477f6941b32
- **208.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f389a6557e34489dadd85e5dacc5316f
- **208.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6d46b4e86b854b72a0f6b8752a59976d
- **208.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a23d152e12c8455eb2a708526656a84f
- **208.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4168; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e2b491d955f4aa8a58b7ad5aa2c59d2
- **208.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5da7b26262940e6a3bea5818c634fca
- **208.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8f9587f98b3148d2bfefd2cae8f6aff2
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad8456bbaf294431b8c35dd3231d0124
- **208.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4176; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae2d46e81e844238bb3339b18f01b584
- **209.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49ebb025bfce4376956b94f1e68409c1
- **209.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c9cda5357aa94d5ba4ef6c5a2369b678
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ed17469723747b6bac0090d9aff8b26
- **209.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 210.2s; refs: 0e00832d456f4cbb91496f69df9fe686, 50fe5a8dce924cb9b25872c5a4b4bb40, f3a09b68c093450b933c6a2cd78f8761, +3 trace refs
- **210.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4208; state="title"; refs: 7c4b0cfb06824e96a5c900d5867221ce
- **210.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4208; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f36aac0687dc45df98129218c928bdcd
- **210.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 72ca32685a384b41ada50adf4fa1fdd8
- **210.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1d45bce9d9204bb7bf48199043b5d06b
- **210.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4212; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 211.4s; refs: 17a74a4a471543d2b8c0aae87b19ca09, 726eceb918a44e3690ad42860a9b7a73, 01e2fa0eef2847a7b9e06743e5a78451, +2 trace refs
- **210.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d8a3e1ecf69a462380994d527549f019
- **211.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4232; state="active"; refs: c98faaea739b43eb88ec9bca2b86f377
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 214.0s; refs: 76863cacd60846c08bafbcafbfca92f7, 61824dc40d7846f88f3387bb135fd497, 4ca54d9e105943b9a250efd5cfa4b2b6, +7 trace refs
- **211.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 68d5c75fe91f425781d42b8788bf006d
- **214.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: fade2f7f14874ab2ac85da940c9475a1
- **214.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 4288}; refs: 79a02ac19bb54d518261d934e4953d36
- **214.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31613c2ca58440f7a33403d352a9c187
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0e6537f292594eccbff01d133e97807b
- **214.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0f893a0ce10740dab97493224424e809
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 096e906643de4e0bb105c0a79425450c
- **214.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9c8985ccfa541d4903472d8eccf7b79
- **215.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70ac30561b9d41d888bf4e3a2695ffb1
- **215.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6ac63519c8a6492a83c4c6ff00a6472e
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a715a7a86fe94cab9ad3894af26f9675
- **215.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f5385702f81492082d7b3c1d1825f92
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e3a2c158eab4c7995c661c3f455ca32
- **215.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 7aa6f526923240ac9c8dd80a6fa6bcc2
- **215.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b13ed0a1fc4420195b51d354d4cf179
- **215.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff841113c5a34f42b8911b2144439ed5
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95c525dcc370455aaa918297664f8ae1
- **215.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 7adfbf88ccda45488a913e65a33f57e0
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcb62ce7072c4f7b81cc4a5fa11759bf
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 55cff0bc424143dea586e361b3c9f97a
- **216.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d813d6aabf1f4ef597c88adaab92a51e
- **216.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b6e0f3af76c5413c85005f7e06566feb
- **216.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6303a2589f5e4e6a9673aa9e94a40361
- **216.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 561d30a0837c4cd79ffcb38a89e862c7
- **216.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b277ec8091244998a306c8fb28ec4504
- **216.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 94a2eef797394bb6859b959701bb13e3
- **216.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4a55650c2e14bb7b25fc5913e574cfd
- **216.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae8cddd9e2284c4b925c61db991468d7
- **217.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a167ed072aac4ca1b4fe1ce43b0a7e7d
- **217.00s | G2** Lifecycle active->title; obs=gga-1:off_line:4340; state="title"; refs: c41e2e48065f4d72a923d5d2136cefe6
- **217.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4340; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 149e73f5eee344e78b37bb228975e442
- **217.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 17e11aac334f420f89f3642ed37feb60
- **217.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 95227d2ab20c4aa3b635fba3e2473968
- **217.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4344; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 218.0s; refs: fc596e1296bb4d9a9e512db338070968, a0bd2c3802a443bcaf638fa2afa6a082, 24cb45d069514e22af3343750f77ec95, +2 trace refs
- **218.20s | G2** Lifecycle title->active; obs=gga-1:off_line:4364; state="active"; refs: 74ff54cef5b1421d98ab345d7d360e0f
- **218.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4364; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 219.0s; refs: f55ebe4288c640b5a329b461e4e1b063, b676cd3f7220404f9a9089be40a1a002, 3f4547621a034d809a1619f15c408bc3, +2 trace refs
- **218.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 75e8bbb904a14efcbed41944242cef37
- **219.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 221.2s; refs: 807956da45dd4fa08365c7dfc759ecd8, f4afc7fdd2ca4a0089083f7b6bb03554, 29779f0ca2844d83b8dd475c1e5b3acd, +5 trace refs
- **219.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9cbaec7c3148427b9c24f0e0583d20e4
- **221.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4428; state="title"; refs: 926aec34d2b74294901b5cb9dce04b10
- **221.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4428; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ceedd6e4892643a98a0fe290e6e9b362
- **221.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9ff8a6af0a514ed8b7ae283d47c8d67e
- **221.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ce1ebf02113c44f698b9d86f84fb5e7b
- **221.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4432; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 222.4s; refs: 6855a349a13e48f6b6fdf6a5aa2e3ecd, 247580fec2cf42138ade4044fb476af0, 14f28f83c1584a199eff94385fbfc5da, +2 trace refs
- **221.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17bf8ff3dd534918b22a4262b39f795b
- **222.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4452; state="active"; refs: 4a6ff4b4e7814e60b0f2841c22e9e663
- **222.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 224.0s; refs: e2ea329cee604d3f848c15a54910e7b7, faf8e66b64774a8cb998bd94aa2fbb68, 52e63585d35c4dafa8e1b14dd5157c1e, +5 trace refs
- **222.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f1dad907b14142078808eff2f1344563
- **224.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4484; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 051abecfc83c408e88963fd0c72d5650
- **224.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 28371c1b425e47a7ae0ab787a24ee42a
- **224.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6f22aeb921ad4a20a42c3deee7bcbefa
- **224.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 30ba5f47e7c34ffc89a7b543d77e54d5
- **224.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3b3e90dee2a34a9581ee114fc6eaaebf
- **224.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4492; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 226.2s; refs: b203aeac2d7e433ab9f543eba2abc5ca, 7125167c33bd4c39b69f3186d95a58c6, 58f9e145e68a49b1b35d0562d6355e7b, +6 trace refs
- **224.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c43921d82dcd4551a3c2ec255acdc809
- **226.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4528; state="title"; refs: ff621acb4715435abf4bcd2431aa61f8
- **226.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4528; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 0dc6082ecf6a4ca692020ef0adc264c1
- **226.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 4e9b3b5f61aa4c29a283b5dff5d98bc5
- **226.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4532; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 227.4s; refs: ec9ab6cdf96d4c469ef2c648afd32d6d, 56ce56d796e14ddcaec65a775d309a25, eea5a35cfc62480c84a0ceff3910cf84, +2 trace refs
- **227.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4552; state="active"; refs: c2986698edc54e4ba717e5b7769b250c
- **227.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4552; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 229.0s; refs: 119d2ff73e5f48cfbdac8fe1f8814c8e, 3f16d2aa52db487fb9f11410f8c97eef, ba4135a918c744db88938dc7f0dc120c, +5 trace refs
- **227.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: c2ae6a7c9b194c9d81b40728eae655d8
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 234.0s; refs: d98c09d08cba42c7a385d7b3c3b7d71b, fa1efe2bd12749feb906d105c992fd27, accc278456604275b7457dc8bd47cde9, +16 trace refs
- **229.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 491a91df7ac944449f50798583d4c112
- **234.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9ce2dada1f614cdb9abb1a0f7f605315
- **234.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 4688}; refs: c59320e907a64ebf8027eb012d5e4f11
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: db397d85d1064aafa2408d55b80dd728
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35781c085f9042e695d80e35f4bc2184
- **234.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d6a212e91d3a4335bc755de8e875fb32
- **234.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb4f9b49a5f14017b774f4afb974fe10
- **234.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7ee23b83126349f687665e5bf13b37fa
- **235.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ab2b54abf14471fb724d17bdf89e569
- **235.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9b33465c6a29464689b4422fd1f5d9f8
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60623a3b4cc3416c8078a6f815a9e015
- **235.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 031ab8b6471347ea91b24d0f2c6f06e4
- **235.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 446f9f422b1a428ea35efcdb4868043b
- **235.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4708; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 236.0s; refs: 3c0d1592411d4c06a0f61447cca2ea2d, 604e8e3ac8c445e89a6be493dd9dcfe7, 0409cd82326a4e70b52caf455f0fd8e3, +1 trace refs
- **235.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7836f8fb9734401eadca96a6155fc37f
- **235.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 85752eef6b544c5fa03d23fd2c415104
- **236.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4724; state="title"; refs: 5bdff02b81254af2a6860441b6cc9ded
- **236.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4724; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 11ae3308970746a581c4cb5989f23867
- **236.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 371fdd6d70484347bb49b48d449e3cb7
- **236.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4728; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 237.2s; refs: 86bc984b7d6f44ca981d36fb31a61378, e74f9182ccf945aba82257268e7c5843, ac73a07325e34dc4953fba157aebb424, +2 trace refs
- **237.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4748; state="active"; refs: 64f6bcfe2d8c4d71813405d9af765bc9
- **237.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0cb343d22eed43b9a2e0c09e52c121c1
- **237.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 4752}; refs: 20f0403873564e5c9e3de322db60c33b
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39ccecd444d24a019d9aa14a87aaf57c
- **237.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5b90873f7634759af243ff47548d5c0
- **237.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f8c0e08eedc430083b90d4b87a12bef
- **237.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c0161e6d161545cab1115972b2ffc9c8
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cc01dfa6563f43d7ab22251b4073a71e
- **238.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 553cd71590694fe888aa7a222ffb6efb
- **238.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d0c5567c5db144d28e62a0b262bff75c
- **238.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b71e542d447a4bc3ae41285f2aa20a84
- **238.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6243b7d61acb4da380d029966024237f
- **238.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c899ef936e842a7b50c9482252cda80
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41f419a9bce94492b581e1a99d3cf476
- **238.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5b1069a01f214077aa5c3ec250667823
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89a960e835584e67a6e6ced4337fa546
- **238.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d315115e3fb49d18732263ea3ea2596
- **239.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14adbb16f7494ddda26260d170bee294
- **239.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5a80888be72a4618837de00cad0ede61
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95044b0096ca4e6fa741cec7943c6b07
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 22 times through 244.0s; refs: c7b77c1554fc4ca0b0621132112036fb, 628319011c654f8290e2fb40301809a4, 321e79e55f6d4ababb2063efbcd51096, +19 trace refs
- **244.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 441c3c3d534c4e97a548407e78786ddd
- **244.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 4888}; refs: 517c8061ff0f42b0a29d07be5eec1303
- **244.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1ed2574968f40cebce5fbfbc19087df
- **244.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b25df4ae38bf49e987e27c2be0781f35
- **244.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2e354a12f4bc4467871122c5ef836398
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00e75f8804834018b52b2d2747dc3ff2
- **244.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2745bacb285f4881af9086a33f0eb147
- **245.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d21f93566b6b4ba3b18afb8a7d55d1f3
- **245.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7d2d86a30f5043a3b206797bc8f462b1
- **245.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95d4940f3838439c8ba2f686abb4c1a6
- **245.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4904; state="title"; refs: ea3adfee076047aa914be99e5ba6d719
- **245.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4904; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: edf9fa667d9c4c0ca06ac6b542b9fcc7
- **245.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 67ef7e05585e47818172a9b94e159674
- **245.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0b0605c434654be3848f84a1e170f3ad
- **245.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4908; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 246.2s; refs: 7f57db1353c7478685a33123ddb3e727, 10d6e1895cb74ab0879837a5fe52ba9b, 7d2930ff91db45ecbef204fd202057f9, +2 trace refs
- **245.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4045a9bf4824ff0bd2d28a13f953e49
- **246.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4928; state="active"; refs: aeeb2d0c52aa4664ad8593d2bc8395df
- **246.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6403120cba184576b2e24875366eee8c
- **246.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 4932}; refs: 217f9382b9464e239266a17d1c2402de
- **246.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31883aa6b5fb44609e6f43f4c6676d3b
- **246.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4902e0692f734c7ea45190cc04370dd8
- **246.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2509741a89654a089d13e84c72c9c58b
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6b62885e18a143d1ac4ff4f0ad75fd37
- **247.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de766b0c158440b19a049410a9a6544c
- **247.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77522dcf6f8944e0bfddb2d82e605bfa
- **247.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a2040bf5845429a98b2377ebb7d30f9
- **247.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8c2eb250c0834519bbb2ee78eedd1d03
- **247.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ddabfcff7144443aad6b9995d76f352
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ebb4891941b54414b175f928c5582de9
- **247.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 63d7d21b82d74cc48145ebad05f75a08
- **247.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7d5005d9fe32464c85f45d8c7065aa9e
- **247.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f8a6053768f4c54a0a27c795aaf3789
- **247.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c45c41b91514218ac53845dca7af5ac
- **248.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da19423c2c4c458b88f3972cc98b6a56
- **248.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4960; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 88a33821166b49b4a9e702b0a35bb701
- **248.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4acc51d134664f4183d16f1bf698982d
- **248.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20db97c4cb9d4bbaab88a531f30bcb20
- **248.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0a942e4f31345a291979524fc6f18bf
- **248.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: adfc68ee9731479b9794470031925497
- **248.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c55ef0b6747b4c56ba3b04daa7110b7b
- **248.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dee82ec3c324711b7c92f12fe5f77da
- **248.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 954114c20f3d4f34ba3f33fb23902102
- **248.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 676ce6360d884b2da015e08819126848
- **249.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12987aa969ce4d90964d4bc47a56779d
- **249.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4980; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf9171559bee496b9abcdf7bc769266d
- **249.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f28989d2d7544a7981f53d10c5f589b
- **249.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4992; state="title"; refs: 70a456e12d0646fbbbde28e3b585156f
- **249.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4992; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5d4d4bae1fef434d8596fc74b2cad625
- **249.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 72b72e40247044d1bef679bb98d2d6c9
- **249.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d821f1b22a7d4a7380ec2f2778822ea9
- **249.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4996; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 250.4s; refs: 6c313cbe62f94a7d9f5d7ab0842d4386, 6bcfa93d8f7346f99d57f0987e1ea625, 194ed76c9125477bb3a7608efcf9b9a2, +1 trace refs
- **250.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5012; state="active"; refs: a1eaf4b4a02d4c1285ebd9cbda5ca9ea
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 254.0s; refs: c1eac06035c145729b0588b00b269404, e724837f05524347b59c0073766daaba, 1893b3ad71b745848978a4beb84dfd2a, +12 trace refs
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 02151cd90da54770bf42d3db3e071316
- **254.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 95f2187421714a559f72fd88e5c99a23
- **254.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5088}; refs: 13b461d32bfd49f2980cf0dd3d2b9d47
- **254.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abae3f7a55d7443eb3fca42e54ba38c3
- **254.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b389c0507f64472499372352205e3064
- **254.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: cd35380abdc34661b79fa89a99ccc62b
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f37e8a97e7c4264b0856b958b2a09a6
- **254.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac47242e9883486680b995e89ac3d618
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 602f9fd82fe4470da1de64bdcdcbb5a2
- **255.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b6f1d9abc7354918acbf17c5bc52cca8
- **255.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 98c31b1f227241f48e476db74f609e49
- **255.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac58bb61185643e98f9975c5a192ced5
- **255.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 469c7bb12f47427bbdc3063a0758a99a
- **255.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 22c78aeceaa5443c9d2db1def018e201
- **255.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b312fbead97c4602b6043364e2ab3324
- **255.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5de9ac9b30144abc973efd90c4a3564c
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5333a1c1619b4da1a31ae299309a3756
- **255.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 4fc10289a9704990b92dce10584b93e3
- **256.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f8706e2cb4e94d64b5f8e79de89aa70e
- **256.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2af45efb579f4e16981543419fd9e159
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c5ce2ee27b24fc5b10487d0af82efd9
- **256.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 3010efbdafbb441f9df98edb55488b23
- **256.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e1ec4cc5ab4433c8ed144955565fae3
- **256.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d511aaa284bd4b289da2791e104dd839
- **256.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2fd9d68e833d443c81108dc8b757b8dc
- **256.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5132; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: f544fba05b0643f09d69f4386f8f9032
- **256.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 8ee0c737cb2249deb6705d99377556f9
- **256.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cfe418f6042641548d3cd79e191edf25
- **256.80s | G2** Lifecycle active->title; obs=gga-1:off_line:5136; state="title"; refs: 9c1bb42c8ca34efeba7a6d4c6064ce1a
- **256.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5136; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e292e8a8daef4ae69668e0d99445a892
- **257.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 6c06d4aa8f594be587f66f410b8d9c52
- **257.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5140; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 257.8s; refs: e322d5d575f74ab7bee80e50400ff590, ecae22c68e224fa49513582f42d9eb6a, 38a4dc13cb1c445c8c1c3f2e1067da51, +2 trace refs
- **258.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5160; state="active"; refs: b9ecf9177a9e40c9b55be87e26e21cf9
- **258.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: ba35ff21c3e64e4ba719baca4de955d3
- **258.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 5164}; refs: f60542a4fc29432996be7b6b03ada500
- **258.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 61f930299cca4d91844b16c300f2e5d8
- **258.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b0f970f4c07d4f599e0d0bc67dde587c
- **258.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d518eebc9f7c4f50acba762e7fbe42f5
- **258.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 2ea9c24f1c204a778d8c98f70bb9f866
- **258.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dcc80773c191488794f527a8daa7595b
- **258.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 760a2c3933414c4c9bad97a40edfe4b7
- **258.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a28b70c2bffe4d3b948ea068e15f71a2
- **258.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: f86fd58318aa44e6bcff25803dcfd15c
- **259.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 370080ddc5e845e09592b36f226acd7d
- **259.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1742838706844cfb50d94f182984a32
- **259.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0369d71785d04a3e9c7da8bd782b372b
- **259.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 260.4s; refs: 41464c4aba984ffb81a015acfdccb13b, 96b68a3d017b4d1287e562076eab1b2c, 126fff05473a44fc94bab26b8fd2920d, +4 trace refs
- **259.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2d2218e15f36465389d40439aa063c3a
- **261.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5220; state="title"; refs: 5b375f534ab24d978e38c2f25c2473e3
- **261.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5220; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 3223eac29a634743ae510c4cadeb3bd3
- **261.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e3bcc5714c8045a9b912c65d7dc42ecf
- **261.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0579a2687aa2413ca577a49798ace3d9
- **261.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5224; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 262.0s; refs: 874534e9bf3541a7b9f06239cbbf1807, 58163f15905b40b08f9326b0c7e587c5, 59dc65ce04334f46801a1847e883a554, +2 trace refs
- **261.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 046ab0826bed418e9ca61c1dea795afd
- **262.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5244; state="active"; refs: 23b4d1636fae410fa3db3edb0128958c
- **262.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 264.0s; refs: 112503c927fc4e7fbe71cd9ba635bbab, eff35339d6984607a6dd97f73339ede9, ff3f27c026064064b007ccf275063300, +7 trace refs
- **262.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 04694ac3434a4739a64d55bad37d8861
- **264.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5284; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 8714cf4c82834862809cf46a205cbf40
- **264.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6f71e60e12cc4655a475f777135c2a1f
- **264.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d39b3ca5d0504a96b424a9897835b40b
- **264.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d2857bced8c46aab1462ee2929f2c54
- **264.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d7157fc296c45acb77d0de4342801b7
- **264.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 94f0f247d9a843a19068da1a1fa4d210
- **264.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5296}; refs: a350c2ae6d3545f4aa02f8e8522cdbaf
- **264.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 949993735a3f449097bf996b3e50fa0e
- **264.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66ff7d212a824b93848c2248a395980f
- **265.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa248eaaede04899a5c316392eaf5dda
- **265.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 187880d9b8044b739deee6f6edc5b9c2
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1ad798f86c042b0aa95fe681ed27db0
- **265.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ef3f2c3ddc741b2823cdf8c253d29b9
- **265.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d3f5dbd4b524c5ba2387f3ee142ed8d
- **265.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b8e2d3d16a214da8b649eab9a6f37a38
- **265.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5720075e18e44d7dbfedbcc76bf48af8
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b42ee36bd4d4ed9ae07103e87e7896a
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d6202cc4c234c7baa87a316ff97aaee
- **265.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 18cd7730ede14dde89e13e3a015e1fc0
- **266.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53071a6a2b6d42079712fa32bf51c4fd
- **266.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5320; state="title"; refs: c8a184a660f348e6959ecc154681feca
- **266.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5320; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 46465bd43edb43889eb58bd9aa570c7c
- **266.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 088503f1d1144f4dbb20d27ad7506e13
- **266.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 71bd09e22f20463393167ec783077240
- **266.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5324; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 267.0s; refs: 068ee42eff3a4b668e9eacb63da31e85, c19b220f830949c9b1dc91526ca958bd, 5d934fef3ab04b3892c404bd3ea85320, +2 trace refs
- **266.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 54e8011a630548cbacc89743d253b94d
- **267.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5344; state="active"; refs: 6d506f55ba7e422a8b8ab45fdcf93c18
- **267.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 359ff64cadd045abb0fccdc25bab44e0
- **267.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 5348}; refs: 73129c28b1154736981942c64d4da513
- **267.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c0941975ee14ea5b77f20c1ec79e9d8
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f80c97c005840d6b2c6e2ab91fbbfaf
- **267.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 884af07e62874d99ad49b065f7c08420
- **267.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: db004172e4f74baabe2df03f814890da
- **267.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5597e87d256a480788928ca2a54b68e3
- **267.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4526d344579f44508312fd8ce6f1a42b
- **268.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ef4191397644386814292af2deabaef
- **268.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 5aa4574ddf4c4b1da16db0ffd8557e26
- **268.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e45322a6e22f45ea9db179d968cac6f1
- **268.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1a5391a17854dc1b800df312e106b27
- **268.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5527dbb8a6743c7aef7c0ecaed1c51b
- **268.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5b30206eaafa420aa537961880114c89
- **268.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f30eb31b40d4e18a739bc1569dad516
- **268.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2091cbede61a4adcbb7ab5b32a467471
- **268.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c70d3464ef14aa6a40e225f2ae68170
- **268.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4917af18fb464ccd894b9e569aa8224b
- **269.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32f0861ebd0144088dc3168458b322d8
- **269.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47da373a05914d05b853b867b0eb56ad
- **269.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6da432f7dac343d59f7630b9d4399241
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 269.8s; refs: 2d4b578bceb64f3393fe216a13617c0c, 8fd44c4e4f9f4c64baa2c37c2861b0ff, 6e1bf418ce3443fd806d31f027bca614, +1 trace refs
- **269.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6a9c57925af841e7bc5d3ebe97e610cc
- **270.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5408; state="title"; refs: e00ed142cf8749339d44222f16282243
- **270.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5408; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c1380a3f59ed46c59ba084e09da1379e
- **270.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 8cf77043b9eb43ccb50a8cc286827daf
- **270.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a2d13ede5c0f439cba0f8eb877388121
- **270.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5412; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 271.2s; refs: b68531e2c7de4c35ba6a901068574b15, 5aa5f32bc7cf472bab378641442b4311, 774880fff21b4f67a501e58b3e6cc563, +1 trace refs
- **270.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f9b8fb78173417e8e0f652dc4b86cdb
- **271.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5428; state="active"; refs: bd05d13af3094148920831678f077e48
- **271.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 274.0s; refs: 19cdffb7e5714d86892fb6b840adb980, 821e05d957194b0b81d43dc297f72376, 436688861ef94d27b39abb9c7457f38c, +11 trace refs
- **271.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58fabd493cc543d790b009a3009ddb24
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5484; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: c13089b5ef034987a0bcbf16b919eec3
- **274.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f6e5edd9d7cb456bb706da03f66b4cb6
- **274.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eb8b140cd96f42afb99274949fb0acd8
- **274.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2a0f43fe2e14b039c19d399c353b6e5
- **274.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3038df6106a147faa3edf3990f5dd2cf
- **274.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5492; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 275.8s; refs: 334cbec5ec4c4cc0a9e7b169004c0a1f, 2b597276d4cd40e28fbda5698279a37c, 8fc9b36dee454700ad4d9111dfb3d414, +4 trace refs
- **274.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6653f33a14444f8289f91ec232044585
- **276.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5520; state="title"; refs: 09b80920104a4b33bf14115561e6e8f9
- **276.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5520; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ac0a36f705fb4740a7040d4df892777d
- **276.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 88c3356cfd4d44428186663982c1edbf
- **276.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 277.0s; refs: c3d5525125d8412fac4eabde5aed8fed, 3c348de48ea5441eb1bf021a476d3bb5, b541044df8524c46b4101b6a35a83141, +2 trace refs
- **277.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5544; state="active"; refs: 5c6881429fd2462d9b639c9324ad4447
- **277.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: bff4b5bf6f034bd48a1c5aa4d2aded67
- **277.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 5548}; refs: 8d1037cbf654439d832ebab6eba3ba70
- **277.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cbf3ffb22924282a67bb8fff45b6c5c
- **277.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a32b860d3a434caf82cd0241a1e95b12
- **277.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f007e0d35d904e5c82d8dd4fee35370b
- **277.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 56841135bdb74e7a897d801168219232
- **277.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3943502b5b3b4a3bb633673da4c88262
- **277.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc6d9b80f113467cb9929ac919c0bf8d
- **278.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80bcb5a42cb64d3ba26668f9731b8f6a
- **278.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5560; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 56bc374a2a674c559e7d0c4eae0097e5
- **278.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eeb388dfbb804b43bccd9e981f6fa354
- **278.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 669d4a6e73bd40af9af03cf40d1a9e30
- **278.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a3a2cfbbd3a471f9b250ffe745a15fe
- **278.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5568; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 279.0s; refs: 9c698603d1634a53a1d3b53704f0698e, 0086856690de4c5480fd499e6dfc9f0e, 85e24ab6cb6b4e908bdf5cd389b9ede1, +1 trace refs
- **278.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ab6ed063b8b24543ba0a385ce01bcabe
- **278.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 04b9e8ba556c475da20d92a2eea7d0bf
- **279.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 346, "y": 325}, {"buttons": [], "durati; visual=unclear; refs: 5496e610595c4e07821c484f2813081b
- **280.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [346, 325], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 54a3c8016dae41bb875256d6a70b680e
- **280.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1fcf9cac2de848fe989b387821ff55b3
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: d84b2219a9eb4ccd92ae3137cf488c9e
- **280.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5604; state="title"; refs: 582c2eafec9c4255aa9737055dfc72e2
- **280.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5604; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 54e3ff914b9647ddb2123f894bd27587
- **280.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 06264d376a684921b66e11eaa5b665ee
- **280.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 86703ae40e6745108484c7ab8ca3024b
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5608; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 281.0s; refs: 65e64d8aa21745b194aaf280633dd6c8, 340e192204bf48baa9c4be37b390832c, 9cd739f381da4d44b0b07acd650f5660, +1 trace refs
- **280.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edc04343f83b49b698d35c4c81960d20
- **281.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5624; state="active"; refs: 5de54719bfc64c3387c5955218c604bb
- **281.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 283.4s; refs: 6f55c4a1620741079d7c406c3ac6ec6f, 046d0eda729f48ebae44237c5ffafae8, 253923e7ba1d4f7387d7815c4d74f3fd, +9 trace refs
- **281.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cc90f7520f2a4a7d81be1504da5eb231
- **284.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: a8a838b775944f33a1bf360e68a34fed
- **284.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5688}; refs: 8aa498c6012d4e91bab7752f4d197914
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa584b1aeb1f400da27fb2ee3748f054
- **284.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 646df9c9668b4d19b934679e962b0338
- **284.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2d1d5aa6679349fb8b32d19c83a0a0fb
- **284.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73b07c0468764f599acf7ae6225f55f2
- **284.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37695211d579436caf09a1a8d47dc619
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec8707c45ea349df94fb13e6ab6427a6
- **285.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3535c886e41249b08df698eee4c3d9bc
- **285.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f01b177e7d9a4a638510aa6f1394e75e
- **285.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7d1f6aef6354e3bb83c23f8af48054a
- **285.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93370b3f53a0427490afeed929245172
- **285.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: bf784d46af314c54b2217778e1bcec84
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f51dd41ba3a2438a86c7bacdfd78bf9a
- **285.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4249f23cadc047299e665198377cee67
- **285.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b87860fa5c2e4db1b5d8fcc2df681acc
- **285.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 34225d7033224bf38a3ba2a7fbb90b79
- **286.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 891e3d2fa00b40e3aa7b58756d5f4cd8
- **286.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8ad5fd9602f4961955a8976a2395076
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60ef5c4aca644381ac52fc02fcfdee18
- **286.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: f283fb487776433ca6d0c54f2d97dbef
- **286.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 451e5e4d454b4ff9b1d0ab60faa8d105
- **286.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23548ced3c7a4a88939c835aa4fe070d
- **286.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: abe28a76bf0c4821bbee5e3257ac4293
- **286.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5732; state="title"; refs: b97b5e5c433447df8e9aa3db263480c5
- **286.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5732; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4785041ea21e4d129e02414802e2f839
- **286.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 18310c113182430c90c73521ae9c4056
- **286.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9de8b02659164d508432bbf5c11092e9
- **286.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5736; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 287.6s; refs: 4966381288e445f7996745d72e811aaf, db3dfc9915dc4f97aacc3ebfb751c7fc, 1c11d9203de9489087ce9ffacc306f32, +2 trace refs
- **287.80s | G2** Lifecycle title->active; obs=gga-1:off_line:5756; state="active"; refs: 16590325a2ed47bebd5cd74cf3b60c2a
- **287.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 38a16f8032ad4e20ba2d84ba907891de
- **288.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5760}; refs: 9b3def99b2e74a61abb45aa177c847a3
- **288.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc9c5fbf5a5d49c38f054da66aac35e1
- **288.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a10a1b662d3f42898b4b681a800cf760
- **288.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5d25e548078a4becabf0aca9207d7ffe
- **288.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b1d3ed4d120b495bbc69d805e308e5bf
- **288.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 103f46fe393a436ea07ea72ca8044815
- **288.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f324e39893ce419999fda7d74e326ac5
- **288.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 417988541e4c4ba99d67053642b046eb
- **288.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 66239e725d2247e4b064367c6d03f527
- **288.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33667ef2ef154060bd745c70d7fdabd8
- **288.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cc8a75d1f164b2cb48a5c886c2f8aad
- **289.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb7f137613574354ab90e929ad49b3c6
- **289.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: cfed02242edb4aa48028a2e895511d04
- **289.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f54b3b8efa8434b903313ea154a19cf
- **289.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 346, "y": 325}, {"buttons": [], "duration_m; visual=unclear; refs: 785621235f46430f95a522db5304146b
- **289.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [346, 325], "release_at_end": false, "start_f; refs: a102d3cd9295482a912e6472a257cbc1
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 290.6s; refs: 3e23ee46601441f9bada517b831e711c, 99acf55687164675ba04e14b2f71fee5, 07faf665f8444887869c82c0c36025f0, +4 trace refs
- **290.80s | G2** Lifecycle active->title; obs=gga-1:off_line:5816; state="title"; refs: e697adb0f2f346c1a2be2e2659ddf1d5
- **290.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5816; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 373fce89817c4abd9d8b04cc1eea2cb2
- **291.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9170755876894d0392c7d6f978e513d9
- **291.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a0f64e732ed54f4195829c69b3c3a4a5
- **291.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5820; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 291.8s; refs: 472b89dede3b429a9b2eaca424f0998a, a22c2a95a3aa45ce815ce8aa46283557, 70e392f79b3f47df9502c9d20bedc936, +2 trace refs
- **291.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61c1bd6f748e4ced8ea4488cf36a2d88
- **292.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5840; state="active"; refs: bf10709dea944026b610dd1858005979
- **292.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 346, "y": 325}, {"buttons": [], "durati; visual=unclear; refs: b07884f5f5864a849bcf27ed3db9d630
- **292.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [346, 325], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b61a7e0b4a3340a3b2e4fb049f17ed57
- **292.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43ee1b1409274a3a9bedb0483ccc7720
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 294.0s; refs: 86198b38e85e437ab8ae27d1ac6419fc, 01f0bfec20194a22b780ddd6924c9d40, 631fba828b694abd9e64ef36a997aacf, +4 trace refs
- **294.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8f47848381b9481ab500e1997538c2f8
- **294.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5888}; refs: 79c25a4595fe492da560a82bb4cee9ae
- **294.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf6a4bd681bc479aa67fe00f2c0bc3a5
- **294.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fec51cd99c941adb33c73409d0cac14
- **294.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 494259ddec4649e7ba5bc6cfa4a846fe
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 732a22c46c364707b81fd6a12d2db2dc
- **294.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 008818e6825e4408b3c14b4809b9502c
- **295.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1066908c2c004b0195bf888003569d5d
- **295.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1be826f7fc974baea69ea25b851b47c0
- **295.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f605788c03f4298b13a1eb6ce00db3b
- **295.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d85b630c27594306b7f35f4afa4e0e36
- **295.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2236920c7ebd41ed9ed81b69bd030dc0
- **295.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3bd4c7a1744b457f8c5574bc0f0e815d
- **295.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e535ef01411483c95dafc0a7ee9d9af
- **295.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2ad4958750240a3a7cda03d440dc05a
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9701e798d8be439dba1febaf48219db1
- **295.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7f4e4764334b490eb3c7f3698f8a6636
- **296.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4c0bc4a09f8f45af88f3b60198f153b0
- **296.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9ebb18169f84416b764dacf6b042e35
- **296.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a45030a0fe524bec9c7fd3f59d50271f
- **296.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e3b849072f0c495c917c7b8ff7c5e2fb
- **296.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e828dddf1334c938108351f40e7d33f
- **296.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a1534ba56c554abfa48f934fb413560f
- **296.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b6411729e6f44fea8050c22365b34ad
- **296.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5932; state="title"; refs: c67aa3f69ec44a53a3c3cdecd93fe610
- **296.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5932; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 471baed7671a4a13bbb3627ff0d1fb4d
- **296.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: bd6b657c91094277b1e9839da383e63a
- **296.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c71b2b5fb2974bf597c5a6447a3cfd17
- **296.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5936; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 297.6s; refs: 5288eb0067ba4f688f28b29071813e28, 91272f5d2e4e4fb08c09722c8b0432e5, 639879177463449b82593ed592fe9412, +2 trace refs
- **297.80s | G2** Lifecycle title->active; obs=gga-1:off_line:5956; state="active"; refs: a690a83d9a24482db19e503fd5cc9bda
- **297.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5956; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 39b6c130c9eb4439b7879a5441e5222b
- **298.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 5960}; refs: 26596ab9ec634f9db264be60388741d4
- **298.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca2778e84ca644b0b90d5bd9858b5cca
- **298.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f706c5768ba47d6ae20606137000540
- **298.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9101dfb925d1406a9bbd1b01869eb5b5
- **298.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b26df317179d4dd0a2e9c3c875ed92f7
- **298.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0db3887f7dac4176bb17b9e436bae781
- **298.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d98c0d81bd3144fa9af14ca8cde96ddd
- **298.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8bb8d11f50104dc09ef6a9fc3ba8539a
- **298.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 3c1a027ed64d4546a5b850dfba5773b6
- **298.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35e12ddffa464e47be9b040a1293cbbd
- **298.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 297b5b756f354e4fa92bf091763f5f7d
- **299.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b04ab2eb0ba04f128474763935c53b16
- **299.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7876a330f9394356a248299be4a397b9
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72365c66a446454aa991451e97445546
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 346, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 299.8s; refs: 8be3e733d44a48f78c3ba34a9d9a16f4, 84aebb46ae6f415ba654687ca2fbd9a1, e972d345ccea46a7a95a639ed4a77faa, +1 trace refs
- **300.34s | G4** Inputs released during interruption; refs: ea26e43cd60c47f9be156c4b796b2e26

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 3, "deferred": 0, "failed": 1, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 3, "failed": 1, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `37.613s`; investigation duration this resume: `301.643s`; cumulative investigation duration: `301.644s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1357.801s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-05 | complete | complete | 68.121 | 200.0 |  |
| V10.2.75-R09 | complete | complete | 100.962 | 200.0 |  |
| V10.2.75-R05 | failed | failed | 59.824 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V10.2' is unresolved or invalid |
| V889-04 | complete | complete | 72.737 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


