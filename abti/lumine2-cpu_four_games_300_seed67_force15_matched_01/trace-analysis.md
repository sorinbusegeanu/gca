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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2-cpu_four_games_300_seed67_force15_matched_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.09760316925784238, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.09760316925784238, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.73-lumine2-force15"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 60727, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 342, "inference_events": {"count": 342, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.25890107700251974, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011286318011116236, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.27076213201507926, "observation_id": "gga-1:asteroid_capitalist:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.15691973100183532, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00604799302527681, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1633117390156258, "observation_id": "gga-1:asteroid_capitalist:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1626926290045958, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010069075011415407, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1730433219927363, "observation_id": "gga-1:asteroid_capitalist:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.535477274999721, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010342977999243885, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.5461417070182506, "observation_id": "gga-1:asteroid_capitalist:32", "observation_index": 3, "raw_output": "<|thought_start|>The screen now shows the title, “Asteroid Capitalist,” with the game background and rules. The start button is in the middle of the screen; once I click it, the game should begin. Next, I will move the pointer onto the button and click to start.<|thought_end|><|action_start|>-10 60 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.1830625039874576, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01002627401612699, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.19348707402241416, "observation_id": "gga-1:asteroid_capitalist:44", "observation_index": 4, "raw_output": "<|action_start|>-10 110 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 342, "owner_transitions": {"count": 58, "samples": [{"from": "cpu", "observation_id": "gga-1:asteroid_capitalist:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:540", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:640", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:740", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:840", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 34404758, "dropped": 0, "dropped_essential": 0, "events": 20849, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005123152979649603, "instrumentation_overhead_s": 1.066379246127326, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 707, "saturation": 0, "serialization_s": 0.35126534223672934, "total_instrumentation_overhead_s": 1.066379246127326, "trace_bytes": 34404758, "trace_writer": {"bytes_written": 34404758, "dropped": 0, "dropped_essential": 0, "events": 20849, "flush_complete": true, "flush_duration_s": 0.005123152979649603, "instrumentation_overhead_s": 1.066379246127326, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 707, "saturation": 0, "serialization_s": 0.35126534223672934, "total_instrumentation_overhead_s": 1.066379246127326, "trace_bytes": 34404758, "write_errors": 0, "writer_busy_s": 0.8730211770744063, "writer_terminated": true, "written": 20849}, "write_errors": 0, "writer_busy_s": 0.8730211770744063, "writer_terminated": true, "written": 20849}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 281, "inference_events": {"count": 281, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.26387104799505323, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014161182014504448, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2785594500019215, "observation_id": "gga-1:blarglike:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.16409356199437752, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007324745005462319, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1717110860045068, "observation_id": "gga-1:blarglike:32", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.15091974200913683, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006521215982502326, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15785010700346902, "observation_id": "gga-1:blarglike:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.16297247898182832, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.004468514991458505, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16882921900833026, "observation_id": "gga-1:blarglike:48", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "http_request_latency_s": 0.16261145201860927, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0058457389823161066, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16871774999890476, "observation_id": "gga-1:blarglike:56", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 281, "owner_transitions": {"count": 57, "samples": [{"from": "cpu", "observation_id": "gga-1:blarglike:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:16", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:32", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:96", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:196", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 11158968, "dropped": 0, "dropped_essential": 0, "events": 10452, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005266656022286043, "instrumentation_overhead_s": 0.4467359031259548, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 771, "saturation": 0, "serialization_s": 0.1853180076868739, "total_instrumentation_overhead_s": 0.4467359031259548, "trace_bytes": 11158968, "trace_writer": {"bytes_written": 11158968, "dropped": 0, "dropped_essential": 0, "events": 10452, "flush_complete": true, "flush_duration_s": 0.005266656022286043, "instrumentation_overhead_s": 0.4467359031259548, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 771, "saturation": 0, "serialization_s": 0.1853180076868739, "total_instrumentation_overhead_s": 0.4467359031259548, "trace_bytes": 11158968, "write_errors": 0, "writer_busy_s": 0.5973374966415577, "writer_terminated": true, "written": 10452}, "write_errors": 0, "writer_busy_s": 0.5973374966415577, "writer_terminated": true, "written": 10452}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 416, "inference_events": {"count": 416, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.27302118999068625, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010912774014286697, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.28443148799124174, "observation_id": "gga-1:cavebots:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.16084699501516297, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006802398012951016, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16804582899203524, "observation_id": "gga-1:cavebots:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.16030720199341886, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00605889200232923, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16667470399988815, "observation_id": "gga-1:cavebots:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.1724580199806951, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009228793001966551, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18204770001466386, "observation_id": "gga-1:cavebots:32", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.1741476210008841, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009924959013005719, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18437986800563522, "observation_id": "gga-1:cavebots:40", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 416, "owner_transitions": {"count": 54, "samples": [{"from": "cpu", "observation_id": "gga-1:cavebots:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:64", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:104", "reason": "visible_progress", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:204", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:212", "reason": "visible_progress", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 10820108, "dropped": 0, "dropped_essential": 0, "events": 9901, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0035831959976349026, "instrumentation_overhead_s": 0.4421461117453873, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 591, "saturation": 0, "serialization_s": 0.17814983418793418, "total_instrumentation_overhead_s": 0.4421461117453873, "trace_bytes": 10820108, "trace_writer": {"bytes_written": 10820108, "dropped": 0, "dropped_essential": 0, "events": 9901, "flush_complete": true, "flush_duration_s": 0.0035831959976349026, "instrumentation_overhead_s": 0.4421461117453873, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 591, "saturation": 0, "serialization_s": 0.17814983418793418, "total_instrumentation_overhead_s": 0.4421461117453873, "trace_bytes": 10820108, "write_errors": 0, "writer_busy_s": 0.6203707749955356, "writer_terminated": true, "written": 9901}, "write_errors": 0, "writer_busy_s": 0.6203707749955356, "writer_terminated": true, "written": 9901}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 527, "inference_events": {"count": 527, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.20832745500956662, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.499199662357569e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20882549000089057, "observation_id": "gga-1:off_line:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.8, "http_request_latency_s": 0.09782694699242711, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 9.206996764987707e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09817004000069574, "observation_id": "gga-1:off_line:136", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.0, "http_request_latency_s": 0.09831529299844988, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.692018359899521e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09854744901531376, "observation_id": "gga-1:off_line:140", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.2, "http_request_latency_s": 0.09825682500377297, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.713999366387725e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09850641302182339, "observation_id": "gga-1:off_line:144", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.4, "http_request_latency_s": 0.09905427100602537, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.973015842959285e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09926381398690864, "observation_id": "gga-1:off_line:148", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 527, "owner_transitions": {"count": 64, "samples": [{"from": "lumine2", "observation_id": "gga-1:off_line:2760", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:2780", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:2844", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:off_line:2920", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:2944", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 24375989, "dropped": 0, "dropped_essential": 0, "events": 18534, "finalized": true, "flush_complete": true, "flush_duration_s": 0.007832044007955119, "instrumentation_overhead_s": 0.658010064449627, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 978, "saturation": 0, "serialization_s": 0.2684487130609341, "total_instrumentation_overhead_s": 0.658010064449627, "trace_bytes": 24375989, "trace_writer": {"bytes_written": 24375989, "dropped": 0, "dropped_essential": 0, "events": 18534, "flush_complete": true, "flush_duration_s": 0.007832044007955119, "instrumentation_overhead_s": 0.658010064449627, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 978, "saturation": 0, "serialization_s": 0.2684487130609341, "total_instrumentation_overhead_s": 0.658010064449627, "trace_bytes": 24375989, "write_errors": 0, "writer_busy_s": 0.7175354491628241, "writer_terminated": true, "written": 18534}, "write_errors": 0, "writer_busy_s": 0.7175354491628241, "writer_terminated": true, "written": 18534}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4904, "mean_s": 0.0548, "p95_s": 0.072, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4353, "mean_s": 0.07029103064071723, "p95_s": 0.3929820530174766, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4904, "mean_s": 0.119555, "p95_s": 0.2714, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 380, "trace_errors": 380}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0e51ff84e0cf491a842d8333a443f539` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `fdb8820ddbe34c94bf66d42d9df02859` at `1.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `76e77a7a70ea441c916f5ffaf74cbc63` at `7.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `07bf91e9475a4b739bdf68ccaa6230ad` at `14.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d6907e5c1b32496d8b57580b822cc560` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `82eb65d999b647ca807bfba1d00f98d3` at `16.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1d0daebd891e419e8efd0113391f5f85` at `18.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1e4a7316c0e746c7a7befcd42486a743` at `19.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f035995aa3b54e6ebb56058893cddda7` at `20.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `cd93c0c170244a688c47cc22f9468fc2` at `23.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d11aaf963e62410e96f9bae8d9980e1a` at `25.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `703d63f11c9549f2bb4eef08b5cb1ad1` at `26.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 1566, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 1566, "valid_empty_actions": 680}`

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
Value: `{"count": 4, "samples": [{"duration_s": 75.6, "end_s": 299.8, "first_observation_id": "gga-1:blarglike:4484", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": "295e514b2df340c498dc388a8b34a733", "start_s": 224.2}, {"duration_s": 16.0, "end_s": 186.2, "first_observation_id": "gga-1:cavebots:3404", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:3720", "lifecycle_owned": false, "preceding_execution_id": "38d44822618b4e95a9ef89b769241425", "start_s": 170.2}, {"duration_s": 23.0, "end_s": 210.6, "first_observation_id": "gga-1:cavebots:3752", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:4204", "lifecycle_owned": false, "preceding_execution_id": "3f6c6ba2443641998ec668d7725fd9bb", "start_s": 187.6}, {"duration_s": 10.2, "end_s": 221.6, "first_observation_id": "gga-1:cavebots:4228", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:4424", "lifecycle_owned": false, "preceding_execution_id": "eaabd4d5278442908f623a1e69d951a6", "start_s": 211.4}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6201998bfa34339a5da330a23f5e3ac` at `224.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `621cbac55ead4a0f9a10ce9d1f172733` at `170.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `b62e7f001c14410885f0aaf57beaa90d` at `187.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `19cbccceb2a040a38f6f8106cefef00d` at `211.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 938, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1133, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 908, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1374, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 1266, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 890}, {"effective_actions": 923, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 703}]}, "asteroid_capitalist": {"completed_actions": 739, "completed_programs": 48, "completed_without_physical_dispatch": 2, "cpu_opportunities": 938, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 922, "effective_actions": 1266, "physical_inputs": 10692, "selected_action_decisions": 890, "selected_decisions": 938}, "blarglike": {"completed_actions": 478, "completed_programs": 20, "completed_without_physical_dispatch": 20, "cpu_opportunities": 1133, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 483, "effective_actions": 923, "physical_inputs": 946, "selected_action_decisions": 703, "selected_decisions": 1133}, "cavebots": {"completed_actions": 289, "completed_programs": 36, "completed_without_physical_dispatch": 9, "cpu_opportunities": 908, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 335, "effective_actions": 533, "physical_inputs": 1084, "selected_action_decisions": 652, "selected_decisions": 908}, "off_line": {"completed_actions": 540, "completed_programs": 191, "completed_without_physical_dispatch": 22, "cpu_opportunities": 1374, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 675, "effective_actions": 867, "physical_inputs": 5131, "selected_action_decisions": 994, "selected_decisions": 1374}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 295, "interrupted": 38, "started": 1699}, "terminal_executions": 295}`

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
Value: `{"episodes": {"lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 4353 | 199.147 | 0.07029103064071723 / 0.3929820530174766 | 0 / 2898 | 2898 / 0 | 0 | 0 | 2898 / 0 | 1549 | 0.205947508630662 / 0.25466797602712177 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 2898 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1528, "lumine2": 627, "lumine2-cpu-recovery": 21}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 938 | 0.10124173506270664 / 0.40111800300655887 | 0 / 622 | 622 / 0 | 622 / 0 | 534 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 622 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/622 | 0.0% | no attributable action-effect or objective-progress evidence (622) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 73 | 0 / 0 | 222 | 6 | 0.0 | 0 |
| 30.0–60.0 | 100 | 0 / 0 | 724 | 45 | 30.0 | 0 |
| 60.0–90.0 | 94 | 0 / 0 | 1131 | 88 | -10.0 | 0 |
| 90.0–120.0 | 98 | 0 / 0 | 904 | 91 | 240.0 | 0 |
| 120.0–150.0 | 83 | 0 / 0 | 2006 | 81 | 300.0 | 0 |
| 150.0–180.0 | 102 | 0 / 0 | 937 | 80 | -390.0 | 0 |
| 180.0–210.0 | 84 | 0 / 0 | 2633 | 83 | 390.0 | 0 |
| 210.0–240.0 | 95 | 0 / 0 | 1836 | 89 | 140.0 | 0 |
| 240.0–270.0 | 105 | 0 / 0 | 155 | 59 | -670.0 | 0 |
| 270.0–300.0 | 104 | 0 / 0 | 144 | 71 | 40.0 | 0 |
| 300.0–306.123922327999 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `126bbcc3482246f09b78f01bd0b90f6d` |
| 2.0 | 0 | 0 | 0.0 | 0 | `74e01828c0ee4a10b406e61413f3ef93` |
| 3.8 | 0 | 0 | 0.0 | 0 | `ad4532fdf2f74a5ebf72219584e05723` |
| 5.8 | 0 | 0 | 0.0 | 0 | `25f7d8fde2154e7193a4f73f2331c91d` |
| 7.8 | 0 | 0 | 0.0 | 0 | `37198446655b4c8fa4da0862de701cfc` |
| 9.6 | 0 | 0 | 0.0 | 0 | `1efcbf7763c64c44a0418ffb5f0cf4e8` |
| 11.6 | 0 | 0 | 0.0 | 0 | `f9dff3bf553546eda72557a5c8c726c2` |
| 13.6 | 0 | 0 | 0.0 | 0 | `3c7e8a53ebad4d4da265e8bf00c5ccaf` |
| 15.4 | 0 | 0 | 0.0 | 0 | `52a9adb682394f078ef28ef9f5acb4a1` |
| 17.2 | 0 | 0 | 0.0 | 0 | `cbdf8d66f7164af0ab465bd7e67d143c` |
| 19.0 | 0 | 0 | 0.0 | 0 | `65febedcbd3c47cb817c40fdfeefeb80` |
| 20.8 | 0 | 0 | 0.0 | 0 | `a7800b2383fc4bdd855b05acaa6d1d4d` |
| 22.6 | 0 | 0 | 0.0 | 0 | `01234c6b08004f2b9b3d39519adb6269` |
| 24.2 | 0 | 0 | 0.0 | 0 | `3145efd7b9604839a77bd62bb7c7096a` |
| 26.2 | 0 | 0 | 0.0 | 0 | `200bdd21adf44e29a07c1594914bc83a` |
| 27.4 | 0 | 0 | 0.0 | 0 | `ddddb62626a743929c345ae07f2b3f06` |
| 28.4 | 0 | 0 | 0.0 | 0 | `3169e881acac409eaf1b01d5f3288b41` |
| 29.4 | 0 | 0 | 0.0 | 0 | `00964b2390f2497383d1d1e70bfbca26` |
| 30.4 | 0 | 0 | 0.0 | 0 | `241d379d934b49418ada1a99a9312a87` |
| 31.4 | 0 | 0 | 0.0 | 0 | `aee51a89d3904b64b1d42966bbf208d4` |
| 32.8 | 0 | 0 | 0.0 | 0 | `0c03752aae714c93894ce93fcb9c0bae` |
| 34.6 | 0 | 0 | 0.0 | 0 | `effb67b9b0854dc2ba4e09c0d59938df` |
| 36.2 | 0 | 0 | 0.0 | 0 | `c5558a7883424065a287275b2b8f20ed` |
| 37.6 | 0 | 0 | 0.0 | 0 | `dc6059df30ad4d17a1e69f78f5c197e5` |
| 38.6 | 0 | 0 | 0.0 | 0 | `768e2aa26bd14dbb94e8a331852f4650` |
| 39.6 | 0 | 0 | 0.0 | 0 | `14f72a69d8e841e18b5821c261105df9` |
| 40.6 | 0 | 0 | 0.0 | 0 | `e57d3e91bd1c4195a1ad65ee71ca8c37` |
| 41.6 | 0 | 0 | 0.0 | 0 | `87467611f9fb4152abfc6f2584a9485e` |
| 43.2 | 0 | 0 | 0.0 | 0 | `f46865fc057947bd9975d2114e5dee46` |
| 44.8 | 0 | 0 | 0.0 | 0 | `184a4439f7024b3f8d4534ce19e20b7e` |
| 46.4 | 0 | 0 | 0.0 | 0 | `b8e3cda348f445f3a3cb08f687975779` |
| 48.0 | 0 | 0 | 0.0 | 0 | `16ead27669ec457abbd9355b00ecc017` |
| 49.0 | 0 | 0 | 0.0 | 0 | `17d6765618ba4593adbf2e5316fd803e` |
| 50.0 | 0 | 0 | 0.0 | 0 | `8ec5135b03b94377b6c0914f8cc587a7` |
| 51.0 | 0 | 0 | 0.0 | 0 | `d5c02b17604345b8a30d9a1a149cfffc` |
| 52.0 | 0 | 0 | 0.0 | 0 | `05cf50360d0b411f8fae5795a53c5d14` |
| 53.0 | 0 | 0 | 0.0 | 0 | `5e82cdc9cf1d476bb5e799dc05d3a52e` |
| 54.6 | 10 | 10 | 0.001736111111111111 | 10 | `789679c7d23b49cc81052e325f53756e` |
| 56.4 | 10 | 10 | 0.001736111111111111 | 0 | `39cf5ac414304faab9f074b43bb27823` |
| 58.0 | 10 | 10 | 0.001736111111111111 | 0 | `7a9747c13a024b8488c748e015cf2765` |
| 59.0 | 10 | 10 | 0.001736111111111111 | 0 | `0a945c2775a2400abf13c7095dff21e1` |
| 60.0 | 30 | 30 | 0.005208333333333333 | 20 | `87ec1e520e674661ae916ccc8ada0246` |
| 61.0 | 50 | 50 | 0.008680555555555556 | 20 | `dd8eb2de8dfa4d05974cde9bf3242a23` |
| 62.0 | 80 | 80 | 0.013888888888888888 | 30 | `0b8f9505952f4c1b8260476c10141f89` |
| 63.0 | 80 | 80 | 0.013888888888888888 | 0 | `81c4c95046364a818b3d35a078984e87` |
| 64.6 | 90 | 90 | 0.015625 | 10 | `5c34992d9200496babb6895e23fa37a2` |
| 66.0 | 100 | 100 | 0.017361111111111112 | 10 | `f3366299ef4444c0b35a99e39f4debd3` |
| 67.4 | 100 | 100 | 0.017361111111111112 | 0 | `6dd6c0603f484fc491aec54b43bf6973` |
| 68.6 | 100 | 100 | 0.017361111111111112 | 0 | `566bb12f618f449c99c5887c41811a96` |
| 69.6 | 100 | 100 | 0.017361111111111112 | 0 | `0fa3c48cbb6840d0b385354c77fd4fa9` |
| 70.6 | 110 | 110 | 0.019097222222222224 | 10 | `26788487e02f4449a87852759e362a23` |
| 71.6 | 120 | 120 | 0.020833333333333332 | 10 | `1ff5bc57cf9a4eb8857fb279089fbe26` |
| 72.6 | 140 | 140 | 0.024305555555555556 | 20 | `df1e635218344b178a6536c985eabc7b` |
| 73.8 | 170 | 170 | 0.029513888888888888 | 30 | `18f2ba035d914bd896dc86078929ea13` |
| 75.4 | 180 | 180 | 0.03125 | 10 | `f5e4c9681b54436faf8e1eac781bb0fb` |
| 76.8 | 180 | 180 | 0.03125 | 0 | `39fb66a8ce584695b67126c24f8a922f` |
| 78.4 | 180 | 180 | 0.03125 | 0 | `57e344da982f453c81964467fd68be77` |
| 79.4 | 180 | 180 | 0.03125 | 0 | `08c38c305c7b4fd790eb31710d088dd6` |
| 80.4 | 180 | 180 | 0.03125 | 0 | `6682e5f44e3d454eae572d3a0f59352f` |
| 81.4 | 180 | 180 | 0.03125 | 0 | `d463c0ef647647e5ae28502cb330ae74` |
| 82.4 | 180 | 180 | 0.03125 | 0 | `7551907cc17543f6a2f8fd39e931237d` |
| 83.4 | 180 | 180 | 0.03125 | 0 | `fcf042745a654101ab8b97a3d4fe4128` |
| 85.0 | 180 | 180 | 0.03125 | 0 | `a5cab652ac1e47cda11c20245f327e7e` |
| 86.4 | 180 | 180 | 0.03125 | 0 | `f12fb7b3e8ea426db1c19fb86c54a441` |
| 88.0 | 180 | 180 | 0.03125 | 0 | `77fdb942b87e40db8da1cf368ca123e6` |
| 89.4 | 0 | 180 | 0.03125 | -180 | `8297b6ccaafc4047b5049a0ac05b533f` |
| 91.0 | 0 | 180 | 0.03125 | 0 | `1569b663e24545ee9618d844021c46f7` |
| 92.8 | 0 | 180 | 0.03125 | 0 | `6a2ac96faf8b4b97975d79e24f1d3056` |
| 94.2 | 0 | 180 | 0.03125 | 0 | `a8c62afa483e4d859951dab9bd2701cd` |
| 95.4 | 0 | 180 | 0.03125 | 0 | `a09cdf7dae8b4877965cd651413beac2` |
| 96.4 | 60 | 180 | 0.03125 | 60 | `fdeb3fb10dd349739c30e18a9085d37a` |
| 97.4 | 60 | 180 | 0.03125 | 0 | `2356d7981e074cf1ae07b8154a2d3ad9` |
| 98.4 | 80 | 180 | 0.03125 | 20 | `48746e0ee3d94604b564ce9c831ce720` |
| 99.4 | 80 | 180 | 0.03125 | 0 | `d4ab19654f5c46b18785e708f235be2d` |
| 100.8 | 80 | 180 | 0.03125 | 0 | `7639749553fe4bf3870a6afaacfcff7a` |
| 102.4 | 80 | 180 | 0.03125 | 0 | `7b9e31408b2443c2ae4c13d42880545c` |
| 103.8 | 140 | 180 | 0.03125 | 60 | `6fd2d9e1e7f84a6d8b6e09475e9dd418` |
| 105.2 | 140 | 180 | 0.03125 | 0 | `56779f09d2db48afabdcbc5444cf0041` |
| 106.2 | 140 | 180 | 0.03125 | 0 | `71b856026d4242a09203fe4a5dc729a7` |
| 107.2 | 140 | 180 | 0.03125 | 0 | `bf9007049f6245fc832cb1ff431fa7cd` |
| 108.2 | 140 | 180 | 0.03125 | 0 | `155a571eeeec40ea9698d2c8442b44ba` |
| 109.2 | 140 | 180 | 0.03125 | 0 | `7ffd61f4df83436093050650381b230d` |
| 110.6 | 150 | 180 | 0.03125 | 10 | `0423cc223ea14dfab13bf0e680e3957f` |
| 112.2 | 160 | 180 | 0.03125 | 10 | `1232f022a50440af99c85ae8de9666bd` |
| 113.6 | 160 | 180 | 0.03125 | 0 | `d399d040df494d5293838bda441f5f1a` |
| 115.0 | 180 | 180 | 0.03125 | 20 | `6e6d0779f6c54bd5bb8389928910831e` |
| 116.0 | 200 | 200 | 0.034722222222222224 | 20 | `2b200b2c02e04bf4a7395e6b67a40c7d` |
| 117.0 | 210 | 210 | 0.036458333333333336 | 10 | `887cdf12d3884d3c93aa744d02033dd8` |
| 118.0 | 220 | 220 | 0.03819444444444445 | 10 | `db6c2feffb8c4fa9a79f77d625046f69` |
| 119.0 | 240 | 240 | 0.041666666666666664 | 20 | `06caabc820244977b5f5646d4c6d591c` |
| 120.0 | 240 | 240 | 0.041666666666666664 | 0 | `5ddea8c77089418d8b1c1cc13e108784` |
| 121.6 | 240 | 240 | 0.041666666666666664 | 0 | `0dc63e5cb9a94a209894e2a90af5d575` |
| 123.2 | 240 | 240 | 0.041666666666666664 | 0 | `2ea4ea76f0f14ebaaf7022456aa374fb` |
| 124.6 | 240 | 240 | 0.041666666666666664 | 0 | `5bb79c455a8d4626a7c370fee7da6497` |
| 125.8 | 240 | 240 | 0.041666666666666664 | 0 | `227df4a2214f407294301cecd9685ce9` |
| 127.2 | 240 | 240 | 0.041666666666666664 | 0 | `0fd79b63ed2446b18f288238c63c2115` |
| 128.6 | 250 | 250 | 0.043402777777777776 | 10 | `a7c3a46f897f4241b6b67265423492a4` |
| 130.2 | 280 | 280 | 0.04861111111111111 | 30 | `44c3053189164dd0b43c850ede863806` |
| 131.4 | 330 | 330 | 0.057291666666666664 | 50 | `10a5555cb865410e9b3787ca04060ce3` |
| 132.4 | 350 | 350 | 0.06076388888888889 | 20 | `a010ebc22170426db230bffbfb30cc38` |
| 133.4 | 370 | 370 | 0.0642361111111111 | 20 | `b6d49a3487c94c46a61e1b0a768db2f7` |
| 134.4 | 400 | 400 | 0.06944444444444445 | 30 | `26a5e5ef705546788efec94e4bcedba5` |
| 135.4 | 410 | 410 | 0.07118055555555555 | 10 | `b5359744bc6248538a435a770168a83d` |
| 136.6 | 440 | 440 | 0.0763888888888889 | 30 | `4b7162dc3cd947bf890be367eeffc5f2` |
| 138.2 | 470 | 470 | 0.08159722222222222 | 30 | `89ff11393c604d54952a0842a0265727` |
| 139.8 | 490 | 490 | 0.08506944444444445 | 20 | `e68ee9306f2142d08f9842171a4841ce` |
| 141.2 | 520 | 520 | 0.09027777777777778 | 30 | `dd6424d7995e4902940248cf0d8b184a` |
| 142.2 | 530 | 530 | 0.0920138888888889 | 10 | `44dec3d9cd754128b1b30ee9f5b89158` |
| 143.2 | 540 | 540 | 0.09375 | 10 | `83b5b5200efa4bbb818a54dfa2ad309e` |
| 144.2 | 540 | 540 | 0.09375 | 0 | `08bdb2dc1eef4338adc233d2bb676063` |
| 145.2 | 540 | 540 | 0.09375 | 0 | `c7f12807906c4eada70c87779a3fb5ae` |
| 146.2 | 540 | 540 | 0.09375 | 0 | `30e1f2c1ff714091b60fcedaad7dbfdd` |
| 147.6 | 540 | 540 | 0.09375 | 0 | `8c21e69510424081b043cb1737d8e6a8` |
| 149.2 | 540 | 540 | 0.09375 | 0 | `ad42e4f52a1d456d9f1a3863b6691346` |
| 151.0 | 540 | 540 | 0.09375 | 0 | `c86fd557d84e48098203ab3c1101563d` |
| 152.2 | 540 | 540 | 0.09375 | 0 | `61c0e8db688745c5888ba5118d3e7470` |
| 153.2 | 540 | 540 | 0.09375 | 0 | `48edaf37daa24eb0940c6082f93895c1` |
| 154.2 | 540 | 540 | 0.09375 | 0 | `727b191450f04a12848ebf843bf5f2f3` |
| 155.2 | 540 | 540 | 0.09375 | 0 | `a84f778e3873441aacef674c99909cba` |
| 156.2 | 540 | 540 | 0.09375 | 0 | `6f1a63552844445d813fbdfc46a903e5` |
| 158.0 | 0 | 540 | 0.09375 | -540 | `703f4d45ea534639b77c0e1ca5703571` |
| 160.0 | 0 | 540 | 0.09375 | 0 | `9e876de05f8e41758711e7f7daca3d1a` |
| 161.8 | 0 | 540 | 0.09375 | 0 | `4811bb252fde414c9c26a7b196dd8362` |
| 162.8 | 0 | 540 | 0.09375 | 0 | `820202dbca1d4786a243ce2fafbd3049` |
| 163.8 | 0 | 540 | 0.09375 | 0 | `128d829bbacf492ab7f04ff4a768ffb8` |
| 164.8 | 0 | 540 | 0.09375 | 0 | `4bde340b227548bd8cc6e574f0b1f4df` |
| 165.8 | 20 | 540 | 0.09375 | 20 | `d8c74eaa62f2410fbe968f70fee25960` |
| 166.8 | 60 | 540 | 0.09375 | 40 | `480b7d5ca5fa4f49a245b6c4da8f689d` |
| 168.2 | 80 | 540 | 0.09375 | 20 | `563ccfea985c434d981003519706e158` |
| 169.8 | 120 | 540 | 0.09375 | 40 | `0047e5b527f7422c84ccb26c4978337c` |
| 171.2 | 140 | 540 | 0.09375 | 20 | `6e536066cb014085b6ac119b3920b38b` |
| 172.4 | 140 | 540 | 0.09375 | 0 | `8a7ba5c8ee4647039e3c29d879c3ece5` |
| 173.4 | 140 | 540 | 0.09375 | 0 | `e81242c2cbde4048ad88ee81c2dd8fec` |
| 174.4 | 140 | 540 | 0.09375 | 0 | `7f02974cdb6d4591abc15f0d0b2a61e3` |
| 175.4 | 140 | 540 | 0.09375 | 0 | `fc6233e3f9c64097b155f4fe0ddcc99d` |
| 176.4 | 140 | 540 | 0.09375 | 0 | `9e4159609ac84fc2b82908d67caef2fd` |
| 177.8 | 140 | 540 | 0.09375 | 0 | `63cf74aa8e474684a3c358afca45b89e` |
| 179.4 | 150 | 540 | 0.09375 | 10 | `b524c96d02184331beddde987be6c54f` |
| 180.8 | 170 | 540 | 0.09375 | 20 | `d1df836893274a369f71761dab41256b` |
| 182.2 | 170 | 540 | 0.09375 | 0 | `360fd71ce0cb46988679b18c2c4e05ff` |
| 183.2 | 170 | 540 | 0.09375 | 0 | `27007cadce0a411881987593f7f56191` |
| 184.2 | 170 | 540 | 0.09375 | 0 | `1e16a6faec3348f18cbe21bc1742e109` |
| 185.2 | 170 | 540 | 0.09375 | 0 | `9186f22aa9a54f23b9bdfe7b25d8b9ac` |
| 186.2 | 170 | 540 | 0.09375 | 0 | `15b6d21cb9334442a86db0d35bac433d` |
| 187.4 | 170 | 540 | 0.09375 | 0 | `36328233abc5421fb30c503769eadbca` |
| 189.0 | 170 | 540 | 0.09375 | 0 | `3fb1486b81b649d0b4a224264d615bad` |
| 190.4 | 210 | 540 | 0.09375 | 40 | `4c53f9865b8c4d4fb0303a5cf55d9b51` |
| 192.0 | 210 | 540 | 0.09375 | 0 | `df83e82b11a34b05a4a42691f9840b95` |
| 193.4 | 210 | 540 | 0.09375 | 0 | `61a17a654bca4deb8e036b345bba7708` |
| 195.0 | 220 | 540 | 0.09375 | 10 | `c1a62d0e0c2d4312b10989ff97e59af0` |
| 196.2 | 250 | 540 | 0.09375 | 30 | `b51c94480129460ea2b286d94bf47e13` |
| 197.6 | 280 | 540 | 0.09375 | 30 | `ff2835531eef4178ad2cc9898c52e688` |
| 199.0 | 330 | 540 | 0.09375 | 50 | `329dd89ce99546ad88798d4b94bfd129` |
| 200.6 | 380 | 540 | 0.09375 | 50 | `73d50e3c3b4d4e1e9d265a9e5ccfa75c` |
| 201.6 | 400 | 540 | 0.09375 | 20 | `de49410002874913a60efa782018ae06` |
| 202.6 | 420 | 540 | 0.09375 | 20 | `b8846023f6ec454ab1e93c897d6f59e2` |
| 203.6 | 440 | 540 | 0.09375 | 20 | `6426df04325548abb36e28d41218dbcb` |
| 204.6 | 440 | 540 | 0.09375 | 0 | `4bd684b28d5f4ca08380848b84de6c94` |
| 205.6 | 470 | 540 | 0.09375 | 30 | `2303fb3674e044608724d74c5a6ee0bf` |
| 207.0 | 490 | 540 | 0.09375 | 20 | `7672de04fbf640c7b796289b57df6934` |
| 208.6 | 530 | 540 | 0.09375 | 40 | `04d0b96070c54b149c8352b2295ffebc` |
| 210.0 | 540 | 540 | 0.09375 | 10 | `6da8c24555294cf3aec2a8485e38786d` |
| 211.2 | 560 | 560 | 0.09722222222222222 | 20 | `b970d8be66734c2dbbe054167aa27164` |
| 212.2 | 570 | 570 | 0.09895833333333333 | 10 | `ef6406285a8b4a3691c439358689bf33` |
| 213.2 | 570 | 570 | 0.09895833333333333 | 0 | `e720af9e7b3a439999bac0a0b207ed34` |
| 214.2 | 570 | 570 | 0.09895833333333333 | 0 | `232d89097a2e4f3fa3132d7982df0c45` |
| 215.2 | 570 | 570 | 0.09895833333333333 | 0 | `cd317df3ebb44dbf9f2d9c807bcf25a8` |
| 216.4 | 570 | 570 | 0.09895833333333333 | 0 | `9664c9ad939247ec89ff38c7892b5f8a` |
| 218.0 | 570 | 570 | 0.09895833333333333 | 0 | `b397fadd3be244498c10a7c46d01fdbb` |
| 219.4 | 570 | 570 | 0.09895833333333333 | 0 | `210e5232f1e44e5297735315e792c8ef` |
| 221.0 | 570 | 570 | 0.09895833333333333 | 0 | `56f9190e928a491081bcb9b38a51c2ab` |
| 222.0 | 570 | 570 | 0.09895833333333333 | 0 | `65e125bf8fc146bbb7f3040de1ec7483` |
| 223.0 | 570 | 570 | 0.09895833333333333 | 0 | `2afe14d1a238498db58c702b34cfa71f` |
| 224.0 | 570 | 570 | 0.09895833333333333 | 0 | `9617d82ee1474652acf99a039ce2ed51` |
| 225.0 | 570 | 570 | 0.09895833333333333 | 0 | `5bd4e4693f1d4d4ea987daff77736ef3` |
| 226.0 | 590 | 590 | 0.10243055555555555 | 20 | `5a64ffdd926c4d4491854eeb05613f59` |
| 227.4 | 630 | 630 | 0.109375 | 40 | `415f629481684a78a9f694429df4ad4a` |
| 229.0 | 650 | 650 | 0.11284722222222222 | 20 | `b12812d630df4db9b633ca37ba64c26f` |
| 230.4 | 670 | 670 | 0.11631944444444445 | 20 | `acc050bcc6704acc9f2645edb8499576` |
| 231.6 | 670 | 670 | 0.11631944444444445 | 0 | `22a7d06328d442dbabb8d497b89eadd1` |
| 232.6 | 670 | 670 | 0.11631944444444445 | 0 | `cd250b32f38747f6b18f3a110ed7a0a1` |
| 233.6 | 670 | 670 | 0.11631944444444445 | 0 | `02cb24161aeb4cd886fbeda93f368f2e` |
| 235.0 | 670 | 670 | 0.11631944444444445 | 0 | `d812680d119f471ea4dde70aa2226c7e` |
| 236.8 | 670 | 670 | 0.11631944444444445 | 0 | `411b1ada8b9d41e5899ab0fec0278a56` |
| 238.4 | 670 | 670 | 0.11631944444444445 | 0 | `752de509a0e14581a6f2621809e054de` |
| 239.8 | 670 | 670 | 0.11631944444444445 | 0 | `2000198d7fbe4eaeba396cc1c835fb88` |
| 240.8 | 670 | 670 | 0.11631944444444445 | 0 | `96db6da8fac24cf99870fee3e339fc06` |
| 241.8 | 670 | 670 | 0.11631944444444445 | 0 | `8808db7a474547c286896258f66baaf1` |
| 242.8 | 670 | 670 | 0.11631944444444445 | 0 | `f560dcdfdf1c46f4a8c2bedfef6078fc` |
| 243.8 | 670 | 670 | 0.11631944444444445 | 0 | `0ec20a6849c141d2aae87653de905ee3` |
| 245.2 | 670 | 670 | 0.11631944444444445 | 0 | `8df099fa8e4046438b66f371161f36a8` |
| 247.0 | 670 | 670 | 0.11631944444444445 | 0 | `d6108b98efb94395b11218630f4cf8d5` |
| 249.0 | 670 | 670 | 0.11631944444444445 | 0 | `d2ccb41a92fd48cab2d25e422f76b017` |
| 250.2 | 670 | 670 | 0.11631944444444445 | 0 | `1f76a401f47145038b9b88375c9321fe` |
| 251.2 | 670 | 670 | 0.11631944444444445 | 0 | `9a7b293b3129446ca9a7f2b66e844876` |
| 252.2 | 670 | 670 | 0.11631944444444445 | 0 | `c05e9888a40b43469d26e97510e932ba` |
| 253.2 | 670 | 670 | 0.11631944444444445 | 0 | `fcd281b4d469497eba773f5102ef6c6d` |
| 254.2 | 670 | 670 | 0.11631944444444445 | 0 | `65bd30249b934133ae2b760b546d819f` |
| 255.8 | 670 | 670 | 0.11631944444444445 | 0 | `c5c37d9e34ba40f482e0f54e99058291` |
| 257.6 | 670 | 670 | 0.11631944444444445 | 0 | `042f9dc3adf84ebba3634bebe375cc25` |
| 259.6 | 670 | 670 | 0.11631944444444445 | 0 | `f1bb1436679348498f7fea9e5f4ed669` |
| 260.6 | 670 | 670 | 0.11631944444444445 | 0 | `f06598ed4e914a8abc25325bd9947fdc` |
| 261.6 | 670 | 670 | 0.11631944444444445 | 0 | `6b9a84838e654f23a150517b95694bf1` |
| 262.6 | 670 | 670 | 0.11631944444444445 | 0 | `79796aeb2fab4dc4b410731cc7a5eb91` |
| 263.6 | 670 | 670 | 0.11631944444444445 | 0 | `ca7ac12c1da7476e955480304436549d` |
| 264.6 | 670 | 670 | 0.11631944444444445 | 0 | `af224db614de4cb69dad1c3693c4ff04` |
| 266.6 | 670 | 670 | 0.11631944444444445 | 0 | `792626c4d75b42f1b9447351edb991fd` |
| 268.2 | 670 | 670 | 0.11631944444444445 | 0 | `f34f00bd080449ecb460e2787d4f428d` |
| 269.8 | 0 | 670 | 0.11631944444444445 | -670 | `76a044e445d04d5c8ca75b38d755901b` |
| 271.2 | 0 | 670 | 0.11631944444444445 | 0 | `7731ccc309484bc68a4b97d375455ba2` |
| 273.2 | 0 | 670 | 0.11631944444444445 | 0 | `22346e7133004aa789c89351dcba8f19` |
| 275.0 | 0 | 670 | 0.11631944444444445 | 0 | `4f7db28c53ec486fb98972438e8ac7f1` |
| 276.2 | 0 | 670 | 0.11631944444444445 | 0 | `a34c0a0ba6464f0f96960ea0120e372b` |
| 277.2 | 20 | 670 | 0.11631944444444445 | 20 | `b00c319d26bf4f248176c73733341572` |
| 278.2 | 20 | 670 | 0.11631944444444445 | 0 | `d4ad994c8f5f482db16ef62bfe987e69` |
| 279.2 | 20 | 670 | 0.11631944444444445 | 0 | `5e0671c8323b45d78c9d1b17bc3cd8e8` |
| 280.2 | 40 | 670 | 0.11631944444444445 | 20 | `27aed4ebd89d4134b175de7068324962` |
| 281.8 | 40 | 670 | 0.11631944444444445 | 0 | `194c4f37f5f0445e8b123d02e417f327` |
| 283.4 | 40 | 670 | 0.11631944444444445 | 0 | `ca89fefe85784c8f9d9d02b6892f9bb9` |
| 285.4 | 40 | 670 | 0.11631944444444445 | 0 | `6aa1c540bf15455c914c8b9616035c4b` |
| 286.4 | 40 | 670 | 0.11631944444444445 | 0 | `07f63e3c35104c5baf17bc26c0105f7c` |
| 287.4 | 40 | 670 | 0.11631944444444445 | 0 | `7ea96f69dc174ccda5a3611e34ddc98e` |
| 288.4 | 40 | 670 | 0.11631944444444445 | 0 | `3c7b9975be694a0886d1c03af2eb564a` |
| 289.4 | 40 | 670 | 0.11631944444444445 | 0 | `b9ccdb3aefea468b81acc81aa0f459d1` |
| 290.4 | 40 | 670 | 0.11631944444444445 | 0 | `0b5128e19d6d45cb917ada8d6cf379c9` |
| 292.2 | 40 | 670 | 0.11631944444444445 | 0 | `677bdae5a15844b09b513accf72dfea9` |
| 294.0 | 40 | 670 | 0.11631944444444445 | 0 | `efd21436f8544f66af56f8d5562075ec` |
| 295.6 | 40 | 670 | 0.11631944444444445 | 0 | `c76ec4bcd367418a863c31869e34920e` |
| 296.6 | 40 | 670 | 0.11631944444444445 | 0 | `998170ad8bba4e27973258e5df392c60` |
| 297.6 | 40 | 670 | 0.11631944444444445 | 0 | `baff2f78b2bc4365bec622737809242f` |
| 298.6 | 40 | 670 | 0.11631944444444445 | 0 | `aa9dd2910541419a9fb16d26c59833ce` |
| 299.6 | 40 | 670 | 0.11631944444444445 | 0 | `24be72ff20f741d397e611e0ec4554e0` |
| 300.0 | 40 | 670 | 0.11631944444444445 | 0 | `4ccc9292aae248a2910fb5ca62d770a2` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=622
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1133 | 0.050870134024554085 / 0.19003911400795914 | 0 / 875 | 875 / 0 | 875 / 0 | 444 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 875 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/875 | 0.0% | no attributable action-effect or objective-progress evidence (875) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 104 | 0 / 0 | 58 | 58 | 0.0 | 0 |
| 30.0–60.0 | 110 | 0 / 0 | 76 | 76 | 1.0 | 0 |
| 60.0–90.0 | 100 | 0 / 0 | 121 | 56 | 0.0 | 0 |
| 90.0–120.0 | 99 | 0 / 0 | 413 | 71 | 0.0 | 0 |
| 120.0–150.0 | 95 | 0 / 0 | 109 | 48 | 0.0 | 0 |
| 150.0–180.0 | 94 | 0 / 0 | 51 | 47 | 0.0 | 0 |
| 180.0–210.0 | 104 | 0 / 0 | 88 | 72 | 0.0 | 0 |
| 210.0–240.0 | 127 | 0 / 0 | 30 | 30 | 1.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–394.8127426299907 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `800fc4d9fc76479d87b219d43df9d444` |
| 1.4 | 0 | 0 | 0.0 | 0 | `937728a4aef7492d8d14772d6f4bf62b` |
| 3.2 | 0 | 0 | 0.0 | 0 | `7968e7e5c6164ede9b422a522aac426b` |
| 5.0 | 1 | 1 | 0.0 | 1 | `589e86d8f6dd447a946934cabeb393b3` |
| 6.0 | 1 | 1 | 0.0 | 0 | `2e26d403af1f402bbb9c588987cba730` |
| 7.0 | 1 | 1 | 0.0 | 0 | `4f4fd806f20a401480d0ac0e49be0aa3` |
| 8.0 | 1 | 1 | 0.0 | 0 | `b7e2c5a2b7664bc29c625c4e32a972ab` |
| 9.0 | 1 | 1 | 0.0 | 0 | `87f68808b0214e8b8c9dd0d508d4ac6e` |
| 10.2 | 1 | 1 | 0.0 | 0 | `f03f88cacea04a64a51de3d7f0ce8cc0` |
| 12.2 | 1 | 1 | 0.0 | 0 | `5f91b308bc6e4aa1b7130ebc3091150d` |
| 13.8 | 1 | 1 | 0.0 | 0 | `c15bf1e28914485ca35ed006597ff956` |
| 15.4 | 1 | 1 | 0.0 | 0 | `362f34041f154329b2bbcfd8326dc4b4` |
| 16.4 | 1 | 1 | 0.0 | 0 | `c189070c5e4149f0a5ada6fef8f2ec95` |
| 17.4 | 1 | 1 | 0.0 | 0 | `ec2486dd36e54894a99548e06664edf0` |
| 18.4 | 1 | 1 | 0.0 | 0 | `086a5575df214882946132b7abaa3b1e` |
| 19.4 | 1 | 1 | 0.0 | 0 | `8ab82b53dfe74b1d84d2b047b7c82e6d` |
| 20.8 | 1 | 1 | 0.0 | 0 | `8994fab201df4417b12583ba388b546f` |
| 22.8 | 1 | 1 | 0.0 | 0 | `fc3534b6c341494f9479640916071f5c` |
| 24.4 | 1 | 1 | 0.0 | 0 | `3b190145bc97431fbd422acb046444ae` |
| 25.8 | 1 | 1 | 0.0 | 0 | `784a97d7dc624660b3acc79a410ea146` |
| 26.8 | 1 | 1 | 0.0 | 0 | `c213130f94e949249a659915cbdaddce` |
| 27.8 | 0 | 1 | 0.0 | -1 | `b32a96751aa84a50975a9d323bf34c48` |
| 29.6 | 0 | 1 | 0.0 | 0 | `bd27be0436234d5086d9e192dfc31bd3` |
| 31.6 | 0 | 1 | 0.0 | 0 | `4b5fb67106034609a9a43f64d06b07df` |
| 33.2 | 0 | 1 | 0.0 | 0 | `29d38ac943e943caa4e05e4cae10d49e` |
| 34.4 | 1 | 1 | 0.0 | 1 | `15e2468257724f4090d32052b45e75cc` |
| 35.4 | 1 | 1 | 0.0 | 0 | `36aa6b289b524d85938b62008df708ba` |
| 36.4 | 1 | 1 | 0.0 | 0 | `ffa325431f32446692951e846ce22298` |
| 37.4 | 1 | 1 | 0.0 | 0 | `707862f24d2d4dc3829294c3e5075b6e` |
| 38.4 | 1 | 1 | 0.0 | 0 | `ea5e373157984b5793a82ebdc5bcfd74` |
| 40.0 | 1 | 1 | 0.0 | 0 | `21755e2f1c264a37b45046ccb5b8877a` |
| 42.0 | 1 | 1 | 0.0 | 0 | `20a9277ee6cf4917800a61fd5093080d` |
| 43.8 | 1 | 1 | 0.0 | 0 | `3811d1c905804b16aef16f5442849b58` |
| 44.8 | 1 | 1 | 0.0 | 0 | `13c8d586050c4d46a8d2c3bb6645d8d9` |
| 45.8 | 1 | 1 | 0.0 | 0 | `7c638ece02c544608f2982a8fb76e6d6` |
| 46.8 | 1 | 1 | 0.0 | 0 | `bc0639f8260c478288347572e58ceb09` |
| 47.8 | 1 | 1 | 0.0 | 0 | `8979391f15b3437896b56660e48713bf` |
| 49.0 | 1 | 1 | 0.0 | 0 | `ccbf5fb49a104520bd97759a55e9f0a3` |
| 50.2 | 0 | 1 | 0.0 | -1 | `d104543070d04909b9fd8ef804b8c4bc` |
| 51.8 | 0 | 1 | 0.0 | 0 | `b19a81ea36f249d6859a757927c5332b` |
| 53.6 | 0 | 1 | 0.0 | 0 | `7bf8b846319649fd9ada075faf6eea37` |
| 54.6 | 1 | 1 | 0.0 | 1 | `7232d83b2d2d400da988f015995db80c` |
| 55.6 | 1 | 1 | 0.0 | 0 | `068fd9c469f94eb49f4f8700ff227241` |
| 56.6 | 1 | 1 | 0.0 | 0 | `79d1b475fc734c5ab2c1b32466db2a3d` |
| 57.6 | 1 | 1 | 0.0 | 0 | `dccfe931096d4806b8b71b1f9bb71012` |
| 58.6 | 1 | 1 | 0.0 | 0 | `a5e70dfef85a4eb8aaffc1ddead19847` |
| 60.2 | 1 | 1 | 0.0 | 0 | `b59731b22ed34d07b890009cb8347906` |
| 62.2 | 1 | 1 | 0.0 | 0 | `32a7c8e12af847f1acb9518aa8e4d076` |
| 64.0 | 1 | 1 | 0.0 | 0 | `484991b9a07c4ac6a18e937fa0dcd59d` |
| 65.0 | 1 | 1 | 0.0 | 0 | `51e842685aac4bf6a7fa9cbfa4ffeaae` |
| 66.0 | 1 | 1 | 0.0 | 0 | `a8f6eadb667a42de87aa1a34d8d3e07d` |
| 67.0 | 2 | 2 | 0.0011098779134295228 | 1 | `6726b2c9f1164cceb3a3f2ccb0451e82` |
| 68.0 | 2 | 2 | 0.0011098779134295228 | 0 | `8c9a558000284547ae1fe697452ab97a` |
| 69.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a07eac654eff491fa1f2b2812185a522` |
| 70.8 | 2 | 2 | 0.0011098779134295228 | 0 | `0e7b182419ba4e34b87dc660feb2081b` |
| 72.6 | 2 | 2 | 0.0011098779134295228 | 0 | `edc061eb57cc4edba1de023b059273eb` |
| 74.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a5d869cbaae743b79071b19d2d78c684` |
| 75.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e4e2638ba9a848af981272c0034da925` |
| 76.2 | 2 | 2 | 0.0011098779134295228 | 0 | `21892cb034c04e7b918d24d1650bc16b` |
| 77.2 | 0 | 2 | 0.0011098779134295228 | -2 | `466714850c534ea699311ddebd1b21e2` |
| 78.2 | 0 | 2 | 0.0011098779134295228 | 0 | `26d83adc4089442d9f4ffb49a2c125ad` |
| 80.0 | 0 | 2 | 0.0011098779134295228 | 0 | `6dbbc84f03b54d9fac6cec7c95073076` |
| 81.6 | 0 | 2 | 0.0011098779134295228 | 0 | `1379966031f0416a8f114b84b3d9b8df` |
| 83.4 | 0 | 2 | 0.0011098779134295228 | 0 | `dae801f7f4df492fbf7771dd924af7b8` |
| 85.4 | 0 | 2 | 0.0011098779134295228 | 0 | `11878c32d280463f941047781783c738` |
| 87.0 | 1 | 2 | 0.0011098779134295228 | 1 | `4df93231fc964fe08169598c1e84522d` |
| 88.0 | 1 | 2 | 0.0011098779134295228 | 0 | `cc56d8007ff843489d0797b692964229` |
| 89.0 | 1 | 2 | 0.0011098779134295228 | 0 | `e1fe1eb35f2c494ca412299c60a7ecef` |
| 90.0 | 1 | 2 | 0.0011098779134295228 | 0 | `eda1dc5027654514ba72c370524c1041` |
| 91.0 | 1 | 2 | 0.0011098779134295228 | 0 | `1b1257fa72794f7984551ae2a1b40c1f` |
| 92.2 | 1 | 2 | 0.0011098779134295228 | 0 | `8b4eaeeb11554658a78de02e31fb1d14` |
| 94.0 | 1 | 2 | 0.0011098779134295228 | 0 | `88d9640447504bd4b0d5503541b4d743` |
| 96.0 | 1 | 2 | 0.0011098779134295228 | 0 | `8f2e6f998e834fae8e5e4c535f7db979` |
| 97.4 | 1 | 2 | 0.0011098779134295228 | 0 | `f345728aa82b47308f115c4ab02de00f` |
| 98.4 | 1 | 2 | 0.0011098779134295228 | 0 | `25e38f83244b471c9d5447604d25dc45` |
| 99.4 | 1 | 2 | 0.0011098779134295228 | 0 | `989b7cfd27384e0f8e41a80d3707cdcc` |
| 100.4 | 1 | 2 | 0.0011098779134295228 | 0 | `44601f92afec45cc869af1b1624cffb5` |
| 101.4 | 1 | 2 | 0.0011098779134295228 | 0 | `2cf037178adf46adbf39fcebee3ec8c7` |
| 103.0 | 1 | 2 | 0.0011098779134295228 | 0 | `5c9a82a685314b9ca29d5e564e2f7116` |
| 104.6 | 1 | 2 | 0.0011098779134295228 | 0 | `bf960c2f38254ca695ae4a0e1da64b9f` |
| 106.4 | 1 | 2 | 0.0011098779134295228 | 0 | `7ecb3787f13e45feaa89c48030a78926` |
| 107.6 | 1 | 2 | 0.0011098779134295228 | 0 | `289a18344b134a44a2ffdeb612e4e81e` |
| 108.6 | 1 | 2 | 0.0011098779134295228 | 0 | `f0a9a26e23ec4736a9684ab746fca678` |
| 109.6 | 0 | 2 | 0.0011098779134295228 | -1 | `2ec96317915043bc95c827bb1132d551` |
| 110.6 | 0 | 2 | 0.0011098779134295228 | 0 | `90b1fcd3855d47e7897b887dd5c10e26` |
| 112.2 | 0 | 2 | 0.0011098779134295228 | 0 | `3b5778e48f42481193374ef4653b79c9` |
| 113.8 | 0 | 2 | 0.0011098779134295228 | 0 | `7f777fb3bec3413fba524deb583a24f2` |
| 115.2 | 0 | 2 | 0.0011098779134295228 | 0 | `c131b7dfccdd4e1a9d0bc70da1f6b2e0` |
| 116.8 | 1 | 2 | 0.0011098779134295228 | 1 | `3d13475eb1dc42c793e8c16e6b4f3f16` |
| 117.8 | 1 | 2 | 0.0011098779134295228 | 0 | `85825bafe8484b9c9e1540846932e576` |
| 118.8 | 1 | 2 | 0.0011098779134295228 | 0 | `5cc08bd3db7348628b46335c6aefa040` |
| 119.8 | 1 | 2 | 0.0011098779134295228 | 0 | `9f34f86d1c84429187111aed307c4c76` |
| 120.8 | 1 | 2 | 0.0011098779134295228 | 0 | `481df842e18c4b8baf4c4761d0b601ba` |
| 122.2 | 1 | 2 | 0.0011098779134295228 | 0 | `2a7532cbce48465d85ef1477c96ab784` |
| 124.2 | 1 | 2 | 0.0011098779134295228 | 0 | `0df3dd3bdb88475a866140d79b94dd75` |
| 126.0 | 1 | 2 | 0.0011098779134295228 | 0 | `6a9c23998bc34157a8e9922f5f615439` |
| 127.2 | 1 | 2 | 0.0011098779134295228 | 0 | `e16080a3c5e14ca78986d1fd50ae12b2` |
| 128.2 | 1 | 2 | 0.0011098779134295228 | 0 | `44ca74ef20454b52a807a310846ffedd` |
| 129.2 | 1 | 2 | 0.0011098779134295228 | 0 | `ced4d4c202334290a7829e3b04b55b50` |
| 130.2 | 1 | 2 | 0.0011098779134295228 | 0 | `e82829c612f14a1db3085aebd12c953d` |
| 131.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f33f929ebdc84e08b9e0115cd9005b00` |
| 132.8 | 1 | 2 | 0.0011098779134295228 | 0 | `0f643ef4f5054a8cab360d5f15dd78af` |
| 134.4 | 1 | 2 | 0.0011098779134295228 | 0 | `51c3e4d5f79f456fb8889ceb40d7134c` |
| 136.4 | 1 | 2 | 0.0011098779134295228 | 0 | `ce378677c5554b97a2d70837e54064b9` |
| 137.6 | 1 | 2 | 0.0011098779134295228 | 0 | `482fc1a6506e4a609922a0e8fe996a33` |
| 138.6 | 0 | 2 | 0.0011098779134295228 | -1 | `6b21a01d55e24f68b07892bf2b623421` |
| 140.0 | 0 | 2 | 0.0011098779134295228 | 0 | `88f2bb66c5314271860ed6d7bc39a917` |
| 141.8 | 0 | 2 | 0.0011098779134295228 | 0 | `35b704256d394a159f2740a6514503f7` |
| 143.4 | 0 | 2 | 0.0011098779134295228 | 0 | `17310e7b0e094bf08bb0a9eda9dab958` |
| 145.4 | 0 | 2 | 0.0011098779134295228 | 0 | `6d9e8b3627de47e8bfc7feaf3a422b4f` |
| 147.4 | 0 | 2 | 0.0011098779134295228 | 0 | `f8104023387241eba1623645523b71df` |
| 148.6 | 1 | 2 | 0.0011098779134295228 | 1 | `d58334dbd3c94f2891c82f4b3d54a262` |
| 149.6 | 1 | 2 | 0.0011098779134295228 | 0 | `8b2ff4a6cd604d6b9ff7e7019512b99d` |
| 150.6 | 1 | 2 | 0.0011098779134295228 | 0 | `913e2943573c4ab2934cdca950259d66` |
| 151.6 | 1 | 2 | 0.0011098779134295228 | 0 | `cf7858381c9448e688617c07b1fb7a53` |
| 152.6 | 1 | 2 | 0.0011098779134295228 | 0 | `4c7f397096c648c4809592c49919e641` |
| 154.2 | 1 | 2 | 0.0011098779134295228 | 0 | `68ab4aca8509476593194b127503135f` |
| 156.0 | 1 | 2 | 0.0011098779134295228 | 0 | `eb6359f83a3a4796a64c7f3122ff0c38` |
| 158.0 | 1 | 2 | 0.0011098779134295228 | 0 | `bf6d4cf6e3a040e1826bbab07cb4e178` |
| 159.0 | 1 | 2 | 0.0011098779134295228 | 0 | `228306aadb764160a522b9a2f2ca123b` |
| 160.0 | 1 | 2 | 0.0011098779134295228 | 0 | `4891954ad67342a6a7adfe748b81e8dd` |
| 161.0 | 1 | 2 | 0.0011098779134295228 | 0 | `cf1a81ade3b144ec9bd1c5f9a18ffd4a` |
| 162.0 | 1 | 2 | 0.0011098779134295228 | 0 | `6b03434b7a07443c805cbda9e6f8b0df` |
| 163.0 | 1 | 2 | 0.0011098779134295228 | 0 | `04c26f80007640d88de2994a370c5dfe` |
| 165.0 | 1 | 2 | 0.0011098779134295228 | 0 | `9107c61d994c47f7a185be956c065172` |
| 166.4 | 1 | 2 | 0.0011098779134295228 | 0 | `03ed6cbcb2b7462684e444ecab7c2fbb` |
| 168.2 | 1 | 2 | 0.0011098779134295228 | 0 | `55f168f05d2547c3a7984986a2e33673` |
| 169.2 | 1 | 2 | 0.0011098779134295228 | 0 | `bbf966481f454e0e8f8bcb5339016fe4` |
| 170.2 | 0 | 2 | 0.0011098779134295228 | -1 | `428b2385249144478b2fd0e0821090af` |
| 171.6 | 0 | 2 | 0.0011098779134295228 | 0 | `a7a364a857d24729a2cef656dda96b88` |
| 173.6 | 0 | 2 | 0.0011098779134295228 | 0 | `4915ffdc460f408398abe617e4b6efad` |
| 175.4 | 0 | 2 | 0.0011098779134295228 | 0 | `c79f300f3e724a88b82a5d952f0f9ef7` |
| 177.4 | 0 | 2 | 0.0011098779134295228 | 0 | `de3c584522b14d62ba10360ca0819b46` |
| 179.2 | 1 | 2 | 0.0011098779134295228 | 1 | `bb1c1f2b932c4ae1826af58c52181c64` |
| 180.2 | 1 | 2 | 0.0011098779134295228 | 0 | `ccb2993a1db54e7a8ba82768438d91f1` |
| 181.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f60c74f637854889b2fe3919349526ad` |
| 182.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f7273e882df54694a51e7652127e7093` |
| 183.2 | 1 | 2 | 0.0011098779134295228 | 0 | `2697e2239331494f928195d6d567fd69` |
| 184.4 | 1 | 2 | 0.0011098779134295228 | 0 | `9101cc2309eb4e498e0f500d290801a0` |
| 185.8 | 1 | 2 | 0.0011098779134295228 | 0 | `b199e23506fa4c69a155aedff6b551cf` |
| 187.8 | 1 | 2 | 0.0011098779134295228 | 0 | `48a785a461254976afb77f213c56f7e5` |
| 189.4 | 1 | 2 | 0.0011098779134295228 | 0 | `66d56e61bf78497e9dfeccc0e2c5a945` |
| 190.4 | 1 | 2 | 0.0011098779134295228 | 0 | `7e13ab595d374f738c97296fe87ffdf4` |
| 191.4 | 1 | 2 | 0.0011098779134295228 | 0 | `8fa5d09c6f474537a72cdcb31aa9d85b` |
| 192.4 | 1 | 2 | 0.0011098779134295228 | 0 | `094346c55ee44f1e98ad9d8663116499` |
| 193.4 | 1 | 2 | 0.0011098779134295228 | 0 | `596d0c4d71ae42f6a84f96c35c68a7a2` |
| 194.8 | 1 | 2 | 0.0011098779134295228 | 0 | `a6ccfe750c3e485d9a09288b8652121e` |
| 196.6 | 1 | 2 | 0.0011098779134295228 | 0 | `14ea9bb7f6c64cd19d50476052ef582d` |
| 198.4 | 1 | 2 | 0.0011098779134295228 | 0 | `695c2a3a06da46b38d399d1ff82a7310` |
| 199.4 | 0 | 2 | 0.0011098779134295228 | -1 | `b19ccdd91f3444de8bd2704efac45d77` |
| 200.8 | 0 | 2 | 0.0011098779134295228 | 0 | `846b39224a544515914e675fa7d1fa70` |
| 202.4 | 1 | 2 | 0.0011098779134295228 | 1 | `7a8b0ccd148b4c2e9c15c83f66ba6eea` |
| 203.4 | 1 | 2 | 0.0011098779134295228 | 0 | `09b62f40e38941c698fd60bc19915ae3` |
| 204.4 | 1 | 2 | 0.0011098779134295228 | 0 | `78d112de2d014d7690bc9826181c2bc4` |
| 205.4 | 1 | 2 | 0.0011098779134295228 | 0 | `37037f67d41f413dac22f40cbed4370b` |
| 206.4 | 1 | 2 | 0.0011098779134295228 | 0 | `d03fd14ff31943a1b1f31cd54d3279ad` |
| 207.6 | 1 | 2 | 0.0011098779134295228 | 0 | `8cd263a8bdb845f889cba2e8197bb03d` |
| 209.2 | 1 | 2 | 0.0011098779134295228 | 0 | `ca9edb3dcd6149ffab4912d913c87316` |
| 211.2 | 1 | 2 | 0.0011098779134295228 | 0 | `5a639707517041218b8515cd4b2658c2` |
| 212.8 | 1 | 2 | 0.0011098779134295228 | 0 | `0b48f04a3c0e45ac9a8565bd91dba014` |
| 213.8 | 2 | 2 | 0.0011098779134295228 | 1 | `9487581682de4887b6ad2fc86fb27f71` |
| 215.8 | 2 | 2 | 0.0011098779134295228 | 0 | `bdba52eaebd84250898f3c844d8b81c3` |
| 217.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f6065cee01ab4541b251cc37e116bcc2` |
| 219.0 | 2 | 2 | 0.0011098779134295228 | 0 | `4233e67a35864b029d50fbac127a05f7` |
| 220.0 | 2 | 2 | 0.0011098779134295228 | 0 | `fe0b0a7c7c8848259566082d0e6e4ec1` |
| 221.0 | 2 | 2 | 0.0011098779134295228 | 0 | `24205a756d404812bcc27b7b1a45a645` |
| 222.0 | 2 | 2 | 0.0011098779134295228 | 0 | `866f2a7017aa47f59381cdf65d5aef8a` |
| 223.0 | 2 | 2 | 0.0011098779134295228 | 0 | `d4048dfa9a794eecab3fb356b0637c1a` |
| 224.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3617ab8292ba4a27807b1da0a05197d9` |
| 225.4 | 2 | 2 | 0.0011098779134295228 | 0 | `24407f41412449eda0abe1c5722a05db` |
| 226.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b578b630b71d442687440a005b4adf9e` |
| 227.4 | 2 | 2 | 0.0011098779134295228 | 0 | `2f0c55931b9d4060a38da62d23ea80bf` |
| 228.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c0e2244a70674ae0ae74d0f0bd68f328` |
| 229.4 | 2 | 2 | 0.0011098779134295228 | 0 | `dbf79ae1ae6144bfa1f1d33fd39cece0` |
| 230.4 | 2 | 2 | 0.0011098779134295228 | 0 | `81dcd66db9c640a3889af838d4504c87` |
| 231.4 | 2 | 2 | 0.0011098779134295228 | 0 | `47a33bd4e43e4e738e536ebbe7776c37` |
| 232.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6d25db8b7cea4312b83baa954533121e` |
| 233.4 | 2 | 2 | 0.0011098779134295228 | 0 | `5f3596798cc247008b1017241159e343` |
| 234.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a3302d37e0d845ba97c66495d8519c8d` |
| 235.4 | 2 | 2 | 0.0011098779134295228 | 0 | `dd490f7d60764f9490a67a18fa8c811f` |
| 236.4 | 2 | 2 | 0.0011098779134295228 | 0 | `7017fb85ab494955a0294688b68a72ac` |
| 237.4 | 2 | 2 | 0.0011098779134295228 | 0 | `db7c8db1cd764575a63015806fbe6d72` |
| 238.4 | 2 | 2 | 0.0011098779134295228 | 0 | `0e58abcbadc24070810516ae050c6c07` |
| 239.4 | 2 | 2 | 0.0011098779134295228 | 0 | `cbfc0c0f8d5a483f94c707e7f91718f8` |
| 240.4 | 2 | 2 | 0.0011098779134295228 | 0 | `79b62e2b185c4951b8ce2a3f7e0f0ea0` |
| 241.4 | 2 | 2 | 0.0011098779134295228 | 0 | `9bd90ed953654d2e9a94a6d0d2e0b104` |
| 242.4 | 2 | 2 | 0.0011098779134295228 | 0 | `530d46d3a6c048a68875f8965f81aabc` |
| 243.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b82ad50d0bef425c9d4e210e63d2b43a` |
| 244.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e1f9b8a079134036a68188d1f11bcbdf` |
| 245.4 | 2 | 2 | 0.0011098779134295228 | 0 | `46956c6e404844e0842e63eacbfd910d` |
| 246.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4751f9cf466c4b8f9cfe9ce5a22a8ab3` |
| 247.4 | 2 | 2 | 0.0011098779134295228 | 0 | `183025b421b14799bae0c17524e854ce` |
| 248.4 | 2 | 2 | 0.0011098779134295228 | 0 | `47dda2da982d42abac715ed7920d0d9f` |
| 249.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e03dbed7061847b988bf74768c61f550` |
| 250.4 | 2 | 2 | 0.0011098779134295228 | 0 | `27737d09a7764c6bae4d6e8ed693e7d3` |
| 251.4 | 2 | 2 | 0.0011098779134295228 | 0 | `3029123cc43c4aa5853c85b6d876651d` |
| 252.4 | 2 | 2 | 0.0011098779134295228 | 0 | `df995954eee94fb2bba030de72332d46` |
| 253.4 | 2 | 2 | 0.0011098779134295228 | 0 | `7a76a9ec7d494e94821ae0b8d090405d` |
| 254.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8b0df0050ce947eb9656278917fd249f` |
| 255.4 | 2 | 2 | 0.0011098779134295228 | 0 | `64c724d1927c4a929bb11364f193a3f9` |
| 256.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ac51ac5c36c54c719529526ade5a56d2` |
| 257.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4d6c1f25c1ec4853a24079dd434cc085` |
| 258.4 | 2 | 2 | 0.0011098779134295228 | 0 | `73350b2eb83d46f591055c9333a2787d` |
| 259.4 | 2 | 2 | 0.0011098779134295228 | 0 | `7c4fdd37315b49e58fc37fa8fe163cd1` |
| 260.4 | 2 | 2 | 0.0011098779134295228 | 0 | `53c83f731cee4ab583bedc127d8867ed` |
| 261.4 | 2 | 2 | 0.0011098779134295228 | 0 | `26acf966fe3a444b983f86057b55ab6c` |
| 262.4 | 2 | 2 | 0.0011098779134295228 | 0 | `012368f020064bf2a2b534f5d3855b22` |
| 263.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8940c389ab734d1ea1ccee584305c5e9` |
| 264.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c165a9ce72c4494eb27dd928bed850cf` |
| 265.4 | 2 | 2 | 0.0011098779134295228 | 0 | `bf32155cec8f4f6695d89f642e1dab8b` |
| 266.4 | 2 | 2 | 0.0011098779134295228 | 0 | `2774e1e104b8441287c43e40b45a54cc` |
| 267.4 | 2 | 2 | 0.0011098779134295228 | 0 | `3970edcf26334b5492772ba0104eba8d` |
| 268.4 | 2 | 2 | 0.0011098779134295228 | 0 | `71e607b81d8c4f9eb6f313843edf3161` |
| 269.4 | 2 | 2 | 0.0011098779134295228 | 0 | `169dc5c77290474287763877c172b5ea` |
| 270.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a3bb2f7bfdff41fa950c2747224eaf52` |
| 271.4 | 2 | 2 | 0.0011098779134295228 | 0 | `8e77080a49bf404f933061cc8b414097` |
| 272.4 | 2 | 2 | 0.0011098779134295228 | 0 | `196aee2d944e450887688ba738f0658f` |
| 273.4 | 2 | 2 | 0.0011098779134295228 | 0 | `a5fa991bde774467b6a295214802f826` |
| 274.4 | 2 | 2 | 0.0011098779134295228 | 0 | `b36773e6b5e44857a497801c25271eae` |
| 275.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c227a51fd507412ebac1eda68d80d8fe` |
| 276.4 | 2 | 2 | 0.0011098779134295228 | 0 | `57149c54f6ca47408e63a7b72712b838` |
| 277.4 | 2 | 2 | 0.0011098779134295228 | 0 | `ef5b88b9366b417db0db5b16affbbf2f` |
| 278.4 | 2 | 2 | 0.0011098779134295228 | 0 | `87e5e44b61414c4ea18e5c0f72226036` |
| 279.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c4754711a74d4b63a88b5a7c02c3c620` |
| 280.4 | 2 | 2 | 0.0011098779134295228 | 0 | `27064a955c4144a28a0e892a03bb6452` |
| 281.4 | 2 | 2 | 0.0011098779134295228 | 0 | `45cb5fe5e1b649f49b477847db9d0364` |
| 282.4 | 2 | 2 | 0.0011098779134295228 | 0 | `5122654021bf42289a5becebe19812df` |
| 283.4 | 2 | 2 | 0.0011098779134295228 | 0 | `5ec8cac2a83b4783b932452c60f666ae` |
| 284.4 | 2 | 2 | 0.0011098779134295228 | 0 | `47cca133da1a48f89ad7d6d2f1812a6b` |
| 285.4 | 2 | 2 | 0.0011098779134295228 | 0 | `c4e24dcecd4e4dfca21299c377d0a27c` |
| 286.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1ff0ebfa76454baf9f368ec58da06673` |
| 287.4 | 2 | 2 | 0.0011098779134295228 | 0 | `11f789d5d1244704960ad563028c6612` |
| 288.4 | 2 | 2 | 0.0011098779134295228 | 0 | `6adbf780c54d42baae0ed06b0b3fc35c` |
| 289.4 | 2 | 2 | 0.0011098779134295228 | 0 | `4669c628590346d6a99443916a2a4642` |
| 290.4 | 2 | 2 | 0.0011098779134295228 | 0 | `eaad800a0f6e4691b054b24db37a2c21` |
| 291.4 | 2 | 2 | 0.0011098779134295228 | 0 | `212f2af63ac64875abc2d8a3a8a0f672` |
| 292.4 | 2 | 2 | 0.0011098779134295228 | 0 | `e41514b092a6471ca01ab1846ffd2b75` |
| 293.4 | 2 | 2 | 0.0011098779134295228 | 0 | `60f2d4775ab14ed38599da1ea4bcee5c` |
| 294.4 | 2 | 2 | 0.0011098779134295228 | 0 | `26560117b033433bb9a5dc55c05cf7ac` |
| 295.4 | 2 | 2 | 0.0011098779134295228 | 0 | `216ae96909b64737a3db4328f0e747d9` |
| 296.4 | 2 | 2 | 0.0011098779134295228 | 0 | `321aed41d2a94c338d51d15d7fc49cd4` |
| 297.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1d8dc3349dc147b6891f35d869125d01` |
| 298.4 | 2 | 2 | 0.0011098779134295228 | 0 | `1eec5d9f210b4e7fa566d26a826cf17d` |
| 299.4 | 2 | 2 | 0.0011098779134295228 | 0 | `90428797e3c34e138a1257682745791c` |
| 300.0 | 2 | 2 | 0.0011098779134295228 | 0 | `cc54b0a6658d4c189095748267b69189` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=875
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 908 | 0.10172540024580641 / 0.4014952249999624 | 0 / 526 | 526 / 0 | 526 / 0 | 237 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 526 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/526 | 0.0% | no attributable action-effect or objective-progress evidence (526) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 80 | 0 / 0 | 37 | 8 | 29.0 | 0 |
| 30.0–60.0 | 103 | 0 / 0 | 84 | 55 | 30.0 | 0 |
| 60.0–90.0 | 83 | 0 / 0 | 77 | 46 | 30.0 | 0 |
| 90.0–120.0 | 99 | 0 / 0 | 562 | 82 | 30.0 | 0 |
| 120.0–150.0 | 104 | 0 / 0 | 91 | 63 | 1.0 | 0 |
| 150.0–180.0 | 90 | 0 / 0 | 25 | 0 | 0.0 | 0 |
| 180.0–210.0 | 110 | 0 / 0 | 9 | 0 | 0.0 | 0 |
| 210.0–240.0 | 77 | 0 / 0 | 80 | 0 | 0.0 | 0 |
| 240.0–270.0 | 103 | 0 / 0 | 36 | 1 | 0.0 | 0 |
| 270.0–300.0 | 59 | 0 / 0 | 83 | 0 | 0.0 | 0 |
| 300.0–310.09221676702145 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1a18551011874f7b8a1ee335b5504d0c` |
| 2.0 | 2 | 2 | 0.0033333333333333335 | 2 | `87c22a42aa9f42b6871efd78fc23921a` |
| 3.6 | 3 | 3 | 0.005 | 1 | `b76894e9c9ba49e7ba00e4f0bc2ade57` |
| 4.6 | 4 | 4 | 0.006666666666666667 | 1 | `5c1abc262fb54073a9e5880177656cb3` |
| 6.0 | 6 | 6 | 0.01 | 2 | `f33acf3a2e744eafbb810528e50a1521` |
| 8.0 | 8 | 8 | 0.013333333333333334 | 2 | `989dcff6b3bf4105b03303bd12ad9f76` |
| 9.4 | 9 | 9 | 0.015 | 1 | `27adade5dfc54e9089b66722ea3ba5bb` |
| 11.0 | 11 | 11 | 0.018333333333333333 | 2 | `86e0f325c80a49578c4857486e88381e` |
| 13.0 | 13 | 13 | 0.021666666666666667 | 2 | `c5415816a2a044249d2b19d77e6de2f8` |
| 14.8 | 14 | 14 | 0.023333333333333334 | 1 | `66253126acee4a558b338fbdabc9f042` |
| 16.2 | 16 | 16 | 0.02666666666666667 | 2 | `a1cadfec1eed4fb985f5378e724cda79` |
| 17.6 | 17 | 17 | 0.028333333333333332 | 1 | `a6c89318164b4f6b864127eb73338087` |
| 19.6 | 19 | 19 | 0.03166666666666667 | 2 | `33fa178789b942faae4abeed106aa6dd` |
| 21.2 | 21 | 21 | 0.035 | 2 | `fff474e202b0457cbf8151671573b948` |
| 22.4 | 22 | 22 | 0.03666666666666667 | 1 | `bdd687ae283147a4bdf4addaaea8de1f` |
| 23.8 | 24 | 24 | 0.04 | 2 | `249bd7ceb0ce4dd39c6a732bdf580d0f` |
| 25.6 | 25 | 25 | 0.041666666666666664 | 1 | `81c340dc7709452b88879ca191aeb736` |
| 27.2 | 27 | 27 | 0.045 | 2 | `d5ee6bd4120148edb6342e4931837e0d` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 1 | `27ac15e108114194b9598525b624b026` |
| 29.2 | 29 | 29 | 0.04833333333333333 | 1 | `a57cb00ada7d4fe3beff51fdd91763fb` |
| 30.2 | 30 | 30 | 0.05 | 1 | `54790e47a5fb4a61aed0b6f10e72f3b8` |
| 31.2 | 31 | 31 | 0.051666666666666666 | 1 | `16768429c0304e2b9a914a3ad29e3ec8` |
| 32.6 | 32 | 32 | 0.05333333333333334 | 1 | `59cbab3faa1a43abad4115a4d04f847e` |
| 34.4 | 34 | 34 | 0.056666666666666664 | 2 | `176276b4a6f74f7e89978a74c6ab5448` |
| 35.8 | 35 | 35 | 0.058333333333333334 | 1 | `af05e9ae8a174904b94527f8c6f633d5` |
| 37.2 | 37 | 37 | 0.06166666666666667 | 2 | `901d84f47e774fb5be051741eed2ba7d` |
| 38.2 | 38 | 38 | 0.06333333333333334 | 1 | `fd4598acebbb495d84786827bc319042` |
| 39.2 | 39 | 39 | 0.065 | 1 | `1bf6eec5795c46719a56081404b839e2` |
| 40.2 | 40 | 40 | 0.06666666666666667 | 1 | `f82e97a5c8af4fee8f6a7727150700bd` |
| 41.2 | 41 | 41 | 0.06833333333333333 | 1 | `b8a5d84d619e48518bc39aa4a6dd20d6` |
| 42.6 | 42 | 42 | 0.07 | 1 | `e30acdec680344fe88ef8b871b3200c1` |
| 44.4 | 44 | 44 | 0.07333333333333333 | 2 | `ab7353443e2b4a71816b2cdeb4a9ead3` |
| 46.0 | 46 | 46 | 0.07666666666666666 | 2 | `347ef9ec53c249f19a237420c7154a0c` |
| 47.4 | 47 | 47 | 0.07833333333333334 | 1 | `b8b469e35942431d99d2b3e6fcc31184` |
| 48.4 | 48 | 48 | 0.08 | 1 | `c6efb61aaab04d37a0225dc186e68853` |
| 49.4 | 49 | 49 | 0.08166666666666667 | 1 | `65760d33dde4473e88b9037970a7c1ac` |
| 50.4 | 50 | 50 | 0.08333333333333333 | 1 | `0096175cf79747c2bf26c98d277e5502` |
| 51.4 | 51 | 51 | 0.085 | 1 | `a549710e8d014fcfb728a16a789229b5` |
| 52.8 | 53 | 53 | 0.08833333333333333 | 2 | `d8362afaeb594bd6bc954b4edeb9118a` |
| 54.6 | 54 | 54 | 0.09 | 1 | `96bcbe5324894d66b4062772996cd324` |
| 56.4 | 56 | 56 | 0.09333333333333334 | 2 | `4df1b9ee92544057b40473e282b5b9a4` |
| 57.6 | 57 | 57 | 0.095 | 1 | `c810e126b38f4b769c99b832039e1619` |
| 58.6 | 58 | 58 | 0.09666666666666666 | 1 | `e31483181c0047d1a03e45a70ff653a1` |
| 59.6 | 59 | 59 | 0.09833333333333333 | 1 | `19ce01c14fb24d19af86665bb66d73df` |
| 60.6 | 60 | 60 | 0.1 | 1 | `6b3fe7e6c1134edd8fb8b9c0694151ce` |
| 61.6 | 61 | 61 | 0.10166666666666667 | 1 | `b37552b3ef9c42b886cf2f2d0a69c4c5` |
| 62.8 | 63 | 63 | 0.105 | 2 | `180ddc6e4df144c7906725ed2f0c6b34` |
| 64.4 | 64 | 64 | 0.10666666666666667 | 1 | `0ac118c0080a4b18ac01214ea542e2e9` |
| 65.8 | 66 | 66 | 0.11 | 2 | `dfdab167e3fa457c9e78395d666de0da` |
| 67.4 | 67 | 67 | 0.11166666666666666 | 1 | `3815adb9419c4e8cbcebdce2fc525a97` |
| 69.2 | 69 | 69 | 0.115 | 2 | `e76e3e9ef7cc4a0cb90fc2b4302f334c` |
| 71.0 | 71 | 71 | 0.11833333333333333 | 2 | `d1b832136ec74462b652286b2fa2b499` |
| 72.6 | 72 | 72 | 0.12 | 1 | `21e8f5e6808247b4bc379857e653dd73` |
| 74.0 | 74 | 74 | 0.12333333333333334 | 2 | `de36d59823c2408ca433ebd6779c744a` |
| 75.8 | 76 | 76 | 0.12666666666666668 | 2 | `cd36aa6c1bbb49328f5f65325a2b74d2` |
| 77.6 | 77 | 77 | 0.12833333333333333 | 1 | `e16f5ed0016c45a49750d9ec04d77e07` |
| 78.8 | 78 | 78 | 0.13 | 1 | `537f88e968e242c5ab3e7936e620193c` |
| 79.8 | 79 | 79 | 0.13166666666666665 | 1 | `001e6fa362a4427291c0309e0924f423` |
| 80.8 | 80 | 80 | 0.13333333333333333 | 1 | `b63f1e7006fe4a20853556af4ea103c0` |
| 81.8 | 81 | 81 | 0.135 | 1 | `c8b41b274b1a4ebbb642d687c1a1528d` |
| 82.8 | 82 | 82 | 0.13666666666666666 | 1 | `7ee8e46c83174cb9ae68dbadbc63c87e` |
| 84.0 | 84 | 84 | 0.14 | 2 | `ff7f033722f146a29505f7defdb1c6fe` |
| 85.6 | 85 | 85 | 0.14166666666666666 | 1 | `2c131b940da44c40921e47a0fbbc089a` |
| 87.2 | 87 | 87 | 0.145 | 2 | `b9e46c2451c544eaa3581d8e1f0f01ba` |
| 88.8 | 88 | 88 | 0.14666666666666667 | 1 | `a28eb506110e42129a5239858f802fb0` |
| 89.8 | 89 | 89 | 0.14833333333333334 | 1 | `11fed6b528e7435eada111aa78f1e3ec` |
| 90.8 | 90 | 90 | 0.15 | 1 | `89228138f6d94e49a6ac7bb8259c516b` |
| 91.8 | 91 | 91 | 0.15166666666666667 | 1 | `74f3af7bf71545c5a1a0d537d249204f` |
| 92.8 | 92 | 92 | 0.15333333333333332 | 1 | `ba3188c0b2444526862b007ba7141e93` |
| 93.8 | 94 | 94 | 0.15666666666666668 | 2 | `9e96820bc7734f35b138eb67c3694cbc` |
| 95.4 | 95 | 95 | 0.15833333333333333 | 1 | `1486676c16474d95830063dac4bd2105` |
| 97.0 | 97 | 97 | 0.16166666666666665 | 2 | `90d93d00b2c6423686bf064fcd2083b6` |
| 98.6 | 98 | 98 | 0.16333333333333333 | 1 | `c6264a8fa8954a2ea565868d3ebdd659` |
| 99.8 | 99 | 99 | 0.165 | 1 | `5b5cb2974ad24a2eb7eb6ac3ad482074` |
| 101.2 | 101 | 101 | 0.16833333333333333 | 2 | `66e1c3a55f6e4f69af0734f59ff2d31e` |
| 102.8 | 102 | 102 | 0.17 | 1 | `ccfab49f4cca483087da9a1b6e85acd4` |
| 104.2 | 104 | 104 | 0.17333333333333334 | 2 | `001a49581040434b99999b3b547801cc` |
| 105.4 | 105 | 105 | 0.175 | 1 | `fed94869d56c44f49d4d0533b1f7efb9` |
| 106.4 | 106 | 106 | 0.17666666666666667 | 1 | `b119e19497194e418df167840f2e88e3` |
| 107.4 | 107 | 107 | 0.17833333333333334 | 1 | `f5fddd0b79f2425698a3774cfbc7b958` |
| 108.4 | 108 | 108 | 0.18 | 1 | `257111d164bf459c9d26f4b486e5b1dd` |
| 109.4 | 109 | 109 | 0.18166666666666667 | 1 | `26f6821d232342a88720671e63ce6400` |
| 110.6 | 110 | 110 | 0.18333333333333332 | 1 | `119d5124a43d41b8983625747bb6c787` |
| 112.6 | 112 | 112 | 0.18666666666666668 | 2 | `4c1f7997863b47ed84de381cda4a36c4` |
| 114.2 | 114 | 114 | 0.19 | 2 | `03564706fe1b41ceb66e4f9d486a78e8` |
| 115.6 | 115 | 115 | 0.19166666666666668 | 1 | `270630fc3a334fb2908f3634f6016f1e` |
| 116.6 | 116 | 116 | 0.19333333333333333 | 1 | `9bb2a423957144edb8ae780a46fbd958` |
| 117.6 | 117 | 117 | 0.195 | 1 | `9db847b12cf84934a45c568250f4f863` |
| 118.6 | 118 | 118 | 0.19666666666666666 | 1 | `c5b9804a94ae4a38a5f9851c6989feea` |
| 119.6 | 119 | 119 | 0.19833333333333333 | 1 | `00cb531fc6b64397a7c020194df0725b` |
| 121.2 | 120 | 120 | 0.2 | 1 | `e1b69f9bd8d14294a9701af08cec7050` |
| 122.6 | 120 | 120 | 0.2 | 0 | `a469813f060440558037249bc8622bf5` |
| 124.6 | 120 | 120 | 0.2 | 0 | `7baa3392e6914d128e3ced0b4fda78c1` |
| 125.8 | 120 | 120 | 0.2 | 0 | `2d2bbebf93fa4d4386dfc8f4e18b0047` |
| 126.8 | 120 | 120 | 0.2 | 0 | `3e8b75c881114a418b50debaaa0649a1` |
| 127.8 | 120 | 120 | 0.2 | 0 | `178952ee23c645fe90039225ae2e8077` |
| 128.8 | 120 | 120 | 0.2 | 0 | `660cef53caa342ab9105bcc269ae7fdc` |
| 129.8 | 120 | 120 | 0.2 | 0 | `dec7080f671742058c8e3754228d93f7` |
| 131.2 | 120 | 120 | 0.2 | 0 | `e469d62e173f41bca2ff4fcb612e070a` |
| 133.2 | 120 | 120 | 0.2 | 0 | `62dbc3cb984e46f8b86109d34887a6d1` |
| 135.2 | 120 | 120 | 0.2 | 0 | `5a0eb0eed059475a8adb73523cac7183` |
| 136.4 | 120 | 120 | 0.2 | 0 | `8947426e5a8142778e81b05418ca5b32` |
| 137.4 | 120 | 120 | 0.2 | 0 | `47b04c9ad7bb450db8c0debce38e42b2` |
| 138.4 | 120 | 120 | 0.2 | 0 | `6f83c67b795947a39b8a487670196641` |
| 139.4 | 120 | 120 | 0.2 | 0 | `9971efe0dab74434a0d66ed737c8a13a` |
| 140.4 | 120 | 120 | 0.2 | 0 | `55488f95a51c449daf20fbc830d52358` |
| 141.8 | 120 | 120 | 0.2 | 0 | `32380541e2df47208d81144a322409f8` |
| 143.8 | 120 | 120 | 0.2 | 0 | `00f699ff4b3644dfb14e08ef6679be64` |
| 145.8 | 120 | 120 | 0.2 | 0 | `b3ac02ce539d4c879af20fa07889c1a5` |
| 146.8 | 120 | 120 | 0.2 | 0 | `ee02f5522da640ce986067ae4261cb56` |
| 147.8 | 120 | 120 | 0.2 | 0 | `67918a49b56945d98385f389605b283c` |
| 148.8 | 120 | 120 | 0.2 | 0 | `81e82c361d0247ff8fe7d181b62defd8` |
| 149.8 | 120 | 120 | 0.2 | 0 | `c897601f4cc2441f978aeea1b85f0574` |
| 150.8 | 120 | 120 | 0.2 | 0 | `33aebd017d1b4d36a609fac98395c3d5` |
| 151.8 | 120 | 120 | 0.2 | 0 | `edbecb61efd54337ae015265c4a7dfb8` |
| 152.8 | 120 | 120 | 0.2 | 0 | `bb2658e6a7a044408eafe8ecb3f537d1` |
| 153.8 | 120 | 120 | 0.2 | 0 | `763b430b26d1416e8b342d87deb9fd8e` |
| 155.8 | 120 | 120 | 0.2 | 0 | `0464f0da648549c5886e7a22c5f5efac` |
| 157.2 | 120 | 120 | 0.2 | 0 | `62bd6ab91e4c4598af7f7abc7aaf9187` |
| 159.0 | 120 | 120 | 0.2 | 0 | `5dbd694cf1db4b2e9f96792cb39d028f` |
| 161.0 | 120 | 120 | 0.2 | 0 | `afbb6f9a4bd144e68e9b4fea9357757f` |
| 162.8 | 120 | 120 | 0.2 | 0 | `4d46267dc6d244988d7aaafe9bda608d` |
| 164.6 | 120 | 120 | 0.2 | 0 | `9d294b07a30d4561a2461e1158f120c1` |
| 166.6 | 120 | 120 | 0.2 | 0 | `320aadf65e6c48219a6778b412e0a315` |
| 168.6 | 120 | 120 | 0.2 | 0 | `3f398774b5a146ad85d0314ec3cd805c` |
| 170.2 | 120 | 120 | 0.2 | 0 | `6853a5a679fe4fbc83d6346aaf769f20` |
| 171.6 | 120 | 120 | 0.2 | 0 | `e040c218b73f4c909283b0bc83b47789` |
| 172.6 | 120 | 120 | 0.2 | 0 | `640e24a0b2494d3996b05c6eacdd13aa` |
| 173.6 | 120 | 120 | 0.2 | 0 | `47b18268380b4a8286d23671108ffa0d` |
| 174.6 | 120 | 120 | 0.2 | 0 | `08c74688b7df4b59bd99b6d9666e7fa2` |
| 175.6 | 120 | 120 | 0.2 | 0 | `5ea42770bd0442a5bd29ca80da72586e` |
| 177.2 | 120 | 120 | 0.2 | 0 | `16bbf259d9c443dca3d87a5d16e9b96c` |
| 179.2 | 120 | 120 | 0.2 | 0 | `ad8a09cc707d42f4a66340b654d55038` |
| 181.0 | 120 | 120 | 0.2 | 0 | `8a185e3141ef404aa4cd35c5e31df2a5` |
| 183.0 | 120 | 120 | 0.2 | 0 | `b709da3de56e48ffa80c4ae9ccde650a` |
| 185.0 | 120 | 120 | 0.2 | 0 | `e77ba9bfb83a44df85ddbfba6f1b6d3a` |
| 186.6 | 120 | 120 | 0.2 | 0 | `89ed992cf5f041409b9047c8622372a9` |
| 188.0 | 120 | 120 | 0.2 | 0 | `a4101be8e0da475b9c83b8fc1080be50` |
| 189.0 | 120 | 120 | 0.2 | 0 | `f24b450087634b7691e767c27af3c26e` |
| 190.0 | 120 | 120 | 0.2 | 0 | `654a468c57e745fd91fea3c477574c91` |
| 191.0 | 120 | 120 | 0.2 | 0 | `8d5ed7868ec5482e800a5efd282ba562` |
| 192.0 | 120 | 120 | 0.2 | 0 | `3c3dee1bdc1d477283d4fc246b0d09f1` |
| 193.0 | 120 | 120 | 0.2 | 0 | `1984fbb84d834dc6830cce076a6084a2` |
| 194.0 | 120 | 120 | 0.2 | 0 | `cd8e884a95724433bc85867ec83b9cb1` |
| 195.6 | 120 | 120 | 0.2 | 0 | `656f13b0a9cc4c58a12c69fc22db9597` |
| 196.8 | 120 | 120 | 0.2 | 0 | `95e40a26103e4b5f8c34da67f558b493` |
| 197.8 | 120 | 120 | 0.2 | 0 | `859eeea614154869a93b625063b9b062` |
| 198.8 | 120 | 120 | 0.2 | 0 | `25bbd7ac24f242328030f888e8d2e874` |
| 199.8 | 120 | 120 | 0.2 | 0 | `ffbc4640527b442b831bd34bfe8b37d9` |
| 200.8 | 120 | 120 | 0.2 | 0 | `a2b15b539f584102ba9c72383f7771b9` |
| 202.6 | 120 | 120 | 0.2 | 0 | `2c0df9d2359c48bf96c4e7109f05acc1` |
| 204.6 | 120 | 120 | 0.2 | 0 | `8f34db24235b47e5bfad46262979922e` |
| 205.8 | 120 | 120 | 0.2 | 0 | `fff163dcc93b480c859235a71c0bd691` |
| 206.8 | 120 | 120 | 0.2 | 0 | `7990e438f2834c0e861a43e1ec2a077a` |
| 207.8 | 120 | 120 | 0.2 | 0 | `77b9c8566db647a8a9dc71943ba62304` |
| 208.8 | 120 | 120 | 0.2 | 0 | `cbf4656953764159ae81cfd4dc4cff91` |
| 209.8 | 120 | 120 | 0.2 | 0 | `5c9c5c1a13694358b62166f3c15768f5` |
| 211.4 | 120 | 120 | 0.2 | 0 | `b465508c46ce48739fe580c9745de9e4` |
| 212.4 | 120 | 120 | 0.2 | 0 | `5a51cca1d8844c4fbd667d03f7258e48` |
| 213.4 | 120 | 120 | 0.2 | 0 | `27eb3d2c489a4ff89535cf34608c0078` |
| 214.4 | 120 | 120 | 0.2 | 0 | `d138cd8c633944aa9f6c31e42af8b15b` |
| 215.4 | 120 | 120 | 0.2 | 0 | `808f9b38625d49da8ead88f5b6926f8e` |
| 216.4 | 120 | 120 | 0.2 | 0 | `13944db479d242869a49de6710ee747d` |
| 218.4 | 120 | 120 | 0.2 | 0 | `704f1c53b4af45bfab1810e22ad40658` |
| 220.4 | 120 | 120 | 0.2 | 0 | `d41885a854fd4fd1ac54a677b097332f` |
| 222.4 | 120 | 120 | 0.2 | 0 | `0a0f8bbecb1d40af910367aeee25dd8f` |
| 224.0 | 120 | 120 | 0.2 | 0 | `1d0d9deb9e6c4064af6e0f7098949825` |
| 225.6 | 120 | 120 | 0.2 | 0 | `1f02887cf730464694ac6de76711fabc` |
| 227.6 | 120 | 120 | 0.2 | 0 | `a055a6c7b1634caa9e873b1ce0ef5c3d` |
| 229.6 | 120 | 120 | 0.2 | 0 | `e4e2b3c16c794ab4aa02e63e31519510` |
| 231.2 | 120 | 120 | 0.2 | 0 | `5e04878c394d44f0acf1238c451db2e6` |
| 232.6 | 120 | 120 | 0.2 | 0 | `46af5516ad924403b1087aa5a1a7afd0` |
| 234.6 | 120 | 120 | 0.2 | 0 | `9551557eaa0347c59c968491406f7871` |
| 236.4 | 120 | 120 | 0.2 | 0 | `7e9b408a96d744e3bb8813a7314ac0a9` |
| 238.2 | 120 | 120 | 0.2 | 0 | `5050085cf45f475182d00b390f0891a2` |
| 239.8 | 120 | 120 | 0.2 | 0 | `587772136e594d32909b85354cdec50d` |
| 241.4 | 120 | 120 | 0.2 | 0 | `248b20e05f1947399c347fda50f7346d` |
| 242.6 | 120 | 120 | 0.2 | 0 | `565a1fcaa6db4ea191d3e7b8d915fecb` |
| 243.6 | 120 | 120 | 0.2 | 0 | `fdd6c3569f0e43bb8c1f6d378c1eb994` |
| 244.6 | 120 | 120 | 0.2 | 0 | `8b5cb5007d344d6194ef65fd3c44af69` |
| 245.6 | 120 | 120 | 0.2 | 0 | `6a4a2a658f68447ead29193408e12b16` |
| 246.6 | 120 | 120 | 0.2 | 0 | `649cd178828a4919981e44e6f79599d8` |
| 247.6 | 120 | 120 | 0.2 | 0 | `10eab694ed0e4f079816a138a95908eb` |
| 249.4 | 120 | 120 | 0.2 | 0 | `c340a3ef371f4dc88bf7442472ae1dfa` |
| 251.2 | 120 | 120 | 0.2 | 0 | `14876b59f6ae4fae8bf1f5752f40b6b9` |
| 252.2 | 120 | 120 | 0.2 | 0 | `65c16b1394324403be3ccb66eb36e003` |
| 253.2 | 120 | 120 | 0.2 | 0 | `ea03a41624124545a8ce5227fcb0a3ce` |
| 254.2 | 120 | 120 | 0.2 | 0 | `1fe0b005d76841a5ba9f5eec571004c6` |
| 255.2 | 120 | 120 | 0.2 | 0 | `39a341a8ad7c4931a1d78f7bd761d901` |
| 256.2 | 120 | 120 | 0.2 | 0 | `0bd45e52aa4f4c628d70652ad4101bd4` |
| 257.6 | 120 | 120 | 0.2 | 0 | `21e141270f7646b886c31c295a85d90e` |
| 259.4 | 120 | 120 | 0.2 | 0 | `e5a40cad3c554daa847753c7dbbcab2d` |
| 261.0 | 120 | 120 | 0.2 | 0 | `31a74295847f45d8bbc327a756a28b71` |
| 262.0 | 120 | 120 | 0.2 | 0 | `d8d1dd0dd6f64a6085e1f2e304ef7bbe` |
| 263.0 | 120 | 120 | 0.2 | 0 | `a98bf49a5796460f8b20cf433d49db8f` |
| 264.0 | 120 | 120 | 0.2 | 0 | `fc0a137c798a4b0b9b32b48cb65e1e81` |
| 265.0 | 120 | 120 | 0.2 | 0 | `59238e5cba014a4db407103806b14e11` |
| 266.0 | 120 | 120 | 0.2 | 0 | `8fe870f3e31e4277bc562d90802d6db2` |
| 267.6 | 120 | 120 | 0.2 | 0 | `18c8e723820044d08477a9599956d3cc` |
| 269.4 | 120 | 120 | 0.2 | 0 | `5312c65134fa4fe79d269eed90b3ba1a` |
| 271.2 | 120 | 120 | 0.2 | 0 | `dba4cea503454e31bfa02d0e2843a4ba` |
| 272.8 | 120 | 120 | 0.2 | 0 | `22e11ea8c9514a85b00878609eda25f1` |
| 274.4 | 120 | 120 | 0.2 | 0 | `6a92c65c3a1c4797aeaec5bd9581dfb8` |
| 276.2 | 120 | 120 | 0.2 | 0 | `8dbd7293d8474283ad6a18313535e0e3` |
| 278.2 | 120 | 120 | 0.2 | 0 | `8e777ff326d34bf1872c7d7a92e5d34d` |
| 279.8 | 120 | 120 | 0.2 | 0 | `30ae4edade73403b8f4299ace910a38e` |
| 281.4 | 120 | 120 | 0.2 | 0 | `479950a623cf4e4786cd7e4e25595255` |
| 283.2 | 120 | 120 | 0.2 | 0 | `4726bbf18e99404eb45456c1f031eb52` |
| 285.2 | 120 | 120 | 0.2 | 0 | `c85e409a7b2c43bda3888482e81a8ffe` |
| 287.0 | 120 | 120 | 0.2 | 0 | `a33dcf2ce8834ffaa4a4dabb0f68f816` |
| 288.2 | 120 | 120 | 0.2 | 0 | `1ccee47f938a4a62833b764e4cd923a6` |
| 290.0 | 120 | 120 | 0.2 | 0 | `d49cf03d8a4540acbad69622f92a85b2` |
| 291.4 | 120 | 120 | 0.2 | 0 | `a0e848b208334bd9bfda7a6ce058e9d9` |
| 293.2 | 120 | 120 | 0.2 | 0 | `38d98a605c3b4d3ebe07e86f3c9f16c5` |
| 295.2 | 120 | 120 | 0.2 | 0 | `cf214b26dfe848ea89e836c9fe6cab93` |
| 297.0 | 120 | 120 | 0.2 | 0 | `706d2ef05fe640ba8cca8a213fad6e37` |
| 298.6 | 120 | 120 | 0.2 | 0 | `f86c2b3d771342f4a5c3c2a579047a2a` |
| 300.0 | 120 | 120 | 0.2 | 0 | `7b7efcfac2cf4e03b8ba3d034bf27f46` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=526
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1374 | 0.04440289928472439 / 0.12633671899675392 | 0 / 875 | 875 / 0 | 875 / 0 | 334 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 875 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/875 | 0.0% | no attributable action-effect or objective-progress evidence (875) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 136 | 0 / 0 | 216 | 16 | 7.0 | 0 |
| 30.0–60.0 | 134 | 0 / 0 | 313 | 36 | 1.0 | 0 |
| 60.0–90.0 | 139 | 0 / 0 | 397 | 71 | 39.0 | 0 |
| 90.0–120.0 | 139 | 0 / 0 | 458 | 30 | -28.0 | 0 |
| 120.0–150.0 | 134 | 0 / 0 | 1098 | 39 | 0.0 | 0 |
| 150.0–180.0 | 140 | 0 / 0 | 192 | 23 | -12.0 | 0 |
| 180.0–210.0 | 138 | 0 / 0 | 217 | 41 | 39.0 | 0 |
| 210.0–240.0 | 141 | 0 / 0 | 99 | 25 | -37.0 | 0 |
| 240.0–270.0 | 137 | 0 / 0 | 990 | 20 | 12.0 | 0 |
| 270.0–300.0 | 136 | 0 / 0 | 1151 | 48 | 1.0 | 0 |
| 300.0–300.4624991810124 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1ffd3dc6fdbd467480641a3287337172` |
| 1.4 | 3 | 3 | 0.0038412291933418692 | 3 | `85436a6194124457a172bb8fe6fd99f8` |
| 2.4 | 9 | 9 | 0.011523687580025609 | 6 | `70edb518cb35406cabd5623ad4cda680` |
| 3.4 | 15 | 15 | 0.019206145966709345 | 6 | `b3894de68bdc497c9daa2151f7f37cad` |
| 4.4 | 16 | 16 | 0.020486555697823303 | 1 | `9d0e88dc7f774dd788d00be5c96b42c0` |
| 5.4 | 2 | 16 | 0.020486555697823303 | -14 | `6356385fd07d4edcb47d6d3dbb7b9fab` |
| 6.4 | 7 | 16 | 0.020486555697823303 | 5 | `897c9630a8534f33b3a266f7a02cb0dc` |
| 7.4 | 7 | 16 | 0.020486555697823303 | 0 | `5deee69e37bc4835ab905f0ec47676fa` |
| 8.4 | 7 | 16 | 0.020486555697823303 | 0 | `d71371a6cd134bc5b2fbdb3ae3c5e60a` |
| 9.4 | 2 | 16 | 0.020486555697823303 | -5 | `d06c5912ad104634a1d8a8eb9e4ccf7c` |
| 10.4 | 8 | 16 | 0.020486555697823303 | 6 | `207ca0c68ccb46e99df538d8d4071cd6` |
| 11.6 | 15 | 16 | 0.020486555697823303 | 7 | `273ab597284a404692c4b7a17a15b068` |
| 12.6 | 21 | 21 | 0.026888604353393086 | 6 | `8662562556094ee496e9cf303409d7e5` |
| 13.6 | 27 | 27 | 0.034571062740076826 | 6 | `70a7071e2f9a4e2abaf7234970f46f05` |
| 14.6 | 28 | 28 | 0.03585147247119078 | 1 | `3f26a80d4b3b428ebcdb69cba2ef98d4` |
| 15.6 | 32 | 32 | 0.040973111395646605 | 4 | `f3a1ee8b8f9e4da2b97031c6e4cd6f70` |
| 16.6 | 36 | 36 | 0.046094750320102434 | 4 | `41c85d30e5d34fd4b8581dc379b61b3d` |
| 17.6 | 2 | 36 | 0.046094750320102434 | -34 | `ba7e3a27bfce43f98b9393baf7a7f6fa` |
| 18.6 | 8 | 36 | 0.046094750320102434 | 6 | `adc9c430bd194d9eb418637fb936e7c0` |
| 19.6 | 14 | 36 | 0.046094750320102434 | 6 | `bfd76f0a8eaa4ab7bdb1d5ce1624c7de` |
| 21.0 | 23 | 36 | 0.046094750320102434 | 9 | `5bf0a30d909644dabf9773783642db0d` |
| 22.2 | 29 | 36 | 0.046094750320102434 | 6 | `6d687a2601574ccc83bac756b102b2f9` |
| 23.2 | 30 | 36 | 0.046094750320102434 | 1 | `d1e8388a83d14a9dbf0f72ff4d66e602` |
| 24.2 | 2 | 36 | 0.046094750320102434 | -28 | `f3b43894f3954c88a0ad4520d28662d6` |
| 25.2 | 8 | 36 | 0.046094750320102434 | 6 | `1f5660d86f6c42de98a876ac628018e5` |
| 26.2 | 14 | 36 | 0.046094750320102434 | 6 | `2ec1cb59ee484cc4a634679681496b89` |
| 27.2 | 17 | 36 | 0.046094750320102434 | 3 | `2c1f4bc157cf494eb0c5a105b58dc9e3` |
| 28.2 | 1 | 36 | 0.046094750320102434 | -16 | `7fff9cd9521b4f168d21c9b98c73383b` |
| 29.2 | 7 | 36 | 0.046094750320102434 | 6 | `2e81a7b4e3974aeeaefd88adfb98d71a` |
| 30.2 | 13 | 36 | 0.046094750320102434 | 6 | `9c8a00139f50429e816ad58e5121f740` |
| 31.4 | 20 | 36 | 0.046094750320102434 | 7 | `04cc2d4a6f8644159dcdc4900e6e2922` |
| 32.6 | 26 | 36 | 0.046094750320102434 | 6 | `a39704f74ac549698c027ed5e4c1250f` |
| 33.6 | 26 | 36 | 0.046094750320102434 | 0 | `a8283eb6e6484c7b88564d161ba80553` |
| 34.6 | 4 | 36 | 0.046094750320102434 | -22 | `4c28019204664ffab07cf0c2ff37139f` |
| 35.6 | 10 | 36 | 0.046094750320102434 | 6 | `23730ea59a14418fbd252ff8ac1bffe5` |
| 36.6 | 16 | 36 | 0.046094750320102434 | 6 | `6635f65e64ea4aed801faebeeb02c8cf` |
| 37.6 | 22 | 36 | 0.046094750320102434 | 6 | `4929d7e1209e43399ff17f7279dee71d` |
| 38.6 | 28 | 36 | 0.046094750320102434 | 6 | `232b1959593c41d2bde03a28253f7ff7` |
| 39.6 | 35 | 36 | 0.046094750320102434 | 7 | `6aadb104b1334c0ba1f33e69db96eaa6` |
| 41.0 | 43 | 43 | 0.05505761843790013 | 8 | `f5a946b01ef34f8ab05b57fa169278aa` |
| 42.0 | 49 | 49 | 0.06274007682458387 | 6 | `ef61ddd3538e43ee8fa29135a66a0363` |
| 43.0 | 55 | 55 | 0.07042253521126761 | 6 | `2a68a095129c4a3886813512fb7c3c2f` |
| 44.0 | 57 | 57 | 0.07298335467349552 | 2 | `46582562c9b749dfaa62bd3c3e23c37c` |
| 45.0 | 57 | 57 | 0.07298335467349552 | 0 | `c7fb9fbcd0da4202b62e34c3801fc0a0` |
| 46.0 | 3 | 57 | 0.07298335467349552 | -54 | `5d7462ecdaf34eff8d0d457c6201bd69` |
| 47.0 | 8 | 57 | 0.07298335467349552 | 5 | `0b8bdb1635eb4415807ec010d829ed58` |
| 48.0 | 8 | 57 | 0.07298335467349552 | 0 | `10220a4b178c409ba0b3f11122f4912c` |
| 49.2 | 8 | 57 | 0.07298335467349552 | 0 | `940d3e33865045cf81fabee0d1fb9583` |
| 50.2 | 3 | 57 | 0.07298335467349552 | -5 | `6ccff937e66e4ed8addeb5fde4410275` |
| 51.2 | 9 | 57 | 0.07298335467349552 | 6 | `4e653f50e5d94628a1edd9e04fdf2fa6` |
| 52.2 | 15 | 57 | 0.07298335467349552 | 6 | `1c8c11df4cdf4c2292d34aea884460b8` |
| 53.2 | 16 | 57 | 0.07298335467349552 | 1 | `066f961b77db45dfbcf604e3f26e5dc1` |
| 54.2 | 2 | 57 | 0.07298335467349552 | -14 | `9b256692edd94fb4855eac46c98f79c8` |
| 55.2 | 8 | 57 | 0.07298335467349552 | 6 | `3fc969ecd30348eb84cbe96c79bbc0c9` |
| 56.2 | 9 | 57 | 0.07298335467349552 | 1 | `276be02d32304a438c5a53c3ed548f6b` |
| 57.2 | 9 | 57 | 0.07298335467349552 | 0 | `466a34769a794309b9035f6ad8702783` |
| 58.2 | 1 | 57 | 0.07298335467349552 | -8 | `7022c5e4b4ef4508889dd2a49ddb6934` |
| 59.2 | 8 | 57 | 0.07298335467349552 | 7 | `507a841eed41452ea045ce0f1476be3e` |
| 60.4 | 14 | 57 | 0.07298335467349552 | 6 | `41f125a57aba4cba9045627bf2a01d3a` |
| 61.4 | 20 | 57 | 0.07298335467349552 | 6 | `8d38b26c8c4e4716899710ba12512547` |
| 62.4 | 26 | 57 | 0.07298335467349552 | 6 | `1889bf349e994d549914cb0ba8258a62` |
| 63.4 | 26 | 57 | 0.07298335467349552 | 0 | `57fd7152f42e48cdbf182c2ded31a293` |
| 64.4 | 30 | 57 | 0.07298335467349552 | 4 | `e8d1ecc34160450a80b083fc155afd7e` |
| 65.4 | 30 | 57 | 0.07298335467349552 | 0 | `4841ca8564324142938112333405638e` |
| 66.4 | 5 | 57 | 0.07298335467349552 | -25 | `3a6b56a7777e4806bb5b515471e15916` |
| 67.4 | 8 | 57 | 0.07298335467349552 | 3 | `6af6b7e2685c421484080ffd4431314f` |
| 68.6 | 8 | 57 | 0.07298335467349552 | 0 | `95393659955146f98bc0dcb95a761532` |
| 69.6 | 8 | 57 | 0.07298335467349552 | 0 | `7b958774201d4d8c8a8dfa9bb0593fd0` |
| 70.6 | 5 | 57 | 0.07298335467349552 | -3 | `0e82bb99d3624ce1bc34f4c4573dd99b` |
| 71.6 | 11 | 57 | 0.07298335467349552 | 6 | `b1853309cd5b469c96b76400ef78fcd3` |
| 72.6 | 17 | 57 | 0.07298335467349552 | 6 | `9920fc5675c346ba8ce5f06f714831c6` |
| 73.6 | 23 | 57 | 0.07298335467349552 | 6 | `484a65bcebc74545a9aca23a6057aa65` |
| 74.6 | 29 | 57 | 0.07298335467349552 | 6 | `3397078147904bc8b86aa1790615c358` |
| 75.6 | 35 | 57 | 0.07298335467349552 | 6 | `56129dc8fa4e4d59bfcdaa10f7533f6b` |
| 76.6 | 41 | 57 | 0.07298335467349552 | 6 | `312872c4b6774264b33cf11f755b094c` |
| 77.8 | 49 | 57 | 0.07298335467349552 | 8 | `94cbea0188b7401e8d3995f17bf2c64c` |
| 78.8 | 55 | 57 | 0.07298335467349552 | 6 | `b622408261a841b08884c74f315a5e58` |
| 80.0 | 57 | 57 | 0.07298335467349552 | 2 | `6f633d76abf04677bfb18b54b5b7b49a` |
| 81.0 | 4 | 57 | 0.07298335467349552 | -53 | `9d2318b58c0045788a9bf6b6a7934295` |
| 82.2 | 11 | 57 | 0.07298335467349552 | 7 | `e441bcec6cdb4487a587ac8572702a1a` |
| 83.2 | 17 | 57 | 0.07298335467349552 | 6 | `de6eee3ece9841b9a8b31f54442ff042` |
| 84.2 | 23 | 57 | 0.07298335467349552 | 6 | `e54d5165a4a1462c8a47b73bc0b073f5` |
| 85.2 | 29 | 57 | 0.07298335467349552 | 6 | `e17972811dfb448394adc64942cc63e1` |
| 86.2 | 35 | 57 | 0.07298335467349552 | 6 | `f21fb56009dc47169dd6734eec07748d` |
| 87.2 | 41 | 57 | 0.07298335467349552 | 6 | `2fd6bb67e54f436f87f634bf53179c3f` |
| 88.2 | 47 | 57 | 0.07298335467349552 | 6 | `e55372dd997944baa6ec4239d897f2d1` |
| 89.2 | 47 | 57 | 0.07298335467349552 | 0 | `7a236d94441b473793b511e7f35056e0` |
| 90.2 | 5 | 57 | 0.07298335467349552 | -42 | `be4d28c4936046dab895e8613d463290` |
| 91.4 | 13 | 57 | 0.07298335467349552 | 8 | `e72bc2984f6b435e830a4da8df8371fd` |
| 92.4 | 19 | 57 | 0.07298335467349552 | 6 | `77ab99583ceb46adb7edf90ec333fe1d` |
| 93.4 | 19 | 57 | 0.07298335467349552 | 0 | `dca17c555fd74f92adeddefa598a6c21` |
| 94.4 | 1 | 57 | 0.07298335467349552 | -18 | `84b26d840ff949dbabedee7755726175` |
| 95.4 | 7 | 57 | 0.07298335467349552 | 6 | `daac4df9713a4ceb8e331daec67fcc94` |
| 96.4 | 13 | 57 | 0.07298335467349552 | 6 | `686209b2ecd04149a2994912832fb4da` |
| 97.4 | 19 | 57 | 0.07298335467349552 | 6 | `34f0b2a896b447fd91db64d3abb21edc` |
| 98.4 | 25 | 57 | 0.07298335467349552 | 6 | `34f859588e4042e589eac66b5e252f66` |
| 99.6 | 32 | 57 | 0.07298335467349552 | 7 | `1952d98989e04b93ad48bb3c036d5fe0` |
| 100.6 | 38 | 57 | 0.07298335467349552 | 6 | `763c2936831d459288494da241924225` |
| 101.6 | 44 | 57 | 0.07298335467349552 | 6 | `a5d0b443935845a88b9a8a5966161e4d` |
| 102.6 | 47 | 57 | 0.07298335467349552 | 3 | `c4f11229e2044ce3b2e9eceea065a001` |
| 103.6 | 2 | 57 | 0.07298335467349552 | -45 | `ddc6b8c036a04441a2e35dc6f00b6a64` |
| 104.6 | 8 | 57 | 0.07298335467349552 | 6 | `a6e46499ac7c40c6a0b06b16fbf742f4` |
| 105.6 | 14 | 57 | 0.07298335467349552 | 6 | `e403914f8d7b4808b100e8b13b93bd52` |
| 106.6 | 16 | 57 | 0.07298335467349552 | 2 | `26073624a36f4c3e8921944c2d9b5a4c` |
| 107.8 | 1 | 57 | 0.07298335467349552 | -15 | `7583b8bcd4e94419b3463851469871d6` |
| 108.8 | 7 | 57 | 0.07298335467349552 | 6 | `278592a65941475fac33607397204b33` |
| 109.8 | 13 | 57 | 0.07298335467349552 | 6 | `f15fab741f41423f881907f9b87c03c0` |
| 110.8 | 19 | 57 | 0.07298335467349552 | 6 | `d55d442bd007472f9b498b9285539b32` |
| 112.0 | 26 | 57 | 0.07298335467349552 | 7 | `7f95e746539f4cbd9a14dfe99fa5110f` |
| 113.0 | 32 | 57 | 0.07298335467349552 | 6 | `704bcc44c4074310a679a341d09ad74c` |
| 114.0 | 38 | 57 | 0.07298335467349552 | 6 | `8d6c2160c67d4364957fe015e471b3c2` |
| 115.0 | 43 | 57 | 0.07298335467349552 | 5 | `e5cec141cf6949a69caa30d8d66814e1` |
| 116.0 | 1 | 57 | 0.07298335467349552 | -42 | `6ad4ad8f667f4b2989669678bdf28819` |
| 117.0 | 7 | 57 | 0.07298335467349552 | 6 | `f70fcb05d6b04879bddffe701dd8ea7c` |
| 118.0 | 13 | 57 | 0.07298335467349552 | 6 | `0cb6463e2de2473eb127d7e2c5e71d0d` |
| 119.0 | 19 | 57 | 0.07298335467349552 | 6 | `c1d95921c87d49588ccd483a671fd719` |
| 120.2 | 26 | 57 | 0.07298335467349552 | 7 | `7f5f3882bac74b83b35bc488fdff200c` |
| 121.2 | 32 | 57 | 0.07298335467349552 | 6 | `2b2506a62cfe43f9a7c3873f6b834544` |
| 122.2 | 38 | 57 | 0.07298335467349552 | 6 | `744ac775fa474505afd9f75a6162a6ec` |
| 123.2 | 44 | 57 | 0.07298335467349552 | 6 | `849ea29e8f6f47dbbf7ee349f9b8b997` |
| 124.2 | 45 | 57 | 0.07298335467349552 | 1 | `0b0b4689adfa47e2b7c8b3975bfa9553` |
| 125.2 | 2 | 57 | 0.07298335467349552 | -43 | `4cc6dbaf3f934f9daf09fa671379a772` |
| 126.2 | 8 | 57 | 0.07298335467349552 | 6 | `ce3fb6479bbf48b59285f262f1d7e637` |
| 127.2 | 14 | 57 | 0.07298335467349552 | 6 | `ed499505993d4e4da1e829f696238f83` |
| 128.2 | 21 | 57 | 0.07298335467349552 | 7 | `cce05d337db649d49de0e5189c31d022` |
| 130.0 | 31 | 57 | 0.07298335467349552 | 10 | `a4096adbb3bb48de9751ff4400b27374` |
| 131.0 | 37 | 57 | 0.07298335467349552 | 6 | `81f5ffa215b44c8aa0154c93e25f0f9e` |
| 132.2 | 44 | 57 | 0.07298335467349552 | 7 | `1aeab37a5c6e4cb4a7a7774c642cdce5` |
| 133.2 | 46 | 57 | 0.07298335467349552 | 2 | `e5501b6036f44666ba6b40731ade57b6` |
| 134.2 | 3 | 57 | 0.07298335467349552 | -43 | `4f8102a49ca94fcbbd566caa27a06dd3` |
| 135.2 | 9 | 57 | 0.07298335467349552 | 6 | `8b8d2f68d6d149a8bfc4d09c21444335` |
| 136.2 | 9 | 57 | 0.07298335467349552 | 0 | `945c6098b03d4d81b9bd948babe4789a` |
| 137.2 | 9 | 57 | 0.07298335467349552 | 0 | `fb0ba214c8ea47f98d1e8506137a6df8` |
| 138.6 | 3 | 57 | 0.07298335467349552 | -6 | `e338f2152b334694a8f88b94448af24e` |
| 139.8 | 10 | 57 | 0.07298335467349552 | 7 | `8b0ddbde1424425b974a8038ed062d45` |
| 141.0 | 17 | 57 | 0.07298335467349552 | 7 | `e3f84a08e0ab46b9ae5208332e56be82` |
| 142.0 | 23 | 57 | 0.07298335467349552 | 6 | `e32517348a4f4f0ab922ca47217baf14` |
| 143.0 | 29 | 57 | 0.07298335467349552 | 6 | `b112d0c4f9f54a94a465fe27d9b014d9` |
| 144.0 | 33 | 57 | 0.07298335467349552 | 4 | `674f9ff585654897812538de9716220b` |
| 145.0 | 33 | 57 | 0.07298335467349552 | 0 | `584ff072ad824deb9303d57c3c28181a` |
| 146.0 | 33 | 57 | 0.07298335467349552 | 0 | `9e9554423b744f2a8a5a56f9d61f6b1e` |
| 147.0 | 5 | 57 | 0.07298335467349552 | -28 | `9ca5a7e1d64a4c39a4a7985c02904106` |
| 148.2 | 13 | 57 | 0.07298335467349552 | 8 | `a140be83bfec450aae9521ee8166035b` |
| 149.2 | 19 | 57 | 0.07298335467349552 | 6 | `ebd58f9d1d7d47c394ee1417bb3e0190` |
| 150.2 | 25 | 57 | 0.07298335467349552 | 6 | `d0f616b806e8415ebcc622a9afad5b88` |
| 151.4 | 32 | 57 | 0.07298335467349552 | 7 | `47fb3e9105954ff28103565952837ad6` |
| 152.4 | 38 | 57 | 0.07298335467349552 | 6 | `bf77735dbeca49c094aae2f15d0aea7a` |
| 153.4 | 44 | 57 | 0.07298335467349552 | 6 | `8c8f8e39e28b45a79ee83355bebdf942` |
| 154.4 | 47 | 57 | 0.07298335467349552 | 3 | `c174f0f9fba844549b72bed43bd90a7b` |
| 155.4 | 2 | 57 | 0.07298335467349552 | -45 | `bfa8be130c91446ba1cb17c91d6d73c2` |
| 156.4 | 8 | 57 | 0.07298335467349552 | 6 | `a230efd0783245bd9fc82a2170d95f7a` |
| 157.4 | 9 | 57 | 0.07298335467349552 | 1 | `6f1d854a8d1c4124890926a73a0c9991` |
| 158.8 | 9 | 57 | 0.07298335467349552 | 0 | `d4b0533bb7d540dea53bd4fecb4fa4c3` |
| 159.8 | 4 | 57 | 0.07298335467349552 | -5 | `d2aa50502ade44df87d6f36b709ac0d7` |
| 160.8 | 10 | 57 | 0.07298335467349552 | 6 | `172d330b54da4e28a683214f024119d2` |
| 161.8 | 16 | 57 | 0.07298335467349552 | 6 | `18a40cbbc23e4de18bd1d18d9c763794` |
| 162.8 | 21 | 57 | 0.07298335467349552 | 5 | `2bdff0c6088f4fbc8f0af65c9b3a76d9` |
| 163.8 | 21 | 57 | 0.07298335467349552 | 0 | `bf904ac6bc5b4870abebc8df39bd9f64` |
| 164.8 | 2 | 57 | 0.07298335467349552 | -19 | `d1264ad89052427b8c3f2d20237ad0a3` |
| 165.8 | 8 | 57 | 0.07298335467349552 | 6 | `b973150fee3341fe9d30c810cc4a0b92` |
| 166.8 | 9 | 57 | 0.07298335467349552 | 1 | `2b867c727e88453fabddb188fe48dd60` |
| 167.8 | 9 | 57 | 0.07298335467349552 | 0 | `5e389bcb66e64283ad4a53f58be7b405` |
| 169.0 | 1 | 57 | 0.07298335467349552 | -8 | `64118f08cc8e443cab0aa346cd4e7838` |
| 170.0 | 7 | 57 | 0.07298335467349552 | 6 | `a07986d1721442738e842c914957336a` |
| 171.0 | 13 | 57 | 0.07298335467349552 | 6 | `c1d55ba856cb4a909da241df0939b2f5` |
| 172.0 | 19 | 57 | 0.07298335467349552 | 6 | `9a8b2a215a074b5dba11b64139f85b8a` |
| 173.0 | 25 | 57 | 0.07298335467349552 | 6 | `6908753e55ea46388fd7276b2a23f50f` |
| 174.0 | 31 | 57 | 0.07298335467349552 | 6 | `88db2a8bca1349c48ff3fcfea60f310e` |
| 175.0 | 37 | 57 | 0.07298335467349552 | 6 | `20ebc64b8cca419e98b2de27a05766ac` |
| 176.0 | 43 | 57 | 0.07298335467349552 | 6 | `c96c4fb3b4f04046b87786a71095f7fa` |
| 177.0 | 45 | 57 | 0.07298335467349552 | 2 | `2feef1793ae64a9aa91fbc3d601d4796` |
| 178.2 | 1 | 57 | 0.07298335467349552 | -44 | `f70f47d523314ab09d6b8543c0c971f4` |
| 179.2 | 7 | 57 | 0.07298335467349552 | 6 | `21e9827dc2334f65a9fd8690e0314557` |
| 180.2 | 13 | 57 | 0.07298335467349552 | 6 | `dc0e93365d9d46db8f93556f2b219b8b` |
| 181.2 | 19 | 57 | 0.07298335467349552 | 6 | `c622639ba40a4910b6c478d3f1c7312b` |
| 182.4 | 26 | 57 | 0.07298335467349552 | 7 | `78b7c06af1f64e24af72e2f543d632fa` |
| 183.4 | 32 | 57 | 0.07298335467349552 | 6 | `e39a1ebc020241d3bd01d7802ed728ae` |
| 184.4 | 36 | 57 | 0.07298335467349552 | 4 | `faa2e659d79e4851a2c0af27d5b8e81b` |
| 185.4 | 36 | 57 | 0.07298335467349552 | 0 | `07679aa60bed49a4a0d6909e7df75df8` |
| 186.4 | 1 | 57 | 0.07298335467349552 | -35 | `f9060f4720ef44ecbdb7915acb3c3e3d` |
| 187.4 | 7 | 57 | 0.07298335467349552 | 6 | `43b6a0c955594a959af7c721280283a0` |
| 188.4 | 13 | 57 | 0.07298335467349552 | 6 | `4d3ebff31b684af39d58ac4082aafa14` |
| 189.4 | 19 | 57 | 0.07298335467349552 | 6 | `d42b0c3cc80641e49cee9204f10da195` |
| 190.6 | 26 | 57 | 0.07298335467349552 | 7 | `bb18fb44f55c4d64ba852ac59b6fac72` |
| 191.6 | 32 | 57 | 0.07298335467349552 | 6 | `3e6c87e12e2e40199299b8c0bb070c90` |
| 192.6 | 38 | 57 | 0.07298335467349552 | 6 | `d59a3033fa59484e9452b637613b76c1` |
| 193.6 | 44 | 57 | 0.07298335467349552 | 6 | `a6206f29cf6b4acebcd9b31c22e77f9d` |
| 194.6 | 45 | 57 | 0.07298335467349552 | 1 | `2986848dda1c490ba5f0fdc03f22c605` |
| 195.6 | 5 | 57 | 0.07298335467349552 | -40 | `1f27cee8e0f741b1843fb7ab92a9adb5` |
| 196.6 | 11 | 57 | 0.07298335467349552 | 6 | `1375ad85f4e84490bd44fd597c15ba82` |
| 197.6 | 17 | 57 | 0.07298335467349552 | 6 | `193845e0dce94088b635b623486c43c5` |
| 198.6 | 25 | 57 | 0.07298335467349552 | 8 | `5c2f981a301d4dc1b70675333792ddcf` |
| 199.8 | 31 | 57 | 0.07298335467349552 | 6 | `aad9ad0b719f4f5586c6ac8c89b7bf77` |
| 200.8 | 33 | 57 | 0.07298335467349552 | 2 | `29f19fb8b14d41428604c36fa10cf563` |
| 201.8 | 2 | 57 | 0.07298335467349552 | -31 | `df0267ee5b8d4990b9b8ac7e0401706a` |
| 202.8 | 8 | 57 | 0.07298335467349552 | 6 | `181d60c4ed3c41098371675d2fbfbc03` |
| 203.8 | 14 | 57 | 0.07298335467349552 | 6 | `2a5a3d50d6a6486e8afabc74dd55d83a` |
| 204.8 | 20 | 57 | 0.07298335467349552 | 6 | `e252c5a3777c45e89aee522e248a6954` |
| 205.8 | 26 | 57 | 0.07298335467349552 | 6 | `cc4e49c37358444ea30d12153c9e5b6d` |
| 206.8 | 32 | 57 | 0.07298335467349552 | 6 | `09f0059b453e4324a3d7dbaafa047616` |
| 207.8 | 38 | 57 | 0.07298335467349552 | 6 | `6e8ed0c15baf45f8a886fe9b95d3e736` |
| 209.2 | 46 | 57 | 0.07298335467349552 | 8 | `c00d5caed43a426c9cb3baf7e294b46b` |
| 210.4 | 47 | 57 | 0.07298335467349552 | 1 | `34400a02fa7e4118bd1e97b06d11d657` |
| 211.4 | 3 | 57 | 0.07298335467349552 | -44 | `594fd633683541daa615ccd0ef35ed8a` |
| 212.4 | 9 | 57 | 0.07298335467349552 | 6 | `cd5a65def14d45ae8fa5ce48d557dabf` |
| 213.4 | 13 | 57 | 0.07298335467349552 | 4 | `b72d505567c24d1eb17a3d73ae40b8a8` |
| 214.4 | 13 | 57 | 0.07298335467349552 | 0 | `7fd0c6a9d5e645719633018b31e2fa1d` |
| 215.4 | 13 | 57 | 0.07298335467349552 | 0 | `0679765f92df403a93affd5f067971b3` |
| 216.4 | 3 | 57 | 0.07298335467349552 | -10 | `2edde987d4344844b8813846cd90ed56` |
| 217.4 | 9 | 57 | 0.07298335467349552 | 6 | `3cc8a7884fac4e33aad33feb966c89ef` |
| 218.4 | 9 | 57 | 0.07298335467349552 | 0 | `6b07e75fe08b4dcaa380b716a5c0f783` |
| 219.6 | 9 | 57 | 0.07298335467349552 | 0 | `143b3e457ce24abb88ffe4d91d603c2c` |
| 220.6 | 2 | 57 | 0.07298335467349552 | -7 | `f2422dd714d3413d87c0d0e183ba14d9` |
| 221.6 | 8 | 57 | 0.07298335467349552 | 6 | `d101d04dbe0144f3bd2204171cb14b18` |
| 222.6 | 14 | 57 | 0.07298335467349552 | 6 | `28835daa62fc4c0783ea4f2e5424722a` |
| 223.6 | 20 | 57 | 0.07298335467349552 | 6 | `2c17d7ee4ba54c6183fdbd6e08392e66` |
| 224.6 | 26 | 57 | 0.07298335467349552 | 6 | `193fe485afe64f6082e0460403067a84` |
| 225.6 | 32 | 57 | 0.07298335467349552 | 6 | `43b8d707750a4d1da6cbba3b3a1667aa` |
| 226.6 | 38 | 57 | 0.07298335467349552 | 6 | `7cb0c22c69594c0ebd83040cf961a1ee` |
| 227.6 | 44 | 57 | 0.07298335467349552 | 6 | `56af598978ba4e0e8aba814dd0a204c9` |
| 228.6 | 47 | 57 | 0.07298335467349552 | 3 | `cabcccfbdfc84dd0a46600afa22fd05e` |
| 229.6 | 2 | 57 | 0.07298335467349552 | -45 | `954977d6a605458b9719f7ba17404759` |
| 230.8 | 9 | 57 | 0.07298335467349552 | 7 | `edde1b2c92a14f209d9a5548b33ebe7d` |
| 232.0 | 16 | 57 | 0.07298335467349552 | 7 | `37b71e2a0c5041cdba08c1cf5fa172f5` |
| 233.0 | 22 | 57 | 0.07298335467349552 | 6 | `c4726aa028c249a5b0af9b9af56e5088` |
| 234.0 | 28 | 57 | 0.07298335467349552 | 6 | `422351a12c1c426180ee03c145966914` |
| 235.0 | 34 | 57 | 0.07298335467349552 | 6 | `4bae4439bf964163b3a7f7a499349020` |
| 236.0 | 40 | 57 | 0.07298335467349552 | 6 | `07014f23bc1e4a7fbb8aa36e29f2d50b` |
| 237.0 | 45 | 57 | 0.07298335467349552 | 5 | `3eaa19f79c434a83b3975adf9577fe8f` |
| 238.0 | 45 | 57 | 0.07298335467349552 | 0 | `0f39640e95574230967ef52c3e2df771` |
| 239.0 | 3 | 57 | 0.07298335467349552 | -42 | `a8fbaaf19595493a85fe0543cd59d727` |
| 240.0 | 9 | 57 | 0.07298335467349552 | 6 | `70ab1c660f6442bca45a061725a3c3f3` |
| 241.2 | 16 | 57 | 0.07298335467349552 | 7 | `7e87eebab2ca467eb487a089c3e55082` |
| 242.2 | 22 | 57 | 0.07298335467349552 | 6 | `6ce04466226c4bb39142d313eb047124` |
| 243.2 | 27 | 57 | 0.07298335467349552 | 5 | `ae00dd5d61ec4f318f971d5840c77eb2` |
| 244.2 | 27 | 57 | 0.07298335467349552 | 0 | `03fa5edec6c24a79adcf58df5fa1bf6e` |
| 245.2 | 27 | 57 | 0.07298335467349552 | 0 | `94312952eb3e4038bf8573d4866eb1a7` |
| 246.2 | 5 | 57 | 0.07298335467349552 | -22 | `d34975486c2944f3870c9153c5eb129b` |
| 247.2 | 11 | 57 | 0.07298335467349552 | 6 | `8f299159f93d4a65995e33a534b14545` |
| 248.2 | 17 | 57 | 0.07298335467349552 | 6 | `d81c6ae956ff407dac99a593c3082a56` |
| 249.4 | 26 | 57 | 0.07298335467349552 | 9 | `3ed7f3f983f64b3489641bd6b08eb775` |
| 250.6 | 32 | 57 | 0.07298335467349552 | 6 | `348c5e8202f842eead7dc76e5a2bb632` |
| 251.6 | 38 | 57 | 0.07298335467349552 | 6 | `38b42397c1684884b28089ca8a1ee8fd` |
| 252.8 | 45 | 57 | 0.07298335467349552 | 7 | `f966e5b82c0e4fdc8fb9be98d2f6d021` |
| 253.8 | 45 | 57 | 0.07298335467349552 | 0 | `84569c77621149abbab95338239b9d39` |
| 254.8 | 2 | 57 | 0.07298335467349552 | -43 | `8f12af524dc14d7dbe4d53c1ba8db6cc` |
| 255.8 | 8 | 57 | 0.07298335467349552 | 6 | `19cd60a3534d42cfb6a160ff2f349696` |
| 256.8 | 14 | 57 | 0.07298335467349552 | 6 | `7592d99fd96e4bf79af4552431cbeb03` |
| 257.8 | 20 | 57 | 0.07298335467349552 | 6 | `0c2cbaaa9ecc4397bf6f5338dd85e06d` |
| 258.8 | 26 | 57 | 0.07298335467349552 | 6 | `43d83bc277014a9984559db07c4e5f99` |
| 259.8 | 32 | 57 | 0.07298335467349552 | 6 | `f7e6d65f5a764bc28cc57225cc8b94f0` |
| 261.0 | 39 | 57 | 0.07298335467349552 | 7 | `1a8e7ccfdc2b417e80cb3d4147d02974` |
| 262.0 | 45 | 57 | 0.07298335467349552 | 6 | `85a3eb09f3544664b39feff1b30f805d` |
| 263.0 | 47 | 57 | 0.07298335467349552 | 2 | `6fb001e150ba4a6e8e20e174a2341fbb` |
| 264.0 | 3 | 57 | 0.07298335467349552 | -44 | `065daf77f8704313bfc242aef1575d71` |
| 265.0 | 9 | 57 | 0.07298335467349552 | 6 | `4f48e7f069c6449eb65cd60dda90fd8f` |
| 266.0 | 9 | 57 | 0.07298335467349552 | 0 | `39977bc1cce2436d98a3c78a64688440` |
| 267.0 | 9 | 57 | 0.07298335467349552 | 0 | `c326576756cc4a55a5e4163db32d27fc` |
| 268.0 | 2 | 57 | 0.07298335467349552 | -7 | `1a1ba4d92dc7470f95ddd49a7735a7cd` |
| 269.0 | 8 | 57 | 0.07298335467349552 | 6 | `467f7ae3881f46c48428467e722b937f` |
| 270.0 | 15 | 57 | 0.07298335467349552 | 7 | `9c4c7875a18543fd9e39cbec2d79def5` |
| 271.4 | 22 | 57 | 0.07298335467349552 | 7 | `eb6a4230228448aebc10c5c28740c45a` |
| 272.4 | 28 | 57 | 0.07298335467349552 | 6 | `8144b491a5c44298b8006bfef21c6643` |
| 273.4 | 34 | 57 | 0.07298335467349552 | 6 | `c90e0982523749c880a5f57dfb04e9fb` |
| 274.6 | 41 | 57 | 0.07298335467349552 | 7 | `4cae0928d8804a2cb2b8825fb1eec405` |
| 275.6 | 45 | 57 | 0.07298335467349552 | 4 | `ef7ed74404e249b998658f0d9a25b778` |
| 276.6 | 45 | 57 | 0.07298335467349552 | 0 | `cd294f1c5a774a7a98fbee54beab379e` |
| 277.6 | 5 | 57 | 0.07298335467349552 | -40 | `a597ae6608f14e459b0b6250c6c8cec5` |
| 278.6 | 9 | 57 | 0.07298335467349552 | 4 | `bc797a2cb3e841058981eb9b365fc309` |
| 279.6 | 9 | 57 | 0.07298335467349552 | 0 | `49c839625a35445eae6e0aa512bf5a7b` |
| 280.6 | 9 | 57 | 0.07298335467349552 | 0 | `e04968198c9e433f8e45de7f3f21f1bb` |
| 281.8 | 4 | 57 | 0.07298335467349552 | -5 | `8e5c806d7dd24b0eb80ccf651ce8ac86` |
| 282.8 | 10 | 57 | 0.07298335467349552 | 6 | `b4bf45b09c954dfd91a48f3234e0a56b` |
| 283.8 | 16 | 57 | 0.07298335467349552 | 6 | `be68d1c41a74417eafd0e125c11e71a1` |
| 284.8 | 22 | 57 | 0.07298335467349552 | 6 | `399c65adc4994afdad59179c3efdd2bb` |
| 285.8 | 28 | 57 | 0.07298335467349552 | 6 | `fb1b007e5dc14b99bb4c315a8c87d1bd` |
| 286.8 | 34 | 57 | 0.07298335467349552 | 6 | `db1d288696c94f728bc4cda6be3dcb61` |
| 287.8 | 40 | 57 | 0.07298335467349552 | 6 | `1530bcfc6ea245d08bd8873bb5c436f9` |
| 288.8 | 43 | 57 | 0.07298335467349552 | 3 | `2b7e9c557ae5495fb46503562295ac66` |
| 289.8 | 43 | 57 | 0.07298335467349552 | 0 | `5f044dd247d04d35b5c9ff6a85fec616` |
| 290.8 | 5 | 57 | 0.07298335467349552 | -38 | `dafee950e58f466889c00a396f57a16b` |
| 292.0 | 13 | 57 | 0.07298335467349552 | 8 | `63a8fda1a05146d18acabb581630027b` |
| 293.0 | 19 | 57 | 0.07298335467349552 | 6 | `5da21cd135894e3bbf02779f476f5610` |
| 294.0 | 25 | 57 | 0.07298335467349552 | 6 | `894056312d85422bbb06367fad229c20` |
| 295.0 | 27 | 57 | 0.07298335467349552 | 2 | `c376330a104445df931218e380a2c09d` |
| 296.0 | 27 | 57 | 0.07298335467349552 | 0 | `35cb893d545544e1becb9f5fe1523fd7` |
| 297.0 | 3 | 57 | 0.07298335467349552 | -24 | `545ea20a55d14637afbce62454f36618` |
| 298.0 | 9 | 57 | 0.07298335467349552 | 6 | `4d55fbba326247d397053e540cc738a9` |
| 299.0 | 9 | 57 | 0.07298335467349552 | 0 | `efedc1d1c0cd41bbb45f6c1bf69f3d2b` |
| 300.0 | 9 | 57 | 0.07298335467349552 | 0 | `a87f570eac534dd3a4b46dbde63cc4cb` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=875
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 441 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 199 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 402 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 606 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=441.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=199.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=402.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=606.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: d030250523ec4dc5bbd39afae522df69
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 1.2s; refs: 0a0adb69064c4727a64cc0f56a9760ac, 6b822582ccc142ebab762b692833d424, 5c22fe0c7c1746a0b65495adc4a308dd
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b648b41b2e1749f9b79d5425c35d396b
- **2.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: eafbab6510c14d43bd34bec1d6d405ad
- **2.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2598d068388646329d5728d48a1ea051
- **3.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70c3058c195046c2b5ae7d6e91c749a8
- **3.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:68; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 559}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71c9377723444464a94e4c50d074cdab
- **3.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95f789bf98bd41d4a251a98b1ffbcc60
- **4.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: c75bc016772c49e6afe136f5d1c4d97a
- **4.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 582}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b377667e5bd42588df56577ba1607d0
- **5.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58f4089864d64a94aaa8df93d42e8227
- **5.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: df791864946f48839cd18cb2d120348f
- **5.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71f42d884a374dd9afdd8dbe5e630bc2
- **6.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 573}, {"buttons": [], "duration_ms":; visual=unclear; refs: e15ac93d3c144e268e69ca59965c55f9
- **6.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 573}, {"buttons": [], "duration_ms":; visual=unclear; refs: e684f91e4f574694a5f0e02206d17392
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6455db9c05b44545b022482ef66d42a0
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: c35b65a4a03c4b6598f0bba8a918c8ea
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6c4097fa3ea429e83ef37dbd24aedbc
- **8.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [814, 546], "release_at_end": false, "star; refs: cc7d63da025c4e809497a981e11a6972
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 814, "y": 546}, {"buttons": ["left"], "d; visual=unclear; refs: c66e808e442144509919eb14af583195
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: aad98bb756d348c5b5c89018908828bb
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d1adf6bf1c2411980677d0734619209
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 856, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: 390bf2d7cbf0475687f699cfc74d530a
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 920, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b666922680643bdb173f9a4be9fb0e9
- **10.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 999d4d1fc77a4c7c9ee24c6e79c7a94f
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6a5322739464971ae2671e2057d4a12
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: 14a734493c334220933b652bca1a3541
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28877dacd67049c08943566ec742a9f0
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 609}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3a64e5f8ee84b388a161e48216d08a7
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: b710390a3b194fec993040ee0d2514ad
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8a73e11178c46778ce67a288fd5f99c
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4071f0476d384ffba8e5140e3eab7276
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5b8de361c464846807171df5da3b99b
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 46311f2950744166a3f2da52cc982999
- **14.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [788, 536], "release_at_end": false, "star; refs: 01a7fa9915ad423297cc1accf274a9d0
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 788, "y": 540}, {"buttons": ["left"], "d; visual=unclear; refs: 8435d4a9d3494f6e87934defa734df02
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d0a4b3ddcaa4f26adf81b6527533cf3
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d907b3d32b14db8ab17fe54967758ca
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 184588e15d764d96a26eb192104bd59b
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88a0e763d6ff4de28c06a3c5497c3584
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 620}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76bbf3bec34d48daa41c6855d1209853
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 648}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39302f3b6214419487a4d977f1c15f76
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 640}, {"buttons": [], "duration_ms":; visual=unclear; refs: a02a3eeb684f4e3da2df490db27b60ee
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: 652e09046fe34094bfb0045cc163b754
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 593}, {"buttons": [], "duration_ms":; visual=unclear; refs: 248346fd01e84d4c8e0c95d630b5b153
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: f94a74e7b5504c96a20720a4fbc25a26
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 629}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1bff064c76c4c85ae98005732dedd08
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 635}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f7761d9f82444aeac6a5cc62b71f5c9
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 689, "y": 635}, {"buttons": ["left"], "d; visual=unclear; refs: 6b632793411f48aebbac61c8c119d9ba
- **21.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [689, 635], "release_at_end": false, "star; refs: b7ae80b541e74b838fdc6989535503fb
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: f49eb35ce3ef45a4a0dfe3a2b740c027
- **21.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 22.6s; refs: c9b5a7288e89471e9cf50073a458784a, d396d4a2b6924000b4cbeb0e37af375d, 2c564b06aba2435bb67ec4f1019f892b
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 690, "y": 631}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 24.2s; refs: 43e39e72ce6441d5b7beefd10e4d14fb, fa4c7f07008d4cdba1abf33097de68b7
- **24.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [690, 631], "release_at_end": false, "start_f; refs: 5013bee5844f4a97b129076d7e416d5d
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 690, "y": 631}, {"buttons": [], "duration_m; visual=unclear; refs: f509cc1fe52e47f6a57f3e4b691c6b7b
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: b95d46ca1fb74844ae6f70a0ed50458c
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 690, "y": 631}, {"buttons": [], "duration_m; visual=unclear; refs: 98c0ebafcd4e459b87232810d7601e55
- **26.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9cf0cbb75aa245f993fe4c6f6e8a10bb
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 694, "y": 617}, {"buttons": [], "duration_m; visual=unclear; refs: efb9020d1a504b77ac1b78ecd4beced4
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76fa9a5973cb4cbc8b1ced66dd3029a3
- **26.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2be86b54655540d5aa47fc7e3cf3db0c
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 690, "y": 617}, {"buttons": [], "duration_m; visual=unclear; refs: ddeb00c49275425c9011f8de39c52a8e
- **27.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3dec43a7a314230ae3dc6556efcc19b
- **27.00s | G2** Lifecycle uncertain->active; obs=gga-1:asteroid_capitalist:540; state="active"; refs: 8cba55dc6cc24fe3920a938854345864
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 27.2s; refs: f4b54b72f76f4aa892bfee34502d9440, a5c00425461a43c3818efad39565da8f
- **27.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d4c0e8ee83ca4e948cf65685c77e22a2
- **27.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 247da0b2d54742438ad812a8e1edac5f
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7d9fad4470494b40b42cb9f05fbc82c0
- **27.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 552}; refs: a59b73f76ec846739657b9fb715febde
- **27.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 670b28fa93b0483fbbeeffd61a353fb0
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9c461263dd1439c935ba929e36831a9
- **27.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c055cee1ad34baeb2cd8d3850258151
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9454342853e94a3d8de6613bd3be1cf5
- **28.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 458cceb6977b4a7681755eb661f7d0ab
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 258a43051c8147f58063c0a0f0bb630f
- **28.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 608eb05516c04f93ab17c5d9c4bfa7db
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6e859b6ddd614f1bb880a61f41c7e1da
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77045637ea5a4ac88bf8de67dff23d45
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2b23cb1e1d0484da8c70aa873edd1dd
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75854def528645bf80be3e44b2affa10
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:572; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 28.8s; refs: ffe74206a6bb442485af293fef12d23e, d7ec3462e32a4f7aaa5dde2309fc7b7e
- **28.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 53f8e1cc46cb4e91ba0859aadd6d2f50
- **28.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8da98bd8a6134c3dba8666e77a3a3058
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cf59d34c0cff4a4a889e16d116700bf7
- **29.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 584}; refs: 1a9b46bcf9b34f8dbc2fb91a8dfb6480
- **29.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d03ac97e080c4d3e9b4ddd13b288952b
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 523d48334d5946048684472cb2b15e8e
- **29.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e8fcefca4734ffeb35280c738b92972
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3b794c6994034e0a9aa1ef9c4fa6a2d8
- **29.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e55d08269f84bb08ecc50c5822602b9
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04ea7cf9f5f7408987dfbea67e053697
- **29.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2de36d6d30a547adb6791344d72db2e1
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:596; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ebbcac3f033a4a4ca0a684afbb94ed9e
- **30.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e8dbb095b9d4af4a388bb0e9ca9f999
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8ecf4177c1e4a658adf260511eb8e88
- **30.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3672bebae488479b9315dda118e77578
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:604; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 30.4s; refs: a882e9fe25b140118f085c3d0d491036, f442e79fac9b4c5bac9876e55b28a4ca
- **30.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 39361c5c351341d09d3ad387ff34a2b6
- **30.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fb7903309df940be87773557c0c0e103
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 3220bb02bcae43f2b19972f1c6b457d5
- **30.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 616}; refs: e80f1ade5abc4a28af9d958050d0170b
- **30.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0309ed929ce24b9ba55fabb9e4800004
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9117dee96164fd996a1d7940b673cf2
- **31.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f286f88392da4fd9b1a3497eba118d47
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: afb3a4d3165f47c7be7c76bbda825bc7
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e50c58e44fb4c4f8b28409c568839f0
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:624; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c20d521977b468e8384440fc9821ff2
- **31.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6394a3436bb4c5d9c5a26e0e994ec9d
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 5f14cd387b2c4d5d8741461eecf98765
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 091928d0fce74d7f8ed0bd5aaf3f9e31
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 741757d122bb4e0594be22c141cf8218
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89142123dcee41509339e52e8b5a3576
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:636; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: db732ac9a8c64a86ae27e159cf974f2b
- **32.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3d22a57ee278452aa70bd0ee20400008
- **32.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a84c2188033c4ac3b14b3d4ead6e8b97
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: cad9f4dbd2ba46f493a401b435eb1722
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 650d179a95b34334a181231c092141a7
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7efc6de618f4e24b7c0cfd1f84f06bd
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 668, "y": 611}, {"buttons": [], "duration_m; visual=unclear; refs: 8939f10b0e9042408ae9a65862011935
- **33.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [668, 611], "release_at_end": false, "start_f; refs: 0c5e7dac3b164d4d90f6b8a6caa35256
- **33.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 434cd2b0aae643b4a49b1112b2c8f055
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 668, "y": 611}, {"buttons": [], "duration_m; visual=unclear; refs: fcefbcc25d5242d98727dc0891f5a753
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3382d1f7fad14081af84ded19a96314b
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82d788587f9f44318897ef19d151e5c4
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 668, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10d528c0591d4cdca44b22a7c18dad4f
- **34.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [668, 611], "release_at_end": false, "start_f; refs: 5a456cc4c041411cb6ea6ab1e915b963
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 668, "y": 611}, {"buttons": [], "duration_m; visual=unclear; refs: ea66da1275df429db180005d52bd400b
- **35.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 95f106017fd14d6aac1e561b5ed7cc65
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 662, "y": 611}, {"buttons": [], "duration_m; visual=unclear; refs: 0ebeab7d8047430ea1f7658acb81470a
- **36.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c288e3d427f745859e1bff7974883dc3
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 36.6s; refs: 8a05f26ce5ef4bb490b8bad038f0c742, 5811588e3bf6495e82084485cec09d95
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7a49a6fb786e46ceb32ea1f3ea21c45f
- **37.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 744}; refs: 3ae89792ccb54374810542a26f70c588
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d50ccf22847e46f7964ca2cbc49878a7
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2ec68956ee342a0a8aa24fdc6105a0e
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2a851235f25641a397692b5a2b4f2501
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c5b8a6335014dfda8f581014ad23b01
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efa28079209a4523aade2ebba0e204ab
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77cdf819aa0e4c28a195606761a1bd3f
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 12c058de2cc24aa1a45c8c1e29327025
- **38.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dd2cdfcf11641d6afc45cbcbd322be2
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:760; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb16067919e84667b0e69841f3336bc9
- **38.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f33323c2d37148e1bdbbef0977d26d36
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:764; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 38.4s; refs: 4deab1d3c9c247619c28b3a52bb16ea1, 5dcaef6499ff4d01b57e02773b4936ae
- **38.40s | G4** Physical input dispatched: a; action={"action": "press_key", "duration": 0.05, "key": "a"}; refs: a097422dd51043f78a27dc4967120850
- **38.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1ea030d839644c59b1d215e480e813a9
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f023567798544ac6be386baeb02edc9b
- **38.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 776}; refs: 7d99ba1e49784eff8abb86f59e555fe0
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c5ba08993db413e84bb1cda8a9dd809
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e52eb745a4c04ec7a2dc7ad5b196ff08
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cff9798232c477585158fc1bc1458f4
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5cbde88e50be4a2eb122eebecdacc954
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 271196f56fa5402c9d522ea581f7ca23
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efc4ddc0f8c34a17a8618c66a5baf0a0
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 224ad7694131496896528cb1154646b6
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e9379ff4a4114fbb83203c28ed5d31b7
- **39.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 555d4a9873b44d3f88e2197ede881ea6
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0060d97d53a84d68a43271b831807088
- **39.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61b9fad35e0b480e921d4884fcba1fb1
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:796; action={"params": {"hold_ms": 50, "key": "d"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 40.0s; refs: d53dc226835b4ea9a0ddf21e94921f01, 04f6c20aaf1841f2a63665e8329be8ae
- **40.00s | G4** Physical input dispatched: d; action={"action": "press_key", "duration": 0.05, "key": "d"}; refs: 874efeebeebe498b8fcb8c1eb8b6a8f9
- **40.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cf5f54cc6d9f4e34b720b3a4c2b6f7d6
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 36b8c1a405f743848d57f000fab20bb8
- **40.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 808}; refs: c2dd723708bc4ccc8d54cc972e47dd41
- **40.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29e7bcb8eb114629b30187571b035947
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:808; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ae665f474a441b78a4fca03b9b0697c
- **40.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cf2e7135e8a47f0ac84f4804964b5f6
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 478370ae33d347bca2d378c9e36a6db5
- **40.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 286a684f8a8d4c77b52a8b28112128c6
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d5e9afb0e0114f02b56d0fb06a051432
- **41.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd4b1618fd484c2a907c1d6d474847a4
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5d8d04933f474b2cba7be1f780e74700
- **41.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75c5ed7682524b349f5df751fa826624
- **41.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:824; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3de3f6d849ee4888bda9f27395fe51d4
- **41.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76efd95838a04e62b548285e9cff163b
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:828; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 41.6s; refs: 0f27b25deb6b4c04872f6ca5fda7feaa, 91d85bf5e15e4f8ebe32909b54ec5ef3
- **41.60s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: ae3d6e66a34d49358c569bf0b79be23f
- **41.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2010baa840cf40749293f5072a26d0ee
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a98ce30f174d489daaa38998ef4f8805
- **42.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["s"], "start_frame": 840}; refs: eca574a4556e46d79d344b57012d7862
- **42.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c18934f3dfa84e51a57fc03e345b5495
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 42.4s; refs: 6b329868939d4655807dbd781285cd20, 77e43a775385404dbf8cd7b4828bc490
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c5d4ae67c72477ca0b604621501a8ba
- **43.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [662, 611], "release_at_end": false, "start_f; refs: 71cef1bc731e431b9fb9255e127e17b5
- **43.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d0808147c67c4b86a5200711363a1e12
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 665, "y": 603}, {"buttons": [], "duration_m; visual=unclear; refs: cf4832ab624043a785018ad953d42ab4
- **43.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4593bda51e044c689fe6476fbb39209
- **44.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0e176c464b0d4306a62c84f80e71c704
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 672, "y": 582}, {"buttons": [], "duration_m; visual=unclear; refs: 96049549136d46948502e9ac99895568
- **44.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: efbb1a84c4bb4cb79cda9dfdd3f9220e
- **44.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8174413fa97548e9838112961505e846
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 672, "y": 572}, {"buttons": [], "duration_m; visual=unclear; refs: 8e7a5b5080954bb08dd36842d33175f2
- **45.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e829167bfc3c4088b285636be9a3c25a
- **45.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 674e7f432af041a584fc1fb9888ca630
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 672, "y": 568}, {"buttons": [], "duration_m; visual=unclear; refs: 7fcc6204726445f497cc74fda1d308c8
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51ce85b6ad524e609f5dfd8e5d97a79c
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 673, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef1fc0ff2bee48be98ed91c0ba85dad1
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39ed21703d644eecbfb6b97f8548a48b
- **46.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: beab650b078a44d5a0468323f2ea302b
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 677, "y": 549}, {"buttons": [], "duration_m; visual=unclear; refs: 87c3d664a01147de8e6ce7061e468daf
- **47.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2f2997e3f6543df80795019a7b56cf7
- **47.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b0b102fdcea943ddb01eade51cf2b750
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 677, "y": 548}, {"buttons": [], "duration_m; visual=unclear; refs: 649bc78324b0469f8320e08ce6d9ee4a
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ac5e3e123084feaa08e746b9707520a
- **48.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 21df116c54954d0e93464e571d1514a1
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:964; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; refs: 5898c91861424c12a730c01568bd471f
- **48.40s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 76f600035fca4644bbaae4e55ee4af75
- **48.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c1e281767d13421eb0681429333c1742
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:968; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01527db1ece2486188c038046b212be4
- **48.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56dac40a6a27492884026d4facce204a
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 506b153972764e598e5bf3f855aff668
- **48.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 976}; refs: dedd7703b2894fa0b075c14d5bee920f
- **48.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7902c35207a74eeeae11f0c0a907b6ae
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:976; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f63853f1924941a9a86bee74090651ec
- **49.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24c7326ec3324a1bb8e93bd13a3f72b9
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 100e5382d2ad4beeacf85318119ef730
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b179ccfb91d4e7eae2e2afbd0c66804
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f10484a1aaf9488687b45d7968792a37
- **49.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef2678e9c1fd4dc2af9bc29950e4c003
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 7244c554a98d4dfe9799cb1d1f17e772
- **49.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7cb7855ab404443a13161ef2ada9970
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6a6b557595d24953a0b47a6960d47be7
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d6d92c5c27774906824e4d17650c4998
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ddc3abf8e20748fa9a618e800dc660f4
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abf8e562f6e84e0e9d63ceaac12f4b5e
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 531888c5c28b4420b0cfaaac1e715fdb
- **50.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 861d40936ef945429ac1a177c2b363ee
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 47a8cdf9ced04b4a898f3b102bc4e0f3
- **50.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e45264b82124234ad36f9b8067987b7
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b820a71735b4a789d414d87f59d2a70
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80a8af4e19a741ba93aed5d6382904d6
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 72ea5f38e8834d95a83ecb74828455be
- **50.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73632a0ed02949e09735e358d6716296
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1016; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e3c93d3fba74e4b9f28bec77e9cd2a2
- **51.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 593f7544b935444c8c76c8dc7d060ede
- **51.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1020; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 2 times through 51.2s; refs: cd3faaca3adb4fcb856a9e250c885762, a958e671c539493390351be4282585ed
- **51.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: c018de6768594b3d994d02d4d8d5bb90
- **51.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 65f0641bd64248b1b9696b7081ec8af5
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1028; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 3 times through 51.8s; refs: 48f6a4604851490da65ffbd0c6093cac, 977a666233b548fbb974a5c09f46932d, b65cd9ebb3424298922593fc06ea462c
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1040; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 2 times through 52.2s; refs: cc82ff4426d3424d86d119f466c95f6a, 53f7305398914354906ac67373acd646
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1048; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 2 times through 52.6s; refs: f84cae6c76e74b0dac0c32c37235d37c, 5bd42d190c804b3ba085cb131a4d5ded
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1056; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 2 times through 53.0s; refs: 2742adcfc58e42feb174d2a5ea1866f5, a2792ebfa5ca44e7b261d3dfef9eb0c8
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 815}, {"buttons": [], "duration_ms":; visual=unclear; refs: d0a2f3364d104ac98806efd182673b11
- **53.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [732, 650], "release_at_end": false, "start_f; refs: 428fcbff3121404c8f11fc0860a13589
- **53.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c38f959d6f8049e8b38fc8186a598996
- **54.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f2684bb576654c5f848aa574f105d47e
- **54.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 746, "y": 779}, {"buttons": [], "duration_m; visual=unclear; refs: 53eec62dbd5f491fb3c96bc3e1864376
- **54.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35aaf9cf4ca24a0a955ca1be7a356eaa
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 731, "y": 775}, {"buttons": [], "duration_m; visual=unclear; refs: 38c5b63d5c554fb9b9a1fae8c0aecd93
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 743, "y": 765}, {"buttons": [], "duration_m; visual=unclear; refs: e38db0ef30c4442d8c0a2818c89ed8c8
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 742, "y": 719}, {"buttons": [], "duration_m; visual=unclear; refs: 798080684be84370821478a155764ab7
- **55.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 723fd3fb767e4167b426e4dd218a332b
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 693, "y": 711}, {"buttons": [], "duration_m; visual=unclear; refs: 23fb50d0f2e945e39dd80064d4a86444
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0db1362197b4455ac857ecb66529c81
- **56.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49b7aff54031411ea0acb4fea0a4f1b7
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 679, "y": 715}, {"buttons": [], "durat; visual=unclear; refs: 89eb2224d6ac4ada8d52d5ca91460141
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fd49b9bc60641168b838550c00d93be
- **57.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3dd21f5d91b94d009874ca2c61b64f51
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 680, "y": 714}, {"buttons": [], "duration_m; visual=unclear; refs: 4853d7140ec84ef19643d1bb9ca0dc01
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7789c3f9fbac4a56a575d086a1433a6b
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 679, "y": 689}, {"buttons": [], "duration_m; visual=unclear; refs: 946d90018c5d44d89f234659744d1e17
- **58.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4f6e4c3e07d84e728ce328a8355f4ce5
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 665, "y": 670}, {"buttons": [], "duration_m; visual=unclear; refs: 0de59d6ff4644f07b9c78202944c24a2
- **58.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 778446ec66ba4a8f9ba5f39668e4c01a
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1164; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 500, "y2": 500}, "tool": "drag"}; visual=unclear; repeated 3 times through 58.6s; refs: f553b5d1ed3646b2890295c747b6a22a, 123805a8e27f4193bf5222649efb0835, 1f299fbd549b4957885c09df6135467d
- **58.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 500.0}; refs: d96fd9c086e04b68a954b6f522c7b0c1
- **58.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c268d88c67c4446c8ea23d656b1d070d
- **58.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1176; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 2 times through 59.0s; refs: 15b4bec314834c1eac3f6dcc68c1405f, 8aed2936ea4347898aaf45cde74d6ec0
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1184; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 2 times through 59.4s; refs: 6a46928e45154b868303bf560ad68a74, 94e97fb67c5448e28c9b5fbd1310c064
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1192; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 3 times through 60.0s; refs: 014998008c2e441181914b3c0b524c08, cd7b93d003514f7b9986578392bcc798, e6fffde1d544415db18c687282fd0ea8
- **60.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1204; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 2 times through 60.4s; refs: c9271ced873c46e2bfae4c4636462afe, db9330ec43ef4c879d01abc58a9a6b68
- **60.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1212; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 3 times through 61.0s; refs: 0aaa2c227872409fa277364fb538217c, d04ebcb073594ccdaa1ec8feb76db051, 32d4039f058e4a99a4c8e537781d37ed
- **60.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 023a4c99c56b444781012217f6cf43f7
- **61.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1224; action={"params": {"x": 400, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 61.4s; refs: 65013bfe291148b9b4f32de1824e114c, ae0a781418f54f3088ec985f8c83258b
- **61.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1232; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 3 times through 62.0s; refs: f22318d3c6884af8840231f2de154da2, ef8af0b01c6b41ae8657914fd6e78cbf, 5534fc828e5445e58521730a9dba3af0
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1244; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 2 times through 62.4s; refs: b701412b562f4e5cb1c7eb2d92bae7bc, 7d24e48039e3428f87c3a43fe9b57e38
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1252; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 3 times through 63.0s; refs: 90257d97d39741ff851eeba27c889070, 7bd48ffd708a4863a711e3e7d5756112, 7b73f39fb0064b6981617a594a84da4b
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 754}, {"buttons": [], "duration_m; visual=unclear; refs: 930acf0771e24870a9ff3ca458c51041
- **63.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 771], "release_at_end": false, "start_f; refs: 494d049f4e244f8b8d046ee265a626b4
- **63.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27d5874f867a47f78a4d880ed50f93cb
- **64.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 74029f8d38674cfeb7ba4a990d03d875
- **64.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 801, "y": 766}, {"buttons": [], "duration_m; visual=unclear; refs: ee25a2a1e72249ff97a497df5d4ffd35
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df3fc5b79ec4420cb888a0ce8910e7e1
- **64.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a4bd0c391cad4118b643d0d84c881f30
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 801, "y": 765}, {"buttons": [], "durat; visual=unclear; refs: 526247e81fd54de3b9cecdf3b3fa5c17
- **64.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51033c15b5064d0b990059cf54b1bd98
- **65.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 12b2513214ef4c6d9fad288b20b263d5
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 794, "y": 751}, {"buttons": [], "durat; visual=unclear; refs: 3b7e151ab9704ce3834e95764f36f9ac
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ae46dd3e501482fa8d65160616d2013
- **65.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 68581e18ae8e4274ae0256aa2f92065c
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 752, "y": 680}, {"buttons": [], "duration_m; visual=unclear; refs: 1c6cb4d087bc4c1a9927ef36fd8caae4
- **67.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14aa6604bca6476c88af97c9c7ebc22c
- **67.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49f9ceff6a6048069145e59f693dfa22
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 780, "y": 629}, {"buttons": [], "durat; visual=unclear; refs: aca788ce7d3547e8a1ba9368f9294b8d
- **67.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d334b6db98834f5a849281dec9fd045c
- **68.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e6be396bc8124fad895533fee4b882ea
- **68.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 797, "y": 628}, {"buttons": [], "durat; visual=unclear; refs: ad7e34d562554a049ffe92797868a695
- **68.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 910874110e534cdbb859940d4cc6f057
- **68.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 68.4s; refs: 5b0e8658700543d78e0456472eea8a7f, e0759b3c1fa54039b2ffa0e701b208fc
- **68.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1368}; refs: bdf17265c8f443e380bb0bd7ad971659
- **68.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: c70c75dc12934bed9c6284b8bf392512
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb303beb6b95482192ed10ab767e2622
- **68.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9551b6e58544bfab3c04ac2b66fa3d2
- **68.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34c85461014c4d5b8432d077389d738a
- **68.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1376; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9d24b05f4c5048e39064bdec576e4b8c
- **69.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5084a341cc9a4b659ef1cec684c30580
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b329b6cfa4e74687976907ba1600d402
- **69.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a53b35f02ac46968c4dc23f9563839c
- **69.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1384; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 20 times through 73.0s; refs: 87686ce409ce4c0fa9f8aec0f74d6a9a, 8ec1367998fa45288caf2079e36f9162, 3a8bd072e81940189dd9fb148edb7d70, +17 trace refs
- **69.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 4b1aa0a325b64b8789d4baeee7454e91
- **69.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8c85e15c5aab4beca2fe0b57eb0ff76d
- **73.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "release_at_end": false, "start_frame": 1472, "steps": [{"; refs: 9ff3a15b0c874ca9a9bc95c80be17f84
- **73.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5d8958374ec347dbbf6f2f8d96baa493
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 862, "y": 714}, {"buttons": [], "durat; visual=unclear; refs: 7e4b07ddd11a43d4b3c9be7404bec6e3
- **73.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8009e6d58a994a8381fc3c2be61f3072
- **74.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 75275c60f34f4e59ac4b2ac06425980a
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 851, "y": 697}, {"buttons": [], "durat; visual=unclear; refs: c7fa946859af4793a725062bdf8e6406
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a824bc7079d44f9a30db4e74d00c019
- **74.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 899a05426298444aa38256c9ef761301
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 815, "y": 654}, {"buttons": [], "duration_m; visual=unclear; refs: 939066598a484e548fe6f54c9f1a5e39
- **75.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bf5de6bbe1349ce930d4fc4e52d9f2a
- **75.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b327309e9bea4f9ea3f75b52f92a676b
- **75.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 834, "y": 630}, {"buttons": [], "duration_m; visual=unclear; refs: ddb8951902214456aa8e5174b21b34a3
- **75.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9810ba63a044ebfa9b95ae5cc90f731
- **76.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 31b2ee67d8814c7d89984055a4ad00aa
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 876, "y": 618}, {"buttons": [], "duration_m; visual=unclear; refs: c7c4e2d9a0f94e7484a479dc1260d8d8
- **76.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35af2dc98d0e470ca7a088640aee958b
- **76.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 437ec4984d00453ba2e435472a551664
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 855, "y": 597}, {"buttons": [], "durat; visual=unclear; refs: 955faf27f6b14f47b388150eb052f722
- **76.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: caf615cba7264ee5a8e00aaab75bf10b
- **77.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 009c818a49d14792b5a5f0e44af230a4
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 820, "y": 569}, {"buttons": [], "durat; visual=unclear; refs: 1b282b5be27148cfa4891d1b098880db
- **77.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78935cf50d63430ea5318475332d05e6
- **77.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2e3dcf6e4e3e4e0ba4963f9451bb6d46
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 860, "y": 583}, {"buttons": [], "duration_m; visual=unclear; refs: 3d785e4d753f4d469185999bf8a40018
- **78.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cdd70dd38e546cfada2216b99b1488a
- **78.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3aedc21576a44f98acbdaefcae762128
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 857, "y": 584}, {"buttons": ["left"], "dura; visual=unclear; refs: a510e5c5b66743c3818df83b4e073ca8
- **78.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f18aaddc908403e89421fbd6e96fcaa
- **78.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1572; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 25 times through 83.4s; refs: 1b4f40aaa7ad4262b4332d30aa504a09, 08d4e559e344402ba8a654042d91f747, 61951f29039041c596d88267ae3d27e4, +22 trace refs
- **78.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: 6ab7b3581bb34672a516f8889c00286d
- **78.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ec30bbb8d5e54c488dc275ed68862c70
- **84.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 1680, "steps": [{"butto; refs: e2e9c20dafe7486fa1eb2c22a18fa8fe
- **84.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bb90bc7d0c1a430c91d945f5b02f03eb
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 750, "y": 817}, {"buttons": [], "duration_m; visual=unclear; refs: 05ac3ec45b934f5c9de34228afb49912
- **84.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 423c4dc52b0247c9a5aa9183a7eb51d1
- **84.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ddfe802edb04421aa5c279027960d28
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 493, "y": 789}, {"buttons": ["left"], "d; visual=unclear; refs: 6412fc9e53f04c74aac02d64d32f4b5a
- **86.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [493, 789], "release_at_end": false, "star; refs: a800726814df4395bde935caa8349058
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 494, "y": 797}, {"buttons": [], "duration_m; visual=unclear; refs: 0d152b3e0a0b43269a88e38d0fea0b1f
- **86.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4129e597c3f14b1c88c9666b31c61147
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 494, "y": 809}, {"buttons": [], "durat; visual=unclear; refs: 1f1414a09d5849f9b1fb88a289e8bdd3
- **87.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42496b42a6ea4f03b37797f7a7d222ea
- **87.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: de364f60f29c43848310f77cd9790642
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 573, "y": 893}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2bc89e1b687148f99dfbf9921bb884cb
- **88.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9138f41a944543c28bd046c7791e7c8d
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 548, "y": 967}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f062f35bdff450c8ad0636b68b1bd28
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 488, "y": 932}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27f9912b592d4dc49b5c4c862268c620
- **89.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1780; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 3 times through 89.4s; refs: 88ba72ad88364744ab7bcc00b8730396, 746501e47cfd4f4493df49104c58dbb7, 54baf07c3dab4c2c87cf478e01c7d3d2
- **89.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: 8b3296dae9c44ca3a7c4c1cf6e71786d
- **89.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 44c892ac494b4c039699300bbf05765d
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d82f152c3704bfb83bd4940501ca18c
- **90.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 856597f1bfda4add9bad32f6e6be8cdd
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 832, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7e3c9abb5594db1b72c04bdbe78340e
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1c89a4747694585b9c4bdb56a78eb3f
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1820; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 867, "y": 550}, {"buttons": ["left"], "d; visual=unclear; refs: 06f06d60b84a49d584f7fcd53c5cc901
- **91.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [867, 550], "release_at_end": false, "star; refs: ac79834800744fe5abd58101678672f6
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 554}, {"buttons": [], "duration_ms":; visual=unclear; refs: 316c5a27a564471fac5cb6d3a965b679
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb101ef5f7fc4f7e886846eaebd87c45
- **92.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [839, 575], "release_at_end": false, "start_f; refs: 8976b6dfad08492d8d7380cb31e1e6f9
- **92.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1e58b653303a4dc8a13cc4ea2710e820
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 887, "y": 534}, {"buttons": [], "duration_m; visual=unclear; refs: f046f7e26b124d84a5c43111ae558d3b
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ebcfe0e30874cd8b26af308f4234cec
- **93.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e80fe1f95ff9494d81e782b6be9944e1
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 905, "y": 508}, {"buttons": [], "duration_m; visual=unclear; refs: 0823b3ca3629455d84719f77b43d018b
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3ff71282a0c471b850163a6bf7d694f
- **94.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3df84e58efbb47caba9716cc1d6fc256
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 909, "y": 522}, {"buttons": [], "duration_m; visual=unclear; refs: f1f21eb1b4b249f28a3577e5b2621742
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 951027b553d444cbbf923bc5d2556454
- **94.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6e9d6abd6614ee1840459cbd54d6b35
- **94.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1896; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 99.6s; refs: 1d61b1a078fa46c99139ece40d5f46e6, b659c927e55748adb8a61034b3d7cf15, f5e651e1cecd4c7b982634b2140257b6, +22 trace refs
- **95.00s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: a4d2feabdbdc4d0d927c928e78d0dad9
- **95.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6bbd1a6ccca54ba3a2eb49671425ace3
- **100.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2004, "steps": [{"bu; refs: b0cce4b3ff6e4698833139ea925c0b54
- **100.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e61c7465fbb842de84921fe6dde8e879
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 897, "y": 520}, {"buttons": [], "duration_m; visual=unclear; refs: ec58f290bfe349c5a6eef00cc9ed1ae3
- **101.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fc53b6cac804ae7963407a02bea1a6f
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 875, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31214b41ec5c44e5afb0736c8831bdc2
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 847, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: 75af7338ef9846149802507eb75c792f
- **102.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [707, 335], "release_at_end": false, "star; refs: 66d576fd33e94c018ee87434c22b372e
- **102.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a25bbafafa234f47944a73a11fc71b6c
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2048; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 843, "y": 469}, {"buttons": ["left"], "d; visual=unclear; refs: 2b4e088b2b10457490ef313bfb7f119d
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60a489e61d8a4f81b064b0a1668e1fe4
- **103.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: aea4d1e27d414e4ab1d5665e15119d73
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2060; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 836, "y": 472}, {"buttons": ["left"], "d; visual=unclear; refs: dc1d44c18ce8438e89e5b47b0540a0ca
- **103.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 344902c0f29b429ab1637d9def28f81c
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2072; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 842, "y": 482}, {"buttons": ["left"], "d; visual=unclear; refs: bb90f6add7104e8f9d7d5eaedd1470f9
- **104.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cab4bf49a98d4378ae4f41d86bc575fb
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 852, "y": 503}, {"buttons": ["left"], "dura; visual=unclear; refs: 33e71fe4c7714565a5db3cd2930fd078
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbfaeb167b86477a901c50c9e7c98710
- **104.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a2c2cfb1347a4928972dfd2c40bc2337
- **104.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 852, "y": 504}, {"buttons": [], "durat; visual=unclear; refs: 5dcddc1033ab4d5c94b54662fec09bb4
- **105.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b92130ee48240d8952eba8345c16e66
- **105.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2100; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 23 times through 109.4s; refs: 8cc36cf8a2984a50b6fc2febbc8d0290, 6655b0c2ffcf4c82b38a1c5b4ce1f34b, 2a331732e0aa4e20abe02c1033d6b4bd, +20 trace refs
- **105.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: caa3667194c54e51865d03396069d11a
- **105.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9e1150dcbc17478bae2e806673ed5343
- **110.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 2200, "steps": [{"butto; refs: 01364b30dc5b475e9338dbd92d62d2ce
- **110.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6dc45ab48fea4b3d8cf79085d867a57f
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 797, "y": 707}, {"buttons": [], "duration_m; visual=unclear; refs: 2fc86c8407714e6ebab9c1668fec16f8
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21c534d4e7ad47d7b52ba80c2f528e40
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2204; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 797, "y": 724}, {"buttons": ["left"],; visual=unclear; refs: 3e903d82de254e92abc42ea16e39030a
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2220; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 783, "y": 732}, {"buttons": ["left"], "d; visual=unclear; refs: 7b8dd92ab9764d8dacad58180866ad49
- **111.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 08be91dd5bbd4a6d981636853e43f731
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2232; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 776, "y": 726}, {"buttons": ["left"],; visual=unclear; refs: 5242f20aa402463ebe339ae28aa9ef45
- **111.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f1e4edd1d294e56a2e45271b78824b4
- **112.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 09d74c58597942ca9145c6d8fda5bb71
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2244; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 788, "y": 740}, {"buttons": ["left"],; visual=unclear; refs: 86c0faf27f4a41d8ac649b147983b319
- **112.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92254c44a85b4a4babe2718603fa167b
- **112.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1f250e616d66456ca9c5b2be1ff353a8
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 794, "y": 751}, {"buttons": ["left"],; visual=unclear; refs: 133f348dc4a443aeaf7b4fc9f2d78928
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7f1ed6c0a4e401b9318b84b32662449
- **113.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b487b30b95634647a1c5d834218912bf
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2284; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 812, "y": 795}, {"buttons": ["le; visual=unclear; refs: e3ec9d16eae7415bb233ac008d3f5e3c
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 326c049f48124cd0925c673fd962c677
- **114.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d5136ac0c066417a8eabf60940e7fb76
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2296; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 809, "y": 794}, {"buttons": ["le; visual=unclear; refs: ea93a61e8c9246998f8490ee70305a18
- **115.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23a8750ccf3e42418baa1b8445194406
- **115.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2300; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 119.8s; refs: 85329f640251417d8457987ab7b89108, 566e3b3009bf4e7185ce5c9edde8769b, 55ed21fa55de46fd8d60725c83a0723e, +22 trace refs
- **115.20s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: f9519d7fd1b64b2bb0da9e09caeceb63
- **115.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 094cc41208c04e7dbcec7b1db437b4c7
- **120.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a", "w"], "release_at_end": false, "start_frame": 2408, "steps; refs: 1d547ef7a95845c7a741dce8e8a4468e
- **120.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4f97b7e58eb2465a9735254c031146a9
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 786, "y": 785}, {"buttons": ["le; visual=unclear; refs: 003d204930144bff99531ad45eb0422a
- **120.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d035ff503e9746ba94d9d2952e1958e4
- **121.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 71f9ce4b5aeb4c12b8f1ca156f57679b
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 751, "y": 777}, {"buttons": ["le; visual=unclear; refs: 1239af1f3612430298d6b8bd86abbf0d
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b2be1a6fb1e465982aa609eac232425
- **121.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1e294936c9404685bbe0d60cacab1825
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 725, "y": 777}, {"buttons": ["le; visual=unclear; refs: 696aaa89cbbf465fadbafa6dd189bceb
- **121.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 45406845113945a39ee90e2cd48c9d62
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2436; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 725, "y": 783}, {"buttons": ["left"], "d; visual=unclear; refs: 4283014936a94ff7be7a691b7752c7b8
- **122.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7769906649a548b88c1697a502595eb3
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2452; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 725, "y": 787}, {"buttons": ["left"],; visual=unclear; refs: 9f6345f4d5404a6f912880be85efac31
- **122.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20b7228f0c5a42b8babaafb287ed94ea
- **123.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1165c197e582466fb953d46b7b2cb5c3
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2464; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 725, "y": 794}, {"buttons": ["left"],; visual=unclear; refs: 227fadcdbc3f4482b1a6052750f6cd50
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 171306eac67942acae71f3a7eb78e835
- **123.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dda8418d82d5438f9297c46e7987eac2
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2476; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 725, "y": 797}, {"buttons": ["left"],; visual=unclear; refs: 224d68df36d84cd6991fb84dbcfaccce
- **124.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a231eae2b2184c3e968252a1e9a91314
- **124.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 93986a23f3c0451ca890e70a3b0a1a01
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2488; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 786, "y": 797}, {"buttons": ["left"],; visual=unclear; refs: 7178b175fb9b4077abcb3a1dee08c7c2
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8be3dab840844d03bb87a9c356aad863
- **125.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b2370465f9864f61aec963f7b118009a
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 892, "y": 851}, {"buttons": ["left"], "d; visual=unclear; refs: 078f2c1940a847919218161ba733af47
- **125.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a74587996cbb449d931a7e63ae3b3a97
- **125.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 125.4s; refs: 88a0ae262f444ecd9b40e558aa8e20bf, 50c891e958014dd09ff07ec235d4f28d
- **125.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 2508}; refs: 8a228a29bfbe469a93931f82ef9a806a
- **125.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 6714c159a53748599de681ad0875388b
- **125.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 060a8848ae6840069df12945b6d8c4e7
- **125.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 279ae4f93b7a4048a5708781463600e2
- **125.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02ff0a964bf742e09def42e353cbebc8
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5787e92d151049a9a90bce1bc2089973
- **126.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2178b6d6a1964512b3c92393973411ee
- **126.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2528, "steps": [{"bu; refs: e65028c18354490bb715a7a15693ac60
- **126.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e03e5a2881b44505b258f646a21ebf1d
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1231, "y": 999}, {"buttons": ["left"], "; visual=unclear; refs: 82ef14cdd9ce4c7aa7424a25263d6854
- **126.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a12c0a8e101a430093b7b42b13540ae3
- **127.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 43809edaf58c4f1580e79284a704f924
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2540; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1259, "y": 999}, {"buttons": ["left"], "; visual=unclear; refs: 63953f50747242709af3a5328360d5a8
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8940d95d53b341ef95be10a2db3d30d3
- **127.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 24e1999650f4429ba8bb417b3d178698
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2552; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1313, "y": 999}, {"buttons": ["left"], "; visual=unclear; refs: 6768c7d39ba34af2a5f5f3e9ed3046e5
- **127.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 934c2106e9854210843fb4080a79e001
- **128.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3e169d5bfc5f4135b6c1b07030c2dc27
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2580; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 1594, "y": 999}, {"buttons": ["left"]; visual=unclear; refs: 8d37302232fb45b6bc1a2039999da39c
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dc85627a3b04912938f3b2c7686b50b
- **129.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: afe79dfb838042d890b6e6bf827b9be4
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2592; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 1599, "y": 999}, {"buttons": ["left"]; visual=unclear; refs: 843acdcf667b485386c04eaae9ac4d6f
- **129.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49eda2a5ada242959ba865fa0ce0e51d
- **130.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f6d84ed16bc34a9ca6a7c9020fd96ca0
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 1571, "y": 996}, {"buttons": ["l; visual=unclear; refs: 08d4672361214ee7899ed29681e92969
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c00812d8aa74fdba4cb6c414257382b
- **130.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6a3e4afb49594c2786ecebfc22e9ef13
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2616; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 1522, "y": 999}, {"buttons": ["l; visual=unclear; refs: f711bacd52e84e36972dbfd875b9f6c1
- **131.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f872e6c4231743dfb714d19cc9d7d463
- **131.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2620; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 25 times through 135.8s; refs: f0ee39df60ae4131a429089c97483288, f62b66804f9c496896aa415086822d88, 57c222ab1bea4e9d82f15ac99fff8c7c, +22 trace refs
- **131.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 750.0}; refs: f4f96327248c40369daa7cbeab39e7f9
- **131.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5a41b11774fc4541ae4147bee433218a
- **136.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 2728, "steps": [{; refs: 14063492e093497eb7525995b66c725f
- **136.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d52717a782c74ce1bb695f05cd955d5a
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 793, "y": 757}, {"buttons": ["left"],; visual=unclear; refs: eea56ddac98d44c8873b30b113d531dc
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b63d7311140848f8a462392d2ce6c495
- **137.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 749fd706b2cc4f61b68aeca90eacfbea
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 793, "y": 757}, {"buttons": ["left"],; visual=unclear; refs: 4b027e288dfd45b4ae70ef1f8cb4c6aa
- **137.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 807b6f8747fe45c5bdd380032e214f11
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2744; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 793, "y": 757}, {"buttons": ["left"], "d; visual=unclear; refs: 205b732b8d4c4a96bc7b92aca1bc1a65
- **138.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b45067833440494cb83a17e39bb560cc
- **138.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2760; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 793, "y": 757}, {"buttons": ["left"], "d; visual=unclear; refs: e6b5a8c364334fd9bec7061b517e95a1
- **138.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 335d4564b66a4ca1a6456a9e47513732
- **138.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41810c3bfffe442cb1db0ec44c046799
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2772; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 793, "y": 757}, {"buttons": ["left"],; visual=unclear; refs: 05e075a72e8e44ffa35ef84b85f4bde2
- **138.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b83027a24ce47b7936e8fd9a9c93aee
- **139.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ca17c3a2b4764252a6afd0c5472b0410
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2784; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 793, "y": 757}, {"buttons": ["left"],; visual=unclear; refs: 3a283e5ccfd94bf397336574a304a712
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 536c3319983a4544a4d7d85d713740b7
- **139.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c69efa46f6194eefad6ac78273d8ae28
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 792, "y": 758}, {"buttons": ["le; visual=unclear; refs: 77f425d1b0bc400292ffa5d75a35cf5f
- **140.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bfcd4a0457034c74a3b4e0446822e9cd
- **140.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: be650a41c843444aadccec977d761f5f
- **140.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2808; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 792, "y": 758}, {"buttons": ["le; visual=unclear; refs: 1511d1eea19240d1b2edccc50b30cb14
- **140.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 824b988ca4004dc09fcf0d55e7540f5e
- **141.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c9eb006aef6342e4ae5716546fed7959
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 792, "y": 758}, {"buttons": ["left"],; visual=unclear; refs: 14ff9b0e67ac49b3977131c2a30cc14e
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef1e45c11b73489dab8ff8abdca9991b
- **141.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2824; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; refs: c2a0b4eca7dc462c8b8435cb2f8f9df3
- **141.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 29c5233a3a7b436b8bd6f787f353dc65
- **141.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 049817575ccd46aba3e5e0618ae4412a
- **141.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2828; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 141.6s; refs: 6a41a8d806bc4238a47072c672c28901, 9f6134d301fb4c10b08d673232a9ed35
- **141.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 13bcb67dc5d540d38e47e5169bed6909
- **141.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e3172bcfaa7435aadb8401bb0892738
- **141.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2836; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 22 times through 146.0s; refs: 70c8548fe850472eb5589c23dfeb90cd, b9c19f3741cc4ee7ba3af88407405e41, 14bbf339b2564cca831e527ef3153c74, +19 trace refs
- **142.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3c7e019e91e44da8a68c92811498e2fd
- **146.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 2932, "steps": [{; refs: 1f73ad4075a8453aa68c7f5f67494b21
- **146.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f34a214000b242179ca1f694979cbe8b
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 783, "y": 693}, {"buttons": ["left"],; visual=unclear; refs: 2b818cf27c74428eb97e2111569a7b3a
- **146.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ba20a35009b436e867a89880a397fd0
- **147.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f3fa85b2cd7c45ac99d58e04a8a0169e
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 657}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cd585ef34564b709a4f9c6b1514780e
- **148.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e10fedcfd5624e1d95b5decc5da30e5c
- **148.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 156823c7e0a94f66b5e192cb505ccd53
- **148.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2972; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 707, "y": 658}, {"buttons": ["left"],; visual=unclear; refs: 7a57447921904340a0bd024338515688
- **148.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b8499d50795481380b859ad2f67c54e
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 724, "y": 662}, {"buttons": [], "duration_m; visual=unclear; refs: 7f992608ee6d43e0a5936d40b30e48aa
- **150.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [724, 662], "release_at_end": false, "start_f; refs: 315ca03e8caa4a4693e89d740f90d23a
- **150.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ff1b024edc2b4b9a8ab76a1dcd829ea6
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 735, "y": 659}, {"buttons": [], "duration_m; visual=unclear; refs: 56be6728c1e04f2bbd22ce83eee29184
- **150.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 401c06323022436f84cda2fca39e15b9
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 738, "y": 659}, {"buttons": [], "duration_m; visual=unclear; refs: 098a2df8e3264282897281cfbe1cea0a
- **151.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b79a3200bb74488b952daeb1bec614e7
- **151.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3028; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 151cf9d7ca084516ab21b225cb855c92
- **151.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ec1bb8a387694f49a3ab4a34f7f9f1e9
- **151.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 06376f0d6a2f467b87fb378ed960baab
- **151.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3032; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cf87d38bb7b49c0a72354a5fd731ad6
- **151.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 741fe998032a45f8ac54e99666d2945a
- **151.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3036; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 156.2s; refs: e866f020c6fd4caaab518185519c66d7, 3c983a0cf472472eb96464a76e82d75d, 0607a08494ac4a229307c8a754929445, +20 trace refs
- **152.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9e13180da71e4cec8caca7d922711e5c
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 652}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cc5209e6bf34349a0f6df75c5a4389d
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f9d8f5f9969f4b41a77beefacedffa32
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: c75bba044cf246a6a830fdc4d4fa5307
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8b8d02b39854ab8b4047505453852a8
- **157.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [757, 658], "release_at_end": false, "star; refs: 5335aec4f8f54dfbb170f985da65ee0c
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 757, "y": 658}, {"buttons": ["left"], "d; visual=unclear; refs: 9a550f74bc9e41a79f998f55e5f0e758
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: a07a91ea428640ab9c2cff932eac4188
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbe11dd838e94838a9e383a0327e40b5
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 657}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd00c60a57b94095b8e08d43afa3d4e2
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: 084571b2a01043aba86fc417594883e5
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97357a7d0e0447528d09516289b15193
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 648}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe1e7d50b989495483fa74b3fb4fc3a9
- **160.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 233c562b6b6b41c9bf2f89019b1277f3
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 889, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4484e20701047028f9255e9ee18f590
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 893, "y": 637}, {"buttons": [], "duration_m; visual=unclear; refs: 4c4cfef1125c447c9e10646d1789fed4
- **161.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [910, 637], "release_at_end": false, "start_f; refs: 744a60822cf7431c8a2ee20a7ce9f595
- **161.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 162.0s; refs: 2aaed307c9ba4a539673b6b22014cdcf, 21f8b5e1e8be421c97ed5caa9863d639
- **162.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "keys": ["w"]}; refs: 838946d632774f38bc5c7be08ce8abaa
- **162.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: c6cd09cbf6c34e419dd54a0bba662d6d
- **162.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e9a807dab7740129513b47af0d6abd7
- **162.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11595748074f42beac98515111f4b404
- **162.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30f1c979fa44418fb187f9bb9cfe756a
- **162.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 51fb9100f6304cf3a5cc8cc64885526b
- **162.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb9a029e1acf49fa99b78522b1f409af
- **162.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39ce2e24639741aaa1ec79448f5bcc5f
- **162.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbbb54c5db734bcbbd8cf7b1f3abe43f
- **162.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3256; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 20 times through 166.6s; refs: 7792a93a8a4f4fcd92e2803795635652, 3a988de08d514bc78f998613e56ed26d, 74fb08c2d10c4939ab4ee52b36852980, +17 trace refs
- **163.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 0dc7eeeb228c403889561c7966b6b4fa
- **163.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 236ed7b31ed845a2b1d25e12ca3af3a3
- **167.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 3344, "steps": [{"bu; refs: 5f155dc3b4c44c1ebd8c448e12a820e8
- **167.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d26be956692f488383b0e3470d846ac0
- **167.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 804, "y": 715}, {"buttons": ["left"], "d; visual=unclear; refs: aaaca2e3016747ffbc9dd7b2e6341010
- **167.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8709ada5f1b84ccf865d721b52f8bbbe
- **167.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 43120dc0ab1948918b28ca2830da231b
- **168.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3372; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 820, "y": 799}, {"buttons": ["left"], "d; visual=unclear; refs: fcc32d137c7e41e182d60e1bea07ae66
- **168.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28f6d52560854f4b96e151bf78fafe11
- **169.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc18595020874873b009352e7996248b
- **169.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3384; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 827, "y": 799}, {"buttons": ["left"], "d; visual=unclear; refs: 88091abfa51a46ebb1caf04f4e759979
- **169.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eb429b1238ea4276a63d06bdcd9bb9ac
- **169.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b79fec685f3741fbb9ae96f93320c1ea
- **169.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 862, "y": 792}, {"buttons": [], "duration_m; visual=unclear; refs: d6fa323c6def422d8f55dff63cb19445
- **170.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27f7945578c248d48dbf4abd8fd2a33e
- **170.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7641a594b189446eac2b68e7e395ccab
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 866, "y": 792}, {"buttons": [], "duration_m; visual=unclear; refs: f7f3abd9fd324a218de9f0597058baec
- **170.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bc8a833dc80475a94ddfb41dfb4b16d
- **171.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 868f7d604c0c43e99eace9db173c6d84
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 884, "y": 796}, {"buttons": ["left"],; visual=unclear; refs: 277b7f4bd32a47509e67f4f6b6edfe21
- **171.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9de8016b66bf412c9ee0e81a6de01a9b
- **171.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 377a8bddb2b84bafaa3a1a3325638b14
- **171.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 934, "y": 800}, {"buttons": ["left"],; visual=unclear; refs: e1aec98070e34ea69483f1df436d43e7
- **171.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d998fcac69e34d4f9956aef364f05f58
- **171.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 172.0s; refs: fb1654e7a2ee483ba33468da0e316074, 8543ffbb402640bb9efbe55dde0bab72
- **172.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 3440}; refs: 36b6af8035c248d9b22c64a2df022643
- **172.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: b08fd6eb79814e06b120ff54668c692d
- **172.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2c3976ee5424693852043310ac9dba2
- **172.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8195422bc1b4baea3ff48eaaf7ea188
- **172.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95f796598af34a1aba5ea34a497c03f0
- **172.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a814d17441c743b19805a1c7d25efd00
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adaecf2d24b243c09937f062ced14376
- **172.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1407908128264a9584e6b11793a35793
- **172.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffb1124e6c744605ad62baf6f4cb5735
- **172.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3456; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 20 times through 176.6s; refs: 965fa77a7eea4028adc7808883043ef2, 5650a0917c1145028cd22616770d3788, 51c70543c9ca4270b06451208ace7626, +17 trace refs
- **173.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: f3ae7f4090e543adaf5a167a9fc4f1a1
- **173.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: aa409476ddd64584b313145f1822baa9
- **176.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 815, "y": 704}, {"buttons": [], "duration_m; visual=unclear; refs: 9ea97b0426da4c22bef2d28a6b2102e7
- **177.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [889, 721], "release_at_end": false, "start_f; refs: a6aeca2fef4a44f396a4fe19b33d9e43
- **177.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f1e389a6e134a359432c3ce2c82098b
- **177.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5dc71b05a5404768bc4a1a51b2d74a9c
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 875, "y": 700}, {"buttons": [], "duration_m; visual=unclear; refs: 6b9c12182a4440dd877697edcd5cc1a6
- **177.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d7c6667ccc04695be4332c60de096bd
- **178.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 56b3291fe5f24145af25be9bac63ca8f
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 906, "y": 699}, {"buttons": [], "duration_m; visual=unclear; refs: 49b065f77b724cae836c3574c2ed3903
- **178.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02ef4d31c0d64df29e089f24b703e9c0
- **178.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7c1b7b9a29c64d3387dbb51ced1cd725
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3576; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 928, "y": 699}, {"buttons": ["left"],; visual=unclear; refs: 21c627a9e0c540babab4a1419015ab55
- **179.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5143deb37b4f4bf7b9951164a0dfed4e
- **179.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f6769fc61d884814a84c911bf1a04171
- **179.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3588; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 940, "y": 699}, {"buttons": ["le; visual=unclear; refs: 01b68d9105634a7094971fc6f7b2422f
- **179.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83ae2b4fee074ad79df655ffae5ae111
- **180.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc23f66b55ed4b60be868a2fec913342
- **180.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3600; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 940, "y": 699}, {"buttons": ["le; visual=unclear; refs: 2bc97523659b4a9baa8397df849c6c61
- **180.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e53ac30f9b014526bdd45bc4717fe1af
- **180.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8dc41fde99f24e5eb7165fe55618fee6
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 928, "y": 696}, {"buttons": [], "durat; visual=unclear; refs: 115f5d078aca4bec8f1bab4b8991ab4b
- **180.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5167e288384348f2869415ccc0d208a2
- **181.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d77769fc64df4aeb96058d6b50485e30
- **181.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 946, "y": 684}, {"buttons": [], "durat; visual=unclear; refs: 2b49099f290e4c3ebf084464f4897df7
- **181.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3cf94edffbba4c299eac3edf57cd72ed
- **181.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c95878900a1147fdb5d6ea05f62be40c
- **181.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 182.0s; refs: ec1492e924254decb72d4caa399b9d04, c54ca7f625b14ec5af7fd148d1381348
- **182.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "keys": ["d"]}; refs: 3bc68919ef5945fa8af31fa18e641ee8
- **182.00s | G4** Action feedback: completed owner=unknown; actual_input=true; refs: f5130dd4eef140b1931039187ccb1ece
- **182.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5a1a2e90e3249309006adeb6df79341
- **182.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 998cade656ab4425be7d2cc0d74ac439
- **182.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3ceb35422354e67854cec11ac04506d
- **182.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3f44244858c5400f8460af6899b5a1a6
- **182.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8550c338c57e43398c41b045101d0752
- **182.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b1a66c16de449ce839c3a0cb66f3689
- **182.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 406c5d7a144a47edbc75f2d1a69a677d
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3656; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 20 times through 186.6s; refs: f429649a433a41e39105c5436ddda1d9, e16586f28d7c498593e67e89967828ae, bed5e5237c524073b4e19f74bc3aff38, +17 trace refs
- **183.00s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 750.0}; refs: 84f05e0aec484fcc8f5a9784470a1845
- **183.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a4f978336e5649f2a98410be7474b72b
- **187.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d", "w"], "release_at_end": false, "start_frame": 3744, "steps": [{"; refs: aae6eff7e32a42bbbaa4f18162fc0d27
- **187.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 918a29b14f8e4ddcb7daccec89d80a38
- **187.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3744; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 799, "y": 750}, {"buttons": ["left"],; visual=unclear; refs: e312c16a5ead458bac176262cd1034ac
- **187.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 181018a6c30d46df90dafd2de028061f
- **187.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e7062bd1874447759999f25c39929507
- **187.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3756; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 773, "y": 747}, {"buttons": ["left"],; visual=unclear; refs: c9babd8608c94f9a9e33a506ffbe8123
- **188.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21976664a4584b749c62e7e57615fb44
- **188.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 605551d2d55c4ee1a37786a8d59c3361
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3768; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 759, "y": 743}, {"buttons": ["left"], "d; visual=unclear; refs: eca76c8c3d8e43f0a253823b90985c46
- **188.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f87397f3562043b8ab191b0ccdc770dd
- **189.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9bc01738014345e3aa1a56b32c0c8be3
- **189.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3780; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 745, "y": 736}, {"buttons": ["left"],; visual=unclear; refs: 1f03337600bc487183466312231a36ce
- **189.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a38cc7b4692041afb417cc2d71660dd4
- **189.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: be40ecad93144eb692d614568c8d130a
- **189.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3792; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 739, "y": 730}, {"buttons": ["left"],; visual=unclear; refs: 7de9ce049bbf4cc5ad6e23ed7783797e
- **189.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a488682f05640daa019acb214704d4c
- **190.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6026f74b654f44fc8692c1303f4c76ad
- **190.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3804; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 736, "y": 729}, {"buttons": ["left"],; visual=unclear; refs: 6366e68203764a12a9ea1b751d1085d4
- **190.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71b0766d434649b39ef860ecaaa257d4
- **190.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9e173bbd6c394ea5b704293dd86f3611
- **190.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3816; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 728, "y": 723}, {"buttons": ["left"],; visual=unclear; refs: 29e5f83752bc41a391cac75269eaa383
- **191.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f67eedc444f4901bbe31a23b81cea7b
- **191.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5342c82456de45f9b0f2cbe0da705ffe
- **191.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3828; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 727, "y": 723}, {"buttons": ["left"],; visual=unclear; refs: 6313ad24e64f48819b08943f3ebc1957
- **191.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d975303e6193428ab689224d432ea9b2
- **192.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 26bf8622004a4d93b6ed57c66688a3b0
- **192.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3840; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 716, "y": 723}, {"buttons": ["left"],; visual=unclear; refs: 6cb1e00679ec4aed903c890aa4445b13
- **192.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd47a70c8d834d3f824bbf74644eafad
- **192.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1120d814726b45da8522020cf3a1077c
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3852; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 701, "y": 724}, {"buttons": ["le; visual=unclear; refs: 7010bab084fa4985a18cce5c22db2313
- **192.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3776308e350847698c59bcc2883db30d
- **193.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 16aff5fb0b004f4da6a2706037b515c9
- **193.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3864; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 698, "y": 724}, {"buttons": ["le; visual=unclear; refs: 2cd1c4b4675e49d298e9ec23b81ff54f
- **193.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 119dbbf4933a49219fa0fe114f5041aa
- **193.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99654eb22dc0429f8e14cc100aec37c0
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3876; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 698, "y": 724}, {"buttons": ["left"],; visual=unclear; refs: aeedbbc43d264a2ba290ff48c8f7b3cd
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 975a7b2774ab4028bdee8508248971f2
- **194.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5b43588a72c3461bb8242a2c656f97f9
- **194.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3888; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 698, "y": 724}, {"buttons": ["le; visual=unclear; refs: e99cc64cb9b94313b9311c405d42925c
- **194.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39ee7aef527b4670a534e582d1826450
- **195.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c8fdcf36db1f44e5962f159a506b6416
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 698, "y": 724}, {"buttons": ["left"],; visual=unclear; refs: f1560a69c6d64678994f8015545bc6be
- **195.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e250b951270a4064afca71a12b2650dd
- **195.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3904; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; refs: 54262b8b5948464ea7e99d607564a0bb
- **195.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: f4a00608ba794341ba651d28aa2e7e75
- **195.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b7e75186edbe493e8bad610fea12fef7
- **195.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdf8a3fb0e0a4455a9a982f7d1d32cd0
- **195.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac9f2fe2025446c882835622624868f1
- **195.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3912; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; refs: 9385fa2225bc440d8b4a2597069f818a
- **195.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2d0100919f1c42869b2ef71aa44bc0a2
- **196.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 3924, "steps": [{; refs: 5c41cf68c31d43879b3514945457d221
- **196.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 62ef4f14e5234c3187a4e0a0c8d96cf8
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3940; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 698, "y": 724}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 197.6s; refs: 061f4fa25476466cae75c9783d0754b5, 28ce22180aaf4e84aff90f73f503556a
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b44500fafbd4bd89e865acf3c8acbfa
- **197.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 66165f6b74914532b225bc504498b69d
- **197.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02a848d71bfd4fc2b39161706523598d
- **198.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1c2b2b81845049d9b6ad9c0cfa6f66c8
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 698, "y": 724}, {"buttons": ["left"],; visual=unclear; refs: ab4fb23980574122b22736a0bf4b0b7e
- **198.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c123bd24493c4a40b78687ea05e57cca
- **198.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41372978865745688f26b47513f15447
- **198.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3976; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 698, "y": 721}, {"buttons": ["le; visual=unclear; refs: 0f54cbde7782412589e9ad5fdbbfd554
- **199.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6983ae94c1934f23b3a99dc6184061db
- **199.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8fa8c148f2da4564b2250ef71e682ad9
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 698, "y": 714}, {"buttons": ["le; visual=unclear; refs: 04e1fcb7c3bb4a58b985caea8ca668ac
- **199.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4d7f63cdf2cb4d31b7fc22befc41abac
- **200.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f839ff432ea4eb8acb0fe86d4fb50df
- **200.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 698, "y": 714}, {"buttons": ["le; visual=unclear; refs: c0299d9de0e247d0bcaf811a2f94f80c
- **200.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc5fcea7e84149b79012690e0f0229f0
- **200.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bc7c9881804948a8b84794872e8e4898
- **200.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4012; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 695, "y": 711}, {"buttons": ["left"],; visual=unclear; refs: f44675cd3df4462592bc8623927242fa
- **200.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c81289bfd584e0b932b84439229463e
- **200.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4016; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 205.6s; refs: 7455dc8cdcc84a568435f13ac3d9fec8, a4b7b2a832f04f5ead7f0aa74c5e92d8, 8f1690da9a3c4c0dbe87a97c6f6164b8, +22 trace refs
- **201.00s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 4768edcc036c43d095bf5bba9a2192cb
- **201.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 98c9ca6002f64100959f178cc0f3873d
- **206.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["w"], "release_at_end": false, "start_frame": 4124, "steps": [{; refs: 518dac660ff94824af585c5380cd3183
- **206.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a33a48a37616489aa907c2b18c13ce9e
- **206.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4124; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 686, "y": 676}, {"buttons": ["le; visual=unclear; refs: a2ceda47dc974c919d128d24a9176371
- **206.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 653a1cf2fbaa4ceb971ea636e9eadc89
- **206.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2a79acf61dee410d8aaa02ec5a7b7750
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 693, "y": 629}, {"buttons": ["le; visual=unclear; refs: 1263a4b2e6ff4c14ac9a5a25e3a6f981
- **207.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43b27ed2acd24dd4bf0d3d794efa1dc7
- **207.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 921975d7ff73449e84965a5cd0432a06
- **207.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4148; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 701, "y": 617}, {"buttons": ["left"],; visual=unclear; refs: 1a16b1e7141845adb87c75f3c2b1d842
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 380c8d41d77a48599c4268ac3bc76254
- **208.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 761715068c6a49bcac8dae50588ea634
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4160; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 704, "y": 616}, {"buttons": ["le; visual=unclear; refs: 3e8976f0609242a7ad5798e55ff393c7
- **208.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f8c66be9eba45ea901978a6422570c1
- **208.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 276dc044f6b04da5b724f75840aceade
- **208.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4172; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 716, "y": 615}, {"buttons": ["le; visual=unclear; refs: 28e9bdaf7dfb4530a67c94587af8c8e4
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e97578c44dcc4b4c993c4c289ae6b428
- **209.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ac28810b20a244718a4717c9b6ddfc59
- **209.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4184; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 717, "y": 614}, {"buttons": ["left"],; visual=unclear; refs: 319c1224ba754ea8be1537a9bce5092a
- **209.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58efb0fa38c342cab2900433d8c4bb6b
- **209.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ce0b6d3bb01f467ba8fd7528f28d8ace
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 717, "y": 613}, {"buttons": ["le; visual=unclear; refs: bd473ed596264754966fd03a95253d30
- **210.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a5b76e36f2a4df9bb23d96c05af0b2a
- **210.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 689be05eefdf4c8aa35a8ca38ecedc29
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4216; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; refs: fa02dc97539240cbbded9c99fc7f3429
- **211.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 850.0}; refs: d396e45b19214c6eb7d35d4b973ab021
- **211.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a099fe03752f4a0392df64396eb99fda
- **211.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4220; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 211.2s; refs: e0f91204a7414731b35126ebd82d4a04, c4f60dad27a34c7bbc0ca79317a8bf6b
- **211.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c2b2c45ee90e482dbab63bc501e619b0
- **211.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 20907952d88c4403ae348c03b5f2b3fc
- **211.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4228; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 22 times through 215.6s; refs: be9aadbf56fc4a6192c20d7a3a95471e, 8d0f4218dd9a4027ac7820bf660efc38, 4fec30e6d5c34388a120c596a4e2fbb6, +19 trace refs
- **211.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 67a507476fe34063b213b21ea7572d61
- **216.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a", "w"], "release_at_end": false, "start_frame": 4324, "steps; refs: 96cdb22c78814791822c7d14c2cccacf
- **216.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0df84b708c7c4f3a972e5df2dc6200ad
- **216.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4324; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 801, "y": 842}, {"buttons": ["left"],; visual=unclear; refs: c90ef5a56b554cac8e566dd93d6956a1
- **216.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bef0a0431694c9e83ab4533fcafbf9f
- **216.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8472176c43a34dc3a25df1e7048125b2
- **216.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4336; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 801, "y": 841}, {"buttons": ["left"],; visual=unclear; refs: 4d0f9364705442f0923a15a7d7d0b9a3
- **217.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4391f9c66d24df4820a22515faa4678
- **217.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7282dee511df433993a805618e062d1f
- **217.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4348; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 797, "y": 834}, {"buttons": ["left"],; visual=unclear; refs: 0a33ff3e19ea473690f3364474851fc8
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c9876942d734fe6b183496c42573eac
- **218.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fae1e66a1853473a9d1f73faf52c02c0
- **218.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4360; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 796, "y": 833}, {"buttons": ["left"],; visual=unclear; refs: b9b313bd518a49e3a39eff69bfd08c72
- **218.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 714df21babd144e0a2e4a4a98cbacb85
- **218.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bacfc70f1c574ad2b626a0386270a1f7
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4372; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 796, "y": 833}, {"buttons": ["le; visual=unclear; repeated 2 times through 219.2s; refs: 148b876dcd884c97b27e4459d30bade7, 94665e46380f4e2c8369cf5e7780a7bf
- **218.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd269d83a8184923883b9d42ff60b274
- **219.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84a1e5d15f844816bb1b45fa8013c9f9
- **219.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d0ee535f33a4c918fd8865a74935c3b
- **219.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14e81e5724514532b6f3ba13232d60f2
- **219.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4396; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "w"], "x": 796, "y": 833}, {"buttons": ["le; visual=unclear; refs: 2a20767cf8724d0c9a835655ed7d1e89
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ced7e7be824a4075a6fd3b346f57c0b0
- **220.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6907326633ba4a83a111bc2dbd9a7ce2
- **220.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 796, "y": 833}, {"buttons": ["left"],; visual=unclear; refs: 4eb26f05d7fd44e8a29c97a838b019ea
- **220.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 231554adad6a4581aa813624aba50d0f
- **221.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 19cdc523b67946029722ef5e6cfdebaf
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 810, "y": 836}, {"buttons": ["left"],; visual=unclear; refs: fbc46d8e27634c918603bd82f65a4921
- **221.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e7a62c682f2433aae86eb031fcd0c1e
- **221.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4424; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 25 times through 226.0s; refs: 059d49f2bc9e41a2b204a82dfb8a0326, b7fdcd3dfc8a49b78b1a5aafcec48fda, 8975ade518434695915fd01cb44bdd60, +22 trace refs
- **221.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 3276ac098a5f4356a333387de0f9ec32
- **221.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5e8f2543ad844fd8a3dbf5873d4c8297
- **226.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d", "w"], "release_at_end": false, "start_frame": 4532, "steps; refs: ca950de37fdb464294abfb63f3b6bab5
- **226.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fa2a649f2bfc4b20933069b7f2cb1299
- **226.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4532; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 808, "y": 500}, {"buttons": ["le; visual=unclear; refs: 1cb202c4f83845e8bf4abe050ac06f73
- **226.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e95e37e20fbb48268784d6991d85bddd
- **227.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 87fac900731b4c24b63c684dcd194de2
- **227.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4544; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 808, "y": 500}, {"buttons": ["le; visual=unclear; repeated 3 times through 228.4s; refs: faeb0669f19a49ecb972d91b7aa6e6a7, e66d337300af4f3daa7f0a38489a1f60, 801a2f8a2782453ea5bc8670569f5081
- **227.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9207c319187b4cdcaba96e855eb14bf1
- **227.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3614a069707e459485123448faaf8b6c
- **228.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6c9c1ab17524c40a6ed25159ea5cfba
- **228.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 93867002642c4f72b58a993f0266c5b1
- **228.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b61b03c59de418cb37ddcb3ea30abea
- **229.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0a289fe526fd4e1aa9512fb320dadb10
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4580; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 812, "y": 503}, {"buttons": ["le; visual=unclear; refs: 11952baadec4476f8c0fa69219866090
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0859b382e6b947448ae5339c9a76a790
- **229.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4d9dce20bc0e4079b00bb630e4d8450a
- **230.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4608; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 829, "y": 514}, {"buttons": ["left"],; visual=unclear; refs: 0faa9da72a1b47e18cbe07684d698f92
- **230.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f259da40329486fa7d7bdfcf91f6130
- **231.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 30e1034e8ff24ecd80f5dabf10b4a01c
- **231.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4620; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d", "w"], "x": 829, "y": 514}, {"buttons": ["le; visual=unclear; refs: 51ec323eec2642aaa66a2472e202608d
- **231.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f2a9096083e4ba9a74a209e9bcae9d9
- **231.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4624; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 14 times through 233.8s; refs: e53a90cbb05f46f7a1bee52259cd3a49, aa3a820aa27340c5b94db17271f651bd, 7ac235e9e02e44eb9bf84fe9d76fde9e, +11 trace refs
- **231.40s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 750.0}; refs: 2508411247b646e68b3b6a6f3cd984a6
- **231.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 915f9fcfa5ea4e6ca6fdfc6e7e062bbd
- **234.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["d"], "release_at_end": false, "start_frame": 4688, "steps": [{; refs: 95d9d98d4bd7467fba6568050d939eef
- **234.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 238123620d4b4fe6b727529cd538f2f0
- **234.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4688; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 750}, {"buttons": ["left"],; visual=unclear; refs: e77a5d7ae733423dbab64baf4ccc31d1
- **234.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87048754d1064a1ba1573c7ea939d09c
- **235.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 931a4d6c984f45e88ea3bef8d7f6ed8b
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4700; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 750}, {"buttons": ["left"], "d; visual=unclear; refs: 1d3d65b46c2b49569db324ed45ad143c
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0662f380ab224590b3dd3498ebaf7fe0
- **235.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 750}, {"buttons": [], "duratio; visual=unclear; refs: e2d05b7c85ca4806bd6a8314fcee5432
- **235.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: d83fdcf2c6de4fb3a9752ff89a2e703c
- **236.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 760}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd6d28b4983548df88b2f7da87736d15
- **236.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 782}, {"buttons": [], "duration_ms":; visual=unclear; refs: f01389037b6a4e8d9b54a099df8effcf
- **236.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 770}, {"buttons": [], "duration_ms":; visual=unclear; refs: aca3d55dfc19417c96e7c26292d44ed9
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 741}, {"buttons": [], "duration_ms":; visual=unclear; refs: 457d8dcca8c74680a06ba9133c17dba2
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 731}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07b72ed60d02404d8e134fd9cc2cdd47
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca1944b8d1834ee39563273c343931f5
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e812628ca6d498f9a850acb13e1edd0
- **239.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4784; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 25 times through 244.0s; refs: 791ef55d2e304e219434df3c78177a37, cd57c35ece7e4f069a1de5bcdaa51f9f, 63eba5102185474fb904383cf9c17632, +22 trace refs
- **239.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: a16196601b0e445789f11fa5a78143f1
- **239.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c863382b9c8546ce9265c5950e2621cb
- **244.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50b65a2fd6ed46ceb2b4895ac8d2339e
- **244.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 643b9772545f48ba800cb2a087fb3994
- **245.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5606281672a4d1899a0e125c893915c
- **245.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61e7b12dff994a0e8709d50141f75672
- **246.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 881, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: b72e1450767c4d699c882164d1be1611
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec6a810d4d184460b09d48483c465b34
- **247.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cd83ae3a44c4096af8f1841952f6b81
- **247.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [755, 462], "release_at_end": false, "star; refs: 96dc8bd7330c470f8cf21ca5ec575863
- **247.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 842, "y": 473}, {"buttons": ["left"], "d; visual=unclear; refs: f7379faf96b94411a324aedc90b325c2
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: a77c32fd7bca4bca9a29205bf6429a44
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab01ed94a2d14316891d12015a8efb2a
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5405f50e29a84de7b189e2dcfb4a59da
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ee61a2611cb4b24bbf459327970d4d3
- **249.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 249.6s; refs: f7e0f04243f74c7cacbc9b40453572b8, b9dfd2f1113648359001d2a4ad0ac4b4
- **249.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 4992}; refs: 9464b9e6a2db4badb26539a27a7cc15b
- **249.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: a8a186fd70df495c95085338325b4eb6
- **249.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b12d03edf8a749d981af80857afbacae
- **249.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 255f412bb4e842888203bb775af3448d
- **250.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a331adaec0f4174be8f1268c2f949f0
- **250.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 42b1ba77cdd14ca69b722da911c60ff0
- **250.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fc785230e454ac2884efc67aa6f73ff
- **250.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe5d36d1445b4f2a88be420b56eecfa6
- **250.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55ea2f05cb2140f3af8aaf96f2414d9b
- **250.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5008; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: cd63b134d1824e949a7db739bf6e6663
- **250.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 173feb0904084c9aa499d3119bd77465
- **250.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 260ce812299c4d1c8126ac1e4b79e1af
- **250.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59341cddb19a4f2fb8ce0a82693a9bc9
- **250.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5016; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 18 times through 254.2s; refs: a4883ad21139453e972247146fd3f478, 2151a10ad6024b85a50c4b445dd68271, fe15203c6275431fac7820c8099d0664, +15 trace refs
- **251.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: 317600015aa14cbd8381a9be5a6bbb91
- **251.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a376ae7656af441297a9d7f8873c5dee
- **254.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 725}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d397507967a4e1d87356d44139896dc
- **255.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0919b7c2c6444dec98003946a98ea7c3
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 715}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58e514b6d35b4f11862af80eba5f0032
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27668a86eaab4a598bd9bce973cf615c
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 709}, {"buttons": [], "duration_ms":; visual=unclear; refs: d701d00f46454940953e3b6c204b0d23
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5140; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 784, "y": 783}, {"buttons": ["left"], "d; visual=unclear; refs: 33dabe52a1024510ae372db23e97d71f
- **257.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [784, 783], "release_at_end": false, "star; refs: 972aa745bc824a529bbb41db37e284bf
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 783}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed94f053096649659d0586ebd8f14c8f
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 783}, {"buttons": [], "duration_ms":; visual=unclear; refs: a74c2fe342b54e1bb7f3e63e3a8a7763
- **258.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 766}, {"buttons": [], "duration_ms":; visual=unclear; refs: 963e8ddae5534334b1d81c25ea9eecad
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 717}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9737cb036c5845dc897d5bdfcdc79f69
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 731}, {"buttons": [], "duration_ms":; visual=unclear; refs: 882a57a54b6843bdbd66e0199e8e7f8f
- **259.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 759}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f8b1e2414d740e7a2b91646fe730012
- **259.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5192; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 259.8s; refs: 164956023492426aadc99d3becadf3bf, 0c1eabc25d4449b7aa459fa755260dcb
- **259.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 5196}; refs: 6785e7f5bde0476c9b785ba7e4430e9d
- **259.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 39976b40d68e49ac99c222d66e044906
- **260.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f82c929e1acd4c229d0cc9a04cb2f558
- **260.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3ecc19f7d134e4a9fea7905a08c751b
- **260.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c02864215e414e87b0583ac8a6ad6fe1
- **260.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 158960998aba4fa98057b5750d79cbf5
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9123353af8ca47ddbcf07a1cca886574
- **260.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3241572d1b94c63956c1fd2c657347e
- **260.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5929dd417d1d41d6bbbaa63d9f06928d
- **260.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 91bc838bed8e437cba2b7112766ca848
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78776deaea1f47b1a4f80134324a6cc3
- **260.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a2e3bfa2db04a639679ba4cc2700808
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1c172117a5d434ba0e0652113e8bae5
- **261.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5220; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 264.4s; refs: fc0859d0a6d14df296f59f3763c19dcf, 633040216d6042fc873386032b6e2174, 2b809c4b171a4435b8fcde6400d09df9, +15 trace refs
- **261.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e8fbbdfcc716495c9b747f3b429578c1
- **261.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6feb7ad11f7a41fb85775228c1ba0691
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 843}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d78b194925e4c33af091f06f0c6e119
- **265.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [865, 843], "release_at_end": false, "star; refs: a653bba052cf4e33b109a8aea96d95ac
- **265.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30c9e52e1b9844c180139b6517caf41d
- **265.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5300; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 865, "y": 843}, {"buttons": [], "duratio; visual=unclear; refs: aa5f0c87e23c47649eac0c02ada3caed
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 843}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9d0560e143448abae7ad95d7e783a02
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1908b65f55e84a188a842d6f2742e384
- **266.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 804}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42c4d209d2d44e1f872111a1572aeab7
- **266.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 866, "y": 807}, {"buttons": [], "duration_ms":; visual=unclear; refs: a42144469f8346f69554f72b8ae65c01
- **267.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 831}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60c23a469da44f6ebfb94147cfc2f1cf
- **268.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5372; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["alt"], "x": 829, "y": 947}, {"buttons": ["left"; visual=unclear; refs: 2dc5c9fab59247afb86d7813e8bc99a7
- **268.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["Alt"], "mouse_endpoint": [829, 947], "release_at_end": false, ; refs: 9582b1538eb84aee9256fe9cd08452e3
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 829, "y": 947}, {"buttons": [], "duration; visual=unclear; refs: 40e6ea047b6c4a759284c7d3c3f844a5
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 947}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2152ee1909e4e94b043ad31c78ff41d
- **269.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5392; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 3126f0e954004535b1d5c340c43a1ff9
- **269.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: 77aa3a0b34cc4e868a041d3ca0019d0c
- **269.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 61ac5da0833d4b5998f3a4103d4bdb99
- **269.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14c6a9574dc343ed9b4e7f6952332df1
- **270.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eaa73dacd1cd4fc1baa5fd6a5c649d51
- **270.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5400; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: ec476ddcad5c4af790f46502d2872ffa
- **270.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c4ce0b18fa0f4aa0a7c3a185600f5b27
- **270.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 939}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad997f48c2e643718c467888d5142740
- **271.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0e38102719ff4554acf0459566acf4cd
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 931}, {"buttons": [], "duration_ms":; visual=unclear; refs: e06705843f56408caad79044c2ca23c5
- **271.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 917}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21ee926ffea943fcbed445544cfc0b32
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 913}, {"buttons": [], "duration_ms":; visual=unclear; refs: 907c8f9b7d834089b4ed25dbb683942d
- **272.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 912}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b2747a399aa41b5a2999376bb85e371
- **272.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 895}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02e9359066a640f6bfe4cc177b5dc63b
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 871}, {"buttons": [], "duration_ms":; visual=unclear; refs: 837e46da7a4e4bcb8fe6e63f643d3129
- **273.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 868}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cb98fc01a574efc84764ec456d05efb
- **274.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 867}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a2ae9a841fb4dd5bd9b7b707f4dde8d
- **274.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 864}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e6e6be00a174ae3b458c0a739d8b4bf
- **275.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 904}, {"buttons": [], "duration_ms":; visual=unclear; refs: c39e311ea4a74bb78b30190a347a1fb4
- **275.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5508; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 25 times through 280.2s; refs: b67ff7a6859d43158601f12972fd9699, 639ca95a847342e984ebc09383f8a625, fd5710954e9640bd95db28542e3e12ea, +22 trace refs
- **275.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 82dd5b1ec62540a0a197bc0763ec8ace
- **275.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a0ce2239452c4f4e8d1ea749e9f93d17
- **280.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62b96c39d0474e1c9c471f9c6e07c3a8
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d1c05386b82646619e77f1d6241200b2
- **281.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 464fd6adb22c407fb58f707e6dc2ea6a
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3eb7738be2341d7a7d4ac087677efd1
- **282.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e414aaea01b4eb1916ea323fbfef083
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: f69dee5ff064402293edf4bc67e25aec
- **283.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 530}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e1d8f1164364795a94dab992ed3e0b7
- **283.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 885f1c71b8b14c6e8100aee076f922fd
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: f19801ad00c0491dbff5ecec2922b976
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: c59f6c7f7ea147b1a4dc9c17786e4e93
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 532}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2453e8c4502c42de9b1707875f4d562b
- **285.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5708; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 290.2s; refs: 5f260a20ecd24f1a867ebf5f85198fd2, 044d0afde97b4ea8920124f8b17597cd, b6446c693a884298b8d8cadf6b7dc933, +22 trace refs
- **285.60s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: f190115bf798454886565aefad5a5afb
- **285.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f1b8cb78a7df44cd873d5788bd30850b
- **290.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0ed5799ec4f47e28939a2fe9191ad72
- **290.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 21c96e75e3c348d18438cc48c24f7668
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: af31a42a46b644228bdfb51b8a36facf
- **291.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3d13f5d2eed46b6af30e9c293ae12e8
- **292.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 839, "y": 560}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 292.2s; refs: c537237288ee4938bf7189bc73b06075, a435172e622445828a27bbb16d1397f6
- **292.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [839, 560], "release_at_end": false, "start_f; refs: 491ba2abe4d04e0dbe99543cbb863178
- **292.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 839, "y": 560}, {"buttons": [], "duration_m; visual=unclear; refs: 6ebe2c937efe42bfaab4e172593d508b
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 295.2s; refs: 33142aa71f23493c9cdd0fd1da9b3e92, 4d87b1b4bf2a4aa4b5e93dedf1144c42, ef3f87a69fe744f69f6752099d745e16, +1 trace refs
- **295.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5912; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 91399e7f4fa743e78a8b7ef59d2a0459
- **295.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ccd50a133d634b9db4e4ce654b7b694e
- **295.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7aeadf202d864d879b6b36de6781c5ad
- **295.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fd31cebe529453aa43c69e1ea946e20
- **296.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ee3b984c7f74caf96fe58b03c41ea22
- **296.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5920; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 299.8s; refs: 0cb4c8f9655c41ec9973919242544737, d7fdc3ffe74b4c35a154ff98417f2a37, 2e89031960564cac84c918b159875845, +17 trace refs
- **296.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7dae151a9acb4dfeb642f76e8b3d0477
- **306.12s | G4** Inputs released during interruption; refs: 42080a0fa1934f76a4b07253cb771ebd

### blarglike — lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: 01d55b0207914552aba680d9333588a8
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37a52d59237c4108b21f055646b3ea52
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ceb132ab681c43719428bc7603c7017e
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:16; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: c4f5349c401a474eb4b198eb8847fcbd
- **1.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4622ced2e1644b6ab1adbb76cf2fe613
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d7847aa64d7744f09a89df3f233e248f
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 1.4s; refs: 2daab83e8d5c41dcab90f5031a81dba5, 3b8d23454056404fbf69cad517c3c2a8, e3abacafdf87469e99550cfa9b141c45
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 272bea2de7894246b6cc7e34c743ba9f
- **1.60s | G2** Lifecycle title->active; obs=gga-1:blarglike:32; state="active"; refs: 20d585877d514607a2f2931232c9293a
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 4.4s; refs: 54d951d276e845ef88bed7a52d6c3530, 92b10a6239044aa6a5e2b891c1c374e0, bbd00304a696407eb0936014a83894d9, +5 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cf7132affa27448dba2cf108c8dccb3e
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 938ac937513d460e9f9ea0bf8c0c403b
- **5.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0b8e015ea9c2447ebe0bdea53b11dddf
- **5.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 41cafc7cc7dd4420ac5f7cc86d79aa15
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 410d107a8d7542fcbd1788fbf46662b4
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a94bca8f62a44a0877be8e9b63e424e
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.4s; refs: ce6385cd5db14b049d866555dbbc060f, ab46312880814ffea15c18feba019500
- **5.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 607da6c0298a49fa95e871dc95e12692
- **5.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8411e0cebc84610b9be27ad96911d48
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.8s; refs: ac93ccb276ec4d3cb71dbc218b4fe968, 7df0ab7d0c2d4423b55e6dd41b3f0366
- **5.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2791fb4408584455b10b16a25b191163
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 9.6s; refs: 9941f16315e84a1b9ea41e2fb296df40, 5ba6e1ee2481453ca248a73bcd7df57d, 36dc09c8ab894116a655e3628221262f, +16 trace refs
- **6.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: d12629c008d6494c88a2b188e6624fb1
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 11.4s; refs: e8d8b4cb6f0742f898ce2ad6fa977f4a, 2d5560b6abfa418b850ad916f4608229, 6fbbc0af7dac44c982d722202ed9a0b6, +2 trace refs
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4f0b63e5d1ba4154b107d3d4bf806bc4
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: f50a0da231e64cc58631072ed0ff97da
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 748, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 198fdb51c08e4158b7c2eb3748f61b53
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca54da7ff77a4d958c40f6aa8ff4e837
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: aabc108909fa4ec38c2fb9c3140a0dca
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1f998e90ceb4942905bda4438eded3e
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce562bd3dcc44be39bc13f3827fbdd8f
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6512b9a0abe64717a1e4dd9abab0acf9
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7ceb44124de148498790ac2efaa4f5f6
- **15.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9990e12b21e647e5b7829e1eae319458
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 613233a8485540e684b3c588320b5524
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 448fbfc6acd64faead8db64a4ca7b3fd
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.8s; refs: a8b50b4093d648418c0317a9f3fb54f4, 106feaed18b24f4096167f25010444d1, 1329146f23b6443faf9e91a999d93963, +20 trace refs
- **15.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1ac9ffff2834446da9ffa97fa17755cd
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 403}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 22.8s; refs: 52c372ad3de14f9780aff34b796ba6e4, b7df64d105244529a564c10daaa51165, 90692cd1607f42e69661f9d5aa7d6f33, +5 trace refs
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a16d982f11134879b12c91b088b1215b
- **24.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 428}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0bba9d163e0d40b0916d6c318cc05a59
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 442}, {"buttons": [], "duration_ms":; visual=unclear; refs: e60b5c45675b49e28a6940e54372b11c
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 728, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49357bdc5d7c4532ad121a365b52c2e7
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 26.6s; refs: 2d06efdfa9e144f4a8673e5dd7fd4873, 8c8fb15f987c4913bc0162cd7f2d60c4, b5509cd226334f9e9076548105991620, +5 trace refs
- **25.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d8684ddad379489a9bbffaf0df4f5e6f
- **25.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bc79a18170144c959560407fc74bd7af
- **26.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:536; state="success"; refs: 71d9aa984ee74389a0a703a5501b49a1
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 928335a6f3de458cbbf1b48fa1fa99f0
- **27.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 633be91d7b884ca49cc4ab950cdef117
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.8s; refs: 114493dbc5074f32b00e6cc14770f212, d46213ffe66c474fb0ad5ea7eabafdf3, 1253bf7d141c4091b4d8d759e18f2258, +2 trace refs
- **28.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 34ccaca8e2294d0e83277162a2bbbed7
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70971481d5134e40a17b576f0f2b7f32
- **28.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7bb47e91124c4841b51b4a405c9a5c87
- **28.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:568; state="active"; refs: 9fc78c7757f349f8bab3e4c76d6d370b
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6822f4fcd702490f8b296125969d4ea3
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: b84b1fe73d1c4a6085f06ff0c1563470
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: 87ff455887f44a85a95a95c40deaecbc
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 30.0s; refs: 6e3d902f613b4d4194cc8ca4ed4f345b, 4ebb9792d6cd40619516927555c5d115
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 752, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3425de354714bdebdcc17e3e0521121
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1636e27bd01a4bb792ebc7db90962a18
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc801fa7ae9a4ba4843a6d9d32205f1d
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad13e7420a3148f9b5a887b310eb1838
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 742, "y": 444}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa384b5261c646ba944c82691809d25e
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: b674164e7d744679aa9bbee9165cf727
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:672; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 38.4s; refs: 71ff62a6490c472899ba7b43954ead98, 5539e5e55338474bb6ceb37a0167c50b, b4497ce332c94852b5f02ba52c85ea5c, +22 trace refs
- **33.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8e20c1427a1f4a9b93217fc5b0671f4b
- **33.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 64e9c4b8e28245eab55c9ce19bf7f56b
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43c771d7c1074efbaf560523eb949d6a
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e58b05d8b744490aafdaa27df9054c50
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ae73ba89d70407ebfd3fec91560d6e3
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fe4f7a48a724ec8ba8249bf1842a80e
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32656dd40b7f4814b969e5e15eee7b75
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 42.4s; refs: a609792f5deb406d9f605b70d263642d, da887c2aca5c4f889aa7a8e63be941a5, 3a324e3fd6c54beaaf07d1ba524a32c1, +3 trace refs
- **42.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eeccad5de564bb7b6539c5fc217c944
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58b281a74c6c4888baee78aaebd207a0
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 48.4s; refs: 1f8060621b6848c8a177540ec1938272, 41f35faf29214f1bb12c1c2f82788fb2, 984358acbef346868ee55fb2e5d8de97, +22 trace refs
- **43.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3adb028dded845cea90a2fe600cc8a40
- **43.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2721590a2cfd4c9689f68ea6e50740a2
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce030346b537463fae75c67d83612b91
- **49.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4947bc85b88c45ed932c683f5656aa25
- **49.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:988; state="success"; refs: d4a2145f72be41a2a8d8f79af4d0ad69
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f56bd2b769cd4f7f944a0f5404b8f61e
- **49.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: fb9606a7fc5e48b8a6719d7e0423c9a6
- **49.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 570c30e9e97742cea435d216572cd660
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:992; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 50.4s; refs: f49fd8181494411d991f391bb9174dfb, 3fc78d1ec429464db19ec0c0a4bae264, fb31c8bf27e9425691aa2a91f4ea0f5a, +2 trace refs
- **49.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d5ddd261d63420ca66c19626382c6a5
- **50.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1012; state="uncertain"; refs: 9726b238aac649ab8a9f16c2c2812cbf
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: 748ad4d18b414bba8f3f4f900053cf40
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: efe50d4f6ade4efc996648581c5f483b
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38cc9ed73fe542bcadb983e3e96fd940
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: e04c9cd69bf140999ffdc8e4f1fa6ce7
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4c4fb971d94404ea3ff52bc3d5d762e
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29e5ddbc21e443949c41caf99ac3f432
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: f78d0c339410418fb20e52351e1d3538
- **53.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1076; state="active"; refs: dff1c3b7474b4ef5a43a7b93000d145e
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 58.6s; refs: 2f68a0264abc4649b42826296c8f8fef, 27d57fc3bb4c46e5b1e344824ba0c579, ba475d8cf7bc4071a06a503380230206, +22 trace refs
- **54.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 8581d810a21d468198c1eeb7077ba0fb
- **54.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9128eecc6b62460690014df8a1d2b08e
- **58.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 882, "y": 369}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52252e593aa84bc3925ce38bb0ecfc4e
- **59.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 512beef18ee5409586474ad055e394ba
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd3bfa0ffce7409a8b59e4c071b1f297
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 394}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95d37179f5b54845bf7e96e88c8b4517
- **60.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1204; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 876, "y": 394}, {"buttons": ["left"], "d; visual=unclear; refs: 5c4a7a2dcd644f6aa0fc76b3ee7ece51
- **60.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [876, 394], "release_at_end": false, "star; refs: 0a0246b555f84eedb3f8dd6337f68b00
- **60.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f5a39f56d1b400495eece73fa146e16
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 901, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19c9449054fc4092b125536944090f96
- **61.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: a322bf1f397a414c82d58e33bab0d026
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 63.4s; refs: e971edce3d8a4a22ab9329629d9021e9, 286a639201844b6685bf1d25f2b38897, b68e873c79024ec484ab7a6250618769, +2 trace refs
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1276; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3a5fe2b50e53419ab52ae769e84be08b
- **64.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 71d3e539a69447e193ac58d71a084da1
- **64.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 142ada5e0745490783c8b83279f69eaa
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c60cdb3653b643e3bae3e0e1b23f0fbe
- **64.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4ad0479b9ad84787980d6f36d42ecb2e
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1284; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 68.6s; refs: fd372b4da5b74caa9503257128ccbba4, 98104816f6de40ea8f3ee26e79f2bad2, fe7b88034be348eaaf830434a47fd0ff, +20 trace refs
- **64.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e60c77e92ea34d3497f8e8d8c23cb2c2
- **68.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 880, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6bf950d976448f8b9c0b1e7619ac9e9
- **69.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 040895e561984f9aad19f5bd05d326e1
- **70.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 391}, {"buttons": [], "duration_ms":; visual=unclear; refs: 280abcae658a46d7b82cf5f2c05be150
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d83c76913174c0cb8505e1db6b08742
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 409}, {"buttons": [], "duration_ms":; visual=unclear; refs: a5cd8e665ac44b9abd2edc27f0e4dacd
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab6784eda89b4721824067917e47f7be
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 73.4s; refs: eda09fa31ed64bf7a5251894b7d0d3e5, ec0eae43bc3e44aa9f26ced3fa78c700, bc0f39419ddf42d6ae03b36d65147ea4, +2 trace refs
- **73.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1476; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: a4dd371b16274e1080060a30217e467e
- **74.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0cf1157a66f342b7993b4cc372dab5f7
- **74.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cd911a11eb134ea19e6813c2b48e1d44
- **74.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27a12d0ea1434a0ca3f0ec6a650ea2c7
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c471a9fd38ce421c922acf192e265496
- **74.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1484; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 76.8s; refs: 01580fb5379c487db487a3f451d15309, 6cf518bf65ce461b93a70757c63417ef, fb44d70026dd48379bacbfe385a0f8d1, +11 trace refs
- **74.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9066a2a44fbc41b39b42b53a8344811d
- **77.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1540; state="success"; refs: 5788b130d5884bd3991b8d9380af978e
- **77.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1540; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 58e1f6b4785148dd8460fcee264242c3
- **77.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 20ed0fdf07aa457b865d730fc28dff01
- **77.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1544; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 78.0s; refs: e6a9550c62c74512bb03489509cffa31, d8aa86c8e88543628cb1db734e0e8820, 0cc026eb8ea947209c4bc44db257541f, +2 trace refs
- **78.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1564; state="uncertain"; refs: 8aaddd4ec8bb4a0eab8a0e7903ca6e71
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38dc36edfe794ce3bc26dccf06f81b09
- **78.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 420b69be72e8400eac75587a58c8fe1c
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: 132ec7d9e1be4160bcb0bb6ee9c5d6df
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 406}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47f09764e883403fbabc02f3fba3cfe5
- **80.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 410}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45e96a1486194d7f81cb58ef3396efa3
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b6e6ef0ffe347dda16e754c77446c55
- **81.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: be3ddb1ab6b940ef9a88da7e9f10ed86
- **81.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [797, 425], "release_at_end": false, "start_f; refs: 4ec897507b4c487bbcbe694706d0c75f
- **81.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1632; state="active"; refs: 4796e2bfd13b4ff9b110bee25ceed299
- **82.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: abf025dd7b2e46a0885a76834affad11
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 796, "y": 424}, {"buttons": [], "duration_m; visual=unclear; refs: 2f6cf8f9a5204d7d9dc78041c3906cf7
- **82.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73152943c6404d0eb82793f72b70e635
- **82.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 795, "y": 425}, {"buttons": [], "duration_m; visual=unclear; refs: 81ae2266753c458a86ead32274c3731f
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 256a6426814e40b6856c62cfd45c4185
- **83.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc9073fad5f745a6b283ef9b0ec61f07
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbdb028550414d6c99bb2a11b9ca0d13
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7cf8a818db641eb9e2611ac758a3c0b
- **84.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50a1bb67e9064cbc84a9a4f047217ebc
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b69456c910c49aa87db5ecfa8dbfe8d
- **85.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9d97c8fb3c14242a3d607f9eff1921b
- **85.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 749040c1092441ed910b40dd06daafe5
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b4f394859604a409288fb73f00466ab
- **86.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1732; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 519d17d8a26d4bccb58426f005d47f6d
- **86.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 21203a33f391443981015cc5b68deecb
- **86.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6a0a987069a94ac795a6023c58815e38
- **86.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0018e4474a1641378f0d0e11a2a4b36f
- **87.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 935b2e8ad0f7434c98b8b13b15b81d99
- **87.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1740; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 91.4s; refs: 93017039b61d408ca56cabc4ec3f7fb8, cee7b955c4c9493d924b3c33988ccf6d, bc348a943dd0448d958721a0186bae9b, +20 trace refs
- **87.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b4be69efe39b40068fe3717defe68fac
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 94.8s; refs: 692ca88ca82842cdb5e5de8d3ed61698, d3d3698c5f2c4a9f845d0b3eb13fe765, 7fec9f1c8c294e72b75a6f3356819692, +4 trace refs
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bdaf784232ac4882bc7b4f65b0da3cc5
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; refs: a914ec95451645e89135a50a3c1130bd
- **95.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [897, 236], "release_at_end": false, "start_f; refs: 7bd9cd90b1574e908611b1bdf5dc298b
- **95.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 96.4s; refs: db13bfb75bef41b6b04745dd8b45c9af, dbdd779a8dca42f986060a74183bc972, 4f3c3bea49e0421f9ffcda40b0ca4bdb
- **96.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1936; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: f0b8316b1cc54dbb8901a76a45679978
- **97.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 8848f12419554a19a0609dbcb07f450f
- **97.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bad6c84f175447d7ab46042ca52e2fbc
- **97.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bff4f5b0db4e4abb80fab7f6a88f3fbf
- **97.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a42f85d16a241b8ad863dee447d6376
- **97.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1944; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 101.6s; refs: f79bc06a2dda4f74a4ba056ab39184da, ce4ceabee74b46739e6e16e582f90c99, b887ef7926474129927db70f3c9b486f, +20 trace refs
- **97.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c9b1afffd57b4f368f9016d0eef7d21c
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 102.2s; refs: e5f3e21c23e74c4c904e2a0c15705c0d, 29235f9d0fa04b858e69afb64b8abc8e
- **102.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ba95f9f9f94e47ebacaac9c03fe0ece2
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 898, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; refs: 404b2de26f224eddafefbaeeb12e798a
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 902, "y": 236}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 104.2s; refs: 9ffeee8ae1aa41fbbb7b0ea05e3ac362, b6ca5b27bdc8402aae4b8a4a2483d53d
- **104.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 964, "y": 237}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fb1439484df46a99252797bb1b36d7f
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 971, "y": 233}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1adc54b0825b4b429dd4d1c80c2c56ac
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 971, "y": 233}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e68446dc3964720becf7f75d996f84f
- **106.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [971, 233], "release_at_end": false, "star; refs: da0efc3c3c334f3cb9c3720bfa3e7212
- **106.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a1bc20278b884e5fb97e89ce599776d0
- **106.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 953, "y": 234}, {"buttons": ["left"], "d; visual=unclear; refs: 20b4d345d7c54996b8ec071ac885d838
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4418385550664a64b8ec243d338a143d
- **107.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7341b7ed29f74830b70e3da76f590153
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2140; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 925, "y": 237}, {"buttons": ["left"], "d; visual=unclear; refs: 394e7ab7dafe41fa812558392e70d1fd
- **107.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35441757514247f7bc806ee68f71c86b
- **107.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2144; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 109.2s; refs: dc6783d11f044c9496cfb9cd4c395ad2, 75214c31c3de494a9d63cccec1ffed79, a488e8c9a13c49718c781562c969f3d2, +8 trace refs
- **107.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c363f6bdd4f4497c81e64c6b9cc8aa71
- **107.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 488e20f67dfb4a80b7e60ed4d33067fd
- **109.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:2188; state="success"; refs: 715e59073455438cb4c445d45578a89a
- **109.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2188; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2520b345f87f4644b0d20f6e77e39332
- **109.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4da75429ef844cd1ba9fe54d9b98fdbd
- **109.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2192; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 110.4s; refs: 22018c754d9d455190b315eadf90bcd2, 8372f037118448c9aef9e2f83404ded8, d1ce0e461ec647d585044ea87df30ac0, +2 trace refs
- **110.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2212; state="uncertain"; refs: 4f49e89c9c894ff1b714fa0d726eaf64
- **111.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2220, "steps": [{"bu; refs: fac84a99b3a644828a41cbadff6d1354
- **111.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c88670857da240ada2031929d8ac7fdd
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2220; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 812, "y": 252}, {"buttons": ["left"], "d; visual=unclear; refs: c00c01b735a444fa8c795f8a3be7e2a2
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7686f978366c49528b6cbb5c8bebcbc8
- **111.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2224; state="active"; refs: 84de4e0c7a904a099330d1229b222fbd
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2224; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 779, "y": 259}, {"buttons": ["left"], "d; visual=unclear; refs: 947ae2c429734aa3a3339e7860267bd2
- **112.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f48cc6a85f10456993c1d75c3e283e26
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2240; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 751, "y": 265}, {"buttons": ["left"], "d; visual=unclear; refs: 7c35732c355d4d3fa0a3009ef05af2f8
- **112.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58fa5e4a395d4d1b818066cbaccfdc4e
- **112.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 19d2dca393474ee796c6742462b449dc
- **112.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2252; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 766, "y": 261}, {"buttons": ["left"], "d; visual=unclear; refs: 093c8a16b4384903ae35f8741cc8e441
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 985a2b4b9dc24a2184a8ee1a070aa836
- **113.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f1c513b36e6b4669852853895cf25d8a
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2264; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 805, "y": 255}, {"buttons": ["left"], "d; visual=unclear; refs: c9ad08621b3748708a89d8c62068313c
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc87038c152e4d8b8d5769cd89aa2d38
- **113.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b3a0c45b1d1546f6aee82b19100d391f
- **113.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2276; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 849, "y": 252}, {"buttons": ["left"], "d; visual=unclear; refs: ea8598491e5b49b198e9e1d830890b63
- **114.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb4de4899c21432a915476eac8315089
- **114.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 121c8a5d17db4ae2b910ea2dae1c5139
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 877, "y": 252}, {"buttons": ["left"], "d; visual=unclear; refs: d008dfa353834ad288074da68f8f4086
- **114.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47c71bb1cdd74a53a34ef7fb6871b5ca
- **115.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4e998d66aa99491a967fb43a10b9a9e8
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1007, "y": 252}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 116.0s; refs: 59ef8cb1df4b4b6293db8989014d5d4a, 7ef47dcc5ea64f77808b83aee56b9302, ba8df7d5b83c43f8b2f80cb571785be4
- **115.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e0ab04c7ce6b44aea2c6be712af104a6
- **116.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2328; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 6dfd1f61b1a34a218504785e32cbbd71
- **116.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 852b7ad957bf4e8083bccd8b7c6a6bb6
- **116.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cee8bab6edaf4f0baddc9b43e262d9c9
- **116.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a71e4628086e402ba1be0e1ec653c0d4
- **116.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c64936da57b426b92f1f43a2474cf93
- **116.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2336; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 121.2s; refs: f30b3455e29b44c4bfc3ea184a46068a, 8d80b51f17ba401aa77a4dcd4c82df81, 4a5fa1faea714b19ae3d636a16f6799f, +20 trace refs
- **117.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb32bb6ca64c4f5b9fc1f8fccd136a62
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1007, "y": 252}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 122.6s; refs: 33b35527012540deaf6e51cb740b7b63, 1af2166df55a4613ba13531f962ecb69, ebb53eebd3644fc29e11510ebb2b2f4a, +1 trace refs
- **121.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a37e4bc1c4744a27aeb077ce59e124b0
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1011, "y": 252}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3518c15c503a41968d6ec9a3d8e49e7f
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1021, "y": 249}, {"buttons": [], "duration_ms"; visual=unclear; refs: f87a50aedac34e7884d41415d542a8e9
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1021, "y": 249}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 125.0s; refs: 266baf57d0944b2786145235ed08d2dc, ca33cc6096724ee88d254fadbae4786d, ce2e1dae80e849ffb334231265ceac25, +1 trace refs
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1033, "y": 227}, {"buttons": [], "duration_ms"; visual=unclear; refs: a1e8a42ce6cb4b5c9d0e0d98b6c11fca
- **126.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2532; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 131.4s; refs: cc0f99cf190c4ea3bcf810ad1d9ffc8d, 6e568b9c44a04258a7fc34e39a40db82, bb98b3698511448e8f6bddde21496dd1, +22 trace refs
- **126.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 184e229384e24e3b9fd055d2ad3f26bc
- **126.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 276cc0c20785426d8470c67a69d1bd4d
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1067, "y": 150}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7f0b613ecd454826932cde69bea89d3b
- **132.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9c1a55a96e224c80b614177a4ea668ca
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1060, "y": 140}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2749207375b8429b970b6d96f62f873a
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "duration_ms"; visual=unclear; refs: 68249f066bb04743b5ee51c1f9a0ef5d
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4fae37f8147b49cc988bbdc17ffd5127
- **133.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1056, 137], "release_at_end": false, "sta; refs: 6177b95878444f02b274f1c7e9783216
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2672; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "durati; visual=unclear; refs: e30d48ab5e1c4d2f87eff602ab63cad2
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 136.4s; refs: 635f108ca62841c09c95f12f6fe36c59, b7c07818111d493e818863e13d4fc04b, a772fcb32a9941278baac4a102297269, +4 trace refs
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2736; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: c932745861b046029070cda529379402
- **137.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9d85d0864c6e414bb52272d89b779d1f
- **137.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 851546de204846b8932271aa922e40be
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc5dc3491a0a4c01ab7d8405b4fa027d
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1b8abb519b34f659e554b226a11e2e9
- **137.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2744; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 137.6s; refs: aee317610cda45bb9e42a397bf9c5be0, f6c78c6a18304505b11017c13ae0dccb, 5a7e659779754c6f8b18c807ba30e69d
- **137.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 94eaf7b6ec1f488581ebd2cc934efb73
- **137.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:2756; state="success"; refs: 046398db270e40f68fb455d64be7980a
- **137.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2756; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b24f8f09be964780a59068978bfe34c8
- **138.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 927066f6e0254bcbb0f580b084afaf5d
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2760; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 138.8s; refs: bb0b982ebe57482b93acb0354e817bc3, a0863c81ebad4747831de20b51144880, 5543d7bab2bf4abcacf00c6cf60dcdca, +2 trace refs
- **139.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2780; state="uncertain"; refs: 3d81c8d28b0f48c28159c442dbdb2167
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 140.4s; refs: 65549bd51826466da7839e8f3c0ff5d5, f71b160ebf8d45bf95dc5531f0f8d0b8, 68b141a1e04b4a13bbb3d2a735d6b933
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8f6c3de3c28240c38173c5a6f3070622
- **140.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1056, "y": 137}, {"buttons": [], "duration_ms"; visual=unclear; refs: a39ec9e6d2d14d1e8daab237801c313e
- **141.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [1056, 137], "release_at_end": false, "start_; refs: 40974515453a4a6dae1065ad8c89149d
- **141.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 09b6ae4e3961461098c11ba2fb2a0a4c
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1056, "y": 137}, {"buttons": [], "duration_; visual=unclear; refs: 286f66d7e859471e92defff024d9bbc4
- **141.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7df863642bb42dbbb8fd5c247b26544
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1056, "y": 137}, {"buttons": [], "duration_; visual=unclear; refs: fc2cf45d994c469eba171e699f3ead50
- **142.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2852; state="active"; refs: e2c5ddca40894152bb644cfb9b54ab4f
- **143.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 141}, {"buttons": [], "duration_ms"; visual=unclear; refs: 676b91d3d5c448e1b84f919390f75529
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 142}, {"buttons": [], "duration_ms"; visual=unclear; refs: efc79a1996f44cb9a11bb427d1245426
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 142}, {"buttons": [], "duration_ms"; visual=unclear; repeated 10 times through 147.4s; refs: 635fe8979a4747f2a96b6a9ae94dffbe, 48d13f169dca4d58b33091a7bca0a62f, 26d3b2a61dca457f8d2145459d7799f4, +7 trace refs
- **147.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2956; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3ac19f97fae04947a8b98c47c2e226d9
- **148.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ffd31941bd5e47e2aa45b74b2c940983
- **148.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dca603d8a39b42f79933b6ac86a79a6a
- **148.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2960; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d756355a8672412eafee60e79786c82b
- **148.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be13f426b2714b20b391dfe2a78802b5
- **148.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2964; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 152.6s; refs: 79d88f94c4a145089c30d5b49ae0615a, 2c98b4e8fde24477943c34ab4aac7c8f, 75567170e29d4cf4b0c3619fcc71f5ea, +20 trace refs
- **148.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d497856dc6e74844b45a871ae0c1f14e
- **152.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; refs: f9e33e4bbed048d7977be306d5dbf5c5
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6738989d8d894db28c0387787101f900
- **153.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 10 times through 157.6s; refs: 0c23493bc0ca4add9eb41e1cd94242d2, 457b0fddbb1b4166bb4e230eebcec086, a391fb2af9bf4569a1e265a4a51bc70e, +7 trace refs
- **158.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3160; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: bbb78bc44e13419fa251668084b206a9
- **158.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aaef5732cd634aeca6390e61df965b5d
- **158.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 961e9b1050d244648355d89e8a20c820
- **158.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3164; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c911996bb08945fb9fbd54d7db25c85b
- **158.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47a517276b164555be0df9469021be87
- **158.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3168; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 162.8s; refs: 5595faf69cb2401ba107cf2d0eb4cdf3, 6b646b65979c4972ae204c382db497fb, d996473ff3974b7a9a74bb79b4806ac7, +20 trace refs
- **158.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 066d5a91e9f2433c95bb644a8fbffb31
- **163.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 164.6s; refs: 02ea468ae7414bcc85fa53da5a86718b, 610904840f1f43c781a488234f64247f, caf023224e65415b85c643eac91045f9, +2 trace refs
- **163.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3cb90074558d46368a8023056a485f87
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["left"], "x": 1053, "y": 143}, {"buttons": [], "durati; visual=unclear; refs: e255802cfaa44270900cd68333789d22
- **166.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1053, 143], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 097d8014cf6346baaa523961e1bb4e36
- **166.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 167.8s; refs: 44e6d33f995f44dfad39769e38fde514, 4c8360f7130c42859df3161db2b603bb, 0b3a2e2e7bbe424ba59143809f06228d, +1 trace refs
- **168.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3364; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: a59c1ba488c547e4bb9a4b826990311e
- **168.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 170697b8e1ec4715bb3c475f6762ff01
- **168.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bbadef59941f40278da3003e37836abd
- **168.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 64feaf94d94b4b7497cc45539d864043
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cb01cc4ea3fe48159ebc62400e1ea302
- **168.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3372; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 169.0s; refs: 55ad0c9cb9504ecc9eea2d2bbf796a94, fb075a1abc2741f0b58486eab6ca3620, bafd3b40e25544f1b2c34bd93113a841
- **168.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 474a3d23775441ed9dfd092126191b79
- **169.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:3384; state="success"; refs: 52e83f3c360141abbd70eab2b766217f
- **169.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3384; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: beb29be6a2dc49e1aa66a5e0fed34445
- **169.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 2b7eccd82a5c4ae29dcdec2062b49447
- **169.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3388; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 170.2s; refs: 72225befa44b4c1fb582eb960a968b72, ee3b48a6242b4e04b5dd34bc107029ca, f1475234a2e841288b448d9adc96560f, +2 trace refs
- **170.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3408; state="uncertain"; refs: 33ddc8329345486eb0f6ca4e01f64801
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 18 times through 178.6s; refs: ae33fe4daa4f4a619ed35fdb600e7fc9, 739cb61d15e4470ab3d1818df8d6dfe3, 5ea642d2fb90459fb1f36f63b7ffa2f0, +15 trace refs
- **170.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cdeaa739b4f7440698cf32232e0ce3a0
- **173.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3476; state="active"; refs: 96bb7bd63ed94f73987da2d32a532420
- **179.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3580; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: bc34f5da1c52414bb85d39603488d793
- **179.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ab50d963b18a47cb97c8bb61a09245dc
- **179.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6897f809cc9944c18ed3f6f845f288e3
- **179.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6676ca00038749848a47727c76122702
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f14d7be989d344e6bb37efdf3029f766
- **179.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3588; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 183.8s; refs: 07c0b7291ab74b75b7ef6f915ab4fc39, 124501e08137485291d1e0d99515af5b, 28573ea523cf4934888584ef5cbd16d8, +20 trace refs
- **179.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 03ec79f4801f4874a1194b60c18dffcb
- **184.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; refs: 63f883115ddb478c8aaa15a739cbb78f
- **184.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 73319714b0e043c4980179610b124760
- **185.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 1053, "y": 143}, {"buttons": [], "duration; visual=unclear; refs: ffd7e3f1e4034d00bc711899cca35298
- **185.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1053, 143], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 633e35534dd74be79b72175b5b8ffc6e
- **185.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 1053, "y": 143}, {"buttons": [], "duration; visual=unclear; refs: 85a9585f1a314c7a8fe7c00b25270b91
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 188.6s; refs: a92c1a6547314c63bdcb97a5a87295c2, 51a7ae1941bf4b149c957e1d34e43f71, 682b28dcb61a45b2b32c0ad79f848c29, +4 trace refs
- **189.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3780; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: e446cb6fa36441a28d16ec4bab3839a3
- **189.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2beb8e46ea564ac7ab366c8af972d2ff
- **189.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b0f18fef2f1048cda92536e6f110b58e
- **189.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ecf234b6f074279b205bac95314a709
- **189.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c449fe3bf8b5428585ee89b683bd42ab
- **189.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3788; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 193.8s; refs: 0e6733ceef324ccb95db5fc4b3667070, 3595e106354d453bb666db03a7ef6e86, 97b483c36bc24933b7f5aa782f412fd8, +20 trace refs
- **189.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 632f36ec171a455e915022b3723d97ff
- **194.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 195.2s; refs: 4df704a1711f4b3db1b40c12488cb272, 67029996a86341ee9976393459cf218c, e857e5c16b264088b403b84c41201a15, +1 trace refs
- **194.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 11c35e50d7b34660ae9cfd817677be72
- **196.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 1053, "y": 143}, {"buttons": [], "durati; visual=unclear; refs: 9fef2f880ec944ae9055253b1493437c
- **196.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1053, 143], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 1c8b671f306e4c11b43a7297fc0c2226
- **196.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 90f7b72ff87c4324a8758e69ab0b97d1
- **196.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 198.0s; refs: 8097a521cc5c477b98a422b07af72140, 0fad19a488a148f1baf887d571cc5adb, 2a0453f6bba84d0182118f1bdb6fe88e, +1 trace refs
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c0f18bf455947cd90223d8e57da9177
- **198.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:3968; state="success"; refs: 554dd3079e6d4715a99d65b6b9a4b06b
- **198.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3968; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: baf1e9e5bf6947a989b672ee7cf34e1f
- **198.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4b6bbdd468164f59a6124897fae99f46
- **198.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6c0b7b8ccb7e47c8bc26b8eb6590057b
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3972; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 199.4s; refs: c188fef846434bb199c5704432619062, 388492a14bdf4f66ae1f5d5d371b0b08, 5e14d4b0c93840719c16bd6c853c9a88, +2 trace refs
- **198.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c35780792bc54ce29785045bf1f35009
- **199.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3992; state="uncertain"; refs: f7352204a0da4c7b8c228e0cd9bd3108
- **199.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 201.8s; refs: 4c60e8fd90264d8d860d7f2868175440, 2ef0c0ef50f0466a92792b8cd11a6396, a2bec0e5c4784208a146d07994290e9c, +1 trace refs
- **200.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7629eed8cf194b48b1dec09610885a48
- **200.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4000; state="active"; refs: 13981db2f10e4e0485adbcb1fa93a24a
- **202.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4044; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 3d66942a64e34a2d862ca28651245c44
- **202.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c53acc42c6154dc68c06a34b498ef2fc
- **202.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c9e4f995cc8940f1891348ff1f3ac1ca
- **202.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ded4c2c007ee4018a192adc92aab9a4d
- **202.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9437ca5f4a714e74a3aa84f92fb2d7ea
- **202.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4052; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 207.0s; refs: 31f96c3f8af443f6a69de3769c99cdc9, 7f60da0fc32b4ce09b58935f4613ecdc, 3deddb3faa824c7ab12009b94aeed1c1, +20 trace refs
- **202.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 04c92ce9038e45ba83117702b1736bca
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3e755109705043acb618062e5cc05a50
- **207.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4ba8e4de1de14a23a8b8cc6aaf44d97f
- **208.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 1053, "y": 143}, {"buttons": [], "durati; visual=unclear; refs: 408346842a1f4d4e909b33295f689a0a
- **208.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1053, 143], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 6584441d6e1d4a03843bb24bc002da0b
- **208.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 9 times through 212.0s; refs: a1f2e226e53f47fb881d91031e17614d, d0456bb09e8d41048f62d3fdcff67c2a, 6ad0330314594cfa80f714f80e6594a7, +6 trace refs
- **212.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4248; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 39a56367d5674150a4202c89ae1d24e8
- **212.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1cfa391aa29b49e99b4d25e1c9c5ea3a
- **212.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 609b0c3fbcd542c59113eafd61a70831
- **212.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a468c63bdfc24bdda443520f6a0409a5
- **212.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9309180e45246a3b6c8ce0a1ae087f5
- **212.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4256; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 213.6s; refs: 1416f08618fb4687837b8aa267d90d3c, 96cd6d4e18f8459c993660b28eb97b57, 3843031b081b46b8bb1e6dbb2eec8ac1, +2 trace refs
- **213.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a22ec07b3a1340148cddf887a3ddad45
- **213.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 10 times through 218.4s; refs: 876477c2404947d9a10efded34d1988c, 6ad905c86083474aa544967095e96529, eec484286469458eb2d66e0e15173ac5, +7 trace refs
- **214.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 076cff89dfab450fbd0da575494f88ca
- **218.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4376; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d3909e33fbd34d049f793b905600e5af
- **219.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 58242431d1e04c8e99393b03fe818962
- **219.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 62cac483575447229f1d722a8d24ddcf
- **219.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7039e2f8634e434595ebf14523cfb98f
- **219.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0bd8382db4b48759d8acc92e58a2785
- **219.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4384; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 223.6s; refs: 307adfc5a0d74530b6087f090f55d965, fcbad80a75884750916f53588a619f79, 6bab167e80204c6fbe29dbe7446ba8e2, +20 trace refs
- **219.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2a72a2da24194856a897e8198576daa2
- **223.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1053, "y": 143}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 224.2s; refs: 35e32f12049047a8838ee20541ec3c07, f6201998bfa34339a5da330a23f5e3ac
- **224.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 297881f3a45e4d04a81a7d05a67adf92
- **224.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:4492; state="success"; refs: 11c407fe1fa94fc9b47f6b3e8e60dcad
- **224.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4492; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 7bdbda032f2e4f2f96fa31f619faeb81
- **224.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4496; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 376 times through 299.8s; refs: 99001ebbe0d9414cbd4957aeeebf5ccc, a14f0f506c4044fe90ae4ee2fdefdbeb, 696802538c5c46a7ab781f2fc80ed55a, +373 trace refs
- **225.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b767c12c20d4bd7a81c2a94f6685561
- **394.81s | G4** Inputs released during interruption; refs: d35834987ece44bca07f42f8a12748f0

### cavebots — lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: e94b605751f2405c8d0bed6f2450c6ad
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 2.8s; refs: 29af6d97e69743c4bda8eeb9cd8c4034, c53723045eca47d0b92486e7b0d1c432, a381c94d1aef41e6843babfdebf5a59e, +4 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 22c8859d0ef0483cb9a2606155697496
- **3.20s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:64; state="active"; refs: 41c1d9a875ea4d408307736990e2b697
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:64; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 2ff01e6433f34e2eac39d2468c1db7a3
- **3.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 333589933ef54a2aa35f41a0d86f90b4
- **3.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e10593608a7645ed8c28e049292f52f4
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cb2dfa5bd97e4e4fb1116bb07b206663
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1693ab72d1d1410dab81ce4c14df984f
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ac4ae01d93d54f618711427188d51ea8
- **3.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 76}; refs: 7e79556c688e42509d213d4e17a5c4be
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b726a3cd128444e8afbdaa22a08cf6c
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a73ea74011294355ae3ee303089eb98d
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9bdef9b9406040829a2ae31d2029ffbf
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 465189b1fe104ffa98a67e170dd6965c
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33881286c09b463caf000987531517aa
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 744653f3580241268ea5be43fedb7c88
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 377148d373704c71886ee95755a9b73f
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b1952bfb8a89487f804db37eee6e4f5e
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fec7d54a681740d19cd11a06804ab71a
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09a852e0cba24bc084f31ca1192ad232
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: affb824bc8d14bf59f4472909f1973f8
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:96; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.0s; refs: 85d356a28c8e4d788b450bd080d6a2b8, be60c5dc51454cd68354b1f843546d7a
- **5.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 11d82218f0d44c81804517d20f2f2c59
- **5.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f3e801a107f349f2b4aba9eafd596a30
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 7.6s; refs: af6c194384c04d0abb94e5569f7e7700, 19c3b9542f774b7cbba1ba6a6cd5829f, 69d081aa350747bd88f6cd24ff8995b0, +4 trace refs
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 36b197f294e448c9ac0f4ef4c4b5d93b
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:180; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": ["right"], ; visual=unclear; refs: 603b0741fc59426283cba63ecfb62772
- **9.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [800, 335], "release_at_end": false, "sta; refs: 88fa2fcbb6ec492d9840ec7d0f6b8860
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 9.8s; refs: 8dfafad3760141b2886157d0458ad9d7, dff485ce1e55465aaa8bab950ae11e65
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 93d46925329048c3ba5a01d53dd6317c
- **10.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 208}; refs: e65a090585c24c60944847a0fe27f479
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 363096aa5b0141ffa827d0e631f9f7d2
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6803860e36944ec9b11182e9dbc11238
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 11.4s; refs: 9ecbfc1425c2472d9482e7f612616472, dc87513aebaf456cb09ed0dae2c88b6f, 0f399ac5c2dc4920bc2961cfff881690
- **11.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: aa6bbdf4069b4ebda96172c39cd0c944
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 337}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ec2a3e9c89e4aed9167ebbe65e391f8
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: acbdc870585d4462a765f85857f06dde
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfce889506d6438b9b303405e4637ba5
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8e898004ffe4aa8bea87a936dd4422f
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7665c7df95584b86afbb9834bd85f44c
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5e2af48317b44f5c8b2e569334e8025b
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28987b1b10b0460fb90be1f143fe2b58
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c7057ad2d0245fa9ac668dee9d2ede0
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:316; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 3e49649f0df541718e039a7d2ec290e1
- **16.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 30ed0852e9314606b6fea8976aa0348b
- **16.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 947b636bf29740e29c2284960d23ba33
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b714888706fc46b2a8f5525c8dfd5468
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: deac5b2c34244eaa8fa34a88cd67fe72
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.2s; refs: d026ccb7e12c4e0fbc09951256ae7fd1, e450d60f02674c7a98932c5ef97faf20
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b0c0faa2e156433aaf9e24f51bd7ef6d
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: a33ab6a846384de099c92627b9530958
- **18.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [812, 345], "release_at_end": false, "star; refs: 8e5ad4495a8342999fbb90e7546ab1b7
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:360; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": ["left"], "d; visual=unclear; refs: 60cf709fd1b14cfe9b72556e3704573c
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 345}, {"buttons": [], "duration_ms":; visual=unclear; refs: d89da2a708ba480b8cb74e0fca4d526e
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: d5f10277023c4d5781e815c2c76909a8
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 334}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbd7bdee02804d478e763d61e363992c
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ac4ee0b10d14491bb8822f3fcbf0810
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 325ee460117942cd9091580c564f269b
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 817, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2480c7741c964978a56cab80b308d3e9
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; repeated 2 times through 21.4s; refs: 1bf2000b7e894f76865aba66a810a598, bec881524e5045b1b1db3a0d4c807ada
- **21.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 428}; refs: 1b88fd937e07469599cb6ff912b8170e
- **21.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 513e513d199542a988fc3f981098f61a
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9da23359970d4d4d83eb03319bec8e4b
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:432; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d1ec406268f4095b9ca708a78db3a27
- **21.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71d6058c2f634c2bbabe939a9540505a
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 83d023e508c24d20be2bd807c1a53b9e
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a3cea156e4347baa5cdd05ba3dce9bf
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a74cd40c04443a4a5f58d457aecab25
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 325}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6ef41022c7f4a338557965ca08942fe
- **24.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2513d97b197f45828283abec93e934fe
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 955ad4c9afc64ea2a39637860638e082
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 327a5f65835740f395af11c6690664e4
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 835738fae189426a8d2f23110999e7bc
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 328}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cc0a148148648c39dda21075aae1b42
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 328}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3544aec4bba04e4d9ac942d41487680f
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:536; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 27.0s; refs: f4ca189e76ae4ddc85560136635695e7, 176bf6b4f1654babad958adba82a3646
- **27.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3e02550ffc564f59baae929a91ea7339
- **27.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7814ab5150bc4643a47a7eab72f9d74b
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e5234acbd4a24bfb8485128f3a1d7c62
- **27.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 548}; refs: 10dbcd862092410ba4680e7c9429ca21
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df3a04fcfc2a46938bbc2295eabe5376
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3be4a0a8d44d4d048632cd6033b35af2
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a86e64e3c36b4de0b8f644edac568442
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8168e65baafa4330a09d54d8008094e9
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7e0066b483b4130aa2bd59d52bc8ed9
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23bc9a13a41c4821a958b4b69649ff3a
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49d695e1cdc1422b916be61c04560281
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 17c2ae0fced241eabfc93f1685954df0
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a45dbb8f366547cca3c8cd37ca8ddbe2
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cd07eab1b154a6eb298bd8a793b850b
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fddd69ad85c041c8a64307c36962dff5
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:568; action={"params": {"hold_ms": 50, "key": "e"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 28.6s; refs: 43d39ec9a36b4d6382f659780d6f9faa, f90dfbaef68047098989a2c2600a2eea
- **28.60s | G4** Physical input dispatched: e; action={"action": "press_key", "duration": 0.05, "key": "e"}; refs: 4c230279cb5a4a999c2943a72480c3cf
- **28.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 447481d120b24fd2a6b065f3ff9cc42d
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 27fa20eb67a44aab97a31ea8fb9a7150
- **29.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["e"], "start_frame": 580}; refs: 301fb32829cb4ef59029d353311836a7
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4abd53d7e9834f52a35496c0b703a712
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6b0839476744560a08c45cf5134f751
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28e3acca3b814e239eb7dca9d67573d1
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 6b5be95fb08f42a8a0121f1ad0dba149
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99f5ffa0b2bd46dd9dc952205a33bd9d
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01e0d6a0fae94a3a99a0df2790db3943
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a12b4adf74346668eae85e7665aa64d
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3ade71de5b6e419bbae5d46744ace3dd
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87b1af1f24104b3c9d378c2047f9583a
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aaf903cd24a14ba9bf521490ba5845f0
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ae7f2daaf2144dfd8502adbd3ad6a9f4
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:600; action={"params": {"hold_ms": 50, "key": "q"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 30.2s; refs: a45128488d704bc8bbd75440a67e9ec9, 087f54cb421349559ca83ee33225a22b
- **30.20s | G4** Physical input dispatched: q; action={"action": "press_key", "duration": 0.05, "key": "q"}; refs: b19030e3870e4f46971e0e7e95229c07
- **30.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5ef4efe46e274d3994931463d448e3c3
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5b4380ea707a482683aa749e2597f306
- **30.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["q"], "start_frame": 612}; refs: edd2f50dbbd345389a35ae3431c747c2
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 546c0071f11f4b2985f283a577a7190f
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd4db8b0e55c496fa36fcf1518e0ccde
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49faa2841c8942fc837b8c8e088dd6a8
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5c0edc3658d14d1cb8fa52f935f47d7d
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b134194abc7e42a6a1006d2de90c3bd9
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78a7e08b441f4dc6996d2ff15fd19500
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1f3e1d300a4488d800285f3b9ae85f6
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 75598960970d4c3786fe2a74dcfd9ee1
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08b72e063a76467991019c95bbad725e
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bba100bb0b7421c9d6251fdb4c936b3
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 293fc28ea33341de97790301b951b29b
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:632; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 490cc9dfbf7349b4b2ac2dd4185f8032
- **31.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: c9453c2f353f46fc8dc195cebd9f4295
- **31.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3a19c3f0189e4a53934c76350bd0a806
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 334}, {"buttons": [], "duration_ms":; visual=unclear; refs: f48230ba77734a10a8365f4f29a18f13
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c65c9ca8bf8742b29dbb56b8a806df28
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 336}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0641b357bba34bc89a75b55ba11c666a
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 338}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bf94f74a74a45d5b626e511d28394fa
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; refs: 569754ae6f7b4ad499ccf1f5761e3d9f
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 342}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 34.0s; refs: 218fb76f2d9f421e89899b400954508a, 5a6e9e98697149c0bb255a5139aed4f7
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 342}, {"buttons": ["left"], "duratio; visual=unclear; refs: 667b7cf2046741ba97ab8a682c051f6a
- **35.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [760, 342], "release_at_end": false, "star; refs: 8230bac10ef34e0ebf4ddb4b80910814
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: c84a2c783d434e57ba0c5e8ff3e14c3f
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: b966343ed4e641cea6d0f0313b98430d
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 37.0s; refs: d22915cefafb4964853d7bf2c09acd00, 29726d203b3d41dba42fe7e400a7701a
- **37.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["r"], "start_frame": 740}; refs: 7b43a95d92c349d294180a8af6473f86
- **37.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 7e99d96f82fd49c49baf1f80108b65b5
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0122fc1ef42745e8b23c4d0509ae17e0
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1e46d8589c044289b4d51c8ca779d8fa
- **37.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cca467d99fc4fd89492a24d81d3f962
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e01299c5135d4c39b71219c774fb88e7
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4cf0452ee78c49fa882c37cd9cbf2dc9
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4b6e45fa123040889e26553d051efc11
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3aa140d39db245e8935d3818558f245c
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:756; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 38.0s; refs: c1492eedba634571b7b2f5846746292e, 398bc6cff116442d9570796577afd217
- **38.00s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 2a3f604203f94f84a5d6de9ff1c48bb2
- **38.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4328e3335423443ea7d04ccb8f3b9e29
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 572dba4bd9064c6e9af6b8649f4eae67
- **38.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 768}; refs: 1b6f11d82e01490cb2011b965de09845
- **38.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c8059eee9d640ae9301be6a255e9ff2
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 01996913b58342eb8e4d4e4439d72b23
- **38.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6871781f06f54ba69840a7949d661a13
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 9837e194604a4e8f837ed8445c1ebaad
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21cf25707d634f608e6914a83a8c054d
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c705908b1e444238b9632bef3426bfd2
- **39.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c976a25bbbd436d8fe982750837958a
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 15a84f380cad434885c846d309ca1f39
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fafc761174f2431e9c7bbadc9d30634d
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3770eceac4b548f1873a21b7ede69486
- **39.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6a6a1e2d3ae74b1f86226cf8498bb7a0
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:788; action={"params": {"button": "left", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 39.6s; refs: 153ec4478cd349f09e065ebeab9de4af, dd5ea013cc3b4a2cbd5ebfc6b7976424
- **39.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 5cb51d587d5b4986a205169707e35b5b
- **39.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77345d02c4884a25bac8b9d598431b29
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:796; action={"params": {"button": "left", "x": 800, "y": 338}, "tool": "click"}; visual=unclear; repeated 2 times through 40.0s; refs: c4cdf163488348d58676d2735ffdb823, 686927e4ea694d1e970f89f8d1113578
- **40.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:804; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 2 times through 40.4s; refs: 45bb585f5879449c862f428582e9b55d, 8b8b30b3d0394d0a87ebab12042a5a80
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:812; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; repeated 2 times through 40.8s; refs: 0a957df72f7c4efc9178886a7dd8ce7a, 51fd1c94b47641868ba3f6a475156b3f
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:820; action={"params": {"button": "left", "x": 800, "y": 765}, "tool": "click"}; visual=unclear; repeated 2 times through 41.2s; refs: 2e33e88b9e684fbdbcd7813176bc2d0e, 84b09039e741497a8f1b61106823a0cc
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:828; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 450, "y2": 450}, "tool": "drag"}; visual=unclear; repeated 2 times through 41.6s; refs: 17c20450372b401cae4af4bd21534ba3, 9a0395d79e7e485fa35ab091eb23e21e
- **41.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 450.0}; refs: 6f176df4864a48c29fd04614f1b2e55c
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 066ebe5e3ef24b529b515756499b09c9
- **42.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ea921aad25544ef49d868f0b4ecaef15
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f7453bfd0fb4d23af93b8f950f75457
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb88fe655dc440c9b23670f051e69df9
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94e630c6f4dd44d28488f8bb1f278278
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9740cd8f95d466db40acc1951da8ebe
- **44.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50539c7f28e34472b901e671fed0f771
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: af1619a8a3ed442f92a8536d85e598e2
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5aa383a463b34f72949896ca277c928e
- **45.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a1c1ebc2ff545d3b317904819fce813
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 33f7e10caa2a46b982a434e7030c8f77
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10652b860bff4ba9b02d5e002dd13846
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:936; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.0s; refs: 121c6b9a19c64ae0af57561510801da8, fd1cf103fb354ad4ba75f7fe90d63323
- **47.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: 60fa2f670bef4c4eb525a0f051eea2f2
- **47.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c963a7e21cdf40e996e6f36b1c1f4659
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:944; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.4s; refs: 627db02606df4996aa98bcf6ce2fbb32, 8186f6689cb347afaf78b32b08540455
- **47.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:952; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.8s; refs: e814733d7f954561afa31657c6de7795, b4ef0d6962a04ddd90161dd7a65f4f65
- **48.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:960; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 2 times through 48.2s; refs: 84818d9099d94d75bbc801c95ea9d50d, 1f211302503649f686039f40c27be745
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:968; action={"params": {"button": "right", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 48.6s; refs: 5d9b35e9871f4b31a303df70edc2f891, 410d508483e44ea0a60a050d7bf2e864
- **48.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: fce5a533d24341b180688029c8bed19e
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:976; action={"params": {"x": 800, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 49.0s; refs: de5451d3c9ea474887a733c0f9ba483d, 723c92b745e4454a86a6fee47bf44c1f
- **49.00s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 648b0bf299494697a1fa97f2ee35f9d6
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:984; action={"params": {"x": 400, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 49.4s; refs: 0511e7df7290494d8b1827d17f2a0937, 0347fed138744fc9b4f5fe627a89ab78
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:992; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 49.8s; refs: 9343bed90b804f72be8f7be779565dea, d37a610cf00d46e688cb7ff111ca3f65
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1000; action={"params": {"x": 800, "y": 225}, "tool": "move"}; visual=unclear; repeated 2 times through 50.2s; refs: f774644244fd49f28190d0dbc0ba0904, 47d1899873284e3eb27ae5d206a1eec2
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1008; action={"params": {"x": 800, "y": 675}, "tool": "move"}; visual=unclear; repeated 7 times through 51.6s; refs: 5a79e41da03f41d888c9783265274f40, 1d2d23929b0b4dc9ad8e90dd082e3a66, d67e12f162a64d3c8cdcf4f8117e91c8, +4 trace refs
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1affca7c1434688ae470cae022a96f2
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6829bfa8da4443459a90dffca00ceb69
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1056; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 790, "y": 675}, {"buttons": ["left"], "d; visual=unclear; refs: 477a57e0ea164719a5868aba8c32351a
- **53.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [790, 675], "release_at_end": false, "star; refs: 761793d1f9154cfb8ff8784256c50d6f
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ad1cfb24e5948c0857c4997194490de
- **53.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70fa23b7cfa54ec89462941bf0eaeca6
- **54.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47e45388d637457eba7a6a304cbb341d
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34ea1a841ef54b18bd3640a76dcd4abb
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd2b7b6287d148bbab61287cbf6c62a3
- **55.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e2b04b361cc46dea48af6a658220f3a
- **56.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 629}, {"buttons": [], "duration_ms":; visual=unclear; refs: cce1ccc98f6a480da4081b589504a126
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 624}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8f6dbf5c07b4dd6b8ddeb987d33d263
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1144; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 62.0s; refs: 4ccfaaf4f16942f99e62e5de5b2f205a, b77934e5a3c5490c8974782fb6a51300, d6e41771e771414ba6b1387cd4f493a5, +22 trace refs
- **57.40s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 3cf8e7d4ed0843fd82823b514de77770
- **57.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2b0ba6d68f1343b2971801c010bb7ad4
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: c121ad6ac32846f381997bb1d14670b5
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 428d3a730a6f4fdcabcde9cc77444660
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 597}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76c2a55ea3a043cc8a099f587f808bc9
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 592}, {"buttons": [], "duration_ms":; visual=unclear; refs: faa570d96dbf4c0399565fc97b6ffe5e
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9e46601dfd54ae0aa61d720218e668d
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: 493ccee0b25641cb8a1ab92963e9d65e
- **65.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [769, 590], "release_at_end": false, "star; refs: 37baca868255487f993a7642a825d7b5
- **65.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a13fa3b228544867974d849cc6c43b87
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 66.2s; refs: 90313405a9914537a59473aa7836a22c, 35819f7bdd6d454cb4910cd7d3792f92
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 025c12ba9a704bd28a8f0a733543c0de
- **67.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 0542338ba1db442097d16d38a1e0de7a
- **67.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 1348}; refs: 02e63e99e97f4f0998fbe525c6137aa6
- **67.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5141339906a2472081c983edc4a57910
- **67.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b927a7242c4743d285c4499c7deaf084
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1352; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 769, "y": 590}, {"buttons": ["right"], ; visual=unclear; refs: cab3ee939472480a8d393076355950bb
- **68.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [769, 590], "release_at_end": false, "sta; refs: 0422ff101aed47cf8c383b6cc892fd06
- **68.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0cf9e52f7cb447caab7cc7ef7cf683d8
- **68.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 69.2s; refs: 6d69ed080b164ec5a56bd910b791894b, 2284e9c79434451294db4e7b19a8a823, 78dd46fea98f4a8ca49518d617114db1, +1 trace refs
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21dd9c3433dc4a4e94aae80332a691c2
- **70.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5519dd9b421b47878cdfdfb740eeefaa
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43764597d1dd46079aa44b66aa12d5a4
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfe2ba9e0e9047f2942b5f880cbf443e
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0837ab8a1a8b43399d0896a99b49bd9c
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 72.8s; refs: e8727aa4dd9f44b1a902ca58cff47155, 0413cfe813f14f5c8edbc11c79f49437
- **72.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1456}; refs: 8fcf868775324948940659ef3f3259c4
- **72.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 298fb056f3f24c278e2814139a39abbf
- **73.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b206e8432b742f7b07b0626a7c2b3ab
- **73.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd209209ca094bd7a6a8ba55909cc793
- **73.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [706, 588], "release_at_end": false, "star; refs: 64d6a5db915c4c79bff74128aab8d73f
- **73.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a21d206a21c0422bb16b2812486edcac
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1476; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 710, "y": 580}, {"buttons": ["left"], "d; visual=unclear; refs: ac2a28f986ad45c789f837394508607f
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee2b59d8d2ec41c3b37f2adb947cf8fe
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: bda54f57d6174450b6bef400e5b5e988
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6891d206f5514872af0798dc9de1cafd
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: a49e99722e794db393cd0ba29b6489c9
- **75.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb358019bb604ff78ba2de73870cd791
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 304a61a93d5d412c9653c78038f1d409
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 735, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 344c0c257d3f4afa8850803c148bf39f
- **76.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee5d75b98bba48ceb0ecd1a4cc3fbeda
- **77.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5172377c7c8c48e1947cd90319725f7b
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 723, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bc83ecc960e4fbc851b48054038d1ff
- **78.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1568; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 25 times through 83.2s; refs: ff5c4569e20b498189a1e9b1b9788124, 94b4479cf1e140bc9f51e14cab823e7f, d50abe89340645c399f59596f94875e6, +22 trace refs
- **78.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: f26b5b2346fc4b389b0c94198096448c
- **78.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 62e08dc788e248d092ddc7882627a031
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0082624257d477eb3051dee1fefe0a6
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3555f56630c14c3e9efafd8cffabdbda
- **84.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4318b2c4c916404a81a47bef638ae82b
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d6eacd66fa6411282272f017d4dbbb2
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbda41a68f5c40b0bdd82def9d3c32c6
- **86.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09865fee7bd14c66bd7aefa1fc0b44ae
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: 846a5a9636fb4a55a8127f577148f089
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34fd0f547ec340efa43e2a50925cdb10
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 700, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94204a3c562f4b659bef551b9ecb0f87
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5081c2a9903f4b768d38cfb732f162bf
- **88.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1776; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 25 times through 93.6s; refs: 0319f2d51fb74ce19c0967288a298d4e, 0c90bfe153c74e92ba66e977a1b6f731, 8b2aa0aeb80b48289b7d8a5f63c5504b, +22 trace refs
- **89.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 765.0}; refs: 512af98d0c544ec6bf7b70ac09aace0e
- **89.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4b5562079e35412c98a97b4af9488778
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 764}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95d44c4cece34c798e9d7b10276f1cf0
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 63df1ad92f5c4e519dbc06046ba68b56
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 759}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32e3da53b551493991e801f95c047a2a
- **95.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 757}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a71ded23557478d9d9528f28b14cfc3
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 756}, {"buttons": [], "duration_ms":; visual=unclear; refs: db6af4fd61a7456598565329667ec34e
- **96.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 748}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b78cc12673b4bc8882b6d9cdf83bab3
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1948; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 829, "y": 694}, {"buttons": ["left"], "d; visual=unclear; refs: ad68029fa44944b4befbfb6992a2471e
- **97.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [837, 617], "release_at_end": false, "star; refs: 5b09a2cffb144644bcde593eb7fcca8c
- **98.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 688a8215f81f46488fdcae88a0e11299
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1960; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 828, "y": 680}, {"buttons": ["left"], "d; visual=unclear; refs: bcc7c42c84dc4db48a0474f7df62759e
- **98.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87c8f689473d48c5a04d348f62c37ab5
- **98.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f55ba8837f5248db840cab27dbf44c82
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 828, "y": 668}, {"buttons": ["left"], "d; visual=unclear; refs: 07212c1a11dc4877b347b39787242577
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03fff63ab8014519a5283f76e5ce5b74
- **98.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1976; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 99.2s; refs: 711c266619664d63baa6992a71286471, a38500a7d97b4f2d8945f91f01dbe25e, f4a7491e844a48308fb5a1ac4662e90d
- **99.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: fcb4e31e81db484ab8542d9c277bf6a6
- **99.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ba600a88a139495893a1aa17fade0241
- **99.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 1996, "steps": [{"bu; refs: 7312849a2fbd4c22b359023f20cf77d0
- **99.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 81292ed8d74645ed9eca3eb930a48211
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1996; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 806, "y": 641}, {"buttons": ["left"], "d; visual=unclear; refs: 83bd8d602a6c4fb0bb31ca0436622502
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ae31f0681d074d27b6f0b1da0b420468
- **100.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6161fcc3f75749d8b6c722fd8c111b12
- **100.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2008; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 784, "y": 627}, {"buttons": ["left"], "d; visual=unclear; refs: 314cdc86ec9a4cbf895f2aa255c311cc
- **100.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2a5d506516154a17b948949b61acdcf6
- **101.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c70185b6d800479ba9e2dcc1faaad85d
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2020; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 796, "y": 613}, {"buttons": ["left"], "d; visual=unclear; refs: ee74b194b11b41139e17b282660744c0
- **101.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 04488b0520de4996bfbaec81ffb0f90e
- **101.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 367706e2ae8940abb47537dd715d1617
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2032; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 796, "y": 613}, {"buttons": ["left"], "d; visual=unclear; refs: bb253e3261734f79b150ee4c6a5b794e
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19dd967dbba2485a9fbf368164cc616b
- **102.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f29605e01db547eda3b7f444cfdb77ab
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 757, "y": 613}, {"buttons": ["left"], "d; visual=unclear; refs: fdd88ed60422400f80a3713099673d2c
- **102.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9affb634a73449da96d697e5ee51da98
- **102.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 36d1b85e12e1463daabdd131dc7a0cb3
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2056; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 756, "y": 599}, {"buttons": ["left"], "d; visual=unclear; refs: 21cc594c9dcd47e3b00e07c580591c24
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8469dcc3a1644a49544c7388ad20318
- **103.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fa3d2acd1bee446fa80cc2bfe46c1f35
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2068; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 595}, {"buttons": ["left"], "d; visual=unclear; refs: b988e658c7cd48859c00bbb5957c2cb5
- **103.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4ed1fe3674b4a848e66d583883b2b04
- **104.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3b930955100841bd9b98452708d20e2e
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2080; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 730, "y": 600}, {"buttons": ["left"], "d; visual=unclear; refs: 372a6ba7993849a7944bf563a8bed288
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c887a548404445aabcdba15a4b1b5e6e
- **104.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 769a0bac4b0e49869fe528a39f9271b6
- **104.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2092; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 724, "y": 600}, {"buttons": ["left"], "d; visual=unclear; refs: 3c43fd2172a84a39822b6cff1ddc99eb
- **104.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a8bc00a163346f08a0c52db4f53b170
- **104.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2096; action={"params": {"x": 400, "y": 450}, "tool": "move"}; visual=unclear; repeated 25 times through 109.6s; refs: 2db055ea85a54acda9d57cbdb8a657b1, 2b93ff777fa54c009075480716157033, 71684cf071e146f28c5595e7f1bfdc7e, +22 trace refs
- **105.00s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 400.0, "y": 450.0}; refs: 51086c45d3db43eface3aa8967dcf870
- **105.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1fb2a4d226084aaf805cd6fd4f2eabaa
- **110.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2204, "steps": [{"bu; refs: 16fab87e64114a3d8990afcb45360bbe
- **110.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0e19cdc0c1a2410f9feb8906bffce0f4
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 111.8s; refs: 3a1e8c49a597444ba8770c8eb787c95a, 4170bb3d4fed417190b16bb8d7d66595, 7858fc839a0d476f9dee5c43d0b14104, +1 trace refs
- **111.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9ab102632e4d4c8484f8f0fb2fee592c
- **112.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["v"], "x": 692, "y": 590}, {"buttons": [], "duration_m; visual=unclear; refs: e8fee210cc0947d4b63e8df0156fe028
- **112.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["v"], "mouse_endpoint": [684, 543], "release_at_end": false, "start_f; refs: 5f32638281c84973b7bbf8a6dd40a4f9
- **113.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7935d8e4879f4cbb90572fa8f2b5ef74
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["v"], "x": 690, "y": 584}, {"buttons": [], "duration_m; visual=unclear; refs: 9f7551e6d4804997a553cf102cefbeab
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a89de68f7a545db8dae0ea19f001112
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bd66f3ae17446f8b78a152046b34f71
- **113.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd901d3276044e57b76eeac058028514
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2a035b23eaa4ad99fa4bd4beea192ce
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bfc7839436441dc83541ffffc9bc9db
- **115.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 115.2s; refs: 064a1e605e1c451a8d75f0c71380697b, 15c96c1d659f48b3872af15592919a36
- **115.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["e"], "start_frame": 2304}; refs: 2853e58efcca4bc8805807bcfdb74d77
- **115.20s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: a10502290aaa46eeb9f1fe12842c1e01
- **115.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b523aa541a6b4646928665992504a9e8
- **115.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3f5059c4799489b85847b125f7d9c4c
- **115.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 045b582f7df3486db2bfd2c4f6fb94ca
- **115.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 08ca8115faf840a7852ab3b40e3b4ad7
- **115.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6db80fc0fe343118d2aff27202255ba
- **115.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f378a3db7524de9a6c4b4e373cb62e2
- **116.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c923ac46057457bb29d05991916692c
- **116.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2320; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 20 times through 119.8s; refs: 879c625642cc462fa0ff2ebe4134961e, 90aee363c9094cf996525e41d08aee8f, e127eef9dbe14483893e0c89a974f2dc, +17 trace refs
- **116.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 562.5}; refs: c06ed9f263aa4ba3bd76b082140b6009
- **116.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dbd79425c84a498cb664b711fbb85a98
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: f66bfa88a4fa4c22b7d80f1b605313d6
- **120.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a6ac3f16e8eb4b899564ea3e97ad508f
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77c9341169c546a0a06d4e626eb48417
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2424; action={"params": {"dy": -1, "x": 690, "y": 505}, "tool": "scroll"}; visual=unclear; refs: 9d4644b57fd1430181cdc4fd6cdf8ed3
- **121.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [690, 505], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 1cdfcb972ef94ff7b7d2a0b25c9f7d1a
- **121.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 36245c21294442f3852017cd83bbb9d7
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2428; action={"params": {"dy": -1, "x": 680, "y": 453}, "tool": "scroll"}; visual=unclear; refs: 4c0e4bb0026d4e46bd3eb4834cfa2bee
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 678, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4258071d8f5e450581e22ff4fd3b6216
- **123.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f130510467da44debb8203ccdfd109d3
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: d938cbc2016247658a5f1aca01bbdc26
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30cac03d1d7c481995eb1e802acc9086
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1873c9e1ab6a42ac80917a1bd27d3f26
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9613529f21a94f298c630f9ed91d6d71
- **124.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [670, 449], "release_at_end": false, "star; refs: fdcd9fb109734268ae2ab3c0bb3f3771
- **125.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f724983a46114afdbc51350901eb0fdb
- **125.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2508; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 25 times through 130.2s; refs: 2d737498e97e4cb2ae79775800ffd982, b5f245ad83014683adcd0d8210f0d960, 6cf75f40b8da44ddb90fee7e5b25371a, +22 trace refs
- **125.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 1200.0, "y": 450.0}; refs: 140e26cf2d0d4d808cfe7110166f088c
- **125.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c0d0c5af4e664fe891c5c025058a26d5
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1270, "y": 489}, {"buttons": [], "duration_ms"; visual=unclear; refs: 360d5896aa2e4b2e8f57cda4f0d2ca13
- **130.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6a59d609ec8f494baf88809b2283ed87
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1282, "y": 507}, {"buttons": [], "duration_ms"; visual=unclear; refs: aa1b0fd1f36e48babf0ac09b715599e5
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1178, "y": 516}, {"buttons": [], "duration_ms"; visual=unclear; refs: d8fcf47c9e854eada289092579aa8f9c
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1080, "y": 458}, {"buttons": [], "duration_ms"; visual=unclear; refs: c040b6fb03af4feb8207fc230afd5065
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1160, "y": 446}, {"buttons": [], "duration_ms"; visual=unclear; refs: f5527243507140a98b940f989097ed2b
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1158, "y": 442}, {"buttons": [], "duration_ms"; visual=unclear; refs: 58d4ac11a49c4d5bb9b4af012768d66c
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1158, "y": 442}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 135.2s; refs: fecedbe7ce4546cd8ef38cfb585f157d, 4ae7f354ef944f5a91ea247fa5eedc8c, f24b51e8808b4874a86f77c96d1ef640, +4 trace refs
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2712; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: f2c17b8fb9774ab4b02f52f646ae0bd9
- **135.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2f931e6c34d84897b06fe6bc2d44930e
- **135.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f5ece279a6ac4722a0f3d6a4df44c30a
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4d89274647884cef9cce0d17eb65f36a
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3274352e08ac4425be10f72546a33aea
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2720; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 140.4s; refs: efc2e067713a436196ef35f6d5f8a8a3, be65ec1e539740b7b4a316c94e3e6f9f, bb07afa750224d76895550b6cb873426, +20 trace refs
- **136.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a2b52f99cc0d436db14c26a669e1501c
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1158, "y": 442}, {"buttons": [], "duration_ms"; visual=unclear; refs: 80a74dc74c9c4efc97f377f0b5c2581e
- **141.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c377e2e58c394930a89308c22b2074b9
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1158, "y": 442}, {"buttons": ["left"], "; visual=unclear; refs: 416944a554eb4ed086324ed44723b4dd
- **142.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1158, 442], "release_at_end": false, "sta; refs: 89f8a5f1859743c893611aec68c57631
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1158, "y": 442}, {"buttons": [], "duration_ms"; visual=unclear; repeated 9 times through 145.4s; refs: c55f8c0d98d744d6bc052ef3acd0a647, 0b6bfe46d2884ecf86ca618809096a25, 55790d74106140f1abf7a851b9b833bb, +6 trace refs
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0f32397a5f2c45bda6ebc8b8db97feba
- **146.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 2920}; refs: 718f97af16074f34af039c4c7f61b6e0
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de4fb5ffa1b9401cbccfcdb1a4e68fc4
- **146.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ea2545843364cdbb5240e741406f002
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4ec4e92bc5194550927c8c94bcda6d0c
- **146.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f59081bbbd31434d8718eda39017e964
- **146.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ac88677574a437fb0f4ae37a8ef1765
- **146.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2afea7e987154a318ec931551e3e5076
- **146.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d91aa38e456e45f2817dbcc1108bc34a
- **146.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a659c020f6a541839c4bffd34e5f1270
- **146.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac830fdc1c1d4c00baf5f08d2eb6c9db
- **147.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e7686a9acf90401cb8cf291f1c80c194
- **147.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2940; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 9 times through 148.6s; refs: f023ff0857a5485cabd725f14050c9ea, c1b57d45d6234a70a2e937484a32f047, 2d6a6b43e8c447a9948e3053c5e90781, +6 trace refs
- **147.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 562.5}; refs: cfa59b4a7e7d4052ac8907117b5613b3
- **147.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 072b9acb453e4c69bc77d1254f4ab39e
- **148.80s | G2** Lifecycle active->title; obs=gga-1:cavebots:2976; state="title"; refs: aab5a4f0287a4ff7b4f7471a1bf4a9e4
- **148.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2976; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 764ced1bd8bd43d1b03bd3e4f4faa12c
- **149.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2980; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 153.6s; refs: 885b537580984d92a361dcc5a0005fb8, 1cce173b1e1f4d54bb517bb008ff2fab, 29621cbef02f4cffa91d44530c0f98e2, +21 trace refs
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 155.0s; refs: 458aa2c1c484431c83ee7c57919d09b5, 584bb369ff2b4f5a81d68cfbe0d65309, e38c0a579afa48e0a89371b107e59273, +1 trace refs
- **154.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 44eacc1349a64426a1fbf1484f39087a
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3128; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 562}, {"buttons": ["left"], "d; visual=unclear; refs: 85a222f0224c4c94855390c25dafd581
- **156.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 562], "release_at_end": false, "star; refs: 6c5b88f9c6fc46b1884d9a938f5bca4c
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ed2c815d75546adba041fb75bbca465
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0ed97f6cb424b14b341a17daf800829
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfe48872ecb84d7d865a72c5f8d93cd0
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9cbd03a9d734c0db02027eb90e74ecd
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec1de785cb1541ca82084d58642409ea
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; repeated 22 times through 168.2s; refs: 84ca83e0ecad443199a8fb9f19ef6393, 96a18c6ac09d40e8a0a7ff5ca14f05e8, 5155178a63a542d6a37a0d1b0ddaf432, +19 trace refs
- **169.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3392; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 791, "y": 581}, {"buttons": ["left"], "d; visual=unclear; refs: db7cacdf63d94be0b9afb46a37f6469e
- **169.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [791, 581], "release_at_end": false, "star; refs: a319af9fcd69478fb9ae817c06683542
- **169.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 170.6s; refs: 2dc41a0fe5a24058a9ce9ae949b837ce, 621cbac55ead4a0f9a10ce9d1f172733, be32866e044343f0a741a70b99acc8b7
- **171.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3420; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d789ce97fe124df78c61fc64d8f3ace1
- **171.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3424; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 175.8s; refs: 48ca3fb07f1b4062b424106b95cf5ccc, b76af5da412345d7a874985dc8ae2245, 2f258685425749c28fa7d67684eb435f, +21 trace refs
- **171.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 786dfa7e0aa24ddf8f1fd79fc1f9ece7
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 179.6s; refs: 8837bdfc176a4a79b0bbe5dc43229037, 91b6a40eae2f4e7b94559e99e6f35de0, 667bb9ee4fb44d5db97fd33b7bd101e7, +7 trace refs
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a461f2a3e5da4361807e901b0fc128d5
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32a42b92f98948f6afac8c4fdcb411f8
- **181.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f5bbb7906bc4feca48ab921d81917db
- **181.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4824fece98244c93b99afa14fba51bb5
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 837, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f16ee788b8c46439b58aff5728db943
- **182.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ade84f909304a0694c354c678804d58
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63639e9d275b4024a1a5b826ae847976
- **183.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 813, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 715b0887bc9f42deacc034a40ab263db
- **183.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe4de55e9fce4613949db87e7fab57df
- **183.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: edf2f2f2a494435bb3f92c4d9bd597ca
- **184.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; refs: d91541acaf0843d5a9e2207f77bda670
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 489}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8677d577b5d4549a807793e3f5b9f4d
- **185.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 501f50a5410147c9a58681210ec422fb
- **186.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6245f54dc1a348849fe3639bf28ae563
- **186.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [778, 488], "release_at_end": false, "star; refs: d971b6c8f8fb4023a9cda61760336ed7
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: b56fb5771a304f8eaf554f87cc171772
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: b62e7f001c14410885f0aaf57beaa90d
- **187.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3756; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 4e9b6cf30ebd4dbe915d30d1661d061e
- **188.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3760; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 194.2s; refs: 1ffd9ada3ff44897ba6136a82be4147c, a6f71d1f1be247b59dc9ccd1b3087cc9, 07c90f484465444b8db939a2fe20ea5f, +29 trace refs
- **194.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c0ba0af43eb4f3ea5b763351182d15b
- **194.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ba22c958b5046bea9defbac10056878
- **195.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: 683f3c96167e42f2bdf4ac1f2db7a313
- **195.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 605}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4884d5695215465ba3ee981f691df792
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3920; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 3118f9b59ceb49caa4380a106fe17118
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3924; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 200.8s; refs: d1731310dd3347c5b1ca5a20abba582d, 783d5f2981ff48e2a8cc2fed3a0592f3, 569d756c144e4ad49d9be7efecb8e4cb, +21 trace refs
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60360cc1fbd84685a487eb72af513bc8
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3255c5bfbaf4edfa3484f84ed1a2085
- **201.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 664}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38725391e2bc4bf991c7d94b0236b096
- **202.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9adfac1c2294caeae0bdd4f1a046c6b
- **202.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 672}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92a836a7cd1c44d9b1916d7182dcc75b
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: 043021fb86754aa883c8af758a4c0606
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 689}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a0b8ea25dab45f1b1368a815da013ef
- **203.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 699}, {"buttons": [], "duration_ms":; visual=unclear; refs: f36e7e5a78344e7bb76dab2314447937
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd64a35c05ce4b73b029d53da8afdbff
- **205.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4104; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 21ec2f8b269648c987089370ab879e3c
- **205.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 210.0s; refs: 36a2a9f5d9bd4f8c819d9a0d7219e4cb, 2a0c7832642d442d84d80b720d6c42af, 8941cd37f3c5405b9382aee0052d389a, +21 trace refs
- **205.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3a763259223403a87d2c1ba64579d35
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4204; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 888, "y": 745}, {"buttons": ["left"], "d; visual=unclear; refs: 64fc98a069a04713b715999daaca787e
- **210.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [888, 745], "release_at_end": false, "star; refs: 60311a6eb928417c955af772fc1aaa88
- **210.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff23aaa1423941858087347922bf085f
- **210.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59050716c00a4bf99b0a207a6a98f3c7
- **211.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4228; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 19cbccceb2a040a38f6f8106cefef00d
- **211.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4232; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 216.2s; refs: 0707c9cd766b4dd48d165e9e678f575a, 977282b4611149828fe4e4108335422c, de8ef8c0d4714e4fa8c755d1dde0b45b, +21 trace refs
- **211.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03be3efd1d37425ea27329def48a2e1b
- **216.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 726}, {"buttons": [], "duration_ms":; visual=unclear; refs: d25a016f5d7f451d9911fd6a477411f9
- **216.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1591a373a4454177ae74d63f82591f60
- **216.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2946f3443bc4acdb974fe8d422e62d2
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 222.8s; refs: ace48036c8314bae911402e62642e19a, 373f61b0fc6c4c7aa8f01a61db700c76, 8843860621b74492ade925b6444ded40, +10 trace refs
- **223.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 899, "y": 716}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd6f0482f10b47529f95552fa68deef2
- **223.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 715}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d2508699e04476db55268db4cc4250d
- **224.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 715}, {"buttons": [], "duration_ms":; visual=unclear; refs: 049c8e9174be46519d4e64463f4b3677
- **225.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 714}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20dfccfac8ca4a5ebe0e086db4d7f35d
- **225.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 726}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb7b2d7d036d43598a7af42da85e5d71
- **226.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 742}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99d0dc44892e43dfbbe5ba00d351a251
- **226.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8452e25fc544e3cb58973eba9df3f1d
- **226.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2fd2133f8e34d228e15b778eb02a191
- **227.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 707}, {"buttons": [], "duration_ms":; visual=unclear; refs: bebbec2fae8f41ea804c7cfb2a1733bb
- **227.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: a23daab0f57048a9a81498f77f5abd3c
- **228.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56410413db374ef8a491fcc68af0030c
- **228.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d30e02d0b744226a02065d3cfa86995
- **228.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd5307fa50b64657a828127714605c66
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: 107544c24e0444b587b89c640c538655
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 739, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1c4c19133d3476d83ad23edab516ee7
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 693}, {"buttons": [], "duration_ms":; visual=unclear; refs: 139cf0498f7741e6adf1f249bc056707
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 93c90796f74447e4bc40e10f52255b2e
- **232.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 772, "y": 667}, {"buttons": ["left"], "d; visual=unclear; refs: ad20b55740b7405b92b43dae8a6afc97
- **232.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [772, 667], "release_at_end": false, "star; refs: 2786dce4344646d0ac70808b1744deee
- **232.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: e48d5b5e555548c4b0afebefc7f52c96
- **233.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0029431ff2674c309475cad2a5286c97
- **233.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 764, "y": 667}, {"buttons": ["left"], "d; visual=unclear; refs: 7969c73259f249dc9507a4ce3e01c984
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 463c75f48f214571979e8e265b3bf2b7
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72c7f0350a7141538f49723ac5457855
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 775, "y": 667}, {"buttons": ["left"], "d; visual=unclear; refs: 922440f8e52e41a897ffec28c4761051
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5df49a836a264940bb4ed5fed511984e
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76650027524e4b218eda5290015c17cb
- **236.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [789, 668], "release_at_end": false, "star; refs: 596c2ad90eb34e1580f9348206dbf78a
- **236.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4720; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 781, "y": 668}, {"buttons": [], "duratio; visual=unclear; refs: 3d6054137c404b50aa536e5f6455857a
- **236.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: e92260dd6a174fcb9359250118c3eaae
- **237.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 669}, {"buttons": ["left"], "duratio; visual=unclear; refs: b6d3f46500e84895a36f7505654957e2
- **237.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [791, 669], "release_at_end": false, "star; refs: aa30b9aa5af94ea7b341229ab4be5d8e
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: de7d50ee030c4c08bc38b0ffc6925757
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6df080772e3c4f72bf97d104ed35f425
- **239.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4780; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 765, "y": 669}, {"buttons": ["right"], ; visual=unclear; refs: b88c2ae417ee48e5bda3a9a43037b0f2
- **239.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [765, 669], "release_at_end": false, "sta; refs: ed83b852fe3e4cb2b51c56704a3f297e
- **239.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: b29e78bbde2b43d6a0b7a31fedf0cfcb
- **239.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: e96015a1a62a4c6cacb74630ef2d64cb
- **241.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4828; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 822, "y": 579}, {"buttons": ["left"], "d; visual=unclear; refs: f5bdd9ebe82f41f6b165e075914735eb
- **241.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [822, 571], "release_at_end": false, "star; refs: 1a583ff8326f4240b07f335c5a3aaea3
- **242.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4856; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 2c765355b36c46498183f1e636425437
- **243.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4860; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 247.6s; refs: 126dcfaf98774a6cb3ea24f0d75acb06, 94d1aacb988e43baa8940ecbdb742344, 22380915daac4fdc98d2e4832fcc84ee, +21 trace refs
- **243.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd95d878ec4e4462aa1096d8147a34a8
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34af09da99ed48959f8dc6ad0ebded9c
- **248.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0b851dc81494456dad4576988a3655e5
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5656f35647cb4ec8877674954765364a
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 604}, {"buttons": [], "duration_ms":; visual=unclear; refs: d5dacc18f52d49e3817979257245dac1
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 602}, {"buttons": [], "duration_ms":; visual=unclear; refs: bda001fddf1a4060867d90cf79acb2d2
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 602}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff9263c074b34cb4ac19a807a683f707
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5004; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 730, "y": 602}, {"buttons": ["left"], "d; visual=unclear; refs: c601e0ccdf214f75acfcff329af345a4
- **250.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [730, 602], "release_at_end": false, "star; refs: 10f2504fd24c467797858f7832f3679f
- **250.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 601}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e7fdead559442db85ddb9febfab6040
- **251.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5032; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b1664fde94da4530b703c46ab166adf8
- **251.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5036; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 256.4s; refs: fac3b54ba32c4152addd0c4473bf09aa, d575a04d40844ea58664aca87a983b90, 5f6cb691f19c41da99ac45fad9cc2dd0, +21 trace refs
- **252.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e778bcb91d12489cab738476da67b7ea
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8c36359a2c7491d9114c71cf74890f7
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c6f6552a4354dccb41e1c618cfe4c67
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5181fcb7fca445baf6b12a6dc0ffebe
- **258.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a4002d1f42b48888bb76e4fb377d82b
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 564}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd65877dd5fc45698c5c652e3f5977b7
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21cfe25f6eb8485e84ddd034d0b51034
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66647b69e8354014afa4f80dd7832d9f
- **259.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [684, 565], "release_at_end": false, "star; refs: 75b23707ebac45ceaecb1f5301fb4450
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5188; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 705, "y": 565}, {"buttons": ["left"], "d; visual=unclear; refs: 7c871c630c8f4771941ddb940426ca78
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: f209fdebccc445e9abee84f49d1e2b83
- **260.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5212; action={"params": {"x": 800, "y": 334}, "tool": "click"}; visual=unclear; refs: f619dcaf68f54d279a090133b54c3293
- **260.80s | G4** Physical input dispatched: click; action={"action": "click", "x": 800, "y": 334}; refs: 73af9f0c5c1644efb412d50ad5e202fd
- **260.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 04f23bc6b980411a900d4d7bf6d1ac44
- **260.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5216; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 266.2s; refs: 3796fe010ea74461a23886d75ab9093e, 46aae7189a9a485a8355af23b7073a5e, 40f001eddd814ddea86b70adc81d6f26, +25 trace refs
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3745e861bb854a9da8cdac99c110bf77
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: 569b878c544347cda3ac2219774409fb
- **266.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fdac02c57041422e88b9eb7da2ca0f50
- **266.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 361}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0a429f2b11d4f0c9f7456f2da5d9f9e
- **267.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [809, 382], "release_at_end": false, "star; refs: f4f5275a473c4e48ad1582f41e30cd1c
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 809, "y": 361}, {"buttons": ["left"], "d; visual=unclear; refs: 933d0f29c91b4211af3f6d6c9f3bce4f
- **267.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d0ef39f59c44afd9a79f8d49f2100e0
- **268.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 331}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67ddc00bce2b4546b1fb4852c885353b
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 352}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15f6ad3f6fcc4f0482b5a1b762c39083
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 363}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3672d9aab8a404f9c750e7a66563b72
- **269.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 367}, {"buttons": ["left"], "duratio; visual=unclear; refs: 59ae27c918f7494c8147ba323babc0af
- **270.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [805, 381], "release_at_end": false, "star; refs: 0399f6de75cd415db04e0d74d60bb1ab
- **270.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66da7ea18766488bb1679c69c76708a2
- **270.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 371}, {"buttons": [], "duration_ms":; visual=unclear; refs: c88fc7eff4fc4c268673d80b7ce578a3
- **270.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: d33342e2663d435a8ccd11b8aa84b439
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 378}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26aead096a6344199f75374c38a44ebd
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 818, "y": 348}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cb25acc55154c44a77b591a7838aecc
- **272.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c51419bab20497a83d46c3d474450b7
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 484}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a2a622003d24594893f127726339f68
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 629, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: d662ef81d19041869ef64ce144934380
- **274.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4962ba4e151d4192a4909735d9d96073
- **275.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 669, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7bffdd02d48e4436899ba9c5545966f0
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 681, "y": 547}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01b6e3427e2c45efbd02a376a26e98d9
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: 484203f4f3db48d699853c640365734f
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 411ba902f76e411b9ee40bbe48e06454
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 553}, {"buttons": [], "duration_ms":; visual=unclear; refs: 43656c376ecd4517b7209ecd65d733f6
- **277.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [691, 553], "release_at_end": false, "star; refs: cb54a1979bc54f13afc11c7a637dfaa8
- **277.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1022ccc32c38404da6a9dc5443faa86d
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: adaaac02b21b4289bde4a1e0ae9b4060
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: d346b46c1e9049f2a8aa2185b61e693c
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: e96b8361561444c0a919745a68779209
- **278.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: b638118df96a419b9fb8c1662229509f
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 510}, {"buttons": ["left"], "duratio; visual=unclear; refs: dbe4a2162d5846109cfa31b43ed7b2fa
- **279.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [697, 510], "release_at_end": false, "star; refs: ef5c225cddd64a63be07f8103bd659f9
- **280.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74a44ec30d324c6c9d9e53d0823fe938
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 702, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09b4902336954733bb9c1d7a620ba793
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 493}, {"buttons": [], "duration_ms":; visual=unclear; refs: 423f518dab6b4248b4bf9c043ba31dc5
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c95f06e9c3448fcb34ee21c68ccbbaf
- **282.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 386}, {"buttons": [], "duration_ms":; visual=unclear; refs: 88caad3788184c7290aa2b758a4851c9
- **282.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 374}, {"buttons": [], "duration_ms":; visual=unclear; refs: 892c79d97fa84feda49308df61bc7083
- **283.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 879, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: aa3e7f394b2b42079bbdb785c7d695b5
- **283.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10b669afa8114b57a09853fd1ea68b16
- **284.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 385}, {"buttons": ["left"], "duratio; visual=unclear; refs: 7a5166ec0b3c428fa2c7903f512c73fe
- **284.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [877, 385], "release_at_end": false, "star; refs: 1ce1e1cea20f4ea3ab2916b64a323a64
- **284.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 386}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8a3a18dcb8c48eca1e489fd6591da38
- **284.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 884, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7915f838ec0a4d229eedba1adc6c8835
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 884, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cfbcb191f4b4a5eb501ca498359c680
- **285.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 883, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: c56f265fff784a7bbc7c2f8455004525
- **286.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 648b0236e63b4d3f99cf98d5416dab95
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 833, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1193594ea3d64fa9b928056aafda6ed3
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2bfbbf5543844255a18def3f57a6070c
- **288.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2392f1d676b2493e9b484028ce1d49fb
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 388}, {"buttons": ["left"], "duratio; visual=unclear; refs: 62f993632f3f4b12947be8660b1e7d83
- **289.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [851, 388], "release_at_end": false, "star; refs: a070a050594c45c089699fd46bd33fd8
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29263da820014ff8b94849c0d67907bb
- **290.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 396}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2993428c317f4623b28266661d77d3c4
- **291.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 292.0s; refs: 366ec73176994850b86bfbbaf0f80127, ad8c5868d8e54773b1239f74f3ac6046
- **292.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: f7cf76e518bd41b0a11465fa5b7abae7
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4997b6f5c5d43959a9195c93d32f203
- **293.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 71c1ff4d00424df09c5ca31054e5bab5
- **293.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e5e8821a2c643f8b032159b2e51b8ac
- **294.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: cdfe2d41ceb14ce89b74c8aacd61ce1f
- **294.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f93907bcacd40debfad66a549ecbf32
- **294.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 820, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5c35a49bdad4852b969ea230a451610
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06cc7f7ff37b448da40501631bf5cae3
- **295.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6d063bbc4a34b4c8887b72510a1a3e2
- **296.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc13c1a1b70b46b5a2ea9a657dfcbfa7
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 836, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 21773bb3cbec48be9ca30eea5b112f2e
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 423}, {"buttons": [], "duration_ms":; visual=unclear; refs: e676b6ca8ae4464a9a3adb6a65f20eb2
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5968; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 874, "y": 397}, {"buttons": ["left"], "d; visual=unclear; refs: 9fc4d8dc26344f94a1861ed0d38dd305
- **298.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [882, 393], "release_at_end": false, "star; refs: 659c3e778a284b63ac43670cc8615a93
- **298.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 875, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: d66d25e6648741978e216d9e0d0e5c97
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 881, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: bff17017f64d485fb2e128e0b6bf6da3
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 912, "y": 373}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49a8f6eeeafe4abfb3ec3a63c87290ea
- **299.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 382}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67fa786fabbc4a929b0b940007929b31
- **310.09s | G4** Inputs released during interruption; refs: 5dc767ad91894f50a1a9f6ebcea7f1f6

### off_line — lumine2-cpu_four_games_300_seed67_force15_matched_01_r01_04_off_line_off_line

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:off_line:4; state="title"; refs: d5611d0675cc4c39ac32043b6a4ca888
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6df444cdcde640919d850180d217ef0c
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9ffd8730841d4a8ba5788d7f3b78b788
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:16; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e9e249f0222f4654a6ce11e89ed4e5c9
- **1.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 80426d557e514d9fb5e46e32e408f778
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 040dfd9ee06c49109ea8c393748fcddf
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 1.6s; refs: 98528a584b50424da41b9bc5a0c9309c, db8c8bbd7c7742b4938f91718f42075d, 900dd2e8c08344f59549aa5019556991, +1 trace refs
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e93cc11005f49b8b668a39819200851
- **1.80s | G2** Lifecycle title->active; obs=gga-1:off_line:36; state="active"; refs: 12f9da23971d435a800b6f2f394a2bca
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: 86d62de7bf9d493bb5c467131ea84500, dd7dbc08c83f463fb10de8c802a7e267
- **2.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7339be34a3c54170911be7335219b09e
- **2.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 01dbf05b944d40c489d037e2d409a91c
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5b3f51fe97d1484491820b7f8863db2d
- **2.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 48}; refs: 253f1f0feaee43fcbc984e897ea62e62
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0f032a4d39843faab3cd621433d2408
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 740e08d8116244e5bad20047f70bbb95
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 97b9eea20a994521be7fe3e7cb1c1a7d
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 95e46dfc20284dbeb8e7cdbb8a190ba8
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6ddd05458fea41058f8f96edc172709b
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9abc00b03fd74ca09b8abcf786ea5efc
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 924c773710fe4534ae2bf60de6a03660
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3a8afcb4983b440299646ac5b4882eda
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0716de64fbb94163b9c4bd20a8b12461
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aaf7e4c6632e4dd5ab93da11cdfc2345
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56ce115885164fad8034e0f19a6d2936
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.6s; refs: a78ee44820754a038e90d5d28ed34bb1, b589a161d71e46f5a4f7feb06c6fecfe
- **3.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: cfa5967550714d1ebd6a52917fcacefb
- **3.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1e7407afe8064c4691b830a843547a26
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1cab68db03f74fcead0aefe7eff92b76
- **4.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 80}; refs: a863bd934e6b4b029d6feaf6777bbf0e
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ad14714f5604ab983d6e65aab5da27b
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 267ab535104c4ea48a75b9f58e468678
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb690fbd1314464fafd01d213c8acf70
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 312847feb2224aa3948c59d32d1ee2b8
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0b8d5f62a0f462ca5b513d119f194f6
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e80383fdd07b4aac92bac85247456257
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 28304ebe481a4aeea9562a1b6f6cc00d
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b048eae402eb4604b04ffa09fc82685f
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2188abf4cabc4deb937c8623a8cf5d8a
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d369c7a8406a4ac6b3b58690948028b5
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8eef7fa07fd493e92d20034545b80c2
- **5.00s | G2** Lifecycle active->title; obs=gga-1:off_line:100; state="title"; refs: 2ae5c14260db46049f8a3a0e09a1d6c7
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f854fe0a437d4aec8b6af213f67515f6
- **5.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1e29d37003a44831b2d1aa973714b752
- **5.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0ac2bede5535431cbfdc7a910a8bb9ce
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 5.8s; refs: e13c510b40fb40e4ada51628e78388a8, 6bd43ddc8af4455d8b87a60bb417525c, b49ea590845944c581c3cc986780e5a0, +1 trace refs
- **6.00s | G2** Lifecycle title->active; obs=gga-1:off_line:120; state="active"; refs: c924f9a0446d4bc6a58367928a54016c
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 6.2s; refs: 3806c48ba0af4e5da214165d59678b00, 6de678aef27e434882e319671e64e16e
- **6.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c68b2cd4bc4740b3aa1f7720232f563a
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: c3b22ee2de294e149a581a78b4cda6c7
- **6.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 132}; refs: b766e482f9e74d26b561f68988e9fac6
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 797518bb3e5a4006a94eafa9a148a4fc
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f9d2fea24e944a4a9402a967aed32d4b
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 22b3a851b9fe4e09a3dfb9b59d859ab8
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 8.8s; refs: 7b29e981cd4f4a1fa9adba5421f7c747, 1c2a6dda76f640538258435fbcca5742, d4ecbfbd4c074fe3987b7e71cd85f7ca, +8 trace refs
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9a55fa9aa5e24b79849506d38ffdbee8
- **9.00s | G2** Lifecycle active->title; obs=gga-1:off_line:180; state="title"; refs: 4ecbbfedfced48929c9867490186635f
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 62f0cfefb31b4f6f900e10d4ae1fa043
- **9.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7c7f1877f82347728ae9669694e69a13
- **9.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: efda073128c04a4ab2374e84720d0a32
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 10.0s; refs: 908b6c586e9343198822937f67f32194, 675d46359fd34e9c9d31622f6c646b5b, 3d0704a47d8e43109f58500fd409df46, +2 trace refs
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd77e2cc57904d9e94dd025d0051db68
- **10.20s | G2** Lifecycle title->active; obs=gga-1:off_line:204; state="active"; refs: fbe89c7d6fb64b58a7a5143e253d5a6d
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 11.6s; refs: 584ff97a131b48cfb6e362d00021c1f7, b5de001a518d4193a895310049da4507, d5a892f2015a4652abdfadecaedcc76c
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 60a41e53438e4926a35021899a74f8c1
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:236; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 1682335f2c7f4c26a940ab28f9bbf8c0
- **12.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fa740a4753fc4683b592bb1dd1e036be
- **12.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c857f7decc824abe93d59c9cbe9be92e
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e68d4d385c024127ac153e7cdbca7968
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecb2e9daa1d54a76a7dfacf8c9475245
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 57b057659f2f4c50aa5c3a2c267b70fb
- **12.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 248}; refs: 03517cf8594f4240b25a0da36c852e28
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81c8838f1acf48af84bc91148d426b0c
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1efabc06a1574f08a73155e9b8340eeb
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5f7791556c34b39a8c182fd2f275233
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 21689bddcaad40f4a0bdb7a6bf14bd6f
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c295d3752d44d6ab2b82913d661e129
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef6b30f6bb4f4f3195197ce7d8aae604
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 240f46b0c552416e85cc5dfa6d9a153b
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7630b7056b7f4041b602eb1740272ef2
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e4f3b4f631348b4a7a87690460b4416
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4f9a82a7e0e4613afd683bdc1db6adb
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88ab54cd7d5b4213b173e5b156e2491c
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ccbd956723f34179a47a0677c801bcd1
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80b17845f8ef4681a42fbcc2be8ec3b9
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eba1a2528f084952be59167e4a5a563e
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0711913cf60432bac4b0d7baf706258
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 486577d68570484dbe8284c3f160699b
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a92ccc990fe402ea201b80d00b3ab5f
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9cee13dd8aff460f9b05dd4fd6f8b87c
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6da1b8ad76384f9990e3befcd08bb95e
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 6a56c2dc4386431fb70cb5a0d4f6da70
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49fdfafb867c436fafe1ac6b364f5ddc
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a1926e5de46047089d08e30d71a3a9f1
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c52746f0d5946c4afdc5b9c15c2e371
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 23f09b7fddcd4961b48ead8119d308c2
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73fedcb564004ba3bc63dab4ba9248b6
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c6b96656aab0412bbb04974b463d283c
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edca9dcf3391464db598c9eca900f2c3
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: da4f8db7bd4d474a8ce5700456bdab9f
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6dd3b3aae1d745cf9575d7fac03d0348
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d93fa0caea74d8fbeaac39885b7df96
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 239230c1ab7c40b6bd58f537bbb2266f
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: aeb0af06f31a412ab7c2b3c883ccd9c1
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e58f73081f2c45f08ee8e435ba796a6b
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d0a2332350c4f52958e1ffe923f78b0
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3cff52fd4d7347e494f8dd3f05d794ce
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c51e755e4c1a493190e5050e062d5a8a
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c4748b9cda544a18199417766ff4a76
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 467e043d9075468ea26adc4a08db1103
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72d14c9b75d040b3a06091914f2e7cc7
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36128e9cfc8843139555c2f6dc464ffe
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4050a445ef7747cb855762d3a3a6e1a3
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22dd0af793ea489c925204183a79cd7c
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fe3faca982454a62b7a720969dd16701
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: de0d395fb4304ae68463f16f5a6b0146
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 358672bc6bf441b9a213efe07954d013
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.0s; refs: 8d70357c1aaa44e48bfe64a855a2ae11, 4f423147d758483592b8abd9b1ad3d0a
- **17.20s | G2** Lifecycle active->title; obs=gga-1:off_line:344; state="title"; refs: fc8ca13dd3d34d66a79082f95652c0ee
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f8e00f85cc8e44de8019055377afcbec
- **17.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: db031febb4c941528c676d443aac4c7f
- **17.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c2c0ff45747844dc8ae07ffbbbefbaed
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 18.2s; refs: 676f2d9a83904e849981bdb775e2e87f, 360dc0b7aa0d43e7aa12ed47dc795ee9, 511ca2802057432cb7479afb615e78a6, +2 trace refs
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5bb6d63614da464ca594dfa6ab1668fc
- **18.40s | G2** Lifecycle title->active; obs=gga-1:off_line:368; state="active"; refs: d64c0b4f89814c36bf15d5ed610c3bd5
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 19.6s; refs: 730d573e534a4c4ebb149ae98dc0944e, e1d85fb45c764c579bf1d00fbf83cb32, 825a7a6d17e14c9f89f17b71cbaab8a0, +4 trace refs
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f03091cd863a46e2ada963e4403cfe4e
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31f75c4e8bcd43c39d15e7961fc0ea72
- **20.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 07e2255752be42aea762f34cfff8b1db
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b6186c84808746929182b0b24a4b16b0
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 20.8s; refs: cd7fc64799db43638746e76fb56e5eb0, 7484b09b293d4f69918f7aed1d4ec7fc
- **21.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 950d56f9509d4dae9a4d4cfd71a27b95
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:436; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 3ffb8bd974844a288eefc233e26b7200
- **22.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 440}; refs: 71c266e633cc46e2ab7dd6fc53c4fcea
- **22.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a4ca867148746e3b1da7df921358cb2
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 217dc92d5b1a493194f9269e212a3b7c
- **22.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feca3adc95cb4d92b2662cfcd09378f6
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e4d3f7ff74ef48619f6a19f81e3e2d86
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f403bcdc74fb46c6b9cd5286cb93dfc5
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bf0a8096adc4e95b1befcaa74937cc8
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d77ed983f994c1dae75f3f7cb5b95b6
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2ddc278c44ee4f51be978210bca3e3ff
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00dc8105409948d1bb319a61c631c805
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16bd024be17246599d7ec3b23e1c0401
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4d70efd2ea354b368aa3e5349eaa6fe1
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9db53db32e7949f2b167a8dee9953d96
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 090092e40a214d099d2233fe843fb94b
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 329469dcdb114df2b937bb07eec923de
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c0e193eb9a240148853bb6ca9f54a1d
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ac13542046b24e1db23fd6b859c89084
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ac24b1cb7ea48f881fcbb0b263f6245
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 11e212d70ca041c7a7577f13e8798cfb
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cf978f301634a28b27a9a84a7b69dd1
- **23.80s | G2** Lifecycle active->title; obs=gga-1:off_line:476; state="title"; refs: 3df13cf6b8464ce98f68a6690c784383
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6383c7d4ee5c411e89960740da61f984
- **24.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: c7e3ba4c2fa14b30af10bb64e51115eb
- **24.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0923e635a47744469a5e28e668bb226d
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 24.8s; refs: cb742a0917394cd9ad3c792306408e24, e61e752e4e7a451bbb6c68c076acca33, cbbf1eb92101483e880a810ecc9637d3, +2 trace refs
- **25.00s | G2** Lifecycle title->active; obs=gga-1:off_line:500; state="active"; refs: 1d0d6c808d844df09d0412d15fe3f7dc
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: cd087cf261234ddca19b3e0185945011
- **25.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 504}; refs: c14d160b081d4875bbfc4b478995e4b1
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57ba5bb258e04a7d898398da98042a19
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ccda1b302fa468dab5e83ee35d9ad87
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a9d6b38cab24ef2bf7e3e7e6c8559a6
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 893eafc108874bdfaecd8388052ef9fd
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 018ea42b49754ce78ba9a4ad4ffc9ede
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2dbfb8381df94cb79f5562b2ba72e207
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b83a3def1c0a443ba55c97a84b2e0d50
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 0002df305ac549dcad7ced55e5f4bfea
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed1ed41624574a72b973a4288153332e
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72634aa70d52448a93d30f63f3bbcf52
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16e05b7a1c28495d91a9500a7a41c078
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ba3b1749fa9346ab8a594b54d1c54339
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e98c334f65fd4af58d88e8844ff99b85
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fdfb9f44ac6d465ea09362c61a74ecb5
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5db2a8199c3249bfb5f3a54db40f1c97
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d769b7c042dd4733ac6f195d230b085b
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f79f4f7242a4f64a467fd602610057b
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: bd7a15c77f3d43efa89e1530322a126e
- **27.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: a55963099c924a05aa1209d68c68334b
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: be8fb0c0724148c296ef4d48fa87b63c
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 27.8s; refs: 013d748af7a34353a33bdd2399649f1c, e38ffdb033324a589ca26e7bac36602b, 93eee9cdddf34e229176221391a99b0a, +1 trace refs
- **28.00s | G2** Lifecycle active->title; obs=gga-1:off_line:560; state="title"; refs: 2b590d451ab443ce919b349220b69542
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f654adf30e844133adbdd627cac4b78c
- **28.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: fbd959c90b624e3c9bf96d4466972ea2
- **28.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d0dad59bdd084b1195b67ab113a5099f
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.0s; refs: b99ba99d85b04978a9a065ea4fc30f5f, 6ce73308b58f4dcf87d20b0e4c7dcd60, e6a0f3bf7b85443dabf589c8427f3fe1, +2 trace refs
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c046f2d7ff54fb38407aab6566a7be5
- **29.20s | G2** Lifecycle title->active; obs=gga-1:off_line:584; state="active"; refs: 0cc0755f5f054a518a4ad9b127f5d4f3
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 30.6s; refs: 7648128eb28e4c03af6b2eadb4672e53, f9d2037e0e934690b636af759139dc52, b2b6cc2eed454b20a60df9e1e71a1c00, +5 trace refs
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ee741390b35e409faa9720f60b5d22b2
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6fdff81d2e044a24a87b4a5afaed0c73
- **32.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: ac7a1859a28a417e967209fd7904c87d
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 48ad199e1c5044009a96d51eb20ea621
- **32.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fe3c7f1a919545aea1f360a9cf0ba75d
- **32.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cd4f8bb45cd04c9998ec3a69591df926
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 877811e47ab14059974282b0ab5025ad
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a63ea82ee9354f86b6962c266d102b90
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 33.6s; refs: 346c3a25445a48d3a75b225629cf1ac8, d5b30c04f9a44d0093db3ccd412ad1c1, 28d16b17099844fdb85665c6aa70594e, +4 trace refs
- **32.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e9cc8a72d5fb4b2c811cf238cb3895c7
- **33.80s | G2** Lifecycle active->title; obs=gga-1:off_line:676; state="title"; refs: b99340bcfe9143adaae4121f2c9b4fa6
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7f629760464e4737a663786a94ce6b4c
- **34.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 99c0126f65d449158d9e418a56772961
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 34.8s; refs: 5ed47d5fc90544479c86636f6bea469e, 43b2ef00b6ed44749577b9d0c2163d0b, bc4bde6022e143c293e51cc64a7501cf, +2 trace refs
- **35.00s | G2** Lifecycle title->active; obs=gga-1:off_line:700; state="active"; refs: 8793feb9924f43b4829ee461c96d9808
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e0a951c1e99046349c9b30bd82305356
- **35.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 704}; refs: 4a72b43338f947e3a63c941d79d222f8
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac40e8b3729745ecbf7f333f6d7d2c93
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 04f5f7dc3b4044a3b6a9003236e9f0e4
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b73e45b25dcf425493317787059af923
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1a91ac37ae6b43378a769a07637deae7
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5006f8edb4604e168f2f06876b70a69a
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e31da0be29c04557ae9e4a08e72176f5
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cab4d04022254ed7a0bba0f0dcccdf2d
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7fbf3e9c18b743b9b70485d2725f047c
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe4f2f0d520b4e9596aca6adcf0fade8
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97d08a60b7324a23922818b5372a5426
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce5a798b58944005b4e132afe7820cc5
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 36.8s; refs: 22222d50f76542a4a75dcfe76311f135, 92fe0e0a530d454a8ce397e6cb641f9d, ad96524347aa464fae14320a1b577f89, +1 trace refs
- **36.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 07a4485d28a347c9947d4497fe6a33f9
- **36.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9aa701235eb64bfabbba98111b75f4d7
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 39.4s; refs: 0821646549404b25ad8859cd626c00d5, 31db7ce593bb4fc79d638ce872fee589, c8135bed6858441a827780e3afa4d08e, +10 trace refs
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fbad8224cb11435eab6649b6d47b597b
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6f36bb68545345019393cceb3d1f3f2f
- **40.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 98b129da8ae24758963d4a723e459c5e
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3aa95e8ee88444d6a73de387380bdd53
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 929197d216704842b03119bcb6ffdf3c
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: d18a7bb405a44b07a9729d20d7258041
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 57e578f251c1439794c2b4ed50fd6098
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: c8b540f0b552433f89894f16c35142cf
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 598ebd5b1c8a454f994dc3c1cf647b42
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c4f85edb7a8453fb184b598dd1a5c85
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d5d26bdfc9e046c090b43c661372ddb8
- **42.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 844}; refs: 64d3a0f4cd42454dbc07d0b86d4ca1df
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 801976fe0a734e3e82d39c7157c9801e
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8c2034ea76d42da975a14b872f8abab
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 65d9c41b30b04a13a3884f9af3b102a8
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e89e5350ae7e4634a79e69c5ad9ec394
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 445f61fb828943239fc63543dd1aa9b1
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 928e8411c8614809b2464a3cec693612
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 82a1e3078ced47e1bab30a5fc866908e
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81fcee39d33e42af9c39b04cc624cce3
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 511ae1ce036e4aada0f45d909f7aa6c7
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b511d2e4c04147b0af34b0f2856b2531
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 45.2s; refs: c295c2ca39ba40afa140571f70f5b1ac, 27e999517411417b996c8b7b91f9945e, f6f17ecce65a4214bd1d89a7bf5b9d4f, +8 trace refs
- **43.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7394eda67f05465a91bb70a7b312e5d0
- **43.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f2cbe3f6e1af4834af2144ff46bd75d9
- **45.40s | G2** Lifecycle active->title; obs=gga-1:off_line:908; state="title"; refs: 61975f67c8884d1b8b138a66a083b1e9
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a1da508221264a8ba06291864ecaddd6
- **45.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 0284506bf0e64e18bd63c8258e05afc8
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:912; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.4s; refs: 85bfe77a90f9471582cd5852b11b4cce, 4773d6fcd2704802b7b41a7488447b5c, be27976a745c4df089b4af0117e5efa1, +2 trace refs
- **46.60s | G2** Lifecycle title->active; obs=gga-1:off_line:932; state="active"; refs: a580a4ad485f45bd9888f2c6ebbd4642
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 46.8s; refs: 08f5bc93b38549f2b9a7ee017d9d86ee, e7b55e96dc0b48a9b3e7b675dbd3afc0
- **46.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bf8b6deecb8642459cdf09684e4dd944
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 47.2s; refs: 1ceb31eb0e3c4f4e96f1079e3396ccb2, 401735566dcc41f39f4ab53a6fac8954
- **47.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: ae3140da7df54f7b8d68ec25ba20338f
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91991fbe1238450aa0466e1bff7cd698
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a18db6b881644ac6aaaa748a16ebd445
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca05f3ef6f214defaade217515eedd72
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 48.0s; refs: 59e2329175cb44219b08900ce89e7751, 5bde65a3f2014f0b8623582ab05a36ba
- **48.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8ad2fddc17a44888bdfc9e3d67058bff
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 49.4s; refs: 662a59de42cf45e6bd9a07e9815a6187, 3541bd9d71174ec480a9644539ebe8c0, d8c73d9d638a4c41b2d7d1b5f0aec1ee
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4440acd3358b40318f2854a065c0ce0c
- **49.60s | G2** Lifecycle active->title; obs=gga-1:off_line:992; state="title"; refs: f61f0c1cdcea4aea9462d552701f4dbd
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:992; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5e0b4fb8166c482ab3c495558bd6fa3b
- **49.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 51735536dbf1491ca265156932ba80c8
- **49.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 789e29f9aaed4eeeb825c061a3cbb562
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:996; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 50.6s; refs: 404c031f27ba495fbee37a5a9d7e0a6a, d4a22c254aa245129fa7530fbf72f55d, eee2896e5a2f48b0a788c463eb7f34b9, +2 trace refs
- **50.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d2eec82254041a48ba152bfed4722bb
- **50.80s | G2** Lifecycle title->active; obs=gga-1:off_line:1016; state="active"; refs: d761deada3c948798b9f9195ec4f130f
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 51.8s; refs: 18070a8b70684dea9a4ab32a733c8185, 8081abc979d942708579661415ae7cb3, 6f37c5f3df674827b991b0d334315ddf, +3 trace refs
- **51.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2d0d9281332a4c9696acbfcedc603de0
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 09417704f55040c1b7363dbc64d803b0
- **52.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1044}; refs: 100efbb708284bc7b5c009ff28782ce1
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0fd447de0f894a33b7e75744362d80cd
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7362ac9ea02948298cf453da6b18f878
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8f83dcf809164c54b078f50a8ca11296
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35ee7be4ef54477ba49083b546675664
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cf447031e7343bc938636cd9e70dd1e
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4bb6b0dfa8394aa8bec327f329ef8e56
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4670f3a3483b41b6b7fa3870c7741a82
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0984cbaf4994b37ac701c7d6bc12d63
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8de4e21a5bea4cb0903fb9d440486fbb
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d857cb1bd57d4a50920294eebdb90f83
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 53.6s; refs: 9556d3a3237446e2a392c36138fabf95, 94e0182e7f37422da71172abf147ee93, 06c3415e02864b2788a5e48be047db3e
- **53.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d37410577f934290b8b5cd5032ad0450
- **53.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b491a44f7e2143b98f0d94393e419e63
- **53.80s | G2** Lifecycle active->title; obs=gga-1:off_line:1076; state="title"; refs: 88ef3603cccf4e4f83e4456079663f65
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1076; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: eedd11cca4554ff59e3441837af42a1b
- **54.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1a4bfd99290544b9a203b8f9a9c9d07c
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1080; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 54.8s; refs: 625f9e1ef5f342dfa1270c4030747e78, 0d35dda840db4b759d8d4d3aff807490, 9f7040d7f7604ba0ab6089dc982f792e, +2 trace refs
- **55.00s | G2** Lifecycle title->active; obs=gga-1:off_line:1100; state="active"; refs: 39bd39b114094f64bef168e9ca1728fd
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 31d221e0864d4893b79df6d04e229c3a
- **55.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 1104}; refs: 97fad45e35d0472b807770642566feb3
- **55.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 605a06ebd8a947acb394a8235a370db1
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 089f1e38196141b991d1b9cfcadeb79b
- **55.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cded1b334194449d80e50ae3f5db09e7
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 4b3523d9460b47198f5854651ab9d6a4
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d42981d42df84cc99f50115bdead130a
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0c5d1872445f47ae9efe1ef2f04230e6
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fa197952a3c4df19ab07fe72328dbca
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 45d645f77537420a857e0daf2cf4bbe2
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fef5818a246748f8aaa71cdd19ef14d9
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a93f4b07df24b49ab02cc543fb8df1c
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4eaf1f6ce20b424a9f28c0125c6628dc
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 425429a9282845ce91afc3343cfc49b4
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7975803517374282ae7ba7cd0914bcfc
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2452d41d25ff4fa4b601d70f6acd6882
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6c5a25585c8a4ab586d452961c8b189b
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5338429287ea487c8ff6f39051994185
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7501e4da2a924da1ad50839768b1f2f3
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9f97d1bd17ba410d8501a56aa4499c8a
- **57.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 489ba2904e2a4b25a2dfbe5308239d6d
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 57.8s; refs: e8fb54422d734f6d8f474d281b5ae2c4, 82606ed5fdea49f0bb405e4eb4c43f91, d10708a50722462e89916c3b7d4eebfd, +2 trace refs
- **57.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f696dc04aef432ab49c3bf2c69ae2c3
- **58.00s | G2** Lifecycle active->title; obs=gga-1:off_line:1160; state="title"; refs: f8e0fc1bc45d4882847024a09d52b656
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1160; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a320e2630fc84a0990037d0df1ad960d
- **58.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 8cbb911d733e40f7854a0bfe931f8f79
- **58.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9b2c011ae47d4b988392e81b1591bdd6
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.0s; refs: de2edd938905401f97f92c1d082fe37b, 51eb3b987a8a443cb7ff16d172d387a9, 5fdb619f9f0440449dba62e9bca4292e, +2 trace refs
- **58.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 46c8d670822246fba1c4480a5ca8e07c
- **59.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1184; state="active"; refs: 48a75578e8794e49a1276112e1e3d0df
- **59.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cb4ac7af6d24bdfa9be0ab858336e84
- **60.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: bc4230a786044e488f3ecaffc8b7390a
- **60.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e14d627717284b3f938497c99b1baf0f
- **60.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 60.2s; refs: a98f0e528f8f4bd3a3437ec2671ec2b5, d0cf4e11b53e496283d05ce66d200195
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 61.0s; refs: 8c353ce0d9574eca95e79e34d0aedd04, 36fa5ebee3fa44a5a9b3330f788abd91, 31095230aaae46c1904759cffc8a9801, +1 trace refs
- **61.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39a8879d48c34af5a5b80b4c036dd0b8
- **61.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: c81305986094461daaa8d0a3fae22194
- **61.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a2e0ca1984c94d79af50f51ace7fa735
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 61.8s; refs: e325ebd5259643d5a389b741ce3fbf68, df9e66b23265475ca02d44bb9186ecfd
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8336402202f44abab32a5911c360aa3a
- **62.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1244}; refs: 67bacd0326b4474f816993e8361992d6
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f260fff2ab0146cfb24a0a4b44b9830f
- **62.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb855eaa109f4758abf1a1c26439fec2
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 30ac20805bd8421f9b8ca3852c139ae0
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c60c6b5193d741f5b11892957722514e
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79eea00b7eb84b4dbe325f7e035b5495
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1644ae6327a4f228ca5be325d77c63f
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 990e9e8cd9a54072a5ae6e53119bfaf2
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68b9187f8ddf47298a86eb0468e64d9f
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e3e5239f1b34f4ba365abe6a9b683e3
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8d4f006628a64f44b53164acd1b490d7
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1264; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 65.2s; refs: 87ab61fe1643434e83bf8af3b2fb4539, 25f1dd552da142d79851d3fc5af6e095, 04379be4889948f8b32ea0dda8bc46d5, +8 trace refs
- **63.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d35a8cf830364fd0a7c54a5e75dddc86
- **63.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 640a1faecafc484a926d0e7c76b0246d
- **65.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1308; state="title"; refs: d36c90f71319449bbad366a61d866bdc
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1308; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: dbaff7d7b9774dd789bdd2f52ac9a591
- **65.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f6bc184c64ce4412ad7d94fbbc068669
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1312; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 66.4s; refs: 5db2cb6de7754086ba089ee48d6e44c5, d960ca78befa4090a579c940a0100517, e72308a3c0424c03a0b39b6d88ddc1ff, +2 trace refs
- **66.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1332; state="active"; refs: 18a56ba27bfc405db5d82f00bd65a058
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1332; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 66.8s; refs: 52ec956ee92441ee8c5af4f7bb435882, 3d0718e0b8b34f3c8e45cf2a8b66c7ff
- **66.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7d94b744b6da44a18f088312d79482be
- **67.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69e2bef9d2404bf79e089ef6dd6ce5d4
- **67.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 832a1352651240f4907a6534de94ecc7
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 124057807e9b404aafe0249c496dd442
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 44476905aede44d8abada8deb0d91187
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec826763b8444e898235494a3aad208d
- **68.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ea95054daf234597bddad884bb6453ba
- **68.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 69.4s; refs: a5168706610f4793a3493b8399d8253c, d4a5abb0d58748c5b128cf8c9b7064cc, 8457c82000294d04b5e03c0724405320, +3 trace refs
- **68.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c80d6589cc0c4c5494c13f9ce201747c
- **69.60s | G2** Lifecycle active->title; obs=gga-1:off_line:1392; state="title"; refs: 700357ea49b9489f9b873f202b12e7af
- **69.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1392; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 586d97f74f164f0b9e6b0ef26a219419
- **69.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b884a482fa3940e09e45ca98fcfc55a1
- **69.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3a3d5e62a1cf44b69fb56ec7d2db5646
- **69.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1396; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 70.6s; refs: dd477baeece7493587650032a851ef6d, 7daf21453efb4a4193ceab3cc61a97f3, 9fe3512f04bb4dd4b30bdf5bc7ebd8aa, +2 trace refs
- **70.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4214bafcffc342a2aa9ff36bff53ebab
- **70.80s | G2** Lifecycle title->active; obs=gga-1:off_line:1416; state="active"; refs: a5e35734ddb74a4ea4541c009db21f36
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 71.8s; refs: 8f67de1e81b043259774f01ce3151ecb, eeeac1351fb743c29b21cdd0084c243d, c62f1db31ed344919db8f9db6bf78a61, +3 trace refs
- **71.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 672df0008f2f4f2dacfb80db4d6ab148
- **72.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1440; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d08d7ca84e304b7291ab968dfd38984a
- **72.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4dab34b98dcd4a1b8d5d89d986bedb98
- **72.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 811de8294ffd438baecc35ad460a1d95
- **72.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5df7c495af8c4cdab66e8632f86575cb
- **72.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd1be327b9f8438db3e24f694a4528f1
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1448; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 76.8s; refs: 44e4e5b9d08341d7bdfe4e94814648da, 3c9ca272280a4d97a37d141cfdaa0dc4, eb944196f53142269ebe3c1e27aea837, +20 trace refs
- **72.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 15985fad66f34088b1e22d2f760d046e
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8affcbc09cd47828538fa53b128d637
- **77.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 21ecf1afdda845dfb359dc666da9b38e
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63c76533316b4e81a1f2c75b214c670f
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: f4d166b85bcd4070a0f84591c5e35b22
- **77.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7218641389da4848a2829e4945521da9
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 78.8s; refs: 8c4e0fcd22684d5b8b5b44f9d5abae47, 8ddb9647291b48ab8de3c10b77d3f998, ac33344241bf46c7bf8e306ff51df51f, +2 trace refs
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 12e8713e68d347b7b5d405c7380170d7
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c69c25f886384ece8598c145147481f4
- **79.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: aa50c393c7bb40bda443963cf9a560b8
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 758225f4043a4c88ae4595a8f77001a2
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 695e17ac4fdd48728c2630665800db2f
- **79.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 80.0s; refs: 63fe8675455240c9b687fb466dc54672, d406acf2988a49699520d3656d2252e4
- **80.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1604; state="title"; refs: 40028ea6a1c74b77a80ca5c89a720abd
- **80.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1604; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b60662a4ba1242f4adf286059b3c60eb
- **80.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 14bca625a39f4476a1ff5a27c098ac49
- **80.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 43f3528c2fed4a45b53b2d338c683f3e
- **80.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1608; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 81.2s; refs: b3c1a6e0d2ab432484f02ab8d8cb62d6, 3de193f143de42c6ab0a0c39a8766790, d690cb0b45d647c886e83de05be02daa, +2 trace refs
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 898844bed7274118933f1be7970b55a7
- **81.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1628; state="active"; refs: c9932278fa3841428c8e90e99c50e1f2
- **82.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1640; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 86.8s; refs: f44715ebbd8a46dca3fb26e8b8aa3b95, 7e3365e4592a4547b94bf252fcda5ace, 0bea6005b86842d998e573deb6adb666, +22 trace refs
- **82.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e3528790640e48f5a18f7771ba525a94
- **82.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b6d5bca86bae4d3b95ce3cd22bc5c2c5
- **87.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 87.2s; refs: efad2b358d5d496a8b2ebfdd8b6c50c7, 7823534217f146bd8091715335a9e2ed
- **87.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 991bab8d42af43cba3dc58fa213386bd
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0ca44297d1a4cefb8cb50b4011b7ec1
- **87.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 503b060cd3204ec59000e34607973a36
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 498f29fdb05f420a883daceca097908a
- **87.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6dcb8ca06d3a4a599ced6a5fe42a9351
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 89.0s; refs: a097a4494f9144d68af6e7f62f204e5a, a5bbc6c1be1b48539f3854b38af8a6ef, de19340ecf3549e483bb60239a2171f1, +3 trace refs
- **89.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1784; state="title"; refs: 6bfe6a9ff7d74f65a92838a79e2115e0
- **89.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1784; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ecfd080bf87141228fbd55aae88dd64d
- **89.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 4157a438f57f4d2b8b7a189f52d90ec5
- **89.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4d44fb7648624c799ba513219a73f378
- **89.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1788; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 90.2s; refs: e49e79a4d814474287d1bb7efdd5eb59, 4183adb460fe4fe2b002a397619014f4, 501bcfa31a1046bbabd703468e36e869, +2 trace refs
- **89.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74bc5c99b43049b3939ae63e4dc044d2
- **90.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1808; state="active"; refs: 994be90573584ff2ab53cf7ec025bb7d
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 91.8s; refs: b7baaf124408492a8e961bbea03cf46a, ecfe294d43194b30a92ac87e1e564147, bd16464de2de4f6cb28be21cd98a57b6, +2 trace refs
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0b856ec1d0754fa79cbfaf4649d0933b
- **92.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 8a74a43d972c4b25ad59e4dceebf6d51
- **92.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 1844}; refs: 92d9cbf870ea4d4d9b6fe69234f05299
- **92.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdfa99940a5f4f14baebcdca4223e798
- **92.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f087991b880e44aaaa2bf06c281ceb2a
- **92.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 9b12f7c8962549608a7ae6ec82b7a73e
- **92.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2efb200497984247bd46b5024814b8d9
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 232632af89a64ed1844de144f0182259
- **92.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a0d822b0ee6c4a8baab59b35e49a984b
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2c65a017ce744971a526a4f7d94d1e57
- **93.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d7a3d07bd62417894384b3d59b94970
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b461bcf08bd64e168aed24639df06c4b
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1753a061a9a4bb08f47c84a3f75bd8e
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1864; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 396fa5cc013c48dab41abe35fd159054
- **93.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26c7d41659f547c8b0e9ebb23bcd628b
- **93.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3ebbfe88b88a4d6a95373eecfa7ffa11
- **93.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eb447294fc8f4a4bbe409a654ffe8216
- **93.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 7940a2451eb04bf4a3a01301fb22de21
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f104a306d3b5454ead30e0bde248299a
- **93.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05c2378885b0406aae09da06bf0673e0
- **94.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 323882c9f2f84792bdc3015a0999848c
- **94.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ebc3dfc6a177434a830e20c344e82197
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 449920c48bab4ac3bd544e01e1cb3fd1
- **94.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1884; state="title"; refs: f12e8b16e80348c19821adb0b5087bfc
- **94.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1884; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: cc068baf9f454829b61f1851bf8c1b79
- **94.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9736402e7ca04e03bc04a18a32b36c59
- **94.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 10f8962f16df48cca408de195a5c05f1
- **94.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1888; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 95.2s; refs: 4058b337941c489bb207be50606ff173, 1af8fedff1a743f4bf1634f1e35d21aa, 877dc8452bb74524a2300379d0e40b8b, +2 trace refs
- **94.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8c5ebaa1d244031848769cbe86e6206
- **95.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1908; state="active"; refs: f46b9fd077ad446daf0bb77db6635c08
- **95.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1908; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 96.8s; refs: 6dc2d34c058a4272b763d39b412f0c94, 3d97f569b5db403f98173dff52338bb7, 9d3bbf22af744ff6907444eb0525a671, +5 trace refs
- **95.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3054fcf707ef44b3b8de3eead249d684
- **95.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 83b9dbde846d4ae6aef4865dd164b67c
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 99.4s; refs: 803a5c5ea1d7416cabf472a5eadb3a17, 1d55396f3f99403c90d8e63724e01b5d, 3a3b6b38df8747e1a7e4d80bb692efd2, +7 trace refs
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d8329a8c81c246afa03df59e7bcfb4a1
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e73406e6e71547f5a91f9eb14901f1d0
- **99.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: ed6febabd8ed46a5a8ed65a5df1bdd4f
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 101.8s; refs: 6ba423d429b04d058f7d84a8e9723020, 4288ebb325404905805cf1f586850022, 16f67e086ec344a590dee325b390f824, +8 trace refs
- **102.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 98e392a1e11d42b4b4cb867402550aa0
- **102.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2044}; refs: fe395d12b44e489e9df447b843a02a05
- **102.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5f0b07289bd4e8cbdb132364a7aad75
- **102.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9002557dd8e434eb099104cb5e42921
- **102.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ff4e9767ec87449b9ad2b2de15418f07
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fee862b69e6411b8d3c3f17e19fc287
- **102.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 176d950a8ac945e1a5f277031ed10c19
- **102.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dee16338f8ca4c0d9f5a26dff038673c
- **102.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 137c84ce69ae43b796315335130b1166
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95e182343ecf431e830121acab950033
- **103.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13f41d16b7fe4f0ba58f1f0da36dfe49
- **103.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b196485d479444d9290e3560fa4c1a3
- **103.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2064; state="title"; refs: 7a8b06d55d6f42ed85652f7a02d1565f
- **103.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2064; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 99d6c5e0d8034f5cb68d5b4a45a6b39f
- **103.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 2c0efaaff1e54661a1955d4920f866e6
- **103.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 24eafbafcc894ec5a769dd3c85fe8416
- **103.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2068; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 104.2s; refs: ab84985b3fe04fa4b59b854eab8f4b42, c9ba8a7287114332ab59edec5d06c1e1, b15c52a0eaf041349c77b313b5ad1efd, +2 trace refs
- **104.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2088; state="active"; refs: b5b513392c2548648068374375fcae59
- **104.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f3a6ba6780fe4342b769fffc9309d280
- **104.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 2092}; refs: a334f23eeb67430087853fb2d7efb08f
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 926e7ae01510426186607ab2ab0ed051
- **104.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9b5bf6ba656e47568808bbe4fb842338
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b699373ee2534402827acc48ef748860
- **104.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a248151d1b3241799198cb096c889644
- **105.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f96fd73ea4f142009700d18a09670ab6
- **105.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 257790145a8f4b11ba384a6477b15117
- **105.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c669f34633464dc9a47b6cdde32ad709
- **105.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 36ce27af3454452aa4e8ceaa3f516446
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67f491fae48741bcb1ceba0fde1b9c45
- **105.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 701847df13ce4dc1863e86696b813b02
- **105.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b0a2372327e480198ba3f7dd9c188f9
- **105.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 6f6a85cd4d104e128e51ded7a86077ad
- **105.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c16323f1a2db4630aefbd21a02615732
- **105.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 10654f2f48d047d19d7ce82a6c76e13b
- **106.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da6e4e0e240543c6872f3f485be2fc68
- **106.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 49d92e990a10440fb954cecfadeb688c
- **106.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 685d287f6f2246229850ff8221cba372
- **106.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8834c056769e47a19a7be4ed7a816078
- **106.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2106cbaf6c8d4e05b312aa41c273ad3c
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: af7a1689d759437593c165e1cd45d14a
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f497af5be23e4831ba40acf983880a5a
- **106.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbe23351ebb34f51a7ac8d4e52d9b55f
- **106.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9289fd121d424aec8aa4f0ba0b59f62a
- **106.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b382a3067d6143279a24e30c02b44f79
- **107.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6bfa333d75324ba49b6909b417db7820
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d0731cf3b80e48048527859a9939e7ba
- **107.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: d075f1df4918487ea302d8e41f87e20b
- **107.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2152; state="title"; refs: c4c7917919744b79b925a8eac4ab2639
- **107.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2152; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4f63fa7772494267a641f16e9ce98e05
- **107.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 0c4c4b31bbd54d119a5fa220cd8b56d9
- **107.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 51c80f9eb6a941a68a7c1746efe43ef8
- **107.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2156; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 108.4s; refs: 054810ffa0ee4390ac8b627ffdfb4851, 750037d299474a31b5aa1c9b1e725406, 031bab8d9c484414b610b4aaf6f19384, +1 trace refs
- **108.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e10d9756b9f47e197fdeefeab5e8f56
- **108.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2172; state="active"; refs: a766b0bcd0a14bad8a8064f8c3ddb1dd
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 111.2s; refs: 5c493d4db2054e3eb8f248c3ef7aff23, b2271322a4c442929f9b1e0712a70cd6, 5f1439b321a241d2ac99aff58236d0a7, +11 trace refs
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c78fb9b632fc40518d561388e23be8af
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a849286c6983496cb18cd70f10bf651b
- **112.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 82b3ce098ac4412788481ceb59b7583c
- **112.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2240; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 4f62d56f352a405a8e939d6af68e67b7
- **112.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 276471ea04cd4279b91d5646c1ab9072
- **112.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 669ea69b2cb9465ca7a5e6dd3840ec20
- **112.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da6eb6f7b36748a8b8d3a3c9126cd81f
- **112.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75d7eacf2585429cab93257a278a1c6a
- **112.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2248; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 115.6s; refs: 17b6a4b46b0a4d31acbc96771396c5e0, 5daee4baed2e40d9aa409669712a9a37, e6f81f582ed642c3b8081a6881ab15f5, +14 trace refs
- **112.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6dbc6be12e0142cca45f28bfaeb50055
- **115.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2316; state="title"; refs: 00c67f5824844123af626cefd4e5b47d
- **115.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2316; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f557ed52f1714c68a5efb0d6bdda29ec
- **116.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 282e5b9f38894d27aacfaf3da60a6f27
- **116.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2320; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 116.8s; refs: 122ef9dceba94e5cb55de3eab0125630, db6656dcf1eb469197bfd4c36301469a, aabaef3e1c6b4e8ca73e5dde3eb271b1, +2 trace refs
- **117.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2340; state="active"; refs: fa028e0d07794d17a278c7717d0a1680
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 119.6s; refs: 38b30d2665c7479884c361efc7199ba3, 1a9cad1386c14d9ebed13e1e691552a3, 266055f072414d6294cfe15747772478, +11 trace refs
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7646e0996b4c4985be55e0b0769e4806
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 1fc89e668d4d4f1f8a00f3fb0e15f813
- **120.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 0f4329bf10184d99bffaf58f6fcfb54f
- **120.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 121.2s; refs: 5fe07a40a6aa477d8f63a66f69b82200, f8d2266ff99a4c8eae117b95e208b638, 1ae6221dcebf47bbad571deef0e86fdd, +1 trace refs
- **121.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3730ddee83e4df4a9c3681ddfb3ce63
- **121.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 3d7b87e6781843c4b141223eb897790c
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 121.8s; refs: ab4e86cfd53d42e59a9c96d7d5bcd14d, a865ef92d9994ccda71706fc6012fb5b
- **122.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 980e32facbb6447c9b25d66334ffb9c7
- **122.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 2444}; refs: 15fd20509bce419c878cfa5d8c1d02c6
- **122.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ce5834244d694581b37ca4fd391f712d
- **122.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bf243fff24e34849a2e57df03d8f76cd
- **122.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 6f3e8e8a824f40b3b4e351eb2cefe8e6
- **122.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9a014e1759d492390529ccb3c2a026d
- **122.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 78484dd280d84320a7130be42ac3cc81
- **122.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90c91e3b29c04bba8a4670682375e4fc
- **122.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 5d7e4e064587400290d5c4c8c9444c7a
- **123.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d586a63e2334ed28e83488cdc70b842
- **123.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0efe6587a1c4e65bf7246bdea64deeb
- **123.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 438ac16665ef4d23b8229805a0c6ce4b
- **123.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2464; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 124.6s; refs: b48f8af5fda343949588af265e311be1, 51cf2ccef3564c47bc6df5fcf1932414, 6bcb62cc141e40fa86190a7ea413ddb3, +5 trace refs
- **123.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d00c30a698fd4fb28348107bc2cf618c
- **123.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 01a1862c3038495db5b57683cddc832d
- **124.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2496; state="title"; refs: a9b440fa1c294def99a4ca117c92f66d
- **124.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2496; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5c4a37ddb4e047a0ab3f72354012034c
- **125.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: db226cd26be34c578dcf061534f954c3
- **125.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2500; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 125.8s; refs: 388b80148074497c9dd216cee0da767e, cd4556dad2a24cac831b1ef9ac6d00b1, a67211af2d42435da0346d8b0b3a7ddb, +2 trace refs
- **126.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2520; state="active"; refs: ba234272b561497d8ec385f170bfbdc5
- **126.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2520; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 126.8s; refs: d9698d0d9214409e90989fdba19ada8e, cf21b465c00d4889984fcaee55f88348, 821da3c7d27c4698a8de42b3107f69e3, +2 trace refs
- **126.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c2e4683be16747ebb2b68a6abf1ce1b9
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 624b8e580b584848b6a889e2ef30d0fe
- **127.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 50a527e3821746a7a85aeafb27f994a3
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f005cc176dd40839a19c12543a51867
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 128.0s; refs: fb8a5ec1915e4a9eaeb0ec60bed3af2a, a7f03f55bfe34d62abcfec79d1b2306d, d7d8a5e913ef4690829091d5005ccc53, +2 trace refs
- **128.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e28bd36135e147ca9ae6959792909609
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 970c0f765b96447a8a8d3a6ab41f7895
- **129.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0170ec327734aa48fcdf1d80d88680f
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: e6072caef39348b8afe52f6bc3df0117
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 600e7250501f4a1eb9f22f591b6f4309
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 130.8s; refs: b82706252ea5425ea1ef2680fca2be84, e748231ebaf247c0897bef496208f9b3, 7cd9378ed0c24c4685b2f1490d6fd925, +2 trace refs
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50b412b5933c4e2991a5e58b48fa73ac
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: abe92201fba74919ab80d8d5c59a36c6
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a88fdaa8f9d04ca8b52af8b4ba415b83
- **131.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 371bc25deb8148fb9f83d79f87253b8e
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9341c8fc3926458383d3d5d2a0293fb7
- **132.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2644; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: e3feb47821ab4d45815039e414d3c0fe
- **132.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: cbf9ab1c413145aa8c04cc3d78191d44
- **132.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 08f0593cee9445b38c9af324c171d591
- **132.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdb97d85418a427e86ccc9b479e45977
- **132.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b660e881541d4a728846f84cbfc08f6d
- **132.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2652; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 133.4s; refs: c880ce8579f84b068cbf16d07a5bc612, 5830ab61e60948c6a193af504cfe5994, 7aee2f49767c4f65acc458ad89559bff, +2 trace refs
- **132.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 417432acb7e7408ab2f29d0e2361f83a
- **133.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2672; state="title"; refs: 78a60cad68aa4633b3c99c54635aba8e
- **133.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2672; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7961d67d47b84306b15f3581e301d29f
- **133.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 36eb60aa32f7499d8227d3f021be067b
- **133.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2676; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 134.6s; refs: 70405ea728294969915b5f57d3e20eb6, 7a7246d889864b6aa00e844f77dda69a, 48ad4c739c524658b5947c9a6dc5d25c, +2 trace refs
- **134.80s | G2** Lifecycle title->active; obs=gga-1:off_line:2696; state="active"; refs: 384ab93b1d764c96a785b8b6c96d1255
- **134.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2696; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: afe0e6471be44c9985f9216a8ae38bcd
- **135.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 2700}; refs: ea50da9a329b4949a3f324c7053172db
- **135.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3bd1f779d7384ff0aef2fda7e64965d4
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 02a931fd42804b9db699a0423fa40d86
- **135.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad350d35bcc54f08b4b4d88eecf3b0fb
- **135.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9327ea5c6df240d4bde8b6300bcb03b7
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 596ded1b034a4511980336fa5daf6fb3
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbf435969cfa4ffa9f12cf7e7cf81bfc
- **135.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4335ba9f232b4fd7be2d4cb6bb4c7c26
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9a48edca661f4762b302b937aec9d1c8
- **135.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bb7e1ac3d9a458a9962f06ce63c24a5
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c3f16e38408456fbdc6f640437dd63c
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2454b736e47487baea48da3e96d4169
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 95720240b4f14e82b05ce42aad7e2c49
- **136.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb77ca029168456f9895800af250dd26
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8903df28bb794247a5c7bd413faaf27f
- **136.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 810bf20cbdd045a0a273d680b818c90a
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 664f2020d05d412a9ea36b816c5e6e7f
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b7c552977a9424d9669b8a03f1a5360
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 059769ef0ee546618b7ace81f64c439c
- **136.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a9c151c9168a44789e7efca03ab89a1a
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: bbe6d94976a745baa40c26988255120b
- **137.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 66168a4c4c0046909608c5e1fa478c85
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43a5745765ae48609271f80dc6430001
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32867b27b9224e3c8cafcc75f4c451ab
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: b740fb32fd8f4deda683d98d21b6ed0f
- **137.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "mouse_endpoint": [320, 320], "release_at_end": false, "st; refs: 349d53e14e6540c894c0f6096ad6b2da
- **137.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54d8fc113ae74ee19ee7be5bba1df151
- **138.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 226a62f075c2446bab88cc483806f10f
- **138.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2760; state="title"; refs: 069d45c763844f9f94aeb792a64a4199
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2760; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 89db88c4432e44fcbae7440dc628ff7e
- **138.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3b300632fff24c168f6b2820b9084e12
- **138.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 359b15457e8344e6989812fbc23fd699
- **138.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2764; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 138.8s; refs: bacbd291fd344c10aff31547246f62dd, ff35639b21d04381a890683285b2faa0, d7ad57323e2f424482c71c9d7d94c1f2, +1 trace refs
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37ba95a1b9154f03a2a91d5f653a6f9a
- **139.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2780; state="active"; refs: ae8a79757c694cc3bf4e56a255adef34
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6f94ecd41f344e62b37e2fbfef26cc45
- **139.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 6e8c18e024244a349e458a919062ff9c
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b072d53d932140c2819a4f13f6a00505
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 92735c8220624b1fbabafcdcf9c66125
- **139.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 139.8s; refs: a3a5ce5a73d44fe1a2ee3ecc5a95a67f, 40ee87916c1c4b5daba101f5807cbce5
- **140.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 454440cd89aa4f9497adb98a993ac675
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 57028eca248141a09267779e5374c3b4
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 5bd451fcf9404b8ea7e134f3736b329e
- **140.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 141.2s; refs: c5724358c9304cfe8f9b5cd7fb2688b5, f43eb70537414b0984e59318667c0f8c, e103d64446004123a0c40f82300ba193
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e3d7a0c8fbc45869536f50ea7d8ed8f
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 141.8s; refs: 9d5fd436f3194843aeb06fe027a036a9, e79c9c0cc4e94ff99d6022c73b14151e
- **142.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 52f120e7c4244a87a27351048feac0da
- **142.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7929e233c3624124b4167b9ca4364bcd
- **142.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2848}; refs: 88f72c0da7b54905b56f1461597890e9
- **142.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7266c9823b1940a68ab2c3cbc6a2d066
- **142.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eacfef0061f8419da15fc4f3a99436f7
- **142.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 83a2a99b6be84fdc99d388464d1e93c7
- **142.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ea0467510ba14e1f962305465708c018
- **142.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84cdbabf340b4214914cfebf915301bc
- **143.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0611dc7924be4004bb76c008d897b3b3
- **143.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 176d938e84cf41a2989a763fada98f70
- **143.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01ec88790445415ea4e89ca3ce4c686b
- **143.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 061f394ee7ba4bcd826be3333ce6967c
- **143.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a28a497e97a54336a075e4413ee75c0a
- **143.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2868; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 145.8s; refs: ec5adfc23a694d94a47130dae8cdfe2c, db6ade7e7e5740aca7b18fd398db7803, 0c55cb3529084ed2bde4f6d6921f833e, +10 trace refs
- **143.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9bb436b67e0b469ab9a011710cf2156f
- **143.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 71305fdb997c4549a96914f22faa22d5
- **146.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2920; state="title"; refs: 68f3288c04cb4fe9a4b8a449de59e44f
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2920; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5f4230749da6462d8885b3a0e273cf08
- **146.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d8ad4d78b53848db8197d96da62d026c
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2924; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 147.0s; refs: c6ca32d543474ef097ac65d40b4017ed, 8c3093cee8ca4ddca6775920df1c0be2, 7852e972aeb04150ba1c5c2ba094371e, +2 trace refs
- **147.20s | G2** Lifecycle title->active; obs=gga-1:off_line:2944; state="active"; refs: b2d7c9f252b84c108c7fded19e4f129a
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 17 times through 151.2s; refs: 155380c5975945ac98836e201612d456, 2c476f84c7e142cd94cd0ec4d1901562, 9105efa7dc8a4c759b451370b3cc89b8, +14 trace refs
- **147.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 313ca778510a498c8b5323b0488f4a70
- **151.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: df95d99d4a2a4ef7889c6d4d95725ba3
- **151.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 612d679b43904380ba76e6db6e56bebc
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 151.8s; refs: 515c8350d04247219ae53dea72788936, c36f8eb22b4e407e8896757e4ac9a54d
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e5e11a912f73438d868cd74725db5714
- **152.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3044; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 4f5cd2080ed9406483e3a57790d009c6
- **152.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 3ef123d875ac40418111ef014eee6247
- **152.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0378f0d3939d4f2a8d1cd58eefb1d484
- **152.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d728a69a69784a309ee9aca793b48a50
- **152.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0a8c541f1c40474b985a6b9e6046cc02
- **152.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3052; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 154.8s; refs: 092fbfb04e9341049ff8744ebd106790, db1c46c077e241b1afa2fc3f7a0f1434, 1478c970e30043c884e7f05546d322ed, +9 trace refs
- **152.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cf3ae6cbc01d4514be63a327f2a75871
- **155.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3100; state="title"; refs: dcb5e7d1e2134b8992b64e2d6c3f2004
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3100; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e779f841e526417f85efd88e3915e230
- **155.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 69d0705c691d4cf6bb94ac15073df22a
- **155.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3104; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 156.0s; refs: 20b614b746d3400c83c6cd229eaf83ed, b358b94c64cd4f0aab03b7e142c3360a, 066f2fbd34774d3eaaf6352c27be4320, +2 trace refs
- **156.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3124; state="active"; refs: c02fc5fbcdca4981ace0353eac050996
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 6d25531ae1d9419c97df8cb501e83db6
- **156.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 3128}; refs: bc30f5820bfe4f4f898f6620572201c3
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8cfd4ef2981a45ffb0df6fbf3c899962
- **156.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cddd1a27eda640be8b3124a440f8d098
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6702329ee2144682adf01b6ec6506cf5
- **156.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e9365d0129394d3a838b91b64540a369
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5eb3cd77424546d092118ab86e3380a6
- **156.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 373b1911937148f2b9d9efb0becb8e3f
- **157.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c80fa43867ad4d5294793580135c3935
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 870dab429a9c4dc2821d46a6d5b04e86
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7455dcedec4483f860539d8414f4c0c
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 157.6s; refs: 9f9e800962de49aa8875e22be923dd39, fdff624f0ae14398883228edcbc9d1d1, b8d5dce35b3348a9aacd295ba7a46524
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5037c80231545fab01e8f9b7c308443
- **158.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 23c41cbb0c6747b59d8a23ff19238195
- **158.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 471c05a9945f4dda96916733e7b07ee6
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42094e438ec2495f9abd371d5916cd91
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a1e8cd5f6fe48e58e8e797ef6c1a7a5
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 159.4s; refs: a5bfba588bcf46c18b13c40d5580368b, b627d505e0de47778f72fdd227caec07
- **159.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3192; state="title"; refs: b628e7692cfc472485029fcd1564a078
- **159.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3192; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 57f6a5c116ec478b98b42c25d862f03c
- **159.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ba8e9fd30f5f4746be3e6ba9881b981f
- **159.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3f4a2dba84f642a7b4da7bc2046a9631
- **159.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 160.4s; refs: 09db35d480a6498684900735efb6bf2d, 50f530b1409d4846b583f5e71edada40, 58929be85dd346e9826aa76fc8f1aaf5, +1 trace refs
- **160.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9eaf9a48968741ec8a50f43923cef289
- **160.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3212; state="active"; refs: 18e631828d27401b9be7e3e2f0542af0
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 162.0s; refs: 1c63023f90e148b3b3950c5daa27accc, 502ef27d095948f2b07cc6694b320acf, 8c57a36855934fe789e7ff59fd6d09e7, +5 trace refs
- **160.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6129c566c1994219884eb52fac57f8e8
- **162.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 44bb2306c0b3415a86efc9582adf34d2
- **162.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 3248}; refs: d1ee0c7b791d47088f4a56f7b809db8c
- **162.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f63e37ba1734075a810e76d139fe348
- **162.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0be45ab81dde47fc82f825567784f08d
- **162.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: ae006e4dc7b04338992542e217079c95
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b47f9496d7c4869902b42037aefcae8
- **162.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fb803aac7f7d4e0982bc75d4abc54deb
- **163.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4321a9d083064245b5def65d27c7fbf4
- **163.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 04d4b23545454143b8f36bd4d1cbb0e7
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a13fc6dd7926450e92a6e99c5e6f1bc8
- **163.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fda10d9bd944494294d61d0d323ab15e
- **163.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61807fcbdce948fcb66e453007036726
- **163.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3268; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 164.2s; refs: 379783b18e0e44be982faa90bd0d9a2b, 17b97b88c1834f1393da9021e513d78a, cef0d37166ea4369bca1a261ba5dfb2d, +2 trace refs
- **163.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 1a6f3ff3b3784cbd8f53f2bb7a56f646
- **163.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 119d0fdc3d834200810f3941c3b2bba3
- **164.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3288; state="title"; refs: 795e8ad530f94ca484f24e1513f56c72
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3288; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 41eea3e21e3b4042aab4804a7e140859
- **164.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 65024c0c5ad84dffa702f2de28835598
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3292; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 165.4s; refs: 265ec6aac14847edb92e0ba5f9595e93, 987cf37e98f94049ab83362c091ac092, c07af0f98e0c464fb62002ddfc0e9c1b, +2 trace refs
- **165.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3312; state="active"; refs: 1dc82a7d1c9f409983c2f95e3257b60a
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 5a110fb7e13e480787c0ddaa6e347d59
- **165.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 3316}; refs: 7597100fa6b84bbaaf5178fa2f296429
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f5af95fa8d4847eea6064755ada01282
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 27fa99df52544447b2174896b2ec547b
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3aab2b6619846a9a38747fa303e94c9
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 733543aa567f4c1398e5f7487b39827f
- **166.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be802c30d00d4d62bdd6f913ffabf434
- **166.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c935a1c2abf42ceba99428ddba5863d
- **166.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 050d3845177e40b291bb3c41c5cb7c2b
- **166.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7326143fff234a8e893a574c3f5ddf6f
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b92ca5e98d545e3a971328554c02170
- **166.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 32535022c43f4ef9b024ad99185dc086
- **166.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75353596d94b4651b45dd3defd030f4d
- **166.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 45dc6401c5f44b8e8579596f0671ca0e
- **167.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dac71a0c4a7540e983c50ca88271097d
- **167.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6293d58dca554d868f20e99664f7d3b3
- **167.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8cf7e303244043edb5230e075619ec10
- **167.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 168.6s; refs: bb8d6bfc5161443c97ec483b6e884f87, 48b7d208139740c1ab8baad016837a73, b61a8da5687e48b29e99098ead2fcb08, +2 trace refs
- **167.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 68043b517234466c90aa69760a2c04f6
- **168.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3376; state="title"; refs: b58fc59b9da14a93b381731d1bbf2a42
- **168.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3376; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: db13e1dada9c4e27b9bbf91d31bf9983
- **169.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9eb60631dacf4ab4af8b9ca5fa3225eb
- **169.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 47125d5b51bd435a9cbbfb8ba9683219
- **169.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3380; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 169.8s; refs: 9ccacb475c254bc7ab42b9a0708370db, 92156b664148434a86cc90f18e463c3c, cc6ebddd44224a68a49494adeb5855ec, +2 trace refs
- **169.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d928764d39ce4579b6fecc879a0762bb
- **170.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3400; state="active"; refs: 23ee0308a4904e349d36d72975b94417
- **170.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 172.0s; refs: 902192b4000840dc93c78d92d7dd4626, eab0f1f4dc874e49a62870188c045e66, f76c58ce900a467daeabd86989dd9e1a, +8 trace refs
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3b3c3f4183494d22b90837796190ea40
- **172.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: c1659fcefa974463ae7370c026dce424
- **172.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 3448}; refs: c5ad812084b54e1692c906e9b215d721
- **172.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 22e478fd646e479eafba3d38ce4fa514
- **172.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5861619b5dff434a995f07a32c764ee2
- **172.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: fa304ce3329d4dff8521f066e668b634
- **172.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9ce9e7177c44a9c9e94bb219020a479
- **172.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24fba6b402a8415696ece570f3a85032
- **173.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b49fa66dd9584716a13921e26a5fd11e
- **173.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: a5cf721ce58340ecaba8d17f5487de64
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b70253d9f40349f1ba7de0aef9f7bcd1
- **173.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3db7d5f08b74ce29805b35d30fad855
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 411581583a324361b6ff0dccdca29699
- **173.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c987bd0774d04240824b6a00146b060c
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8976f1e98ed54d43a2609435e9a74bd9
- **173.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4dd1bf2d79014dceb33d289a191ff7ec
- **173.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31bcfcc8e82f4b16bada2870ed8a2283
- **173.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6700b650c2c74f1b99f3bfdf6ab53aaf
- **174.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b710eb795c7b479f866cd5e2dc46ce1c
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7f515368c44643488d45e77db3457d95
- **174.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01f5395a14894ce59148aea605161ad6
- **174.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 082938262fa340308ac5113ca82a90e9
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc16c1bea24c451abdf9057779d2147a
- **174.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3939d1c30f841b38285ff8116042d9a
- **174.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3fab4d4d103146939d7a09cdde326e37
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8fb903ad8ac94edc83d5b05369e05f24
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 505a57d017b142ba81406665e7285c6d
- **174.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc4bd520a96548d493e107cc8ad4bc57
- **175.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b1277aab19548559f218c52ab083471
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c7f200ed0f724e9a94e7b4eb8725e10b
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 234e23954ade4da9b07fd34926c68a1c
- **175.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e5e67f05f9434d988ca44189eca65fa4
- **175.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfa1152a3e6d403d896180244b7446e1
- **175.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 793013e163974244985b83867ab4b526
- **175.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b19e80ba9dc406da7f32cb3a25e60a1
- **175.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93480a9d2e9b4190987e1b6ae452fdd7
- **175.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4926df860b934807aea0d990aaecc4d2
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ff80b9a1bf14c09b20750f3287d2a32
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 825401990ece4f66947574421b979e80
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0145aa0aadd24be385342a0474acff7f
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0290087a16e14d568a2074cab44ef3b9
- **176.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1130917949bb4b37bbaa483823b107df
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f84e27bebb34289a2c0554ae02ae5d7
- **176.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63e4d8a8f863440aa4313908e1490525
- **176.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9c26794cb66435293d25b19a95d2e48
- **176.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 645c2e91ff3c49ea9293c85fc9a58b53
- **176.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72777ab79c1a4b53b084d4e89eca7abe
- **176.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1f0d99580c554c4ea774819274bdf449
- **177.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8e9ee6797e047028b8300e377fc5655
- **177.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: a00d2c2d83d24fb6a2718d5cd3cddec3
- **177.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69fd90e132414ca5b97fd6efaacf1b85
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 177.8s; refs: 252eed66df3046c8934f0c978e6e4642, 0dc13c7cb100494fb995196d19455edc
- **178.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3560; state="title"; refs: 0722c666c6a7495ab06374415aba2fef
- **178.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3560; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 957f51cc84634b5ab77e759f00a0a1d4
- **178.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3c40b6b567ea401492261ceac2f01df4
- **178.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eafcf93d8c2d46d5b06f38daf39e1379
- **178.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 178.8s; refs: 11aa82d841c64237868e68713f8c4e2c, 761f9d61a2f04fce9c4b2913a14a1933, 8cf776876d284d92847dd0abd11b7a6a, +1 trace refs
- **178.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ecf259e3a22f4692ac923639521a93ad
- **179.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3580; state="active"; refs: 9ae56d5c810841949b7af6e89f316e85
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 15 times through 182.2s; refs: c62ce831bd3141e59a7d9ecaea7b00a5, 5e752bb998584309b694d8e5e75de592, 2b8469930c664bc3989145d7587ab419, +12 trace refs
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bc7da01e08844fd48a894ec68ad20a99
- **182.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6d57d52f2b7a493e9ee51bccb941d9ff
- **182.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3652}; refs: c688d1a8c3df410190888dc5efce3ab8
- **182.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31a18f55c994470882f82325afe30f44
- **182.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fed31ee90778412cb4890d0e96b3c908
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7c2798376f954fbea22d8c885358072e
- **183.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce99cb4356ea46ae856bd955f86c0f9e
- **183.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59709fe63fe5498fa8849fda17a88ea4
- **183.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b097db4f7db4de88023f189bcba223f
- **183.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4567b5002d3f4018b585df07de700d04
- **183.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ca294634e064e3bbe05e025202edc7f
- **183.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d42800099497431e9c0849cf0f483ca9
- **183.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b8a1c81ea1e48739cbbd6919ccc8ee5
- **183.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3672; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: ec1f37ed842741f794cb22fc35f12b82
- **183.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 33860a6d6769476d8f4c731463cdec4d
- **183.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0aa1438c195d43e1b682ccdc3ebcb88f
- **184.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4060b8ab897745a294b1c6699f174667
- **184.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3680; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e40c4c8910e8482c8a399355792259b1
- **184.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02c663989e424d0db5872b26bc75e461
- **184.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cdfbf97e171c43ccb7cb7b5b93020e77
- **184.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 189c154bee7c422f81bdd02e2d018c5d
- **184.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 621f2dd3fb2b439eb3de06c05138e672
- **184.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2d21aa1f3044c4389d474c65234a85c
- **184.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: edcef7820677459fa0ccfe4cc7eb5cf9
- **184.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ac8379cc7b74c1096143e7a1460d4a5
- **184.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 172ea97fa0904fc3af993c873403aaab
- **185.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd3e7c5b219844668cf9bf0e85ef0800
- **185.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1870cdaa7104f72908d54ce0007bcb4
- **185.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ea6fabd5e6647448a1505af46c381f3
- **185.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4e5460710b4340738720ad39c1e09e38
- **185.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e2447b7186724d85ba828961bbaaebad
- **185.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 90c937657a2e4989871947358be5479a
- **185.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbe00ac1c959486b8fa794e031c3bc80
- **185.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8376799884b14d0e9547088f371cc53c
- **185.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6746ba36314e4db8b63a36ae339258d2
- **185.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7735963a3df74b9398aac510e9914843
- **186.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afe7ba54cb0c424e859426eadf75e911
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3720; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: af650381a8a44f2baee01e2a0bafbb2d
- **186.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 00e0c2161f2f4b27991cf63c4bd69ec0
- **186.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: beba8fd33e68467c9faca75669e38726
- **186.20s | G2** Lifecycle active->title; obs=gga-1:off_line:3724; state="title"; refs: a1ed1873661f40b0888ccf0e322f9697
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3724; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f129eaf342a64f4cbd6e8e656843fa58
- **186.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3d85f4418aee4ac79a96c61095e84b90
- **186.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3728; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 187.2s; refs: 95653a376e2a4b9b9869ed9ba7f2f1e7, 9f61aaed949e498fa0a3b3e9da94e3f2, 5e22cc0a30e3499a9fe7f293641d5ccf, +2 trace refs
- **187.40s | G2** Lifecycle title->active; obs=gga-1:off_line:3748; state="active"; refs: d1a392d3c0db403980dcb0bc1fefe0e3
- **187.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 23 times through 192.2s; refs: e716b9c5a7e64743896c6c4c3e263466, 93ad0e19b83041d284cbdd41eec539d5, e67a4854518e41ba88ddcca09845dc72, +20 trace refs
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b17ba517cbf94436804d8da89d313223
- **192.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3848; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: cbabc159b6ff49f8842da6bc06fe321c
- **192.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0b6aaa3d369145f5b79f8e93de270096
- **192.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ad8966c775c14b49ac89c6b81b8a22cb
- **192.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aad47ddd51c243fbafbc523d3fe9f554
- **192.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d5f02aa6ff04a51bac55a9546afc643
- **192.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3856; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 194.4s; refs: 7e8ecf794cff46d4ad315839fd1ef7f0, b7bbd482e7bf4244b14cc3d5a027116d, 626fba2b4fdd494d93243fea8bc830fb, +6 trace refs
- **193.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 73135a16fb9644c984b41aec3957f9f6
- **194.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3892; state="title"; refs: 355e44ed25514bd8adb4b17f2279f9ae
- **194.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3892; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6ffc8118aef149a7a448a4f022d7454d
- **194.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7d37efd179ff42fab826e22c4dc091d0
- **194.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3896; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 195.6s; refs: 74b1b344b56c4816990e852c2310c0ce, 9320f0f111244a1d91289be585e31b81, d587fe30ab434ff5a057b08de7f9a61e, +2 trace refs
- **195.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3916; state="active"; refs: 862ae7db65a94bbaae3283c8235310ed
- **195.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 480bb783a25d4f9582b5c8c874606eab
- **196.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 3920}; refs: b64743aac3d04dd3ae0b5b92176e338e
- **196.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 979e76947eb344f7b77fbd4d38bc4d34
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de5a14d981a5462481bbfdbc9b408eab
- **196.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: edee245538504d37a07c12009b23de7f
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c898a9f79216464295481366e5a73247
- **196.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9f6c20e52d74b9d8216623715190707
- **196.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ec97f7c87164ee099fd3d1a1e2b96f5
- **196.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2876a1d6aff40b88761b864177f1cb9
- **196.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6fdc09d1c7024767ad542e75ea4f9529
- **196.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83b4d3fb9ab4461f92c254a941515553
- **196.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2be14b0e18946148ef5acc223ef9b99
- **197.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e9d7a646934846bfb5f658d168c6a6d1
- **197.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: ecdcb46575574b5a8ef3969b7d640c34
- **197.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc6ca8d9d1184bd38bc82131a6b934f9
- **197.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d651dd780fd14126a385efc6b8ee3b6a
- **197.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2f2e1134ca4342c48dde18a9eb6b0aea
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 201.2s; refs: c157df1e51fa49d4a35e26656f39b825, 250917a7c547494cacf35e0c64d1609b, 223dcea995f847cbbbd3fe5f5cf64db8, +15 trace refs
- **197.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f9d4ba352fe84a408b411afac9b0cec5
- **201.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4028; state="title"; refs: c39a984b1d4842eca7a2319a62f6ef5c
- **201.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4028; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 261d76e0ebd34f1bae44d6b9affeff1d
- **201.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 68c11f5e493b400fa81016af9fe541d9
- **201.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 66d9817fd9944297bb542cc05192d2d5
- **201.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4032; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 202.4s; refs: ed6b9733c2ec43d282bb483516e5bae3, 82e9a4b7eb784398a7d9cb6f26a2eb87, 0f233d802ff24a38ba8ca54fe3cbc987, +2 trace refs
- **201.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4298835c45af41a19bc4260cbe5ed95e
- **202.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4052; state="active"; refs: 73f23cf434dd422da630cc3d314a6db3
- **202.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4052; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 207.4s; refs: a586c2112857412a8ccada2fcf37f0bc, 72d0544e95274a9ab515e7d6ef0fb9f5, a99f30253303404aaf4c3513eb963804, +22 trace refs
- **202.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e4e50796374947c3b000ccab2bed8976
- **202.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4a8f2f988cac4f1cbd1f0dfcea8e8535
- **207.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc50ba1e5a8e416b83ba79ce6ed12fd8
- **207.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8766498623df4b81a2b3b9c4a95c5642
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61e4a22d4f75427498bab1b6073329f8
- **208.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: a9b0ea150c7e4405b7edb072ff28f775
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 209.4s; refs: 582807c02e1248919ae021436ebfe1a0, efa2c6cd9b1147e18f30c7c3efc5338a, 73c1adea83094071ac1fb06dba5d2c28, +1 trace refs
- **208.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a2caca89ef3e4a3c9f912b6c7b0af245
- **209.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cbf375f0f6b4ae7b228d1889e05c6d5
- **210.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 465a4e40944d47c9a0fd6b5d0cc80180
- **210.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3ede904368434c1a8c263d41666cb077
- **210.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2c840c50e7340258b2f4a62a82795ec
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 210.6s; refs: 3b49a87627434569a91ded01ca547bb1, cb68d039b81a460d839f12eea63df3b6, 817cfa316c3645b6afd5b7a1ac988038
- **210.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4216; state="title"; refs: b1cfe59a004a42468f33018345807c72
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4216; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 85ade5b14c7448b0a082ee46cb478fee
- **211.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f233468858fe45d6af308edc17fce363
- **211.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 644f737ca3084231a931651a5ee804e5
- **211.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4220; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 211.8s; refs: 14b48035a67f4037a33a4d386a7ace6f, 6eeca9012a3e4689bc3ced4df014b616, 3a668d3bd2924d918794739610d75624, +2 trace refs
- **211.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2657d9e580e84ef4b616703d86059e1e
- **212.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4240; state="active"; refs: 9029073d41a64412b8fcc121ef578325
- **212.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 212.4s; refs: 96559d13893d4099a1315d0a480043b5, f546a4b21304439eab3e0d7f6d14b91a, 714ce795fed94181b2fa3ef03699b36b
- **212.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 61477ce8473f4fe59693f067ce1e1e40
- **212.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 75fa94fae59b4ab7bfb884524779db49
- **212.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 4256}; refs: 53f77866e0644de1bbfbc11226f653a2
- **212.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e8c8c45314e4484bab68878be0e151e8
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39880355765c49fb82333af2f4191393
- **213.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 63bf21306f6949b09d91dddafc79af4f
- **213.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6427f23da96f44beb7cfff84cefd0a48
- **213.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a025c192e2f49038f32b6913e84db64
- **213.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3ee244823c14c1a97748dc4bd3bf6af
- **213.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: aa59fcf73e8442538521c1a80d139ade
- **213.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8965a8365644242b22d24ffe8c7af86
- **213.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 766f532b065348bf997af7fa41f7995d
- **213.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 972b17462ef941b1a3537fcde3234084
- **213.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ec45805deaf24f3e8d1bf880cbdadd25
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2289eef9ffa4901a81dbde2ce46d4f6
- **214.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d4b6f1493844d0599e5fa7c300e31fb
- **214.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78686903a99544a6808724f244ab134d
- **214.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: fb34869ac0e34ebca77aa63bc2fc8468
- **214.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e5e372934f14456a3e4eec2c936041a
- **214.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7aa5fc32acb4b099e4dcaf11d5de19d
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8342a9d1b87f44b28bd7010272671d35
- **214.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d7ea1c86af2140d98a3e9bd8eacf7892
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: df61b21aeef6468b810952b7cb20c539
- **214.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: caa6a639516344a3a55463aa12fc2a44
- **215.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e039c0d5ea3464f8403cff7ab567142
- **215.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e3691630d24c4cbd9ee828adbba4fc46
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17a8efe01bd64e57babe40bf7f1b4f3c
- **215.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 26f84451932549778649f7e3705836fc
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4b42d126796444e88f30775a694708f
- **215.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 8a0278f9f3f643bc8c1adb995d6384a0
- **215.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c84f28f6cea74fd796e8a5581045771b
- **215.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c5486da8b5b4046a82f0197ec1bd400
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 01c750f536894d04861a65824bfd1ef8
- **215.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4316; state="title"; refs: 8508e62a5a5a4ad89242c5c298ab3261
- **215.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4316; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ea6334d33a924a4eaebf33e28d5cbe85
- **216.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 84f0dbca33b74354b8e664a499ee82c4
- **216.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fef58c2bbe404803b2549b66e485f426
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4320; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 216.8s; refs: 9145c4ab86814278849aea0379269708, 50c581f2de0b4c758f9ae73529369914, 468be079842847158c7a371134cf8eae, +2 trace refs
- **217.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4340; state="active"; refs: 112b1b5472284c308031ecd356f1f904
- **217.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a7e0d71d37e54dbcacea87198c4c097b
- **217.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 4344}; refs: 14fadb7e85ce49149e89f277c469845a
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2550f02162c5436883787782da33757b
- **217.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c75495012024ba3a5cc5424b3a9c662
- **217.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f61b6df902ea4a349d56fbe0c249526c
- **217.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c42c8dccafa94164ac9391376f028058
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7642aa78cf4f4fd2b2da1d6209adc217
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 218.4s; refs: 5d5ed19d768f42ef9009117f7df8ade3, 5d611b6dc0154ba2a6099217e6261ef3, e9e233be087e40cf995d35cfa2e15183, +2 trace refs
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8cea689923794d658475055bfe1d8d74
- **218.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 98680ef17ebb47efa17898d0e1a764d1
- **218.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: ec6ced61efcb4ae396f9019a47827e06
- **219.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8843c5edae24c6ea03fa4160f20c17d
- **220.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4404; state="title"; refs: 297062b00c2c4077ac4c6009b37a248b
- **220.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4404; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9c6cf5d9cf244355ab6716aa05e4055c
- **220.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 40d03551412f49198bde667bf74d09fb
- **220.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f7c3f20cf99048f18e9b36de008cfb1f
- **220.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4408; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 221.2s; refs: 63f3e3102caa4344b06fd68483ffcb01, 15ce2c1f916c42e28f7d880f92cc0015, 5e985322f2964b298e9315c4dcbfcb9c, +2 trace refs
- **220.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e890fc0e986f42858f19f47cbd8a7cbc
- **221.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4428; state="active"; refs: d013258b97ab41ea9faa40d260461fcf
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 222.4s; refs: f71b94af05b8419fa2b085cac1f8da99, a6022c1f28274d63987055410a07c453, 86598301f2224270bd78335c22d9c99b, +3 trace refs
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 743a69c951fb4d78b8e0fb43e5aea4e6
- **222.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 25a38f820c7c4ea2841ad75d4eeadb46
- **222.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 4456}; refs: de8c76857bc54e299af347cefccf3c60
- **222.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ceb1de955f7a4180b06956a89346d921
- **223.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 37f34d79ba244bc18af6793ecaf66d65
- **223.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f1923cfe3a4b4b9fbb6fe8886fcc4ed1
- **223.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cf8a8e4e6794b84978cf5841cf9e448
- **223.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39c126401b8e47c4bbaf8ff8fb489f99
- **223.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6d2b9cfc2a0430aa1d89573094871b1
- **223.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0364797de9894ba0984ca2edd796cda7
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83b5c9e08a1a4e5a8cffeda0c969c0a5
- **223.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c80b31b4f7842e0804c158e1c095e83
- **223.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c18e95d02d0415cbd6b28813963710f
- **223.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4476; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 227.4s; refs: 41b4102b768f43668c29f7185d170db1, 3a1d7969982e4b63b7261c8de8ba7e35, bb3d2658d0c34462864a4c611b5a406f, +16 trace refs
- **224.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: dabd877b67e14175b8f4a583a80e3764
- **224.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 05204fc0e06f4b5d8786cdbc19c41c4b
- **227.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 229.0s; refs: 04a33b39ab7e4899b0cecfdbb05a8445, aa12c276aff34c80a4e6480dd13bc058, 807bada1848c4e4e9744b8186ed5525b, +5 trace refs
- **227.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f5afde63f4e54d07a7e2ae84fc6105b0
- **229.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4584; state="title"; refs: 3f5f61ee61aa47288784bb31eeab491c
- **229.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4584; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5069d3746dd14f4ba76f50e78184b42a
- **229.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f8fa9168213f43f89f1d9f8f54683752
- **229.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 895273fd92674211b57c4daccc7ecead
- **229.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4588; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 230.2s; refs: 11f3658bcf9449aeb225ddf0087fcc6b, 1fec222e701d4cc7942ae19ebe3db526, 0641ab409d9a411ea6b8ca0057f57052, +2 trace refs
- **229.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70d70e3911f549ba87fa8a5997cc11ef
- **230.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4608; state="active"; refs: 699803ac7642472ba50bd6feae71ac03
- **231.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 232.4s; refs: 20ea28662add483ca74c9b6805b7f42b, e05142cc1f974911927ecf56aa5cf9f1, f8346c6cb41b4b58a142287c972e2a3a, +4 trace refs
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6f5d4a2d51bf4232a58331d765e66ae9
- **232.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ae83aa555e864320b54ea2151a3535c9
- **232.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 4656}; refs: bfd26ad9c19a489aa64c143aaf312538
- **232.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 400388b53af743a5965e1eefbc44872d
- **233.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f90d4cd6318401a94c16f3e75168dbc
- **233.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: a2ad6dc2f91a4a588c73049317380f9c
- **233.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 618c9e91a3fe4d92bd6d5d228938e1e3
- **233.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc57b68ca3fd41a6bcf54b7de1bf5b53
- **233.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80f3b0b3444d422f847c3a204417fad6
- **233.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4668; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9c3e3d78805c441ab2a67a1d3eefb6b4
- **233.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01745ba25afa4093a3461db2466a246e
- **233.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b9622b786d04edba17ed423579ddfc2
- **233.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32589fd215a2406a903cc9f8477da2dd
- **233.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 6fdcafb257094b54a4db0af787d4af09
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c5add9835204e42b4b4548cf570b6fe
- **234.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f26781b575d04c729c8820fa9d3d0455
- **234.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8334214b09bc432e997022351fd7bd74
- **234.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 88bd91242da94691be584ae0bfd2730a
- **234.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 748ad900a7d54e92ae7af7691fb17595
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bc6f67eae3e45a893cf0645c2fd2446
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86744b4305f2482888acc5fa92e1a277
- **234.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: fdf99477410d4e3c9720363b6069cf97
- **234.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a4f266212904d969982e901ac4b7611
- **234.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a08f8f6010f14b28b60503cb95237ce4
- **235.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ffc72a66642464ab18db45c119046a5
- **235.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 43027e333fa64d1b90301cb9b271457f
- **235.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0842867519249aaa291a526c6559ba7
- **235.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a35964e7a2a9463799c56b57d0a66a56
- **235.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 830e46921b504d299d2f363aef79dfde
- **235.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 779dac1a4f334293a1bff375b5a59e47
- **235.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26d179fd845b434c9d3231b1949ab433
- **235.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e178df4e64394a4d95ffa1565dbf037e
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ca96083b540e40bd90c91440b55d4473
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c3bca8ee17cf4f809cdbed857729376d
- **236.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0764d79404304ae38535951b74fcab7b
- **236.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a2c02a2e0d1471fa46575de27692921
- **236.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdc498f417044c949ed1b7cbb64333cb
- **236.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 8d94b9031d874bf49e8ce27e61632a4e
- **236.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20b606e8b94b4c9a97550b0159d332af
- **236.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe23e18320584352b671a2aabfb588a8
- **236.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: afa2b961ca514bc380fe31345805f157
- **236.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 456ce8d8c032484a9d9fcf5a3665e9bc
- **236.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4be4f84f1494bb182bc639a161157d2
- **236.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4736; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b89f209e98ba414dbd612ecbeb63f0d7
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 519660a2898941ee96228e98ba322e15
- **237.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f60a57476dcb4ee1b8d830a1c0543cda
- **237.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ae61f8a627e4194a701e93519798eb2
- **237.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4744; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1e027d19ce6491da57c7025e36d2dcc
- **237.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0bcc26c2fe044779c94d862031b3835
- **237.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1ccc6ab7d556467aba76fbacb26c284b
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f088f27d057421294d99276b449c979
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 238.2s; refs: e2e5d19a8f9d4d37b44a2f9ef31c558b, d7e0c0e5c3f14ad0b770bf95f324895c, d5faff308eab440e8a90ac64671dd7b4, +1 trace refs
- **238.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4768; state="title"; refs: a617b1b774b74d18ae77d297870425de
- **238.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4768; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 65e7b972db9346beac1fb301cfc909c4
- **238.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 26bce77b3e74431f8b9a9a2230568938
- **238.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b373d33aea4a467ca838fb2a8c8928cf
- **238.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4772; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 239.4s; refs: 8cdc802b55a84dd5bc635413ed63dfb8, efb7bca999c647848f48282a08d882f5, 89c94139432945ee8ad2f2e7b7498f6b, +2 trace refs
- **238.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 787df2c6f2f34155b0d097196f75604e
- **239.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4792; state="active"; refs: 85c1806b7fc54d559cbbd13f8ff136fd
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 242.4s; refs: 3397b8a3cae84cc29e07483c309251fb, 46ec49c9c1de4ca386985f6214716c62, f8dda81f84f245b9bd61700b701225e4, +8 trace refs
- **239.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8411ddd54653441c9008355aa6bd14fd
- **242.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: cdcbdefeb59f4594b65006210426d657
- **242.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 4856}; refs: ffdd7798ba984810a036c0635b3fcad6
- **242.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2156bddfd394bd7ac45f452d619d10d
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 114d464a63dc480aabf86c9831b7c237
- **243.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: da60f195be5749838c956640f2f07ba5
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 157ac75e33b64685ab545437b6cdcb09
- **243.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05b11f08a26e48bda83429fa782349e9
- **243.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dbd260f6261b4833a25b7cb617926556
- **243.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0c4bf6294f6b4fa4b3659c470cd8b99c
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78d8132f4beb4f388ef165bdcf5e085e
- **243.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 678cd17b21364b7c9c596b3b1302b2ea
- **243.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3f8be7e93f44eb78199f647cbbdd8c0
- **243.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 08fed1eba81a4eb68292a69510cbbed7
- **244.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: beef0c87b8e94dc8bb40fedc1d956561
- **244.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39bb5559f03646f3a71cad6308bce79d
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09d0292bb7af4ff1997f476b9a65549b
- **244.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c00268fc7a394a829d73d51442cf8006
- **244.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c897dab846d47e59418fbd43525e342
- **244.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b09500265e044223aad985b020985bda
- **244.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7524df05286e430ba6c2f343528baf87
- **244.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3de21196d7384f70ba3ff2c27d58bc20
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1513d0c67cad452bab6bb649d58e8dd5
- **244.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: edf04bb1403a43e19b6c14af54d8bcd0
- **245.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f59688a8fbd4f37977fd9c6935e373c
- **245.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4900; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: beff43dede9840629d5fe6e3fb0f7a07
- **245.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b25502a5248b4386a1bfaccfcb572b68
- **245.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 819507dbdee74266ac7037bcd91cdff0
- **245.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4904; state="title"; refs: a829daacbd214d6a9205eab0c46e5132
- **245.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4904; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a543b58326884f3fb1b56a781c93024f
- **245.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 71b81d9b57724d6e8854e7aa698a0ddd
- **245.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4908; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 246.2s; refs: b382d2951c114df899254deab2706b27, 6fbf7fc0b3dc4327ad5f6048b0bf0d29, af0221cf9b8f440bba423f75ac17e087, +2 trace refs
- **246.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4928; state="active"; refs: 05237cfebbe64091b8624974c405a0e7
- **246.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 90b13427bd2b42f8a2b9fbf2a5f4ac77
- **246.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 4932}; refs: 0a4cc9573cbb4e4f89cdd8137eb20166
- **246.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d453d9def6ff404591e73a595dfe5ff3
- **246.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b40b502c74944b7a06a3e9da067941a
- **246.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fd6f99ffbcd44adb1504a0f5675e561
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 52d54d4466d94bb2bc89b1d10256b522
- **247.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e597e5e130543a78055dfa23693df86
- **247.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00e4c8bc8cab4007bb639ea4574a4209
- **247.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eab9705a85514348a39a5d39c54e1995
- **247.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2340cf7bea4743ffb30d19d098580c3d
- **247.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b07485147df34acc8f47a19df5cbd948
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ec503a8254c94cf38b2a671639146240
- **247.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6030b634f8742c2a5a9ede27825edd4
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 248.6s; refs: 19a94bda0cea49519ecc8e12898c30e2, b259f3e8543d4b6293998ad57852fb7b, bb95925aefb5467987352b42d9c907ec, +3 trace refs
- **247.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 723a351a2fa44e3fb1dd9d600d7fe41f
- **247.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 345db353b1c343f586412eff0d37cbc5
- **249.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 530ca7cd341a4af0a427ee807f047661
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37863e65968442b58a894af3b7f47c4b
- **249.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 334e54dac1504e2ca9110a82d8d2df20
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 251.2s; refs: eafcc986b0f14417895234d42073fcc5, f5f331fb90664c2191a371d02e552534, 535ae70feee74c089deae4fd65f6bd3d, +5 trace refs
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 73096820b89248a8b076f0516b449719
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 252.2s; refs: c6a70aa6d35a419aaca84d2afddb849c, f7537e8fcd374ab193d4723d27252a86, 293a36d7bd724ebdba6eae9311f092f4, +1 trace refs
- **252.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4a24cb887bc647969d4279b6b056d8f8
- **253.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 5060}; refs: 7698c5fb41d34b32a6ee5eb71e90d943
- **253.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35ff5ba9da46430f91c7d89609ff0086
- **253.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88ab67c7cf08448a9ea096dc266be75f
- **253.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5064; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: fa958ca1535449eca9fe4be7c7182fc2
- **253.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d4bf3ddad1d419ca10ea1af88a09d93
- **253.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea19e892823e4d64a5587e6e874a351f
- **253.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 128aff8900d24f7eb46e6d976f94afc4
- **253.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5072; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b56fbadd3f68491381edd24190531105
- **253.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adb3ff17eac84b4bae9ff475f0b8ac95
- **253.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d7d9e6ac3ec343d198cf61be8ac7790d
- **254.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 938ad96432214abaa228626f01d37a2b
- **254.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5080; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 8336043f09d948528214b7792c442c1d
- **254.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 571b44eec89d46d8aeceaf445fdf10d9
- **254.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 937ed7b01a4348ecb9edda9896cd71c6
- **254.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ac0dc27d60546069f49532bc66ff340
- **254.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5088; state="title"; refs: 348f36c6ca974e6da188be4aa3e092c2
- **254.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5088; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b07e1121ed164428976e1f81e18527dd
- **254.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 032a7a4b7c814d4f82150ddf25f9567e
- **254.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2158fde966c84f3bbede5adf5441a184
- **254.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5092; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 255.4s; refs: df290177fbb848fd9467a340b09807f3, afe370c92af54abba9107e49c2c746db, f507ac0c005041dd97e6c4591c25b96c, +2 trace refs
- **255.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5112; state="active"; refs: b8e1acaa0f2644739f6ec78b9881cb99
- **255.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5112; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 257.6s; refs: 27006aeab21142ea97babf2a678884bd, 7c4aeebf139a4f3a91473a6bd4a03cb3, 68843d69ed8a453892b08d946fc97e43, +8 trace refs
- **255.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 96f935d3000744b981d05dfba31717df
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 258.0s; refs: 067b4bf111bb4e1da5918567922a71b4, 2a6fb570426b4a5c89564c4f544bccc7
- **258.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f94b0451c47b4b42bc08defbfab73ebb
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 808aee4cd14b4000aaa71550e3c70655
- **258.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 352785ba789a4a4e9b8fbcbbb5d7a338
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 260.4s; refs: 9d02af3160f340b9905cd0c287111591, f88a239ce588437eaf45c6b51bdd6846, a82732cede684c1b842614c945a3d7ae, +8 trace refs
- **261.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 674dbe45ef774db78716184c99a51e37
- **261.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 262.6s; refs: 5d20c46c545e40e9a264f58d467343ba, c0bf015e09564b88a35574704f16d99f, bdfb0988df5b4b50b64d8eb84f20da55, +5 trace refs
- **261.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5e7dd4d25cd4499187304ab16f7bca5a
- **262.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: a6d99a3646ac444e806eb96df3a30e1b
- **263.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5260}; refs: 787bf04bc8db420c886edadc703d4f1c
- **263.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b2154a0cf32418db7b89834f1938e64
- **263.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c3cfef9f64e5414b9904011c41539428
- **263.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 45db379f18014bf3839428db7fd24c68
- **263.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12dbcc101888494dbe3eb06640f858dd
- **263.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5268; state="title"; refs: 39b4de9a928142ffac3cc7c41a4bfaca
- **263.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5268; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f93697c5e7be469c83decbeb2ad8a77b
- **263.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 0b10b2e65b074789af6b7eb74e046ebb
- **263.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 968f3554659f4ebcb46f60237c3e9b7e
- **263.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5272; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 264.4s; refs: ad717c94446d4d63b4969223eebca163, 0bcc3837c66c4235b6a677baee2a9de4, b384f852ffac4402b29c3a9d9850ccb8, +2 trace refs
- **263.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f171c04697be4981a247b938c3955818
- **264.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5292; state="active"; refs: d5076692d66b4d47853893b4a0920acb
- **264.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7d4f25794e604fe7aa00011d78acbeff
- **264.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 5296}; refs: 5c833d10587d4d77ab5e50b6ebc8f2a5
- **264.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7a2ea146362444a8c7cb5338a94c426
- **264.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9c025f7f2a5d4b8a857a4ce5368fe42a
- **265.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 597a9b6b764b4af6ac4dab59bb019ce0
- **265.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ea8ee4f660754894b01f8c6c04dbc79b
- **265.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2b93d873ff746f1bb213f6e74efc202
- **265.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6256b9fef01c49689690efa1ebb3fd0c
- **265.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 987a1f5936194fa2b032dd89773815ec
- **265.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7e521b6f23f4467b80dfc2c2c8562569
- **265.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d47797dfd5be43e5bbe5b45503c65f0c
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc820eda95ce45ddb5b1a503d8add302
- **265.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65e22954e9e4464083c9a9a91a706eb0
- **265.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 100ac2d33fff47a5893fda6051d6eb8d
- **266.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 797e6e47437e470e823e8686ccc52118
- **266.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d937add600ca43308c19cabbe62a8a81
- **266.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5645e7c556684f6390f07646d306157c
- **266.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: f99490868d3c4a5cb1117c696e40c9a1
- **266.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d772ecc52e714edc8afebba38413a79f
- **266.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa04515c1a424849b80b283b3cb88de6
- **266.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 958ab040c740415a9aa566f790c9b0bf
- **266.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0356541923634069a6f16b9cb5c5262f
- **266.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72962569bd574e4291951f76b1905783
- **266.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e3f849fdeef54f679c1c6de3945089e3
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60ad24a4e3ef4944bdd4ba8413e4ce97
- **267.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: d1e32a8710ce4b989f5108aae793301c
- **267.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 287e5e070fb449e49eae6a357dfb17dc
- **267.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf8c79d8032a43bc97c8fcd631eaa4be
- **267.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2ca0aaf4341141b9bf252a538a3c9408
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 4a2d2e222105474986f3c385b8e4cf44
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5bc713b864ec4a90997ffffab830d9b2
- **267.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5352; state="title"; refs: f0d17fa5b1174b949a2475e59713d5c7
- **267.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5352; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d02f077156d14b9a8b68f26478e844ae
- **267.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 01ce17d5479648f5a1d0aabf9e2f3b70
- **267.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 49cdb292cb764b6ab2f087c81a38034b
- **267.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5356; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 268.6s; refs: 06789956ce7041a38f2f4e7ce09f9c58, 8e2d51dd223e4e20a50215ceb63b59a8, 66d4e7c74f8d497dba6012fb4a59ad74, +2 trace refs
- **268.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eeb5012fc9c24745bd4796e1c0526358
- **268.80s | G2** Lifecycle title->active; obs=gga-1:off_line:5376; state="active"; refs: 5756fec0b2a24c8c9839276e6ec870ee
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 269.8s; refs: 1ff9a89d60694e10ad7c40c8ef2c3772, 6694624e4c704298be31c0acad873d82, fddf4bf65b214a369c32ebe310938738, +3 trace refs
- **269.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4303b77c60e74d8d9e8636e01106f1d2
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e4ea6efb10041b2aafe2756cace44d4
- **271.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: df5ecd5cac544a58bd9817201218e134
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 13 times through 273.4s; refs: 618239ed347b446bb37cb3530bff2804, 2e7565b32ac642a888f22fc56c60f23c, 174cbabb9423493b94fd3cf1058cb3d8, +10 trace refs
- **274.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a738b066dbc84edba582cbb95d5ee696
- **274.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5480; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: a56864c1a5284e5ca18bc0d4862fd539
- **274.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 519eb3154c504754add0c4bf1bd5ac08
- **274.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 75de7a96a43a4fa5a3d3312497f9f304
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 96b20d586e1d494780a4c953cebd5416
- **274.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec961d11d5ca4ac5ac9fe8a4503f325c
- **274.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5488; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 276.4s; refs: 4733899cce924742872412bf383e2905, bd11baa0ad2748569684a9d99f538615, 6f2a6344e895408483638779a4bd6099, +8 trace refs
- **274.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6572a9a627048678d85f784083a531f
- **276.60s | G2** Lifecycle active->title; obs=gga-1:off_line:5532; state="title"; refs: f4e8fa4ff1724fa99866394a25e312c7
- **276.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5532; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c038cb99fab64bbd9d388e6a8324e58e
- **276.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f1c826c97da74cafb73bb6c07a7e9fb9
- **276.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5536; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 277.6s; refs: d94783230be54afaa680a8e9fbaa9fba, 01e70c1c126d4bf9872d90587fee781c, 0c908beccee24da7ac8bdd32c6db8b86, +2 trace refs
- **277.80s | G2** Lifecycle title->active; obs=gga-1:off_line:5556; state="active"; refs: baa43f0f5a4a4b4a8dd74f0a49357afa
- **277.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c29b2fb5edf44271ad41d0f45fd9806c
- **278.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 5560}; refs: 09360e9772204588a64f320523472e68
- **278.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 726e70b410a64562b277d0e526923a82
- **278.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc2fd75565ba45829b523977c221b9fc
- **278.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6dfce480d9f498c911170f1d17338b2
- **278.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b2311ac9179d4b37827a20e946d9cb93
- **278.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27e9ed80ed0543ec92eb0e959def339b
- **278.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5568; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 587e585ff5e5426f9742e077e3e8430f
- **278.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e180222759f948369f9d4bafba43956a
- **278.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: bbac10da37d34f8cade732768977a5c2
- **278.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d6eacaf71704316a87014acef7b3faf
- **278.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5576; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ccdb52c318ec4f9b851945d1f6cf0f45
- **279.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0c84a6b6e0642c8b11db25f1d075d4e
- **279.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 33b65d3f5ef5470387458956609c0b83
- **279.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: d5d727a4f7b5487a856c72ba1e980ea1
- **279.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ab62749e85c4f719d8dc6468e16ced3
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 280.4s; refs: 020b6d20340040f6a06fff30116f815e, 2ddef2418edf45dfa7bfbf89413290c3, e3555be61b3d416989390e35d9f0eab5, +4 trace refs
- **281.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5620; state="title"; refs: 4f2524e02eed42f8993ca50971eb4450
- **281.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5620; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8e7a11f7f4a14d2daae0295a962140d3
- **281.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 058764cd40a04f88ab23a3c472eccd1e
- **281.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a34b3e6d0ce44bab85ae4cc5e3d8d175
- **281.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5624; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 281.8s; refs: 180e1a62b53b40f0b8bb5a3f3ed63e8b, f8e9fc2e34664d7dbe5ae68a90bf5319, cba51526a02349509a9632edd26ef585, +1 trace refs
- **281.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6e715e6632124c18bc414d8e2ee409bc
- **282.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5640; state="active"; refs: 9a14647b513f46c298dd63f7b3853ebf
- **282.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 0c5c11024cf7489d81b32247fbf8b2f2
- **282.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 781064787bc549349dc422df67565e61
- **282.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76c3470ace6e435eb7fc0dfa1b929b4a
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9155d7cc74a4436a85e5c6fcc87eb338
- **282.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: f6ebad1d5649451da38e569655950351
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: b980e9bd9d76446d80842f663514d827
- **282.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 283.0s; refs: 6e30b72be8aa47fdb9b972cda42d9a25, 908e4e603f0a4e45aa7b9c17778c7477
- **283.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 38c929f7283546729c0c8cdda76e94b8
- **283.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 283.8s; refs: 6227a07ded6d42d49b9fd5c331c0dafc, 666a629fab924fa3879b6230d213fd73, 894ba5ebf53947808449450f026f06a4
- **284.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5680; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 877cd3a9938f41318b0db1e2b15faabb
- **284.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 5684}; refs: 0bd40818f52b4eba96424ef455354f3d
- **284.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85b2d94b68854e4bbdbcade6f289ef8f
- **284.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56864b4862114770aa10308ebbb5de7e
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5688; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ceac7201acb54b2692b412e9e64cec03
- **284.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18a03f95a1ea45e88440eda386d4c724
- **284.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 16de993c43a3485181109119640172b0
- **284.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cc2ab818c65a4adf9e707e854c6214f4
- **284.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5696; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 473884b2327d415a9b608f20de31e7f9
- **285.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7de5605d9b124b99bf0d917e6f606704
- **285.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5700; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c40a040a11f34f7681558de892747027
- **285.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6281a16accd744c7a736d639daf0606e
- **285.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5704; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 288.8s; refs: 63c3894cd36a472e90b9172ec5b1d380, 435e7c20ca184033b0f5468f9a0582da, 2949e199d0d94892b4d17a6221dd8b7f, +16 trace refs
- **285.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: bc7ed4ebb59e480c88e11488699015a8
- **285.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6092bf87e8474306a878918c37e3f2ac
- **289.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 289.6s; refs: 5e7b8cb218724315a79b74deef5a779f, 8bed386b5b244c5a8f590da606c2b335, e94314200d524ee397c417412a291ad3, +1 trace refs
- **289.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a4c6bfdd2a8842599078ce2f47121932
- **289.80s | G2** Lifecycle active->title; obs=gga-1:off_line:5796; state="title"; refs: 80ef65db26ed449299b8742026634890
- **289.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5796; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a7c9abde4c9949cfba455b97e4964ac7
- **290.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 72b04fd6224d461b9bb2c1f3a9389378
- **290.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ed07c2f36d044daa93d6e4dcfac22411
- **290.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5800; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 290.8s; refs: b7343dfa5041439bbf721ccb9073dac8, b8b921241f3449dfa3238ee04ccbb8d4, 1ec42269efa34ff3aac5b35663f743b6, +2 trace refs
- **290.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a86fd73e6b349178bdcff7376f9bed1
- **291.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5820; state="active"; refs: 861e4ee7fa4f4da79ef59d9aeebc75db
- **292.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 293.8s; refs: 6684ad8e9cd54dc2b1063cf1ec7cc0da, ec1d3f1a9d9848cb8edc568dd34a10d9, 8aa70f20f6394696b639ce32e0396352, +7 trace refs
- **292.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 0fedd274fff94118b28c0d3b4486ef70
- **292.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a437b1f5148447f983ba466d6a2516ae
- **294.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5880; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: a83757ebacca4506a32faecdf8626011
- **294.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 758a96289e3040e884981e0c0198b47d
- **294.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b1b4b9cc32144ab2b7e59e2e92af65a0
- **294.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47ca1aba5af24c1b9c26aef90d04870b
- **294.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50594d8d042b429b929c10d070d67de2
- **294.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5888; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 296.2s; refs: a3663de0fe424e07b8c45b007a51fa27, f3e6bb7cf60c448eb7a88bef62d9efce, f8b31131b6bc42dc859d2a9b0d04bde6, +7 trace refs
- **294.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a96a3a3983614fa89a06a1b2ca994660
- **296.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5928; state="title"; refs: 09e74ac0e7d449d7b0a4bfd09eb20e65
- **296.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5928; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 99f1b530bc4f42878687792f9f8e46d7
- **296.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f0791be3f4f847c9b297d5fb86789cee
- **296.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5932; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 297.4s; refs: 47a9be8a5e2b4aed95176ff592e6c93c, d6c00acbf3a34b55a21c998d39436fa8, 40fa33772dbb4cdbbafbedb5d405f634, +2 trace refs
- **297.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5952; state="active"; refs: 9eba803d760147fcac1cf99b9769e355
- **297.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: ec5b553d534e4f7babdc962894d6de8b
- **297.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 5956}; refs: d4835d896962487280101fe0425fb510
- **297.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 838ceb3d48c142e4992334de1f4ee607
- **297.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5956; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9dcc03941d4e4828b3caf0d990be3a24
- **298.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d59e7944afb84c559cce5ff5f2b6a080
- **298.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5960; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 55fc87d857b54a5595aac68444647387
- **298.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a4c533fd40248328457aa746e9b376e
- **298.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5964; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71ec51c0ee764a6ab76d5ba077d4a5ee
- **298.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07c2fe42e84a41ce810f2afbef2fbcee
- **298.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 24e5e2957ed94f3e92fcf18a3e1bbd50
- **298.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7aa70c4e847744f181a2ea34f0fa93f2
- **298.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5972; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dce872db237043f582a18abd17f624bf
- **298.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5231a32c5db84751a83a37c2f0c9bbfe
- **298.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5976; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: c1bec035ef694a62ac8313fbb5d08c7a
- **299.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cc6ba91bd220486b957ddb2a60bf3bea
- **299.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b84de78f97b347f39a8f15c31dded9ca
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 299.2s; refs: ba990b1a41a84f2fafe4fb96c4f28817, 5d6ee14b35004cbca6f4a3dfcb7a02a2
- **299.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 3d176f5d6ee44c118adade40a3283fc4
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 934790bf561f4c288c66cebc323d16f0
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: fcdcf0399c0f4208b6e6142044cfe918
- **299.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a08e88f6b2dc48ba96f9efb57b298290
- **300.46s | G4** Inputs released during interruption; refs: 9d053f61df1d4c70888a6337c5f0ff29

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 1, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 1, "timed_out": 1}

Classification freshness: `current`; classification duration: `47.341s`; investigation duration this resume: `470.024s`; cumulative investigation duration: `470.025s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1246.96s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-02 | complete | complete | 139.428 | 200.0 |  |
| V889-01 | timed_out | timed_out | 200.304 | 200.0 | TimeoutError: investigation exceeded 200.0s wall-clock budget |
| V889-04 | complete | complete | 82.171 | 200.0 |  |
| G3-VISUAL-ASSESSMENT | incomplete | incomplete | 48.122 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


