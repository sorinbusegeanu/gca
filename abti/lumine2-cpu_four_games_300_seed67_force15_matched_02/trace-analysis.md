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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2-cpu_four_games_300_seed67_force15_matched_02_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07885316925784237, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.07885316925784237, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.73-lumine2-force15"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 60246, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 350, "inference_events": {"count": 350, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.699210750986822, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010661224980140105, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.7104620140162297, "observation_id": "gga-1:asteroid_capitalist:4", "observation_index": 0, "raw_output": "<|thought_start|>On the introduction screen, I learned that my role is a solicitor for a mining company in a lawless solar system, and that the objective is to fly home while destroying rival ships. I have decided to start the game. Next, I will press the left mouse button to click the Start button and enter the mission stage.<|thought_end|><|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.0, "http_request_latency_s": 0.1859447849856224, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008852005994413048, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.19515380301163532, "observation_id": "gga-1:asteroid_capitalist:20", "observation_index": 1, "raw_output": "<|action_start|>-105 120 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.4, "http_request_latency_s": 0.1738947829871904, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007372606982244179, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1816604679916054, "observation_id": "gga-1:asteroid_capitalist:28", "observation_index": 2, "raw_output": "<|action_start|>-210 180 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.2005132189951837, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006545914977323264, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.21080030099255964, "observation_id": "gga-1:asteroid_capitalist:36", "observation_index": 3, "raw_output": "<|action_start|>-55 100 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.17482672299956903, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010321226000087336, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18542472898843698, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 4, "raw_output": "<|action_start|>180 -165 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 350, "owner_transitions": {"count": 59, "samples": [{"from": "cpu", "observation_id": "gga-1:asteroid_capitalist:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:336", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:436", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:536", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:636", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 22077275, "dropped": 0, "dropped_essential": 0, "events": 15381, "finalized": true, "flush_complete": true, "flush_duration_s": 0.007093291002092883, "instrumentation_overhead_s": 0.6027134350442793, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1072, "saturation": 0, "serialization_s": 0.23883541833492927, "total_instrumentation_overhead_s": 0.6027134350442793, "trace_bytes": 22077275, "trace_writer": {"bytes_written": 22077275, "dropped": 0, "dropped_essential": 0, "events": 15381, "flush_complete": true, "flush_duration_s": 0.007093291002092883, "instrumentation_overhead_s": 0.6027134350442793, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1072, "saturation": 0, "serialization_s": 0.23883541833492927, "total_instrumentation_overhead_s": 0.6027134350442793, "trace_bytes": 22077275, "write_errors": 0, "writer_busy_s": 0.6296876262349542, "writer_terminated": true, "written": 15381}, "write_errors": 0, "writer_busy_s": 0.6296876262349542, "writer_terminated": true, "written": 15381}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 65, "inference_events": {"count": 65, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.26385465398197994, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.015089258988155052, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.27946015598718077, "observation_id": "gga-1:blarglike:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.16449510800885037, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0074463950004428625, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1722208079881966, "observation_id": "gga-1:blarglike:32", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.15134492100332864, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005712779005989432, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15737086901208386, "observation_id": "gga-1:blarglike:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.14943716599373147, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0040057150181382895, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1536575649806764, "observation_id": "gga-1:blarglike:48", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "http_request_latency_s": 0.16935996900429018, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.005088092002552003, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17470254100044258, "observation_id": "gga-1:blarglike:56", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 65, "owner_transitions": {"count": 17, "samples": [{"from": "cpu", "observation_id": "gga-1:blarglike:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:16", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:32", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:96", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:196", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 9972868, "dropped": 0, "dropped_essential": 0, "events": 9459, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0013154639746062458, "instrumentation_overhead_s": 0.3967503592430148, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 187, "saturation": 0, "serialization_s": 0.1718057097750716, "total_instrumentation_overhead_s": 0.3967503592430148, "trace_bytes": 9972868, "trace_writer": {"bytes_written": 9972868, "dropped": 0, "dropped_essential": 0, "events": 9459, "flush_complete": true, "flush_duration_s": 0.0013154639746062458, "instrumentation_overhead_s": 0.3967503592430148, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 187, "saturation": 0, "serialization_s": 0.1718057097750716, "total_instrumentation_overhead_s": 0.3967503592430148, "trace_bytes": 9972868, "write_errors": 0, "writer_busy_s": 0.45923131008748896, "writer_terminated": true, "written": 9459}, "write_errors": 0, "writer_busy_s": 0.45923131008748896, "writer_terminated": true, "written": 9459}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 550, "inference_events": {"count": 550, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2670437189808581, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.012520484015112743, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.28008720598882064, "observation_id": "gga-1:cavebots:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.159418981987983, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008719022996956483, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16861075401538983, "observation_id": "gga-1:cavebots:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1716151160071604, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008643990993732587, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18061808199854568, "observation_id": "gga-1:cavebots:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.17368181399069726, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00701816298533231, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18099978100508451, "observation_id": "gga-1:cavebots:32", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.17317735400865786, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007333916000789031, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18081292900023982, "observation_id": "gga-1:cavebots:40", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 550, "owner_transitions": {"count": 29, "samples": [{"from": "cpu", "observation_id": "gga-1:cavebots:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:56", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:96", "reason": "visible_progress", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:196", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:204", "reason": "visible_progress", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 10755468, "dropped": 0, "dropped_essential": 0, "events": 9667, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005212521995417774, "instrumentation_overhead_s": 0.4287724415480625, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 770, "saturation": 0, "serialization_s": 0.17554039758397266, "total_instrumentation_overhead_s": 0.4287724415480625, "trace_bytes": 10755468, "trace_writer": {"bytes_written": 10755468, "dropped": 0, "dropped_essential": 0, "events": 9667, "flush_complete": true, "flush_duration_s": 0.005212521995417774, "instrumentation_overhead_s": 0.4287724415480625, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 770, "saturation": 0, "serialization_s": 0.17554039758397266, "total_instrumentation_overhead_s": 0.4287724415480625, "trace_bytes": 10755468, "write_errors": 0, "writer_busy_s": 0.5324381098034792, "writer_terminated": true, "written": 9667}, "write_errors": 0, "writer_busy_s": 0.5324381098034792, "writer_terminated": true, "written": 9667}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 515, "inference_events": {"count": 515, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.208074966998538, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.119499448686838e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20868851101840846, "observation_id": "gga-1:off_line:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 6.8, "http_request_latency_s": 0.09770652299630456, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 8.356000762432814e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09806433599442244, "observation_id": "gga-1:off_line:136", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.0, "http_request_latency_s": 0.09801928099477664, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.413997082039714e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09828954900149256, "observation_id": "gga-1:off_line:140", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.2, "http_request_latency_s": 0.10976063899579458, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.952992407605052e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.11005419000866823, "observation_id": "gga-1:off_line:144", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.4, "http_request_latency_s": 0.10998748600832187, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.532995030283928e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.1101880919886753, "observation_id": "gga-1:off_line:148", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 515, "owner_transitions": {"count": 64, "samples": [{"from": "lumine2", "observation_id": "gga-1:off_line:2408", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:2432", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:2472", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:off_line:2516", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:2572", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 37645886, "dropped": 0, "dropped_essential": 0, "events": 24740, "finalized": true, "flush_complete": true, "flush_duration_s": 0.009594848001142964, "instrumentation_overhead_s": 0.9614058740553446, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1204, "saturation": 0, "serialization_s": 0.35564310575136915, "total_instrumentation_overhead_s": 0.9614058740553446, "trace_bytes": 37645886, "trace_writer": {"bytes_written": 37645886, "dropped": 0, "dropped_essential": 0, "events": 24740, "flush_complete": true, "flush_duration_s": 0.009594848001142964, "instrumentation_overhead_s": 0.9614058740553446, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1204, "saturation": 0, "serialization_s": 0.35564310575136915, "total_instrumentation_overhead_s": 0.9614058740553446, "trace_bytes": 37645886, "write_errors": 0, "writer_busy_s": 0.8031249373743776, "writer_terminated": true, "written": 24740}, "write_errors": 0, "writer_busy_s": 0.8031249373743776, "writer_terminated": true, "written": 24740}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4944, "mean_s": 0.054625, "p95_s": 0.0706, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4468, "mean_s": 0.06313859726313503, "p95_s": 0.20007665202138014, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4944, "mean_s": 0.116753, "p95_s": 0.2606, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 320, "trace_errors": 320}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ff0f625a8e9e4b38ac7402f3f5e4813c` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `50854d78bf4e409dbda56076d8777fed` at `1.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0e82c23f845f4b7eab4471e39b02584a` at `6.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `061633613b324f51a7234ae5d1612d79` at `10.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `256e2cbc5b5e46f5b47c1a13c81fdd85` at `11.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eb1006b116ad4f798e68c5320c541172` at `14.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9f6eae29c2b24fce90dc5205cb3cba39` at `15.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e4c92342344e48b08936294cd0541ab9` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f69456a012e447ccaa26b69f82e3771f` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6a3d12f0b6a54b67b93e9a05da29032e` at `23.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d4b7c8b686a3477c9511fee1d6ce81fe` at `23.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `196fdb19e58e46e6a8a7ae8403cf4de0` at `24.4s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 1480, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 1480, "valid_empty_actions": 425}`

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
Value: `{"count": 8, "samples": [{"duration_s": 10.6, "end_s": 15.8, "first_observation_id": "gga-1:asteroid_capitalist:104", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:312", "lifecycle_owned": false, "preceding_execution_id": "daf89c4cfec54cbf8b2a822a5b3e8735", "start_s": 5.2}, {"duration_s": 243.6, "end_s": 299.8, "first_observation_id": "gga-1:blarglike:1124", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": "8adeb403f5ab48a5a6e0618717436606", "start_s": 56.2}, {"duration_s": 8.6, "end_s": 114.0, "first_observation_id": "gga-1:cavebots:2108", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2272", "lifecycle_owned": false, "preceding_execution_id": "36735c45752d4e62977601a954bd3773", "start_s": 105.4}, {"duration_s": 9.6, "end_s": 124.4, "first_observation_id": "gga-1:cavebots:2296", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2480", "lifecycle_owned": false, "preceding_execution_id": "45c93d88b60d430fa3f56ea4d86e6f02", "start_s": 114.8}, {"duration_s": 9.8, "end_s": 135.2, "first_observation_id": "gga-1:cavebots:2508", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:2700", "lifecycle_owned": false, "preceding_execution_id": "da9fa478b1274ad3bf4b1fdfce23ffd8", "start_s": 125.4}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `eab57d693e6641d0b8e4ae0dee77a70b` at `5.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `99979e1725ba463ca1dd1929c13ae8f0` at `56.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `8336bc4c76df4365b73366062052ba55` at `105.4s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `f1668117df174f3a92b323647d8cec68` at `114.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `37ca9c44bd7f45ba99d49708a15bdc16` at `125.4s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `a805987d0abf4210bbfa6d1d5d0b2c00` at `173.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `a810adc5c2734971a28004cee4f0806f` at `192.4s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `3006795870a8409ea497c4f70ee0565c` at `248.2s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 997, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1408, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 746, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1317, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 1287, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 943}, {"effective_actions": 257, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 175}]}, "asteroid_capitalist": {"completed_actions": 709, "completed_programs": 54, "completed_without_physical_dispatch": 3, "cpu_opportunities": 997, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 836, "effective_actions": 1287, "physical_inputs": 5022, "selected_action_decisions": 943, "selected_decisions": 997}, "blarglike": {"completed_actions": 142, "completed_programs": 8, "completed_without_physical_dispatch": 3, "cpu_opportunities": 1408, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 164, "effective_actions": 257, "physical_inputs": 1025, "selected_action_decisions": 175, "selected_decisions": 1408}, "cavebots": {"completed_actions": 220, "completed_programs": 29, "completed_without_physical_dispatch": 10, "cpu_opportunities": 746, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 298, "effective_actions": 400, "physical_inputs": 1121, "selected_action_decisions": 698, "selected_decisions": 746}, "off_line": {"completed_actions": 525, "completed_programs": 203, "completed_without_physical_dispatch": 15, "cpu_opportunities": 1317, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 844, "effective_actions": 794, "physical_inputs": 11609, "selected_action_decisions": 932, "selected_decisions": 1317}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 294, "interrupted": 23, "started": 1613}, "terminal_executions": 294}`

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
Value: `{"episodes": {"lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 4468 | 206.618 | 0.06313859726313503 / 0.20007665202138014 | 0 / 3094 | 3094 / 0 | 0 | 0 | 3094 / 0 | 1130 | 0.1944908921847128 / 0.25030275399331003 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 3094 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1116, "lumine2": 750, "lumine2-cpu-recovery": 14}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 997 | 0.07954236935602184 / 0.396898049977608 | 0 / 675 | 675 / 0 | 675 / 0 | 579 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 675 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/675 | 0.0% | no attributable action-effect or objective-progress evidence (675) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 83 | 0 / 0 | 361 | 15 | 0.0 | 0 |
| 30.0–60.0 | 87 | 0 / 0 | 657 | 51 | 70.0 | 0 |
| 60.0–90.0 | 102 | 0 / 0 | 658 | 61 | -10.0 | 0 |
| 90.0–120.0 | 100 | 0 / 0 | 758 | 84 | 90.0 | 0 |
| 120.0–150.0 | 102 | 0 / 0 | 605 | 84 | 60.0 | 0 |
| 150.0–180.0 | 107 | 0 / 0 | 141 | 72 | 0.0 | 0 |
| 180.0–210.0 | 105 | 0 / 0 | 122 | 65 | 0.0 | 0 |
| 210.0–240.0 | 106 | 0 / 0 | 141 | 63 | 0.0 | 0 |
| 240.0–270.0 | 104 | 0 / 0 | 296 | 70 | -210.0 | 0 |
| 270.0–300.0 | 101 | 0 / 0 | 1283 | 91 | 430.0 | 0 |
| 300.0–304.06509992698557 | 0 | 0 / 0 | 0 | 0 | 30.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `13dbdf8b6a444eb89a960c1b4ce73f4b` |
| 1.8 | 0 | 0 | 0.0 | 0 | `657f93ee17444d259904fec76be0f634` |
| 3.6 | 0 | 0 | 0.0 | 0 | `bd962950a8884f488cf720f9a4d85f72` |
| 5.6 | 0 | 0 | 0.0 | 0 | `95ba096183f14a3489b4b7dc57ecf0cd` |
| 7.4 | 0 | 0 | 0.0 | 0 | `36167bdd29d44613912b38f0885cb50a` |
| 9.4 | 0 | 0 | 0.0 | 0 | `d20692179aed4b82b92bdf29144c95ad` |
| 11.2 | 0 | 0 | 0.0 | 0 | `8756a6f94c5340a9a3c048247e98eb16` |
| 13.0 | 0 | 0 | 0.0 | 0 | `f18ab926f05f4a0b84ea50ead1b7d7d9` |
| 15.0 | 0 | 0 | 0.0 | 0 | `49368b8a5fe24bfc8c3a53aad73bebc1` |
| 16.6 | 0 | 0 | 0.0 | 0 | `f95c9b6366cb42d89940154ac02882e2` |
| 17.6 | 0 | 0 | 0.0 | 0 | `2b55a56066434fc682abb6f7508aaa2b` |
| 18.6 | 0 | 0 | 0.0 | 0 | `33d1924e92634a9ea45bc892bbeaa730` |
| 19.6 | 0 | 0 | 0.0 | 0 | `49779e14fd7341809a35f21f0ada47b3` |
| 20.6 | 0 | 0 | 0.0 | 0 | `b837245fdd664a539fcae945b5d0b0c1` |
| 21.6 | 0 | 0 | 0.0 | 0 | `9c7c85ed4e8d434db3e1f5cc2ae9947a` |
| 23.2 | 0 | 0 | 0.0 | 0 | `b9bbcc4e2a9a43d1afcc4291ea463daa` |
| 24.8 | 0 | 0 | 0.0 | 0 | `f51847b279a04cabbd22dfbd9bec96eb` |
| 26.2 | 0 | 0 | 0.0 | 0 | `3c5f66e47e954ccb90a8ba35cac70981` |
| 27.4 | 0 | 0 | 0.0 | 0 | `5e081f6c4f9e4005bc73cc68914c99ef` |
| 28.4 | 0 | 0 | 0.0 | 0 | `6c043647b5594fc5a6a0b81632f67bdb` |
| 29.4 | 0 | 0 | 0.0 | 0 | `d0c11972fc7c4d528232ab1385af2135` |
| 30.4 | 0 | 0 | 0.0 | 0 | `c12033c73b124337ba8ce0691c5ec0ba` |
| 31.4 | 0 | 0 | 0.0 | 0 | `4e1dbcaf513246c9a5b1f9bc70d80e7d` |
| 33.0 | 0 | 0 | 0.0 | 0 | `c22ac88cb74e476f9040aa9194cbd648` |
| 34.6 | 0 | 0 | 0.0 | 0 | `5d76395f57ca4744821cf93bac671c2f` |
| 36.4 | 0 | 0 | 0.0 | 0 | `da47dce80e544026ae3a9e7fca6b64eb` |
| 37.8 | 0 | 0 | 0.0 | 0 | `3914db25c98b4e5fb11b3cf821f00b75` |
| 39.4 | 0 | 0 | 0.0 | 0 | `fdd1ee398c5446389eebfa7ed3b43e2d` |
| 41.2 | 0 | 0 | 0.0 | 0 | `cf8d03a34e7d47f49619f19b5b784ef5` |
| 42.6 | 0 | 0 | 0.0 | 0 | `97c912f1eaa04dc0b5750475708faff4` |
| 43.6 | 0 | 0 | 0.0 | 0 | `44d678214bce4ad58290fa52af08a696` |
| 44.6 | 20 | 20 | 0.003472222222222222 | 20 | `4d3b34dfc9224ac7b246db611c50664c` |
| 45.6 | 20 | 20 | 0.003472222222222222 | 0 | `9972fb59ea9a4c3c838b7d6f12846cae` |
| 46.6 | 20 | 20 | 0.003472222222222222 | 0 | `0ebcbc91eec344609a57458cec6c75ae` |
| 47.8 | 60 | 60 | 0.010416666666666666 | 40 | `3bbe8da44ea846dc82ceec7462193a60` |
| 49.6 | 60 | 60 | 0.010416666666666666 | 0 | `1244de387a9244a19d3fa0e15a3b0de3` |
| 51.6 | 60 | 60 | 0.010416666666666666 | 0 | `4dff74fb78354aabbcff05ccdac6a24d` |
| 53.0 | 60 | 60 | 0.010416666666666666 | 0 | `3bdea34578b54cb0a95668dfbb973000` |
| 54.6 | 60 | 60 | 0.010416666666666666 | 0 | `182848eaa0244626b549a5c8cab3d469` |
| 56.0 | 60 | 60 | 0.010416666666666666 | 0 | `32035be0e0e94725a92bb7dfcf303196` |
| 57.6 | 60 | 60 | 0.010416666666666666 | 0 | `6afb8c38e6184617a2f8898a86695038` |
| 58.8 | 60 | 60 | 0.010416666666666666 | 0 | `14fc6f25bbcd4f71963223a4a5388530` |
| 59.8 | 70 | 70 | 0.012152777777777778 | 10 | `49f3b3a5ad9242549d526c6bd090f1e2` |
| 60.8 | 70 | 70 | 0.012152777777777778 | 0 | `ecca80220edb4747b76d37b1e39934f2` |
| 61.8 | 70 | 70 | 0.012152777777777778 | 0 | `60be1711845e4c53ab249a8c6db4fa9a` |
| 62.8 | 70 | 70 | 0.012152777777777778 | 0 | `1c942fd801d8478887a28eacb885231c` |
| 64.2 | 70 | 70 | 0.012152777777777778 | 0 | `ca6f3ee712e14b4ea8c43534a0eadeb6` |
| 66.0 | 70 | 70 | 0.012152777777777778 | 0 | `a8658f2ea8de4bff9cdbd0bdc847bb48` |
| 67.6 | 70 | 70 | 0.012152777777777778 | 0 | `da8ed73b29244ed89bb262c8a9b3ee2a` |
| 69.0 | 70 | 70 | 0.012152777777777778 | 0 | `25ab114596ba4734970db58902906bdb` |
| 70.0 | 70 | 70 | 0.012152777777777778 | 0 | `713932a7b63a4d3289a36ffabd1e5497` |
| 71.0 | 70 | 70 | 0.012152777777777778 | 0 | `da93441231d94942992b255e9d366bd5` |
| 72.0 | 70 | 70 | 0.012152777777777778 | 0 | `370b982216e2411db28f2ec33ecb8d2c` |
| 73.0 | 0 | 70 | 0.012152777777777778 | -70 | `4639fd3d9dae4aa4b9d4944cece9f7ef` |
| 74.0 | 0 | 70 | 0.012152777777777778 | 0 | `522a135d0e9a41b88569415f819ee1d2` |
| 76.0 | 0 | 70 | 0.012152777777777778 | 0 | `61be7a8e5edd4e4f961ea3b414b81530` |
| 78.0 | 0 | 70 | 0.012152777777777778 | 0 | `ffb511bfaf8949af8e8637b01a31e47f` |
| 79.6 | 0 | 70 | 0.012152777777777778 | 0 | `7622f451b838458e9a6ea5cc3f3468f2` |
| 80.6 | 0 | 70 | 0.012152777777777778 | 0 | `397925ebfe474fa2ac5606cd3dc10852` |
| 81.6 | 0 | 70 | 0.012152777777777778 | 0 | `d6fdb8e9664841baa33c2b13c7b4036d` |
| 82.6 | 0 | 70 | 0.012152777777777778 | 0 | `d94b2ecdd0154378a80a8f192bd8e088` |
| 83.6 | 0 | 70 | 0.012152777777777778 | 0 | `d609df2385374629bff87d4174fa7cc6` |
| 84.8 | 20 | 70 | 0.012152777777777778 | 20 | `428b12c044264924bb3763b674687985` |
| 86.4 | 20 | 70 | 0.012152777777777778 | 0 | `d3ebfb159de04339a8e2e10b71ebcd6f` |
| 88.2 | 40 | 70 | 0.012152777777777778 | 20 | `474b1cf1f78b478999cbb02b1d447d06` |
| 89.6 | 60 | 70 | 0.012152777777777778 | 20 | `89c0fb0c1abe4f579aba9b69bb99ceb8` |
| 90.6 | 60 | 70 | 0.012152777777777778 | 0 | `474b6c4016764dda8535e08a7b72227e` |
| 91.6 | 60 | 70 | 0.012152777777777778 | 0 | `0e1c81753140430ab9201894a808950f` |
| 92.6 | 60 | 70 | 0.012152777777777778 | 0 | `279fb054502b4f2d9d5bda37ea131e75` |
| 93.6 | 60 | 70 | 0.012152777777777778 | 0 | `ae735f8e5354480e9b51005811a12390` |
| 94.8 | 70 | 70 | 0.012152777777777778 | 10 | `9d621a439998413fa607403816379a2e` |
| 96.6 | 70 | 70 | 0.012152777777777778 | 0 | `2632e29a59284fe6bdbef95773365db6` |
| 98.2 | 70 | 70 | 0.012152777777777778 | 0 | `973db631851645fc8f6bd76cd73deb8f` |
| 99.6 | 70 | 70 | 0.012152777777777778 | 0 | `4dd4797f841f4ff4b73638eb92960756` |
| 100.6 | 70 | 70 | 0.012152777777777778 | 0 | `35cf39dcdfd1473eb196ee2ebbd286c4` |
| 101.6 | 70 | 70 | 0.012152777777777778 | 0 | `e1128a4795cf43e38041bbda289e7eae` |
| 102.6 | 70 | 70 | 0.012152777777777778 | 0 | `b0754e537eb743369ef8326e122b9c14` |
| 103.6 | 70 | 70 | 0.012152777777777778 | 0 | `eee10e8cde4147eb89f52424b8a3fe82` |
| 105.0 | 70 | 70 | 0.012152777777777778 | 0 | `cb798f8f08664b878e7d1c5a2f8af373` |
| 106.8 | 70 | 70 | 0.012152777777777778 | 0 | `0ac21898ec284edda5a918bc4b49dd7b` |
| 108.4 | 70 | 70 | 0.012152777777777778 | 0 | `f5e75822066448e38536d49709dc75e1` |
| 109.8 | 70 | 70 | 0.012152777777777778 | 0 | `90a895ac17e74f3a95bb5dff660b73ff` |
| 110.8 | 80 | 80 | 0.013888888888888888 | 10 | `d2a266edfb69404f985c92ef2271337b` |
| 111.8 | 110 | 110 | 0.019097222222222224 | 30 | `1da2ca56911e436ab5f0e055c1510fe5` |
| 112.8 | 130 | 130 | 0.022569444444444444 | 20 | `a3d6c978450b4e12835a818017536f1d` |
| 113.8 | 150 | 150 | 0.026041666666666668 | 20 | `89b42943429d4183bb6e5ab0db04691b` |
| 115.0 | 150 | 150 | 0.026041666666666668 | 0 | `eeb40c45e86c4e87ae9f56b17b8f245f` |
| 116.4 | 150 | 150 | 0.026041666666666668 | 0 | `dcf1f9dc919a4a38ab0b3648bf61ea66` |
| 118.0 | 150 | 150 | 0.026041666666666668 | 0 | `c58e624c52e2463081e86217f7f69fb1` |
| 119.6 | 150 | 150 | 0.026041666666666668 | 0 | `39f08a297bd04256a9141c7992d4de32` |
| 120.6 | 170 | 170 | 0.029513888888888888 | 20 | `b3fd456eb8a44637a5a6641142f2f01b` |
| 121.6 | 170 | 170 | 0.029513888888888888 | 0 | `b32cc06b9df94ad1a39864d8947fab9d` |
| 122.6 | 170 | 170 | 0.029513888888888888 | 0 | `2d36c5dddb354eab92abc683f18e3423` |
| 123.6 | 170 | 170 | 0.029513888888888888 | 0 | `9172690eaa73495dbe2cd5506e1297b2` |
| 125.2 | 170 | 170 | 0.029513888888888888 | 0 | `970030fa11214b579fb9fe96f71e113e` |
| 126.8 | 170 | 170 | 0.029513888888888888 | 0 | `0b2b44aa58b34da9b92a708cebc5c2c2` |
| 128.4 | 190 | 190 | 0.03298611111111111 | 20 | `31fbec735f5240acae9af5a455896458` |
| 129.4 | 210 | 210 | 0.036458333333333336 | 20 | `3308970044074af9bc462251968ce2bd` |
| 130.4 | 210 | 210 | 0.036458333333333336 | 0 | `7ebbf133ab0d4e2a837761cc121da4e8` |
| 131.4 | 210 | 210 | 0.036458333333333336 | 0 | `0fdea0625b6b4c85b092acb61bfe1d33` |
| 132.4 | 210 | 210 | 0.036458333333333336 | 0 | `3a8bf20fc4a34c56901156aa100adc62` |
| 133.4 | 210 | 210 | 0.036458333333333336 | 0 | `8d9810e6a70841feb3cdca026084976a` |
| 135.0 | 210 | 210 | 0.036458333333333336 | 0 | `01690577652a4d54895e717fb0357427` |
| 136.4 | 210 | 210 | 0.036458333333333336 | 0 | `5d683642ab274cb5a8b800193ce1800b` |
| 138.2 | 210 | 210 | 0.036458333333333336 | 0 | `32ad2ba8227d4302bc1c832816a10f42` |
| 139.4 | 210 | 210 | 0.036458333333333336 | 0 | `f3688a4469e94dd09f02438b0e9eba24` |
| 140.4 | 210 | 210 | 0.036458333333333336 | 0 | `ca177ccbb72e4e85bf5b2f23d47d27c8` |
| 141.4 | 210 | 210 | 0.036458333333333336 | 0 | `1b07ef58671c4dfabf11d63bbba603f8` |
| 142.4 | 210 | 210 | 0.036458333333333336 | 0 | `5eba61f723fd4aa3944209c87c7e292d` |
| 143.4 | 210 | 210 | 0.036458333333333336 | 0 | `b37ca5a08fed4a52a02064222865b299` |
| 145.0 | 210 | 210 | 0.036458333333333336 | 0 | `dba6332447be46ca9cd51436b51d551d` |
| 147.0 | 210 | 210 | 0.036458333333333336 | 0 | `852dcc9a0ce749cfae40f84716d64fd6` |
| 148.6 | 210 | 210 | 0.036458333333333336 | 0 | `6591d1534bf5408e8a3d762a1b8cdfbd` |
| 149.6 | 210 | 210 | 0.036458333333333336 | 0 | `29f7cfd98e3d433c8c09376f3d294cbe` |
| 150.6 | 210 | 210 | 0.036458333333333336 | 0 | `53f0b7247ee94bc69d0cdfb53a5bf059` |
| 151.6 | 210 | 210 | 0.036458333333333336 | 0 | `06ff922c26ea40f3b27facd782002d88` |
| 152.6 | 210 | 210 | 0.036458333333333336 | 0 | `622abfa8b8e3487db00fc4c805928c3a` |
| 153.6 | 210 | 210 | 0.036458333333333336 | 0 | `f0fa4c425e844c11b69353f575c23d90` |
| 155.6 | 210 | 210 | 0.036458333333333336 | 0 | `3efaad44c5f1485a9d9313c9b1f72076` |
| 157.4 | 210 | 210 | 0.036458333333333336 | 0 | `2242d9cceffb4d8ba2d20bd2970d27a3` |
| 159.0 | 210 | 210 | 0.036458333333333336 | 0 | `c5a8a53c4a4f45909dc241bce22d2715` |
| 160.0 | 210 | 210 | 0.036458333333333336 | 0 | `f875d48c8f794f19af077cf6c92a44fb` |
| 161.0 | 210 | 210 | 0.036458333333333336 | 0 | `7d4bc3b1c4834723ba1417525464cbb5` |
| 162.0 | 210 | 210 | 0.036458333333333336 | 0 | `938d2ef7352b494c86c976159a77cc81` |
| 163.0 | 210 | 210 | 0.036458333333333336 | 0 | `0de681e4b18841f0a75a40bb674e8c8d` |
| 164.2 | 210 | 210 | 0.036458333333333336 | 0 | `4ca3c313b2b848589d821a9d2697b646` |
| 166.0 | 210 | 210 | 0.036458333333333336 | 0 | `5319e6c8b032433da21c7ae88cfa7f15` |
| 168.0 | 210 | 210 | 0.036458333333333336 | 0 | `8cc350f00f584b959206652232119606` |
| 169.4 | 210 | 210 | 0.036458333333333336 | 0 | `bd47a179cb354878a4a12143c35f7ada` |
| 170.4 | 210 | 210 | 0.036458333333333336 | 0 | `30bad745db9d42beaa11fb84c504f747` |
| 171.4 | 210 | 210 | 0.036458333333333336 | 0 | `99609ec0166849e48f9ec8adb0cd52da` |
| 172.4 | 210 | 210 | 0.036458333333333336 | 0 | `5692425b361d42cfad20875f9a9a86f1` |
| 173.4 | 210 | 210 | 0.036458333333333336 | 0 | `42398eeb862f4383a97853f4b05fd33d` |
| 175.0 | 210 | 210 | 0.036458333333333336 | 0 | `0b67386a691c4fe694731169c7b2206c` |
| 176.6 | 210 | 210 | 0.036458333333333336 | 0 | `14a79c71908f47dead1fb9a3570b54d1` |
| 178.6 | 210 | 210 | 0.036458333333333336 | 0 | `63ad93c188964d82bd2853c45817b85b` |
| 179.8 | 210 | 210 | 0.036458333333333336 | 0 | `5053a241710f4a608aab49873ac27a2a` |
| 180.8 | 210 | 210 | 0.036458333333333336 | 0 | `babb2420908042d5be39e3f6984cf0f0` |
| 181.8 | 210 | 210 | 0.036458333333333336 | 0 | `670f94413c5a4aaa958ecf039ceb31b7` |
| 182.8 | 210 | 210 | 0.036458333333333336 | 0 | `9e8a100a62ff4fa2a64a801b733893af` |
| 183.8 | 210 | 210 | 0.036458333333333336 | 0 | `5ded36ae8017488ea595627c36275951` |
| 185.6 | 210 | 210 | 0.036458333333333336 | 0 | `6d65fe00c3cb40708771729b66d814ff` |
| 187.2 | 210 | 210 | 0.036458333333333336 | 0 | `2501fc5e6b7943cd8252f6bcfb402822` |
| 189.2 | 210 | 210 | 0.036458333333333336 | 0 | `7b0fe44b070444f58660764effa3c6ca` |
| 190.2 | 210 | 210 | 0.036458333333333336 | 0 | `53c373ac0a1b41b2ab5b5065ef4d8faa` |
| 191.2 | 210 | 210 | 0.036458333333333336 | 0 | `a71a2abd4ef84fed8ab1e21c1d1e9eac` |
| 192.2 | 210 | 210 | 0.036458333333333336 | 0 | `825effd7cfa046f59a88e13c00078cb9` |
| 193.2 | 210 | 210 | 0.036458333333333336 | 0 | `ed1bf7af0e2641a3813155f6deabbb07` |
| 194.2 | 210 | 210 | 0.036458333333333336 | 0 | `d2183260dc304edf9af95074d203abfd` |
| 196.2 | 210 | 210 | 0.036458333333333336 | 0 | `38a169175a71409fb0dcb2619af01f55` |
| 197.8 | 210 | 210 | 0.036458333333333336 | 0 | `5c01e531ea814cdba0a102be26c72012` |
| 199.6 | 210 | 210 | 0.036458333333333336 | 0 | `a3b57a308cdb4c9ba725019da70b23a5` |
| 200.6 | 210 | 210 | 0.036458333333333336 | 0 | `7a88176d2ed54e52877e3f9b3936765b` |
| 201.6 | 210 | 210 | 0.036458333333333336 | 0 | `cde01e9c197043cda95aa9a237c8d618` |
| 202.6 | 210 | 210 | 0.036458333333333336 | 0 | `5e1aaa82b8314580b59730a3bcd5efbb` |
| 203.6 | 210 | 210 | 0.036458333333333336 | 0 | `b801c7762f174f81b90a530a90f664b2` |
| 204.8 | 210 | 210 | 0.036458333333333336 | 0 | `ad8ef01cb1b7489da08ffea5446ec0e2` |
| 206.8 | 210 | 210 | 0.036458333333333336 | 0 | `defe8453f082429aafbe9c9d42ceeb37` |
| 208.6 | 210 | 210 | 0.036458333333333336 | 0 | `4747720ee3714d82b146bb0c650a2be0` |
| 210.0 | 210 | 210 | 0.036458333333333336 | 0 | `18a5af4c0081422ea61e7ca588f67ca9` |
| 211.0 | 210 | 210 | 0.036458333333333336 | 0 | `61d3700a7fcf443483a054f6d0883f32` |
| 212.0 | 210 | 210 | 0.036458333333333336 | 0 | `140cbef905c640fa8ff5e6b718ded4f3` |
| 213.0 | 210 | 210 | 0.036458333333333336 | 0 | `a4effb73bad741e781ea8474d386b6db` |
| 214.0 | 210 | 210 | 0.036458333333333336 | 0 | `e203af275a484623b2f8634fc95abee9` |
| 215.4 | 210 | 210 | 0.036458333333333336 | 0 | `f35f8d22fdf44effbad341c45a7d4ea2` |
| 217.2 | 210 | 210 | 0.036458333333333336 | 0 | `38110745807c4b1b96c73206b11a4007` |
| 219.0 | 210 | 210 | 0.036458333333333336 | 0 | `a42511361ec7405f98da41d7ab1c7063` |
| 220.2 | 210 | 210 | 0.036458333333333336 | 0 | `8ca062371fb6455b8f99591c1d24093e` |
| 221.2 | 210 | 210 | 0.036458333333333336 | 0 | `53637630974046db9a1245672e0142a6` |
| 222.2 | 210 | 210 | 0.036458333333333336 | 0 | `7fa53194c91f4fbabf361b3a449266b6` |
| 223.2 | 210 | 210 | 0.036458333333333336 | 0 | `744de929afb7498fb3e509d515f7a58f` |
| 224.2 | 210 | 210 | 0.036458333333333336 | 0 | `806f7ed4ea3e4a5daa03d2d5f60aba40` |
| 225.6 | 210 | 210 | 0.036458333333333336 | 0 | `0e9826fa814340008d3747fee8ddcddc` |
| 227.4 | 210 | 210 | 0.036458333333333336 | 0 | `d50dddfe251b4ee0b2adabaccc428bf3` |
| 229.4 | 210 | 210 | 0.036458333333333336 | 0 | `a0ed72c1f3e54901aeda053d3fb1921c` |
| 230.6 | 210 | 210 | 0.036458333333333336 | 0 | `a1a4e1a38715432e9ec66e4d17551780` |
| 231.6 | 210 | 210 | 0.036458333333333336 | 0 | `6df068363add47fb967dc7c6196f476e` |
| 232.6 | 210 | 210 | 0.036458333333333336 | 0 | `bda3a28634a6475898f97ff5930adca0` |
| 233.6 | 210 | 210 | 0.036458333333333336 | 0 | `11e36dd7f93d48c787f8ec22f4fdb38a` |
| 234.6 | 210 | 210 | 0.036458333333333336 | 0 | `b3fcab2ff49f488d931a277bf9c274b1` |
| 236.0 | 210 | 210 | 0.036458333333333336 | 0 | `ab2d57c446d24f07acab4af8c8753b88` |
| 238.0 | 210 | 210 | 0.036458333333333336 | 0 | `7e2b13ec3c0a4779b3a05c484a3a93fb` |
| 240.0 | 210 | 210 | 0.036458333333333336 | 0 | `54733c51c7e94f91b8540278c06fd66f` |
| 241.0 | 210 | 210 | 0.036458333333333336 | 0 | `a7fdbbac00ae4a19be5bb67fbd88dd18` |
| 242.0 | 210 | 210 | 0.036458333333333336 | 0 | `24d1d8c7624949ea9a7ce3f86137a7ba` |
| 243.0 | 210 | 210 | 0.036458333333333336 | 0 | `4e1826625dd248f3bd8eb535b7a32c21` |
| 244.0 | 210 | 210 | 0.036458333333333336 | 0 | `0dd3e0bff66c4593bb5754f4647826a2` |
| 245.0 | 210 | 210 | 0.036458333333333336 | 0 | `a4120065f62546bd9724e30a99232fa0` |
| 246.8 | 210 | 210 | 0.036458333333333336 | 0 | `e4f107fe97224d318b56a74d884ac102` |
| 248.4 | 210 | 210 | 0.036458333333333336 | 0 | `e0adb636b384493cbbab4ec7e9aff5b3` |
| 250.2 | 210 | 210 | 0.036458333333333336 | 0 | `2abdfe8578004f2f9d70d664a875e592` |
| 251.2 | 210 | 210 | 0.036458333333333336 | 0 | `909b05b52a9e49619446e8c82c1e9b69` |
| 252.2 | 210 | 210 | 0.036458333333333336 | 0 | `4cd6a41384cf46bf94128c93fa999121` |
| 253.2 | 210 | 210 | 0.036458333333333336 | 0 | `bad6707a17b64fc4943fb0dd8e42b6e4` |
| 254.2 | 210 | 210 | 0.036458333333333336 | 0 | `15c49a63fd8a4a9eb8eb3bffa9d37b7c` |
| 255.4 | 210 | 210 | 0.036458333333333336 | 0 | `9de4c3f06eba4f3291bff4dd35261bdf` |
| 257.4 | 210 | 210 | 0.036458333333333336 | 0 | `9e714b8235744a79bf61e72dc2d2b65f` |
| 259.0 | 210 | 210 | 0.036458333333333336 | 0 | `68215c83297c49af8f7da27f14a9d879` |
| 260.4 | 0 | 210 | 0.036458333333333336 | -210 | `ee76662e194a4cf287219616a6b256c5` |
| 261.4 | 0 | 210 | 0.036458333333333336 | 0 | `f300eb0b3c63457298aae0f5bca37ba5` |
| 262.4 | 0 | 210 | 0.036458333333333336 | 0 | `f549aa8c798e4b69bd4138687e4aa520` |
| 263.4 | 0 | 210 | 0.036458333333333336 | 0 | `91c60b70a4be4df3ad6ca33c1ae86cc1` |
| 264.4 | 0 | 210 | 0.036458333333333336 | 0 | `d141d4fe5d2c4c18969e738118449f7d` |
| 265.8 | 0 | 210 | 0.036458333333333336 | 0 | `877495681bd148d99338728a8640ce63` |
| 267.6 | 0 | 210 | 0.036458333333333336 | 0 | `b6f0fa89d17c489cb98aff9c9a766ddf` |
| 269.2 | 0 | 210 | 0.036458333333333336 | 0 | `a44f3d389bed40cc92b12854a6cf8b91` |
| 270.6 | 0 | 210 | 0.036458333333333336 | 0 | `5fee6c9bcdf243a58cc62833e442e315` |
| 271.6 | 20 | 210 | 0.036458333333333336 | 20 | `dedfe38810ca4ad8b3339c28fe7ccac7` |
| 272.6 | 20 | 210 | 0.036458333333333336 | 0 | `f3adc166f2a2439db013fb54c41f484b` |
| 273.6 | 20 | 210 | 0.036458333333333336 | 0 | `da470aeb116a4a95b8a052fc94fb1684` |
| 274.6 | 50 | 210 | 0.036458333333333336 | 30 | `62d6145177ad4029adba735d0c38d7a4` |
| 275.8 | 80 | 210 | 0.036458333333333336 | 30 | `ca7e69a998e343678ebda485b2fd3180` |
| 277.6 | 90 | 210 | 0.036458333333333336 | 10 | `2834458bc47e48f2874f2be0432e9706` |
| 279.4 | 90 | 210 | 0.036458333333333336 | 0 | `4cbe48b5a8dd43719ac3098275630607` |
| 280.8 | 100 | 210 | 0.036458333333333336 | 10 | `9ddcc056951d4c6a90ac8ef6078a31d8` |
| 281.8 | 110 | 210 | 0.036458333333333336 | 10 | `6cf44ae7e49e4e758d14c873e8eae9f9` |
| 282.8 | 110 | 210 | 0.036458333333333336 | 0 | `63847735f2454bed9ee93c29b99e86e3` |
| 283.8 | 150 | 210 | 0.036458333333333336 | 40 | `805deac09d5b475da029fc6479edbcdd` |
| 284.8 | 180 | 210 | 0.036458333333333336 | 30 | `091c7d30e5474ae591e115e852370dd2` |
| 286.0 | 200 | 210 | 0.036458333333333336 | 20 | `865a76ecc93a4b16aa3d6e5f832da787` |
| 287.4 | 200 | 210 | 0.036458333333333336 | 0 | `479537d8d9fe4289bbcd83edd9d40f07` |
| 289.2 | 200 | 210 | 0.036458333333333336 | 0 | `14ddb7c2f2394c54bd39ef95d8d865f8` |
| 290.6 | 200 | 210 | 0.036458333333333336 | 0 | `5ef2ab21fe164bd6b24ac761caf5c41f` |
| 291.6 | 200 | 210 | 0.036458333333333336 | 0 | `5641e93c7102443689f3bdc0de639688` |
| 292.6 | 240 | 240 | 0.041666666666666664 | 40 | `75b10c73c97f43fb9a35a75e83b53193` |
| 293.6 | 240 | 240 | 0.041666666666666664 | 0 | `2a9613caf2ad46eaae3009c7c5db4c9c` |
| 294.6 | 270 | 270 | 0.046875 | 30 | `a273bd51f8134467869ba5fd6905ee3e` |
| 295.6 | 320 | 320 | 0.05555555555555555 | 50 | `fbe7aa2e165a4764994c2802c4d1e737` |
| 297.2 | 350 | 350 | 0.06076388888888889 | 30 | `ea4101b3186342aab174821025bdd910` |
| 298.6 | 400 | 400 | 0.06944444444444445 | 50 | `171f5db8dffc4688b3bb39f4e988f51d` |
| 300.0 | 430 | 430 | 0.07465277777777778 | 30 | `ddca49ab66b24ecdb08862a5ba01cdcd` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=675
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1408 | 0.012733100197775375 / 0.0035854210145771503 | 0 / 1348 | 1348 / 0 | 1348 / 0 | 114 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1348 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/1348 | 0.0% | no attributable action-effect or objective-progress evidence (1348) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 103 | 0 / 0 | 570 | 66 | 0.0 | 0 |
| 30.0–60.0 | 105 | 0 / 0 | 455 | 68 | 2.0 | 0 |
| 60.0–90.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 90.0–120.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 120.0–150.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 150.0–180.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 180.0–210.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 210.0–240.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 240.0–270.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 270.0–300.0 | 150 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–384.414859653014 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `eb010aec98fe4658b6d302a1fee8ea2f` |
| 1.4 | 0 | 0 | 0.0 | 0 | `ccb1496ff4ad4d769a77dbc9f1c7e48f` |
| 3.2 | 0 | 0 | 0.0 | 0 | `5fb96ec5db984116ace611e0fce889af` |
| 5.0 | 1 | 1 | 0.0 | 1 | `a04e8aa82c6c421f828b793bf85d057d` |
| 6.0 | 1 | 1 | 0.0 | 0 | `80a3d0f864294bfd84330881bed03741` |
| 7.0 | 1 | 1 | 0.0 | 0 | `2978e33355c643a6a05cd2db60747703` |
| 8.0 | 1 | 1 | 0.0 | 0 | `f12cb01392904460b87c74d058a01322` |
| 9.0 | 1 | 1 | 0.0 | 0 | `3bd99dd2c4d84c6e9c567328c32c067a` |
| 10.2 | 1 | 1 | 0.0 | 0 | `783b5d37cae6419a91e9a08961ff1cf7` |
| 12.2 | 1 | 1 | 0.0 | 0 | `0f1ec613f99f41b5bcbb9a80dbe6ffc8` |
| 13.6 | 1 | 1 | 0.0 | 0 | `b37c6087fa194cd4ab6379c494619232` |
| 15.2 | 1 | 1 | 0.0 | 0 | `12da869486cc4af2a4ac6989a06fc86d` |
| 16.2 | 1 | 1 | 0.0 | 0 | `ebf4826cba114ba6bb76e04f1f0334b8` |
| 17.2 | 1 | 1 | 0.0 | 0 | `9ca7b0d419394d44a317cd68a6c84190` |
| 18.2 | 1 | 1 | 0.0 | 0 | `24700f0c0e4f476c98b11a5afc0923b7` |
| 19.2 | 1 | 1 | 0.0 | 0 | `51008a0991ea46f19e3e188760129e3a` |
| 20.4 | 1 | 1 | 0.0 | 0 | `8a80e66870b649f0a4a21a00bdb46a0d` |
| 22.0 | 1 | 1 | 0.0 | 0 | `fb542731501349bfa26fea2a5711b504` |
| 23.6 | 1 | 1 | 0.0 | 0 | `24eb1ca6d22b47f2ab261518ef2de885` |
| 25.2 | 1 | 1 | 0.0 | 0 | `4ca2e840678a4e94b9d806f2b2647018` |
| 26.2 | 1 | 1 | 0.0 | 0 | `f157a91e6979431e90b17b6081169fef` |
| 27.2 | 0 | 1 | 0.0 | -1 | `ab9b1d482195414785a3262172bd1c93` |
| 28.2 | 0 | 1 | 0.0 | 0 | `8d50bc2e21524989abae6562316638b0` |
| 30.2 | 0 | 1 | 0.0 | 0 | `c8202cfded454f99be5c3483799f344b` |
| 32.2 | 0 | 1 | 0.0 | 0 | `6a9f35ae655e4ee49c2a7d025f634568` |
| 33.6 | 0 | 1 | 0.0 | 0 | `84c867ff6a89400794577bc3be4f0109` |
| 34.6 | 1 | 1 | 0.0 | 1 | `92f6fb6d4203411fb5f56aca482f3fe3` |
| 35.6 | 1 | 1 | 0.0 | 0 | `c65a0bf613ff4b3c9a092a712e448805` |
| 36.6 | 1 | 1 | 0.0 | 0 | `90a86ce615264c1ba3d2c237bdf2e62a` |
| 37.6 | 1 | 1 | 0.0 | 0 | `25e744b3b6d342dd8536d196ab26d2e4` |
| 38.6 | 1 | 1 | 0.0 | 0 | `32efa4c8b45345f6b3e494ea5c22b3d9` |
| 40.2 | 1 | 1 | 0.0 | 0 | `5a31c9e94b0a4d14945a3d852894abf2` |
| 41.6 | 1 | 1 | 0.0 | 0 | `1ebd2e6d45c44e509967812ec2bc9a8f` |
| 43.6 | 1 | 1 | 0.0 | 0 | `9ca3cf0c78654157a20f037500ff0611` |
| 44.6 | 1 | 1 | 0.0 | 0 | `ae8f9a9d84f74e67bce7ebdb4e00f705` |
| 46.0 | 2 | 2 | 0.0011098779134295228 | 1 | `8a8d1c8fd84b454ea37cf1f774c1a2d3` |
| 48.0 | 2 | 2 | 0.0011098779134295228 | 0 | `c231d08ce98c408297cffc73ba58dcc1` |
| 49.6 | 2 | 2 | 0.0011098779134295228 | 0 | `ff8d3ce796c94ae7b705ce4fae6ac661` |
| 50.8 | 2 | 2 | 0.0011098779134295228 | 0 | `69158099c2bf42b4848fcbb6a65b5420` |
| 51.8 | 2 | 2 | 0.0011098779134295228 | 0 | `48546c13a158444cbddfe57cbda5dd6b` |
| 52.8 | 2 | 2 | 0.0011098779134295228 | 0 | `191f5c4a20194cdab883fb525186fa7d` |
| 53.8 | 2 | 2 | 0.0011098779134295228 | 0 | `a1c42328cd4d4c3b9df9999e8c53ad63` |
| 54.8 | 2 | 2 | 0.0011098779134295228 | 0 | `440d136c4c274cb7bce79c69efbbc2ca` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2145724af2f84a48b84fefdcba647eec` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `baa2dc47ea3f4762a1fb0efbb1ad114b` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f7a69d0fbf8d482e9217c9a209444d0d` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6808e4d668b74dd5b1a2214a6c5648a1` |
| 60.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7a97b1106340432ca5bf294a85bdddec` |
| 61.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6b9a9e87b5ab4428b9d541431fa4842f` |
| 62.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5d96dae8028044d5bde7508bbfd9d964` |
| 63.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2580c0404f1e497e82c9dcdb5bcbee18` |
| 64.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5723d113839a46c9b48a923bd6113d05` |
| 65.2 | 2 | 2 | 0.0011098779134295228 | 0 | `29188ac8406f421e8f9f9263db86881c` |
| 66.2 | 2 | 2 | 0.0011098779134295228 | 0 | `666b1f8580ee41b7b88ab403bd043a97` |
| 67.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5b5be882870d48ad9ab6a0037541b867` |
| 68.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7767c6cc09654923be0a5f7962e195e1` |
| 69.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e6c8417ef2af4e6fb8a07f9dd234d625` |
| 70.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b60dd862b6d04303a82329d38ae2a52f` |
| 71.2 | 2 | 2 | 0.0011098779134295228 | 0 | `adfe7220eb734aa1882eea29c8c2fe31` |
| 72.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d3c34a480fde45fe8b0c41db655f477d` |
| 73.2 | 2 | 2 | 0.0011098779134295228 | 0 | `979f9eba25e6446dbaf47136b8bd1c22` |
| 74.2 | 2 | 2 | 0.0011098779134295228 | 0 | `eaad19afd0144b8e8ba48c4d233c01e1` |
| 75.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b0048150d0ab4fcf89cc4615aed702ce` |
| 76.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f92594fdd26c447fbe5b64fa8fabe80a` |
| 77.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8e59ebb99d864eaaac6633bb77b6b7ec` |
| 78.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c4f4dd22c6b84284972e90daac29771b` |
| 79.2 | 2 | 2 | 0.0011098779134295228 | 0 | `33a50a901264421094ea2ed234ef4ed4` |
| 80.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c2b13c2bd58e4b0a91da73bc981754c9` |
| 81.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ce12ddfa370b413e828d78441e3d1514` |
| 82.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d247cdf0dd8f489f8d19d0987f49acad` |
| 83.2 | 2 | 2 | 0.0011098779134295228 | 0 | `087d7fc2787b4858bfb65f1b69afad9f` |
| 84.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4d25f854f0bb4d8bae0166fd765dc007` |
| 85.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0148bff56bbd4f5eadf3305e1ebbf590` |
| 86.2 | 2 | 2 | 0.0011098779134295228 | 0 | `01d4271424824562b4e31e65f5d5a8fa` |
| 87.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c53806b38c7a484ba664d477d25e83b5` |
| 88.2 | 2 | 2 | 0.0011098779134295228 | 0 | `174adb25cef04d01b695393d8e6855a0` |
| 89.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f6275b1053384bba92ea3c2c9e07c194` |
| 90.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a8bda92c64c14f239804909461807080` |
| 91.2 | 2 | 2 | 0.0011098779134295228 | 0 | `82046cb363854b2a8a150e19ebb6db26` |
| 92.2 | 2 | 2 | 0.0011098779134295228 | 0 | `735da53dac314ad9903368051221c025` |
| 93.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d9ef1086fab14483b87b3aea4a45b12c` |
| 94.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f42bb96fdff94f94ae43b0fb4af2b12a` |
| 95.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8d223173bc23421e8870ff2340f22bb6` |
| 96.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dfe3950107834931a138c0b9c62df01e` |
| 97.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6b460653e1e14d348f7b5689cd527c16` |
| 98.2 | 2 | 2 | 0.0011098779134295228 | 0 | `984db7c499864b238fb0a89c72eee301` |
| 99.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dffb1ece793a4786a90cba1e2ed5946c` |
| 100.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7c87f0a9e20b42fe98e75f174ecaa170` |
| 101.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1b42077a129e4da1b443334527af1ac3` |
| 102.2 | 2 | 2 | 0.0011098779134295228 | 0 | `68055c445a2446e48b659e10153eaf91` |
| 103.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5d21bef225174260afdc8d073c42a5ad` |
| 104.2 | 2 | 2 | 0.0011098779134295228 | 0 | `64201f9e31e94b88976fe2867e323e4f` |
| 105.2 | 2 | 2 | 0.0011098779134295228 | 0 | `442defa378e34161a344ff1b124d295c` |
| 106.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a1b3926141cf4b11a58736ddbfad568a` |
| 107.2 | 2 | 2 | 0.0011098779134295228 | 0 | `66407eb6d5ba4af88809cea7d6ca179a` |
| 108.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7e0c771e86194e34b5cfd403590e96cc` |
| 109.2 | 2 | 2 | 0.0011098779134295228 | 0 | `27119631b6fc497aa1f23908acb4bff8` |
| 110.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fb905d400ef14549995369195234b357` |
| 111.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a8c0e21b235843ab8bb81d2c672226ff` |
| 112.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b961d4827e5e4d239f7ccaa857a452e7` |
| 113.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d3b36c5af8b348c28af2f9b76b6c0597` |
| 114.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3148f8fdaa5c4407aa7fe3c403fd9dab` |
| 115.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9cfa522b721d434db520dafea3ee52fe` |
| 116.2 | 2 | 2 | 0.0011098779134295228 | 0 | `55a3816a5df24161aefdeffab64b78e7` |
| 117.2 | 2 | 2 | 0.0011098779134295228 | 0 | `138a7eb5c78d40f381f64790eb2d0036` |
| 118.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f3242ed4eaae4c74b11c6788b58d82d7` |
| 119.2 | 2 | 2 | 0.0011098779134295228 | 0 | `59b488192b4847d7a6203437f769f718` |
| 120.2 | 2 | 2 | 0.0011098779134295228 | 0 | `84d4a5ae936849bb8c68c1d0ce28467f` |
| 121.2 | 2 | 2 | 0.0011098779134295228 | 0 | `03ea9cc1b36b443bb4f26e349a3c7944` |
| 122.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3843a8b337294acfb94638c334b08910` |
| 123.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1fb0ef8807104cd7b33051971fd6f943` |
| 124.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dcb7f224806e4d518a4946e075455d3f` |
| 125.2 | 2 | 2 | 0.0011098779134295228 | 0 | `65ff280067be44dbb0b2571107ee5dd9` |
| 126.2 | 2 | 2 | 0.0011098779134295228 | 0 | `476fb01ba78c450ea99f79a524fb752e` |
| 127.2 | 2 | 2 | 0.0011098779134295228 | 0 | `99ebc982d78642ce8a9fac301e858504` |
| 128.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4966c70ed63b4e6380686b36638c07c5` |
| 129.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dbc18dfdf18748138522b5d2f3a16fb1` |
| 130.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c870543fd6a64766b7666faefffca4bb` |
| 131.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e952332200c74fe89822d1bfafdecaec` |
| 132.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4b57099b4b594a899a66fb1a544c5c47` |
| 133.2 | 2 | 2 | 0.0011098779134295228 | 0 | `741f73f2c24a456c97bdd84f830a95b8` |
| 134.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5d826ff875e34eb5b20294efa739a36e` |
| 135.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1e7d064ad1684a8ca34ffd10dde6a347` |
| 136.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c6731064c91f471095de30f843a9e5d9` |
| 137.2 | 2 | 2 | 0.0011098779134295228 | 0 | `df9768b395f44d92bccc889fd1516a5d` |
| 138.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4dcb0ec9f16c40bca51e2d3d0ecadff7` |
| 139.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2d07d2a2fbf64e6d95fa0a92b9acf483` |
| 140.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b268c85215064b879e62c9ed96b59e2a` |
| 141.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bfacb0cbd3494ef9b455fe463c92fea7` |
| 142.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ebb56e61d51d44569eee88bdcc9707ab` |
| 143.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3c1fe3cc96b34907b67c596facd8ab3e` |
| 144.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3d4bc0aa4bab4ec3bf2c5b16c34514ac` |
| 145.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b5cf909fde3541d2abdd22975443fd0f` |
| 146.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8b72f387b2cc492daeb043662bb83329` |
| 147.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a955c6375e0c48208c933dfd144fa815` |
| 148.2 | 2 | 2 | 0.0011098779134295228 | 0 | `efc270c05478487f81a38037eb566747` |
| 149.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ebd3394ac0dd4753a03ac10ec52f9817` |
| 150.2 | 2 | 2 | 0.0011098779134295228 | 0 | `91626696614e4097bdc838fdf87502d8` |
| 151.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7e67aa57e41f442a82036e6ae981f7aa` |
| 152.2 | 2 | 2 | 0.0011098779134295228 | 0 | `601dccea22a94fc187c06039c39b6de6` |
| 153.2 | 2 | 2 | 0.0011098779134295228 | 0 | `35d22ee06e0f4b4d922a680b72b489f3` |
| 154.2 | 2 | 2 | 0.0011098779134295228 | 0 | `58f2bc94b0174836ab40562626897ad0` |
| 155.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cd64880683b04226ba54c389930a1afa` |
| 156.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e8734b2de30448f3a4a27343c3da6133` |
| 157.2 | 2 | 2 | 0.0011098779134295228 | 0 | `750fb6fa2bbd428b83fbf5c54925fc48` |
| 158.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e12d79198aa34dbeaf0b7190932c3b0b` |
| 159.2 | 2 | 2 | 0.0011098779134295228 | 0 | `53791abbc70c49ee84400df0f023a7bc` |
| 160.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cae5726af60e4ac295ae87a60b9a0ca8` |
| 161.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bcb79d83ee054c14a2049bcae52a030f` |
| 162.2 | 2 | 2 | 0.0011098779134295228 | 0 | `40b22c4b45834abcbbcc2b4370bdfdc1` |
| 163.2 | 2 | 2 | 0.0011098779134295228 | 0 | `608060b303f140c9973c85f77f7c584d` |
| 164.2 | 2 | 2 | 0.0011098779134295228 | 0 | `aaae9b983b3846ef92a262902da5ee12` |
| 165.2 | 2 | 2 | 0.0011098779134295228 | 0 | `83cb245956ac46a7a95b03a0e15aa840` |
| 166.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a9c410f38c3649d99178a2433e41e20d` |
| 167.2 | 2 | 2 | 0.0011098779134295228 | 0 | `783d8ec6597b4eea87e44ac4de55b1be` |
| 168.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a9a73c6c9b914d4ca79c1aa46c66342e` |
| 169.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7fcca71e55194e518b77987f154cb1ca` |
| 170.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e50eb41cec0949a4b27cf918234cd030` |
| 171.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2f25990257ce4ab59ddcd86bdaadd43f` |
| 172.2 | 2 | 2 | 0.0011098779134295228 | 0 | `21d5b12383c54ba4a5290e8ffc491711` |
| 173.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dfbd8a0cbfff46f8a893aa469db28799` |
| 174.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c1526a5018c34e409abe45e425300213` |
| 175.2 | 2 | 2 | 0.0011098779134295228 | 0 | `84acaa6834ef4b1ea32fd80746ff04af` |
| 176.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ca4c94886e664e389e574a152190f2d1` |
| 177.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a2a257cb684c410caa843378882284e4` |
| 178.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c62775a469ca4814a50e66c8709aed63` |
| 179.2 | 2 | 2 | 0.0011098779134295228 | 0 | `12e85e25e08d4962bbe6e927578c9768` |
| 180.2 | 2 | 2 | 0.0011098779134295228 | 0 | `385b5a72780e4abeaccddc2754d8934b` |
| 181.2 | 2 | 2 | 0.0011098779134295228 | 0 | `03f1cf9e5be349cd881484c51e32cb65` |
| 182.2 | 2 | 2 | 0.0011098779134295228 | 0 | `248f98afb4e2466ab526e2f036b322ab` |
| 183.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f7501f4222964608bcc83aa29f055466` |
| 184.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ff79e5b5e2444230a681a64f07428047` |
| 185.2 | 2 | 2 | 0.0011098779134295228 | 0 | `636f64b12e5b4bcd9c9987da00bbc0f7` |
| 186.2 | 2 | 2 | 0.0011098779134295228 | 0 | `153aa870e4d149068ee2125886447631` |
| 187.2 | 2 | 2 | 0.0011098779134295228 | 0 | `782cf2a0543c49669227ac03e1af20f4` |
| 188.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b62da31f6c734bf0a802e210b534b296` |
| 189.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5adadd780aa243c2a77a50e33805b05a` |
| 190.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a7cc8015ef5e40e9aa7d6a1d19e9a807` |
| 191.2 | 2 | 2 | 0.0011098779134295228 | 0 | `49b6b19f1638417b8d620498a0f39209` |
| 192.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f0722f5958224053aa7bb6091e9c5ebe` |
| 193.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f7a3fd6442e64609a42ac64d9aa10a6d` |
| 194.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0cfcaf035fdf4829b810d0f8385faecc` |
| 195.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6af85831457744f48aae384b313aecab` |
| 196.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ba932e4f11354e81bb6c4bfd9cd181ff` |
| 197.2 | 2 | 2 | 0.0011098779134295228 | 0 | `18dcc01df9b34fb984c9e86c39ea6d7f` |
| 198.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1decde1536324406bf053565d903f81f` |
| 199.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3686179f03934ebc8e016e11187a725c` |
| 200.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bf68be16404f40d1bf80d4f4467f5df8` |
| 201.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ecf0b170ab5c44ea80e15663cc6204ac` |
| 202.2 | 2 | 2 | 0.0011098779134295228 | 0 | `925e6349a7684f5c88eb2a482a8aafc1` |
| 203.2 | 2 | 2 | 0.0011098779134295228 | 0 | `41aae60b17b84fceb4a66d7832acfdf7` |
| 204.2 | 2 | 2 | 0.0011098779134295228 | 0 | `26f009da8a574ac98e5ddc4fa42152c0` |
| 205.2 | 2 | 2 | 0.0011098779134295228 | 0 | `71135dd8d1d14c229d86a92cec827c5c` |
| 206.2 | 2 | 2 | 0.0011098779134295228 | 0 | `94f4a6bb6d584598830a0b165a29b0fe` |
| 207.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c492d690150444c598760c41108b2635` |
| 208.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f2a9754c25434c34811388fbacc83bc0` |
| 209.2 | 2 | 2 | 0.0011098779134295228 | 0 | `46ef8f66abb64fe4825a21a2de146a18` |
| 210.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e10b83203340417188e36b8d43ea74ea` |
| 211.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ace58fa43861471cb51bce19741a1b4b` |
| 212.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d764644e47c14398884210b3bcd2cb98` |
| 213.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cb18b96990b140a995893f26bda5e7ba` |
| 214.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e0db25129f724aaf8420b5eaa532296a` |
| 215.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fce68b9619294cddb018f7a0cf41c5e5` |
| 216.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7290f302cfec4b8aafb9a29db9f0003d` |
| 217.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b850b082e6954f79bdc9596462c6a2eb` |
| 218.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d7520907a39b4438863343cfa16834a9` |
| 219.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3d72a3a51569427faacab3b316a4ae22` |
| 220.2 | 2 | 2 | 0.0011098779134295228 | 0 | `453c50adaa194ff789fa2413650d99d8` |
| 221.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5d6f9035063d42538d7b81730e86e15a` |
| 222.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1628051eb3a042c1bc4494be2956802a` |
| 223.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dcc1ad1dc5444b37adf650eeab091c86` |
| 224.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1da4a287052b43558584ec1f02590357` |
| 225.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fcf9c1005e394c70af495a9280c0299d` |
| 226.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bce4c0ab1cbe41cc8062e710ec647612` |
| 227.2 | 2 | 2 | 0.0011098779134295228 | 0 | `14580469c7fa45d18d520a6492cdd180` |
| 228.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f75fd0e40aa34ea8b6da517937d443cd` |
| 229.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d7ec3492e9de44df95a62ff8759690f9` |
| 230.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1d82c6ecd75944a4abcc814b7a94cf20` |
| 231.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6b39927c56714384a33a2b2030290482` |
| 232.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bd2e8b3281e0404e8d32972ffef3455c` |
| 233.2 | 2 | 2 | 0.0011098779134295228 | 0 | `b4ea5e0f5f5f4689a844808ac9b3a627` |
| 234.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f1aee5656c3e4abf94c64cfbcc2fcdd0` |
| 235.2 | 2 | 2 | 0.0011098779134295228 | 0 | `317c6f47f80940ffa14f77c652e9e4ec` |
| 236.2 | 2 | 2 | 0.0011098779134295228 | 0 | `aa867005fccd44a8904b814e8507f98b` |
| 237.2 | 2 | 2 | 0.0011098779134295228 | 0 | `49b3605efe1048d38615cbfc08aa7f6f` |
| 238.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e555ea22c02742cb9e4e5964071cdca6` |
| 239.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3c152630dba949da9bd0dc45a8570b71` |
| 240.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8575fb51287f40dcbee809ee196eb1c2` |
| 241.2 | 2 | 2 | 0.0011098779134295228 | 0 | `0c07988fe7824b12b55cd682bcded92e` |
| 242.2 | 2 | 2 | 0.0011098779134295228 | 0 | `eb2327f143a94f87bfc506d4f8959257` |
| 243.2 | 2 | 2 | 0.0011098779134295228 | 0 | `524e13f843cf42beac371d0ba0a4d77c` |
| 244.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cbbb15bcf067477cb0b1b9c766705114` |
| 245.2 | 2 | 2 | 0.0011098779134295228 | 0 | `18294db8223a4e18890b2284c7d4629d` |
| 246.2 | 2 | 2 | 0.0011098779134295228 | 0 | `92a7e6ec01ad4aed911ee4b3a16f2887` |
| 247.2 | 2 | 2 | 0.0011098779134295228 | 0 | `13b311041dac43af8f4e10890124ab3f` |
| 248.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6d8ebc8800a8420c8e73dcbde4614bc1` |
| 249.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e94f96c1c30d4be69ba23774d1ecfb6f` |
| 250.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d81eb1bf6deb4943aaa73165356500b9` |
| 251.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7102c168ecc84d9b9b16da89ba7b4ceb` |
| 252.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2f8ae0bd58c74f19af8c7176f291887c` |
| 253.2 | 2 | 2 | 0.0011098779134295228 | 0 | `06598e7f3b1544a3a07a2072a4c6a596` |
| 254.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d50e605700ac48ac9f9826628117c431` |
| 255.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c78fcb8a67bc4fb08ef9c9e7411296b6` |
| 256.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4f05af05bb764e40ad5033d32be5ee97` |
| 257.2 | 2 | 2 | 0.0011098779134295228 | 0 | `527bd3d874ef43eda7cdceccee66c32b` |
| 258.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6000c8751e924f46b43724a785d705f0` |
| 259.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e2b065c06c0548d2b8aa217fba72df12` |
| 260.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7bfc47d8c25c42f99eef34e5c9467401` |
| 261.2 | 2 | 2 | 0.0011098779134295228 | 0 | `17be210ee79246aa96e572983e03be18` |
| 262.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7719d79fd6da4e4e92713a41d139ed4e` |
| 263.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f1ec3730627f4a2c89a6432d712ebd72` |
| 264.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d3788a7a40674a389e6ada3d3917c109` |
| 265.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3afcf7debafb4539866732c8eba56ca8` |
| 266.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a266ba620aa44817ad8bea10bcd80a0a` |
| 267.2 | 2 | 2 | 0.0011098779134295228 | 0 | `05db3fbdb76e4c86abe956d138dc7886` |
| 268.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9ab524b7f8c142c7adbc862e3a147d59` |
| 269.2 | 2 | 2 | 0.0011098779134295228 | 0 | `50442bcaeddf4345a3948f2bad47d066` |
| 270.2 | 2 | 2 | 0.0011098779134295228 | 0 | `34ddf866ecb144289d2e56828ad2cce2` |
| 271.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8ebeca10e77a451990bc8c80caf6e97b` |
| 272.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7df62ad7231e48e6937757b6bba63ce8` |
| 273.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c11568318fdc4bc4b6dae1fc0cbab7ef` |
| 274.2 | 2 | 2 | 0.0011098779134295228 | 0 | `94a1f9ea652843af82add71aca2c31d6` |
| 275.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d4015620c31642c0b040decf7e1b38c9` |
| 276.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2d197312072e44f382cd483f61051846` |
| 277.2 | 2 | 2 | 0.0011098779134295228 | 0 | `159f5cbb63cf4ee0a24672c6dd7071e3` |
| 278.2 | 2 | 2 | 0.0011098779134295228 | 0 | `dbb1b02c5d9e44a8823421d9ce2b371c` |
| 279.2 | 2 | 2 | 0.0011098779134295228 | 0 | `013531fca2ac48889607810f0aca2199` |
| 280.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5ee1c544158241799355bd5087d2fb99` |
| 281.2 | 2 | 2 | 0.0011098779134295228 | 0 | `bb9e27ab641c470bb32b62010e4ac473` |
| 282.2 | 2 | 2 | 0.0011098779134295228 | 0 | `712fd4cbf3ab4755bb934bbbd657dd48` |
| 283.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9654ba1172ee4896b281e3c38d7d1cdd` |
| 284.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d4b7aa54118047458ee72c37da680806` |
| 285.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8674c4fcc27741db94f25390607c98fe` |
| 286.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1d075735195f4730905c250438c0f131` |
| 287.2 | 2 | 2 | 0.0011098779134295228 | 0 | `43c71106b7a944daa8320b577de3c726` |
| 288.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8a328f9d1d354b6c9168d50819eee8e1` |
| 289.2 | 2 | 2 | 0.0011098779134295228 | 0 | `477f8e091e2b43b089771c8d54f29a85` |
| 290.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3f964fb448b44aef8c6a99c05512f98b` |
| 291.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3a1d6c1b534a4728a3ea50888c9ddb63` |
| 292.2 | 2 | 2 | 0.0011098779134295228 | 0 | `12a22d15d0034dfca508b60c1d8d2f18` |
| 293.2 | 2 | 2 | 0.0011098779134295228 | 0 | `e415d81938fa43c99546ca39e034313e` |
| 294.2 | 2 | 2 | 0.0011098779134295228 | 0 | `066c0bb2eb414b05a025afb001d70e41` |
| 295.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c7b8b6f7decf4cd4a323c51732c90911` |
| 296.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f7c82222d8b24538b576fdbd3461f3bb` |
| 297.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2d3a60bcd5d5407d9144183f06971477` |
| 298.2 | 2 | 2 | 0.0011098779134295228 | 0 | `65f9538eef9e4de2bbed7fbc08a16b88` |
| 299.2 | 2 | 2 | 0.0011098779134295228 | 0 | `10a31552c2104d3fae3125623c4ad85b` |
| 300.0 | 2 | 2 | 0.0011098779134295228 | 0 | `dc7ef0010e0e48f59f9271fd5ae60ce7` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=1348
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 746 | 0.1673271156670045 / 0.4023528439865913 | 0 / 231 | 231 / 0 | 231 / 0 | 163 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 231 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/231 | 0.0% | no attributable action-effect or objective-progress evidence (231) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 86 | 0 / 0 | 25 | 10 | 30.0 | 0 |
| 30.0–60.0 | 104 | 0 / 0 | 70 | 64 | 30.0 | 0 |
| 60.0–90.0 | 90 | 0 / 0 | 97 | 55 | 31.0 | 0 |
| 90.0–120.0 | 97 | 0 / 0 | 45 | 35 | 11.0 | 0 |
| 120.0–150.0 | 61 | 0 / 0 | 71 | 3 | 0.0 | 0 |
| 150.0–180.0 | 61 | 0 / 0 | 53 | 1 | 0.0 | 0 |
| 180.0–210.0 | 62 | 0 / 0 | 130 | 3 | 0.0 | 0 |
| 210.0–240.0 | 59 | 0 / 0 | 374 | 11 | 0.0 | 0 |
| 240.0–270.0 | 62 | 0 / 0 | 136 | 10 | 0.0 | 0 |
| 270.0–300.0 | 64 | 0 / 0 | 120 | 4 | 0.0 | 0 |
| 300.0–308.60647965298267 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `52fd1f5d63c5437c96ed92c101fc5a09` |
| 2.0 | 2 | 2 | 0.0033333333333333335 | 2 | `048960f1f5df49cebc755b12fb9219e7` |
| 3.4 | 3 | 3 | 0.005 | 1 | `e9237898a04e442c816a3bf356c91ece` |
| 4.4 | 4 | 4 | 0.006666666666666667 | 1 | `b40d00aa13c14315860b1f0b6fe92b13` |
| 6.0 | 6 | 6 | 0.01 | 2 | `2a9b819d806c432598ee620934d45919` |
| 8.0 | 8 | 8 | 0.013333333333333334 | 2 | `80c621099b884491b512e992db083f1a` |
| 9.4 | 9 | 9 | 0.015 | 1 | `dd97682aec5e40e49dc52b605a1535ee` |
| 11.0 | 11 | 11 | 0.018333333333333333 | 2 | `250b33d194b5486e900e60fe774d418b` |
| 13.0 | 13 | 13 | 0.021666666666666667 | 2 | `c12d5e1ace044ef2bca91cd216e7fc6f` |
| 15.0 | 15 | 15 | 0.025 | 2 | `dfbc8f429e6948e3b2fb9e9ca0b12ced` |
| 16.2 | 16 | 16 | 0.02666666666666667 | 1 | `be344841ce37492da4b6ecb24041bbb4` |
| 18.0 | 18 | 18 | 0.03 | 2 | `28e797aa35534c8998ea6e24f1de7d21` |
| 19.8 | 20 | 20 | 0.03333333333333333 | 2 | `9b576fdd57a540a5b4f417b4a9a89742` |
| 21.4 | 21 | 21 | 0.035 | 1 | `03d399c17ce9491c81020e573e1116d8` |
| 22.4 | 22 | 22 | 0.03666666666666667 | 1 | `cef057abd60b4290b6e835a07ded0f0a` |
| 23.4 | 23 | 23 | 0.03833333333333333 | 1 | `caa69597d0f14b6aaefdb2e839b7e8e9` |
| 24.4 | 24 | 24 | 0.04 | 1 | `45128d1220da45a7bfbf1867c730f5cf` |
| 25.4 | 25 | 25 | 0.041666666666666664 | 1 | `389ef3ec368840f1b68a114e3d1f14f2` |
| 26.6 | 26 | 26 | 0.043333333333333335 | 1 | `8af8ff0d68ca47ea8726ea1b5cd11bee` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 2 | `3a67b67f889d4931863be9e9d9a39722` |
| 30.0 | 30 | 30 | 0.05 | 2 | `e11497d4a5874405961fa42c6e63fec7` |
| 31.6 | 31 | 31 | 0.051666666666666666 | 1 | `e1fb777e3ce4457fa80ddad8fd8c37fa` |
| 32.6 | 32 | 32 | 0.05333333333333334 | 1 | `d3f7b2fbe4c94d20bb3f7bd49687c694` |
| 33.6 | 33 | 33 | 0.055 | 1 | `7f14bcd5d19c4c558fd6ab6d0ed0a371` |
| 34.6 | 34 | 34 | 0.056666666666666664 | 1 | `c01cd4e25b0c411eac1887975c78f4b8` |
| 35.6 | 35 | 35 | 0.058333333333333334 | 1 | `b0ab4c96877c423d9d27167ba553e548` |
| 36.8 | 37 | 37 | 0.06166666666666667 | 2 | `a228d1be6b2f49c5834b185d3085eee9` |
| 38.4 | 38 | 38 | 0.06333333333333334 | 1 | `5561b6c97a464fabbf9feeff181ec469` |
| 40.2 | 40 | 40 | 0.06666666666666667 | 2 | `cd17f1b7f5484adb8d8aed38c84ff41f` |
| 41.6 | 41 | 41 | 0.06833333333333333 | 1 | `7a8b023341254ee698c269ee0595f7b7` |
| 42.6 | 42 | 42 | 0.07 | 1 | `5bb99183d3bf496d94f751cd5b747ab7` |
| 43.6 | 43 | 43 | 0.07166666666666667 | 1 | `59977fecdc72464fbcfe4c8db2207c61` |
| 44.6 | 44 | 44 | 0.07333333333333333 | 1 | `771326b9c26c46779be930ad9f32453d` |
| 45.6 | 45 | 45 | 0.075 | 1 | `23b3316ae07f483db17bd524c4bb3288` |
| 46.8 | 47 | 47 | 0.07833333333333334 | 2 | `e3184a007d414f0499c3fb6cd8ba2e7c` |
| 48.6 | 48 | 48 | 0.08 | 1 | `4cbfda030bc24a3ba509897cca939ebb` |
| 50.2 | 50 | 50 | 0.08333333333333333 | 2 | `718910b696de4d94b09a72094484197b` |
| 51.6 | 51 | 51 | 0.085 | 1 | `e418bc485c5341bda4fa553de492c53d` |
| 52.6 | 52 | 52 | 0.08666666666666667 | 1 | `becfd194dd3b4e0593b1574dcf836c3d` |
| 53.6 | 53 | 53 | 0.08833333333333333 | 1 | `f0d0193cb97543678ba829468c7bd009` |
| 54.6 | 54 | 54 | 0.09 | 1 | `ea88da0d84b14287bff07890ce7034b5` |
| 55.6 | 55 | 55 | 0.09166666666666666 | 1 | `2510b4fefb954537a18b2a53824df5f3` |
| 56.8 | 56 | 56 | 0.09333333333333334 | 1 | `91c3fff4814840e28fbd92ae76be29e8` |
| 58.2 | 58 | 58 | 0.09666666666666666 | 2 | `d4c59fa3d41f4606939ffdfe7d11b8bd` |
| 60.2 | 60 | 60 | 0.1 | 2 | `12d87365278c4daa8060cbba7fbd7481` |
| 61.6 | 61 | 61 | 0.10166666666666667 | 1 | `038d2856e11e4655bf509498971876aa` |
| 63.4 | 63 | 63 | 0.105 | 2 | `ec806ff45c2c4322ad0d0e8704c8aa70` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 2 | `97c113d8a5ab4d128527d9d90a1ac809` |
| 66.8 | 66 | 66 | 0.11 | 1 | `1ec1a1da23534731a4c36921edceaa08` |
| 68.2 | 68 | 68 | 0.11333333333333333 | 2 | `1ef145ffca9b4949861b25d780562d65` |
| 69.8 | 69 | 69 | 0.115 | 1 | `5294c28694474985ab23e20d00634ec7` |
| 71.4 | 71 | 71 | 0.11833333333333333 | 2 | `7a059dbc6fec4da89d5624e7b796c137` |
| 72.8 | 72 | 72 | 0.12 | 1 | `4344e8272e3e4e0a96ecefb81a994ee4` |
| 73.8 | 73 | 73 | 0.12166666666666667 | 1 | `dc5daa0d95af4347bb9c8c7c5c5656b9` |
| 74.8 | 74 | 74 | 0.12333333333333334 | 1 | `fd55234e639c46c785792eda80950234` |
| 75.8 | 75 | 75 | 0.125 | 1 | `cbb35e1c1d9a4eb0a12a16fa7d9236c5` |
| 76.8 | 76 | 76 | 0.12666666666666668 | 1 | `396751d37e544555b90e87215a8d838a` |
| 78.2 | 78 | 78 | 0.13 | 2 | `5057db3e32b1401999467991886c6fce` |
| 79.6 | 79 | 79 | 0.13166666666666665 | 1 | `5a4d680973754235b757d3b7fae6c285` |
| 81.2 | 81 | 81 | 0.135 | 2 | `fe77309b431043a781dd359cd31ea1c5` |
| 82.8 | 82 | 82 | 0.13666666666666666 | 1 | `dcba70e12405482280427967cb6fa1db` |
| 83.8 | 83 | 83 | 0.13833333333333334 | 1 | `a7fb995e036b41cab82a65f98aea50d3` |
| 84.8 | 84 | 84 | 0.14 | 1 | `f8c917a93284433c99b5732f38c69aa9` |
| 85.8 | 85 | 85 | 0.14166666666666666 | 1 | `e4dac7c5cb46410e83da395aabe6fff5` |
| 86.8 | 86 | 86 | 0.14333333333333334 | 1 | `78576e2099cc4ed89c2caed0c4556047` |
| 88.0 | 88 | 88 | 0.14666666666666667 | 2 | `9d64b0b817e8497eb042f8130b08ced2` |
| 89.6 | 89 | 89 | 0.14833333333333334 | 1 | `c71b8f40625047dca6037f4f7fa7b4b4` |
| 91.6 | 91 | 91 | 0.15166666666666667 | 2 | `aa8886eba86645148b73f6e3cad22755` |
| 93.0 | 93 | 93 | 0.155 | 2 | `cc94b1d1118f44729f042305937e3a8b` |
| 94.0 | 94 | 94 | 0.15666666666666668 | 1 | `c0b925b2cfa848368fd0ff91da96681f` |
| 95.0 | 95 | 95 | 0.15833333333333333 | 1 | `78a360bc8f5447c9b277176c2fe1fb68` |
| 96.0 | 96 | 96 | 0.16 | 1 | `49d36d0be91a443d82818d546f3e37ed` |
| 97.0 | 97 | 97 | 0.16166666666666665 | 1 | `17dbb29def474b8b8c933bc36935d6e1` |
| 98.2 | 98 | 98 | 0.16333333333333333 | 1 | `a39c93f994b449deba89d1e06cac4667` |
| 100.0 | 100 | 100 | 0.16666666666666666 | 2 | `41ef9028d44c46d5b149116e1682c6b9` |
| 101.6 | 100 | 100 | 0.16666666666666666 | 0 | `4c40e4b6d328406d94f1d7f3b77dc542` |
| 103.0 | 100 | 100 | 0.16666666666666666 | 0 | `0685c8bc1e3f47e3bf3b60e9328a8602` |
| 104.0 | 100 | 100 | 0.16666666666666666 | 0 | `e1adf12bbc8c410e8a25635e6f1a6a67` |
| 105.0 | 100 | 100 | 0.16666666666666666 | 0 | `3c1c2344c9d444dc9a53015646f53535` |
| 106.6 | 100 | 100 | 0.16666666666666666 | 0 | `f6aec2d2c12146ae933811f253874fab` |
| 107.6 | 100 | 100 | 0.16666666666666666 | 0 | `6be0cac18fbf4beda4c504dc5b3e4cc4` |
| 108.6 | 100 | 100 | 0.16666666666666666 | 0 | `5c585c39012c41a7811ccde574b47d25` |
| 109.6 | 100 | 100 | 0.16666666666666666 | 0 | `d62c2e5fc9b0469f8ed1cf42421d9a50` |
| 110.6 | 100 | 100 | 0.16666666666666666 | 0 | `465205e87c47472babe4bd939888c8b3` |
| 111.8 | 100 | 100 | 0.16666666666666666 | 0 | `66b4dbdace184caead81ae913cca2e31` |
| 113.6 | 100 | 100 | 0.16666666666666666 | 0 | `ff5c701ca2284b1186ac5d9662797ba1` |
| 115.6 | 100 | 100 | 0.16666666666666666 | 0 | `f97e96db728046a4827302c066d2e42e` |
| 117.6 | 100 | 100 | 0.16666666666666666 | 0 | `673454a495e244a8b67cb8cc80acd43d` |
| 119.2 | 100 | 100 | 0.16666666666666666 | 0 | `cef9c42051f54f5983409325f2980777` |
| 121.0 | 100 | 100 | 0.16666666666666666 | 0 | `24fb8f0aa3c545c9acb70157813dc027` |
| 122.6 | 100 | 100 | 0.16666666666666666 | 0 | `beef46dcd7bf491988813b0b48e6589d` |
| 124.4 | 100 | 100 | 0.16666666666666666 | 0 | `330925a04bd44cb9a96581fc1ec80030` |
| 126.2 | 100 | 100 | 0.16666666666666666 | 0 | `0038c963c0b1497584c8d5ff8c8691aa` |
| 128.2 | 100 | 100 | 0.16666666666666666 | 0 | `dd437941b7714c6fbfa1572c44c6682c` |
| 130.2 | 100 | 100 | 0.16666666666666666 | 0 | `439d507d1e144845b913da3a8dc720f2` |
| 131.8 | 100 | 100 | 0.16666666666666666 | 0 | `e245b9fae4bd467587e6b93cd321e25c` |
| 133.6 | 100 | 100 | 0.16666666666666666 | 0 | `c0188673e8394786ae488df048185288` |
| 135.2 | 100 | 100 | 0.16666666666666666 | 0 | `c7da6402e5d24e7baeda82060551e443` |
| 137.2 | 100 | 100 | 0.16666666666666666 | 0 | `09cbbc9819264cfca255d83036179dfe` |
| 138.6 | 100 | 100 | 0.16666666666666666 | 0 | `654728103af54cbf8a64a8ed97784ec8` |
| 140.2 | 100 | 100 | 0.16666666666666666 | 0 | `8bfe34307b8f4ce38a98f65fa312eb68` |
| 141.8 | 100 | 100 | 0.16666666666666666 | 0 | `86d49f00c5ec4ab38aa2a66b1d59045f` |
| 143.8 | 100 | 100 | 0.16666666666666666 | 0 | `d724344ea31a4833bedaa408c0f68a02` |
| 145.6 | 100 | 100 | 0.16666666666666666 | 0 | `a9f7100aaee04b79b86456d6fe2f6dde` |
| 147.2 | 100 | 100 | 0.16666666666666666 | 0 | `f9d99992072447ee8eba9449c5416b2b` |
| 149.2 | 100 | 100 | 0.16666666666666666 | 0 | `49e375ab54484b5ab8ba0ce549962047` |
| 150.8 | 100 | 100 | 0.16666666666666666 | 0 | `9192b3948cb24027bae11538eb673406` |
| 152.6 | 100 | 100 | 0.16666666666666666 | 0 | `7ea6ced15c164ce9bf799a7fbcfa6f88` |
| 154.2 | 100 | 100 | 0.16666666666666666 | 0 | `df22e029e7c04631a41787f4436fedc1` |
| 156.2 | 100 | 100 | 0.16666666666666666 | 0 | `3d986a253bf64c0aa81152f6dcb91034` |
| 158.2 | 100 | 100 | 0.16666666666666666 | 0 | `1aea0f1f8c2e4c33b544a7ba014d800f` |
| 159.8 | 100 | 100 | 0.16666666666666666 | 0 | `af2c3f0b30f44f2d8e4571b9df682d47` |
| 161.2 | 100 | 100 | 0.16666666666666666 | 0 | `d9ee2a5f600443a3a96e542f9ea3b366` |
| 163.2 | 100 | 100 | 0.16666666666666666 | 0 | `288beb6f0c6e40a58525312a5ea15e97` |
| 165.0 | 100 | 100 | 0.16666666666666666 | 0 | `6b5d1782c0584bf6b21aeeaee7adc5f7` |
| 166.8 | 100 | 100 | 0.16666666666666666 | 0 | `17a0c7217e284437a0e6c5af81558008` |
| 168.4 | 100 | 100 | 0.16666666666666666 | 0 | `0fc7a8b5580e4a1ebbaf794013eaf634` |
| 170.4 | 100 | 100 | 0.16666666666666666 | 0 | `18e832a5cb184dbd9fdd81adfd60bba3` |
| 172.4 | 100 | 100 | 0.16666666666666666 | 0 | `4c9d6b3c829d442bad1fb446e5390589` |
| 174.0 | 100 | 100 | 0.16666666666666666 | 0 | `1b5d13f5391342c1b3ca34b2aba89f46` |
| 175.8 | 100 | 100 | 0.16666666666666666 | 0 | `829fffa304254196984b41da5e30b498` |
| 177.8 | 100 | 100 | 0.16666666666666666 | 0 | `682648363de2480fa4576138d84bb515` |
| 179.8 | 100 | 100 | 0.16666666666666666 | 0 | `d8a3031a737c4f3e8d6395dafd53e456` |
| 181.6 | 100 | 100 | 0.16666666666666666 | 0 | `55f3fdc327b049c3984ac74f0987504d` |
| 183.6 | 100 | 100 | 0.16666666666666666 | 0 | `97c1d313c17d4380af969ccfd07088aa` |
| 185.4 | 100 | 100 | 0.16666666666666666 | 0 | `3d2633445b4a42d5aeea0b5b187e5355` |
| 187.2 | 100 | 100 | 0.16666666666666666 | 0 | `40b2b4f4778b4f49af6887c828748834` |
| 189.0 | 100 | 100 | 0.16666666666666666 | 0 | `4e0c5b201d244eb28f6865a8553550e4` |
| 190.6 | 100 | 100 | 0.16666666666666666 | 0 | `f47c54f12f494b398db33c64f8facc40` |
| 192.2 | 100 | 100 | 0.16666666666666666 | 0 | `08468fa0093c4f5abc4b5da1e038a04b` |
| 194.0 | 100 | 100 | 0.16666666666666666 | 0 | `b23f9cd0bd774db688f30bcce33c90dc` |
| 196.0 | 100 | 100 | 0.16666666666666666 | 0 | `8ff867c5acaf4fbfae0182229fdb339c` |
| 197.8 | 100 | 100 | 0.16666666666666666 | 0 | `7191471074d34c38bcc00f206130eb50` |
| 199.8 | 100 | 100 | 0.16666666666666666 | 0 | `95c66bb5d7dd40a6adcdbb94baadb9a9` |
| 201.8 | 100 | 100 | 0.16666666666666666 | 0 | `3d97387b125644b782d60a97649124a9` |
| 203.4 | 100 | 100 | 0.16666666666666666 | 0 | `6e30e5e533784a93b70385fdd9589d9e` |
| 205.4 | 100 | 100 | 0.16666666666666666 | 0 | `be74795c829d43beabeaba7041d20b44` |
| 207.2 | 100 | 100 | 0.16666666666666666 | 0 | `4f66c10080a64bfe9771d2f8898c98e9` |
| 208.8 | 100 | 100 | 0.16666666666666666 | 0 | `24f5a63a654c4ef18d07a38e4b0e835f` |
| 210.2 | 100 | 100 | 0.16666666666666666 | 0 | `646e19f25aaa4b58b80dd1db3811c859` |
| 211.8 | 100 | 100 | 0.16666666666666666 | 0 | `16632df4d068482086ee72cb83d14f71` |
| 213.8 | 100 | 100 | 0.16666666666666666 | 0 | `83d957f4c230402096f7718e62650b50` |
| 215.6 | 100 | 100 | 0.16666666666666666 | 0 | `074dcaf6db7e4b9bb8803868e4802cc4` |
| 217.2 | 100 | 100 | 0.16666666666666666 | 0 | `9e4015bc985441458b9a93bd45763fc5` |
| 219.2 | 100 | 100 | 0.16666666666666666 | 0 | `b0ea6f7be3e04ef8a15aeab0307628c9` |
| 220.8 | 100 | 100 | 0.16666666666666666 | 0 | `bab1be19f5684d6d81995a357e0ce86e` |
| 222.2 | 100 | 100 | 0.16666666666666666 | 0 | `b3646d2973cf4edf9cf59e22a37f561d` |
| 223.8 | 100 | 100 | 0.16666666666666666 | 0 | `2e0044f15b1546d783c4b46902a26e47` |
| 225.2 | 100 | 100 | 0.16666666666666666 | 0 | `d8436c0b2e5043b6a0887bb250fca8b4` |
| 227.0 | 100 | 100 | 0.16666666666666666 | 0 | `5daea8d840b94ef2accf07dd77fbb25b` |
| 228.6 | 100 | 100 | 0.16666666666666666 | 0 | `a6e75bccac8641c3aaf349c6015dfd07` |
| 230.4 | 100 | 100 | 0.16666666666666666 | 0 | `f560efe16f944e0cbf73de90f488facf` |
| 232.0 | 100 | 100 | 0.16666666666666666 | 0 | `2926df1bed784d649a90361a05393a5e` |
| 234.0 | 100 | 100 | 0.16666666666666666 | 0 | `e7fb627666e94f699dbac8ca2904fd87` |
| 235.8 | 100 | 100 | 0.16666666666666666 | 0 | `ede3b31674a743d2a3c7ed74f638986f` |
| 237.8 | 100 | 100 | 0.16666666666666666 | 0 | `1b317f404e434f899508856ed388575e` |
| 239.6 | 100 | 100 | 0.16666666666666666 | 0 | `170dd6b120ce4dcab81a6774aca6909b` |
| 241.2 | 100 | 100 | 0.16666666666666666 | 0 | `bc43d7770c7c4c218b494b98bcb79bb0` |
| 243.0 | 100 | 100 | 0.16666666666666666 | 0 | `4183d4904787463e9ce12f12dcc3501e` |
| 244.6 | 100 | 100 | 0.16666666666666666 | 0 | `7f4ef476dcaf4fb3be0b0ca43ade3cd2` |
| 246.0 | 100 | 100 | 0.16666666666666666 | 0 | `7e3cc581dc9c4039bd77cdee0d18d4ad` |
| 247.8 | 100 | 100 | 0.16666666666666666 | 0 | `a88c4bc7b4184e87abed960a4060ad93` |
| 249.8 | 100 | 100 | 0.16666666666666666 | 0 | `4ea898e726af4f7682da33666aa2e06c` |
| 251.8 | 100 | 100 | 0.16666666666666666 | 0 | `3d4e7de22fe5475b982d2bccb7f39729` |
| 253.4 | 100 | 100 | 0.16666666666666666 | 0 | `954dab0696e94572bd25f876ce0f2beb` |
| 255.2 | 100 | 100 | 0.16666666666666666 | 0 | `961e8ea08c92422abf475f869589270e` |
| 257.0 | 100 | 100 | 0.16666666666666666 | 0 | `3f6e8e1d79934990b3ca5a76d745502e` |
| 258.8 | 100 | 100 | 0.16666666666666666 | 0 | `cc62d7d2acc24d52b34cbbe5b0b20dff` |
| 260.4 | 100 | 100 | 0.16666666666666666 | 0 | `e9a420797d6942b8868776885b1a4257` |
| 262.2 | 100 | 100 | 0.16666666666666666 | 0 | `dc4ac656954d4a6c8d9cf44be28f4774` |
| 264.2 | 100 | 100 | 0.16666666666666666 | 0 | `c7439f65eae14d7fbcd3b390fa4aaed6` |
| 265.8 | 100 | 100 | 0.16666666666666666 | 0 | `07176d8f52cd4002bfce806626f901f7` |
| 267.4 | 100 | 100 | 0.16666666666666666 | 0 | `6996fa4efcb2476bab349637b51fce7e` |
| 269.2 | 100 | 100 | 0.16666666666666666 | 0 | `7f78005fe2a24fa2afcf7205c07e6f6d` |
| 271.2 | 100 | 100 | 0.16666666666666666 | 0 | `a2b7974e784a415f8f6bd6c111f92932` |
| 273.0 | 100 | 100 | 0.16666666666666666 | 0 | `dd4be9883091401aa83f984bf621c3e0` |
| 274.8 | 100 | 100 | 0.16666666666666666 | 0 | `941e1df66298491e82e0488cd04d96f5` |
| 276.6 | 100 | 100 | 0.16666666666666666 | 0 | `5e9ab2e3e58e4cf497ad905500a62508` |
| 278.6 | 100 | 100 | 0.16666666666666666 | 0 | `50c3bda4f92147c6ba6d96883bcc36df` |
| 280.2 | 100 | 100 | 0.16666666666666666 | 0 | `5e682b670c924f3d8a80a76f1674741d` |
| 282.2 | 100 | 100 | 0.16666666666666666 | 0 | `399e4864eff64348a8f5d335a0d99253` |
| 284.2 | 100 | 100 | 0.16666666666666666 | 0 | `17bbf3761d0d43589ed0e1574bf05d36` |
| 286.0 | 100 | 100 | 0.16666666666666666 | 0 | `66b2edeaf90342b08223b26b18db5020` |
| 287.4 | 100 | 100 | 0.16666666666666666 | 0 | `f3db4b1f797c4c37b78f92c9fb08af58` |
| 289.4 | 100 | 100 | 0.16666666666666666 | 0 | `997064a825714d758bd782b16e281d5c` |
| 291.4 | 100 | 100 | 0.16666666666666666 | 0 | `9bdee8b3d7a84e7fbf9a535d3143d048` |
| 293.0 | 100 | 100 | 0.16666666666666666 | 0 | `4c14a33066e649a28b4b014b184fa5d7` |
| 295.0 | 100 | 100 | 0.16666666666666666 | 0 | `fd0bf9ba55a44c6596af95bb243df511` |
| 297.0 | 100 | 100 | 0.16666666666666666 | 0 | `6e6932c4114e4b78b5fdc0bbede7ee13` |
| 298.8 | 100 | 100 | 0.16666666666666666 | 0 | `8c9af70015fb40f0b1ee0f60875baddd` |
| 300.0 | 100 | 100 | 0.16666666666666666 | 0 | `c41994faff614790aa5a2b982f013a51` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=231
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1317 | 0.045592465419651076 / 0.12751435200334527 | 0 / 840 | 840 / 0 | 840 / 0 | 274 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 840 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/840 | 0.0% | no attributable action-effect or objective-progress evidence (840) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 135 | 0 / 0 | 364 | 14 | 9.0 | 0 |
| 30.0–60.0 | 131 | 0 / 0 | 1121 | 42 | -1.0 | 0 |
| 60.0–90.0 | 130 | 0 / 0 | 1027 | 39 | 20.0 | 0 |
| 90.0–120.0 | 129 | 0 / 0 | 1241 | 29 | -19.0 | 0 |
| 120.0–150.0 | 130 | 0 / 0 | 1714 | 37 | 13.0 | 0 |
| 150.0–180.0 | 134 | 0 / 0 | 2224 | 23 | -2.0 | 0 |
| 180.0–210.0 | 128 | 0 / 0 | 1392 | 36 | -4.0 | 0 |
| 210.0–240.0 | 135 | 0 / 0 | 1052 | 33 | -1.0 | 0 |
| 240.0–270.0 | 131 | 0 / 0 | 733 | 27 | -1.0 | 0 |
| 270.0–300.0 | 134 | 0 / 0 | 741 | 43 | -6.0 | 0 |
| 300.0–300.3788849039993 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5876ace4106c46aca830882c8f71bc0a` |
| 1.4 | 3 | 3 | 0.0038412291933418692 | 3 | `27f3c930b4cd47239b28befc902cd95c` |
| 2.4 | 9 | 9 | 0.011523687580025609 | 6 | `96d16e9598ab495e9b3ed16429c88ee7` |
| 3.4 | 15 | 15 | 0.019206145966709345 | 6 | `95655fd121e542d2b9a0f1f94247e002` |
| 4.4 | 16 | 16 | 0.020486555697823303 | 1 | `99edb51d571c41f5908cf7455e1fda10` |
| 5.4 | 2 | 16 | 0.020486555697823303 | -14 | `4bddc0c563794bd2b016c65231a22fc6` |
| 6.4 | 7 | 16 | 0.020486555697823303 | 5 | `40375a5878fe4ee5adbe56d52355c4d4` |
| 7.4 | 7 | 16 | 0.020486555697823303 | 0 | `05057e09e1ab49ca852753c0290ca891` |
| 8.4 | 7 | 16 | 0.020486555697823303 | 0 | `f73a5767c70143b5a86f7f7103daddef` |
| 9.4 | 2 | 16 | 0.020486555697823303 | -5 | `a5032cb94f914bb98e44f3c1f22cbaa0` |
| 10.4 | 8 | 16 | 0.020486555697823303 | 6 | `2cc66a60eb4849778c0d95562a9bb218` |
| 11.6 | 15 | 16 | 0.020486555697823303 | 7 | `96073b1def1c443d9ef66fe67d76f7a0` |
| 12.6 | 21 | 21 | 0.026888604353393086 | 6 | `c04e319793414cb38b2641c438df983d` |
| 13.6 | 27 | 27 | 0.034571062740076826 | 6 | `b4cd8ed914e9485981ae2b8d750da7fe` |
| 14.6 | 28 | 28 | 0.03585147247119078 | 1 | `71b4c69b9cff4d6384af4688d685cc50` |
| 15.6 | 32 | 32 | 0.040973111395646605 | 4 | `ad2493ecb1d14edfa08ef071eec028be` |
| 16.6 | 36 | 36 | 0.046094750320102434 | 4 | `831122ae984644fda79ef67a14b50525` |
| 17.6 | 2 | 36 | 0.046094750320102434 | -34 | `fea9f0bd114f47a686c305656db44dd3` |
| 18.6 | 8 | 36 | 0.046094750320102434 | 6 | `47592db9b7404623a0af8d755d96740a` |
| 19.6 | 14 | 36 | 0.046094750320102434 | 6 | `15aeccb12f444e5095c8a5c16b02f46b` |
| 20.8 | 22 | 36 | 0.046094750320102434 | 8 | `e2b70856b7a9496792a20c47e3b58238` |
| 22.4 | 31 | 36 | 0.046094750320102434 | 9 | `dab649a7fe904e95959a8993df67e8c6` |
| 23.4 | 31 | 36 | 0.046094750320102434 | 0 | `44dc3bc5cb0740479dd818472dc562e5` |
| 24.4 | 3 | 36 | 0.046094750320102434 | -28 | `dbfb1fa4f5b542cd81aad226b89f1db4` |
| 25.4 | 9 | 36 | 0.046094750320102434 | 6 | `cc59d6a17b2f47ff97ccc7065760b3d4` |
| 26.4 | 15 | 36 | 0.046094750320102434 | 6 | `1e63c77010cf47c3bf1ea34155bf4fff` |
| 27.4 | 17 | 36 | 0.046094750320102434 | 2 | `a420a965b39d4ac7b0d963cce200731b` |
| 28.4 | 2 | 36 | 0.046094750320102434 | -15 | `ae5be13ec09349eeaaa5e57661bb13a6` |
| 29.4 | 9 | 36 | 0.046094750320102434 | 7 | `29f6c351971b4af490064e372f9e982c` |
| 30.6 | 15 | 36 | 0.046094750320102434 | 6 | `ea5176e7058f42fe82fb73ebae4a70bd` |
| 31.8 | 22 | 36 | 0.046094750320102434 | 7 | `a14481a53c7040cc844755ea33db1c3a` |
| 32.8 | 26 | 36 | 0.046094750320102434 | 4 | `14b1c1f33c3f42b09ab46f17f0360617` |
| 33.8 | 26 | 36 | 0.046094750320102434 | 0 | `5361bb3544754d2a8abfa674a88c2045` |
| 34.8 | 5 | 36 | 0.046094750320102434 | -21 | `0aeeccaaa2474efa9ff505eb614541c3` |
| 35.8 | 11 | 36 | 0.046094750320102434 | 6 | `e3ab025e62c84ddfa6d53562fbc4b487` |
| 36.8 | 17 | 36 | 0.046094750320102434 | 6 | `f89e9c69816e4ca58b53b4ef653bb347` |
| 38.6 | 29 | 36 | 0.046094750320102434 | 12 | `ff66f56e4ea74bad9d730aae019c06b2` |
| 40.0 | 37 | 37 | 0.04737516005121639 | 8 | `a7f9cbc5a2e7416da864ce698548d5e3` |
| 41.0 | 43 | 43 | 0.05505761843790013 | 6 | `308aa95c30f0461cb55b25d25ca6df55` |
| 42.0 | 49 | 49 | 0.06274007682458387 | 6 | `d96cd347077d40509aaac4519fcdcf32` |
| 43.0 | 55 | 55 | 0.07042253521126761 | 6 | `c6b6a227ffd84f9db9b7ea4c1343d544` |
| 44.0 | 57 | 57 | 0.07298335467349552 | 2 | `64a44c4c9fea4ab9afca484c3f478447` |
| 45.0 | 57 | 57 | 0.07298335467349552 | 0 | `a198877bfc2140e6b1e2272a05fdb161` |
| 46.0 | 4 | 57 | 0.07298335467349552 | -53 | `03f7dc8e5db745b5bcd04139cd34fdc6` |
| 47.0 | 10 | 57 | 0.07298335467349552 | 6 | `e3be9c597ae84c659be2c7a6a3e23fd8` |
| 48.2 | 17 | 57 | 0.07298335467349552 | 7 | `9241ec3349334d27b14cb1cad6c9343b` |
| 49.4 | 25 | 57 | 0.07298335467349552 | 8 | `e320276c34084aa88db24bd75298807e` |
| 50.4 | 31 | 57 | 0.07298335467349552 | 6 | `97fdf8fd0d13446383537013d989a3d8` |
| 51.4 | 38 | 57 | 0.07298335467349552 | 7 | `e85d50df33764918b147c18236fc2a2a` |
| 52.6 | 43 | 57 | 0.07298335467349552 | 5 | `c8409fa07a99487a94c10af1494c4e30` |
| 53.6 | 43 | 57 | 0.07298335467349552 | 0 | `e642f2c3d07746d1b9d6c67c0347f302` |
| 54.6 | 2 | 57 | 0.07298335467349552 | -41 | `9bcced3780a64083a905fc43e0fde9a6` |
| 55.6 | 8 | 57 | 0.07298335467349552 | 6 | `6f21a9017aca44609553eaf10650693c` |
| 56.6 | 9 | 57 | 0.07298335467349552 | 1 | `42b7d07d95b14370919c01046e6a5f99` |
| 57.8 | 10 | 57 | 0.07298335467349552 | 1 | `4129bfdc955f416991067297f1bfb8f5` |
| 58.8 | 2 | 57 | 0.07298335467349552 | -8 | `60bf042e90cb45dbab0fdb025bba7da3` |
| 59.8 | 8 | 57 | 0.07298335467349552 | 6 | `6ee77b61e4b64ca89db12b33997d8642` |
| 60.8 | 14 | 57 | 0.07298335467349552 | 6 | `7ac1d2d95393422cac9cd1abb4bb7817` |
| 62.0 | 21 | 57 | 0.07298335467349552 | 7 | `3f5847a7cef9498da5a9b8cfa9cca252` |
| 63.0 | 24 | 57 | 0.07298335467349552 | 3 | `0e9b5ef4af5b40d1a1beffc28f926121` |
| 64.0 | 24 | 57 | 0.07298335467349552 | 0 | `b2077ac942654de5a2ddf873aabfe3aa` |
| 65.0 | 4 | 57 | 0.07298335467349552 | -20 | `f798b5275e0f42b4bc51fa7629d7d646` |
| 66.0 | 10 | 57 | 0.07298335467349552 | 6 | `78db34ed442148d7925847ccdb00c6a4` |
| 67.0 | 16 | 57 | 0.07298335467349552 | 6 | `4d5b9a91c794460aa5ccb7ac72724d21` |
| 68.2 | 23 | 57 | 0.07298335467349552 | 7 | `1a33def1611c4008a1acbad64f2a65fd` |
| 69.4 | 31 | 57 | 0.07298335467349552 | 8 | `30229d003db74d818ad7e00121b3413d` |
| 70.8 | 32 | 57 | 0.07298335467349552 | 1 | `6262ba9f43c4408fa81124a84c50a1bb` |
| 71.8 | 3 | 57 | 0.07298335467349552 | -29 | `9ce7cf20eccd41619f02ec14da129a87` |
| 72.8 | 9 | 57 | 0.07298335467349552 | 6 | `ae5bf9226d36466a978d0712cc7d562f` |
| 73.8 | 15 | 57 | 0.07298335467349552 | 6 | `e6f702b8c1ec4d36bc28edfdba0730ec` |
| 74.8 | 21 | 57 | 0.07298335467349552 | 6 | `a7f7ed836eb74750acb792d86bf4ea06` |
| 75.8 | 27 | 57 | 0.07298335467349552 | 6 | `9fec700a6fcc44ccbccaccd8585aa256` |
| 76.8 | 33 | 57 | 0.07298335467349552 | 6 | `afda5ef6c6414f99a4b30b30db286bdd` |
| 77.8 | 39 | 57 | 0.07298335467349552 | 6 | `888932cdecae47b5b596d2dc9bf40751` |
| 79.4 | 47 | 57 | 0.07298335467349552 | 8 | `4b5453b112c04a04aa58a18048ceb54c` |
| 80.4 | 1 | 57 | 0.07298335467349552 | -46 | `05694d2733054c43a38f1b84baa882aa` |
| 81.4 | 7 | 57 | 0.07298335467349552 | 6 | `ca60f74bffb7477cb101fe6b19a885a4` |
| 82.8 | 15 | 57 | 0.07298335467349552 | 8 | `bfe07cc06c204d33ac53bbdc07878d4c` |
| 83.8 | 15 | 57 | 0.07298335467349552 | 0 | `6e1fc09d4bc444c7b8f5870dfc903190` |
| 84.8 | 1 | 57 | 0.07298335467349552 | -14 | `fb9c4de0919b41518e0d1936f24e9e78` |
| 85.8 | 7 | 57 | 0.07298335467349552 | 6 | `1ae0ac11829741339dea085185295512` |
| 86.8 | 13 | 57 | 0.07298335467349552 | 6 | `66a15ddd969843d8896bf15c18ebb6cd` |
| 88.0 | 20 | 57 | 0.07298335467349552 | 7 | `c1955aa1cbc84eeb97b3a87ff32fdf0e` |
| 89.2 | 28 | 57 | 0.07298335467349552 | 8 | `e3571cd153f44570a79451359b51a5b1` |
| 90.6 | 35 | 57 | 0.07298335467349552 | 7 | `828a40bf12f5456a8959befb28c56848` |
| 91.8 | 44 | 57 | 0.07298335467349552 | 9 | `c544664b200e4c19a6c790bc83c2f5b0` |
| 93.2 | 47 | 57 | 0.07298335467349552 | 3 | `07762c2e43a94b61aa0ca1b08c524655` |
| 94.2 | 1 | 57 | 0.07298335467349552 | -46 | `37b93a36186c4129983b1d2110ed89ba` |
| 95.2 | 7 | 57 | 0.07298335467349552 | 6 | `3d7d2f783f3d42268dc021e3aed556a4` |
| 96.2 | 13 | 57 | 0.07298335467349552 | 6 | `b4908701d2644714acb3d389195e5ef7` |
| 97.2 | 17 | 57 | 0.07298335467349552 | 4 | `7d3099b064d64bb3b211df1647a2f95c` |
| 98.2 | 17 | 57 | 0.07298335467349552 | 0 | `03adb498aadd4cac96743b79547b3764` |
| 99.2 | 5 | 57 | 0.07298335467349552 | -12 | `2c62872c29c045719ba24450e8597ae3` |
| 100.4 | 13 | 57 | 0.07298335467349552 | 8 | `16d4e898236646cbb5c06b348d9d4e69` |
| 101.6 | 20 | 57 | 0.07298335467349552 | 7 | `ddcfc4e74e074113bc05b95a214a6601` |
| 102.8 | 27 | 57 | 0.07298335467349552 | 7 | `af9f24b7c2d2476ab48c0db2136cd1f0` |
| 103.8 | 33 | 57 | 0.07298335467349552 | 6 | `a83d6cf96c634e49ab0f38216c3556eb` |
| 104.8 | 39 | 57 | 0.07298335467349552 | 6 | `daea2b5d2ad8467bb8a68e907a908fa1` |
| 105.8 | 44 | 57 | 0.07298335467349552 | 5 | `49eaa41b45e045ea88dabc4df5ec9c31` |
| 106.8 | 44 | 57 | 0.07298335467349552 | 0 | `bcef197e596b487b8e1328c0a0aab61a` |
| 107.8 | 3 | 57 | 0.07298335467349552 | -41 | `28dcb276e3f4402c898d10dfe086b11d` |
| 108.8 | 10 | 57 | 0.07298335467349552 | 7 | `db864fb0d1e043faa2a5f8fd123a43a3` |
| 110.0 | 16 | 57 | 0.07298335467349552 | 6 | `ff6ca17ad584417ab452b807e626d3c7` |
| 111.0 | 22 | 57 | 0.07298335467349552 | 6 | `037693cc97ad4196bfb38301f40cc300` |
| 112.2 | 29 | 57 | 0.07298335467349552 | 7 | `c8e32f1d01a04a79814269307e45fa2c` |
| 113.4 | 37 | 57 | 0.07298335467349552 | 8 | `cfd8e0d50bb143f0a0f18268b58373b7` |
| 114.4 | 43 | 57 | 0.07298335467349552 | 6 | `ff7e887262124712afbec8de804de0df` |
| 115.4 | 47 | 57 | 0.07298335467349552 | 4 | `89dc62619ac04b798445781f8a978317` |
| 116.4 | 1 | 57 | 0.07298335467349552 | -46 | `15187c1b15f84be4a7c20c10e463e708` |
| 117.4 | 7 | 57 | 0.07298335467349552 | 6 | `b0e4e2d54a874f208ec609f96429fed8` |
| 118.4 | 9 | 57 | 0.07298335467349552 | 2 | `0f4b338cf2b34c79b1d7791ee854e08e` |
| 119.4 | 9 | 57 | 0.07298335467349552 | 0 | `36ea83dee0804744845fe08994bf8376` |
| 120.4 | 9 | 57 | 0.07298335467349552 | 0 | `227de9f8257b487b87eb4ee1f8bc8aaf` |
| 121.4 | 5 | 57 | 0.07298335467349552 | -4 | `d36e8b590b6e473f9cc3015b6eca97ae` |
| 122.6 | 13 | 57 | 0.07298335467349552 | 8 | `365c1a4c37534342b83fccae240495df` |
| 123.8 | 20 | 57 | 0.07298335467349552 | 7 | `28327b6353004dae8ed4a44ba48a7d33` |
| 124.8 | 21 | 57 | 0.07298335467349552 | 1 | `885af52773804816afd07461148b234e` |
| 125.8 | 21 | 57 | 0.07298335467349552 | 0 | `dfdd330c7fd84c28b6679915cb29f54b` |
| 126.8 | 5 | 57 | 0.07298335467349552 | -16 | `8cde83a514624314a756bc12bd52d0ee` |
| 127.8 | 11 | 57 | 0.07298335467349552 | 6 | `fe435c058997490e9d4df0bd27aea080` |
| 128.8 | 17 | 57 | 0.07298335467349552 | 6 | `51f72295b7294cf3b3b0e4311af6a917` |
| 129.8 | 23 | 57 | 0.07298335467349552 | 6 | `a0dc1f21705744a39398716d2dc02fb1` |
| 130.8 | 31 | 57 | 0.07298335467349552 | 8 | `f7bff7f2f93f4093b6aba18cd544bddc` |
| 132.0 | 37 | 57 | 0.07298335467349552 | 6 | `5336afffebad4231ba832c6b044b696f` |
| 133.4 | 46 | 57 | 0.07298335467349552 | 9 | `c1a22c57c3804c72a948a6a57f624ade` |
| 134.6 | 52 | 57 | 0.07298335467349552 | 6 | `b6639ec87c964cb0b230b9b9a5214ef6` |
| 135.6 | 57 | 57 | 0.07298335467349552 | 5 | `89dcddeb835d4b2b9c496d9ae752c6a0` |
| 136.6 | 57 | 57 | 0.07298335467349552 | 0 | `c7bd7af29d46443ba844127ef376ad8e` |
| 137.6 | 4 | 57 | 0.07298335467349552 | -53 | `efee834185e34b38a74f38515d8464e5` |
| 138.6 | 10 | 57 | 0.07298335467349552 | 6 | `5bb1905aa1564bf2ad784b1649778b61` |
| 139.8 | 17 | 57 | 0.07298335467349552 | 7 | `f12ddfa40a924d5fa25a129818443767` |
| 141.0 | 25 | 57 | 0.07298335467349552 | 8 | `b6dbe59eb991496aa889c1a282ddf3d6` |
| 142.0 | 31 | 57 | 0.07298335467349552 | 6 | `fbc9f57d14154adfa5897d5ec397d70f` |
| 143.2 | 38 | 57 | 0.07298335467349552 | 7 | `9f9cdb06abdb4a0b9b0e14f93b86f5ee` |
| 144.2 | 44 | 57 | 0.07298335467349552 | 6 | `c930132f6e734886a1b720d1284a560c` |
| 145.2 | 46 | 57 | 0.07298335467349552 | 2 | `dcaf5c2a0a8740e8aadfa003ddf1a9cd` |
| 146.2 | 2 | 57 | 0.07298335467349552 | -44 | `21b43adea04c4359b60fd91685b938c6` |
| 147.2 | 8 | 57 | 0.07298335467349552 | 6 | `c7f5ef0c557f44eeb54f0db42f48382c` |
| 148.2 | 14 | 57 | 0.07298335467349552 | 6 | `e421ae04a7694864b5077442e555eb74` |
| 149.4 | 22 | 57 | 0.07298335467349552 | 8 | `67915e2e183143ccbab3aa8f96ea38af` |
| 150.6 | 28 | 57 | 0.07298335467349552 | 6 | `9a1a5901819a405a92edd91be0ca7cd5` |
| 151.6 | 34 | 57 | 0.07298335467349552 | 6 | `9f7597985f1d438fbab523a6d5c70165` |
| 152.8 | 41 | 57 | 0.07298335467349552 | 7 | `721d5354abc445218dd5d4271be76488` |
| 153.8 | 47 | 57 | 0.07298335467349552 | 6 | `0f4a64a22d3540a7b1bdc89a30e79968` |
| 154.8 | 53 | 57 | 0.07298335467349552 | 6 | `44668ca09dfb4a098708b0017ec175b3` |
| 155.8 | 57 | 57 | 0.07298335467349552 | 4 | `0f13490ed9724c80987c1d178c420a48` |
| 156.8 | 57 | 57 | 0.07298335467349552 | 0 | `ea1e7ad4a93a4eb3938b745adb2ce980` |
| 157.8 | 2 | 57 | 0.07298335467349552 | -55 | `5459ef3fa6c24255a095c57d8d168540` |
| 158.8 | 8 | 57 | 0.07298335467349552 | 6 | `e67f3cf799fe4d3288266e989b5a213a` |
| 159.8 | 14 | 57 | 0.07298335467349552 | 6 | `2ddf743269da4bcdb55ad9b749274ee3` |
| 160.8 | 21 | 57 | 0.07298335467349552 | 7 | `364c97d4248643bc834d2d9d6d8922f3` |
| 162.0 | 27 | 57 | 0.07298335467349552 | 6 | `4795fe70665346b7aaa3e9304c388bc0` |
| 163.0 | 33 | 57 | 0.07298335467349552 | 6 | `c5a9ef5d6d534d6b9145dfee5998b8bc` |
| 164.0 | 39 | 57 | 0.07298335467349552 | 6 | `c7e6c33891224a73ac57e63057a9a5fb` |
| 165.0 | 40 | 57 | 0.07298335467349552 | 1 | `989df8625a7b4aeb84152876aaade56d` |
| 166.0 | 40 | 57 | 0.07298335467349552 | 0 | `6e3115517a2a4f838aff19dcdf37fd83` |
| 167.0 | 2 | 57 | 0.07298335467349552 | -38 | `fcedfc50bfcb4b17acee84f69e5dedec` |
| 168.0 | 8 | 57 | 0.07298335467349552 | 6 | `68f45b2b62e440e39474d55121f916dc` |
| 169.0 | 14 | 57 | 0.07298335467349552 | 6 | `3e9c7468a9e144019489ac7feb90c4c1` |
| 170.2 | 21 | 57 | 0.07298335467349552 | 7 | `0891680e81f744e7a109fff1aeeef4c4` |
| 171.2 | 27 | 57 | 0.07298335467349552 | 6 | `08b525ab44bb40319ba04707039b9f77` |
| 172.6 | 37 | 57 | 0.07298335467349552 | 10 | `a41e076776e245daaa729ca4cc4ac1bd` |
| 174.0 | 44 | 57 | 0.07298335467349552 | 7 | `95611b3c64d045d4acfc6109c1f5f7cc` |
| 175.0 | 45 | 57 | 0.07298335467349552 | 1 | `488febe2d4be406dbfc094e9f336585b` |
| 176.0 | 2 | 57 | 0.07298335467349552 | -43 | `99f3a93417f44f758f5206ca8fa4644e` |
| 177.0 | 8 | 57 | 0.07298335467349552 | 6 | `d55bcfe486c5451a82d2d24fe29b0a23` |
| 178.0 | 14 | 57 | 0.07298335467349552 | 6 | `21075828257b47babdf6bd592db69dfc` |
| 179.0 | 20 | 57 | 0.07298335467349552 | 6 | `db40a97cc277455b9ed16bc6a663fc47` |
| 180.2 | 27 | 57 | 0.07298335467349552 | 7 | `4ffd84e5b08d459c97052b8c909a42a5` |
| 181.2 | 33 | 57 | 0.07298335467349552 | 6 | `187fb26268f24a9d8f73116dabce101b` |
| 182.4 | 40 | 57 | 0.07298335467349552 | 7 | `2a31b551d12143aa8f60999ba3a51413` |
| 183.6 | 47 | 57 | 0.07298335467349552 | 7 | `d11646eb8c8d41da8165089caea02417` |
| 184.6 | 47 | 57 | 0.07298335467349552 | 0 | `0a9faf9b6cc648e6a00f9e134410897e` |
| 185.6 | 4 | 57 | 0.07298335467349552 | -43 | `e2c5edbad7aa4130be6fdbcd1008b9d4` |
| 186.6 | 10 | 57 | 0.07298335467349552 | 6 | `e1e4c6953fe94852beb1dfadf5dbb559` |
| 187.6 | 15 | 57 | 0.07298335467349552 | 5 | `1909d1daaae84eac880c2e54c6640701` |
| 188.6 | 15 | 57 | 0.07298335467349552 | 0 | `159a73de69c34228bd9ee8873554b3ae` |
| 189.6 | 3 | 57 | 0.07298335467349552 | -12 | `d4f2f6691ddc448b8b099ef3d7422b9e` |
| 190.6 | 9 | 57 | 0.07298335467349552 | 6 | `2b36d4a73be04bad96f08f92fc8d3151` |
| 191.8 | 16 | 57 | 0.07298335467349552 | 7 | `b25811dcac7043659c21ccc04c229af2` |
| 193.0 | 25 | 57 | 0.07298335467349552 | 9 | `0d8b4f85e3b64b2388a0e6c2aca54f6f` |
| 194.6 | 33 | 57 | 0.07298335467349552 | 8 | `f21da5d289c34877bd40dca3e93a7bf6` |
| 195.6 | 39 | 57 | 0.07298335467349552 | 6 | `9f4da6e7997349d293043c5649cd6b23` |
| 196.6 | 45 | 57 | 0.07298335467349552 | 6 | `e1391d163dfc4218b58daf5579094f56` |
| 197.6 | 45 | 57 | 0.07298335467349552 | 0 | `b487048ae3724f1f9f929d07717c1a27` |
| 198.6 | 3 | 57 | 0.07298335467349552 | -42 | `3cab7f2b3a5d455182098979e1c0842c` |
| 199.6 | 9 | 57 | 0.07298335467349552 | 6 | `8d0967b88667494da61de324ccf494c2` |
| 200.6 | 15 | 57 | 0.07298335467349552 | 6 | `d332d6181e1a45718bb81a691ccbafc3` |
| 201.6 | 21 | 57 | 0.07298335467349552 | 6 | `29e198fa63e24179a3c4b361346398d0` |
| 202.6 | 28 | 57 | 0.07298335467349552 | 7 | `2bf6460a2e0b4bcc92774c3f0e5a124f` |
| 203.8 | 34 | 57 | 0.07298335467349552 | 6 | `0f018af1a09a447d870baadfaa7385fb` |
| 205.0 | 41 | 57 | 0.07298335467349552 | 7 | `558d79cde1384eeea835723af0f840fc` |
| 206.0 | 45 | 57 | 0.07298335467349552 | 4 | `e29430f61d354be6ba7d6d45ce09ab06` |
| 207.0 | 45 | 57 | 0.07298335467349552 | 0 | `487aa8b8ba124cccb1759cdb78642a44` |
| 208.0 | 4 | 57 | 0.07298335467349552 | -41 | `fb15f03ba1d4440682bcebc9015f5f2a` |
| 209.0 | 10 | 57 | 0.07298335467349552 | 6 | `8330d1ee38034671849683a21faa3d22` |
| 210.0 | 16 | 57 | 0.07298335467349552 | 6 | `32d0087bb54c409db186fe661be19671` |
| 211.0 | 22 | 57 | 0.07298335467349552 | 6 | `4fb33ef1f8a141b0a9a828039c43e15c` |
| 212.0 | 28 | 57 | 0.07298335467349552 | 6 | `f0971b3395354b2f8945f35136a4754a` |
| 213.0 | 35 | 57 | 0.07298335467349552 | 7 | `d9c34b7068674e829cf6bf0ff689d27c` |
| 214.8 | 45 | 57 | 0.07298335467349552 | 10 | `a6a1daaf246f4ab89224f58cf53d1b90` |
| 215.8 | 47 | 57 | 0.07298335467349552 | 2 | `c23f796396ea485a9e4b8b50791be32c` |
| 216.8 | 1 | 57 | 0.07298335467349552 | -46 | `ef1cc4ae92bc4071a9d3c240e846feb4` |
| 217.8 | 7 | 57 | 0.07298335467349552 | 6 | `c5876a873f914d9bb82ccc864684017e` |
| 218.8 | 9 | 57 | 0.07298335467349552 | 2 | `54ff6858219d44499ee627e4285ee904` |
| 219.8 | 9 | 57 | 0.07298335467349552 | 0 | `4c67c37beea84546b4347792b0fc3258` |
| 220.8 | 9 | 57 | 0.07298335467349552 | 0 | `36f6dca21d5f4da8ba745ab05a4a09e0` |
| 221.8 | 5 | 57 | 0.07298335467349552 | -4 | `9f976d454f0f42d39b1ad7f39c374631` |
| 222.8 | 11 | 57 | 0.07298335467349552 | 6 | `ecfe10ae368c428b82a3e5569ab27b07` |
| 224.0 | 19 | 57 | 0.07298335467349552 | 8 | `5e2b9bce8f56465c9f929505166242a1` |
| 225.4 | 27 | 57 | 0.07298335467349552 | 8 | `b59802ab5979453ba0ffb40165599b7f` |
| 226.4 | 30 | 57 | 0.07298335467349552 | 3 | `fd8ec8bf0e2b4ff18fc8c595f039eb91` |
| 227.4 | 30 | 57 | 0.07298335467349552 | 0 | `3bc3b02ea68a4cabaeda5105b93a5148` |
| 228.4 | 30 | 57 | 0.07298335467349552 | 0 | `a8d665ae94f64759b4af553bbf57caf8` |
| 229.4 | 5 | 57 | 0.07298335467349552 | -25 | `31b053915c24470082f857e9ad396ad0` |
| 230.4 | 11 | 57 | 0.07298335467349552 | 6 | `a96dedd5e72e494e92073bdab84ce9ae` |
| 231.4 | 17 | 57 | 0.07298335467349552 | 6 | `ac85fe55eb59496b9919b370431ddc5b` |
| 232.6 | 25 | 57 | 0.07298335467349552 | 8 | `860a940ee673465aa0d1d1c81f5c7b29` |
| 233.6 | 31 | 57 | 0.07298335467349552 | 6 | `d3e5879da8204efcb4bc61571e0c9d2d` |
| 234.6 | 37 | 57 | 0.07298335467349552 | 6 | `98a50a52092243c4bd6823d8f25ed7d2` |
| 235.6 | 43 | 57 | 0.07298335467349552 | 6 | `20a3a8e7efc0441092efaebb03faeae1` |
| 236.6 | 44 | 57 | 0.07298335467349552 | 1 | `2b330c5fb4484c3882d43085a24515c4` |
| 237.6 | 1 | 57 | 0.07298335467349552 | -43 | `a33fe77b424b46cc93b895a1ce2c45d0` |
| 238.6 | 7 | 57 | 0.07298335467349552 | 6 | `7b3304c17b8e4aba92e805ee4666d239` |
| 239.6 | 9 | 57 | 0.07298335467349552 | 2 | `2b2b9a41e5c0434ba4f23d06294fce93` |
| 240.6 | 10 | 57 | 0.07298335467349552 | 1 | `f55036eb383845589f42fbb5b3d5eea0` |
| 241.8 | 1 | 57 | 0.07298335467349552 | -9 | `e2ec5f9605bc40a7a6e21d335257d1c1` |
| 242.8 | 7 | 57 | 0.07298335467349552 | 6 | `84356bfd4b854147a110a1b388e7f40b` |
| 243.8 | 13 | 57 | 0.07298335467349552 | 6 | `3f0d2cc634f84fd1ac796341c97ecc80` |
| 244.8 | 19 | 57 | 0.07298335467349552 | 6 | `249a251d5d4040aaaebfb42e98ff8578` |
| 245.8 | 25 | 57 | 0.07298335467349552 | 6 | `1758c904410041c48cd45a1da3a77da5` |
| 246.8 | 31 | 57 | 0.07298335467349552 | 6 | `050df3954b20427a8d1b8b0ef0a54c69` |
| 247.8 | 32 | 57 | 0.07298335467349552 | 1 | `8370ee9f145d4a518df9916e640d7021` |
| 248.8 | 3 | 57 | 0.07298335467349552 | -29 | `95cd7d6baae945b2a1e7ccf045a28911` |
| 249.8 | 9 | 57 | 0.07298335467349552 | 6 | `7ad09006a43f4f9db88b64ba62de366c` |
| 251.0 | 16 | 57 | 0.07298335467349552 | 7 | `af1e05eea20247f1806084cca0818b26` |
| 252.0 | 22 | 57 | 0.07298335467349552 | 6 | `70893dc29e49438e9d958a0082d4b5c7` |
| 253.0 | 28 | 57 | 0.07298335467349552 | 6 | `f4c17c8e183342268b6f2b5d23cb5803` |
| 254.0 | 34 | 57 | 0.07298335467349552 | 6 | `923b4288b218482b95750a92d6029bbd` |
| 255.2 | 41 | 57 | 0.07298335467349552 | 7 | `af8a3e12250147c9a3f87d38271f32ef` |
| 256.2 | 45 | 57 | 0.07298335467349552 | 4 | `32b3d94fe8494299a2ac9cb0ef9125f4` |
| 257.2 | 45 | 57 | 0.07298335467349552 | 0 | `431119a388a4457db46a719d732aeb94` |
| 258.2 | 5 | 57 | 0.07298335467349552 | -40 | `3ec912ea9c2045eeae941c6a3a2417c0` |
| 259.2 | 9 | 57 | 0.07298335467349552 | 4 | `ff7b7259faf24c5abfbb20dc3932459b` |
| 260.2 | 9 | 57 | 0.07298335467349552 | 0 | `5ba51c85a37d4d05933da09452693bd7` |
| 261.2 | 9 | 57 | 0.07298335467349552 | 0 | `d987bdbf3c3144be8e0012002a55495d` |
| 262.2 | 4 | 57 | 0.07298335467349552 | -5 | `d13f06ded5ed4ac0a8eb5f5c0732409e` |
| 263.4 | 11 | 57 | 0.07298335467349552 | 7 | `57f2936805e747d792c6b0c65b79970a` |
| 264.4 | 17 | 57 | 0.07298335467349552 | 6 | `2abc5e811e504a389c6a93c8be5fbd94` |
| 265.4 | 23 | 57 | 0.07298335467349552 | 6 | `aeffc6c3835d4b118fc7584d88576786` |
| 266.4 | 27 | 57 | 0.07298335467349552 | 4 | `ede23143944c461194feaa311f6d7e96` |
| 267.4 | 27 | 57 | 0.07298335467349552 | 0 | `42a215e3613049a9ab2c0a6ae1215d3c` |
| 268.4 | 2 | 57 | 0.07298335467349552 | -25 | `387a238cc3ba47c4a4993d0d95180b7c` |
| 269.4 | 8 | 57 | 0.07298335467349552 | 6 | `339c02ab2f284beb9816f58ecaee4d3a` |
| 270.4 | 9 | 57 | 0.07298335467349552 | 1 | `9272f817767444a88a41165f03c7d996` |
| 271.4 | 9 | 57 | 0.07298335467349552 | 0 | `1eb6bfcd8c3e47ca885f60633685ef42` |
| 272.6 | 2 | 57 | 0.07298335467349552 | -7 | `84da97e63a4e4db3a6d8459d14722d60` |
| 273.6 | 8 | 57 | 0.07298335467349552 | 6 | `6b396fd1d11c40aa84fe752f9ab34760` |
| 274.6 | 14 | 57 | 0.07298335467349552 | 6 | `cded36a5d3d04e068a8915125b8e4259` |
| 275.6 | 20 | 57 | 0.07298335467349552 | 6 | `3588656c286544ee971f26b9634581fa` |
| 276.6 | 26 | 57 | 0.07298335467349552 | 6 | `93629185b9ce4f4489ac1f5871ae4352` |
| 277.6 | 32 | 57 | 0.07298335467349552 | 6 | `cf13f1c1d0c3434a9c5452b5baff71da` |
| 278.6 | 38 | 57 | 0.07298335467349552 | 6 | `4eb48c7911d84946b47ec10904b4688c` |
| 279.6 | 44 | 57 | 0.07298335467349552 | 6 | `5ce1b7de19f34440a775301cab66f04c` |
| 280.6 | 47 | 57 | 0.07298335467349552 | 3 | `0f476ec9b4594b58bba565543314ab39` |
| 281.8 | 3 | 57 | 0.07298335467349552 | -44 | `d184810b89234814b5de861f11339445` |
| 283.0 | 10 | 57 | 0.07298335467349552 | 7 | `b3e1d2d91dba4c2aa574f35a35341818` |
| 284.0 | 16 | 57 | 0.07298335467349552 | 6 | `94181a5b871744c080128ba06a8a0a64` |
| 285.2 | 24 | 57 | 0.07298335467349552 | 8 | `26e1b090ef41490c8071077460489f9e` |
| 286.4 | 30 | 57 | 0.07298335467349552 | 6 | `67461bd943d84775bf9c676ade204330` |
| 287.4 | 36 | 57 | 0.07298335467349552 | 6 | `2db1375de2ef418399d2ef596f1c3c32` |
| 288.4 | 42 | 57 | 0.07298335467349552 | 6 | `5c3016891757440a8040fa6db9c1623a` |
| 289.4 | 46 | 57 | 0.07298335467349552 | 4 | `d55dfdfdaddf4bd9ad63babdee6f90d7` |
| 290.4 | 1 | 57 | 0.07298335467349552 | -45 | `606d10a6f7854776aa6b44389e891775` |
| 291.4 | 7 | 57 | 0.07298335467349552 | 6 | `e551a63d51c24f079960172e1f06a207` |
| 292.6 | 14 | 57 | 0.07298335467349552 | 7 | `f2138db5b918470da5023d254742aeae` |
| 293.6 | 20 | 57 | 0.07298335467349552 | 6 | `1900ce3884234f109a99b45b298d11d1` |
| 294.6 | 26 | 57 | 0.07298335467349552 | 6 | `a8313ab2c9e04673a0a4a081f805ad20` |
| 295.6 | 32 | 57 | 0.07298335467349552 | 6 | `2dfbfd1b25b34a44b555cc0a307198b8` |
| 296.8 | 39 | 57 | 0.07298335467349552 | 7 | `557f1c80a3ae48de8ac2d176bf6f4df0` |
| 297.8 | 39 | 57 | 0.07298335467349552 | 0 | `0df1a46ab22440a88560cb2f47a6bb4c` |
| 298.8 | 39 | 57 | 0.07298335467349552 | 0 | `5e4658443d7149788d35510b947d4102` |
| 299.8 | 2 | 57 | 0.07298335467349552 | -37 | `2b29ea63d7e54c489c1f60f4344ed06e` |
| 300.0 | 2 | 57 | 0.07298335467349552 | 0 | `94d585167a614d878f966082ff4a2fa2` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=840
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 397 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 47 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 477 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 672 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=397.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=47.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=477.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=672.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: 31212b67258b472b9fef08372e47fb6e
- **1.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:20; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35c8afccd15c4c0db20fb72d412a2d42
- **1.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3cc4d6e608ec43719fd04b6a8ad6da41
- **1.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:28; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 570}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0dafe0b7976492382d0e0bbdecbf8b9
- **2.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 712, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47d2d93ea6d7439daacadac15258e689
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 555}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3d65844fd534799bc5253d881d5eb82
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5345ec7e06ae4fb0974498a199869273
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 555}, {"buttons": [], "duration_ms":; visual=unclear; refs: c147f12324394e7c814f9f4b4ec95edb
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 558}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8d79f715b4c4160b61d65323d9f29a0
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: db0056ee695543a99fccadc2d5c53135
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 562}, {"buttons": ["left"], "duratio; visual=unclear; refs: 8322cb547d0347bda98800f4b1bdd842
- **4.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [766, 562], "release_at_end": false, "star; refs: 538ff557e7de46099894d4ca087fc501
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb03d1f5e3bd4945a7dd2c23c2b97a1d
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: eab57d693e6641d0b8e4ae0dee77a70b
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: f981249690bb4fd598e0c17b0405018b
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 6.4s; refs: 53a49d69ce3e4122a99ca5ed6131df36, a91f6e743f424fe393bf07c59217d15f
- **7.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 755, "y": 620}, {"buttons": [], "duration_ms":; visual=unclear; refs: c72b09fa63584e9c84d0f84b697be4cc
- **7.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 649}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6d16fd6bf694a92a1ecc899c32aacbf
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94defdc9ded4474c8bb7550434524b2a
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 708, "y": 662}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9eb8202a636466c86e7ed357f81d327
- **9.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: ee19b45e1b0149e4bd93a853bfb4f6d8
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6d67d207d7964adea61cb3d6adb1e6e7
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 636}, {"buttons": [], "duration_ms":; visual=unclear; refs: feda91a461324793812e2ef46a79cafd
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0b7241cede540ca88caa9dad63fbe28
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fa42678c8c94faa91deb8a99525763b
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d3aa579d3754efe8bcee1049b4a3280
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98a6936336d74a05919f8f035c940f46
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: ecb7b36ca665439db44f03e392474bc2
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d5d90dd3d0b4aa1a9c4aefc3414a26e
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 652, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: 984b46c5cddd477d9645c5ce8b7995e6
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e5e5d4f5b224245adbe5eeba5db6c7d
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: e12b876ba1cc4acc9b9827a981ba41cc
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29fad9d76ff74a77858fd2dd50544f82
- **15.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 626}, {"buttons": ["left"], "duratio; visual=unclear; refs: a1e5bb1718854314b78680c95a4453a7
- **15.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [715, 626], "release_at_end": false, "star; refs: 5e7b95a57e3341a2ad322e2000b77ae2
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1be7bc42506c4d6d803c50f4037cece4
- **16.60s | G2** Lifecycle uncertain->active; obs=gga-1:asteroid_capitalist:332; state="active"; refs: 0f0951976d55449f99ca8b15b224ecfc
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:336; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 67cfaa266f0341ea94836e9b7641ca28
- **17.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 98c0a075ee74438cbd8f821ccc9a293c
- **17.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cbfb24f1e6d9476ba7eae3c01a0d276d
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d95d34a2d024991b5bb5a294b4d5f69
- **17.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30000ff524f045d5b0fbc606f6690616
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f0c23ae6b4f14513ab6620337581247c
- **17.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 348}; refs: 10291d479d8740fc9ab2be940cbb42c8
- **17.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab9f8992da63491ca73bea91eb5411a0
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef9eb2c487ce450982ca829ccc3092d4
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 581e879c33a9494bb8ac2e9faf03131f
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e7372bc85db9480b8e71711db9a54203
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca3bdd9634ea4a3d8796b0b35ec9e4eb
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 784ce261fa804979ac9705f7cc1cfe78
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f9babb6fe5b4327a2eff3bab81903b2
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2d6e837b63284f3aaef4204f51a1c654
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ca235c47f3344e0b35dc1cd4ecf02df
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65dfa0720c454a57a31040dcd603e1d9
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6766319617bd4c79b40766fe19e5d00f
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:368; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 18.6s; refs: 96571ea39ff84496bede25cd860a15c4, ce8f1ee149aa49569aa808076bb55bf6
- **18.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: af0b06f75e9d4a81b5d3ba64479ed580
- **18.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 41b32c84a0ef4fe4ace8ba85edfbd95d
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 263e76439d6b45c5af34b5fe761a0b0d
- **19.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 380}; refs: 29ac5cb7326a4b908232515a0e3fc507
- **19.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a390342b05a74a01a2443145a41c0098
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:380; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c3e7a4dbb274424ebda34b3eff7dff9c
- **19.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da19f1ff57334474aadd465fc9215e75
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c21a10d068434fac84054af88f8c5479
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c21e69876ba4f29813fc814f7eafa47
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d01f4c8785744c7da332d025cd50b901
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce0821aa0cc54d0f853a2833a23e2d36
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b598937f872d4ce795ad98059e70c0d7
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b82d6e7d3106496795da28d1c8200518
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 536365d9abab4c9dbd7c79a2e552b564
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba0e528f8ea34802b849b121eb016c2d
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:400; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 20.2s; refs: 6eacc203211a4dfdbb2cc8e7de8a1bc9, 5bcd047025e249eb9c3f6cdb4100a837
- **20.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 39d0156f2db34e68bd84d2d201eafbe2
- **20.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 65bc72852e874d9a96a2c4caa7e6bb2f
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 033940e6024f4b8aa2360b06fed9d520
- **20.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 412}; refs: 054bac0e09c64a53803354229851d907
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 626ad725941d4b27b8331540393fb980
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fc3a423afa104f1aaf411b110cb39373
- **20.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a71ae9c0b2d7447babc58fe9ec048645
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b24698696c084d979d8f801ad5421b50
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 67b766be53264569a7754a1165bef04a
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d36fcc7375d44d7c861f054dbeb34e46
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee8c9581c4954250b1d1a43cbf481738
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 7233db77ca6c447cacd6fc0ca116dec9
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2bb25a6c66944cdbbdfc36c377c22d6
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39abb947df474e1db9fe0dfa5805f336
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ceff1fa52b0d4d4db8c029def485c4c4
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:432; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 13e08408b067434b963f328b579db4d8
- **21.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: c927084a9f8a4a38b7c0a39d5cce34ec
- **21.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e8161716b3f64cc48eb04e680d56ea2c
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 716, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: ad46cbbbbc094f1e927d326e6d5dea12
- **22.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [720, 626], "release_at_end": false, "start_f; refs: 5a956f5085de489cbc1275b64230c72a
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99215b1bbb624f48b9e5126e0dbcd827
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: c4c0a6123bea4f2283bcc903e5ca62c1
- **22.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 25.4s; refs: 2d043016e6834f808e0752b6e381e0ee, cfac3fc5a1e24c2b9ec60efa6b10b396, ce9b12f678d64c4b87c78217265b5fc1, +2 trace refs
- **23.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f12c9d41643343a0afc5a55f50fcc094
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ed633d74e6844e9b5b04a2bea857a3a
- **24.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f111131513c34d8c8e4052dedbf57e46
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b1b03a0992a4cbfbcadd4c4107a4049
- **24.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c3a78138a4ff471b95a327676de343b4
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3a85b81212b444f908fa7ba2a765d4d
- **25.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a511b9e61c8646f4bce8123d332dba00
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 623f57615d5d4b63988fdeb5140ea2ff
- **26.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 673c9136656e4af7bd37e62dba9e5b22
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: 3dc383a96e294f06b032ce1cbf562f6e
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76bd6f4fbc244b35a39f79e21bb3f592
- **26.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0464d85a425a4a0cb46e93cfffd49a12
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: 0d3eac0b65644074b67802fa313f55aa
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 03847f7617bd45149003190737fd45c0
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e24f390589814eb7b30317fc912fcb5a
- **27.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 540}; refs: 1fe57122b178485e8d2e1043f6593892
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7dcef397d8b74ced86b5d20872e3eb52
- **27.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60950a90f2594bc0a5a5ddd8c9be70e0
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 54f6c0357a024b8eafc3697d903ea27f
- **27.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d625c6b8d965487d99a3c22d3a3d09fa
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eff27757d4a3416d8f1880c2545bf23d
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27a53a851ac44518aba75e1360bcd46d
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a1157dc63a3a408794355383ec4eebc9
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4ede7e01e7a4423da010f59eba4a6e4a
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a970d62b1e1b40b6a27630665a5ba066
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 009f87947f594201b074dc2f0d37a79a
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:560; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 28.2s; refs: 122ecbb582c24f13a0493555ff99e972, e841c3bbb9b548cba45316ba3a5fb48b
- **28.20s | G4** Physical input dispatched: a; action={"action": "press_key", "duration": 0.05, "key": "a"}; refs: e985d0f1f60941d6a88eeeb756da1b58
- **28.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ca626e853ca44466808f9852732f7ba6
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 4339a28fe21844f9aee80e0422e8055f
- **28.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 572}; refs: 2fcdfb7f70034dc886ca521c9b017b03
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2786b63dfaf84f368bbc483c3ae5a07a
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:572; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8d69210e241e4a6e9995854a9b295c69
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3e80f67dde7b48cfae7296eea83e245c
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f31807f41fea449a8cb54021891568ac
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14201d41376d4b3c8e4b9e6c0df3bac8
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe432ede91d742f6b3339b5f74807f09
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 032e7959d5fa454ca6589e21fe531619
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 938ec237821f402fb77d1314dde7dde7
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9db897ee35814e18b71968b370b987e0
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70fb4fcbb258455e9dabdde0297bfeae
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2588d40c8d3404ea5a2f2d9b97b244c
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {"hold_ms": 50, "key": "d"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 29.8s; refs: 5679cd348c4d4391862bdf5ebfe3e8fe, ad7dbfa0393c425cb3e5d3269c032a74
- **29.80s | G4** Physical input dispatched: d; action={"action": "press_key", "duration": 0.05, "key": "d"}; refs: 98ec43d18e9e4e8cb47ac6444edc8daa
- **29.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e4d7830025cc4c378d974996a48e0266
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 66c0b000f3dc453f9dcfa0fa22dd9972
- **30.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 604}; refs: 7e9d7a4f49bc4b358333d48d5496a28b
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b6ceddc5f0b4039b1b4a85350b5e1fe
- **30.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fcc884e2995d418caf574dffe98ec67f
- **30.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9de3ab637e2b43a7814f414f3a17e7be
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3f023962cc3444e89d4671ec6ae0f7c7
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 592036320b4c4dceb4535bdb189c165e
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f0d2ea50086848feb96ee3237b263de2
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d214a2180e64211a2bfc063e81a0bef
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 4acf976f5b204932ae2b42c1ef191495
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11f0990c7be942c8ba2962b541c16fe0
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 13699f6442a14ed9a4e34ddcc9dd226b
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c4a13e0a5cd431691e6177fbd482e66
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:624; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 31.4s; refs: 58dc96d0675743da9edbe55473128fe4, 9ac809891fb946ceb5c375e5ef4b6a3a
- **31.40s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 99dc60f38c934888ac856f2d163d336c
- **31.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9ee259feb903410dbe938c8a98bbb135
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2c2f09adc8cb4a2fbb8f18064f5c76c7
- **31.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["s"], "start_frame": 636}; refs: 4f54d645a1c7443e8606921a4e6c4c7b
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ae6666baaa044be9e02df3159965e92
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: e077222cdf714a92916f7cbd0993fb65
- **32.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [719, 626], "release_at_end": false, "start_f; refs: ebcb46571c6940adbc244c952297f32f
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 93b71ac7e1ab47dc9b0505dd9e31bff7
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 983b2935788845408fc2837894f1c051
- **33.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [719, 626], "release_at_end": false, "start_f; refs: 6fb36e3e3cb541ed990bb0d01dbdb247
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: e4640975b5014c7e824d5906b3c1cbdf
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47f571aa8ab14395b730d55a1fa00bbf
- **34.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f0aeed8a8e9d453c92f8179a120d808a
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: d3b589742f234fb6bbb32402eecade09
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3893576913bb46bf89f78cd8261c143b
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 36.4s; refs: 7a3c28ad7e78442a8307a5e23713c646, 07f698c7fba94df8bc5806e54a6ab358, b317fa32bc49414bb0417245f8b645ac, +1 trace refs
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:736; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; refs: 2565528f064143179184ea879741426b
- **37.00s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 567b9460726747d8b0ab241d7bf9a998
- **37.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7bfcd6e876724ed09761c1e4ccc0089c
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c4ad4bad7a7546f6be467f6cf9d9c8c0
- **37.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f6b9ca0f7464518b68fd6fcdcec0698
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 4f662fa2563b47d0bcb89de956c9c415
- **37.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 748}; refs: bf1bb70a8955417abedff54a3876a30f
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50c46e014c7141f3913e0c9c9312e5a9
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c29dd2c7ea0427796a3d6bb57aea88c
- **37.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [719, 626], "release_at_end": false, "start_f; refs: e57cbac12e844576901d45d2895eefe0
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 38.6s; refs: a072cc8ed4414802a06d4c283cfba726, 9651f70527cc46e5a16c726bb6cc3fd0
- **38.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 857430ae6b41448da1a0aab3745272c8
- **38.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97a480657d1a46f7b079bc4df698f030
- **39.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 38f63965905249d883cc9740bc872a55
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: fad61c9d92824b4eb4e7da542d0a1df6
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 151e9272cfae44a5b8f1609e812ede91
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: 75b65a58c06b4b938106aab73ab5064d
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: 287a42daaf1b4aaaa0cebbc63ca439c2
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23205a04009c4025977cbe6a93521806
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 719, "y": 626}, {"buttons": [], "duration_m; visual=unclear; refs: baee5b8d01bf4acba4b86ac1adb143d1
- **41.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [719, 626], "release_at_end": false, "start_f; refs: 867e7568449f422fa31ea14cc4d78dc9
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 285e8dcac1624794878e00a0e2a68a55
- **42.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 28f83110cb004d569b7670e1633766f5
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 49c5c2e7ede743a0a3cebb7f23df0637
- **42.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 852}; refs: f6ca2b2831f14bb09e75f242e3f3e10d
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a0b8d9656f9341d98caa6f83c4ab0187
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5c57c91448204765bc2bcd8ab0f70984
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 272bc999154c4747bb8ebb74bef5a302
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: f5a66f8cc51c4edea4a2c3ce71837702
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d31ede7e7aea4e2798426a553058849e
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d04e9a6309c047ba8aff152e76e435f4
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4b7ad6201b104feda59e85864fa357de
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 85bb78076c61435692d679c9eda1bdcc
- **43.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5f87d3a542e24076824f260aef4d6827
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e2d222000d64fd38a9889d1908d7f20
- **43.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98db39271a964a8a9ba721aa4019e996
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:872; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 2 times through 43.8s; refs: 08aa2a6a3693488786fa909b607147a9, 0f6b40b05594438e86f28c72b7ddb580
- **43.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 851bd18b3f7c40abb30e4aacbe466daa
- **43.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7bfa0f04da3b4c37ace77b5eef3c0cbd
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:880; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 2 times through 44.2s; refs: f37ca2f215574149a0d9b4ff87d1fb21, e1983bb98599413ca9cf57c607430420
- **44.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:888; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 2 times through 44.6s; refs: 29fb38f6e9bd4a3b81e61abd45d35618, 7470fbb870594c709a1fba36b0f8bbe6
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:896; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 2 times through 45.0s; refs: 13a271e5cd3c4188ae25ea5884133405, c7dcd81f395246cb96ffa565665bf96f
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:904; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 2 times through 45.4s; refs: a293407be6374ea3adf0ab11b84e3527, 08a735d495e44d439773e5b9879a04d3
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:912; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 500, "y2": 500}, "tool": "drag"}; visual=unclear; repeated 2 times through 45.8s; refs: 1e7fa6e0fb4649878aa35b3bb940333b, 5c91834b06d748fdad884d7b5c6c3fd1
- **45.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 500.0}; refs: 1a83b23661734de4bfb50cd024d2e64d
- **46.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:920; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 2 times through 46.2s; refs: 56fe99a3821f4a66ad1619fde3f58f21, 00bfe6242ad243758732b0d461d51edd
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:928; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 2 times through 46.6s; refs: 50114c8462cd4b20b2866fcd8bb8aeb0, 417ba118668f48de9913fa7706333218
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:936; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.0s; refs: bd0d519dd97845f1a1ac55b816d46b26, 450a3a322ec1477185789ce7e156ef5b
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:944; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; refs: 75e878b58630422e8bf3b04a3347e5f1
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: e32c060baa6b40b0bc8dcf2294f3b462
- **47.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 44f8330379834f3aa931069f73106a8f
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 696}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38cbef493e134a649fa03d48290791d8
- **48.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 695}, {"buttons": [], "duration_ms":; visual=unclear; refs: 665015c62ac549e185f6b357b70a070a
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2e473aeda554421be9b90aad3683ac1
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 684}, {"buttons": [], "duration_ms":; visual=unclear; refs: 259e00f81a38483eab88ec502dd661f2
- **49.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 684}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c1e97aa3a994f3888fd5a396073df02
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 684}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10c693e25fb04ee7b4877b1490c9b501
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c110a4b0458436ba6b12ab92b33c4cb
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42382c5883d245099b72c6297e9fd134
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 677}, {"buttons": [], "duration_ms":; visual=unclear; refs: 788eac4d496742cdab8cf078a958e0f6
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 658}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3ceae59c9dc459c99b3637a13cd28ba
- **52.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [879, 567], "release_at_end": false, "start_f; refs: d4f46e8f52e547bbbef01adf6d411d69
- **52.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0ee11ccc9709441d9d2738d43efe17b2
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 794, "y": 650}, {"buttons": [], "duration_m; visual=unclear; refs: 0f2b598486664330b328e29edfe46b5b
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f713a3aad0124c31bfbcf05142fc2b23
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1052; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 52.8s; refs: d6a998766bbd47bba272edb9e2b9f5ec, 2b085d8d1a65481e991ee16f77cae4a5
- **52.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: f2b8d2d8248147a6917cd4c190c7e4f2
- **52.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 653648fc4ad04f8395b373b99a35a96b
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 56.6s; refs: 7c60f8944ff74f0b885c0274262d818d, bfb42a413b964c8fa3a6ed7025636e44, 2cb128899973406cb3102525a2aeb34d, +2 trace refs
- **53.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 10e6e03c7166478f95370a8d704de187
- **53.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1291d745baca4378bf4334bde222be22
- **53.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7ade812d6f064e1696a0dea368fdebe9
- **54.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00fc4c91d4e641aa997ad512dd8f2cf2
- **54.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a89fabdfe49e455f9af2d0e9d4d373e2
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f74e7bf187b143a89528966d591c91e1
- **56.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4e33a868affa4f43baeeae75e6c4e8c3
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc69937d215b4377a257c1a7688a9e6a
- **56.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8d2ad41e19594f12a01e9daf5969f2fa
- **56.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83aea1752ec143ff9cc4d831dde412b5
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5607b9917d4471480b73deb7fbd9850
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: a6afd589d9124105b89c21c1e9cd33a2
- **58.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d9f3b09b395543ab89fb1c7ebb7c3ad2
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: ff41826de19f4629a85374ef131482ec
- **58.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 646887d65e3a45c485384216d4067ae0
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1164; action={"params": {"x": 400, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 58.4s; refs: 98ca6341fb92435ab22b69699baf8841, 198323d619c946b4ad6d051e96047ccc
- **58.40s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 400.0, "y": 500.0}; refs: 2a1a3d1892f0444d9ea11ef039000296
- **58.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0ed4ba4c25ab419abae3632b141bebe5
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1172; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 58.8s; refs: 1431574ed9f7420f9b5aec70dfe24909, 62aafc82ba0043e9a039977b93cc33ac
- **59.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1180; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 2 times through 59.2s; refs: dd61375e0d744dc9a6e06c2c78dcc18a, 84b98936ca664a74a661fbc170101f13
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1188; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 19 times through 63.0s; refs: c0764449130a4d8cbbfa67bf5406df4f, a4453ce4158a434fa75ce2fec69738b0, c84ea65fea16401089f62ba291685efd, +16 trace refs
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 750}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 63.8s; refs: 302612a06cb047fb98ceaec0ca7ead07, 401291cabe8e41249d1a002e9b6c21d9
- **63.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 750], "release_at_end": false, "start_f; refs: dec0f7c484c249438e91022a12ec953c
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 69968847010140f6baa44e7780c4fb21
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: de8c674c2001479eb5269928c9ff6c10
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 750}, {"buttons": [], "duration_m; visual=unclear; repeated 7 times through 68.8s; refs: 3496d68f7ee248f086c3648a308919bb, 810472fbe95442eca30ada0cf4a5111e, bbe0cf0b2bb34bfd81de76c33e1a5ffc, +4 trace refs
- **65.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1d172fcb11c8461db7d5eac2b0ab1881
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd7c85ddad56438c8c56445b90250c9b
- **66.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 18abcdb865354fe081dfaffecd836ae9
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49f7fd26cfcd4c71b17e488bd4a06d68
- **67.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1567b34627e4461d9b5c9ede2efaab89
- **68.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9f809db35f534d6bb9cbdda33a0d4ac2
- **68.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 847e6c0db8fc45e98c70dcda9b1b6108
- **69.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d6e544f8ea24ef0971a4988e8ac2a85
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1380; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 159d8169a34248ada1314b442581e704
- **69.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 625.0}; refs: 349cc5f1d1a5472abdaf972cffb08ed7
- **69.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b966e69dc34d4b60bb9ad1a2bfc18133
- **69.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9110887b29a84b1ab143e27be5d8a510
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 90e6aa0f6c744b00937b38d29ff0b007
- **69.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1388; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 23 times through 73.8s; refs: d14cc977b94647b087571ceb4c2679b3, 03fab701410a4764af01ddc7a038a68f, 6f51ae32ddb244e49a813d3e573d2d5f, +20 trace refs
- **69.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9490ef20bb164e8abcae36c24087f79e
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 5c9e9856f4d344929bd4136e80ec89a0
- **74.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: f7779690ab264a3e891e399ad99fd0f1
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cbeb3c00e865467fa4721075d0066377
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 78.4s; refs: ae16710d159141b6a3e26deb45303a84, 19f1660b8c174ce9a16c5e0299478a07, 6d182796ac254c1cb3369d307700d809, +8 trace refs
- **79.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 7832fd629b9b45228737ef4d26b1db5e
- **79.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 1588}; refs: 6fdc91fbb77741609a08f4df57185bfb
- **79.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 348c6da82c4c4b408afc1e188e6190a2
- **79.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95e3d4d175bd4e06b3d6b1d109abfc10
- **79.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ca93f9ab6ba74de5a50c3d3d375a2b1e
- **79.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21fd3675a7844488af06fb3c78988016
- **79.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49e9eea195764a5bbce6a11caf6144d9
- **80.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 285bb71ec52f46d3b4c7e7f19cbe8d5c
- **80.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 721bf452b881435eb41c32d292c62f9c
- **80.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b5f6aa589f84e19ac124ebe88cd5582
- **80.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0fcec639c0a4c1fb46a5c7324e915b6
- **80.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9e2e5d91ccc7416ebc2aa39094522b15
- **80.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: be45ad945b51402bbe045f124551b9fd
- **80.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65f7b32334d9438a82dcbaea0df113c3
- **80.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8eee021b918f4d2c8fa88597ed0f788a
- **80.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9efa5f256184eca82e2d20074fba459
- **80.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1616; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 006e517f80a7458baf78c85b761a693c
- **81.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c214818959c640739e615e854589a0f9
- **81.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 610dc93dc3f043979fd8b0a52dd77dc2
- **81.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a0e6bd255294c20b326ec0528d05513
- **81.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 1fb84cef406b4c4faffd5cf893f41bed
- **81.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9078da1e3a54a89b0f68e447efb3899
- **81.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 857d6223fa064853bcfab6ed774952a3
- **81.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fcdf817e5fea4acdb75c6aeb3e624543
- **81.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: d5904a24acfd4e7fb962dfa6969eecb9
- **81.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cba05631e52549609fa560097b131c67
- **81.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 94217a113b1c43ad8f41ba4a266b382b
- **82.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: feabe6435cf84004b94dea30d73e8efe
- **82.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 0b5eca8373dd4ec68617b646dd50356b
- **82.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72e253e9a89c4ea690980c995f8a7897
- **82.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c4df40783fc465d92faa8174cbdae02
- **82.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0a3324edbef46409277bfac1f0c0c3a
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 207be239514e42a2ac6ca622f31f6dd2
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7048aaeb4f804116acaa4a3a05caa5c1
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0f786c7bf56d45c3a4b7c15c07bbb08b
- **82.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49bea0edec344e328f8de2f5e59f2532
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1656; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 7 times through 84.0s; refs: 265b22aea3114e838c8e28e15bec797d, 99a30abf44bd4d9a931c6ba907ecf671, 777cd4e72879477eb4441f05bee30704, +4 trace refs
- **83.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: c9bae95aa4aa45bbbcc2d5b24a789eff
- **83.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f99e9f6826da4cd8bc005a85a9fe9fba
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 816cc20b67ae4c98af9f5ebe08d0838b
- **84.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: e9619e670a9a49ca9bc3c6579be1f623
- **84.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd8795610e2943f5a5c9f140f5aac629
- **85.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: af33c3ede3324dd388fa0639394e818d
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: c4be14e92f4b4e3daa55c57d7aa45d53
- **85.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 255c4073f6b04b83a7e61b78b8060134
- **85.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a3967bc8a2934bc4bf0b56e9fec15e8b
- **85.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 800, "y": 625}, {"buttons": [], "durat; visual=unclear; refs: 03037cc132544606a708c4d79d9cccc9
- **86.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18310cca49bf443d9fbe7969fd891b4a
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 800, "y": 625}, {"buttons": [], "durat; visual=unclear; refs: b0187c63740e4447a6930b3664d3c6d3
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 86.8s; refs: 11c665f8a55849f394da79b23d037bd9, 200b84932d254b1199b480dd586d8b37
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f738f4d1a9d4043b6597c823ca7b163
- **87.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: 4911c5f419f04313aea3ebca512c2eea
- **88.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 831777acf31e49a39924142e1cdedac5
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: fb8379ad2cec415e940112b617603d51
- **88.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c8fc5395c9d49e6ae9f0473cc691ca6
- **88.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 83f94a79f0b1442e8b168a50b3e9e982
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 471d9c67d3ec4c18867c47192b3f3d8b
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3279d13695434e44ae4fe6eefd04e651
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3a69a3dbd6f49918e591c78dc888332
- **89.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1784; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 03f06f52bd91496a8ddd4d6c9b75063d
- **89.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2945db577114441fb088c9095c666ad6
- **89.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ccddb7629eb9471ba1c063fefc696439
- **89.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d79b4b572722440e97c3b61af74255af
- **89.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 67a56a4f7c98465d95d179300644fb93
- **89.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1792; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 94.0s; refs: 685d71b6ddc84ec389b66f322c8497c4, 638415edb6e54c8085b471f1bccc7826, 113ebea6f29749dea9b1281f933cff7c, +20 trace refs
- **89.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 114783382f224a84b590ca2a2861b14a
- **94.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 46813c378ddb4e2e97faf151ad36c868
- **94.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: c2e7ff1caefd4ee7a615a75729608c29
- **94.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ff710bb7c9d4207a190c7e990be2898
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 33650768de4c4200859c6bf66e522489
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 95.6s; refs: e8373b25808546a687e571b703fe0a32, 96084364a8294424a962187544b9849d
- **96.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3fad601c896b4401a5b37cbb91031ebd
- **96.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 800, "y": 625}, {"buttons": [], "durat; visual=unclear; refs: ec966067d9fb4591b4c10f6f2aa5ad77
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 382a4086e8994a54ae593a98cec788cc
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 98.8s; refs: 3d3434e148ad44edba2320d26bcc45a6, dd15ae8f1de247c587f8f131e0bb3b82, cc1c2f436d654b02b0ae0a14ec488994
- **98.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 40c97cdcc3b2488bb57fdf4a6263cb44
- **98.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b35b860622ad4246abb33ba01174e8ed
- **99.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1984; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; refs: 9f7c7f63d6434b998b3663c642431f2a
- **99.40s | G4** Physical input dispatched: a; action={"action": "press_key", "duration": 0.05, "key": "a"}; refs: 9753a7d057794b01b93aca1f374ecf33
- **99.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 17f3aeeae98c4f1385995f266e3411d2
- **99.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 272a48a2cc8b4a58add62e1948d38c60
- **99.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d18f60705431420391d63c53be340be6
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1992; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 104.0s; refs: 9350c9c9f35c4f488ffc81f4ba7f2e25, 320075cf758b4997999b141d51a118e4, 413ce109e52e4edca0f353432d7275ed, +20 trace refs
- **99.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1663806f63d043b9a424ee81a22fea46
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 31af86bc72704390a2a1ebb6b1f93b1f
- **104.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: a728927313b748efa364f91239a6d59c
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63d0d24eff314b3d99ff4e90baf4d20f
- **104.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: b6b0d6eaa73a4ef8b5692a0a91f98398
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 105.4s; refs: 331ebe98d28d407498bbb4965f9ce977, 63106f2368394c328f3be77a20105938
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; repeated 7 times through 109.4s; refs: db7400b4dcaa4d4bac55dbb008efa85d, 0bd3b257bae449df8d36d2c485e4e6e3, 75293b1d54f64d72870a0492fdddff6c, +4 trace refs
- **106.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: da5b9ef2b6324044ae32dc87805c41ca
- **106.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 01465073d97c4134aa39679ccd5d0cb6
- **107.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 714a9e372cd54f799d8132a1d25e0ec7
- **107.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3889fa32608c4226ab3cf809cf876eb0
- **108.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be01019dbcbc4ee2b62131410dad6c5b
- **108.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49ee435e09e941e08ae0b116f6364233
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5541d630cb4a4d3f93f8bf6a8e2408ae
- **109.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e463952715cc4b67a928cb082864a9be
- **109.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bab20fbbcd734d309b1c3ca46ab7a4d0
- **109.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2192; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 4511b37ef5b44562808ff5458d30e3c0
- **109.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: 207b5158a2ae48a5ad83ada5a43e2261
- **109.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 214c40b635454421bf6cfbf6df8edd4a
- **109.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 29f8dc341d9542e2ae678d789aac31e8
- **110.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 991e952884b2457599cfff6a03f0097c
- **110.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2200; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 23 times through 114.4s; refs: deb9c52f33884ddab703b6cea1068640, 4e4fe17a857e40a69e93a59b684589c9, af4b0a260c2c43b7a992baae04b8379f, +20 trace refs
- **110.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 17d4e5cb1c524243ab48e8f19c04732a
- **115.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 2300, "steps": [{"butto; refs: a38b2dcc70ec40b69ee859f9e39db301
- **115.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a58e5a5795bb48f4a0bfdcdfa3936507
- **115.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: f55d57ee2bea4345b841f3fdd8a438cf
- **115.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eafae5835c17477585b352ed351fcd44
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 621}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac0973a5a24546b58398a4d3f59ca58e
- **116.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b9ded2db5434a06a5c9bd4674456462
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: dab3aaabfd224a779ddc6361a4860376
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 653}, {"buttons": ["left"], "duratio; visual=unclear; refs: c3389fd61efa4232a7249dee5bbd3743
- **118.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [773, 653], "release_at_end": false, "star; refs: f263483aab2b45a8ad9e194725a40c19
- **118.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 28c9cd5c60034e19ab4d3da741d1a583
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2368; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 773, "y": 653}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 118.6s; refs: 9dd914860cab46118cfea3460ddd51e0, b8ce616a745b4623863f163fe1e7f2bf
- **118.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f4e97598a4c4146960dedfca3ad417e
- **119.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 729edcbcfecf4a75be4b4df1c98e321d
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2388; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 777, "y": 649}, {"buttons": [], "duratio; visual=unclear; refs: 080344efb0724f24b0e5d2715f1cd937
- **119.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47072b22fd824c4287e23b6c1e151056
- **119.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2392; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 20 times through 123.4s; refs: d02d587fa9084893b969ad63c1441cfd, dca374025ed54f04b058fa606a2faba8, 0e1207b8c79d4defbe3e72c2e6aafb81, +17 trace refs
- **119.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 8e07451d50934470b16c1932aab655e2
- **119.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dd3e6f2c09184b44860c92734e667433
- **124.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 2480, "steps": [{"butto; refs: df0d23856763460aa2ca21ef26519c88
- **124.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 983ee4657be640cebda106cdd3de0fb9
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 795, "y": 629}, {"buttons": [], "duration_m; visual=unclear; refs: 18d44a72e8d1402a91c6710d8c15de6d
- **124.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d76b5335084f44919ee9a86ac79c04b9
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 795, "y": 629}, {"buttons": [], "duration_m; visual=unclear; refs: 4cbf8cc48ab34601b96146c6f9e15796
- **125.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 795, "y": 629}, {"buttons": [], "duration_m; visual=unclear; refs: da23485de083465fb789206de26f0b91
- **126.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dbbb1c031f9f40c08cb85d2fd1273729
- **126.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 795, "y": 629}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 126.6s; refs: 295ab72548c747b5b9b36d0c400b34b7, 22379184a1e24a53ab1663c34cc4f202
- **126.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47510eacec50473686f399f748d7e058
- **126.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 84a300c385104da392c8afad93c90a8a
- **126.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1513ea9690a9498ab8524f5d030ab4b6
- **127.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bf5d60051f5843a493cae58b4392d1d4
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 789, "y": 629}, {"buttons": [], "durat; visual=unclear; refs: 446f7bfc1d4b4257b8781eaae7c76098
- **127.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72b1fcce070d435d9099d4c8dd99a4f8
- **127.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 29b8e90dd87649f2ac8d86c558ab1d94
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 786, "y": 629}, {"buttons": [], "durat; visual=unclear; refs: b78c8745de884edfb9cff7921de2ae2d
- **128.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 497153ad690649e38f69ebdc3fe5fa26
- **128.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cdc990828e164cd787b3706234b0462b
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 779, "y": 632}, {"buttons": [], "durat; visual=unclear; refs: 1fef44ffa48541e9aca33c4068b8ae4a
- **128.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a2e5ee0bc9140ce9f25993e16f422b8
- **128.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2572; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 25 times through 133.4s; refs: 0c77afdeef674c0b9b551031ca1856aa, ea42c738629b4ee9a7b04ab5b3d2e321, 59848997ceb946598629b99d205d2a21, +22 trace refs
- **128.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: 090cb8f84b264b48b24e9995abcd385a
- **128.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ee0dfcddf5184b689c46208642d3c253
- **134.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "s"], "release_at_end": false, "start_frame": 2680, "steps": [{"; refs: d6f6abfe20d14d7fb1b2396f55b26cc8
- **134.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4628342b2ce5447496661ccf3f1c4825
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 800, "y": 379}, {"buttons": [], "durat; visual=unclear; refs: 734343eccf6c4f8bac968704d898d6a0
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57f56c502ae344dabae61c93571e3afb
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 379}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 134.6s; refs: be115ee9e23a45539a866eab69d37a0e, 78a7161e18844e3f8fc4367a3d4368aa
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 379}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44a80bcae8824e6796a5950883b43c89
- **136.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e026a359e7a45f69e26a0b13f182977
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 353}, {"buttons": [], "duration_ms":; visual=unclear; refs: fec3a3c3841b489aaafe8ab18c54c30f
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37b7e8078e824f68b685356d04faab3d
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fa19b05d93847978bd52a1fb1606d4a
- **138.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 755af3f76fa448e78b5e3d49f848cf37
- **138.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2772; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 25 times through 143.4s; refs: 28eee7265adf43a5ad9c23bf88d7f25a, 63f13904453d45cabac7b7876d3359b0, b67ff79b1dd144679c20ccc809f6de6c, +22 trace refs
- **138.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 1200.0, "y": 500.0}; refs: b9f333b7ad1949a7b7dd2b2006c725b3
- **138.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: afb8bb08cf3d48b48da673df43d833fb
- **144.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2880; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1200, "y": 500}, {"buttons": ["left"], "; visual=unclear; refs: 2da33e5cf4fd42c7aa08aa51ab628894
- **144.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1200, 500], "release_at_end": false, "sta; refs: 14307897f23a4af19889bc88de6e6393
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2d85746ce6b425cb3f83b3afe8f1d20
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1201, "y": 500}, {"buttons": [], "duration_ms"; visual=unclear; refs: 768b3a035d88468daeddb2226bd65923
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1254, "y": 486}, {"buttons": [], "duration_ms"; visual=unclear; refs: 73160e2e3b5c4fae8b347bf53df9d7b7
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1211, "y": 479}, {"buttons": [], "duration_ms"; visual=unclear; refs: b8e901efe9c0403389fad459b9013b8a
- **145.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1215, "y": 482}, {"buttons": [], "duration_ms"; visual=unclear; refs: ef3d7378fbee4daea1a2fb28167cc649
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1226, "y": 483}, {"buttons": [], "duration_ms"; visual=unclear; refs: dea44b7e905f443ea5e69ad2623d0697
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1220, "y": 479}, {"buttons": [], "duration_ms"; visual=unclear; refs: fe7bcdee7c3144a08d903084eafee069
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1220, "y": 479}, {"buttons": [], "duration_ms"; visual=unclear; refs: e66f8480eb9d433ea32a01e9e93548a2
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1142, "y": 546}, {"buttons": [], "duration_ms"; visual=unclear; refs: e401d6ea3ecf4f17b4ce3c10f86abb24
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1128, "y": 531}, {"buttons": [], "duration_ms"; visual=unclear; refs: b124250cfdd446f5a9080358a8df5d0e
- **148.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2972; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 153.4s; refs: de660c132b63443290c2283be10dae16, 584426fbd0ac4b9f8eb322ca77eebc71, 2e9fc8eb17f04f7cacf3f51e3a8344d4, +22 trace refs
- **148.80s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 02eff036690249b888ad2dc321049f13
- **148.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8dc108646f9240b485a12919e3bf18d4
- **153.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1118, "y": 429}, {"buttons": [], "duration_ms"; visual=unclear; refs: 518b567f91df4be68752a5731d5eed8a
- **154.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6e53fdad74c44f22aa46d36710bcec55
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1150, "y": 378}, {"buttons": [], "duration_ms"; visual=unclear; refs: 681c4d6166f042b59dcb0d55a743b5d2
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1140, "y": 411}, {"buttons": [], "duration_ms"; visual=unclear; refs: 369fb4f8d09347aa8ad85a2165a4ded5
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1140, "y": 411}, {"buttons": [], "duration_ms"; visual=unclear; refs: ee41d9842947486681bd109681965090
- **155.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1140, "y": 411}, {"buttons": ["left"], "durati; visual=unclear; refs: 62e89d538b6b4bd3b71a3f6bed8caa40
- **155.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1140, 411], "release_at_end": false, "sta; refs: ed28fa2ae0f44fe487c55f3abb23a3a9
- **155.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1140, "y": 411}, {"buttons": [], "duration_ms"; visual=unclear; refs: fd16be20d272481c8800c3097e1293cf
- **156.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1148, "y": 425}, {"buttons": [], "duration_ms"; visual=unclear; refs: 77eabb85e178453d98a6690210070a7b
- **156.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1179, "y": 431}, {"buttons": [], "duration_ms"; visual=unclear; refs: a9a2c6f46bb34872b88298d95a389a2b
- **157.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1330, 453], "release_at_end": false, "sta; refs: 22bb2da592ce42a3ab985ad1d4db457b
- **157.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3140; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1179, "y": 432}, {"buttons": ["left"], "; visual=unclear; refs: ee8df88f81e34604848f5ec4da8379ed
- **157.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1168, "y": 458}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3f7f81dc5928424195bbf1faf5e0c515
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1174, "y": 441}, {"buttons": [], "duration_ms"; visual=unclear; refs: acdaa991ef324fd5af9d9f703dcd9c19
- **158.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1181, "y": 420}, {"buttons": [], "duration_ms"; visual=unclear; refs: c55bf91b6a414481b67ab96a5298eb3d
- **158.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3172; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 163.4s; refs: 1a261398a49442f7b9e58e56e8f4af67, 1cb52de5033344fab5ff82db1c711ece, 67211cf3cc484440986ae2b231007e9d, +22 trace refs
- **158.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 8bbf0761eac942348c0176addf672c85
- **158.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fb8eb898dca24c56ad971ffe2ef49990
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1185, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; refs: b062c93364ea4e7e9aa2c4b38103761a
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5caf17bbf11a4ada83339d98ce301ae2
- **164.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1167, "y": 393}, {"buttons": [], "duration_ms"; visual=unclear; refs: 62b1dc2509c14161b2d4c4a36feadcce
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1149, "y": 405}, {"buttons": [], "duration_ms"; visual=unclear; refs: 65c4d6f633c843a290b007334c5f3fd2
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1137, "y": 405}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5ab96303d0484d80ae983cb9dc8b4485
- **166.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 401}, {"buttons": [], "duration_ms"; visual=unclear; refs: 75ca8c386396422fb077a251438e31df
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 401}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 166.8s; refs: 1d2f0c6aead44e24b33c8041ff8968d2, 77c079858142455bbec9295c68b6a605
- **167.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 400}, {"buttons": [], "duration_ms"; visual=unclear; refs: 12ceb060c3984c86b4638f59c424d176
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1133, "y": 400}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 168.0s; refs: c1fc9097725645179538bb9b2f6bc828, 18e4c3030b044430b7bfb3c0901b5b6f
- **168.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1177, "y": 329}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4ad6a38c91a34d6cb380d95331f6d1e5
- **168.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3376; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 25 times through 173.6s; refs: 3b953c99920948f5bc5ff437813473ca, 0e196c3632514ff196c31f02662b44a6, c1dd52086c6a4203a5413cbd569107b8, +22 trace refs
- **169.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 375.0}; refs: 1780bb0049a74fada211a0ecf04036ef
- **169.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ee023dedb6c14b18a00d532260b568b8
- **173.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d1a4508fc324a059067bd6587da9501
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3de89c3b08f749e7b914047d7d68a7fb
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 294}, {"buttons": [], "duration_ms":; visual=unclear; refs: 33db1d7efd88462da968f4b22b7aac6d
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 277}, {"buttons": [], "duration_ms":; visual=unclear; refs: a899f52d8c2d4c7abcc311ff27a7d706
- **176.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 997, "y": 196}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd8125862ce943c6b604ff791efe63a3
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 997, "y": 165}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58ad297227a144989ebd22d8ae4dafc6
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 986, "y": 108}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9462f13b501744639c40d26d86d4c3b9
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 976, "y": 94}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 98bc2fb77eee405da5061dc7c87445b5
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 976, "y": 94}, {"buttons": ["left"], "duration; visual=unclear; refs: 54cb0d569f864f379fc4f3db8525adf7
- **177.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [976, 94], "release_at_end": false, "start; refs: 64c457b2d2294bf2b02460dfb61b6c39
- **177.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 986, "y": 91}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2397e017bd87449dada5097996e04edd
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1025, "y": 77}, {"buttons": [], "duration_ms":; visual=unclear; refs: e14cfea16a1e446ebf7a69e282d06f47
- **178.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3572; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1025, "y": 77}, {"buttons": ["left"], "d; visual=unclear; refs: 43b0949ab7384220b0ff516d27c17bf3
- **179.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1025, 77], "release_at_end": false, "star; refs: d8d03c2e38d54d529a74fd296cbe283c
- **179.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3580; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; refs: 846c63eeb6d14a6791ede9b7326b5984
- **179.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: d0d83f1e776c4a7bb64b58e043a4e2e3
- **179.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 40eadd8e59004957ab7eafce7c0a9f2a
- **179.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3584; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8937933b51574069ad7ca72de217a159
- **179.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80dd993ce34544f0a5e66e38b40b6588
- **179.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3588; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 23 times through 183.8s; refs: a638a0c871064c61a7a77ca5cce4226f, 0846d20e373a478b9e57fa01895b6ae3, 1f964ec5286745ffae3e4ea0425e88de, +20 trace refs
- **179.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f47b6805501f470692e8cb7b4a625a23
- **184.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 184.4s; refs: e9a4dcb9d7854c47b4ecc07b7600f303, 225f510ce6bb43c9a7cd0bb88069f059
- **184.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0d217729eb8b4174b4820a591e8c4ff3
- **184.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: 983bcf39b98a4c11a29f7992a33bdc65
- **185.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: c294e884302b40769298b2f65e0be01d
- **185.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: f152d955a313473387f0778c3bbbaae0
- **186.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 807, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bb282697dd44e84867b924c3b3126d9
- **187.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e7242a033f8408fb3a3fa49964e908d
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 889, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: af3bb6e582f5499ba8dfe99bedabe964
- **188.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1033, 433], "release_at_end": false, "sta; refs: 624130a5afb74771b27d7c15e548a9ca
- **188.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3760; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 889, "y": 450}, {"buttons": ["left"], "d; visual=unclear; refs: 1a7045a956284370a08c596e3488e356
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 889, "y": 450}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98736f72e1e846ba9ea003e2167ba574
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: 772f991751bf40d4aa9cf5812029e8e1
- **189.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3784; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 194.0s; refs: 503cef7d239b49dbb6696b6019d7e684, 87fc24a632b4442c8894608aab0b455b, 5ac8b59dd2fb46ce8dbe673522a81c74, +22 trace refs
- **189.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: de8d9d4cc029493586f072b4f3feda4e
- **189.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0391b787a0334ce3ab0b35d41162e645
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1060123eb321444caec9b85d7da30c28
- **194.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 57714561520a4a34ac31a86683def4bd
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 594, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5eb335baf1c4b9a87bcda1a087e051f
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 594, "y": 483}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 196.2s; refs: cbd35476d98b4ef8bebbe4c5edf7815b, 04135ce6522e4dfb8f6ac8516a3575fa, 51382c2262524f158ff87b9fdb482332, +1 trace refs
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3fcccd4267a4f5f85bfda2e0e6cd06c
- **197.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ce802b085ec4ef881095ccebbde102a
- **198.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 93fc568632f04358a4e908f7af453009
- **198.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [580, 482], "release_at_end": false, "star; refs: fdec0bf7524243f28f6c4076575e01e7
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 580, "y": 482}, {"buttons": ["left"], "d; visual=unclear; refs: 0f1ed790420142b59db64f409915c718
- **199.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98c6997ffbf44a42ad6ad44879aedb10
- **199.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ca86eedac54142179c311646f83f7186
- **199.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 3992}; refs: c26b6137fb94411d890c9548b162d56f
- **199.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65b60ac9c8ed4c9e8879e0ac379245e0
- **199.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3beef453ebb3430397ea368bc62db850
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3996; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f53e9c35bb7e46b2880944ff66a37bbb
- **200.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3473a30dfc1c412d915780f3e0869aba
- **200.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f995886040964f6a8bf958da54f5943d
- **200.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: addec329e39544018df7cbe34ddd371e
- **200.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2685069bff8a4a61842dc60f7b32b100
- **200.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd9a948a41ef4193902629bef65bcb43
- **200.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b34a1589322b4bc7aaec88cb7e629839
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f4d7e255f8444ad9876c304461915cc
- **200.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4012; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 19 times through 204.2s; refs: d0452ca5c17a42a6a1bc4dbb4f8db99c, 31dd268357924db897ca18aa671c8351, 73e42b32ccf0471db440bfaf1306b1ed, +16 trace refs
- **200.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: a78d09b6945f4536a8f2918fb4b45413
- **200.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d0d7cf2eeced4af092f3b116ee603ba2
- **204.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 850}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 207.6s; refs: fdcdc82b1967425cb4607fec8a0db1cb, 6d23d9b0fcb94474a79effe8aeecc93c, 566b468a0af34fdd9b6f6381632e36ad, +6 trace refs
- **204.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 553d29779ede4270b6693457c51be79a
- **209.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 850}, {"buttons": ["left"], "duratio; visual=unclear; refs: b744d3481df84907945f6cb182a3aff9
- **209.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 850], "release_at_end": false, "star; refs: d704edd2fc34477e961201c00c734627
- **209.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 850}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2294b09d2424d06bcf401e9aa363dee
- **209.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4192; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: bf17d104e175417782c85a1f58e66d9e
- **209.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 4196}; refs: b0ccb49c12864a3e9d08692abda73688
- **209.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4196; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3d3efbc869d440458631261b8014f62a
- **210.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a184f1232882463ebe1e0c28769bab4c
- **210.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4200; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 76a00d8b36bf4e38b1bc784d22b5cc5e
- **210.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 602262e663d0489a9b09dc7629bc977e
- **210.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d32b89c17db4e5d8f76fda9d919a4d1
- **210.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5af1cf27398435a9318643150cd3cbb
- **210.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4208; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 70d7d9ecac5e47b6b6e5c7a4e2939aa2
- **210.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 483fd9a798ec41daab151279309ce6b1
- **210.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4212; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eee90e6d06824d77bc53c74c69a11125
- **210.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6b7275e665d64b5d97394c4566113b08
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4216; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 19 times through 214.4s; refs: 36ee5722b0b94019bd43ea4908631a77, e064e44f0f6e4119933aa5382b40d534, 0eccc6c41bbe415f8ba3e4f9a76ea9c9, +16 trace refs
- **211.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: 8b692335d78840e98be445743e72c6f5
- **211.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f0ab633d96754965a00b5dfc635d3225
- **214.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 215.8s; refs: 4ab01dac85f04b3ca7ffe3da34af17c1, 087b0014a8c141df8561c4903469dcb9, 2bf9c742f7924d7f8dae69a6fd4f5156, +1 trace refs
- **215.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f0067e2760404364b3a31b49c0457d53
- **216.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 946, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2d999ea8b3e4f16aca7c37793b12db9
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4340; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 957, "y": 365}, {"buttons": ["left"], "d; visual=unclear; refs: 5f2e72b260144a7f9ff6f3c78b06ec44
- **217.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1009, 365], "release_at_end": false, "sta; refs: 6bba0be5bafc43c980fc48568bd1c0d2
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 957, "y": 365}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a5f8cd724674a3491c9838ae8c8570a
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 919, "y": 386}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85fe82d3c99f4b6b876dc3ea12dc1778
- **218.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 829, "y": 414}, {"buttons": [], "duration_ms":; visual=unclear; refs: d79e6655064d403d88eeadeb2be1879d
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85097f4348c94534a3d76e7ed638eba0
- **219.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 436}, {"buttons": ["left"], "duratio; visual=unclear; refs: 4b3ea61ffc3344c5902f5adba72e3d98
- **219.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [797, 440], "release_at_end": false, "star; refs: bb16c08f212746b287c8a52bc30e6784
- **219.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4392; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 25 times through 224.4s; refs: 9677d6fa4343484da8dfead390d7930b, 0ce2c028529a4148be97de2efcb43512, ea00bea529b646b5ac497abdea9bbfc9, +22 trace refs
- **219.80s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 42801214e01f4bde94594bf0701ae01b
- **219.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c26a9bcd9c694fa2b213e0161e0add20
- **224.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4492; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 835, "y": 249}, {"buttons": [], "duratio; visual=unclear; refs: c462fd73a50746e2abbb825c74490a67
- **225.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1000, 245], "release_at_end": false, "sta; refs: a37e6443d5434e4db5faf9f2ed486a01
- **225.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba434e6a08d647a7a320516f2db9edd2
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4516; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": ["left"], "; visual=unclear; refs: 277dc2801dff4761bf2d7384e1c649e9
- **226.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1000, 245], "release_at_end": false, "sta; refs: e8fc434284404e6cbf7ddc2eaa2cbb72
- **226.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": [], "duration_ms"; visual=unclear; refs: 410dfce8eb7e4402924d93969b2ad25a
- **226.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4532; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": ["left"], "; visual=unclear; refs: 75b2c4f46f7843dc84c8bb1a3b97c77e
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": [], "duration_ms"; visual=unclear; refs: b202a93c50a34eb7b5e7c10bf7b5d988
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6ed6ad07f4e34d808a8cf1ad435ef711
- **227.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4556; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": ["left"], "; visual=unclear; refs: eaf373bdffd946b1a3323a58a465f3e4
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1000, "y": 245}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 229.4s; refs: dd798be5bb6c4255a63f8bb76d98b14b, 0dc6a338f27643e9b866649784d62531, 004189f94ccb451893d0e37eb83cd7d6, +1 trace refs
- **229.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4596; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 804ff3fb202a461e990bed3e9a9f4072
- **230.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 4600}; refs: 3f80c6abe3664293a01191c3539de6cd
- **230.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4600; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6b11a5041a94deb9fdebf29bcd1c38d
- **230.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 696327fc46cd416aa9d81612ea315b12
- **230.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: fcd8f86904044471aa43e20e99343772
- **230.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 106f97203f404467b1c66a339127b1fb
- **230.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4608; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cba1c03b12c94b5aa1ecdfddf4dbee29
- **230.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2907ba3bafb41988bcefac0c96b5059
- **230.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 73ec3533120e464c9527d390e3d22f4b
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72b8928bfa274a0788a03dcbcbde4f29
- **230.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4616; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 59b25c82b1164cedbdc702425df22b50
- **231.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3faa730b5cd14e87a46c6db17096ab1d
- **231.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4620; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 234.6s; refs: 2c9477d15701407290ffa8410fe429a2, 8b332beef4ea44f6af784e059abaf944, 7340e457530c4115a5649e52ba11035b, +16 trace refs
- **231.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 41aa8fb767b446d1ac368a375c4f9f85
- **231.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 61cd226bbfb046f4b50062ad792590ba
- **235.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1021, "y": 248}, {"buttons": [], "duration_ms"; visual=unclear; refs: 045ae5e535404da5a3678ef811159d1d
- **236.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 55ccaa13bcf54dd89c555af86858a05d
- **236.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1040, "y": 248}, {"buttons": [], "duration_ms"; visual=unclear; refs: f65ee342ebfb4c85aa5f1420cae1d87b
- **236.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1052, "y": 248}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7808f98a3acb420d8e41163d141ac9d5
- **236.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1073, "y": 247}, {"buttons": [], "duration_ms"; visual=unclear; refs: e21b306e162a494b8f5716c37b10e0dc
- **237.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1094, "y": 247}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3bd65a172b054c4cbbfe6c6227e40ee3
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1094, "y": 247}, {"buttons": [], "duration_ms"; visual=unclear; refs: 935917830f8345159a269cb7775e7791
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1115, "y": 247}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8f0667dda107496994d8d37ca3516eec
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1126, "y": 247}, {"buttons": [], "duration_ms"; visual=unclear; refs: 89767962a9f14a09b5a40430219bd067
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1147, "y": 248}, {"buttons": [], "duration_ms"; visual=unclear; refs: b0ec7bebbcab4f28838297ecb04dad42
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1154, "y": 248}, {"buttons": [], "duration_ms"; visual=unclear; refs: 97f4ebd624524cc3a4673fd09579d65e
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1154, "y": 251}, {"buttons": [], "duration_ms"; visual=unclear; refs: 775a23685fdc44a0b69bb87e5b4b6b9c
- **240.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4800; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 25 times through 244.8s; refs: bcdc170f34df4d0081c5f9b5b0a03d64, e71751669dbc436eab5ff3a9a44e7fd3, d713c2b27a9b4465be7d3c94ee56d753, +22 trace refs
- **240.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: 7d26c736017b47f0b1bff95ab21b554f
- **240.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5541615742fe4f63ac12bbd0e2e94cfa
- **245.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff25411a1e5e46d5a7dbf3f6c61c4759
- **245.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 375], "release_at_end": false, "star; refs: e9d4dd1032bd4fc483f7cc0c9022125c
- **245.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1b912add2ac427ebcef310ff5766dcd
- **245.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 246.0s; refs: c90660ebaf50436f9eb804921e51a268, 396cf465385c48c584c4ef12ce35a522
- **247.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7749fd8380de46a493c30e4ade9fe90e
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f3eb423d7dc451896ab8d3d06496d6f
- **248.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [803, 375], "release_at_end": false, "star; refs: 3db81a95a5f24f4cb48149b3f837ae74
- **248.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: e68a412a9db240c2af3d1368be76cf5c
- **248.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4968; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 803, "y": 375}, {"buttons": ["left"], "d; visual=unclear; refs: ab664c66277047fc9193addb70b0d480
- **248.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 926e62eca9f543beb7ea369b7e13c0b8
- **249.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1bbbc86314a24f1aa2a1855f9e3bbe2b
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 387}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24da90691ab1406298c1b1abedd0fd74
- **250.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d2336e82bb684af0b8c4f3b70c6aaf0e
- **250.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 5004}; refs: e10f8d54b98a4fc2b4f0f3a59c239864
- **250.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 508cd37c7b804a6ea928756c355f1837
- **250.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2b2da609ad1421c844eeb08a9b6719c
- **250.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5008; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c11803fc75ca41c1a6d1ccc82e669af1
- **250.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 914faee01985412a8526fd87669058a7
- **250.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4886c0e4301342c3bc16b9a296633230
- **250.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d29bfbf711fa44f193b2db9fb1bde514
- **250.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5016; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 17905f575e84475ca1f3184c591c11b9
- **251.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0bb583f4b97431ebcf351b955e4c9fc
- **251.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5020; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b68b53908cf4de49e983bb40edc5980
- **251.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc6cad06b4b54d659f4e133972cc5f24
- **251.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5024; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 19 times through 254.8s; refs: dd6d7b868d5a42c89a511fc6f2ceba74, 618d7818f8da418a871690b51072a503, 08d078c6a7d64117b5badf2229c8e5f0, +16 trace refs
- **251.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 253ef259078b420389d129e44d72fa8d
- **251.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 298e3910663b495da533dc969a9fe8f8
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: db10ed9bab30479aa132a6d9d711b621
- **255.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 98d2af2d1ee246c98ed674ea5fecd24a
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 729}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1109393ad904ab0a0b94797cff8d0f4
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 729}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92a619c236b74a4ca1682b99bb687660
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 729}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 256.6s; refs: 5675193f6e174ee3bfed054403f6e775, 3a7482a2959d441e892427845dd84b3b
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 726}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04180f7c5f6a483799388843e2de483c
- **257.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 727}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b2484097e2545568d708eeac7d9c6a7
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7b52102120944318c907d8782fee572
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 738}, {"buttons": [], "duration_ms":; visual=unclear; refs: b70bc7c0da80404bb4c734ad4959610d
- **259.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 770, "y": 738}, {"buttons": ["left"], "d; visual=unclear; refs: 9c279599bba54e30a0cac32666bfa949
- **260.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [770, 738], "release_at_end": false, "star; refs: 23135d4dce24451abd8714756f7b2c1e
- **260.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5200; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 4dd967e1b9954c76b948e9bcb3e71fc6
- **260.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: 3d9d91a7bc9f4133aa5149b9514bfe67
- **260.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 06c55900fe7a43cb91ad275512eea34e
- **260.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5204; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c275e15c7ecf4f328d01b780fd0a6af0
- **260.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5b41b990cbe44c2ab6c79680e30d45b
- **260.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5208; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 23 times through 264.8s; refs: 5ea703924c5a4a7db3d6284acf1c1d02, d35c840e30dc4618b6bd2ea1698be7a0, ec6c160482b947d1b493c9ef05e3b09e, +20 trace refs
- **260.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a0e5143593754216940a2670be2122fc
- **265.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: 274591891b5a4efea3754530514f4d7b
- **265.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a0764d7a1ee74ec8a4876c81da42e9e9
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 968606969be5425eb4a278acd2c1dcdb
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb42d24bd67447fa901e4e8bbb63817e
- **266.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f87ba2c95764502b963fdecd8172a05
- **266.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 804, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19290c599e10459a8b5cbcada8c5cf7f
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 804, "y": 581}, {"buttons": [], "duration_m; visual=unclear; refs: d1aba1230cfd418190b38f6778198876
- **268.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [804, 581], "release_at_end": false, "start_f; refs: 567517aec60442b69a4768fee463acfa
- **268.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b760bd6bf338458c886cea4a513bd714
- **268.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 785, "y": 578}, {"buttons": [], "duration_m; visual=unclear; refs: f006930d269b4ac798c3a7ad94b11ae7
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b41a2e4d5a0b46f89a09674d34e8a003
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 782, "y": 578}, {"buttons": [], "duration_m; visual=unclear; refs: 70530066d1d74f36b1e81db363678a21
- **269.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 51ec987ed8aa48fea9b748a0b0d69f7f
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 782, "y": 578}, {"buttons": [], "duration_m; visual=unclear; refs: 6f3c207fa9004e4e97d009a2b5b3b164
- **269.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c49347c8256459db3d51d5dc8f8603b
- **270.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bd98dc37deea4153baecebf342fbaaa7
- **270.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s", "x"], "x": 782, "y": 578}, {"buttons": [], "; visual=unclear; refs: 1b2484f154634deb89a8877d4499e8b8
- **270.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f62e6f90e235448b8a52c0fe3d5009f0
- **270.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5408; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; refs: b497250517e444b897a02a932fe4d4d3
- **270.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 0837e376862148e7b0ee514405d14e8b
- **270.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c08c62ad6be441f7ba0c46e9d7d85d90
- **270.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5412; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57d2e169f38041bcbb2c3584a5b8b541
- **270.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d65f0abbd9e144aeae8350ed02aae4b0
- **270.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5416; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 23 times through 275.2s; refs: 95a4d261d4904727bf578d1f32a5ba4c, b1fd794a26ff4f89a944cdee41bc5597, 9c1376dd0b3b44f59c99d63979f54cc1, +20 trace refs
- **271.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c9ea6862dbf1448ebed7370ae53608c1
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s", "x"], "x": 800, "y": 700}, {"buttons": [], "durat; visual=unclear; refs: 18ba6bfa88e84de5b551860f65fb8e7c
- **275.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s", "x"], "mouse_endpoint": [800, 700], "release_at_end": false, "st; refs: 615dc60c251b411ab6e2eb035134890c
- **275.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 484bc923c14848488aab02f31c1c9b25
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: af4681984ad844528ae5975b7a48579c
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 700}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 278.4s; refs: 47ffc927c1814a84aa9a9327a9bfce79, ba9dd9c7c6cb4cee852d0e28a08b4e7f, fcaa77f6ef8e47a69037192e9b2d7e2b, +3 trace refs
- **277.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ca5e2cd0ad4e46099560cd792f639bb7
- **277.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 584a4cb7be694a39b29a31d964ca8314
- **279.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15a3538e4e35463d98efc48c02e7bdc0
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 700}, {"buttons": [], "duration_m; visual=unclear; refs: c819c00c1bea4837bff04158786dd6c7
- **279.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80f0635c66ca4e208af2995035b15079
- **279.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f990788f8f284580bd7d145ed3c7636a
- **280.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5608; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 700}, {"buttons": ["left"],; visual=unclear; refs: 4f2f79f1edb84c91992888623c7ba96e
- **280.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8da4f3da5d5c46429293f93bc371457a
- **280.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5612; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; refs: 712fdbe05aeb4e1f827999bbce76a124
- **280.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: 6b56602293584166bbbd85fb89528cb0
- **280.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 24fdc830e4dc4c148f526db856d8f082
- **280.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5616; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 281.0s; refs: 33902f07e5ae40278546bd2093e8e8ed, ec177efa719643518f364b7cfbce302a
- **281.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c4f2fe9f1e3f46db8ac6587d241dea5e
- **281.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1410d3bf1ef4aa897efbc698cd83348
- **281.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5624; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 22 times through 285.4s; refs: aee08affc8804a6383aff7ef9f784f31, 966038e519fd4422b32f7aa2c06cc868, 04834c9fc70f4b10894de354a921bd58, +19 trace refs
- **281.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d7fab33876f943098f680cb16c43e037
- **286.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["w"], "release_at_end": false, "start_frame": 5720, "steps": [{; refs: 6b09f0580ff74fce9e0686afa39aaf15
- **286.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e4dc9a7694434dbd9fe2d3108acb71ed
- **286.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5720; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; repeated 3 times through 287.2s; refs: eb4e14570985496587c61f1d581224f6, 0b13223e2aae40e897b6ddbd10ddf0b2, 104354615635424889bed2ccd08ad650
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cad9352e45ed44389fccbf882a22a1d1
- **286.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 693bb500593f4d32925cbc1aebe59ee0
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a3c5145e8281408d8b2fadd1436a0398
- **287.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 34cd9b53651c4677be92dfbb8b90a0df
- **287.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b7cad4f9b654d19bb1ff3f150d67be9
- **287.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c3899acc82444b90ba6d1358fef91402
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5756; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; refs: 39efd548509a444786b8010d95002bf7
- **288.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e975f044469b4d06810fc4156a0e813d
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5760; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": ["left"], "d; visual=unclear; repeated 3 times through 289.2s; refs: 8ec2080421d54d529214e8cc26ef4831, f2ff5a638ebd43db95227d4a695def22, b30d99aeaac243c5b17f2e48b213b65f
- **289.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1282e85e30894aa78426507a0bc9710d
- **289.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8af6ae78b2f4c329323ffa8ab437677
- **289.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7b67fa95c14e4fc0b9d1690ce1ebe729
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5796; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; repeated 2 times through 290.4s; refs: 27b7008539484145abca64323deeb150, 659c051202d44c5b9e914b033f48a6c3
- **290.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9054f43d561146f380be3a8b562225ea
- **290.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a56c9e25b58c421698fee0f677135903
- **290.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0bca08068b8472f8947f4ee64164cb5
- **290.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5812; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; refs: 228e430c4a3646b198bc542d604d9bdb
- **290.80s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: a809aae5fcea427c9349ee4d107dc9b7
- **290.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5502058101d242adb671a4288c038c42
- **290.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5816; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4eb52e25523402a94b9e875073cfd72
- **291.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e77c1c47da0b4111ba7d14072f974cf6
- **291.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5820; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 295.4s; refs: 9d262a2c943b41faa358e5fd81c2c1fd, c6dadec8abfa42cd9bbc2719f8de4c24, 5701a5a126a6419d9442db93e090212c, +20 trace refs
- **291.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 96e9882256a64ea0a37a7ed38f7f2d9f
- **296.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 5920, "steps": [{; refs: 4aa2501b88014dbda86d8c02dff1de84
- **296.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 42578d7a58454ec8bb721afdc89b571b
- **296.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5920; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; refs: 065f9cd4d5c14f739d5228cf2dea3911
- **296.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1ef7ef9919c4d84b007470450b05684
- **296.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 757b099bfbee44d4aae8b481c3412852
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5932; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; refs: af35d3ade4dc41adb361088879c644e2
- **296.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4130b208bfde47b8af5e808c224269e5
- **297.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 319d15fcadda43e4929252c68441b6b2
- **297.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5944; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 297.4s; refs: 6a15b27164b1405aa25f853edd83812f, e0364d32d2bb42a08bf7ca381fc0c50e
- **297.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e18f4117a974748ab099e21d8b5fe0a
- **298.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e036f1661d954a99b464b1a93c4afd5f
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5980; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 812, "y": 622}, {"buttons": ["left"], "d; visual=unclear; refs: 1b87a459ff964beab4a15999c6bb906b
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4f053cdc9814d7398d6d0d04065014a
- **299.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 819, "y": 616}, {"buttons": ["left"], "d; visual=unclear; refs: b640dea9a0754e6ca9d82e887511d3e2
- **304.07s | G4** Inputs released during interruption; refs: b57560461e40437da1530e8ba1011503

### blarglike — lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: e527c882cd5f498791af8d046307b262
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38fb7aaf252f49b79d841aa58b0129a0
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2cf3a454fd17444d8844724982583e04
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:16; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: eec8cd4890f14ef1880848342cfa0ea0
- **1.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3a765f2389714f7bafd4dcf512f052e7
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bf7ddcd8a0e347d5943ce1c18a85942f
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 1.4s; refs: b0c88362990248d9abd1786c29746326, 9b92801aad694a7e889803daff04c9d8, 3336878927864cbb80be7a4bebaf345f
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b7c2caa48f443cf9e2b2787f3be61a2
- **1.60s | G2** Lifecycle title->active; obs=gga-1:blarglike:32; state="active"; refs: 6f5fcc33fd214a86a40bb9cdb42b722e
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 4.4s; refs: f6c8752f39e444f496a2b09d525de6c1, 0f00b5aadea74b6aa6d6079894479f12, cce0fc0fdd1f4fea908a4257e4877871, +5 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9a009cc344fe4041b885d741c0d5c804
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 6af21e8be8054e069c18ba1badfce24a
- **5.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c6da8ed90d114644bc4380941462ab7c
- **5.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7fe984201afe478d90ed84b04e81483f
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e32d4aa455c9464d9c42492a11b30172
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f417913fc0c4e968ac693043b0eb2e1
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.4s; refs: 26f1344080954d5bac5782625f44de6f, ff851302e416439db55d44fa86a14662
- **5.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 538efb96e0074c1483ec36645814d558
- **5.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9bb431cf4afe45b0bbd31c8253e9b8d1
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.8s; refs: 39bca983edae499e8f7289bde318ad94, e781b5fc969346f9a2245daef31b4941
- **5.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9d7fd157e54549d5826d30b39a4ac89e
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 9.6s; refs: 615642c31fde4576976131bd1bb70444, 680b082ace8444359c73039a5b6dd587, 022f478e7d0e41648d6b52b9ac6eccab, +16 trace refs
- **6.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1ea8b68b7df749668e31e1af7648e89a
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 11.4s; refs: 1ce3e14648dc4937b0272aec1b858442, 014f4276ef7242498dafe6c7c9952b2d, c332022a0e7e4695a82b47274ae49c60, +2 trace refs
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0c1928bd5cfc4a789a811269f149eca9
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 14.8s; refs: 06b8397279764e4baa4902538ab19423, e028d338c626426a8e8ce25e084d16ce, 9a7feddc7e6c4721aa339a5b8e4c79a2, +2 trace refs
- **13.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: f9845755df83416ebe3eba27b5b3e488
- **14.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 48fc02d1476b4f09b11586b49c58176a
- **15.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c2576aa3ab744bdadae7b0c6c948d82
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 7c53c01710854efbbdf8a6130906d11f
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 88074990a72541b2a2bc2a537ccfdbb0
- **15.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5d98c804c8dc42318c5fc431b2fb4d6f
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 221fbf0bb7514ae8b98714ce9b20deb8
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db4bd8ee07f742068d7de1e8d49ecf39
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.8s; refs: 6e47681097e542a4be56b82c3159c5ea, 6321b569d56049dd86ca3120a5fe2e43, 9338d658f2df4e83acf93fe178862353, +20 trace refs
- **15.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b6f81f48f1c448288337215f9146fc99
- **20.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 408, "steps": [{"button; refs: d22a0adfd5884b53ac19580151c25ea7
- **20.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cd4aa9e84f2f43899f92d1eade751641
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 9 times through 24.0s; refs: 1601e9e1d9504c30b181bf8c7a294b9d, c08c6c9e0c4b4fc584684859908f9d6b, f1aa389ad27e4fc8991b436a0d0b4f6e, +6 trace refs
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 441a0faaaa52494885ba5bccd81d71d0
- **21.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 31c4f96383284947b5d135fe0bbdd60a
- **21.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b194b5b7b315486faea0726f8cc45241
- **22.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8ee8a8a6a42543e4836f4c45a56936fb
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4382fa2a0b524492bf5c0f65e8cf8e63
- **22.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: db150c7a20704d6297ba586ae65a97a8
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3068e19c27ea4c2f9fc95ceebdd54691
- **24.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fd88ded325d1432aaa63f2529256e260
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: c58b8790eb3d4ed086bbbae4ac90925b
- **25.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e02803c7b586413ab9f27e1e790d0b54
- **25.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 505ff699b9ef42a1bfeeaf9c9440dfc7
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 883c07be7ed04933a4dd557405974179
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a05d1d53359a4354b01d061acd2d6b05
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 26.8s; refs: 7fa9338550c843dfa4b7658c7b55d34c, bb18300801df4cdf92a12abd5451d69c, 4cd26575a4c4444ebec9b78169907609, +5 trace refs
- **25.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 76df006b9578455c8eb5e2cfea3a1e0b
- **27.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:540; state="success"; refs: 7f337026b435429ab265682bcb9a99a1
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 868e4b6f18594355a50a68bdf328fcfc
- **27.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d68050161a434d2fa68a6dbab12516cd
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.0s; refs: 3ae19fbf9bcd40338d2c341a38ea7a54, 74dadef9926541f2b5b812df25d5aaad, eda643052cea49718a1c59c9486e284c, +2 trace refs
- **28.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: d520b04ac5974013bc7d23bb2e834f3c
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 29.8s; refs: 939bc324516e4644b176ed64786396ea, 7ef58a1444c04538a611c2fddc60c085, e2cf749b92d44533bcf6074b71fd6e05, +2 trace refs
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0142de7eaa58485a9f03dd4c5019a2f0
- **28.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:572; state="active"; refs: d97b6f71e3134cbf8c98e9c587d112c1
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 170aef10a0db4930b0a0d8f4d309cf37
- **30.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: bcb1869a36544247b507ca8e0921a962
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 33.4s; refs: 8ec0932a7f9b4b91a54aa0becb5e6a2d, 93c0d4d8816b4b26800a0aaae9a31968, 32e763606cdf4dd6b53ade1a086228f6, +3 trace refs
- **32.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7b4e8ea2b6e542ad91454b6fffe496fa
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9d884bbabbd4a8fa82b794c0c6e7212
- **32.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fab54f4f8cc4402a9b8276136a03f97d
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96c14d3ca11649c9a3542d0d1717597e
- **33.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3057a38e566d4f1cba4828f4476d1fcb
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3be515316e64c668ecd5499204d7ac8
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:672; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: a62ef8f64bcf4f63a31ad2d991d786d0
- **33.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ed4b7285d5c743c29328d9e496febc76
- **33.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a44b08aad545448da31dc01717d9d48b
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 07c020bd589d4db1b9dfdc32b096e4f4
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5cb371dc044d42b49dba3633f8ae0597
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 38.4s; refs: 90e7738eda544f6cb2fbc77ee23214f8, 951c6b2c1ca64bde97b2684dc64369c8, 0ddd5aaacd55454ba141a8e5daf67b2b, +20 trace refs
- **34.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e68a2e7c59e84cbc9bdb85cde008113e
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0061a37781f446db2a50f63206de55a
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 95f4989e0b5841d596bb1011ebfcb322
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3faf103d53c450ca930fc97c430a0ee
- **39.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: bec8e9d8fc5048beb5f722b1e19272fe
- **40.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4e8af51fcb644f728c2d012ab43f64f3
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s", "space"], "x": 800, "y": 500}, {"buttons": [], "d; visual=unclear; refs: 1f442743b51546d1a7354de4e04a6258
- **41.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f0c81f3d9dc41bc895343441fdb1d26
- **41.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e8deb9aeba2e4824b52fac615a6b07f0
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: f0c0421d90be41e6b3a64a7c90277a46
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8efcf9d7a454478097670d94e4d1e6be
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: d41bb731e34d45388e03888b927521b4
- **42.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: bc37e3eedf534992bf9534588cffc711
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 43.2s; refs: ee679678925744fdb5806ff72e31d9c7, 13bf70d61ef84746a3aa5c366b844db9, bd1df96deb784cad84c1cc4cc9dc9ef2
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 52f6511dbc2f41b5b55bceffffb8849c
- **43.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4ea847a8b64b4e529bc7f08dd2cecd7f
- **43.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cf388a81ec594fbeb9a16368a606f601
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8674da6255a740b48fc23f56a5a33e7b
- **44.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f02646e30de048af815585e915fe23f2
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 45.0s; refs: 6a76a4d5bebd4ba0bda84843f9b09a16, 8320393c212d472cb40b1c7da9cd6a8a, a90aec0230b7452e864993383b4f305f, +3 trace refs
- **44.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 56324fdb946147209277adda9b9f434e
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 47.2s; refs: aaa2b85deda64719aee392b8ef8dc365, e4a0d56f4b9d40628fa4a8c4cd3094bf, ed98a7211f594e6e8abd0b5c181c3a46, +3 trace refs
- **45.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 365fae57b3414cc5bc2b1a188ecc3b40
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0421c9dabbac40e6bba6b921efa8e056
- **48.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [800, 500], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 57b7a6aa660a48dd96d5c747bf0b09aa
- **48.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 624b7d7b48f34507825bcd7fedee142e
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1173e1cd4214638b1c2988968e95a1e
- **49.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 43dc9df2274147ea8675fa8f5fde8dd3
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbf4c3d3ac7245f1b5eeceb8bc57abfa
- **50.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 13cb94d1df90453b97ecaae32d3fdfe6
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 014dcce72ee14bb2bec54b69de67dee9
- **50.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d1733673c284bbea6e4efa5cb03bdfa
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: dce15f43f0c34ec1a244a032d74b8dc9
- **50.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 519ca16a4eaf455aaecb75dda903fd1b
- **50.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2349b84694ea4063ba678250d43fab50
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aba2bd6a669a4c249d26757a7a964239
- **50.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95aa095f15cc40338310c104dd683ff6
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 55.0s; refs: ce057084c0174afab1fd1de846da8a18, 7e2f50f7a8fd4a5d95636f18af7bb388, 7e79300eec6445fea7fcf80108401a58, +20 trace refs
- **50.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 82a22cb4df534b72b5a31aee0628ec50
- **55.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: ac24d158419e42179eef82d8783ec071
- **55.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: e738bd734d144f92be4e5d46dd36df1a
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d43d68e42367444b8d04baea96eeded5
- **56.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebbb4eca38414b4784691143c5efa8e0
- **56.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1120; state="success"; refs: e1383fb7e5084235854cc6d5fa6e83be
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: da3f9363afc740029f852270bb42edad
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1124; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 1219 times through 299.8s; refs: 99979e1725ba463ca1dd1929c13ae8f0, 3540c98df35a44d7909786fd9d2d29cc, 80b206cbe3824e14a844f1b5b7a361dc, +1216 trace refs
- **56.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6752206402d47259f133a927396471a
- **384.41s | G4** Inputs released during interruption; refs: 6b0cbe1bac4d4d94891828748a2b7bc3

### cavebots — lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: 399169b7bfcf4a9c9e66f3a093679f19
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 2.4s; refs: 3f8698119f4544a398cb510c0e07b32c, d481fda486034f3b8f1ac36114441311, c295ec6122384042b5ff88d55aa39c5d, +3 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 95307ac890fc4c0a95471eb29c3c29ca
- **2.80s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:56; state="active"; refs: 473d749d77b74e8495b215546caf203a
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:56; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 7de5c0035ecc4de182f6416cfa517f2a
- **3.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d0d707481de04b3cbbf45f8cc713fc00
- **3.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1559492e1c2f44bd90182f4c45c024e9
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67bf879ca5b2458ea1c95a4a6646abb6
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3902a798afc4223a4d40858b4e56fd5
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fdab1033f6ae477e91630dd98ba6ab9f
- **3.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 68}; refs: 91588f4edc1345b183d37077f8f1b522
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe9f4f3d52b9455d9a4c23a2e0070c68
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bfc25762f49f44b2902e7117a9787575
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c7a373b28364c19bbd2d36d59c3e7f2
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 23b0f16ea41d4cca8f625772aad63fe1
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70338a364a7c41258e871745e37c2177
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7eab3d804edb47148b0337cec274976b
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 982d8d12286d448a896cccafd26175cc
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c04cccaec8684cd1a0bc920dae6cfdf8
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 17e17b12e55d4656bf16386c281267e4
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 65d09a07da7b451f8ffd8d3295614c31
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 912adef11e8745c390802ddef602c814
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:88; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 4.6s; refs: 8d4dc8f05ac6441ea9c9c8b530a8b566, 16d4fb83721c4d4481309412a4e84d7e
- **4.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c7948a452e2248fe9ba54180e3eef3e1
- **4.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e94d867b142d429db8998ea2bf84d9d4
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 7.6s; refs: 30c62e8f722e4eb78e85910e5622b238, b89eeb9df6ea489ea8bcbd61098daff7, 5e4d52871cc845a18ce2c962a4a09f86, +5 trace refs
- **5.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b9a15acc798f46249be81ea1ea5ba1be
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 326}, {"buttons": [], "duration_ms":; visual=unclear; refs: bae587ea8f0842d9b846fe68dd2391fb
- **9.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f0e217f98184c79b5878ee38e24abee
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 10.0s; refs: 9ff89dcfa5544a0ab13510c6ffeacc52, ffc4d33943814ccdac91314390390a11
- **10.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 200}; refs: e3c87de2607844e9a43227c9606cd31c
- **10.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 62ebaa4ed552431b8b7a3fed04fefd47
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8dfc6f9758864e5e8307e351d0b733e9
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 644, "y": 255}, {"buttons": [], "duration_ms":; visual=unclear; refs: 854c68f159c9413f838712b90d5f0429
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 254}, {"buttons": [], "duration_ms":; visual=unclear; refs: 198917453547451980bb5b6e0633484c
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 254}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 13.4s; refs: 0d165f031e674b1985a9878c246e3516, b8ba0d62e14b495ca2838b5a3661bd9f, 25734177648744ceb3c811706b4840d8, +4 trace refs
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 262}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ccb849176c5436fa4b22d3e9ce8e0bc
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 262}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 14.6s; refs: 37a4fc3751294f9e9dc9a4ab5872db3b, b42e6a6f9e1746cbbbbbb64434208414
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:308; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 84c40502ebad45d7bdea2fa0266b43bb
- **15.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 81f6235400fa4288a8418ad48aafdc26
- **15.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7e0f7256a247410ca4add38c76195be3
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14ab2aec98eb43d993ffb05d3fcebce6
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 19daa94d9133497f88e6a27ce8b5e29f
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 12fae3b96c6548bda7a2454ead02342a
- **16.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 320}; refs: 69d6bd5f737942c286c4df011f228edf
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6576b5cf819a49ce8deb946f05d6149a
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4672f8263f1485cb0ec1801c37a5e94
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45f744a6c93f499aa454de0630c415c1
- **16.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 262}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 17.8s; refs: f9185966eacd430a9276b2182b44f167, 65f9375fbeb54244b9e6ed7c06c2a605, c96988147d7445938e4e8a2443a8aade, +1 trace refs
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5c3bca62a768463da229f5c9d9479f1d
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 281}, {"buttons": [], "duration_ms":; visual=unclear; refs: e903d1455e664fd0886c3544124a2115
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; refs: e44bc321b9e844c996642549accd0ff4
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32a9d93d165d4c1c93c25e10f7630714
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e72f1c9aa274dcdb316d1359fff16d0
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ca7503f0d6b4480a42d14020f7824fa
- **20.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfa2fdff09ea47a4acbdd6725bd5b343
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 665, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c5691d7653d4691877d843785704653
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:424; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d51ccf0b29e343cab2e1a556438cf5c3
- **21.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3e9137056e524ce4b876716eccd9e746
- **21.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c3dccbd5f0b0454f8ef0831440222044
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb6adb5997d14c438323a29e9f69da1d
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e288f3cbc5104f09ac16c414ba093aa4
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a12f7f15e9c64a0aa5d3249f05aa9f45
- **21.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 436}; refs: 81d003cf2de348768d2138e6c3801d8d
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2ff2cce43aa432b960db7f0bfeb8699
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba5790ba5c1747e4aca37ce6c8f6fd5d
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7d1fe25a97d0496cad1eebd55248b102
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: aa77386d088a402e8de546585479c70e
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aed5953f27ec418a9aa4f729615b2064
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 651842ea192846ed893fb47e340f995e
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c29b2e0256e6444581ba9ba563f364a2
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: e97cddde0d634cf4b74077c2c24ad32e
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c7f7a17a416f4caea374cb0f10952d93
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d472dec99d864d2d813838b6132fa6ec
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8e09e2aee3443acb487aa37e1a87003
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:456; action={"params": {"hold_ms": 50, "key": "e"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 23.0s; refs: 9e5d09937bd549d9a12615c2dc89ff1c, b29da18597544809950c03a12f7177ec
- **23.00s | G4** Physical input dispatched: e; action={"action": "press_key", "duration": 0.05, "key": "e"}; refs: af46736f971c4273b330fcc5f2e4c74e
- **23.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a308de59f684317a373f5e93d10d9a1
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 53c8de379c124bf5b406fd2f31b919f5
- **23.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["e"], "start_frame": 468}; refs: 70e90d64aff741639364620728d29d6a
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7006aab832374965a986e78a248a49f7
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b39201b34f4d4967a7d518db87f3e88e
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 09a4b3ae46c04f3cadd4d35d1bbc961e
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: d3d8978caff44ca9908485bcae8ce3b3
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cba33e6bb964fd4921b5db4f1377331
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0cf868b84bdc4f78b6e6a1228a0f5417
- **24.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82e8bb880ac74297ac580a6dbc2d42c4
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f1b3c70d7546488fb00d6d8a9670fdc7
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0c794382ed740df9aaeca0da8eccc6e
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 352a401bb12c495d869a6f1dd2b45d47
- **24.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2936e8cb0d5427c84400746c8dbc7b1
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:488; action={"params": {"hold_ms": 50, "key": "q"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 24.6s; refs: a6b77b55963e411f876df0ec1d45a1c2, a9cdb8c6f81e47e48adcd61f11572ff7
- **24.60s | G4** Physical input dispatched: q; action={"action": "press_key", "duration": 0.05, "key": "q"}; refs: 25f40727775945aaa7b09f305a23d2fd
- **24.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2fd43c43ee75475d82953319a819bd70
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: aa25885f244846a79b00fafa34ac0b6e
- **25.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["q"], "start_frame": 500}; refs: e5968a40d9d147e895d867c345658e14
- **25.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47cb7d598a23431e9b1af8e9a34d4493
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 67a272fd25b64702a25c4608d23a8e06
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 486444ca32b741189c33de0c3a8128cd
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ae7dbadb433a4b47b7433fbb95ae3b52
- **25.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79c199b2c49d465d8d4f6296e058184c
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8246f4c6e3a4182a276694d4aeefa53
- **25.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a590fdb9a463436cb1a25e6ff2f72e33
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 1e121735f9fc448498c968db593e3eab
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18403400256545778243a068ac358bca
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 273db5dfa59046fa9c78908afe982eaa
- **26.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a537f072f3a04e56b77cf8f3679e236f
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:520; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 5ad04b73f53e49df81548e5f85985595
- **26.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 71c39749c67c401a9ee972c064dcab13
- **26.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5aa69154fd0840bf9745d2ead96c7c36
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4ddf8a076964949974e5bd885c38951
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e768dc7f67a74b8b84e1ff517caead79
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: b704e26b1d9b45b79bbd07fd073efb66
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1110bf66c854a5e9bfa8a7458b8910d
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 686, "y": 316}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04cadc8b069741c1a4ae46693f724a7d
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ee4f00ed7f44d55b77a79b316023881
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9594ee284e40411cb02629089f7e686b
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57edc26f218f41a0800774ea5ef9ed16
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 341}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5f451ef8da24d7cbfd1eb2f7fb0969c
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 699, "y": 349}, {"buttons": [], "duration_ms":; visual=unclear; refs: 798c713e241349d49bedf25839878b40
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7089591af5084ae08721918ced1f7167
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 31.6s; refs: 1043863e5bba43eca1e1a2bf33a383ca, 83d65b5951114afb8b25bae385586477
- **31.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["r"], "start_frame": 632}; refs: 65d466afbe994fefbeed59682d678e5e
- **31.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: e837bc5dd2f74d06afaf0955ff479c01
- **31.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ddf3c79c0364d1fbbdc5a46b00ffea6
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:636; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c2c68fe76174ad9a3a0f5ccb9b40fe0
- **32.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 149daeec051a42778fe40c2953323643
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b9cd81a693814cb48369bb7cee1418b3
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 440251ea0c2d43009624b3767ae45949
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03c2bc46f4ef43e9b43a8368273c09c1
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc06718fd39f4970a4f07aa1f5fbb885
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:648; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 32.6s; refs: a30778aa7a4e4b64991a301ac9d2fbbd, 80f68fa57cb44723905504e0e5dd0576
- **32.60s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 93e6c1d605cb47df81d9b8982ea54621
- **32.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5b67141d57d840b7a62847019c5bcb25
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 84dc30b8291047528c82b93d5a8f3a1a
- **33.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 660}; refs: 0d74e24e69ba4221961c1fdd1e757db2
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d8564842b7043c98ceb4e22efeffceb
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dd623b459e64f878845bd2d2724c0fe
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95908caccb7a4bd7bb4effb3838e1bf0
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5fa3f26924c34626a2a0f7b41ac7d849
- **33.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7959681698e447983418cf400fa5b94
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a2ce78981d6f44faa969edb3e67bbc63
- **33.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdb4a392d3c14f6492000032fb988223
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 0f74dde3e82d4e6b8206c4169e765342
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b249a3af4ea440498ee2e55de613d7be
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19f034a3fdf74157ba5e9ba15ccd458d
- **34.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ed839d0a7d534250a386729de34efc39
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:680; action={"params": {"button": "left", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 34.2s; refs: eca2d03f98114c7482416757794fb463, 37d35e812b384619a101101eb9ef2eb0
- **34.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: d861c513826a487db2f25cb23ade403f
- **34.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4389a37bbcb24fa6b129ef183e5e8532
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:688; action={"params": {"button": "left", "x": 800, "y": 338}, "tool": "click"}; visual=unclear; repeated 2 times through 34.6s; refs: c54c76526cc141f2be0ae2164c8f1ebd, 8c439eb7ed73470ba1346c2ece9dcc75
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:696; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 2 times through 35.0s; refs: 0c675b7ccf6543468ea811f760e8afc5, 032c440977354ce5b34e00202959f48c
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:704; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; repeated 2 times through 35.4s; refs: d4bf3cfbc75a40ce9d694033735c1946, 7f290cb78d6643a8adf0a6469d205b0a
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:712; action={"params": {"button": "left", "x": 800, "y": 765}, "tool": "click"}; visual=unclear; repeated 2 times through 35.8s; refs: 89da6dc86de54de186f3e32d98f256ee, 0c536d464cb34c3ca9433c573c2e26c5
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:720; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 450, "y2": 450}, "tool": "drag"}; visual=unclear; repeated 2 times through 36.2s; refs: 85dd58f4832f4db99cbf32dbf9d2a30a, 0510a1e82cef46b9be62dbd0c35024d9
- **36.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 450.0}; refs: 2ee38aa6e87d45508ea59298e82e82f9
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4f41f20953f43a28f750e5be96d3cd7
- **36.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d832103419d3453ea60a3b289e6615e9
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 448}, {"buttons": [], "duration_ms":; visual=unclear; refs: bed7649c93c443ae886da054f91caf86
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53efb3379ddf475786c4b585e0931736
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6c73eaf08394c569d653726026f0f9c
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: cff99679e4774a5d845a2fb74a819141
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfa2e68fe52444b9a05f74e388156872
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab351fa8f4024b4bb0c4f9d66b237259
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: a85ab0efcb0d4bde8a7d55322f467a69
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea3cff16845e4b3f92148c2524377d30
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:828; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 2 times through 41.6s; refs: 85bfdf0afe5b4eb48a44da9379b25c0c, 27b7b3c168f24d9681e9dae6dc122c32
- **41.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: 65e2c82614ac4378bca0f7ba3b36e0fc
- **41.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 61c39974a20a453ba27561b7d9276bf1
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:836; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 2 times through 42.0s; refs: d3d8b742211d4068be6098cfe193b461, b76064797901419e94b1d82bd1556eaf
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:844; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 2 times through 42.4s; refs: 98f5ee04a3df474ab4d6e76753c1c66f, 0765aed74838479884ddfb8d4b553c66
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:852; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 2 times through 42.8s; refs: 76797e2533bf4ef8a3a6c30630be0809, 04996bf682f44b6bac298e737561f154
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:860; action={"params": {"button": "right", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 43.2s; refs: 715f5b99910c4da2bb134a72253c41e5, 2da0517ad7b64312beff26d39dc084ef
- **43.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: ff968e8b93ec49da81678bd9047fbbdf
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:868; action={"params": {"x": 800, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 43.6s; refs: 9d41f6b601f5475fb4d816e91d6bed2b, 7c84634f9c264badb1325d1f02aa7910
- **43.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 28d34e877dfb4f3abd1d6cbdd9b46858
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:876; action={"params": {"x": 400, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.0s; refs: 013178680b4b416eac5fd4dfccf09427, 1143cf36e8564fb08f3572aaa89d3c01
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:884; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.4s; refs: be594fb022e945aab122949b23ee2ba1, 4ce02a4c9031455fa90e4d1306ebf886
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:892; action={"params": {"x": 800, "y": 225}, "tool": "move"}; visual=unclear; repeated 2 times through 44.8s; refs: 21a120c8009f4d7d8300f2882a65abc1, c1202059d4c44ef9a3e22db592cec95e
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:900; action={"params": {"x": 800, "y": 675}, "tool": "move"}; visual=unclear; repeated 7 times through 46.2s; refs: f624f281a0d54b51b6a559892ac72576, 4c8cf3cc5c714b22aa8eb8954b2a3bcf, 18c64fe17e4a4b0b87e692729fd6f3fc, +4 trace refs
- **46.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 186fc628ca9e406390ca12dd12331d49
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b25fbf346ee748f9b959907fcf7642cb
- **46.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 666}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b00f6cf8f064b7894195c6fb0eefdc3
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 650}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b0b4609b3e94e6e8c616f4728cda8ee
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: 854b4949c7de4dbd8278bdfc70d950fe
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: 347a15da8d9f49afb295b415a26493fa
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: e130e745ab0d417eac7f120332745f4b
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 604}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cbd7cb42c894761bf7bf249829ef529
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 598}, {"buttons": [], "duration_ms":; visual=unclear; refs: 05d54ee2269941c2a312199949453efd
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: a78fb41f8dbb4e0094f55966e40e227b
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 582}, {"buttons": [], "duration_ms":; visual=unclear; refs: 669d1a625d8e41589a47bbf0d17a368a
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1028; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 56.2s; refs: 8f642ed25b4b4d2e973d24cdf9cff72a, f8f9342f7b2e455496bd4cea03a17e5a, ba761ed67b184bd3b9b9bf1e113362d3, +22 trace refs
- **51.60s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: d07206cb486a4c7e808db4965b6b4f5f
- **51.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e059fdb4dbc64be68feb43420555c35b
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02409197d3994eafb36af0c0bea16292
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82ac476aa7834ff69e7ba5ab41596e20
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c5429a2951049a6beebc3eef84fe004
- **58.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 59.0s; refs: d07f6fe305b848a9838fb6098ba07dc1, e1c890ef11204d18889564aa9d507f7f, 2c2083ba166b43129edfe5f32794d309
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: b08ad8dce5f847a083cb49cd440f804a
- **60.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: de4caba8f3c540d9a5793004dc829522
- **60.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [700, 514], "release_at_end": false, "star; refs: 3001fa6b6ac749c09ec558a37319ee7a
- **60.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1e13961c55494f88a7fb2dfe4b28bbc9
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1216; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 725, "y": 518}, {"buttons": ["left"], "d; visual=unclear; refs: 7682c67a9ec2446ab110cf31d828c88e
- **61.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4636b2b5ed6f43d080bedf1df51f327e
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: d81c62bf87c04c41bca8a393f7330417
- **61.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1228; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 3696041a71f74e9f9c7ca7ab56c6ee5d
- **61.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 1232}; refs: 42b72c14dbb947d5b1d7d5ece86e123f
- **61.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dc346e729a64537a64cfbf164930a2e
- **61.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17d5891472894f898b91f25256d80d24
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 64.2s; refs: 26813eb95bb0432d8f614225a79405f3, 9d4fa554441d4555a65a19bfe1b87122, 28e96b80c90340e2bef3a9fafb47a33f, +4 trace refs
- **62.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bd9a326318424f37b815ab14d7fe1782
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 721, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e3775d6ec264f5fba228299258cfac3
- **65.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [707, 513], "release_at_end": false, "star; refs: 93efa6fdb2a543fdbf61834ead5b96dd
- **66.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ffe615cdc57d4fd69a471c95d645b37a
- **66.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1324; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 713, "y": 515}, {"buttons": [], "duratio; visual=unclear; refs: ff0ae11f5c344446ac840d0c4284ba2d
- **66.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca2556d8c96a4f24bf9f04ee4c30fc2d
- **66.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: d55ca77a93d24609ada20c7ce9b0632f
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 67.0s; refs: edccaa830dc34eacac40766b4111b681, 5c7c42d4015b4b8aba9f1d411e409171
- **67.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1340}; refs: 4a6cceea6cee409d8c286f0659aad8c5
- **67.00s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 22e3a3704ce84e70b65921630c01c079
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2283ba26d9f94151b880e6e376d848f6
- **67.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 1352, "steps": [{"bu; refs: 216615c1a3ef41fda37bba364f23dc31
- **67.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 47a4f42074ab4192a4866fc71fbaf11b
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1352; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 677, "y": 507}, {"buttons": ["left"], "d; visual=unclear; refs: f1cae583f8e84f35835a5e7d73d5880c
- **67.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c791b4fb4dbb4128a528e48e068d0d9b
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 672, "y": 507}, {"buttons": [], "duration_ms":; visual=unclear; refs: d8c81fb391154a84932b528d4967d77c
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 905811711ece4d629b8ab7674bc334fd
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce670319b8944406ab5e1e3c45b136af
- **69.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [636, 501], "release_at_end": false, "star; refs: fc1738cd3f774773a22d9d59007fdb12
- **69.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c10bfd9447224ca69fdff7e0eb990ba6
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 497}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf03c5b5e32041018e2d3f984b31df77
- **70.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7285f31c39164cb2a5e12b0159f09f70
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: 587c4a61ec71408fa30ff7944b9ba0e7
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 645, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: d73b1fb6ef554947831aa66d1bad1d37
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50a09bad63a1441db25d3d424d1dd9d1
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: af3e71873354495ead3586a5ff59ded0
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1448; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 25 times through 77.2s; refs: 22b7ed876d284416b48deafa3f7d9a98, 20429454e69148ff91a3363f860ce23c, 7a4a955e0a7b45ffbbb5e79138efd6f5, +22 trace refs
- **72.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: e73e34f937ff495fb0fdd35ab831cebf
- **72.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 067912d9189d41eb95b10f6105419eb7
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cb83e9aa94741c58780e2bced456cbe
- **77.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 504eeeb640a245458bd6b34874b1fc59
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 367}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72d9bee4b5d4420d8e5a686a7f752dec
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e318c29c9194177ab4bf11cc19b417c
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: 249c2804b8fd42a79123d4c8aa7eb1f2
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 397}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1be7e4c16b3746ff92df5c4938560a8b
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe53687166fc467fa29c739290ce4adb
- **81.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 390}, {"buttons": [], "duration_ms":; visual=unclear; refs: 622b91639985421abde906d96b4c8f30
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba2e5408b73a4283b8ce93fc935db4fb
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1d4ec0cea1d46c0af13d3cdfbe9b21f
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1652; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; refs: 4a7e67edfed74e2e8d69b4f16b954b20
- **82.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 765.0}; refs: 48d0d91024084cbdafae8c8ac51c9379
- **82.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e313a647f3324fb190ed61c1b22f031f
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc5aed0c24db4c5ea0f492bd0067ff52
- **83.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c254112368745fb9e6aa7c519e2e010
- **83.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1660; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 23 times through 87.4s; refs: 058157e78a7e49eb9de600c075999368, dedba4d56d4a49d699b2af42b8ab760e, d8ec2d47efb8433783a598808959dd44, +20 trace refs
- **83.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c2cb4967ae2047579a31da194347e52f
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 743}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89847e726f24406992815a8ff3f4ce64
- **88.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3c1de6705d794249a6e95e890bb21a3b
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 792, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae26d55cf45f4748b8f3663f9dd1129a
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 739}, {"buttons": [], "duration_ms":; visual=unclear; refs: e297271ce6bf412aa883efbe115f00af
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 735}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60df4ef8c6a9425081f954f2a1cf06d0
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 735}, {"buttons": [], "duration_ms":; visual=unclear; refs: 019400cecc7e479497514bd0bda11a07
- **90.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 785, "y": 730}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d3384d9d03c4f1682c5dee61602fd5b
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 730}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f0cbdf8cf494520acc94b32dcf6bb78
- **90.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 769, "y": 725}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76a820fb9e9747e38da6e6fc9784913c
- **91.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: da12d3f57e8548e2b2d5548330e444a4
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: 98e4202b2c924050a8fbeab00d62cd16
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c7955ed7b8a4d50b9823738fef546f2
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1852; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; refs: b2d6e19c3794420a8dc4f37b6ec0af10
- **92.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 630.0}; refs: e8781ba90811410e81f487cf2efa8fee
- **92.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d710a0398f8048afb4c957c91f6cea39
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fa97b862f1e4a88ae268924413f5f28
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60df5d14d43c4ac4ac7b9df89fe7e5f4
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1860; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; repeated 23 times through 97.4s; refs: a90538f3cdc8470d8263af6de8b614c8, cecf0d1e5e364047a007f469c016a7e8, 0f7ee77beb3a44c2b826873fa55ce714, +20 trace refs
- **93.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5bcab42e8db444c7989f235ab39fe139
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 624}, {"buttons": [], "duration_ms":; visual=unclear; refs: b19f1aed4eda4e3988bce0644eaab1dc
- **98.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2494d31bce2b495fbf597ba3d2a8f604
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c1123b3c33547dd801c41b112af20e2
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: fcee2e543b6a4bcabe6c6c8f324f6e95
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 604}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6f8930a41ec4898adf306250bbefb5e
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 602}, {"buttons": [], "duration_ms":; visual=unclear; refs: 116d4a5bd9cd4180a8865cd0d2293dfa
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9260c1f7fd794e38afafb854ec14e45d
- **101.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d1bc400fc88456dbedc5c7b35e3888e
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a435b3395504234b67ffa70a2950134
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 705, "y": 576}, {"buttons": [], "duration_ms":; visual=unclear; refs: 97186716523e4e3eb938625c868036a8
- **102.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2056; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 11 times through 104.8s; refs: 398a86e08f2c4f80891cbd2327829a97, 5be95845d48b4468bc11f1ece62784f3, 2265716dfb154f9887109412be1d0a76, +8 trace refs
- **103.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 562.5}; refs: 8aca7ceb6d0f4b00a1f7f5fa61aec47e
- **103.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 78129574ee494699b50a0870a21111e6
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40766751c2e74d3fbd0255b54db60a19
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 076923b4ac6846f4ba826869168aef14
- **105.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8336bc4c76df4365b73366062052ba55
- **105.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 803, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5967560cca054782b7f6e6d255ca70c0
- **106.20s | G2** Lifecycle active->title; obs=gga-1:cavebots:2124; state="title"; refs: c2e5a4219a694960a25c0dfb9f206277
- **106.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2124; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 17d97cc48ac243ac9a35d5a59b5007a9
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2128; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 111.0s; refs: 5f35f07852be4ae49952e84fffe14905, dbef438fe00c4f4fb5338c17c1fb6a58, 6ce27847800048ceba26ad5196613eba, +21 trace refs
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 587}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbd2b7ae0f3e4139aa9ed6f3538e48fe
- **112.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 03031189c12d436688a643d6902240cd
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: eff5dba4320d453781c41c62812ea07e
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31f478d29f6848e79719595ac9bc5ae6
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0cafb19adf9e490aac711c17ed89d1d5
- **114.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [802, 525], "release_at_end": false, "star; refs: f2ff7f4026bf421f9cac340fe476dcbb
- **114.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2280; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 802, "y": 525}, {"buttons": ["left"], "d; visual=unclear; refs: 7191cc4fc7de48e3a016d7040bf09b8e
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 802, "y": 525}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96205d1443484898bd19a90d7a3cfe71
- **114.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1668117df174f3a92b323647d8cec68
- **115.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79f857097c9d4a40a55eda429721f760
- **115.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e0ad253f73e42b0ac4565fa5accc2c9
- **116.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42422daf337a4362af453abe5840cded
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: b781f63649af4a6d8d63bb898636bb95
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 539}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b95c3afd801466aacbd63fed4ab37e2
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90440a61a1a14e9795ee58f046f5ddaa
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 118.8s; refs: fa7b25b9da634691b6fc4e203e5cda3f, 4fe03f4b3c4146fc9a6494223ef07190
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6aebf9364cf648e5aaad8d143d3284c6
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 713, "y": 339}, {"buttons": [], "duration_ms":; visual=unclear; refs: aef3737cbb084765b5157f902184cf81
- **120.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 681, "y": 295}, {"buttons": [], "duration_ms":; visual=unclear; refs: 91cff3c1e5074305b31281e876ff1252
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 290}, {"buttons": [], "duration_ms":; visual=unclear; refs: a06f3fc0f56c4cc48a95c9cab349fca4
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 301}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39b22183814a4e81b6d473ec9361be33
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc173e97939142b2afbc01a77fe87d64
- **122.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76271ad2404940eb8725dd64c89aa7e6
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 680, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09abd15d0e7c473782a87f5864589d98
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: eea37475c1ae495b8c03a6cf91e17e10
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9df608b689d94d5889e7903d7a45e68b
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2480; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 688, "y": 280}, {"buttons": ["left"], "d; visual=unclear; refs: c6523296b6cb470fbc61e9888b1455ea
- **124.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [688, 280], "release_at_end": false, "star; refs: a8501c6ce3a14ccbbe584d7f7d76be9a
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 281}, {"buttons": [], "duration_ms":; visual=unclear; refs: ec5bbffe2e9d4d6e83cce12bbe7eb423
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 284}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37ca9c44bd7f45ba99d49708a15bdc16
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 279}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3d0d7de378444aeb3dfbca242a90b8a
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 270}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f472de452a24f28b3f7d4a73b7862ce
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 591, "y": 251}, {"buttons": [], "duration_ms":; visual=unclear; refs: 591841136ff0479b824a82e3accd2f54
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 625, "y": 213}, {"buttons": [], "duration_ms":; visual=unclear; refs: 008913ec1e354bf5a21eef64afaef210
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 202}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c18a940b8314d4995e9891ce3a2af73
- **127.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 203}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10719f124edc4460b32880ff2025f725
- **128.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 603, "y": 209}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c2e4c04670b40388cec4d455118a632
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 545, "y": 208}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5ca139a62094e4199c4ac161eab5f67
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1f2ade15b00404fb913653f1190c173
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 546, "y": 216}, {"buttons": [], "duration_ms":; visual=unclear; refs: 934f30b128584e1d90622d5d07d0fa11
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 652, "y": 224}, {"buttons": [], "duration_ms":; visual=unclear; refs: d67ef8c261674451842c2ea7b8323421
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 226}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5b5594066a246b9983499cc15be925c
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 595, "y": 207}, {"buttons": [], "duration_ms":; visual=unclear; refs: c05c009ac95a478c8a0025cd1740362c
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 441, "y": 98}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b2a15c2b03534e94ba67ee988c4f48da
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 489, "y": 67}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 67434667942c4a9aaa366ad8133dcc00
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 469, "y": 42}, {"buttons": [], "duration_ms": ; visual=unclear; refs: de09942f2510434ea1563d5ca68dc5c5
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 449, "y": 38}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ed355db2e0fd44b5b16513ac392e1ccc
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9794ebea819948dd98990f7a3ac7eb74
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 25}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a62bed17b5a446ab916b29fbb73b3d19
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 25}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 30d1a80aa2194bf5ab9fa5592691d17f
- **135.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [445, 25], "release_at_end": false, "start; refs: d87159578a204a63ba1e34ce3aac4768
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 25}, {"buttons": [], "duration_ms": ; visual=unclear; refs: dc61d521c15a42f793c064b86347db30
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 21}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 533402c693a8470eb5964cbf57e82c6b
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 433, "y": 10}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8d2085bfbfe84f539a7b540e444f0dbf
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 432, "y": 10}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 98e888b3e8c14d7c9dac250a3ef1f23f
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 432, "y": 10}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e457e562d1644847bfa40e2a62b5946f
- **137.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [432, 10], "release_at_end": false, "start; refs: 98a46175b9b24b339d628ec190a16c19
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 384, "y": 38}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 48861eda7d694bb08251846afc705e9d
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 340, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9a2d9407e3da41d190f3d4cc68be17e5
- **139.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 80, "y": 322}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7a34f3503f2e4e7784ddb75f9fa97081
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 99, "y": 262}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 53ffbfbbdd4c49eda4d0691afcc9bda2
- **140.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 187, "y": 280}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3dfa2a2e93344fea7939a67ba074f06
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 156, "y": 308}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f919d4420c647cfbb2cf0707c7b9be8
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74a8c0f43d1944afbdd6d3814cf0de86
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 142.2s; refs: 3ddc4e687d894b84a91645b1038fd27f, 34de6b886199493883b1f3a54101cf9a
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2852; action={"params": {"dy": 2, "x": 151, "y": 302}, "tool": "scroll"}; visual=unclear; refs: 43c0632e3a504bf0bf957c22db7952a4
- **143.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [151, 302], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: cb466e0c560145f282ac653226f5fc1f
- **143.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 59f3c7c17a924e5abf8eab062d172a88
- **143.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2860; action={"params": {"dy": -3, "x": 151, "y": 302}, "tool": "scroll"}; visual=unclear; refs: 2eef61920d6b4709bf2886ecf86ce036
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"dy": 2, "x": 151, "y": 302}, "tool": "scroll"}; visual=unclear; refs: 53ff23ebcdbe4245885c2e07a170538a
- **143.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": [], "duration_ms":; visual=unclear; refs: 284dd7f175824d6695a7b41f6ad64266
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82ffe7e9fd674a44bd416df4e83b7976
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": [], "duratio; visual=unclear; refs: f3325fc3020141b981f7b63f3856cee8
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fd505ed8b9c4c56b89a0078c51da2ab
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2904; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 151, "y": 302}, {"buttons": ["right"], ; visual=unclear; refs: e1700e3ba9a040869e024ab405c758b1
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 150, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66fb890f793640bf91452c34bb15b6f8
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 152, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 19ee2e0595df4ef6b59cbac1ea532166
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 148, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed188e3d13e946d6bcc74c3eb0f8d122
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 146, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49519110c0d149dcbf00c4cf72495996
- **148.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 145, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6928b747d5cd427ea5b172f1186c0370
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 147, "y": 290}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0656ddfe6a964a0091bd5a42eea82ee7
- **148.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 163, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96ef1c1433194e399392150efee1c82b
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 169, "y": 285}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5d973ca4c3a4165b572cf8b650e79b4
- **149.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [194, 285], "release_at_end": false, "star; refs: 4b7c7428b091426fb2cbe11ebf26ecdf
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2996; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 169, "y": 285}, {"buttons": [], "duratio; visual=unclear; refs: ffff5c0908f24e7baaa0c619f2c3a2a8
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 171, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: ecd85ccb1a514407ae99a33b460a162f
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 171, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 151.2s; refs: 83b91c24446d4c859e158c01e3f78926, fa6e2652caed42549f2ab3c2a7c267bf
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 171, "y": 274}, {"buttons": ["left"], "duratio; visual=unclear; refs: 4ba62d2b84af4249b7e3eba32393fc73
- **152.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [171, 274], "release_at_end": false, "star; refs: 2e9f7822bb1440bea40d95b0085b9fc1
- **152.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 65076ee0b40a47a5a7574334c1f2ce6a
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3052; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 171, "y": 274}, {"buttons": ["left"], "d; visual=unclear; refs: 4a3e4d7f7ef64af28b702dda529232a7
- **152.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42f94b1748af4764a7ff68b2b4b763c8
- **153.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 177, "y": 254}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50fd40fd672c4fdf94af19f7ca5f17c4
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3076; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 177, "y": 254}, {"buttons": ["left"], "d; visual=unclear; refs: 4e39e33a1b3246e591af24ccb16e4800
- **154.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [177, 254], "release_at_end": false, "star; refs: df67ac75c9c4405aa6f6989c80de414b
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 179, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcd1a8ee49544035afc9f5efcff3c4b2
- **154.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 179, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d2156b31ad54f3e9da63aa7714f65a2
- **155.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 175, "y": 240}, {"buttons": [], "duration_ms":; visual=unclear; refs: 277ef169107840cc936462b834a83bfa
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 173, "y": 240}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc9e39ec23ca476e8e61d61181528164
- **155.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 173, "y": 240}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb5ec4b370f3445f90b0601f5e15f7f6
- **156.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 137, "y": 242}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06cce3bd6d5e4897936a8c33594ae71b
- **156.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 135, "y": 242}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4bd73bffe21b4482897028c9bfe4b049
- **157.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 135, "y": 242}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 157.4s; refs: eddd721dd82342dabaeb074c0728f576, b3372d0975f443a7b064ac94e4229bf3
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 176, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: b22e868d70654af496814deb260d21cd
- **158.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 177, "y": 237}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ffdbcd0d478424b8eb6de4126dfa3b2
- **159.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 133, "y": 233}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70c959a705ec4127a07166019405d660
- **160.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock"], "x": 0, "y": 219}, {"buttons": [], "durat; visual=unclear; refs: d3de49989a6946faa8e3fb1fc75b5426
- **160.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [0, 219], "release_at_end": false, "steps": [{"buttons": [], "duration_ms":; refs: e30869fe6637420f8419dd325ca83f0b
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 219}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 3 times through 161.6s; refs: cecb2734df9e43e49c13838955b2836c, fd560147f0e14d23ad5de226979f5153, ba2c24d07c974ff482729f74cb5e5b0d
- **162.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 18, "y": 214}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a9b42517735f41cfa9cddec00fba905b
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 220}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a4fb01ba4caa414cba0ce5b099b44bb9
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 8, "y": 226}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ad5c6babd296400e9d24aae453d3054f
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 2, "y": 235}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f8db0e0c71b149b1aa301b2511c43a3b
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 2, "y": 204}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 687d972a64b0495ba8d408e1a49bd761
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 18, "y": 188}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ad80918408154d9f9823b75185f3599a
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 17, "y": 188}, {"buttons": ["left"], "duration; visual=unclear; refs: 8d426c16a9fd4b23bcd714997ed90e51
- **165.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [13, 188], "release_at_end": false, "start; refs: 0548007fa2b04230a82b3dcddb3a0df6
- **165.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 11, "y": 200}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 24d9766f20b14557b0ec9733ea46920e
- **165.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 208}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6d45cce94e31437e9643b7ba463b3bfc
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 218}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: cc327cd5d5b7446fbda41ad6622163ed
- **167.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 265}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 14 times through 172.4s; refs: 6e2913daa9bd4c8aad11c36c7a6a9f88, bb7590a383ef4703ac28b047d62eb443, 030b38d941ec4273843de786f2b0b9da, +11 trace refs
- **173.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 217}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: a805987d0abf4210bbfa6d1d5d0b2c00
- **174.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 186}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 7ebd58ec8530434097488884b399495b
- **174.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 16, "y": 162}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3e61a4392720455e89c14a2dd9e95572
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 174}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6781af04590345d9ba859a6122964080
- **175.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 7, "y": 190}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 51d652c41f7c415db65af6dde9373acf
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 52, "y": 235}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ad32345812bf4796a224aa9b2f9fe531
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 17, "y": 254}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 87d2d69cf6aa49b19d4430aa8fa0d1e8
- **176.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 253}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 74a13bdf0c8c4e1b9084846d0eb012c0
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 244}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0d68ce5803e746d291e79b64fcc40f0e
- **177.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 244}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 9 times through 181.2s; refs: 27fe3f622f184d09bf131a6804266274, 9badbc13543f45e080502f69f6cc565e, 0756a18f797743fb999deee4e678f960, +6 trace refs
- **181.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 249}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8c5018fd39434187a63add7bec150dee
- **182.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 250}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f8bdede622664a51868e2bff484e31fd
- **182.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 256}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7fd7e719e560400facb235eae5f40035
- **182.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 260}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 45b86c60dbea4b4bb8fe1be7091055dc
- **183.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 261}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7b863c3815a7492084e0ab6eafc239f5
- **183.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 21, "y": 261}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e12bde2c43f046e19efbb77b322934e3
- **184.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3680; action={"params": {"dy": 1, "x": 21, "y": 261}, "tool": "scroll"}; visual=unclear; refs: ba1e55f970f342cbb4a2309191d8eb69
- **184.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [21, 261], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: d12c69b8197644e4871b40f7675df191
- **184.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fd2e366c1d7f49299de449b01507dd4e
- **185.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 2, "y": 213}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 110fe31c6b394e2d95cb5794495f2860
- **185.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1f1493ac15e644db8b984ea356f4b5b7
- **185.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 224}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 1bde1ecd711947d9970a829bd49c5ac8
- **186.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 149, "y": 243}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0136acf3316349a3b77cd09d96dd29a1
- **186.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 123, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a4d8c72d5c944139b26bd6b00ebd1e6
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3736; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 123, "y": 238}, {"buttons": ["left"], "d; visual=unclear; refs: 201218f9fd604497a23f3030a450df70
- **187.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [123, 238], "release_at_end": false, "star; refs: 02b32178b0854a998ea02efcb55c9752
- **187.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 123, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 187.6s; refs: 2845d13a77ef4fcdb8f56a3590b469a2, dc174408cf0a4b90ab388062a4056f22
- **188.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 123, "y": 238}, {"buttons": ["left"], "duratio; visual=unclear; refs: 6f497e88791c49019f35cc37ef20ccb5
- **188.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [123, 238], "release_at_end": false, "star; refs: d6c17f260df34aeeb17a63aaab22aca7
- **188.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 98, "y": 236}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 7dc345bb34894119887c4b8f7b55aaef
- **189.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 62, "y": 234}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4f9020063f2b4d139f96bd94ec91c38d
- **189.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 226], "release_at_end": false, "start_; refs: c827dddb77c54139ad5b1486004d93c1
- **190.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 858430fe63e6435fbe5fcaae282ec162
- **190.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3800; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 93, "y": 236}, {"buttons": ["left"], "du; visual=unclear; refs: b4a7c312b9e84fa8a6c16efec6701e2c
- **190.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2628092a000d4dd59ebfb0304e59d0af
- **190.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 75eb6a761d174e9eb58f30a2c887e616
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 93, "y": 236}, {"buttons": ["left"], "du; visual=unclear; refs: 5cfdb31c50164428be543dfac62a65da
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f360049ea78c49f58078ddcc854d23b6
- **190.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3816; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 93, "y": 236}, {"buttons": ["left"], "du; visual=unclear; refs: 5b02d3f567994b6ba7b9263bf0bd9597
- **191.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 87, "y": 237}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c346899063574f50a73d80c408c38159
- **192.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 62, "y": 241}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 7 times through 194.8s; refs: a810adc5c2734971a28004cee4f0806f, e3ce892a31304ce68883977ef3e05468, e487637c8503460e96b46e1c541be7c5, +4 trace refs
- **195.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 62, "y": 242}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 146dfbcadd244184bac838541bcf951e
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 62, "y": 246}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 227a9a5296ef4492a9d677a62aadae72
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 64, "y": 246}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5ff59c6501234de3905ab938b614576f
- **197.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 64, "y": 246}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 12 times through 201.4s; refs: b568a85bafb549cfa52b907b5604c03c, 5d2e706766c742aba880fad80e60a8ab, 5bf2f53ccfa64f4ab7d9a1931b6850b5, +9 trace refs
- **202.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 118, "y": 252}, {"buttons": [], "duration_ms":; visual=unclear; refs: de217c0e5a4e476483174edfd134d42a
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 206, "y": 247}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82ee18d3851a478687795d7b56677d53
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 197, "y": 242}, {"buttons": [], "duration_ms":; visual=unclear; refs: 833dadc69f1f45d48c300b86acb563ac
- **203.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 156, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9604a015320b4f989dc4171097e4cec0
- **204.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 155, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e76b592d18b4e5a8e96cd04a4b886bb
- **204.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [151, 238], "release_at_end": false, "star; refs: 61db5f985e474f2aad52c951bf8797e8
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4092; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 155, "y": 238}, {"buttons": ["left"], "d; visual=unclear; refs: bf8d2feb4fd94ccb8d1898d4918f2229
- **205.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 155, "y": 238}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 205.4s; refs: 2d4927f551c3405ea7a2b19db7c52389, 5670a1d85fd24975843cce9b6726563d
- **205.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 55, "y": 220}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 198e0de38df04421af7141e3534818d5
- **206.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 30, "y": 214}, {"buttons": [], "duration_ms": ; visual=unclear; refs: df62154e2dd94eacab5d99e74d978ac2
- **207.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 205}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d2f4477f75344bc089ca112316ea28c2
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 32, "y": 155}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1896d0a138d04225b9cbdd63c34f4647
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 51, "y": 104}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c18b304dd1654d10b6d2123996f3a080
- **208.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 20, "y": 64}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ec192531634c44978895d5a253af7e3d
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 4, "y": 0}, {"buttons": [], "duration_ms": 33,; visual=unclear; refs: b5cc283e69e3479cb3bf776c21876b2a
- **210.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 78, "y": 30}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 92dbdd573a0049e598153e01b5761cee
- **210.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 33, "y": 48}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 5abfc17c5e0843b1abda68671720f213
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 39, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: b22caa2a56d04b49a5ad83a6087ae72c
- **211.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 39, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 1d418c125b73421d85b316d3df0b4389
- **212.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [39, 37], "release_at_end": false, "start_; refs: 41cc99ec8b784b588aa32178f0a11bb0
- **212.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4244; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 39, "y": 37}, {"buttons": ["left"], "dur; visual=unclear; refs: 2e1ef96deac141fb9cd091f38d6d757d
- **212.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 39, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 2 times through 213.0s; refs: 939edf4c0c97442f9c3abfc29ccc0a5e, 4ab2821c6c04401781dff5fee25aa73a
- **213.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 45, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 5d2ca12e21d54678a9b2df2299548e41
- **213.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 45, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: c87b3080a14b4927acc5e3c0fa6fb493
- **214.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 45, "y": 37}, {"buttons": ["left"], "duration_; visual=unclear; refs: 129ce73f54c64ff296014880909e29f0
- **214.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [45, 37], "release_at_end": false, "start_; refs: a1ef589449574297af9708cafbf5377d
- **214.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 45, "y": 37}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6a1a2f75601f44ad8ff2dc41fb209c9b
- **215.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 19, "y": 28}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 5276ea4025bf4245a83faeb4af444f57
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 38, "y": 0}, {"buttons": [], "duration_ms": 33; visual=unclear; refs: 0190081bb7564c84a260332f84459a31
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4340; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 115, "y": 0}, {"buttons": ["left"], "dur; visual=unclear; refs: 543613cd92b94399a7bbbefab35be880
- **217.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [33, 0], "release_at_end": false, "start_f; refs: 029f267160b645cc8d4c5629a91fc5b9
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4344; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 116, "y": 0}, {"buttons": [], "duration_; visual=unclear; refs: ac4b9120d86745e8ad9b388e04981675
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 150, "y": 2}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 02109c316990417982629b51473be07c
- **218.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 205, "y": 3}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 1d1c32ebc1074669ae5bc3e7dd45ec55
- **218.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 269, "y": 4}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d835f350d25c43e9802069baf386595b
- **218.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [587, 8], "release_at_end": false, "start_; refs: a89bcb47ec724c8e82be5e8d59df2da2
- **219.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15cac4a9cb7c4483a5327ace1cdcad64
- **219.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4384; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 243, "y": 4}, {"buttons": ["left"], "dur; visual=unclear; refs: 5fdb4212bc4d4a22999079b3860aeef4
- **219.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f14093b93b77421d9fd0b8d877c8940a
- **219.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3593385a68a74646bf1aa85aa4c79080
- **219.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4396; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 231, "y": 4}, {"buttons": ["left"], "dur; visual=unclear; refs: 33513b2850dc4359af6e736b3fb1f6f9
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e53065ab4a794fdd9ae0cff6c6c56355
- **220.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 240, "y": 4}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 262c6297f5bc408391f55fb763bdf4b9
- **220.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 290, "y": 9}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 8a34db80fbbe4c36bc8be479fc69b743
- **221.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [540, 30], "release_at_end": false, "start; refs: 74b57cb5abf640febfa287ef48ee0059
- **221.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9a3c64fe98a24545bc7b31043d53cd5c
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4428; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 231, "y": 7}, {"buttons": ["left"], "dur; visual=unclear; refs: 269aadde93e74294907880585e1c7eb5
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f8b7da6745a4d4da112a4795d596007
- **222.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f66bf694b82c4e568cb4f39cde571259
- **222.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4440; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 237, "y": 7}, {"buttons": ["left"], "dur; visual=unclear; refs: 67adc0412ca8480fb441e3a6aab751f8
- **222.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 569300164447462fa9653dfe83e5033b
- **222.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 293, "y": 15}, {"buttons": [], "duration_ms": ; visual=unclear; refs: dd5e58978ee1447db1f833cc45944bbe
- **223.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 19901da7b13f47349b0659828396a437
- **223.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4464; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 218, "y": 9}, {"buttons": ["left"], "dur; visual=unclear; refs: 977e4f5b61b04011baaacb9f69af1b0d
- **223.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eefa1377d23d468493b17e5079791e4f
- **223.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 367406d6cf6342a2bb4b40744a2942be
- **223.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4476; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 256, "y": 15}, {"buttons": ["left"], "du; visual=unclear; refs: 9afa0f7f0a7845d4b1150beb0fd5bc50
- **224.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f21eef4e60ab495f94a2b3730010176a
- **225.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4500; action={"params": {"steps": [{"buttons": ["middle"], "duration_ms": 33, "keys": [], "x": 516, "y": 41}, {"buttons": ["middle"],; visual=unclear; refs: 82e6476c8c77488b928a30f57606a954
- **225.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["middle"], "keys": [], "mouse_endpoint": [865, 45], "release_at_end": false, "sta; refs: 79491b04d9184b8fb83b501d6032e967
- **225.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7e42a0697998434a88dfe656d87f8e1e
- **225.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4512; action={"params": {"steps": [{"buttons": ["middle"], "duration_ms": 33, "keys": ["d"], "x": 504, "y": 39}, {"buttons": ["middle; visual=unclear; refs: 7b42b8dd546b4ddfaf2470d7f4ab8b37
- **225.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0edc64c2ff3e4e81a21f67f127490083
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 468, "y": 33}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fc2d591f74e849e9b6fac0366bf4b880
- **226.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 499, "y": 32}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6381f4a4dc0c4fa49b6f14116e29b951
- **226.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 37}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 55eb6a0aa5724cacada4444ce2d0729b
- **227.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [463, 58], "release_at_end": false, "star; refs: 5f98a2033c0e4ee78829e6e3f263e475
- **227.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 771dcd60ce86490d8ddba6da4a49dd5c
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4548; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 543, "y": 35}, {"buttons": ["right"], "; visual=unclear; refs: 2b2ade5dd8804a84b13f26cbec81bb62
- **227.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4df058041f9f4d0bae3d05e8883c79fd
- **228.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0cb06fa03109472bb879f895c1ed588b
- **228.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4560; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 515, "y": 34}, {"buttons": [], "duratio; visual=unclear; refs: a455ea34551f40368771be5c4bdb1e8e
- **228.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89e2e4f6458d48bfb2170bff31da209f
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 490, "y": 30}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 07120a808178484597ff6f107266f293
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 462, "y": 28}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3aa03cb2166b4b659a5ac9e59f9b6a1f
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 436, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 66d18c3a482940faa2ed78bfe52f968b
- **229.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fdc65d21b78247e19dcf9cfc87ce8022
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b6c5ade0b6ec4a0e910bdc6ebcd24010
- **230.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 429, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8505ac624af24f7890d8e33cb9a1a6e9
- **230.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [425, 26], "release_at_end": false, "start; refs: 3d248b3fa3454c79bbd01eec75d3a7f5
- **231.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ea00d3cb4c444e2286404c876a1c08b8
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4624; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 429, "y": 26}, {"buttons": ["left"], "du; visual=unclear; refs: 92866d69c57644b182c9e253208c48a7
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e5056876d9246af90a5cf37199130f5
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 451, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6830277923ea44219a204aa1e2eaa8f1
- **232.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4b4ab80d79444d1d82dc3ffcfec90481
- **232.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 233.2s; refs: 0115eaa6bde24a38808d538a07962ad9, b4584d2b3c0c4f28ac706d2e0124d0c2
- **233.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b6c77bfe77b64d8aadc209d8c778ab42
- **234.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [445, 26], "release_at_end": false, "start; refs: a4a91e9e9b324f3eb97eb4043fc7f29a
- **234.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eac8d889e19a4044a34db5efda773167
- **234.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4688; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 445, "y": 26}, {"buttons": ["left"], "du; visual=unclear; refs: 91f9398efb7d4f4b8940741c8aaafd7f
- **234.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4daded71bec94e859acbecd13160e276
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 5 times through 236.2s; refs: 175d0f20044e47ab95b290e64bcc7cb1, b0c4176dcff2414c881bbd2f8440a52c, 036dfabddf5a414fb45ce291b651a104, +2 trace refs
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 401, "y": 22}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 71fa0891a9a240aaa8a5fab0e7e88f4e
- **237.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 18}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f66f7363720a4b8580941fd9c2e93104
- **237.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 10}, {"buttons": [], "duration_ms": ; visual=unclear; refs: bd0bbd1062d941e9b50c7bb6b51c56e7
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 263a5cdb63b243548c211c00a24d1c40
- **238.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [485, 0], "release_at_end": false, "start_; refs: b88619ee4acf4ca3a5bdee470c7a53e2
- **238.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": ["left"], "duration_; visual=unclear; refs: f252f1aa97ca46eda1e4fbc0b182eb33
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": ["left"], "duration_; visual=unclear; refs: 9aa01865b261404a870e2f60b8ccd39b
- **239.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 3fa34fe0675642669cd8c0eb8739ddc8
- **240.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": ["left"], "dur; visual=unclear; refs: c32da092022c4b7bbfaa7935bb87aa9d
- **240.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [485, 0], "release_at_end": false, "start_; refs: a56bb91f0a2f4888932f45b943f4d7ab
- **240.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 33155f3960064ceda4127089ebf443ac
- **241.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f10dc9ee7bdf42ac8537700deaa29c63
- **242.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": ["left"], "duration_; visual=unclear; refs: 604dec2a93cf4c60b3fe5aab7ff82d10
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4844; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 485, "y": 0}, {"buttons": ["left"], "dur; visual=unclear; refs: 9e4e7a02bf6c445da752eff2124d0650
- **243.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7d4b0cf1755d46008f36cf963df8be07
- **243.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4860; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 453, "y": 0}, {"buttons": [], "duration_; visual=unclear; refs: f9a72361544f40138de61523931c424e
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0d81bb8fb3d248ee8ff92eeaa05196fd
- **243.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 383, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 9b4f5376ab424756ab17fa3d7f2e82f5
- **243.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: dc860faf65bf41f8abb69df1a1de4ff1
- **244.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 0}, {"buttons": ["left"], "duration_; visual=unclear; refs: a4a4b8b71a0e4ed58844a0b7cc256a7b
- **244.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [381, 0], "release_at_end": false, "start_; refs: 5f9d4b6e5c8144b1bfabdeaaa81aa277
- **244.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 381, "y": 2}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 0ebbe372e916441a880af65729913ed7
- **246.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 385, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6faaee4c2b29464bba99e7b030ffb5d7
- **246.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 365, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 66fa719f717242ddb4da4b2df3e97003
- **246.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 355, "y": 62}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0973055c0fb641b9b1a19f4ced096b85
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4952; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 355, "y": 62}, {"buttons": ["left"], "du; visual=unclear; refs: 342c4b9df2114ba59166af7ec7da8b00
- **247.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [355, 62], "release_at_end": false, "start; refs: aa8dba8a1de74cf28bf131558824719b
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 350, "y": 71}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c970973bffc44bcfbfb6ce2cc0b319c6
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 350, "y": 71}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 248.6s; refs: 3006795870a8409ea497c4f70ee0565c, 5f5306651af144cb8258402aff216164
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 75}, {"buttons": [], "duration_ms": ; visual=unclear; refs: cf9ca90944844775970d30ade79b889b
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 75}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 251.4s; refs: 3b15ae43205e4f2b8d27609aec5d9bef, 3578852b215b4e5cab1e72c32bbbf138, 68e1198e57ed4abf88ba6f945cb7cb32, +3 trace refs
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 363, "y": 69}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5c7ffc1491a147faa3e272c2cb63f0ab
- **252.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 338, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ba8e23994fc84eaa88187d9e3edb5753
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ca341a1f30ce4bc58a30bd52375021d9
- **253.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 324, "y": 38}, {"buttons": [], "duration_ms": ; visual=unclear; refs: eb05da020b4c40f899b980c5a4cddbb8
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 290, "y": 17}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3dfb09afea704ca38b642d0291035757
- **254.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 276, "y": 11}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fdb5e17ba6684005a3d1975365566a9c
- **254.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 11}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 44435dbc9b334f50ab85df85ebc3f900
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 306, "y": 7}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 7e458468e5eb4a439c84a4ddffe3ca4d
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 441, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 842a9a6d399f4f04b5e4c87283b015ec
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 9b8ed114227f40ffa9c5f31c3e4a8ece
- **256.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 436, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 013a1a35a439463cbe4c4f3142d7722f
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 460, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 64b29eda314b4ab7812166528a536e0d
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 435, "y": 34}, {"buttons": [], "duration_ms": ; visual=unclear; refs: e23b5d6c65a44ea98480390f779d6ee2
- **258.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 48}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4711cb17468c4a16aba7938f06a5067b
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 398, "y": 60}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d75f92507fa146409e3c4869f83812cd
- **259.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 240, "y": 140}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d724307fa554de8855ca35a66917306
- **260.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5208; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 244, "y": 138}, {"buttons": ["left"], "d; visual=unclear; refs: 2cf042180d5644578c67af78abecdf2c
- **260.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [258, 130], "release_at_end": false, "star; refs: 04523d1b96d04f44b13af9eee4e80ab4
- **260.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 264, "y": 116}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0c2c6fcdaa948f8b4745f99bdd6620c
- **261.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5220; action={"params": {"dy": 9, "x": 269, "y": 111}, "tool": "scroll"}; visual=unclear; refs: 90b270d0dfb045f699835229505bd621
- **261.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4ea19c58f7434736aad2e6f8d936ed50
- **261.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5228; action={"params": {"dy": 1, "x": 269, "y": 111}, "tool": "scroll"}; visual=unclear; refs: 6d79800d013e4311bc9d3a9bd0267192
- **261.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5236; action={"params": {"dy": -8, "x": 269, "y": 106}, "tool": "scroll"}; visual=unclear; refs: 451df5479b9b4ea8849c5b7336c62ffb
- **262.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 273, "y": 114}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d584ce5b2d6479e98c2f93fd9f7fe01
- **262.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ddcfa02f87614dd98918e2e0c84bbed5
- **262.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 301, "y": 115}, {"buttons": [], "duration_ms":; visual=unclear; refs: c163cc322a43492e89885d47fe1ffa1f
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 329, "y": 121}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63f0be96b13c4fad9d2e6123a349f19f
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 347, "y": 111}, {"buttons": [], "duration_ms":; visual=unclear; refs: a05e0dc779da4075a5743fba5698c1de
- **263.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 337, "y": 111}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3380c01f4cd240ba9cbf672b67faabb8
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 323, "y": 109}, {"buttons": [], "duration_ms":; visual=unclear; refs: dbdd26d2e4554c53bbe0ee563bd8dcec
- **265.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 105}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95d0d2db9c084c35b9cf8434a53bd3fc
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 109}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ca1d3ca2a7b4221814f083fb60715f9
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5328; action={"params": {"dy": 8, "x": 325, "y": 135}, "tool": "scroll"}; visual=unclear; refs: bb6daa7239924773917d750e57fcdaea
- **266.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [325, 135], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 6bb3024ab2a147d3b5d075aa6f88c011
- **266.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 35f93ee49fde48d2b5f9b3106ed06aef
- **266.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5332; action={"params": {"dy": 4, "x": 325, "y": 135}, "tool": "scroll"}; visual=unclear; refs: 646ea067fe2645879f2af6db158f3711
- **267.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5340; action={"params": {"dy": -4, "x": 325, "y": 135}, "tool": "scroll"}; visual=unclear; refs: 5dec9903864b42148a42ed6e9f22d117
- **267.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5348; action={"params": {"dy": -5, "x": 335, "y": 145}, "tool": "scroll"}; visual=unclear; refs: a4b31c10f3264428b77ebb9ec24f90a0
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5356; action={"params": {"dy": -7, "x": 335, "y": 145}, "tool": "scroll"}; visual=unclear; refs: c0509853c73b4c82a2a2c8356f4452d6
- **268.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 145}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29858c83e4ed48e98d32f32a7f39c5b1
- **268.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5422ba40ed8411ba2a1152b09f0fbba
- **269.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a0dab0344eb74df386138ceb1d880b5a
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5380; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 347, "y": 143}, {"buttons": ["left"], "d; visual=unclear; refs: b921e66fb12449a7933be2766bc7ccfe
- **269.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3967dece05ac4b44af904f89a475e98d
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 392, "y": 132}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e96fe188aac45909e12821f2acaaf56
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5392; action={"params": {"dy": -7, "x": 428, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 0026f6cadb1044bfad2ee9915508fed2
- **270.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f24283a670fe419897654ed08d3612dc
- **270.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5400; action={"params": {"dy": -2, "x": 428, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 6603ed9728c040b993e834b39661f191
- **270.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5408; action={"params": {"dy": 7, "x": 428, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 21241903dc1a43b98ce41de563a9ee7a
- **270.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5416; action={"params": {"dy": 2, "x": 428, "y": 127}, "tool": "scroll"}; visual=unclear; refs: 6ce537082d6f44c79fc11c6a4a7238a8
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 272.0s; refs: 2a35b8fb42324182890f3b1cb7fbf049, ddee347538924d2781888b1018170a09, 88b0021d258f4abf81cb759db6fe07fd
- **271.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 27aabecdded14553a101d7aa7c488543
- **272.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 571760ad73014f3fbb7d87b2c12411a3
- **273.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [428, 127], "release_at_end": false, "start_f; refs: 8c7a314eca4241639db9353a92d73960
- **273.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 428, "y": 127}, {"buttons": [], "duration_m; visual=unclear; refs: 2256d7bad5534eb59364c923647de9d1
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 273.8s; refs: 986b80a016db4edd978e48b52d50d4c1, 8c1eadac74cf4452862886acfbd1ec49
- **274.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30ff5873b9694199a29496a032da4da2
- **274.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s", "w"], "mouse_endpoint": [428, 127], "release_at_end": false, "st; refs: bfd1e9d51c3a4959a8fd5f467fadfe03
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 428, "y": 127}, {"buttons": [], "duration_m; visual=unclear; refs: a8baba09af294b2196a7aa72fd5da9c0
- **275.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 275.6s; refs: 0bd7ae7f1d9d4d96870fd37dbaa21c0b, 1b20e058cda74432946efe2614b24405
- **276.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 272226bf227b4ae1a1e98b8fd0150a7d
- **276.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["f"], "mouse_endpoint": [428, 127], "release_at_end": false, "start_f; refs: 1ca6bfd4b5ff40f9aaddc8bb3af055d2
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 277.0s; refs: 2176b6f3b45e42ca8ecc9d276c79e10c, 5cb41d780adf493392a229f9b54014be
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["e"], "x": 428, "y": 127}, {"buttons": [], "duration_m; visual=unclear; refs: 45f84215ca424fbb88dd982a3c637a44
- **277.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["e"], "mouse_endpoint": [428, 127], "release_at_end": false, "start_f; refs: 5e8d8bd98a424131bf8062bab2ec1420
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 03296ef2fc474863a15132f6370b6a3a
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 428, "y": 127}, {"buttons": [], "duration_m; visual=unclear; refs: 4e05837455ca43d990004779cf79d94d
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 281.8s; refs: 17bc5c8445c049fb9e804d71753a3d88, 1e5cdb15d99d46f2b76f234691d2c256, 695a95a19f824e88b78d2a8de3218437, +4 trace refs
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 433, "y": 127}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9958d9383a124304b8503a0d71149077
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 126}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23d65e825a9445bba6c15095609e2317
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 126}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 285.0s; refs: 5cad0a4819c84256aafcd69cda128409, 37d8855d05d04fb7be55ec59bedf51dd, afc3617109cc4d5ba08740c34af4215a, +3 trace refs
- **286.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 128}, {"buttons": [], "duration_ms":; visual=unclear; refs: badee10c9d824e0cb9e0c597bf92cab8
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 128}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 291.0s; refs: cdffc417eb3149f380e7682a1670e21f, f7971f24878845218d2ed11fb14fca4a, 121d13550d244a0384e87f7477409822, +8 trace refs
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 128}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9237f5c908334d8289f6abe05f0ae9fe
- **291.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["f"], "mouse_endpoint": [437, 128], "release_at_end": false, "start_f; refs: 158b0ce7e13644b48bd495b7a5a3b70d
- **291.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f"], "x": 437, "y": 128}, {"buttons": [], "duration_m; visual=unclear; refs: 2b8f7c57f8aa408a84e9bb775c43c7ab
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 129}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b373bacbcb947ddabdc87d0a0dac7f3
- **293.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 129}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 293.8s; refs: 496102a15daa4b3081d7c811d4129dd9, 2c3639ba638540a7b1d57a2dc431c64b
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 131}, {"buttons": [], "duration_ms":; visual=unclear; refs: e23ec1b45e3d449fa4d11bbcdfb86187
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 445, "y": 131}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 295.0s; refs: b9d0c974608d48eb9f630f05a4c6e51f, 06dd33463a4344eebd2a2a2097d159a2
- **295.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 440, "y": 119}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5deb7ca1dfd14776a13206f6e1fce7bc
- **295.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 438, "y": 113}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e04f47b1568471cb1b47393f840e2b2
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5924; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 438, "y": 113}, {"buttons": ["left"], "d; visual=unclear; refs: f28eb4af25cb4804b0e478b97fb46ecf
- **296.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [438, 113], "release_at_end": false, "star; refs: b5b4f876011a44299fd7105add711ddf
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 440, "y": 118}, {"buttons": [], "duration_ms":; visual=unclear; refs: da9b93dc019d40248c35332a7bd22011
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 452, "y": 137}, {"buttons": [], "duration_ms":; visual=unclear; refs: 663c90d196e94dfcb34ca0114652c04d
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 457, "y": 147}, {"buttons": [], "duration_ms":; visual=unclear; refs: fb4c2e13be6e4eefa5bae167ac8573f2
- **298.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 487, "y": 166}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3787c7a22fb84df4a80af9a1b9a76f87
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 488, "y": 165}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32647bfcacc74549996bdbad14704503
- **299.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5996; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 492, "y": 161}, {"buttons": ["left"], "d; visual=unclear; refs: 71fac4c40d3e42bf9113d437b1dd8946
- **308.61s | G4** Inputs released during interruption; refs: 5544f2d0b1cb42c8af5345adada7047f

### off_line — lumine2-cpu_four_games_300_seed67_force15_matched_02_r01_04_off_line_off_line

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:off_line:4; state="title"; refs: ed9e3306e1b6492f8d86b90df4a74910
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 143c34dd6fbc4b79bcb4c2787347c4d4
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3cd431aa15ba44ccbb4feaf4c3e84551
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:16; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2fcbf6a6625f4097a0213859d5d08044
- **1.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1a882d2d88a54c4892da3c77ca32c2d6
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 76e7dadcff774090b8ddf754d7444c6b
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 1.6s; refs: 1701de952e694a0cb08adbeadc6c1bf6, 0a653dc34afa4cf1b62c5fb30582d6d4, 093922b7b2af41b9b26ed4b9ebcf9a57, +1 trace refs
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d5f46ecc91b44fd92c415f94ef53856
- **1.80s | G2** Lifecycle title->active; obs=gga-1:off_line:36; state="active"; refs: 8ee3328638164a49899e08ee1dde1424
- **1.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:36; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.0s; refs: 43bf726c77ff43418635747d684288a2, 083446a0f7ad4ead9d6db05002a32c0e
- **2.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2052675e2cc545e595ec7d7715396327
- **2.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9b43e3c02e0f4d4a9c69c1240372ddd4
- **2.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:44; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f09e0816099f438c916ad50262f48bcc
- **2.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 48}; refs: 634ff8b5f2bc46679df220d490a63a97
- **2.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4794bed34b24d38be057878e3eaf488
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3d5eeecf3fb48298870877316deae6f
- **2.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ed86c2747ca414e8ac0d833f9ef8cbd
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c60688256cef4c52bbce689b456e0b64
- **2.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 613d1ec89aed4621aae55ccdbce19b91
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 33e3d2cb5a0f4352a7c0dcee2e34c8fe
- **3.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6440685f57f446e19452d7413e6f6efb
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9568979270cf42939f8d33b38e69d194
- **3.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 178d4a0d41f1431ab23d41f110e26d7f
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b1d5ff9cab4475ba193f94c942dd38c
- **3.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 21597d65653046fc94720ed008d6bb4d
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.6s; refs: 3a9e5fe86c4942709308e71c3b67f3e9, 4d02a283323a4ef4885fa003136d5bde
- **3.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b56144d13b9f4cd98bb27ed51059a6c8
- **3.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 98619fa312db4c81b202d31679697f0b
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:76; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fb7f725f64d74b519d75f429621b3098
- **4.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 80}; refs: 683b4b841992487fb240c4812a4f1ccb
- **4.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff1f8b4b2f3c43f597be4330927c7a6a
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eedfb14a58194f978732be20e2fd1511
- **4.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c71c275e1b684548b0040d5373bf72fe
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2603fb61d36444ea9de23218de188c36
- **4.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 127d86833e594b2aa02d9f40386b6eb2
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4378c9838ed74db387b24d54a1bcde08
- **4.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 179fc20f04e447328af99d79b8ef7b62
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9f615f3de4a746eb96bd4394df9c5808
- **4.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9588435f3e67463fac61e9e6482c27cf
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2318628ca8e943d8b8363f4d269270df
- **5.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff47d1cc3096495eacc36acecfe9360f
- **5.00s | G2** Lifecycle active->title; obs=gga-1:off_line:100; state="title"; refs: 4d79273dd8e54d8ea606a38661c999e3
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: dfd42b533f3a470b88d7147fa470b2ef
- **5.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b9b2f40518a342739abebe4e176e33ac
- **5.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8c2ad731af554eeb943ed17d9b45f0d3
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 5.8s; refs: c52609e8300c410999b10161b1fe190d, 5a7b2c93ace441e490ac31198018dbf7, a8291bc9589c4482b714e74e4ad70498, +1 trace refs
- **6.00s | G2** Lifecycle title->active; obs=gga-1:off_line:120; state="active"; refs: b8c6eed33e144ee3bc3db2a0f38065b4
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:120; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 6.2s; refs: 88009695b74e4fd7a5f0ab9ef2e77378, 4f68f9ca867f431ca707c5348e5d80f7
- **6.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d7fcb599088f4f6893bf67e92be5f943
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: e9680c5fb68048acb3e5d8a2da9d194f
- **6.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 132}; refs: 2cbf1cd7e4994941af738abfcec7c457
- **6.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc601218c4e445a7a10abe1470077adf
- **6.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4ae73e45e0c447cbe8d6f0d5ed91740
- **6.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8db6466a0f0f4badb50f6082a1b530ea
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 8.8s; refs: a968e38e3601432aabc1780df5e0fcba, 511e0403410649f7926b0aa34b4360e8, 8bdda43f02e8433f903784ea4a247a44, +8 trace refs
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 05e14c876ec24208863a3e472929a7c0
- **9.00s | G2** Lifecycle active->title; obs=gga-1:off_line:180; state="title"; refs: bbe54f5c8f6144f6a18c1fd82be647ae
- **9.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:180; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 36666520445744e3bde458cd99b79d9b
- **9.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d8b61150c00147f883aeda1e3d7e1eef
- **9.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 04cf6e74e5e44383a59d61c06c873fe1
- **9.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:184; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 10.0s; refs: e94f3101039f41ad84d3d9c41201b3ef, fcf8c3303ff8415f98fb3b23423d25c7, 694a46154eab4fdb86fed3e02ccd6718, +2 trace refs
- **9.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 212ca5598a314c6fbb31ea055ec117a0
- **10.20s | G2** Lifecycle title->active; obs=gga-1:off_line:204; state="active"; refs: 353f6e6b2e3e4705a3da6f3b38595655
- **10.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 10.4s; refs: 188fa26de4404600a3ca3f857e16c245, 40d1e47d61ab452aa7139eaff06d7ad1
- **10.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8507d35da3554efbb93af56fd667d932
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 77fecac5610e4e0cb731de2af9617f8c
- **11.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 40629df4d5a44eeabf017becfb72f37c
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: abd5e62670eb4dd1b898eca0af316be1
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a9486effe13b445ebef8b62e356ff5e1
- **11.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:236; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 646e1d557bce4f6c9fa5609444f1f968
- **12.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 450a95eb29fa46a4a6c61bb9d34f1a61
- **12.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 427cdbe9ccb443d6b33c221df32f217b
- **12.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b61e3e20e3e40cf98751b3bec4eb835
- **12.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cb634e3d48246a1bc7437769903b319
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: a04802af3a32473daf30252ae905d28c
- **12.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 248}; refs: 188f2bc5863743b7a042f6c8080f8c15
- **12.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1a70f758d2a4296a012fa3ad33b5ae5
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8cc241ce19864aa9bb9258ed0c9008a6
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e564bbdd4f244ac499a48b7367bb6f53
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5ce8f83930714f399b5e49a991326bb9
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7385338793684858bb77f1e5dc5bba3c
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6410447edb2b4152b721b0cc3093c655
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f9c6fa365094949a4b2604867298566
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 7301b50a7c8946bfb7de6aadec0e42aa
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bdf8eab99175474aa57647a35a4fe368
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b9a2ee2125354e3eb98036bdf7dfa8f2
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c9fe923e846e4eb58ba2aa9296c6f6de
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: c3b51f1ab0bb480093dae3a98a9df237
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63fa7d911c6c480ba8267268e53b8267
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a1ca9e98f5a44bcd9aa620800e68ccfc
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 010888a3c3d841f69792f8312fd66b3f
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: cf6b3aad770f4d82867af572c7a0999d
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6dd328b31b084911b6975a3a4a169dde
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 685250213bb2490884cbbbd7e755dca5
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a8736d7e6ca74081a1ab0f23f6b46ece
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5c8cad5a035541faaef8616f912de958
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e6f9e8923d547ff85abe20b0fb9d57c
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 264cf6fd80064a6aa37be89fa24bf31b
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2af871014eb84ba1bb9b7a8c2b139768
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 338a04a57b9e47ef9ad071876c1696ed
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb0e04b884f6496089e3af6baeec4aa6
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4fe4152ae0714497a8cb0b6d44436b3c
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e9bb8ce56964c5c91f21e261436cbda
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2b6bd0653aeb469ba0c9543187821db2
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 225d2bee95a84deeab7869b3a0a25a15
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f3384af46dff434193200815497c95e9
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a401afaeefe34cec979607c83352bc98
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7820d1ba99c84c49994143d5bf466198
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38db001ce53140c180bedee554455ff2
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3cf463ce63914c1c925f9fcd0a9d096e
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da7f8f41caa74f98a3cdf05191dac0de
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d475119f20c04ada9e4b1b175a892d77
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4aecf505e06d431cb9fa90f6ef80de36
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddf4d59fcb004d478fa30a6cf11a447b
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6854da8d7eb1460ebdbce6777653d749
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4bda45c81c34407e853c48d7d9fa81f9
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90def348dafb451b937d783121876da3
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fbafa3b34aea4b5e93129b595d0e3b67
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91636dc8685d49269db5eabb5016a2ce
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9484769a28f040bdb20e363823b014af
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3d341a4eeef44c292598f383c07f03c
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.0s; refs: 2b8462176a8a4e36aa3d039246bbec40, cf8ca4c515a74359857347a95abfb919
- **17.20s | G2** Lifecycle active->title; obs=gga-1:off_line:344; state="title"; refs: 35f317b410fd44118b412f44ea01f8ec
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:344; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 031313357376417ca62972cbb3cb77d0
- **17.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3472339948b94d72bc8d48b4c9d737ea
- **17.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6bce2dae3aba46d9ac46c877ea25de2a
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:348; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 18.2s; refs: a7c5ddb91356400aa10b2750a069ca3f, e8627538525745e0958ebfa304ec5f3c, 4147f386e75b4add9be5255358d1a0ce, +2 trace refs
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f833db290ec1447bbda8f0aa02c0a00c
- **18.40s | G2** Lifecycle title->active; obs=gga-1:off_line:368; state="active"; refs: 2322141ae7f546a289fe156ce24ffdc3
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ead0118cf98495eb8cfa6d7797cbed8
- **18.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: b9bb16e22cb549a7a14c9468904554eb
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3beab4b83d4848cca1e0012852f7ea18
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: dcb7fca0af384953a3f6fca3753382c4
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7926058c4e194666aa55da55df8ff9d3
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89367a8341b8468b94715dfb350d0ce3
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 4804d08984b54be3a63ef9b3ec379c10
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 743b1f558de1482f93affd305af58744
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 247568365ce442778e15f84253646f10
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd2c1e52544a417e878faa5a1a784180
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 0c9bdc0e87e84cd98e189bc33aca0358
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 1f38fefd01074b1b9f1a81286b15cb42
- **21.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: db731e2a307c4e3e85c6cc5e7784ee3b
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9da21d29d922493382701bf3267aed0a
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 9c3f07af78d541a789c061302dc8671e
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:440; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: a333cc167a2843e193c48a24a7639a06
- **22.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 444}; refs: a5a7a3d01a404a8b997dfc1df8617c87
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d4745f990f474ce6a9151bf129e843c1
- **22.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f4dc4923383d467da91651eeaca85d5c
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 3ba65e4536f34f1f8828ca9e129b2b7e
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c020b85ba5b4e8da3f00153c6c78e98
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 904aca5d750149d6a54ddc02e94f7155
- **22.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 82c20e10f8b34f0295826ad8f0cab990
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 86507014c91a4ba18c37f081604d5b41
- **23.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be201e84ab314729937906513b195da1
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c5d5df56fae4413797c4ec28d3935d4c
- **23.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 371c06a3e78d4b31ba041eaf854e26d7
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3577d03860da4030ae1c580fcd4cbd7e
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22637fb4fa454c349c72e23c8616a9bf
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3ff68caf6394e05b864e6616b172049
- **23.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f14ee16778eb46ca94c024aa6863a542
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 986fa4c7c68f4eae831b2fb2902b801a
- **23.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6db28ff5f9b403db536e6409a3d32e1
- **23.80s | G2** Lifecycle active->title; obs=gga-1:off_line:476; state="title"; refs: eabeab9e63134be09e0ba1be2c2ba6e4
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 20d9ce233b254519bb226b4baa91f310
- **24.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9ba58eeec5a24e319637a3520ebdc49b
- **24.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 009bf8f1e9604af28637f1f85201fd1a
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 24.8s; refs: 2edbf3029f9241a288f5c6de3f2df7af, 52d89b02c4b84e0698045d63a21e16c5, 539286f8c2a24075b4ef599bac502fce, +2 trace refs
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15c5fbc75e5b4f96a95bf8905928b489
- **25.00s | G2** Lifecycle title->active; obs=gga-1:off_line:500; state="active"; refs: 1faec2fe597a442a9f0a9b81160fd5b0
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 263e767c137b49ae9112b45315284484
- **25.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 504}; refs: 07ab28bbb6f54788b5be09780087f843
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 461c2ca09f084d13bb8d0989e477ccc6
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2851bc3e6e894663a7b3d66dc38236dc
- **25.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1fcf926b9654d49a0542882547d6076
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: a2453512551b4fe697978b9f90b8aab2
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 55c35966b83140fd8b39ae9fc0bb0609
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ea36f2f82a846359a07afee74529433
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59ca953b092745a194a7f715367578e7
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 0bb037dd2d7e44119f1991f06a375d2e
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 933f0f62535a4a6f908b598a22fcba9f
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63e4d244f19b47e2b87b5c41d3055fec
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e824d52dc954c989eab5e644ea0ae81
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b7c93e8c7639437f9c4da3702a5c71c6
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12e72beb51564db1b5f054bf63ae30f0
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 489e496197fc4b209d410f7b3a774a6c
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cead59ce1c14c3e9c5f1e271cf4dbb1
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 703aef693cc945f4a2475ba84f660ddb
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8467750ea4b948699a8b8fbcd4adcf3f
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a8b29a30981430396f339c689c659e1
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8d12ad8ccde49e7925591bffe785cfd
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: cbe5f0cddce349ec853d58c2d779fca8
- **27.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "mouse_endpoint": [320, 320], "release_at_end": false, "st; refs: 7b617cce108e4bc69a9ab30b2f1d81c0
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f3cb0cba8b6e486e94d6321ab9e4635d
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 27.8s; refs: 50928f5028d34e25bdc0d5cb8ea55c50, d6ae05b88d6342b38d4bad3ffac94c78, fde298645a694b5cb53f24179296f346, +1 trace refs
- **28.00s | G2** Lifecycle active->title; obs=gga-1:off_line:560; state="title"; refs: b146bac778c1482cb9a13dbe4b9c2556
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:560; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4c05fcd38d234879b14d3d34aaed41ca
- **28.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 233b3c787bc346a586c146077ce56ccd
- **28.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4dc00f083ded48f08e292a2717994524
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.0s; refs: ef8930e7d52b4fac968fa334a7f5b39e, 7e06d819a32c415ab40795efe0cb84eb, d213b4e134a5439c958de649729d61c0, +2 trace refs
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: facd0eb64c2e41478f1b34cabd16e834
- **29.20s | G2** Lifecycle title->active; obs=gga-1:off_line:584; state="active"; refs: 0e13d0ebcb7b49e9ac3be0d19ad087ff
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e863e7d7dae847498ee6761ad7d0cd19
- **29.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 6248a138218440f2aa244905c342b4ad
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31917c6778bd4b47b0f3f1567235ee16
- **29.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 858a26afe388432d997f07ff150dc568
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 30.2s; refs: 14851c33dd0546cf89cc56290d793435, 5f9fd289248a4163a3525fc67f1742e5
- **30.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 329c4f170f1a4cacb9ffd4da36ec40c5
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 317, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: fe687b0ad0694aac9b9eaa1e1c6ea6a8
- **30.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ad72c8b0367400891f6aff8753d17f8
- **30.80s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 429181e381e54152a045021cbda67551
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 312, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 95dcfd8a4ab1494c9a65ae78d7ae5fe4
- **31.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e07f2d43fc6b40e98452445a7bb46d8a
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 312, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6f201d8b92b544dca2553fe364b535ff
- **31.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 4b639938d8334224bc0ef6d640b6c30a
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 312, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 31.6s; refs: 835355a967b4463db0ba9d5a149a04eb, 1a63feadd2a6423c82cc6f2d6111d0ae
- **31.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: df18cc2ca7d642108b7a62cc880a252e
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 312, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e986fc539e9e46c495ec82addc7df6a5
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:640; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 531e94360f154baea30b0c5113ecea29
- **32.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 07e3b2f3ee6f430e894b235f049ebcc4
- **32.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b600ca72d5344be9a9a16b930ca57cef
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acf6e9bfe7aa4f89b5b5adec3d2526f7
- **32.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b3d2d689eef4ed9aaca5b565abf67a2
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 33.6s; refs: 0061d7b1d46e492c8a37592fd36e3b5e, 77c963659e264863ad2c611960d64077, ae4a9cffe07d4fc187c4c0b104a597e3, +4 trace refs
- **32.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f8b861051bbb44aea69187ee744df4e3
- **33.80s | G2** Lifecycle active->title; obs=gga-1:off_line:676; state="title"; refs: b3f012defaeb4bddb686362a42632037
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:676; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ffdc326da28b4c5d8ee8ac52be3fcb2d
- **34.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 41ed4e7d15814d1f8232ea2c669ff8a5
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:680; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 34.8s; refs: d797768810ce46fca8c85e3559bbdf4b, c9538a2ff3ad41378c5ad1d6bdd7a9db, ee27c9525e5e4923a7e4fab85d70ba6e, +2 trace refs
- **35.00s | G2** Lifecycle title->active; obs=gga-1:off_line:700; state="active"; refs: 1233330e49fd4427826875ad37816e7f
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 72044b686f1847ac8c6788bc65c5721a
- **35.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 704}; refs: db38a9fa2ca34675920fed3e3e98049b
- **35.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d20045ccc944887a21935b84fcb8057
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4c2d57fed3b4faeb95ee8ea26b7c185
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c6d287b713cd46ba801f74ebd6cbaaf4
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: f2a2dbcb30c947c5914e7c909d22cf1b
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1f621d4aa1fd401ba4346b7afc569c60
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8bcc4ed8da546b58d146b9fd0466c50
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f4ff5539d9a46a88b71a19c7c49c673
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2e880d10b38f4c87ad23f01277c3a465
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fb0bc8c1eee04588abffa3500a072c79
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 70771f60e2f24ee88ffdd70f7df2aafa
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eff89204481842cf8c5a322539e2cc30
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 36.8s; refs: 4389ed9769054007a2f2b4f60341f284, c8f5636c263b472598d7255f25710794, c8249b64579245599a6cbcfbb2d56f59, +1 trace refs
- **36.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 82a6779def6e4f84966e5f0fc4ad358d
- **36.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c42851bdb4704202b020211b2acce586
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 312, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6d59492acbe44d328603f1c88c3ba377
- **37.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [312, 320], "release_at_end": false, "start_f; refs: ff8b66263dd24cebb517f4b432270a5c
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1196020a6a0940b5b158dd4a48a69f36
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: c46a1d9b34f14ca39f05b3a61f3c2304
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: dc7f42429f0c46c68f3e587fc2432d60
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 307, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 55d3171f4af9490286726401b7f898e7
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a568a4c8f4b343f980deee587ef65aed
- **39.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ddc993e782f94c259c1c0f19a2d2aa0a
- **39.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e7ba7c39a6a40218bfc44dda6894572
- **40.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39fa3c109178441d9be6d6387b31132e
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 9c6116682ef74d72bbbe9c481edbef93
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 681342911d484354a660ff6f7de34184
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7ba3028a245c418f8a94472eee50f8d7
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a05c07b014374d80a1bcf593b3ea6695
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44b47ad6396048c0bc55cb7548e325e5
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 41.6s; refs: 2e453ac8d87d472089483a1ffc99b759, 2beb7697844c426bbb0c620861f4c108, 297db4f9a4c843928ea4695c96a904b5, +1 trace refs
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 41f4d2f53ba94ca2b906e0f7fdff5bb0
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:840; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 32fd5f52dd9f439ca2fc02f1aedb5d8c
- **42.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 844}; refs: a84194939fe94a2a9327e0db22f57eb0
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 315a240ab96f4728adf0812daa3897cd
- **42.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e115871dd24482aaf601c329cb8d023
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 24cd8a50807c4382b0d6609ad9535a28
- **42.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 764c133df0f24bf3a73f16d98205100c
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20f7d6d1876a41858e1fc9a670ea1184
- **42.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c8780fd648d4405abbf71d128b530080
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 65b376d549ac48fc80f9d62225dd2655
- **43.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a92c5f2f44c049409a693bd54f43139c
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e666b20e0fa4a368cf203076785aadd
- **43.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5aac5514483344a5b7b5ffdef0ae27ef
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 45.0s; refs: 5d4e4d9ecd214b988457d97abb7bd4b6, fef0656e712a4d8ead89e07b8844d2f2, 59b06e75000a4ed094a6889c38f19b33, +7 trace refs
- **43.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 02646d9bde9b4e8cb658382b20d0ee2a
- **43.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e9b96b2ec2e14058b0c9f033af1e4aaf
- **45.20s | G2** Lifecycle active->title; obs=gga-1:off_line:904; state="title"; refs: fa9bf1d61da442b9b5f875fbba8ad5d0
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: db1d81c71a254b27a62360f5b3666b37
- **45.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7524d130e05f48cd856d5354bb478143
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:908; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.2s; refs: c7ed26f33a3940f7ae0500267ba1862e, 5b12091339e741fda31965d13565b627, 24e1a4cedc684548bf42881cf03a150b, +2 trace refs
- **46.40s | G2** Lifecycle title->active; obs=gga-1:off_line:928; state="active"; refs: 874ec43769474d3f85c5e11986634d11
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 46.8s; refs: c57892a74b774d2f98dcff64f65424b1, a0dfffc2b4d344a2b5d96c6280fb6eee, 97483115d5104ba79440b28bc930cbff
- **46.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: cc73d1a643a74f78abfb79eb545fcdf3
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 8f227891cfe54e44b9c2cf4c1c09437b
- **47.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: 39f48c21f14a403abee318a75c008497
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bbc05a84d8944e1c81ae2e15e2e41a19
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5b4a18e5e62e4f8abcd730ed8f75df21
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 86529dffd0fb499f95c9f742986ea80c
- **48.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 51.2s; refs: 776bd9eb0ccc43eda8bbca11651c6b44, b6624ff7c83d446db0e566d9a96df4dd, a52f4f146b5c472abff0f1f43d45b67d, +11 trace refs
- **48.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: 55d6dfbbb8b74de7a8e8808ef903fd9b
- **51.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 707a9ba97fd44b9198a2c9bed4a5af5d
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 90879ac69b744563bdbf74d2f590fe09
- **52.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1044}; refs: a204fc142c794486ac8a79c65141a253
- **52.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0bb9bf1b4fc3436890e8bb5fadf0e4d0
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 09bda9d351b545faa2a29d53fc9804d0
- **52.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9468059aa7b84a6082c014c4e6788003
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ff28436d3c464c889ee2e04e92849a41
- **52.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00d96e8908a240bbacc156ded978de67
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ad227cc7d0d4f92b6ba918169504fef
- **52.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dcf290238d5348e9ba077f5efb047e2d
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 890225117ea440138895ac1b9b8174c1
- **53.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b71afb02ff3b4455b5ae46657eb0a65d
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71f3c8bb34014cb0b9699802bf7f7e62
- **53.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3d66037a6e3c4b0689305028607d26d2
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1064; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 54.0s; refs: da5bed9f88bf425189874cecbac91cc7, b25fa592a8c7472db8bdf760b33d27cb, 7a4cd265ccd6486095be646fae2cc45e, +2 trace refs
- **53.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a56492b82ab14caa8295d2e0db542c5f
- **53.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c920b309e406434788aebf1f5b439373
- **54.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1084; state="title"; refs: 93d6bac131a146a1b766fdae1f65f0f2
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1084; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 19edd754e82a4e08bc5d20b8e8bfd5d4
- **54.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f36fd171562c480c839744e46b546362
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1088; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 55.2s; refs: c3772847b7b24b258c1472bcb256ef41, 5092c276b8af465d9f310bcfa2482fff, 0dbecf63e9a14171a14245dd76890ba9, +2 trace refs
- **55.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1108; state="active"; refs: 32a0dd005d6f45329c4623b43ca39062
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 98a50ba822f14209b07726aeaaf25679
- **55.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1112}; refs: e7e71166cb8348108bbaa8282ed2fb3e
- **55.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a94612330a8d4871bc967e903011b5c4
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6b1fad618f644c47b182b4a7c2cb6395
- **55.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e56d36dd06224e9ea526123cc0911ce6
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9919d9fe3d7d417fa912fdc555011ce4
- **56.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd68a10b7e194f70a2f9f534c9c6f9a5
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e6dfd74754074fa0b5860a176d2dabd1
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77788b37a85b4b2fa438dd3c6a45d6c7
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: bcf737ced5104db0b53f61a702b44389
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2783491b207a477bb900dbb183fe24c1
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f86318b13944f988db1936f7304e188
- **56.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bbc782dc481b4cd88da8765b7a2b5a9f
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1132; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 56.8s; refs: c71160a99d6d422ea0562cb18493b2f3, aff79e81081d460ea48951379fb06768
- **56.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 16780faf1a1d4ba0ab931dc9a834cbf0
- **56.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 45e9f85b754b4a659509c4ce3aa79d2a
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a36a380e255944baa8e0f49015d11603
- **57.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: b75a0462a3ff41f492f277e702010290
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5fd79ed1f9734bd98d9cf441eb61d47e
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: fa53a819fa7e4f60ab000489b70e3162
- **57.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 58.2s; refs: 1f8d654893494d72958c768c433256f6, bb876cdc09684fd19660de531ffcd5ae, e29bf3cd005c42e49580025209919d62, +1 trace refs
- **58.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1168; state="title"; refs: 422342b089c94d7cb6ef722e4854e92b
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: fe39acd9ddaf498cb7ce6f1cb2ba5619
- **58.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: c6e445ed374b47d6bd365189fb178777
- **58.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 79b2fb4e764c4c0dadf6939333316c49
- **58.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1172; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.4s; refs: 388b0b83d01947bc80073e48119c981e, 14f1c199287e4907b2229f662dd26c38, f963d3ef3c6b4cf2b3c8911beaa3398a, +2 trace refs
- **58.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b36a18d497444450803874b930187df1
- **59.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1192; state="active"; refs: d329b4bfe2d4437daec12dc8d45c78ce
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 60.8s; refs: c0e7ba5f77f24c04ba32a8372a6de839, 2866a4ee5cfe4c8bb7bdccf19426f6c3, 87b0e39d7f2a486ab1350560e46ec192, +4 trace refs
- **59.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7c68393a755d41f78b5590d59ff782e9
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1220; action={"params": {"dy": -4, "x": 307, "y": 320}, "tool": "scroll"}; visual=unclear; refs: ae77fad276f549deb14693e5924f6579
- **61.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [307, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 617ee6e554784abbacedda7791cf052a
- **61.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e8804a04a2234f56a604db9f0618e3d0
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 09b02e9a758d49aa9800bfe8a36aa91f
- **62.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c61938c5f14a4187b474afefa6a6c5a7
- **62.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1240; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 12e30e5d085445b4b74eb1b7fd0dcfe5
- **62.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1244}; refs: fc479846e6e14124bc634a38f2b5e0c9
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1244; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ebfdb25f9add4cfa93386f0684ecc6e2
- **62.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1be63a0fb5549fa9eff789edacf2f63
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f7aa24b55b41468a8ede772af45fb7d9
- **62.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36a01ed403e64ec7a5494bdf2b87cc77
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e7fa751d1b92456f9640b11e66e16860
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b8c5d1831ec4e40b0b270acfc87445d
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f0ff1dabe4e341dca5b564b7475efa6c
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5934c2aadbf94ec09467d5d8e3cc05b8
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50c45290a3614598849eb90c96af0cf4
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 219e249644c24884b903d7640a1808c9
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 10ea8b6a758a4411b0a019b6c4429c2a
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38bea4b3bed541b29fe191f16d4b6a43
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe72d9f5bc324a24b76f6e99a412d7a5
- **63.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5dd08716c9a4cfe8ddfbbf5ff365877
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5de060f9cff64f5e9c1b92c68f97de75
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4425242954d04843bb1927f1c9cb3ab5
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b4f94d8d22544e13b92b0084e3d7a9fb
- **64.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c639321bf8347ac86c91bf62d0495bc
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 56617a4069d4458db84ff309983d835c
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3635484c83549cb85010c95a3f9325a
- **64.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1284; state="title"; refs: b228d83c41444e86b6bce98d68bb93d6
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1284; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a55c62ca07594830a59aae57f67f7505
- **64.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 0d0cf0ad028349abae88afb5956e2510
- **64.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9baad7fa6a644578b62ebb0bce8793ca
- **64.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 65.2s; refs: 979171ee47db46c58953635b0a6e2921, ae0f313620fb40509370dc5e418462d5, 7a5052810227443ebf5032d9e67a9c82, +2 trace refs
- **64.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d394c6522d164d23bc7ef93737959b5b
- **65.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1308; state="active"; refs: d2bb2ea1c0814309b0fe0bf2c468e49f
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 16552f158b5d4757bb61256f0781e1a8
- **65.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 1312}; refs: 25c1c5ac8b874304ba68677a3f5d3bb9
- **65.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27df9652a1f740ad921bbb152f5898d9
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0eeeee595a614f8c80daee05abc1499a
- **65.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a844a04652964867b24a737f6b3b7f5e
- **65.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c054f283a98e4d939d5843ce9a80c053
- **66.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cfee453694ea4924b6019fc0795d5002
- **66.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c926c1f855a04ecbb4809a571ec00616
- **66.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dc878dac024406091c9f8d76a9a496b
- **66.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 12fc6d4e2c1d4133889d4d53ab296618
- **66.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 978c5b36795f47b59c3ef2c5699ce63e
- **66.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7631680632f46849088e3bdce5e00d3
- **66.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0903a3f7fd814d4f985840710a5ba67c
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 00025bdc29524aa8983fe20a874a696e
- **66.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4602dc34ab7a42648e1dca06c5da0b50
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c4dac10164f48bf877e04bb2279467e
- **67.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c260b5c32e748289d06fe5d771a0349
- **67.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef9963b591cd4871b71cc33b1c36b43b
- **67.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8c7d8266ce41490c982df6c87f3efd35
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad7e2dae2da44e7a9fe6094734dea57a
- **67.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: b53f48b9ded34d5cb9d402478ffb24db
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29806fd44bd64adbb4aac6913683f056
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 68.2s; refs: 7c0ec7e994e846398db210b3c611dd4e, 607aaaa0dfb6415bb357e7b088a4ebf3, 10e476ce94b2411ba8fbba1db5642876
- **68.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: e9718f82459f473092461d90e330a9ad
- **68.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 69.2s; refs: 0ea6febeaa2d443f9f19cc780a491c8c, 0bbca2c1303049ba8c478efb1e1be587, 1479b20374344f0388334d63777d23b9
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 555833a8aba9406aaed69a7b774c5082
- **69.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 8873810bc7854ddd88bb5ad7b6de3736
- **69.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3d8185559d49467cb2814dfbbf3e9a94
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a1f6c2b1d574e4b87b399ea32e5c7f5
- **71.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1424; state="title"; refs: eba68f11a37f46b399c424f37ca1b03b
- **71.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1424; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 14fe3f67d7944b07a4816fd734cd0d12
- **71.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f117f45e6663490582c31fe02e092647
- **71.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3d156d5efc2b4203bd77d2480af15ae4
- **71.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1428; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 72.2s; refs: dd04b9feb3dd4a4b9d583ab38bf64e74, 1b7c8254115e4b019926a3b8256fdcb7, 147dbf1456bf42329697f199d1165a07, +2 trace refs
- **71.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2334bc3c01a54c0dbd6d324b1579edd7
- **72.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1448; state="active"; refs: ef359ac67c8649f4b25b3bcf55425efa
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1448; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 77.2s; refs: 22c955eb2cc44167a8f372d60c61972c, c27713d40558409aa3e296286905b8f4, 813567ff0f8345cc8227e755e0c7b716, +22 trace refs
- **72.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5bbf1695f689457b99114bcf39423aab
- **72.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dcad652d8e424310adecfaca950f508f
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 77.6s; refs: 2f3ceb5294fc48dea8808e212b16ec23, 635493e5c9044ff7a80acc756d828ffb
- **77.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4b932b8daf7f41a88bff779c8fa8414e
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7fbab2c99a445709ab7a1a68ab5dfec
- **78.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: 0297c779b66c417eab8a174d4cb87148
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 307, "y": 320}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 78.4s; refs: 790580205f93490c8da9289edb98d995, 1fdd3601e5f746d78a51bce2b759cc62
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 307, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 07527aca325b4b2583781e830b7d54ef
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: bbcb53c3bc4e4cfead232a13a53084de
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 44588c4df83749128caa9a9c80f945c8
- **79.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 80.0s; refs: 29347495e8524a09ba750384a391ea96, 01d0c80e98cf4d1d897915241985a1de, e3cfcb87c40f4705be0b01996b5c91e2
- **80.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1604; state="title"; refs: 3e54ad62f366429b9d2720e35b29858c
- **80.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1604; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f17ff7ebf01c4312ae582e3a9f172ab5
- **80.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 44c10e795b02479498bd419256897403
- **80.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6b6936c550bb4646970023753403a493
- **80.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1608; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 81.2s; refs: b80cee03c8a84b3580e64ad72db077b1, ce066d7fbe4e4408bc49f4faca05d9fd, d6a606261cca47bf9ad8b3a2768138eb, +2 trace refs
- **80.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 073edbdc4b8446218cc24f417a96f25d
- **81.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1628; state="active"; refs: c489f04f01e049949f41bc1da52768d5
- **81.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf78e94407bb4aed875d0ad3594b4a3f
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5b0b89fc312741a2a555dd42c2243f80
- **81.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd66143d46654a91931cb73d971a6603
- **82.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: c2cdd0592d6f4ca5a6ae93be1d669828
- **82.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 121c2a8cf3f94f1e8f78478a92ea53cc
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 611f51c753da4779b7ea649218ae2841
- **82.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 1652}; refs: 31af72c7cbf74adab345f4d0ead99f2f
- **82.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fbc55d0f3ec24e37837c7a7cbadffecc
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b7107814d1f044528a05f5ab91762feb
- **82.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 142aff594abc40acb1c2c4568bbf1389
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b1151adc21ea4e4f9c844a41e7ec3bfc
- **83.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fba0f3636ba143e1aeda27f228ab2d9d
- **83.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e22ff31bdeaf41ae87b00395177983db
- **83.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e11792ad8a2844d38b8eeabfaf2798f6
- **83.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 3b7274d4f60f4544849224686bfbec3b
- **83.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51325d0f6c974936b66ace95ce39ec3f
- **83.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1668; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f40ba2d0a4454309b8be9019873ad20e
- **83.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5140ab919e449b3a4f6812ab123877b
- **83.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1672; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: a98d664826da4eb5b5e0300b411789d6
- **83.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 534cfdc4884f42bd914e631203a0e95d
- **83.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1676; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b43c1ea816d14d888f8f8c488adf43f8
- **84.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b748cbac7c334ce6a2adb67522ced611
- **84.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 2b19ceb0155e4ee2a0666abcb6fc306a
- **84.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 579f69e77fdb41d5aa1e1e6909ac334d
- **84.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7d5e72fe0b4d4cd58d80dc250ef3d347
- **84.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfe197475a484af58ffdaa56b6a83b57
- **84.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: d6b9ed29570444ee9e95a1e851876eb3
- **84.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b244574924b44cb8e8b949a88e04de0
- **84.60s | G2** Lifecycle active->title; obs=gga-1:off_line:1692; state="title"; refs: 970ed49b0cd54364830bb46e8454777f
- **84.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1692; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7289c34a2f2b48d4add86b84152b99a0
- **84.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1bc48a3dc9f54c98bb3caa0a9d5dd7c6
- **84.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6a46e6813954a438f1e3fd5e598c93d
- **84.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1696; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 85.6s; refs: 35ecb659236742a0ac6a88fcc918477d, 772ee75f239f4fcc8b445b8410747897, 0755a425056a46b981865a741f7b8587, +2 trace refs
- **85.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 88a0b074b25f4265b9e16b73aef7bb58
- **85.80s | G2** Lifecycle title->active; obs=gga-1:off_line:1716; state="active"; refs: 34f458564b2d41d38d5a07af4554a662
- **85.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1716; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 87.2s; refs: 8820df7c7a6c4b6f9972f965d43d95ee, f29d1f375d4043c6b93efa57b5ce7c59, 7c25e9b1ac5a483eba5514f683a7f36f, +5 trace refs
- **86.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 62aa2388c8d14dadb95613a777e6424b
- **86.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ff181776b294444386ef95f0c2b70ad9
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 88.6s; refs: e824904c0332436eb66690d5b8b72b95, d571611e7ae34e6e9cf88b8dc1c77026, 8044f622eece445184a055b10701e3b0, +3 trace refs
- **87.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: 14ab79e7b75742e1a27c65e7176f4768
- **87.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 098c2b9949814caf928711f4d7d311d4
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d8a3c3977cf249c4a92f3b149def62bb
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 307, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 2a06ac9e8def4afbb3583e6625cddf54
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 90.8s; refs: 11c189cc600f42a0a5ec66c156222b63, beca47489fac4e0fb40cd914db54af10, 944aa3e196b04de9a109f082e5988a0c, +3 trace refs
- **91.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: abda2d2181db4b9093e81633c6e317eb
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 307, "y": 320}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 92.2s; refs: 77484cf9c13149e4a3bfffe7a88b5076, ae47c6a5c8a14f58a4597963e654af6c
- **92.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2cbb4723109b449b825ae24d859b30ae
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e21586c28fcf4c3fb4f0d38dacd03c4b
- **92.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 1856}; refs: c4095898d7ac41d0ab93aa4e9a850ba1
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7cfac307c8fd41fdb8874fe974d04526
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3136aa07f0de45a39734945e93e5b22e
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: dbd33be2a0c54234a5223ed9cf7a1d53
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc5d1e32e30a4f22a08b7d76d232f50e
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5caf766919ad46e381bd90758c350701
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c23fd00ea449449d9e0ccd38decb60cd
- **93.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9ec44a89a26e4682b9026910ecd59981
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e84970db42c402883b6fdaa0feff8e9
- **93.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 82e6915e60c444289f2b1eb481d0c3b2
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2c25ece9b664fdba18af6e10a3849e9
- **93.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b710a746239748d191f54db7b3c4faf9
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d617373b056748858feeae786bf0ec12
- **94.00s | G2** Lifecycle active->title; obs=gga-1:off_line:1880; state="title"; refs: 7588cc33424b48ea8206f17f3639913d
- **94.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1880; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e198660713554bdda73393162803df50
- **94.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 101702f77baa48978163fb90297dcdc5
- **94.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 32af6fc8880c45e5a5b52996e2293367
- **94.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1884; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 95.0s; refs: 1dc357aa3da9476a8590dd729c780e46, 84c7f908c9854fe6ba9d0dde0625ea3c, 019339ddd22944de892f8b3986c70fd2, +2 trace refs
- **94.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 700ec37d81ac43579109e87fcb201d1f
- **95.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1904; state="active"; refs: e43d82d9c6c547129cbbd2e11f8d69d2
- **95.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9a88d8e57bda45b0ba70990a47f4446f
- **95.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 1908}; refs: 2ae9e373835243e3beb6e47b65d605d4
- **95.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9763145440ad49288c51f0084567e24e
- **95.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 685969f72918437ba7358bd6a42e2df3
- **95.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0439c43dd80b4354bb9b983a6639cfbe
- **95.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: dd0ae953532b4213856c69f5c6f95377
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c59dd376dda4bb88997446612ff913e
- **95.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bfe9eef0d78438f8386ff6003324657
- **96.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f6cd3da5094646e6acd8075d32afd975
- **96.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1920; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c4323c8945924a66a5120f55ed422a95
- **96.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3af6ac7b8e4d4717ba18a8ab0c84b390
- **96.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 198fa5206e544aa9998a87b15a03341f
- **96.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 85425b2e4aba428f82542723e06d3909
- **96.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1928; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 97.4s; refs: 969e006ef573470cb1af0d3dfee3c441, d8cfadbfb86b443ea0c55b52f477c338, 51446d5eaaff453aa2c08bcc143b6a45, +3 trace refs
- **96.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c5201c7b5b484ab2bf4a8384a78a6154
- **96.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6f83f2676dc84cd4b5d02fb99e4225fa
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 98.0s; refs: 3e4b9d1cb7df47fdaefff610de93ce6b, a87e78c2bdb34b4d88b01fe41cc5928f, d9d896fdb6c94ca999c2f0645f8972cb
- **97.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c90efce46a614deab03b6a131b076b8c
- **98.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1964; state="title"; refs: e1c211b5ae594087bfcfae467506c702
- **98.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1964; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9e63d82ddd7943d38d40ac3872e81a74
- **98.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: de33fd0fe07b49df987996e71da9b6a3
- **98.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77057240c8db42029d65211afefe11e1
- **98.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1968; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 99.2s; refs: 7eb621dd159248209fb6b2df14ca30e9, 0879c4bd5972491e8ba4b40a8abd8356, 76ff6d6db7de4522baaf33c0d8c79484, +2 trace refs
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f65a67a9580a476dad22d2f85bab6a73
- **99.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1988; state="active"; refs: e39ccb4f74914b3ab9bb42935324fa98
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 100.4s; refs: fa35932e50ba4831acd19a2e2c6bac6e, 88d3b2a6c2e3417a8ba04f121f1bd3bb, 9d19f353b08b493686867d7a139932fa
- **100.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2efa0c40e8404d0b8e0789e44743ce85
- **101.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 101.6s; refs: 291979308fd94d80bff8fa193c2c5063, 2791f809a93445dc8be28574e9b9e94d, b5bb063098424d0fa094062f40632a08
- **101.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 320], "release_at_end": false, "start_f; refs: 7f2fa3885a20459b9a20db0baf5b18e2
- **101.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 319}, {"buttons": [], "duration_m; visual=unclear; refs: 5af395cf6c514542b615f242560bcff9
- **102.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 317}, {"buttons": [], "duration_m; visual=unclear; refs: 2aa0a9cee08242af82a03f3f37fa749c
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 316}, {"buttons": [], "duration_m; visual=unclear; refs: c7f5ddba8750439a907d8953720b8aed
- **102.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 74bf0b6c959d4a79af02732319df75ba
- **102.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2052; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 102.8s; refs: 6652d763052f4fc2a45d156ecdd56ca4, 7437f407e7f1469389cd959d914186d9
- **102.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2056}; refs: c9ad2bf6186a47189a304636a02add20
- **103.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38b3b73eaf5f45d392a6b151924c731d
- **103.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a5f017eb70e448f9ada3e469ce908c69
- **103.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1bd6234ec30347d88994e82b1a04ed28
- **103.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3fd6591480b24a00b4e5b4e8158c4062
- **103.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 500fb2ce16664de5b6abd04ff89b98a5
- **103.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2068; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 47f254ee21984e6bb7ed0587f5ef92ed
- **103.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43d816d9041f4a518a1550ab252b4229
- **103.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8192b459254042c1b114c108a227e1c6
- **103.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c74ecdbd291d48d9b5cec1bf4af1de75
- **103.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2076; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d9a8c7f5aca46db9e999df3533309f7
- **104.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a07a538a0b2947a3ac9eae81fcc1d236
- **104.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 76d59904f99242a69dee16b69c156fc8
- **104.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e03530a07eb428380dc056dc1f72e96
- **104.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2084; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fd4a3d42dd104909a99963cb880e9af1
- **104.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e266e834d28548f0b5effb9cfbd00e5a
- **104.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2088; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 65a6336bb4cd4ff1aaba01d2c1783a5e
- **104.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a7539b8749146588c15a42e2d119be0
- **104.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2092; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 983d7bddb7b54e8aa08ac347df3c89bd
- **104.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4305eda308c042919370153ce20599af
- **104.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 50fa830ec02644a1afc3ca528b6e7aa7
- **105.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ebd0e84d76e4061b960e9d9dcafeb95
- **105.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39239a7ba2574665b98e4b184c6413c4
- **105.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8fa48b5f7cad4effbd6cd0f87f15f235
- **105.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0127211d7ce04865a504c66e499618fd
- **105.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 75eda02a7ffa47029db0443cd60ba4bf
- **105.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 03898d25ba9544528f6ed31c219c2603
- **105.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e58d63fc8bf240949b0a8376710ce663
- **105.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: b0f82537a9924f61869acb134c3b0b5a
- **105.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c405238530f94a77b1703a640c0c763c
- **105.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8537c4cbd22d49c4a784957fd1b7c82d
- **106.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3357a7ebf7e94dd29755311f94783d3f
- **106.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2120; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 93dfa76404fa44a7b17e18a84b247dc9
- **106.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9e4af9d5f72f47a8bd24eee4a22061d2
- **106.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a372ff92e178471bba742ef8bcc6af05
- **106.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6a2d0eab95e4b3a8c6dbfc934e1d302
- **106.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2128; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 154d9cfdf8b84af182156aec31ace037
- **106.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e72dcadc1ac424d99f0be8ed948eeb2
- **106.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e936d8f28810470a80afe10cd6ef3544
- **106.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30b4e2d7fee343dbbee9db75c3b890b3
- **106.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ff0c2008e15648fb9730eb5b05e6d134
- **107.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed0e0130c3174e48b742fafb402fea68
- **107.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 675cf4ad4c8b4cf890b929ee489005f5
- **107.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7e883c6d5444d93ab9bbf704da25d0b
- **107.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2144; state="title"; refs: 442ba578bbab4c759e9333f00fbb4e67
- **107.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2144; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6a24ec36a284449489cb78d4665b5a2f
- **107.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 2e8e797e952145a997b9b62b8bd206b7
- **107.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0e0aac899c454cd48d590e8f2bca3a8f
- **107.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2148; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 108.2s; refs: 4f66f92aadb94614bd3bca48aebde759, 05b0dedbf74c44bf8204878d04d2049d, 5ef38d1f1c974f2f9c68016883ae63f4, +2 trace refs
- **108.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2168; state="active"; refs: 651a3cf4253a4800b4b9a11b7b37f0b3
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 108.6s; refs: 4a3f1f772afc44628a392ae9d9425aeb, 48674d02f81e41dcb6f43309ba04e82b
- **108.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: abfd885d1b78404f81e71d58437bf423
- **109.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 313}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 109.6s; refs: ad47580a32ab487e9de407b5963e399a, 1cf848c29c6d42d5890b90d3a9b4c5ad
- **109.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 313], "release_at_end": false, "start_f; refs: d2f289837efd467e8182f592a266b8db
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 313}, {"buttons": [], "duration_m; visual=unclear; refs: a2fa48f9c76b407298be2d830aaaffc0
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 110.2s; refs: fd1e44c168334400b5b7bee81695ef92, 994284a312d64dc0a9df0fbd47c05fc9
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 313}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 113.2s; refs: da55e5d7af104121881e5258f388b95a, 629636a9224b47918ca415af179d5402, ecca7885b3d64f21a83ee164850a3341, +7 trace refs
- **112.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 319863d25adf4c0a9f9e89a0d7b04f7e
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eaae190f99f942d599614be0600fc7b0
- **113.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2268; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 41bb6d9652ec4b649dfcec32abf64337
- **113.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 77e0c2f8d1ad42fb8d447007e59db3c3
- **113.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 992230d7ea5a45aea1db620ec499785b
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: becbd06d332f4467a7ed5e9452522539
- **113.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa54567e546444e2bd39fe46dc3031ce
- **113.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2276; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 116.0s; refs: fb4b40628761488484302e1bd11fd293, 3711355f990f45dfb819439cfc589c93, 2721eb627e3a45baa0db65810d824db3, +9 trace refs
- **114.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 038c58d6efe747859356142d7e74f4a6
- **116.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2324; state="title"; refs: 50853e5e7e9d44c38b1aa6558fac334a
- **116.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2324; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 11cbeb204cb64101aa40265b914f07e1
- **116.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 441063408adb404a9d555bfb0f2459df
- **116.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2328; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 117.2s; refs: 487df4bdba2e49be98434e874b1988fb, 946aa43d62bf49c1be2a532b10c52664, fd570cd94b774bb3b9d818f28e600d80, +2 trace refs
- **117.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2348; state="active"; refs: 957163765e70487cb524249823566c53
- **117.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 56377bee2a6c4033a33721a75d78e865
- **117.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 2352}; refs: 46ea861fc3dc4aaf8dafe7aa4fc8c828
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3f96a4f15d448219b641e8e19adc7e6
- **117.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2352; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ba8fa97582424f44aae9779c4dbd4130
- **117.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2ed9b445c4949488027770f743a4b05
- **117.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 932cbc153f904323ae0200a832abb49d
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9151fac536b445d496c78ba819e032a6
- **118.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f6fe29ba0545470f8c4fe509555824ce
- **118.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: da32a58197174e00b529be6be82259f7
- **118.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 572d87279fdd4d2a949a2b86d13d9ea9
- **118.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6683fa6d9d5649c78f349c45af034673
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 313}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 119.0s; refs: 10f45b48f8544c87866b7bf2b309d06e, 03a5b8b40b9f44539b545d642e424830, 319ce8253e09450f98c639b88429d970, +1 trace refs
- **118.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [307, 313], "release_at_end": false, "start_f; refs: 1b85e1b919494aa094eb783fabfb25d2
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 307, "y": 313}, {"buttons": [], "duration_m; visual=unclear; refs: 616c7ecbf11b4133be4f8ffd0a770317
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 307, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 119.8s; refs: 329a46a3b6aa41f9813896b7ddef2461, 59d21d1346334c9ba9f7cbb3821f09e9, 8364be0857cb449e843995e6e6ba5875
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae593796cdd346a386acac4e327e673a
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9432f05bf62544e6a4ad2791ff3fb83f
- **120.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: bad0b0ebbce84f52abfba96a8297451d
- **120.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2408; state="title"; refs: 08d77383d5ca46dfae6a71d0f04e106e
- **120.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2408; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 45270ed9153641c59bc9e67317792869
- **120.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: cca01f2f003f4c0faabdd6b2f0f92270
- **120.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5f46aa6c871e4536b1a719de4564784a
- **120.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2412; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 121.4s; refs: 70948c8f61304d43a84e111219cf1ed5, 9c0c961177934926ba4c0405178a8bbb, 74a0c048325b4330abf832fd4dbaff0f, +2 trace refs
- **121.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2432; state="active"; refs: b65d0ef0ff9c429ab12ebda93facbb33
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04efb1e2b0ba418781c9ce40d31f9526
- **121.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 256002ba77a645009786c9998f73d2b2
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: f033189ba2394b9c89c8d17358b536d6
- **122.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [309, 310], "release_at_end": false, "start_f; refs: b784bb93308f46e08daa0ab912b7a542
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; refs: 02b5edaa2a5745d98114877cb43e91d8
- **122.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cc117da7253448588e3e5d3c48e9450e
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: bccca62f35d14fc298b5a3dc92792e3d
- **123.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63f04b54cbe148c58156dad3f0a9578a
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 123.2s; refs: f8aed177f53647188af134e920da9388, baed108b12494d61b6e2098dfcdc401a
- **123.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e1dc21028bfe42c98cb53679ae8863b8
- **123.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 2476}; refs: 5e1e8d8257ce4593bf979db43ce01eba
- **123.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2476; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49f7a0de481e4e5e95e1b0fa92fb175e
- **124.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fec5cfe9b4b44374abe9a15e7ea26245
- **124.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 08bdab520b94403a83831a656bfc9c8c
- **124.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83f40f381f3344faba05065ec4dbd4ad
- **124.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a18706da0eb543deadf6e1ef21eb6571
- **124.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 339e65f549884196b0aa8bb308b1742c
- **124.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2e48472a15fc42e39347757ac1ace3f3
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65e96981cb3d4fc2b19014c522b1a2d5
- **124.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b50a128db9e34e52b2052cc30e79a549
- **124.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd26dab7d7724dde8c5c434ce98cd2fa
- **124.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: deb33f790adb467380b2d3e3fe9b33fe
- **125.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10af33bbf2aa4c9da01863d776e1cbe5
- **125.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 022aab6cca04497080fb0720a279ddf5
- **125.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 880d14149ed24ea7b2f5efc4ddd35c8a
- **125.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0545855bf8cd4cae91b5fd6c6f8e3d98
- **125.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6353fa11678c4db3badf85e8a46eb23a
- **125.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d300218b07e446f997eaffc35c0dd3a
- **125.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cf57ca48b0904c0cb5ca5dc761723fa2
- **125.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ce9fe1604bcf4fbaba8c276ea27ecad1
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9415a5436ecf4d7087f1f41312388a5c
- **125.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2516; state="title"; refs: e4cf87372a6948aaaae110d47f0fd8c5
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2516; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 42d155299d8e49648cbcf40750da296e
- **126.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 88d03144e4944b82b82ef615c822b97e
- **126.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f3a9bcf2569a4d31a2f1c83b5ce2451a
- **126.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2520; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 126.8s; refs: 0716b849bb72417eaadb03415c38b801, a6d2a17064f34359a42a9e92d1e8dee6, a4f95e272ba94ae894361b48fcedafee, +2 trace refs
- **126.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4f04cd6ef5b41e388dc35f0573dd02f
- **127.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2540; state="active"; refs: c1d43af4c0c8476d96ddbfaec8d9ded5
- **127.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9dfffb1fbbc542afb9fc23b031691bcd
- **127.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2544}; refs: 6f201065e2a44f05a31c209e9840ba07
- **127.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b441efca9a74e1790ee244bc02736ff
- **127.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2544; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 549a87bb6a094574a3fe9120be1672b2
- **127.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fddeeddf5a944525ad6c4f43230b5e89
- **127.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 670516859242481caca084c4936570a4
- **127.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d1eec39a6b74971a2faa38d97f61a9d
- **127.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2552; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d879968edb5348a588dbc22b17677049
- **127.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c88023661104ed4ab8f21ada64a7ab8
- **127.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2556; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: daff1f0608d54d6bb1e93172917fbc84
- **128.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94d38be4be6a413cae119a903019eaa6
- **128.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2560; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ed9264d773c440a8404c0396448c83c
- **128.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df2c8d7e13d74d54a26f6a4b8487335f
- **128.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2564; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 128.4s; refs: 0f88996f86c74bf4bad9988995657ee9, a794d58156a44becb092a3c24a87b922
- **128.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 9da97cfb237844b5b9a086078ca7e33b
- **128.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1032b0a5a9f2493abcbf7a74f0b72f59
- **128.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 15 times through 132.0s; refs: d63e174ed0fc43459345d631009ab757, 638c2a299db54f5b83c56cb3d67349a7, d3700ec177f54b90b1acc81da4f1e815, +12 trace refs
- **128.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [309, 310], "release_at_end": false, "start_f; refs: 43fa33ffea7f4aaf9a98f9635143b384
- **128.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e74f60700ab4ca59ffff18e97d49d5f
- **131.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 23e2b21d55e34c1da46fa2228426be7e
- **131.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b72f532233441beb4b7455d5cf6fd85
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; refs: 0d4bbe99ea7b49498cb734afae007153
- **132.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 309, "y": 310}, {"buttons": [], "durat; visual=unclear; refs: 56c17302ad664f058b2698b93ce7a3ca
- **133.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 309, "y": 310}, {"buttons": [], "durat; visual=unclear; refs: 78ae423f98224c19a7315f3a51c6e57a
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; refs: 4d27b5b3f56645fba7ec52f13eda8cc4
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; refs: 987cb3605279490797e7dc94a732524a
- **133.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 88799563bcd44efa983edd4436cde041
- **134.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 2680}; refs: 317e7c40242e48b8b9517c6518f1a331
- **134.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 462fe1c79a244876927a83222ffd3273
- **134.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1193824124024b0a87a684e8a16466f2
- **134.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 02fab74530b848539bd985db0b7c8587
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e85704f9eb2046caa8ee2d7fb253d178
- **134.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8ec4624820645228fa28e0d55389023
- **134.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 301a60cfccd848d3ad60bfe2543cd42a
- **134.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e2dd42ef271541d098669b0de3dffe02
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0be840f4a5a406c827a852d0c0d8b69
- **134.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f24b12b2ec3643af8c23ba48f10d2bb9
- **135.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86fb6d45f2da4274ae298eded7e0304f
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 03f586f6a499415e9c5a36339b989d08
- **135.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ee77a268bcca4bc99639a37e68b99c75
- **135.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f698119d5fe44e583625bca2653019d
- **135.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 670dd4d57a73415b98cf5ade8d5edf77
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: a8418b8aa156489d9d3938547c11d822
- **135.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96318010216c4ade8f947e044a6565b0
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 49dc81f8618e43739f6eaa172ea1504b
- **135.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 349540ccb2ca4af38418faa73d355ffb
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 1854d97660c844fbb8eca4488475fcc3
- **136.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c2b819922894a16ae14c6f8d8509a3a
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0eae980c32ab405e9bf35fed3fc4d20a
- **136.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3c31e99e43e54d2c9352efc869624607
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ffd1ac53f7254bbea884245d8272d548
- **136.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 524381a46c9c421593f82976452e3df6
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd811a623ad14b389bdfc360be53d472
- **136.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a838df695294410a0cf1ea88b2e6583
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2732; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0dc061093df34d68a85b55027f9070c3
- **136.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 35bea0254f5143f78172e0a6282d6fc2
- **136.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2736; state="title"; refs: a82a4aeba041430c91f24139f74721a2
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2736; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 378fd722636140cea68662790515d3c3
- **137.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 14558e1187a04a7e9cb594df1c1b9f78
- **137.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1c59dbcdded841c1bc3743c09bd8799f
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2740; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 137.8s; refs: dce5297b0ab84e52b56e2f964d7e3ada, ad099a67d07141f4ab62dc85bfc50c8a, 4e94c6ece0eb468599fc6c370025bf65, +2 trace refs
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d88f89ea886647bba35fb0037293b19d
- **138.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2760; state="active"; refs: aec3d84ae16b42e08b23cb9b40f921a3
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2760; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 138.6s; refs: 35626f267b35460282f862d92252d0de, 9cc3eae402ce45de899b827f9441eb62, 5170d4ec87a943958c0271a54f7f478f, +1 trace refs
- **138.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3b0e745f3a3a41b58d0041aaf4de8822
- **138.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 42aacdae8d78414289da6dea32781f7a
- **138.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 19 times through 143.6s; refs: ac4f9149d19741738bd1bf5c56bde89a, a663cd831aec4585ae575c54b6c0b6a6, 618a8d620f654b858835d169362181e3, +16 trace refs
- **139.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [309, 310], "release_at_end": false, "start_f; refs: ecf58b6dd9564f38ac9f96ebd5738c1e
- **139.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a686b9cf274d4d749e9eb3d79ceec0f0
- **140.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dd6ed2bdc3f549ab8cd72769b23197d6
- **141.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 100b6183f20744a88acc0705c38a562a
- **143.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: a46c2f01fd4e4d309e0b24f76a6e7953
- **144.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a5c53884566940c18adaca34606d348f
- **144.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 407fe19e24814e7d8db6466c76f94502
- **144.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a45bbffd7e1e4b72aa85fc1f3cda5041
- **144.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bb7ee01463924489a49bbe6023b78189
- **144.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2884; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 145.6s; refs: 4ff633a70e1c4e6fb59d35a5d0ec9d96, f35b2bdb9c45474ab2e5dde35d3a6919, 217f37020be74698879097b641e5d207, +5 trace refs
- **144.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2528e4405e004b81bcbe172881db8bfd
- **145.80s | G2** Lifecycle active->title; obs=gga-1:off_line:2916; state="title"; refs: 13634ccdf0304b64906a32a3feee349c
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2916; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9eb99a7374cc4c5b849877bbb0896834
- **146.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e4fe64b20b9c4d91bd4ef86560ef38c8
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2920; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 146.8s; refs: 96540150e6ce425c8a513ba1d7238a52, 7a3cde212d834fc8b5ec99dcd141c3ed, c0dc13bd13cd4f6ea1988684f935291b, +2 trace refs
- **147.00s | G2** Lifecycle title->active; obs=gga-1:off_line:2940; state="active"; refs: d90ff239b8da43bc8281ee7f390dbf67
- **147.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2940; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 148.6s; refs: cd50b8bfd2894bde9c05077db64f4927, 48a409d9447e47d0adbf95f41a74c967, 6283efb75628474d9077fba8e5b8c726, +6 trace refs
- **147.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 540be4dee995485ea18c1920e5c39ce1
- **149.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 2984, "steps": [{"butto; refs: 48c4143c9c564509be4002a9726de412
- **149.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 22a473f1584f47b4a721791756e27f4b
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 18 times through 153.6s; refs: e24cbdcc99ce4c7597bfb5eb6843fe58, 4e9e3346f36640a390a0339447945cf8, b2c7c47e89b4491fbc2a879740ba894f, +15 trace refs
- **149.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88a9d92f0b504e6986e331dc107e58f4
- **152.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 78445e09c27844eabffc78fb82834a31
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 731d491ee94942f6846ee3c5fcd243fc
- **153.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 730fb8470ea040be820f29eca6a1ede1
- **154.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3080}; refs: a269877db24e4080975db9c066b8a37f
- **154.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9ed176473dbc4cdd85784b96304bfe3d
- **154.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c7bf4563f70450dad3a41b86a9f1e53
- **154.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 24d7fe3613fe471987a7cf033a532a83
- **154.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3e2007c230ff451583f8b1119ee53956
- **154.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aab4d0b64d8b453db28550705f70f176
- **154.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 306cd059581544c98af4cd8dd71564a1
- **154.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3092; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: bd8703dfb3224818a28ef2f16cd3a02f
- **154.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46e2e1c49b2647c59d546276c7820327
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 62e9f4bac2c94a589ed01e6572b38207
- **155.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e72616dab9f45219a9912770090e93c
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3100; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 838f7be97e9845c786d9a7ecfba19263
- **155.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7016e8d44b3c4007af3983ded2820ed4
- **155.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3104; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 05a70b0c783c4c2bb094ba4e18008ac8
- **155.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 941cd6af51324923a380966f6b63b496
- **155.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0f23d9791f4c477a89e96fe4baae9002
- **155.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6957063b9ccb4f6fa81945b7d304eb04
- **155.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bbca2997980a40218c1fd6a7b9951f68
- **155.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 13fa7749864d46cf9e328eee1ccbe53c
- **155.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1e6636f51dd44f57a2708e9b9a8418e6
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 479e2c8d22c546339619557e19cb75c7
- **156.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b02e3a91edaa46fe89fde52a210df5b5
- **156.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6f9a7ba999ad4678a3ff188ded2dd733
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 747c62a0cdcd423ea57265d654c0434a
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b69822309fb7497e827dd6d14454a856
- **156.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1462e5cf9e034e4d936468ad93c04475
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6012d47e026a4c449784aa24989ecfe2
- **156.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 58d87aaf425940e2908942dfa33cbf09
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20c401ccd0eb44148a0fc1981a176c06
- **156.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae417513763348fc9861eb377c05986f
- **157.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 011ea9269a1b4c1db9bd438a9562fd0b
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3140; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8feaf6cda6944eeca23a395957d010ee
- **157.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c8b2025ee5f42b1a39690a8f353dd27
- **157.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3144; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 87da8a48acdf48babeacd8a4957fd755
- **157.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a71b0b11a4504eb3af5ad3ba1918fc4e
- **157.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3148; state="title"; refs: a218e32e37ac46f5a6588e4a86db185d
- **157.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3148; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c66bd0a153f548ecbfffb3c903ebfe2f
- **157.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 06209538ad8f43b18f4be3bf3399d62a
- **157.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f753627a035b468d92c7249e6fd3cbce
- **157.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 158.4s; refs: 2db961839d684a0397323f21d0045778, 2848a1f13cb843b6b30e083ccaf46597, d288912d001840a7a78747591de7485e, +2 trace refs
- **158.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3172; state="active"; refs: 9122c06d7de3466c8d9f2bfae535ef9d
- **158.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ff703f4b0cb4c9db8314969fc6812da
- **158.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3176}; refs: 56674623b3e04c9b8a55695900c111d3
- **158.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8934fef4fd704ba4b09bd303db32c58f
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 21 times through 163.6s; refs: c042c68d153d42c082db83aefa077f52, ba71a2d1b00a472394be4ba827216b81, 1bdbc85c48fc4fa6a981a909d34c4781, +18 trace refs
- **159.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [309, 310], "release_at_end": false, "start_f; refs: f1d0f126ec794cfbaac91a9b684af310
- **161.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ba986c156e9a4be09c2c732e21b2b931
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 654ac855dfec4c568dd9f1d12e1b1b7f
- **163.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: d5413b68cf6f4db1b512dc74a28b29e9
- **164.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 3280}; refs: 247bd18189674a378182ee35aa642ed5
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 770b9752e0424ca9adf36ee272f6e8cc
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e596acb031e435b9f75eeba667c2091
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 1d8da75906cf4bd7a8ac152c469fb0a4
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4280447f42124647ad715b1a0870a5a5
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7b8bf0230624a0387f94a6b281f9f5f
- **164.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4f4c684fb21a4a62aeec29528a35c646
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4e25ca18a7dc441698c928027cc465e6
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a8b23fd23cff46a1a341167e9b7e536e
- **164.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe1ba3e623ac4568875c847054df93d5
- **165.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dee6f96945fa482eb3d0807ced8831ad
- **165.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 57de6a0b87b3410888d6728bc40b4b9f
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dda6c383c4ee4d4688b3725971e74f24
- **165.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77cdfbcf7b854370b1153a2b1ec192e2
- **165.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e79e1e188ed4182a3a8a852c769cbe1
- **165.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 87e019a6a65b41c4a8912d6f88baa72e
- **165.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36942aeefabf4fd0aa0d2cbe0649e98b
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f488dc36806241cab4ec6b3ca102a2e7
- **165.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3fa316cb73a48deb71952ba1e32094a
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 03c5e523e46c4e32bd2cacb731727bbf
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 570a1ff2ba784deda6987f5c4c9d39dc
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 691da88b92684336b71fa97f6c85c81c
- **166.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8d4f857ff4f43378835ae2edfbc2825
- **166.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d45a9b4101dd4b0c83cc3ecfe04afec7
- **166.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 32e111cbc08b449ab062238ad257a437
- **166.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43ef35d4f39b4adf9318b296924eb4d0
- **166.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38ca87306af944d390143748658f7a13
- **166.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3332; state="title"; refs: d001b7a346ba4d438ebde15fa2d84431
- **166.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3332; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 07d79908a8f84f378014fafcb7a793d6
- **166.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9f84646b9d134d038e5c83a031474805
- **166.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2cf88391344a462e84a397dc12d2c833
- **166.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3336; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 167.6s; refs: bd9932f798ae479d9c4aebae1ac0c1f6, 3332ffa549d64779bba6c72d6e760352, 09505e9dd6a14a44ae9057451a822ced, +2 trace refs
- **167.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3356; state="active"; refs: f191c580500846f39c9d165627e8aaa6
- **167.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3356; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 1a2e0a3b49224ac4b1b14b43579bc207
- **168.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 3360}; refs: 2ec0db84bdf645798e96befb800691f4
- **168.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68bbf7d2814d4e70bd218d955624eccb
- **168.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a150463c9eb47b189c343d2e302c81d
- **168.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5d2c1026f6c4d25a9d0001a2a819935
- **168.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3364; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 2354f8546a994c3198168a1b6e0d4b78
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed345d72a476488bbe09f5d16b73f358
- **168.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cfb76e03334f44f697c9ba6a2a51d1f9
- **168.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd033ba8adfe41d48f5a0aacd69305dc
- **168.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 4cedc0c20af740c795c44ef2d8e987a2
- **168.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e1444110b00432d8d5532b2831851d8
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 309, "y": 310}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 171.6s; refs: ba4cf4667eea4ae0b6d1df58d82a048b, 967bfebbfa104d218a089f15949dc7db, a813e90b96bc492bb579875758b6d29e, +8 trace refs
- **169.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [309, 310], "release_at_end": false, "start_f; refs: 21ae17d15b284bd0b1088ef2ba6dcc4f
- **169.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9da2a36246a341dcab74ec0d8fe9e613
- **170.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e083646b5da744ea8c7e5b86c130c04d
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 268e16b01b014028a022b6589708ab03
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: ce0736f273204742a70cb0aaec2d425e
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 314, "y": 300}, {"buttons": [], "durat; visual=unclear; refs: ba55c258c7b84d8193d4c0aa3a9c0a0e
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 173.4s; refs: afefa15540a44628b166657b576c226f, a6718007c4e04c518f71ddc4a907914e, 06ef048ad56c43f08563a6583ec29898
- **174.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e4ece98a75bb4e8f88ab6f5c51177e0c
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6eb418c73c6e48acb9d850f84fda7341
- **174.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 3484}; refs: 5168cd48eb304fc4adb756ed4e2844ac
- **174.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11bf6777130e442fb6bf0e2e9a152b77
- **174.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3484; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1b1a267ebb24234bbcfbbe737f35a3e
- **174.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5068865b412c4a2d974567288d5be16d
- **174.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: dc639fb3fd3f42338ab02715d3aa6d4f
- **174.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c45c9df7402b42c383838652eff60906
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3492; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2d46104fd7174ca4b3cc506320956f02
- **174.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 32f2e06b33f64d6c9520fb31882ad89d
- **174.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 35609ad06e6548b6b7d674620372ac69
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91160ac13c0a41d59e831402f3d33393
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5ac3f7f548ad40afb840aa2c821804c9
- **175.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 80543079e92c433b936a23da58d7b5f4
- **175.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 85ee1c5e184c4490bd22d7aafddac0c9
- **175.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3c029ec0d0a45f5b215844d6a1fff31
- **175.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f26f502bcd1c423aa79f00c3a63da84f
- **175.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e049dac71be47058f2fd1be1f2c7ba2
- **175.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3512; state="title"; refs: a770b5df6bdf4c20959fd987493cec02
- **175.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3512; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 42e5781aab554b59a4d07a73bc186875
- **175.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 12b43ae6d2364a14ba14b906b56821b0
- **175.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c464dd76af874b99a303a213f8c49e8c
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3516; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 176.6s; refs: f8015346527b42c0a6cfa2b41c44b024, 92a9b14e6cad4ab8b10b8e4b65a1b39d, e166e39fe65c41f4b77580bbc164aa23, +2 trace refs
- **176.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3536; state="active"; refs: e3c18a4b98ff4a25a06a3f58213b6a07
- **176.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3536; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 178.8s; refs: 1ae4ae95b0b74397b6c1873a6f05607a, 1324754176a945be885ac87ebd83fdef, 21ad007395e94f599b12f795fd4e0527, +8 trace refs
- **177.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6d237b8a1c33416f8428a64b16ed99ff
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 19 times through 183.6s; refs: fce2f0a2458d4c2fb8a5fc2fb4cbdcf9, dcf1559e8daf474a92ad8462b0aec090, 9c23be96c72e41f792471841cc306ec9, +16 trace refs
- **179.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: b8e3d9c05aab47dbb52ce8d6d9d92850
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a936558cd7e140059c90fabd59ef1687
- **182.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 178d14bc479c450fb313359951dfb612
- **183.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8ccd5d34793c477ea3399c1ee4ed0042
- **183.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 5fe0b95f897c44fc9d6f019ba13748a3
- **184.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3680; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 3b63dc18740a4d1b9a3ec5c0c2eddb16
- **184.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3e341fbd03684c29a7a10ccce68f401a
- **184.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 93c6d2bb47af4838af2a9298f4f48158
- **184.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c587fc82abd54debbb4879e3169079ef
- **184.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69c438d5fd1f44c89eee270e31b80fd5
- **184.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3688; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 184.6s; refs: 6a542eaaa74a46ce948b4fc21e72a46c, 214c1f9d6d7341de82add1e7f6435cee
- **184.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9fb0b8fac67444699e938c9a5f39db60
- **184.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3696; state="title"; refs: 7f0b708fa3cb456494281510e64ff86f
- **184.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3696; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2222cfde9cbd41169c4c0cc44e666395
- **185.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7d7ad6cf823644adab942b8fc18b0c64
- **185.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3700; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 185.8s; refs: 017cefd375fa4d81b0a1df456034ecb4, ede759046eca4b7aaf98d854f6d8e6ad, c2a2cefe4fae4d5e853b583b22f84db0, +2 trace refs
- **186.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3720; state="active"; refs: add4e43d4a714a22a2584dbc4c42bc62
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3720; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4bddbca4dc2f44f58eba18a973ec4321
- **186.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3724}; refs: aa2fcd63f12a4ffca40ba2b4d0033bfd
- **186.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2ad92c29712446881d5b12a508dba97
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e0ffed9969c14ba4ad5eba4696fdc497
- **186.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3cd2a33ca67476cb23f563f4c32685c
- **186.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: dc4b710a700a4d80bbc408f10220a004
- **186.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9e67682fc4e46d2bb0cb0740b4721c1
- **186.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e09449aaea1249f8a9d9aff4cdc64307
- **186.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6018db07a1304623a8a3395d796813d9
- **186.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: af2a38eca66b4c199e1d41781d1ca877
- **187.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f9026438038400aa094ae9adbfa23a9
- **187.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b16b58d08de74dbaa132cf6df7bd9a6f
- **187.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 08826be045d9406fb706654a1ba5ebb0
- **187.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3744; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 188.8s; refs: a8e420259da4402983d609d42de89454, 58a623730c84487481b292748e39529d, c3851b02385d4dae9ddb4b1446936768, +6 trace refs
- **187.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1c1ddd7a738742f9a41b4c9917a56b9d
- **187.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4e2b9500af1b466b958aa47569c9c2b0
- **189.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3780; state="title"; refs: b0ea3723b3c24015978b2696ed45f12a
- **189.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3780; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: afd8176f1bb64c18a19ba145a2b9c151
- **189.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 2a6c9f445a7f437dba1eeaf00cde5f11
- **189.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3784; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 190.0s; refs: 990bbb7257714fdc8f1e5bb58bc5d9b5, 04b70f4509784d5c915f3a9ba4f4c1e2, 06bc13506afb46a7aa8db850ad64ebdd, +2 trace refs
- **190.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3804; state="active"; refs: 0e175ecb3b8141b39209a91b906770b1
- **190.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 190.6s; refs: 24127f2dd6d942daa01724ad3510afae, b694b8b7528346728ddc6c1ed3cf40eb, e98734f8f8a8434fb7bca87e63add411
- **190.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e16603ba402b499db84c1a94dedd93ce
- **190.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd606068a6a34407bc83c7dbef1615b1
- **191.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 21ebb71d7c7e4e0680725a36c658eb07
- **191.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: fb20f65558534384b1239070937d6b95
- **191.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 950412a50c8c4c15a8d16f22cd3435aa
- **191.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 191.8s; refs: 6580357993df41b4a703dcf474dfed4a, 1edd9bffb2604f9db43e64dd1fd7bd32
- **192.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 93d7953358794941bd0ed4b99db302c5
- **193.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 88ead047d7f540e5be30c6fe3f673009
- **193.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: bb504cb6a37c4b97bee751bd0393cc81
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 314, "y": 300}, {"buttons": [], "durat; visual=unclear; refs: a89b70ad5b4d4e0998db68ca0a89737e
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 195.0s; refs: c6fe181b7a2d4100b6a82eacfab23b1e, 75fcc4f507614e7cb9646df79a061f17, fd3f4ae1d51645599719ad947dbd9476, +1 trace refs
- **194.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dff317b9d4c94ce3ad5a489c138a2306
- **195.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 06c8c9949c1441ea80b49a4ede7b06c8
- **195.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3904; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 25a9948c661e42acbd6650e70a22f558
- **195.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 3908}; refs: d801ba3fa1714da79e47948035dfed9b
- **195.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3908; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66c6db7e3a184a7e892b10b624a756fc
- **195.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86e5417cfc4a4b95b05ff4970224efcb
- **195.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3912; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ac68b30ee6f445eab5869f666b474293
- **195.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 92a14f37903a4c0a80144f19a1c4af03
- **195.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2bc5790cd9e14234ad1824fda066e17e
- **196.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f5b9144aa58e4151ae8227842cd8c5d7
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3920; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: dd16aa4b7ef041ad8a6f44474fa62088
- **196.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52d0a9081c304e029069ffa5c1e08564
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d27add4edef4a6aa1e219ddbf703f12
- **196.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a68d5155cbe74be5a736b411b16d3bdf
- **196.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: e666cfb5f57a4a8485dffd38542fee6a
- **196.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f4fe28b9e0448f39f64a226b152b61b
- **196.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53aee86c3d2e4142b4236409c4bb2564
- **196.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1ca78673f7f4237afdf7409317959be
- **196.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8d9a035c6c7d42f1ae04add292bdb765
- **197.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5581e75c30444fedaeaba6bb50ac3742
- **197.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d29a1cb5e464471dae2a7cd54683ff0e
- **197.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dab0f017c004b508d489adcaabc758a
- **197.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4a544fcc51044bebb2e4f868aea0a835
- **197.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9488e34178740f2861577b8f6f74559
- **197.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6aaa5bbb2f8f44a68c67599c2a6da155
- **197.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5067b6142dd64bb1886f353e4a93b15c
- **197.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3952; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 197.8s; refs: c4de41a7064a40cb9ede4f40db36236e, dae1a32b3e8f499fab6210902222f10e
- **197.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 38f086fa09114888a5c0689074654f90
- **197.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 794ab43995fc4e90bf3cef1b7c031f30
- **198.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3960; state="title"; refs: 80aa5a96388f4590b05ee452d638fb18
- **198.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3960; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 937dff5845e945edb00bd65e5bb29288
- **198.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ef389ac0370d4e21b81e04862f2c383e
- **198.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3964; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 199.0s; refs: c0509ef9a7a24b7ea931980cb2383c7b, d2aeac6d905f42898154c378253e6bc8, 15f460ef7a994b94bff092a92ebfc364, +2 trace refs
- **199.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3984; state="active"; refs: 3e4322846da644c990a293a676581d7d
- **199.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ec026d87b8c4404c9c7d902e199bbb6d
- **199.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 3988}; refs: 88a1811c55e944c7ab5f06b744edfef2
- **199.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 43c0768854d14046b11e92a1dacbefb7
- **199.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3988; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6d9b2b39f9414e8e86237c2737fc28a6
- **199.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be91807d23054af6ab1f3efdc41ed9a0
- **199.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1169645bc53b47e4ac565776ce3133bb
- **199.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7195fb074df942d6a3a09451d32647f4
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 051b6b9593ce41d29112194d0b93fe73
- **200.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 50b3bef0ac4b4f80b2e03b1791eb5e27
- **200.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4000; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 243c60ee532d4a3aaca99985e78bfc76
- **200.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c8c33934566467f93dc006523f81aa2
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 12 times through 202.4s; refs: 879acf6a43d1476cad7eefc944421008, 2825c4986cc742dea51690360c6cf19d, 0e6edac0e96147f499696b191cfb05e0, +9 trace refs
- **200.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 02d413dd653d4b24922ac866dde54e5c
- **203.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 048441f6c9a14ce1a7ae25f05d857455
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 1f1cb31a626d4b849bc44ac898e3ccf2
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1ce93c0013d488d8ecbe7678ca67d5c
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 204.4s; refs: 27dcd4854d1c45a69f81f0421bd947f6, 3e229289e0174777a793171626e011a1, 0f731ac024f8408881db9099f814ba50, +2 trace refs
- **205.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4104; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b8dcb71f309840a2b33f89f43e46f5dd
- **205.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 4108}; refs: bd39be29f91444f0a17a4a59eaaeb5aa
- **205.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4108; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f736e08ea94f46019356f531221ebc4a
- **205.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5622836aa74e4d27a156363f95492a9a
- **205.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4112; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: cda8d76c27724e3588ad494d0105458b
- **205.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29eeb426dc04449eb4ca08fb093fe72d
- **205.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 586d6ef2a4f34a42bb9471893a5240f7
- **206.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24c996f2cdf64cfcafbc70f07730d554
- **206.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4120; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 385312523c3a4720aba19c5764915faf
- **206.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da12e891927a48afba5e4b18346fc2b9
- **206.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4124; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fa46060c071a4340b67d2481e85a9418
- **206.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 033fc2ea0fff47c2a7fb086e77e24c10
- **206.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4128; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 207.0s; refs: fbb3b4eab4c64ceb8d6a6906c3e94190, 127fe43df33940f587624c08fb435a6e, 5864704b87be466a8ecda1f3cbbae5a0, +1 trace refs
- **206.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 35749dbb23054caa8273f2c4feef9d42
- **206.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55ff305f8049462cb9833528517a23ba
- **207.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4144; state="title"; refs: c2617c9e6a584e40bc7ca18921d53e44
- **207.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4144; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2e78bab05465428980eb3f93cb2459b4
- **207.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 2347b68c47a5462a83295cbdf24b8fdb
- **207.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4148; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 208.2s; refs: 6b8e4c2bc8d74afba3b0e6491b9d19da, ad31c946f20a4918ae9a7e29b1610280, 533b81901c8c4c61b1d5435592f35354, +2 trace refs
- **208.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4168; state="active"; refs: 469a94b811eb46039669ecce4e0db85d
- **208.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 210.0s; refs: ccef0461c4584292b5cac290fb7e9443, d2a41e7077f9445183585e2c1b4cb07c, a8ef79611d2448999884a2c37e96a814, +6 trace refs
- **208.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a8d39f8186874a528e298e0d2b2c9016
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 9 times through 211.8s; refs: eefb937ccc374818bc23c2e0b9fadf0a, db174d4bea21449a96f5d94d4255387c, bb3ca993d1904ca8ae5b3309508a2710, +6 trace refs
- **210.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: a7b1f1d24f9c4c749541e47f86a21d90
- **210.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 12aa1caabd40400890a7bdbab936d5e5
- **212.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 212.8s; refs: 7e0cd1964c894fa08c1f240eeca280f4, d7ade1f9b03f461f8dc8331e9556b355, f9100a90a672444f8cd1f8acf8c4e02e, +2 trace refs
- **213.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 314, "y": 300}, {"buttons": [], "durat; visual=unclear; refs: 613749baa6b0428188ae7c25a26b26a3
- **214.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d", "w"], "mouse_endpoint": [314, 300], "release_at_end": false, "st; refs: d385cf7525f94f0a844ca1ccbca96e06
- **214.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 314, "y": 300}, {"buttons": [], "durat; visual=unclear; refs: b2a3930466b848d48b5f1b52480dc9a6
- **214.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 214.8s; refs: 1df77a86dedf4ef39324ecc77e37490d, 2079b7f4fe2c4900bc8828ce04e944a5
- **215.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 7cc44a3feba44e1281fc9df2dceb1c0c
- **215.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4304; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f8f8169a2a99421981516ff2bf77e059
- **215.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 4308}; refs: 2715f827b7474249a92a26e8a71df8dc
- **215.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d53e1e40528a464b9f08095ba39fa6c9
- **215.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d96e460d23fd4ab8985261940c8f9851
- **215.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 2128f761c5eb48ce9ae5838e72ce0835
- **215.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa64348865cb4d9d98d18d592ec9eecb
- **215.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4de9fa24e2a42f2aafe29fca35f09f7
- **216.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95e553bbc0b34e2d8cf0d541f5ab7058
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: c2532af655de4625b6ceb2b500bae7bc
- **216.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 064d831791444f819e38ec415e457617
- **216.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85ab501cda7d4b678221a826c6bfb1b4
- **216.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10cb0f99d5e7404aac2c2a268e21008b
- **216.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4328; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 22ccbf39465e4953b710dc1e064f079d
- **216.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1d6698e9f026480cbd0b0f2c3d14d4f6
- **216.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5ecb5bfc9bb64a3e84421c9f775174c2
- **216.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4332; state="title"; refs: 698c481b8d894c7b8d717183e8326971
- **216.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4332; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 87e066f430274aae93a8e1f9ddb24abc
- **216.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 537c1875f7d84b3582a3585c20b76874
- **216.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4336; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 217.6s; refs: 666c491396f34014933f6d239d0a1e1d, 9a71a8af1d3545e5826e67637b95426a, 4a31823cd8a344379c47600973daf6b4, +2 trace refs
- **217.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4356; state="active"; refs: 56fa853ec20a4806bb27b2c0d9db5ace
- **217.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4356; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5a6d5f5575384f17b95b6d23a1991052
- **218.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 4360}; refs: 87bd3fd1ab234a03ae47059fb9ea08c4
- **218.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38ce32fa570a45b2a5e740973fecf205
- **218.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4360; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6aab0b2e104948ebb2db76eddf55a52d
- **218.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 675e428dd0f84a67a606b613f89973e1
- **218.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0c37aff1a71a4b1c917c994e73914d80
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c17f7138c2f48abb5d52240e130ec02
- **218.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4368; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1b4a238e86e4737b4b04eab02e4cec7
- **218.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a448cc8ed74410182da4a3d49e358da
- **218.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 3ba4822dbfc249949d4c7b78ee6b42ab
- **218.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44046ec950ae43fbb4f9e5c06ee6e081
- **218.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4376; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 120265006e894fa8a17a23728df9f881
- **219.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2aca36a4e0144e99b0c2cf4160f795a0
- **219.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: bb3d5eeee5af400187792da997a39e33
- **219.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 086f8b74104a4bc59cd4a13057e53103
- **219.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4384; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 015fda943b3a4208b44945805123cd4e
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e00c61ac59d84e6fa808b63b242b14f4
- **219.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: cdb55365419a47e38276f1aa1171fa46
- **219.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d940f79033e24ef6ac62c311d0ae0604
- **219.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4392; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e928ae6780314006bcf79953afae69a2
- **219.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29c7d28febe645ce83053f585e5d5d03
- **219.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 66691ad0571b4446b97698cfba410ceb
- **220.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d747d63d11c3481fb9abb90f9dd7f266
- **220.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4400; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6374cc48e1a94303a5c094982a193fd1
- **220.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bb8d72d4b7f42f1991333d7b6f26c57
- **220.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 220.6s; refs: 219cdbc4ca2b410888f990a6c310d4a5, 7c58b76826e24625ae3313f8347f6310, 00852958f2114d34838bd36731fd7d98
- **220.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3eaab2b6adb643308ac36efcc224c5a1
- **220.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4416; state="title"; refs: 0b6c5eba057d4d7badc17aa5c99bc703
- **220.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4416; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 73060c8d82d44dfd98a871a72fcf0ddd
- **221.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f0205552583544968faed771ad9ebda3
- **221.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a3c5c3466ea644c4b87e35bf0d51a4f7
- **221.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4420; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 221.8s; refs: 5692e7ebcff54f2699a23cd701ccce8a, 9e61f20e9f9a4fae9d8e08e3025e9a8b, a9c42fa64c1a4379bd2750e48f2963c0, +2 trace refs
- **221.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1cecebf5a7bc42dba658db7a72bad364
- **222.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4440; state="active"; refs: d5cb82f8ae07403e8eea2f7f7df79992
- **222.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 223.0s; refs: f46c6580c77340f5bedc7f8d701dd68e, 8305664432ff422fbf043f3bdb67cc94, c5111862e18d4119ac14fc4f2b764f93, +3 trace refs
- **222.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0f1d748638b649408a4bebc205395b84
- **223.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 224.4s; refs: 8c6ad241c76c4e1094ae0ff028079fd4, 3dc8715cfa3d4a659515120620c4133b, 37b2ca7edc5f491fa366b8ab459156ae, +1 trace refs
- **224.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 4a843b43c84a4cc3936d9b78cf5ba4ea
- **224.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 314, "y": 300}, {"buttons": [], "durat; visual=unclear; refs: 88b957ae4e134ab2a15eb8fe2f4a7be8
- **225.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 8db23c666c334d449c772dc82d5f7b87
- **225.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4508; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: b98240f3d4054afeab82a5f90ce82198
- **225.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 906451d789014d368c93fbe577a66963
- **225.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 13e782fae5624eea9053a809fd7a0abb
- **225.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 14369bd1d9aa4cf8b1f31123247c0408
- **225.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c9acddd3932437ebf3296234efda9a8
- **225.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4516; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 13 times through 228.2s; refs: 372c2b3a451e487f8fbdf0a6c26c04d4, 2fefdc2e737f4024a76aa3dbd0fe555b, 8b450daf78e94393a37319ba199e7fde, +10 trace refs
- **226.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9a5bb413f8de4ff8a4428f3c28631c3b
- **228.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4568; state="title"; refs: 6491822734f243ff8737fcf1315dd153
- **228.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4568; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ef0c974b899649afa2e2a83c7ef45001
- **228.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9b6f074d9cd0443fa0f6ed8b58ccf865
- **228.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 229.4s; refs: 4f6c7f5705fb48b8ab4af2d6d7cb1f0d, 375b796535c846d599b9fda67300349d, 12b2ac9e69314b05816ec00ac8ca9d61, +2 trace refs
- **229.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4592; state="active"; refs: 339c75c47c1647d68ed2ca99445c4fd4
- **229.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4592; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 33ed6c24774f4f1d96d7c2eb1fba721b
- **229.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 4596}; refs: c44a3e62e4404bfb8fe8f835c99a418c
- **229.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a74769a47bc4688b27dd2ee4a0e829f
- **229.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 304db8579ce0430ba89cdac027b0fb6c
- **230.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04abfd952bd9407aa87cf1c128746ac7
- **230.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 57390f49f24a43a2a3161ba02aac03a6
- **230.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 96b1e37a3c414ec6aed69f76f310dd97
- **230.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f09591e421b4d338b7b4a9e67140146
- **230.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 934830aee6ba40d395521c2953608f80
- **230.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1468a4cd69d34e2485c7fbc8d11b8d53
- **230.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 59b1b5db96734d2a969daf590b1a5fd4
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11d94d35c3b14598b9a5c343c8adcc53
- **230.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: b75b8dbb9d6041a6b3411787302748df
- **230.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: b8795a81171545b28e6c78d1ca092e3a
- **231.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 659cb117f19342a3809870a9e67fa1c4
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30d56ea12826499e9ca9f09ec0719087
- **231.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 231.8s; refs: a8fe317e34114f91bd160b5e4a36b621, 3eb5c12bac584287beb8065423f290e5, 7a28c980fe7041f8b2e86892bb471a6e
- **232.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 69e40f54aeed4eafb820fceab272f9e5
- **232.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 233.4s; refs: 4e6eb3b60fd94aa9929048c1f18ce417, eeb653cf762f468baf2f2dbc08253399, 2f0ba6b49b414eb9b78319bcb478dc25, +1 trace refs
- **233.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e4d570d8185b423e82a919925066bde2
- **233.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 199e12fcee3e49ff9a3053306a0a7de7
- **233.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: ce39ef35c0fe48b0947edc0084614970
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 234.0s; refs: 11476373f1ee4a6a9521718775143314, 4feb0c30e6d84fa3bd467e6a851020ac
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: dd10ab88f21541a0becfa998a6a76749
- **234.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 235.2s; refs: 052e7856e37a4b1c92498c19c80b327a, 381878c21cac4c658f1fcec2b28590cb, ae02d5a0ac3d47f28e35e58585349fd7, +2 trace refs
- **235.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4708; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: a3c098a2637944ae9cf14863fad9ac0a
- **235.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8840fc9aafca4ef8b793bb72cc5d64f5
- **235.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ad7e142fe54a4114994fe7ea69a54930
- **235.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d18bc6e2ea594cf7b2a4859a0ca130a7
- **235.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5c2a0a7188cd4ac1881218bc55928f80
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4716; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 237.2s; refs: 8919f507ba174566ad97db4c3b443fdb, 3c823cf22a28461ca9654014a439ad46, 6a61f7ed91ae465f88ea769a32b86329, +5 trace refs
- **236.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6923fcda1df3463bbf79049755c7f6be
- **237.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4748; state="title"; refs: 2c4b5c7174ff413dad107d2f3c2c2ef9
- **237.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4748; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8088f1ee3ff246ccb570cb71082edc63
- **237.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e97f4bbf8a414991a984b11bbdbd9c43
- **237.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4752; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 238.4s; refs: 33f4a9204d214a229aa3a62a1dcb1819, dd0c1c3ba4e34e42bb16f82ac0e12493, b776e41add98446c9b3e76b3133a6d09, +2 trace refs
- **238.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4772; state="active"; refs: 9edca7fa7cee49699b96f6dda3f07ac4
- **238.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 633a648dac6543b3a962d95b97f806c8
- **238.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 4776}; refs: 15e7f501f33046a187a1c165e4b20405
- **238.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c1f36830317a4736a95cf2a2a3a7924b
- **238.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b4646b7843344cbb78b0515ca60be2a
- **239.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9ecd5f8708e4dbb85bc20a3f15e2721
- **239.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 38158c27b2c74c03944f075f4520329b
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d05dff4868f474ea6659d2510ac89e5
- **239.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2472f918417f4619b394b2b8a42d34cc
- **239.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 337c62637d724d36a63bf22a573e7485
- **239.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4788; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 52ebd5c7f5394a19b63258d74d1da315
- **239.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82fb8bb8584f42cc94fe3c16cf509528
- **239.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4792; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 331a8e5aece24d2ea63cf94803e548b9
- **239.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b96974a908ca409898cc440cfc175a26
- **239.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4796; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 240.2s; refs: 636ac0c134b346fc87234b8e193e8703, 5bcc8c4ad69e4db5bad0e7341a185e55, 812bf3a776d6468f9b619e5887833a66
- **240.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f4a6aa3b50244e3d9f3e7d64a0270ccc
- **240.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 39acacc00b524628b4347a957c3cbe70
- **240.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1076ce4a2a2e4758b3ae72093b2434a3
- **240.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: da492c45c273421483a8be06f2e1b54e
- **240.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 325a7606a1a546da82610ecd7de92e44
- **241.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 28ce9ebe230544d899d06ea17ad61053
- **241.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08dfae0b01934a73bd4842f7f305f911
- **241.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 159247ab814544858470f18b37e24475
- **241.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4832; state="title"; refs: be596e8c7857420497a3985b56d4308d
- **241.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4832; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: fead5511a9c049d8b992fa332f8ab3ef
- **241.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 787c495106f34d68b9bc0a8500caee7d
- **241.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 36c56cd07979448d944a09e2b43725be
- **241.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4836; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 242.6s; refs: 8839b2309f3648a884be601d98069da6, a4b159d8708d4ca7a62f0d4d07848b96, 6fa053fe04a94ba9bf4132d9e198978a, +2 trace refs
- **242.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c779bc87a0c443fa53088d63cfcc709
- **242.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4856; state="active"; refs: 440640e85f5042d1b5ec99736deb1130
- **242.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 245.2s; refs: 8baf6f8d9d224cdf9ab20d3ed8ca866e, 4563e073b735407991f0f574831896f7, 7cb2fcde4b2b453e910d76839372ddd3, +10 trace refs
- **243.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 472c0c8be4d2479783d655c9dce876fb
- **245.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: a8e2ab5c3b6a47b39a48ea4dfd8d497e
- **245.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 4912}; refs: bcc637eed35c4d48acab74aa13ac7682
- **245.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2aa77c183562452c85fc75d033672305
- **245.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0be3c852a4046488a6369c0d96d26eb
- **245.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: ba4ef9c709b248fdbdea0017eaf66904
- **246.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0f6fb7ca49854c649164211ae8dd88b8
- **246.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0e17d674480444ad829a102112c44673
- **246.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b55899db2b5f4550b6d8aa6421f843f9
- **246.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 921bca7f50fa4f5a8cbea9b42a15f694
- **246.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57587b96fdb4454fa1e0e87b326d6026
- **246.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3f74fe324e9e44848d36535edc045409
- **246.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03120784bd81415c83ce968620a8e6b9
- **246.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 37ec17f90eb64471b2cfd784ad1e7f71
- **246.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 740dd471b8574336b13dc2b23890f207
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79a25e4eeaec4d42adf87cf1dc6bf80d
- **247.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 79244148d4e04c959ad3267e344447a9
- **247.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d56a40b0cf474ad5a53b598f4700f128
- **247.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f97066d53adf45bdbf93ade88223d22e
- **247.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4944; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad32a707fb9e472195cfd0d3dc4e5bc8
- **247.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7505ba87b224403381e5718d21ad096e
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4948; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: a83a1a06a1a44615bdd3164ad345a70d
- **247.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3a9f680ea834d4997ab1122e65bec7d
- **247.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4952; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1f74e267ce94d33bf1b183fa4be3aa7
- **247.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 698d5dd8011d440495933a553b357a63
- **247.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4956; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 248.0s; refs: 6731b70f31a949e2ac6fc4ba1f918c68, 39474fb0f23e40fbb5a8d27f3e2ea06c
- **248.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 729ae22bbef145b8bcda823437656f5a
- **248.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0caed98232b24790b9b1c22a85a7c539
- **248.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4964; state="title"; refs: f826d0c9c9114c488657da715e46ce76
- **248.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4964; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f8aa05683c2a4b20ac1b3a477899e9f6
- **248.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a2e81970c2c3406995ebb07059d08fe4
- **248.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4968; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 249.2s; refs: 08356421b2fd477c983627cc151a4aab, 3da69149a25a44d7a3e3e29f8a911eac, bef5b15d007a47a4968c004cff320b39, +2 trace refs
- **249.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4988; state="active"; refs: 72b36344a3ed41e1aa286f922369c805
- **249.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4988; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 250.2s; refs: ac333d72ff0a4e9190390bd386f39e54, 1cb2cb63030146eb933948ec8ae561da, 774a67b7634940cf848170fe20b12cfe, +2 trace refs
- **249.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7d82a850897740ab803907f58b37c6bf
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29a42fbb73d446789e9cd3e07ebcc89a
- **251.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: dc991cb358654aa288b66e7c1ab1a147
- **251.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f02d4242e0f84d479d027335997f92d3
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 253.4s; refs: e43ed158a4b3485fba99499fc4d3ec6d, 6dc71fd1383843b29a37511f3697e5e5, 2a50280b028c4adc85938b2f94350f69, +7 trace refs
- **253.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 253.8s; refs: f75e3fef04d0495eb5961d0365ad2101, 72c9860a08fa4f55be7f651a4b2ae4e6
- **254.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 879a4ab349384b9baee99ba4602017ad
- **254.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 656f3887c61142ceaeb59901f7927fd1
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 8dac832680be49fc8d85c5c8bbcc0d70
- **255.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41825bd012bc49a0be3dd64f72f99705
- **255.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ce75337cd99140aabdc06fa571fa4342
- **255.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 5112}; refs: d1cad1baaf2d4ea69f2130103d1ab36b
- **255.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 086f0d4e4b34429190b4a49a6905f3d9
- **255.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51d562b788714a64bc3f0feed7c5f411
- **255.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ac8c686dc8054caaad5de601466b0f63
- **256.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c12639567fb848baac00d22b83b5d153
- **256.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 12167dec61ef4a5abdebfcbe21e7e501
- **256.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f602c51250644437931efbf7948d455c
- **256.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 4d6cfd7942074c77a8a0c77b5eb0247b
- **256.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd95ea5af37c4626bf4a07d46030a845
- **256.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38a74d8a8952400fb260a8b40b6f0544
- **256.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e224eba14b0416198abe2e204280ca8
- **256.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e6a09994192949e08e7877285d3318ea
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65d490f035014d8587030ec0e0ca5425
- **256.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7b2630d1f3004e67a287714cfe305ecc
- **257.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba50873c1db84189be4823858742ff08
- **257.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 571028e5f79f43de81ed8e6efae03bcd
- **257.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0b16665db2e459eba40ca6955d6dcc7
- **257.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5144; state="title"; refs: 72a869374a504e0aaf47cff6f310b9b6
- **257.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5144; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 3c79ff5eba8441e092fe9f9390b2762a
- **257.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f7f2c75bf85a4f7a946b06d55a427329
- **257.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 00be569f68fb46399f0271927a9e04d8
- **257.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5148; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 258.2s; refs: 09956a0b3ab34f338645966e4561d899, c515c96628d24f68a7ea17964b1473ab, 4d8e0aa2175741c3a811bef8130ed9f7, +2 trace refs
- **257.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d07224dc49fc4c3aa1efde796f67f238
- **258.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5168; state="active"; refs: 4f92c63184804fe89c7ca60dd431d624
- **258.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 15451a5bb47b44979ff334dc95072ebd
- **258.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 5172}; refs: 64c7a96da996402b9298e551ed390bd2
- **258.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4ac4398d5d04202bed4627d582be769
- **258.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5172; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0073bea2be44dcc9f638b7e67f49ed1
- **258.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d5a2b0a8ff848379e13164d1a2f80a6
- **258.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: cfca5f9b765f463db5ca89ac90d5bee1
- **259.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 667e9a00b18745d3878abc58dc90cf4b
- **259.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5180; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8e4468d179f4d0ba1e2639ea9d740f9
- **259.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbc0733e7a514dd896305d9f12c63343
- **259.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 4e9259870da349209e349baa50b49639
- **259.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9297e25759348658fb3d98c3be9f052
- **259.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5188; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dd8dcb79478411cb17de105a1b88613
- **259.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2d80aca11864d4d8a31fdfea34a2ac3
- **259.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5192; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 260.4s; refs: ba6f27f527b0419f82630462aa6592e3, 8fa31d366285494dbbb3ed8bb04fa2e9, 33b92a84156647da9ece626ae0a03b5b, +2 trace refs
- **259.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4f85010fe6604d2e8c472e58aa8ac4b0
- **259.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3a3d4ea428aa434c89f33f471b5dfc38
- **260.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 261.2s; refs: 54bb39ce8cbc45c7b49c003b62f95850, 037b45fab7b442beaa35e63b69e2bb9b, b10c4146dda14f718a9706e3d1b53d89, +1 trace refs
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1d1b465506064c66b6003989810a6b41
- **261.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5228; state="title"; refs: 409c7139ca5643c5ab025016f8260dc8
- **261.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5228; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 326569fe719646b7992395c0693f136e
- **261.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ab721ab76e354cb98495035635884755
- **261.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 58b586e1b0a249798c30a8434baf6179
- **261.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5232; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 262.4s; refs: 02578f27ca7443f781cbf080b5fe04d8, b5ce4d09ba444d6499125d9a13e07f3c, 79e2da464e204e76975b96adfb42ec46, +2 trace refs
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3f148529b1d145df892c5db36b693082
- **262.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5252; state="active"; refs: cfe5591856134bbe830752465a45b63d
- **262.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 262.8s; refs: 00d15990581a4cc3bd18437c3bf35693, e458eb95666f43c5891f0321012e37a9
- **262.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4f5ec2c7c3b54e539231487f9d29608f
- **264.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 264.2s; refs: fcce541967e14edda0403c1f95c48d89, 895a5edc13e54788b9259747c61b3f84
- **264.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 05954c57369a467ca007f1d1f889b119
- **264.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 5432dd3903bd44918a6bc29085d8548e
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 265.4s; refs: b5321c475c194784a97c994064faced3, af82c71b748244f68875cf7ac5e134bb, 31f25513353e4a35bb60c7104c31a636, +2 trace refs
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c8903ea61af34555a5ccf5468ced5346
- **265.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 5316}; refs: 494142642b4c493d9381253901e0a8d9
- **265.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 021e48c7c5424c8e93161289f828b168
- **266.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9073f6bc60854c35b7955f677c5308e5
- **266.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: bb71a32f78f84d0ab84cc404994a78e2
- **266.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de217aa8f04e45ae8579422da7886213
- **266.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cff8d530feb344df87be61ab7e8f96c6
- **266.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 342636ba81d64cefb46f73260763a455
- **266.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 5d1d461e163843f3b31058b85afc4803
- **266.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf7c42f9e3f84dfeb66dff3a178d1c6f
- **266.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c87632cbf2374ee0971dcea58defd1a9
- **266.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e93f6b992ad48c2b617fba5d8d9e0c0
- **266.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5a84b405e2b84fc6bd47302a3789ffc9
- **267.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 63f2fea16c3043289f9c0e4108ca452e
- **267.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6782fd5831e84d70af7b4f0b76d4537d
- **267.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89d2253a659743d5a920f398efefcefd
- **267.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 06584263d44b4833b93cb83666cd4729
- **267.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38da2280e12e480d96855334e492e772
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d281ba2d0f3847519c2597b2c6632beb
- **267.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e81aa7141c54a388a837610a4eb2f1b
- **267.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 15e70ab3adda4244a07a543f81765afd
- **267.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b68c6b2c228c459a83d604955b259ba4
- **267.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76d5e2dab2164440a98b8b4e1acc3dad
- **268.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f636f089602f4143af2b17739a295325
- **268.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5360; state="title"; refs: d539df09e8a04920a3feb865faa1b017
- **268.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5360; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 725db0722ca44f509bfcbd3e61930770
- **268.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: cfa26874dd104d5cbd28e2fc5fbae241
- **268.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4cede03e6cf549719df5fbb31d5cbacc
- **268.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5364; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 269.0s; refs: 3d7161ba684f41d3bf39bbf1624774b4, 3560be0021774254b002376f848ce1c7, 2d01a0cef6924442a416388a2de49c27, +2 trace refs
- **269.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5384; state="active"; refs: fbc605a339ca4628bb4e21714c519e90
- **269.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8c9de3202791406ab9e710c8140924c7
- **269.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 5388}; refs: a678f54ecf61443fa95ff7470ae5dedd
- **269.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5b60b8b556674e74b2f4acf9919c05c1
- **269.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24d426066d7049c2903981dfe7e1dd90
- **269.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89bb8ec2c0a04c4694d8ffad176ff904
- **269.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0d34010e043b4eac92c5a129e172736d
- **269.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1e6437e0013649c29e700e23bec8bd57
- **269.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3476f6d926b54e97917e227dacdc34db
- **270.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ee53aff71f64875ac725edd74aad5d6
- **270.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5400; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5aa12d5785464e7d9f979dd2327d160c
- **270.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 913937f92a3a4398bff16d2cea7742e0
- **270.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c91eb5e55cd6451f8b11901a168947b7
- **270.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5f6af679eb44efe965ede48c95aeb8e
- **270.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5408; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 3edf47c803774849bc4b40dca59a5ee9
- **270.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c08db821d354eaead30e525a3bf1969
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 271.6s; refs: 35a40c9fd1644192a985a85d9195fbf3, 8cbdece71ff544e78cbd08ded2f14d22, 7bbd41a09253428fbb5fecd83b23276d, +3 trace refs
- **272.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5444; state="title"; refs: dfc0eafd0268471e839ae90f9741dd9a
- **272.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5444; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 04af7c46cfea4cf9bab3dbd4c29ba14f
- **272.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f413661297dc41f3ad089a36156f713f
- **272.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c933ea3df45a4280a03d4a54c1380865
- **272.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5448; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 273.2s; refs: 0f272d3d971c4225a4d8be04ebb2581d, d304d78856c946d79e99b143e5d74de5, 49295434d0534573aeb9240c7d057aa0, +2 trace refs
- **272.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d65bdca3030490891ff3a544ca3774c
- **273.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5468; state="active"; refs: 54d8d816a2ad4fadabc68e6bcac49956
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 761cd49275034fddb410f41757500fd3
- **273.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: 47e083f3bf7a4f49b2cd92d41fda99ca
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82ca2b4574294f67b1fc85e356d875dd
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 0bcf008499c14751a3e80a7a8b831b17
- **273.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 274.2s; refs: d3e2cdbed8fc45ce85c5dcefd083a5a5, f556d9d8461a4652b67e1cf285ea64bf, 30bc7750723d4b3088e6d481150fe806
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: c969365fada74ced8758723e20dc7499
- **274.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 275.4s; refs: 2940552059254f01b39db70a5b1b8f8a, f95d23e4f2b24c1eb26e7bd3e788c4c3, 764063cd84194cc7b99ed18a0a135095, +2 trace refs
- **275.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5512; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: fd7592152a7449aa90a52d8fb5eda04a
- **275.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8b50a406f80b4576ba7453a5cf19e6f7
- **275.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0ed8866b316a438585151bcd1e38c721
- **275.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a900675095b545c8b13d0e1ffc4616d2
- **276.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9fd7ebe5fb08451ab235cc7db0f28b58
- **276.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5520; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 280.4s; refs: 4fc5a4db5fef438a810f3f4230ba9bfb, 706a4e1c0d49414ba8f40ed5ec4b6bf5, 99e321ae078149bab771795e2b63f583, +20 trace refs
- **276.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f0e294b05d05466d8fc0e73198687cfc
- **280.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 280.8s; refs: 5815ed57c00248a5b1937af72ff31114, 269382a278a14e0b8fd37b81fb6c2ac9
- **280.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a0fa4968d3745c2bde3f892cc167381
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 270d541794d24d9cab2564eb95a5d1b9
- **281.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [314, 300], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ebc8cb9904744eb9a56ce038f7a25836
- **281.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5628; state="title"; refs: c6536592fa484f99bb713bf0680aab87
- **281.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5628; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8ba3c3ec4af543e691c0ef745a2d3ade
- **281.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f9dd0b1fb1c84fd38ba125d74730dfd5
- **281.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 86b0e89470474768ad9447a2a7f38843
- **281.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5632; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 282.2s; refs: 8ccbf4e3ddc344448a0ffa7baa4e4cd0, 36f6a973cbcf46b4895100cb94be3bb3, e8406d2297894371b1676ec63b9351bf, +1 trace refs
- **281.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ef2a5a27b244c37996d40a718ee5785
- **282.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5648; state="active"; refs: 7c5e32334a8e4bd5b437025aefea5d01
- **282.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "release_at_end": false, "steps": [{"buttons": [], "duration_ms": 200, "keys": ["space"], "wh; refs: 1b8773cbd47d472192ad6d9ceb15729b
- **282.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c1ed260844bf4ca7b97b99e80a1d0d5e
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 284.8s; refs: 383a8103f25b43d18bc148a97b4f86c8, 855030bf2abd480394ad035c53e549e4, eef6cd7cb48a4c9ea808a648db817e44, +7 trace refs
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72feaa11bb6d4427801b970818a591ce
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 845ee85a8a5c41d88e307264a2fd946d
- **285.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5712; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 825022f65c8845308405d90ed63c8c1c
- **285.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 5716}; refs: 54b3deed8aa6481c8b932e5891307f01
- **285.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8311320c83114d03880e024a8a01cfd4
- **286.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f8275cac6ea6483fb6e49e4bde5277fa
- **286.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5720; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: af1278805a4642228a4c4231b3d5906f
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20b5bbe2b562465dabd3faff02795ecb
- **286.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3967a188bbcd479185bc24793c2cc01f
- **286.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5a05c1dd65c04be490b831f013019ceb
- **286.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5728; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 2d4f7949133d4b53854529f2bb46a880
- **286.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29f3e01dcf4045cd8720dd3877e833eb
- **286.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e851f2c11bc24272b06a2a0fdc60f1a0
- **286.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 093db90a08504d91a5404d6c532897e9
- **286.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d3a7ed66236042cfbeff5dfbfa47cb1a
- **287.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f76b68f344d4453f8e22ef4b155ba10c
- **287.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3fd45b8c88e4cb89de7d85db9394dd6
- **287.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 581d2693000f44de84b239d1f42087aa
- **287.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5744; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 41ba8a04ae124a99b036507a58a4662b
- **287.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f9b8b1df6f4a4a99bc0e674cbce832b6
- **287.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7687a25969024ba987bf0a60a46e3b0d
- **287.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40bd5ea11d094dd5be24763611a24148
- **287.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5752; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 593f3a2441354371b189cdec03a9955d
- **287.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73b92ac5763047ac8b5df703e537c491
- **287.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eac06919cc9c42f684d175a2ae1059c8
- **288.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4af2e5350b834add8849d33ef6f2b53d
- **288.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2fdc9eef18ad4bfaabefd01cc099da05
- **288.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5ff726b9a7f04b5fa3f511c1eb4504c3
- **288.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3aa835ec80114c978bd6ab1e579bc240
- **288.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 685ebc12407a4846b2c5a9a2bb45dae3
- **288.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 86ce00d641ff469cbc0a25136ff52b8d
- **288.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe36a64636b947d985628b1cc815de35
- **288.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b68747a437814d01963cfaa1ff7b4100
- **288.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0dd101c1ccee4f98998c466c4b512331
- **288.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5776; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 08bb3710f4134deeac82853d02bec90f
- **289.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5be5a423c48f4996b5b52ab8feb956c0
- **289.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43d9747ca1f6401ba19094bc27905fbe
- **289.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e8d7e2489d34adfa606eb057f0d921b
- **289.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 63ffecc9ea6a41deacec1eb5b2b75cfb
- **289.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 999bec59f312414ca1c81a98df5a2592
- **289.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3bb97cc0929947b3b0c3fb6c67be917e
- **289.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: df3498ac8411416a8f3aaf00ad24455e
- **289.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c2a42fb622f248d6b4b07d7035e45104
- **289.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dd9752ae364f4cb997e9a7e7d3a022b0
- **289.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 18da96a807374108b970900ff8628560
- **290.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fc95d7fe0c9648ae8c43cf809c582d8f
- **290.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b23b03aaf0334c92ba1e3d3bd88e7d41
- **290.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a57ef5725ddc4dfb94eeda605971dd1d
- **290.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5804; state="title"; refs: 59fa948adb064a058c7e1212f469a85d
- **290.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5804; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b408dc7789df45688a7b0202cebe8096
- **290.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 81ba4120fae1452fb91a12e7ea239009
- **290.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2642b9d70f23430c8fd3c3e38036932d
- **290.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5808; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 291.2s; refs: 0d4d9f8ca6b145288eb3217229ab438e, 25cdc41e3e7443f48862be15ee2c4873, a15dced037ba4f7f9fbd0b3b07b5bd58, +2 trace refs
- **290.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fff2dc3665754c5ca83aa0a2f978c169
- **291.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5828; state="active"; refs: 31a8756731914c029dac678918d1d8ec
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 291.8s; refs: dee47dc989eb4b83b38aae124c311508, ee779c5c77d442c5a5fdf20fa707feb3, ae10acdad1a147229bb4993a8a28ef58
- **291.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [314, 300], "release_at_end": false, "start_f; refs: bf59e42be7ad453fbd450a256bcb1a5b
- **291.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d27fb236444d4c91bf4405e96828c823
- **292.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ecf99f559d0b4f4eaeae32f231ff6ee8
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 293.4s; refs: d4a6fb24b6034109925550365af81b6f, 687c89138a9b4ee4ab092c4955e88c0e, 631755cee5144627aa9e7d87e1886d94
- **293.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 84d4404e9b41418481c98b81ff1a29c6
- **293.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: faae4b41a6d44afcb13bac8d715c455f
- **293.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: e20dde6e5e4f41759b69500c8f6ab4da
- **294.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6867bb572314b6183e31f9cbd3164a3
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 865311388181439687e8ca532261a547
- **294.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: 30eacde8771d4a878f84662d8f100bf8
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; refs: d0535dc268cd41b9b5ee3227cd7983d3
- **294.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 314, "y": 300}, {"buttons": [], "duration_m; visual=unclear; refs: 0708c43207a34612966fa55c8be0e9ea
- **295.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 300}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 295.6s; refs: a5464b9ea8ee4a32b37713d65d33f7e1, d1cb703e5f3a4c12bd6c39e8f2e74898, 7d4d95c7a78d46afa714909c92542bb8, +1 trace refs
- **296.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b91f5b1d320146218e9bedcd8c0e0e04
- **296.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 5932}; refs: f79a55cb2cba44128bf1f44a3533fb25
- **296.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d301c3c2d345477083ea83e5bf775246
- **296.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f91cb01259eb45899505ca7e531ad6b3
- **296.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d2acec86b6df4f55b0e44f4f7aa1306f
- **297.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8a97bc2b93343a98e39178ac227f7cf
- **297.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 93f13d63597d4d03b2716fdcec9090b0
- **297.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0ccf8d1e063f4f289589f3652b62b3c3
- **297.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 1680b45e38654a63a6a0bc9f685ed637
- **297.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d51ca19edab742ecaafa9b3081d0d7d3
- **297.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acec649f7c7747d5a9e91636b50a912d
- **297.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 98c8e869c11048dd9e16e13f9de7d3d1
- **297.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5952; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 299.2s; refs: 35ad497bfe1a4f5192e057044b4ae765, 0716e9298ec741d693a7b828f520ee02, 0d860bc1d262483d86af5aae8810fb6e, +6 trace refs
- **297.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4053740de8384a5ba600bfd3157111cd
- **297.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 609fde0fc42543f1aff835a3696f22c1
- **299.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5988; state="title"; refs: 4655171b7e514a6cb4f07cc7000f7a32
- **299.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5988; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d77068d38ca8476b94044daf542c3f81
- **299.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 9d9dff2c036d4979936e0eaa0b1a65f2
- **299.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5992; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 299.8s; refs: 593b5d9005b5475eb2dbc3989d86e9fc, 6fc35cefaf304b3fbd8c8dafeaca08d3
- **300.38s | G4** Inputs released during interruption; refs: b1e64df8c8524871a808240cf651af93

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 1, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `39.871s`; investigation duration this resume: `281.638s`; cumulative investigation duration: `281.638s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1362.796s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V81-02 | incomplete | incomplete | 93.742 | 200.0 |  |
| V889-02 | complete | complete | 56.329 | 200.0 |  |
| V81-03 | incomplete | incomplete | 73.959 | 200.0 |  |
| V889-04 | complete | complete | 57.608 | 200.0 |  |
| asteroid_capitalist:visual_quality_not_assessed | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


