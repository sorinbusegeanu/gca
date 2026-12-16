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
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.05930804524114384, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.05930804524114384, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2.75-lumine2-cpu-arbitration"}, {"classification": "invalid_current_configuration", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 62559, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 625, "inference_events": {"count": 625, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2593056980113033, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009985954005969688, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.26977693298249505, "observation_id": "gga-1:asteroid_capitalist:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.16242298600263894, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010007204982684925, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.17365295899799094, "observation_id": "gga-1:asteroid_capitalist:16", "observation_index": 1, "raw_output": "<|action_start|>0 10 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1717158789979294, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.01088910101680085, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18293823601561598, "observation_id": "gga-1:asteroid_capitalist:24", "observation_index": 2, "raw_output": "<|action_start|>-70 175 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.18379806299344636, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009256193006876856, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.19331620799493976, "observation_id": "gga-1:asteroid_capitalist:32", "observation_index": 3, "raw_output": "<|action_start|>30 115 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.17461844297940843, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011184255999978632, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.18610956601332873, "observation_id": "gga-1:asteroid_capitalist:40", "observation_index": 4, "raw_output": "<|action_start|>95 -40 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 625, "owner_transitions": {"count": 1, "samples": [{"from": "cpu", "observation_id": "gga-1:asteroid_capitalist:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 11287954, "dropped": 0, "dropped_essential": 0, "events": 9152, "finalized": true, "flush_complete": true, "flush_duration_s": 0.004191256011836231, "instrumentation_overhead_s": 0.48673797643277794, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 593, "saturation": 0, "serialization_s": 0.18619511753786355, "total_instrumentation_overhead_s": 0.48673797643277794, "trace_bytes": 11287954, "trace_writer": {"bytes_written": 11287954, "dropped": 0, "dropped_essential": 0, "events": 9152, "flush_complete": true, "flush_duration_s": 0.004191256011836231, "instrumentation_overhead_s": 0.48673797643277794, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 593, "saturation": 0, "serialization_s": 0.18619511753786355, "total_instrumentation_overhead_s": 0.48673797643277794, "trace_bytes": 11287954, "write_errors": 0, "writer_busy_s": 0.6479988022183534, "writer_terminated": true, "written": 9152}, "write_errors": 0, "writer_busy_s": 0.6479988022183534, "writer_terminated": true, "written": 9152}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 671, "inference_events": {"count": 671, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.269182959018508, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.014129951974609867, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2838541269884445, "observation_id": "gga-1:blarglike:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.15429541099001653, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006680692982627079, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16125172199099325, "observation_id": "gga-1:blarglike:32", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.15125905399327166, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006005505012581125, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15753793402109295, "observation_id": "gga-1:blarglike:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.15491337099228986, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.016334263986209407, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1770857560040895, "observation_id": "gga-1:blarglike:48", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "http_request_latency_s": 0.15182314498815686, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006226059980690479, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15856158701353706, "observation_id": "gga-1:blarglike:56", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 671, "owner_transitions": {"count": 5, "samples": [{"from": "cpu", "observation_id": "gga-1:blarglike:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:16", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:32", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:188", "reason": "repeated_ineffective_input", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:204", "reason": "recovery_no_longer_justified", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 12449713, "dropped": 0, "dropped_essential": 0, "events": 9970, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0058083320036530495, "instrumentation_overhead_s": 0.5163291941571515, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 705, "saturation": 0, "serialization_s": 0.19264637510059401, "total_instrumentation_overhead_s": 0.5163291941571515, "trace_bytes": 12449713, "trace_writer": {"bytes_written": 12449713, "dropped": 0, "dropped_essential": 0, "events": 9970, "flush_complete": true, "flush_duration_s": 0.0058083320036530495, "instrumentation_overhead_s": 0.5163291941571515, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 705, "saturation": 0, "serialization_s": 0.19264637510059401, "total_instrumentation_overhead_s": 0.5163291941571515, "trace_bytes": 12449713, "write_errors": 0, "writer_busy_s": 0.6196749245282263, "writer_terminated": true, "written": 9970}, "write_errors": 0, "writer_busy_s": 0.6196749245282263, "writer_terminated": true, "written": 9970}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 585, "inference_events": {"count": 585, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.28376435101381503, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010680353996576741, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.2951564179966226, "observation_id": "gga-1:cavebots:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.17002448902348988, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0061801919946447015, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17647220499929972, "observation_id": "gga-1:cavebots:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.1707865550124552, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006343760003801435, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17737434600712731, "observation_id": "gga-1:cavebots:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.17239687399705872, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.012939706997713074, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18560676000197418, "observation_id": "gga-1:cavebots:32", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.1747150270093698, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007604087993968278, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.18262719799531624, "observation_id": "gga-1:cavebots:40", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 585, "owner_transitions": {"count": 5, "samples": [{"from": "cpu", "observation_id": "gga-1:cavebots:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:5604", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:cavebots:5704", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:5872", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:cavebots:5988", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 19646459, "dropped": 0, "dropped_essential": 0, "events": 13413, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005377371999202296, "instrumentation_overhead_s": 0.7013962423661724, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 683, "saturation": 0, "serialization_s": 0.2320750476210378, "total_instrumentation_overhead_s": 0.7013962423661724, "trace_bytes": 19646459, "trace_writer": {"bytes_written": 19646459, "dropped": 0, "dropped_essential": 0, "events": 13413, "flush_complete": true, "flush_duration_s": 0.005377371999202296, "instrumentation_overhead_s": 0.7013962423661724, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 683, "saturation": 0, "serialization_s": 0.2320750476210378, "total_instrumentation_overhead_s": 0.7013962423661724, "trace_bytes": 19646459, "write_errors": 0, "writer_busy_s": 0.6882496998005081, "writer_terminated": true, "written": 13413}, "write_errors": 0, "writer_busy_s": 0.6882496998005081, "writer_terminated": true, "written": 13413}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 1027, "inference_events": {"count": 1027, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.20789118099492043, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.07130238879472e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20857329599675722, "observation_id": "gga-1:off_line:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.8, "http_request_latency_s": 0.09724251599982381, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.624010322615504e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.0975957709888462, "observation_id": "gga-1:off_line:36", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.09782180699403398, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.952992407605052e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.0981647040171083, "observation_id": "gga-1:off_line:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.2, "http_request_latency_s": 0.09799433199805208, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.562011549249291e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09834815902286209, "observation_id": "gga-1:off_line:44", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.09831584800849669, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 6.49198773317039e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09854277499835007, "observation_id": "gga-1:off_line:48", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 1027, "owner_transitions": {"count": 64, "samples": [{"from": "lumine2", "observation_id": "gga-1:off_line:192", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:216", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:380", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:404", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:564", "reason": "lifecycle_title", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 46933437, "dropped": 0, "dropped_essential": 0, "events": 29222, "finalized": true, "flush_complete": true, "flush_duration_s": 0.006386062013916671, "instrumentation_overhead_s": 1.2981041405873839, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1087, "saturation": 0, "serialization_s": 0.4318423797667492, "total_instrumentation_overhead_s": 1.2981041405873839, "trace_bytes": 46933437, "trace_writer": {"bytes_written": 46933437, "dropped": 0, "dropped_essential": 0, "events": 29222, "flush_complete": true, "flush_duration_s": 0.006386062013916671, "instrumentation_overhead_s": 1.2981041405873839, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1087, "saturation": 0, "serialization_s": 0.4318423797667492, "total_instrumentation_overhead_s": 1.2981041405873839, "trace_bytes": 46933437, "write_errors": 0, "writer_busy_s": 1.0711701131076552, "writer_terminated": true, "written": 29222}, "write_errors": 0, "writer_busy_s": 1.0711701131076552, "writer_terminated": true, "written": 29222}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3961, "mean_s": 0.055576, "p95_s": 0.0726, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 2950, "mean_s": 0.18591824369661913, "p95_s": 0.4684426670137327, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 3961, "mean_s": 0.188501, "p95_s": 0.2816, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 635, "trace_errors": 635}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `f563a5f24d8c48bfb34636082d9991ea` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `ca64a0fe5ccb4e0691d81bb285aa041f` at `3.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5e2819a8d4a3443389f33de33195f9f2` at `10.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `aefa1d47a79d45f89892b5ac599bb9d9` at `16.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e59f7fa823164403a46b704bbc4c54fd` at `18.4s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `4b84d8d1427240b5a6534f7f45ba7acb` at `21.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `206f6e3895844085b85a01139be9c5db` at `22.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `695aa5c8072445b7bb4f3dd6120dda9b` at `26.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `a723990c2b0a4c1da2ff647126db8f32` at `27.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `9627fb8ec47c4cfaa37c64842fe6bc7c` at `29.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2205f37d1a7d4cbaad8e0875a133e7c3` at `29.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `bdf38626a2d9478485f338b091ccbc87` at `31.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 2908, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 2908, "valid_empty_actions": 1240}`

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
Value: `{"count": 18, "samples": [{"duration_s": 10.6, "end_s": 15.8, "first_observation_id": "gga-1:asteroid_capitalist:104", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:308", "lifecycle_owned": false, "preceding_execution_id": "d9b3a7885e1946dda4e631ced9c3fafa", "start_s": 5.2}, {"duration_s": 9.8, "end_s": 26.6, "first_observation_id": "gga-1:asteroid_capitalist:336", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:528", "lifecycle_owned": false, "preceding_execution_id": "1a1a9cf8affa40a5b8770add52b7cf15", "start_s": 16.8}, {"duration_s": 9.4, "end_s": 59.2, "first_observation_id": "gga-1:asteroid_capitalist:996", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:1180", "lifecycle_owned": false, "preceding_execution_id": "bc82be7a01a840339e210f6fcc760194", "start_s": 49.8}, {"duration_s": 8.0, "end_s": 129.4, "first_observation_id": "gga-1:blarglike:2428", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:2580", "lifecycle_owned": false, "preceding_execution_id": "cc88bd790353498a9f8085f0ce3c31ea", "start_s": 121.4}, {"duration_s": 11.0, "end_s": 146.8, "first_observation_id": "gga-1:blarglike:2716", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:2928", "lifecycle_owned": false, "preceding_execution_id": "c6b6888d75024ec598b8adc914d7a1e1", "start_s": 135.8}]}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `694045b9f7d34c0ebbaea6233e96a8ef` at `5.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `6a7e71e22d454df1931e7c48dceb371b` at `16.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `e795cba8839f4d62995419aab2621200` at `49.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a36ae825bb3469bbfb54db84341127a` at `121.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7f27be5b73974f768e3bf79a4b5b4323` at `135.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0412b4cf294140219513dee8a421e2d9` at `148.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `190d2e08f52c45a0ad0001bd6c20e00d` at `195.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f68d8e33b2e84bc39dfaab9dd691449a` at `206.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4641ff5850824e8e9455231b0b4d8755` at `219.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `29f42e6ebe604b8493f6bce05e7b504d` at `230.4s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `ff7480089c634f1486ffe46957297062` at `96.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `9afd05bf5b76451ea84f19aedb800687` at `106.8s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 578, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 633, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 597, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1142, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "asteroid_capitalist": {"completed_actions": 61, "completed_programs": 6, "completed_without_physical_dispatch": 5, "cpu_opportunities": 578, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 203, "effective_actions": 78, "physical_inputs": 1328, "selected_action_decisions": 578, "selected_decisions": 578}, "blarglike": {"completed_actions": 58, "completed_programs": 5, "completed_without_physical_dispatch": 4, "cpu_opportunities": 633, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 207, "effective_actions": 75, "physical_inputs": 2003, "selected_action_decisions": 629, "selected_decisions": 633}, "cavebots": {"completed_actions": 146, "completed_programs": 2, "completed_without_physical_dispatch": 2, "cpu_opportunities": 597, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 330, "effective_actions": 148, "physical_inputs": 5550, "selected_action_decisions": 545, "selected_decisions": 597}, "off_line": {"completed_actions": 155, "completed_programs": 33, "completed_without_physical_dispatch": 28, "cpu_opportunities": 1142, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 572, "effective_actions": 188, "physical_inputs": 15769, "selected_action_decisions": 983, "selected_decisions": 1142}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 46, "interrupted": 9, "started": 2676}, "terminal_executions": 46}`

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
Value: `{"episodes": {"lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 2950 | 131.783 | 0.18591824369661913 / 0.4684426670137327 | 0 / 254 | 254 / 0 | 0 | 0 | 254 / 0 | 38 | 0.20155455350207999 / 0.2600212530232966 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 254 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 38, "lumine2": 1268}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 578 | 0.2385434568580683 / 0.46782453602645546 | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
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
| 0.0–30.0 | 64 | 0 / 0 | 43 | 0 | 0.0 | 0 |
| 30.0–60.0 | 63 | 0 / 0 | 44 | 1 | 0.0 | 0 |
| 60.0–90.0 | 60 | 0 / 0 | 74 | 9 | 0.0 | 0 |
| 90.0–120.0 | 59 | 0 / 0 | 116 | 4 | 0.0 | 0 |
| 120.0–150.0 | 54 | 0 / 0 | 162 | 4 | 0.0 | 0 |
| 150.0–180.0 | 55 | 0 / 0 | 68 | 9 | 0.0 | 0 |
| 180.0–210.0 | 50 | 0 / 0 | 432 | 14 | 0.0 | 0 |
| 210.0–240.0 | 59 | 0 / 0 | 127 | 8 | 0.0 | 0 |
| 240.0–270.0 | 53 | 0 / 0 | 249 | 12 | 0.0 | 0 |
| 270.0–300.0 | 61 | 0 / 0 | 13 | 0 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–330.62024447799195 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `da87a3b28fec449aa5dca28c5e468f5a` |
| 2.0 | 0 | 0 | 0.0 | 0 | `3175e68cd91b4f5b8beed239230c81b3` |
| 4.0 | 0 | 0 | 0.0 | 0 | `8ba8ba03442a47928545af7a1bedea4c` |
| 5.6 | 0 | 0 | 0.0 | 0 | `8d32c011385d4786a7b4f325d05f056f` |
| 7.6 | 0 | 0 | 0.0 | 0 | `09eedc63ca464d98a9c76f5eb5c88ef6` |
| 9.6 | 0 | 0 | 0.0 | 0 | `78ec530b07bc454b8a274505b177d79b` |
| 11.4 | 0 | 0 | 0.0 | 0 | `62293ba36d064743b976c1da79f18472` |
| 13.4 | 0 | 0 | 0.0 | 0 | `9b2e51523b664122919c2f42b002e255` |
| 15.4 | 0 | 0 | 0.0 | 0 | `be1ca56a4fa44a448b4f3a13534e5df1` |
| 17.2 | 0 | 0 | 0.0 | 0 | `2c997f3758dc4eb2b9f8765d605b0487` |
| 19.0 | 0 | 0 | 0.0 | 0 | `3a89aca602454aadb36bda331752fba6` |
| 21.0 | 0 | 0 | 0.0 | 0 | `3bdd8f0843f5411c8dc96fa00a5b081d` |
| 22.8 | 0 | 0 | 0.0 | 0 | `f688277f9115409c82dd4c2d0faf1601` |
| 24.8 | 0 | 0 | 0.0 | 0 | `3677bc9e45ca47ffabaa48cfd54fbf25` |
| 26.6 | 0 | 0 | 0.0 | 0 | `304bcd6ed4734330958d729fb9b2d973` |
| 28.4 | 0 | 0 | 0.0 | 0 | `a72220a76dd64b3b907099233de01c83` |
| 30.2 | 0 | 0 | 0.0 | 0 | `29d955b76f604da3ad029eb3a36d6ca6` |
| 32.0 | 0 | 0 | 0.0 | 0 | `adba70b3ea984cd981482d6651ebc403` |
| 33.6 | 0 | 0 | 0.0 | 0 | `45ce34b6543045048f959a55a81fa58a` |
| 35.4 | 0 | 0 | 0.0 | 0 | `315928e3cfd54327b82a0a030b167be0` |
| 37.0 | 0 | 0 | 0.0 | 0 | `0c5b68a939b545bba589fcab9a25f1af` |
| 38.8 | 0 | 0 | 0.0 | 0 | `3e9c3c7c0efd4515b92ec03d99cb5751` |
| 40.8 | 0 | 0 | 0.0 | 0 | `e24394bd09454cf0bb09bf8d3337ecf4` |
| 42.6 | 0 | 0 | 0.0 | 0 | `fce212d8bf454ed8966fe117a4cfd08d` |
| 44.4 | 0 | 0 | 0.0 | 0 | `d687d279a647453e9a7064c76d2ce5c9` |
| 46.2 | 0 | 0 | 0.0 | 0 | `b2f21c97ac8b4f6d9a34601e5a2e5a62` |
| 48.0 | 0 | 0 | 0.0 | 0 | `11e9af2e01ca422e822221b657940adb` |
| 49.8 | 0 | 0 | 0.0 | 0 | `5cd1b379973e431d82667498373a5d47` |
| 51.2 | 0 | 0 | 0.0 | 0 | `8995417499ff41808c290a5e2fb857ad` |
| 53.2 | 0 | 0 | 0.0 | 0 | `eab8d7e00bb24b7298c42c903d09e9bf` |
| 55.2 | 0 | 0 | 0.0 | 0 | `83f7ada4184f4651bd25e26352594c13` |
| 57.0 | 0 | 0 | 0.0 | 0 | `9516e3ba270f4e7989785e62596b9880` |
| 59.0 | 0 | 0 | 0.0 | 0 | `90f69e2d4107473888c48d4a9365bf09` |
| 60.8 | 0 | 0 | 0.0 | 0 | `50cb431c61374aff88497f257afec0e8` |
| 62.8 | 0 | 0 | 0.0 | 0 | `ad61892ec85b4687a57e395bee832ca0` |
| 64.4 | 0 | 0 | 0.0 | 0 | `b85634b239684f53874a2d9d9a97c6ef` |
| 66.4 | 0 | 0 | 0.0 | 0 | `05a4e11e635b4e7c9e2df54455c83b4a` |
| 67.8 | 0 | 0 | 0.0 | 0 | `af1a25c157d3494f8896c0dc56f55db5` |
| 69.8 | 0 | 0 | 0.0 | 0 | `02183a566c9f45a89391a2762b165485` |
| 71.2 | 0 | 0 | 0.0 | 0 | `380d95b611434e739f906d53530382b2` |
| 73.2 | 0 | 0 | 0.0 | 0 | `06b9b891eab648e5a18f3d4f4e2e1f7a` |
| 74.8 | 0 | 0 | 0.0 | 0 | `5bcf1fa89ccb4facadd1600f9d4cf456` |
| 76.8 | 0 | 0 | 0.0 | 0 | `fbd5ebb0343f48e1928053578901dd55` |
| 78.4 | 0 | 0 | 0.0 | 0 | `d062064bb25c437bb2b55cb02f250e59` |
| 80.2 | 0 | 0 | 0.0 | 0 | `de5848730dc941d482b65eb912ef265b` |
| 82.2 | 0 | 0 | 0.0 | 0 | `2ce1d1571a9348719015bc9f857364a6` |
| 84.0 | 0 | 0 | 0.0 | 0 | `9537ac8cd55f4df58211011d1cf28484` |
| 86.0 | 0 | 0 | 0.0 | 0 | `3bff83a0c2094760bf85400c031e9850` |
| 88.0 | 0 | 0 | 0.0 | 0 | `cc754878d7ff4d4da9a7bd91e6f4ffee` |
| 90.0 | 0 | 0 | 0.0 | 0 | `10da12dc89044118bd02c8aeb1f9dd49` |
| 91.8 | 0 | 0 | 0.0 | 0 | `8189027bb15046bb8d2603a1f872655a` |
| 93.6 | 0 | 0 | 0.0 | 0 | `7a3b405d1c0b485eab323ee2d62902f8` |
| 95.6 | 0 | 0 | 0.0 | 0 | `b3ca51f3153346c4bf78b46455ff8b94` |
| 97.0 | 0 | 0 | 0.0 | 0 | `19f09cf05dec4d88b18d8be285ab05eb` |
| 98.8 | 0 | 0 | 0.0 | 0 | `c4cdfaae6771418d8d50a59c3dda2b59` |
| 100.6 | 0 | 0 | 0.0 | 0 | `cd47e5bab2d044beacc941a681ade19e` |
| 102.0 | 0 | 0 | 0.0 | 0 | `170ce7ec4b29496387f880dddee9282d` |
| 103.8 | 0 | 0 | 0.0 | 0 | `04f4588bb8634363b3901703af0af8ce` |
| 105.6 | 0 | 0 | 0.0 | 0 | `04a0105311464f8cbcdb0f3512fa83bf` |
| 107.0 | 0 | 0 | 0.0 | 0 | `1731cb7019b94224abbbea6ba5e2326b` |
| 108.8 | 0 | 0 | 0.0 | 0 | `bb7ae179c3c6458088feaed12fcc32a6` |
| 110.6 | 0 | 0 | 0.0 | 0 | `b357a0fbdf804da193f72780f08fa090` |
| 112.4 | 0 | 0 | 0.0 | 0 | `61bab62b30d9472293e9371821d33646` |
| 114.4 | 0 | 0 | 0.0 | 0 | `14a1c5aa557948a8ac8ac79254b87597` |
| 115.8 | 0 | 0 | 0.0 | 0 | `8f702c4c3b3e447b9fcd2b00734281fb` |
| 117.4 | 0 | 0 | 0.0 | 0 | `dc3804bdf90841d59a06c4ef7f365073` |
| 119.2 | 0 | 0 | 0.0 | 0 | `00d6850a71cf417bb1df794492eb44c0` |
| 121.0 | 0 | 0 | 0.0 | 0 | `ca71f50a9f9b4f32ae1e93620aa72c39` |
| 122.8 | 0 | 0 | 0.0 | 0 | `93de7a4aa11a4cf4ab8342e54e05e5b8` |
| 124.0 | 0 | 0 | 0.0 | 0 | `a874a293a07042c5a9414e1832af4186` |
| 126.0 | 0 | 0 | 0.0 | 0 | `9f54e97865084df69f5cb9769fd8508e` |
| 127.6 | 0 | 0 | 0.0 | 0 | `0f773ae984234c1e82d56cf14fc358b4` |
| 129.0 | 0 | 0 | 0.0 | 0 | `8becd121343846d987b64d9662fd7aa7` |
| 130.4 | 0 | 0 | 0.0 | 0 | `758bd9a4289840b5aed4ffb5ba8a87d7` |
| 132.4 | 0 | 0 | 0.0 | 0 | `b0f83d04c7464a298368294999334009` |
| 133.8 | 0 | 0 | 0.0 | 0 | `5489d9814eaa434ea4420eb74b038a67` |
| 135.6 | 0 | 0 | 0.0 | 0 | `6efbca248f9446b2b0bd2aa2d8744b50` |
| 136.8 | 0 | 0 | 0.0 | 0 | `dfdf8a3a27d9473395e0364d1ea0b532` |
| 138.4 | 0 | 0 | 0.0 | 0 | `32363d5174f845cea68d0b400e4def6c` |
| 140.2 | 0 | 0 | 0.0 | 0 | `de07097cbdc74efcb1206f4c7a4ab4f3` |
| 141.8 | 0 | 0 | 0.0 | 0 | `181505cb70f74b5697d0de45bedd095e` |
| 143.4 | 0 | 0 | 0.0 | 0 | `81e44481e6e14708ac01563a7e526d9e` |
| 144.8 | 0 | 0 | 0.0 | 0 | `25d1f648b8214ec08133d9efa71cf47b` |
| 146.6 | 0 | 0 | 0.0 | 0 | `136930ccf6dd47be8631697630d16e3e` |
| 148.4 | 0 | 0 | 0.0 | 0 | `14f8d987f74a42efb560dd35b4e9de67` |
| 150.2 | 0 | 0 | 0.0 | 0 | `1571119193b1416bb133bbe070bb4a5e` |
| 151.6 | 0 | 0 | 0.0 | 0 | `d940f09df9b449c0b9ab0bcb2bd03d2b` |
| 153.0 | 0 | 0 | 0.0 | 0 | `cea6baf9bb414df2a6e620f02bf22b36` |
| 155.0 | 0 | 0 | 0.0 | 0 | `7285baa7fbab4e72ac14d8e7bcbe1797` |
| 156.8 | 0 | 0 | 0.0 | 0 | `6970c6cc275c487f92aebb2b148d146a` |
| 157.8 | 0 | 0 | 0.0 | 0 | `b5e460cb22454d31b6d9ad5740691f09` |
| 159.6 | 0 | 0 | 0.0 | 0 | `6124204fa53f4c53944685b48b732918` |
| 161.6 | 0 | 0 | 0.0 | 0 | `578901aa80f542809f3929ba341eb223` |
| 163.6 | 0 | 0 | 0.0 | 0 | `ca7ceec0257d4b1fb34da6b162823746` |
| 164.8 | 0 | 0 | 0.0 | 0 | `02481bd1d7e147b5ad1289360597ede8` |
| 166.4 | 0 | 0 | 0.0 | 0 | `6e877b6d94754b5aaf111bf4aa30570f` |
| 168.4 | 0 | 0 | 0.0 | 0 | `afddeeb48ec54895adeec1554bc959f3` |
| 169.8 | 0 | 0 | 0.0 | 0 | `9bfcccfcc3c643049f3c5d43a69563be` |
| 171.6 | 0 | 0 | 0.0 | 0 | `963f7b48a8d8436e909305913d891816` |
| 173.2 | 0 | 0 | 0.0 | 0 | `069c511e442f4eff883d20d2577e32ee` |
| 175.2 | 0 | 0 | 0.0 | 0 | `19723223bfc14c559ef64e22bba9ddf2` |
| 176.8 | 0 | 0 | 0.0 | 0 | `2b0685261efa4fd7944e1eeb13620ce0` |
| 178.2 | 0 | 0 | 0.0 | 0 | `a1154102b550427eb8cea75feba1e80b` |
| 180.2 | 0 | 0 | 0.0 | 0 | `d5cc7d03199f46eea5bb9c4529eedf86` |
| 182.2 | 0 | 0 | 0.0 | 0 | `5c669c5843d144829906082bf00d3690` |
| 183.8 | 0 | 0 | 0.0 | 0 | `9e55d9faf4d34e248d016e7e7af72d06` |
| 184.8 | 0 | 0 | 0.0 | 0 | `79a09e61f80e477192cf4425f0d22f20` |
| 186.8 | 0 | 0 | 0.0 | 0 | `b973a842daa5446690256da15d3738cb` |
| 188.2 | 0 | 0 | 0.0 | 0 | `726ea8d9303543159b74005a94d241a7` |
| 189.8 | 0 | 0 | 0.0 | 0 | `310e1e06869b44beb7b82636cbcdc491` |
| 191.2 | 0 | 0 | 0.0 | 0 | `01c109d4771a452ebdaf0f8d617806dd` |
| 192.8 | 0 | 0 | 0.0 | 0 | `8b6268df83774dc79cab69f33813fc0b` |
| 193.8 | 0 | 0 | 0.0 | 0 | `c55b065cbcef4f8facaf453a601729fa` |
| 195.8 | 0 | 0 | 0.0 | 0 | `0e834cd3590c4492ad389aacfe2e330f` |
| 197.6 | 0 | 0 | 0.0 | 0 | `e4b58423a3884c37846ab94063f98c9e` |
| 199.2 | 0 | 0 | 0.0 | 0 | `5ffd29b1dc0e46159a4640eb31c0249e` |
| 200.8 | 0 | 0 | 0.0 | 0 | `614dfafa621c4524ad37c3ea81b2f945` |
| 202.0 | 0 | 0 | 0.0 | 0 | `1b16666c3058402fa7a029c91842b9fb` |
| 203.8 | 0 | 0 | 0.0 | 0 | `25d75cc78c8c4449b5a710c7860028a3` |
| 205.4 | 0 | 0 | 0.0 | 0 | `8152ee8909bd4471b686a37d90469e66` |
| 207.0 | 0 | 0 | 0.0 | 0 | `6f59ff7223a2426d8948e46bf381709f` |
| 208.8 | 0 | 0 | 0.0 | 0 | `b1a7de5cd3bd4e3596737ba399179bf2` |
| 210.0 | 0 | 0 | 0.0 | 0 | `3ee73731d6c1463cab1ba30c531f03f1` |
| 211.6 | 0 | 0 | 0.0 | 0 | `54b0c34f3e654758baa552676924b381` |
| 213.4 | 0 | 0 | 0.0 | 0 | `5915dd4cf5a94adcaadd611ee78363ab` |
| 215.4 | 0 | 0 | 0.0 | 0 | `540a083e4b6449429263bd4434099311` |
| 216.8 | 0 | 0 | 0.0 | 0 | `7d4fbf2cc20e49b7af1d14f2f9f7cd3d` |
| 218.6 | 0 | 0 | 0.0 | 0 | `5a53b2ddd9a14bfa8f1e287c73ff66e8` |
| 220.6 | 0 | 0 | 0.0 | 0 | `e9f2374165c649cb9bdfabab6e65b560` |
| 222.6 | 0 | 0 | 0.0 | 0 | `a391c047187c4d7982c45d35080ffe83` |
| 224.0 | 0 | 0 | 0.0 | 0 | `478fac091cf74f6d9b14ed2e9eb6d2b9` |
| 226.0 | 0 | 0 | 0.0 | 0 | `0e42713bf4d94845b7f8ba62de441267` |
| 227.8 | 0 | 0 | 0.0 | 0 | `3a3dca5c30714ccda4f4fd57339b0273` |
| 229.6 | 0 | 0 | 0.0 | 0 | `4b8196cbc97140b6afa8b74251021f06` |
| 231.0 | 0 | 0 | 0.0 | 0 | `495edc36f41f4430a96b75fc283522b1` |
| 233.0 | 0 | 0 | 0.0 | 0 | `5d8de83a09714d8fab85c93443971e0d` |
| 234.4 | 0 | 0 | 0.0 | 0 | `fc699955eef6445db7a83386dc3334b8` |
| 236.0 | 0 | 0 | 0.0 | 0 | `88b269fab9be4c7e802ef62e503d55cd` |
| 237.6 | 0 | 0 | 0.0 | 0 | `8fb83714d12c45ddb926a78735f0650a` |
| 239.2 | 0 | 0 | 0.0 | 0 | `8e2da51a9bee4dc3af2d79d8b880c351` |
| 241.2 | 0 | 0 | 0.0 | 0 | `5dbf26d280fa41f0bca5decb653923ea` |
| 242.6 | 0 | 0 | 0.0 | 0 | `d540d3cff8fe4b7891ad0f4a89669536` |
| 244.6 | 0 | 0 | 0.0 | 0 | `d6fbc042137c457a92a288387b04e7d6` |
| 246.4 | 0 | 0 | 0.0 | 0 | `30700ae730e847e48948e760b6be8894` |
| 248.0 | 0 | 0 | 0.0 | 0 | `560fc479a965497396efe1b8c0b69ee6` |
| 249.4 | 0 | 0 | 0.0 | 0 | `37aae282ad664e088b091c62be85e4ce` |
| 250.8 | 0 | 0 | 0.0 | 0 | `01f5319b3ed846c294dca89686793775` |
| 252.4 | 0 | 0 | 0.0 | 0 | `ca4adbeffe2f4cf3a8035287664b4184` |
| 253.6 | 0 | 0 | 0.0 | 0 | `d301ba139cba40b188c98f94bdcb82e9` |
| 255.6 | 0 | 0 | 0.0 | 0 | `3d387605489c4181941a3fb6973fece3` |
| 257.2 | 0 | 0 | 0.0 | 0 | `5027a153e4df4a20954547d484964172` |
| 259.0 | 0 | 0 | 0.0 | 0 | `f7d787b56a40443bbf61c1240246fb7c` |
| 260.4 | 0 | 0 | 0.0 | 0 | `d7a5ba43917444bcb0ec74864908beac` |
| 261.8 | 0 | 0 | 0.0 | 0 | `40a3a292a7a94c2a9c1b58c2e1d6a830` |
| 263.4 | 0 | 0 | 0.0 | 0 | `58373812cfa4458c8cdd2a16858d96db` |
| 265.0 | 0 | 0 | 0.0 | 0 | `fa6aa66d9ec846a4b617e70750a59810` |
| 267.0 | 0 | 0 | 0.0 | 0 | `59d2f2e9d63643609ab4eda20a6a424a` |
| 268.6 | 0 | 0 | 0.0 | 0 | `9a2ce87a825348c2a58aaa8806260759` |
| 270.4 | 0 | 0 | 0.0 | 0 | `eb3fd6833cfe4e92bfc2b4e4c17f182f` |
| 272.0 | 0 | 0 | 0.0 | 0 | `78d1df606b4b432b908306636af55022` |
| 274.0 | 0 | 0 | 0.0 | 0 | `63580e505d14478697318dfcb310268d` |
| 275.6 | 0 | 0 | 0.0 | 0 | `660e7162deb445cd980571c2181afc34` |
| 277.4 | 0 | 0 | 0.0 | 0 | `54c84363ecfb4f9daee842fb6637f589` |
| 279.2 | 0 | 0 | 0.0 | 0 | `fa1fe9b64a3d444bbe564d4edc8188e1` |
| 281.2 | 0 | 0 | 0.0 | 0 | `75ea4ed1f3484beabb521f4ab52e25cd` |
| 282.6 | 0 | 0 | 0.0 | 0 | `27fa524cc1ee48f989cfeeb772e7d383` |
| 284.4 | 0 | 0 | 0.0 | 0 | `6a3085bdb1044a3686e8c6835abc13a7` |
| 286.2 | 0 | 0 | 0.0 | 0 | `e75313803dbd48129c0b196f4658a89f` |
| 288.2 | 0 | 0 | 0.0 | 0 | `50c1a27712ac4525929b43ce31064f05` |
| 289.6 | 0 | 0 | 0.0 | 0 | `a3ec30655cee4d86aecf3e015263842c` |
| 291.2 | 0 | 0 | 0.0 | 0 | `53716e48c4554ce8aa6f16f21cd440e7` |
| 292.8 | 0 | 0 | 0.0 | 0 | `d976bd828ed14c6ead654e55f55e15d2` |
| 294.8 | 0 | 0 | 0.0 | 0 | `eb56b82027a04d16be0197d3e4674e8e` |
| 296.6 | 0 | 0 | 0.0 | 0 | `d4fc6f649a6c43719e0bf16776d59e5f` |
| 298.2 | 0 | 0 | 0.0 | 0 | `100ed14b4a254a709c2ba476f6512c18` |
| 300.0 | 0 | 0 | 0.0 | 0 | `b2bb64b207bf442cb475829698345bf7` |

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
| CPU | 633 | 0.240703864761306 / 0.5849062520137522 | 0 / 8 | 8 / 0 | 8 / 0 | 4 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 8 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/8 | 0.0% | no attributable action-effect or objective-progress evidence (8) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 63 | 0 / 0 | 601 | 12 | 1.0 | 0 |
| 30.0–60.0 | 61 | 0 / 0 | 386 | 4 | 0.0 | 0 |
| 60.0–90.0 | 57 | 0 / 0 | 212 | 5 | 0.0 | 0 |
| 90.0–120.0 | 62 | 0 / 0 | 204 | 20 | 0.0 | 0 |
| 120.0–150.0 | 62 | 0 / 0 | 106 | 7 | 0.0 | 0 |
| 150.0–180.0 | 66 | 0 / 0 | 160 | 1 | 0.0 | 0 |
| 180.0–210.0 | 67 | 0 / 0 | 97 | 0 | 0.0 | 0 |
| 210.0–240.0 | 68 | 0 / 0 | 16 | 0 | 0.0 | 0 |
| 240.0–270.0 | 63 | 0 / 0 | 87 | 4 | 0.0 | 0 |
| 270.0–300.0 | 64 | 0 / 0 | 134 | 3 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–390.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 390.0–403.44852011901094 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `9d2f772dfb5646f1857cbfd39a9e6400` |
| 1.4 | 0 | 0 | 0.0 | 0 | `dc5c972d01414d32b7315e89ed65c93b` |
| 3.2 | 0 | 0 | 0.0 | 0 | `69e9d34e988747ae8ab61a41ee4b95dd` |
| 5.2 | 0 | 0 | 0.0 | 0 | `41980d5f60fa4c179790d8d3d6736b64` |
| 7.2 | 0 | 0 | 0.0 | 0 | `989ce85c915b4bd6bf9c4ee4ebdea514` |
| 8.4 | 0 | 0 | 0.0 | 0 | `7d50eb80830b47e1b4203ccb2ca63a1c` |
| 9.8 | 1 | 1 | 0.0 | 1 | `585f1c45b61d4c50824e9290d36da340` |
| 11.2 | 1 | 1 | 0.0 | 0 | `63e4458baecc45cc8b51ca7d90b08c9d` |
| 12.8 | 1 | 1 | 0.0 | 0 | `a18a7afc415b48618595a35f8318a5dd` |
| 14.8 | 1 | 1 | 0.0 | 0 | `51455c31865541e8a965a0c5a43c518e` |
| 16.4 | 1 | 1 | 0.0 | 0 | `fa476d2ca7174943a1fb38805be011cf` |
| 18.2 | 1 | 1 | 0.0 | 0 | `fe8903cbe46f404c8798bd19e4a935f8` |
| 20.0 | 1 | 1 | 0.0 | 0 | `900edbc98d0e45fabf618ecf424c138b` |
| 21.8 | 1 | 1 | 0.0 | 0 | `37414733b787414ea284d2f7b7740faf` |
| 23.2 | 1 | 1 | 0.0 | 0 | `31213269c2b1446a90947ec93d32c701` |
| 25.0 | 1 | 1 | 0.0 | 0 | `625579fddd80418c862164efc5970170` |
| 26.4 | 1 | 1 | 0.0 | 0 | `f34389f903644d1bb040cc56440892f8` |
| 28.2 | 1 | 1 | 0.0 | 0 | `72b5167f12cb4032b2dfa03ac3cff3cd` |
| 30.0 | 1 | 1 | 0.0 | 0 | `dd147c20e58d45dea12fdd71da98c56c` |
| 31.4 | 1 | 1 | 0.0 | 0 | `3cffcfc919bf4961bb8d664ff0cfc2da` |
| 33.0 | 1 | 1 | 0.0 | 0 | `cd874a66e3aa42bd94e052cf4a01bcc2` |
| 34.8 | 1 | 1 | 0.0 | 0 | `ae58c703cebf458dad022cfef53c4f7b` |
| 36.4 | 1 | 1 | 0.0 | 0 | `b4f8140e981e42979ec8a5dad67c77f3` |
| 38.4 | 1 | 1 | 0.0 | 0 | `320869ae1e43498d8f4455636d950eca` |
| 40.2 | 1 | 1 | 0.0 | 0 | `8c03f403e8414dd9b717ef3057173618` |
| 41.8 | 1 | 1 | 0.0 | 0 | `7ed4290fcf3e48c0bcb05bcac12b67b0` |
| 43.6 | 1 | 1 | 0.0 | 0 | `6e74c4d44acf48c7bfdd669784510b11` |
| 45.2 | 1 | 1 | 0.0 | 0 | `078b6b56e7e54b0ba32dea6b027f6fe3` |
| 47.0 | 1 | 1 | 0.0 | 0 | `6865f41d5e314f67b50771b899a4fc73` |
| 48.8 | 1 | 1 | 0.0 | 0 | `759b7bf7533f414c8ebc372556effaef` |
| 50.4 | 1 | 1 | 0.0 | 0 | `09e714e251fb47779751730db1b7322f` |
| 52.2 | 1 | 1 | 0.0 | 0 | `cf95e1a8086e4d319c2b300e8eef2282` |
| 54.0 | 1 | 1 | 0.0 | 0 | `457165bf21a84e97a19f2ab3616e606e` |
| 56.0 | 1 | 1 | 0.0 | 0 | `92e5f874ac7c464284db455e4a9b50bf` |
| 58.0 | 1 | 1 | 0.0 | 0 | `ea8ec8c2ca684353ac3984b33986952c` |
| 59.8 | 1 | 1 | 0.0 | 0 | `79de5ee6b0c643ca8f4b7e24a2b08517` |
| 61.8 | 1 | 1 | 0.0 | 0 | `17433ec08fdc425d8353ebcde27f969c` |
| 63.4 | 1 | 1 | 0.0 | 0 | `76479082933b4562b4df9bf31cd59106` |
| 65.2 | 1 | 1 | 0.0 | 0 | `2e60e1e8704e4420bd5783732ee9c398` |
| 66.6 | 1 | 1 | 0.0 | 0 | `b80d4acaefe74e818953e17ec5ed0c3b` |
| 68.4 | 1 | 1 | 0.0 | 0 | `d78eff77e911443eaf6247381821a39c` |
| 70.2 | 1 | 1 | 0.0 | 0 | `d6b20492295b4636b0d898c6576d2b68` |
| 71.8 | 1 | 1 | 0.0 | 0 | `d7da052a1f3247ae98c25d3fa3b86986` |
| 73.4 | 1 | 1 | 0.0 | 0 | `1c4e9354b70a428eb41dd5d7c41bc798` |
| 75.0 | 1 | 1 | 0.0 | 0 | `4d535e0917e14f13a22d4e3f2b0faa9b` |
| 76.6 | 1 | 1 | 0.0 | 0 | `7d1bd7c92e954c6d8e623bd7c0423c1c` |
| 78.4 | 1 | 1 | 0.0 | 0 | `43100ac80c8241cd81a24d2ef46266e8` |
| 80.4 | 1 | 1 | 0.0 | 0 | `0113522de5e74a9cbe3f51bfcbdcb997` |
| 82.0 | 1 | 1 | 0.0 | 0 | `711c338fb54741a093a9c7a5a0709b95` |
| 83.8 | 1 | 1 | 0.0 | 0 | `1e2960a33b64464e9fe60826da19b274` |
| 85.8 | 1 | 1 | 0.0 | 0 | `ce483f1157c74a269ccaa8510eb4b71b` |
| 87.4 | 1 | 1 | 0.0 | 0 | `0330ff153b62420090055955a57b7b12` |
| 89.2 | 1 | 1 | 0.0 | 0 | `4f69f749511544fba8fd2b9c85dce6de` |
| 91.0 | 1 | 1 | 0.0 | 0 | `5e76dc0c4a1d41a4b4beaff27ea9705c` |
| 92.8 | 1 | 1 | 0.0 | 0 | `cf42be12cfe2456cbe965b4a0518135f` |
| 94.2 | 1 | 1 | 0.0 | 0 | `3234d078f78541fe8f77291c9be7b791` |
| 96.2 | 1 | 1 | 0.0 | 0 | `5ac2f087bb3541c6aaa7b7dc13010a13` |
| 98.2 | 1 | 1 | 0.0 | 0 | `a453a3d2fed64dca8b5f320861f16f23` |
| 100.2 | 1 | 1 | 0.0 | 0 | `6f1afa8ae7e64a4cb0915a182e7ef105` |
| 101.8 | 1 | 1 | 0.0 | 0 | `9f5d1f7c06aa4f6e8b8ca4bb9ebdacf9` |
| 103.8 | 1 | 1 | 0.0 | 0 | `fb7aa5177856450981835b29b1b3baf7` |
| 105.8 | 1 | 1 | 0.0 | 0 | `216c50b23d5940dbaf51e20e3fceb240` |
| 107.6 | 1 | 1 | 0.0 | 0 | `2a46d425c4e34aea862b762b8a1f4475` |
| 109.2 | 1 | 1 | 0.0 | 0 | `7467117aeea94962937fd1f62940b9e5` |
| 110.6 | 1 | 1 | 0.0 | 0 | `bf5ac6367d514969b3cb176c59550891` |
| 112.2 | 1 | 1 | 0.0 | 0 | `5280b094e5c64f148d57c77e8efadc13` |
| 113.8 | 1 | 1 | 0.0 | 0 | `170d403f157c4992a623b5eb35a71e27` |
| 115.4 | 1 | 1 | 0.0 | 0 | `67ffe276b79040e5b4085945b318f821` |
| 117.4 | 1 | 1 | 0.0 | 0 | `4ead43d4dd3c43a2bf463a8d778e6d7c` |
| 119.4 | 1 | 1 | 0.0 | 0 | `ae61f7d5180e46c086b7d4faa7c419db` |
| 121.2 | 1 | 1 | 0.0 | 0 | `636391f4a0a048ccb68631062ecef62d` |
| 123.0 | 1 | 1 | 0.0 | 0 | `dd83e2201755429fb6320ca23d6052d8` |
| 125.0 | 1 | 1 | 0.0 | 0 | `9146a1b51ce445a281017a69dffd911d` |
| 126.8 | 1 | 1 | 0.0 | 0 | `f5f611971dde4c169f046893350e85d8` |
| 128.2 | 1 | 1 | 0.0 | 0 | `62befa532ad64d94ac34c54989d27291` |
| 130.2 | 1 | 1 | 0.0 | 0 | `1530d5f7501c411f96fd3e200d4f0df7` |
| 132.2 | 1 | 1 | 0.0 | 0 | `e7a33139519f4e33a4ff499da6194b52` |
| 133.8 | 1 | 1 | 0.0 | 0 | `37547398150f42b887ed66ca2721dfe8` |
| 135.2 | 1 | 1 | 0.0 | 0 | `18e7f634090a442bb694d9625c3328ec` |
| 137.0 | 1 | 1 | 0.0 | 0 | `d1f2a247818340138a63df0f5d422a4d` |
| 139.0 | 1 | 1 | 0.0 | 0 | `f073fcb7055041168620060da52d7696` |
| 141.0 | 1 | 1 | 0.0 | 0 | `ecaf170f5f02403ca21363f433b84cb0` |
| 142.8 | 1 | 1 | 0.0 | 0 | `7ec51bbc82d44fdab12cdc26d580158f` |
| 144.8 | 1 | 1 | 0.0 | 0 | `fbd54c785b2a4c1c83cbacc9b0bfe6d3` |
| 146.8 | 1 | 1 | 0.0 | 0 | `15ab68b1b08146cb834d31b9343be1ab` |
| 148.4 | 1 | 1 | 0.0 | 0 | `9f8373f814ca419aa7e7bef9b4392066` |
| 150.4 | 1 | 1 | 0.0 | 0 | `6f994c4db34d4664ba28418c0581b9c7` |
| 152.4 | 1 | 1 | 0.0 | 0 | `a6e143c56c254318ae47c550366d420f` |
| 154.2 | 1 | 1 | 0.0 | 0 | `2e116f447a31487fa5d024f9bb69e7d4` |
| 156.2 | 1 | 1 | 0.0 | 0 | `2da2a5a5c9314a00a3c1036f82d4223d` |
| 158.2 | 1 | 1 | 0.0 | 0 | `fe71f93d92b6474b8ce389232dfb9ee3` |
| 160.2 | 1 | 1 | 0.0 | 0 | `4278bbfcfbb44ce5a11b05b4db2a9c5c` |
| 162.0 | 1 | 1 | 0.0 | 0 | `1b6e0efcd9844c4ca90c2b2ef610b222` |
| 164.0 | 1 | 1 | 0.0 | 0 | `3660ab0a5eb649c0a43691579f174a79` |
| 166.0 | 1 | 1 | 0.0 | 0 | `ca3e0f98c8b041f2be61dd6aa6d960b5` |
| 167.8 | 1 | 1 | 0.0 | 0 | `b9da03051749477985a46084f4fc07ac` |
| 169.8 | 1 | 1 | 0.0 | 0 | `cb6892e3eb534810996642b3b6917ef9` |
| 171.8 | 1 | 1 | 0.0 | 0 | `d02c87f5756546b0af97b30513d300fd` |
| 173.6 | 1 | 1 | 0.0 | 0 | `04f8ad4045b5481dacd07191e0e5744e` |
| 175.6 | 1 | 1 | 0.0 | 0 | `07393ca3d4594f0e82b327c4d4092760` |
| 177.2 | 1 | 1 | 0.0 | 0 | `eaa4e960627048c783ffc7939550a6df` |
| 179.0 | 1 | 1 | 0.0 | 0 | `63f98c3fb49244bf84fce91734c66b60` |
| 180.6 | 1 | 1 | 0.0 | 0 | `984128ba42314373aabbdffa7bbfabfc` |
| 182.6 | 1 | 1 | 0.0 | 0 | `c1bfee2d39c0488aadf5387bf8354f1f` |
| 184.4 | 1 | 1 | 0.0 | 0 | `05d065d3b60848c59b82c5bd42762622` |
| 186.2 | 1 | 1 | 0.0 | 0 | `4b792dd39b7a4f718948e9e0ac8da46e` |
| 188.0 | 1 | 1 | 0.0 | 0 | `1805833c8f504df6baeb1461f14216d4` |
| 190.0 | 1 | 1 | 0.0 | 0 | `885088b57753486195318c03cce059eb` |
| 192.0 | 1 | 1 | 0.0 | 0 | `b295f57ff52146f6b02952fb648d69cc` |
| 193.6 | 1 | 1 | 0.0 | 0 | `93100da46c174566a9ca8c2b493dda0b` |
| 195.4 | 1 | 1 | 0.0 | 0 | `55e69a1756f7475b9c73f17e1cc55790` |
| 197.4 | 1 | 1 | 0.0 | 0 | `bdedac69d391482ab60e4294f43a85d7` |
| 199.2 | 1 | 1 | 0.0 | 0 | `53d651f348fe4226993b2396b2d0dea9` |
| 201.0 | 1 | 1 | 0.0 | 0 | `ffdd2c9e18f3413597d70fe3c512836a` |
| 203.0 | 1 | 1 | 0.0 | 0 | `79fcb9078b394a3c87b44a43bebbfa9b` |
| 205.0 | 1 | 1 | 0.0 | 0 | `708f98ec16b841bea3e82a582d35efff` |
| 207.0 | 1 | 1 | 0.0 | 0 | `e0a0490cbae4432f9c8ea3de549c58db` |
| 209.0 | 1 | 1 | 0.0 | 0 | `a06d79f6b82a4846bf75cccc9082d4c1` |
| 211.0 | 1 | 1 | 0.0 | 0 | `e9e7c129cb9a4f36aae70833de304ae4` |
| 213.0 | 1 | 1 | 0.0 | 0 | `e32ae5bfc2034ff4b4674d134dfaef2e` |
| 215.0 | 1 | 1 | 0.0 | 0 | `bae367c4507149339a337b30ceecf2d0` |
| 217.0 | 1 | 1 | 0.0 | 0 | `c9260f21c9a34704b80a92cb8b045c1c` |
| 218.8 | 1 | 1 | 0.0 | 0 | `f9d0f15d35694172a509f543bfb64500` |
| 220.6 | 1 | 1 | 0.0 | 0 | `c4569aa8db464181b49cc84a787ee2df` |
| 222.6 | 1 | 1 | 0.0 | 0 | `c9fbbce8beb04eaba751d8e519cf4a29` |
| 224.4 | 1 | 1 | 0.0 | 0 | `1bd16faef7284f61aececbe4fce191e7` |
| 226.4 | 1 | 1 | 0.0 | 0 | `78c6e8629d62432589f877b2df468afe` |
| 228.4 | 1 | 1 | 0.0 | 0 | `4dcd6c0edaaa47668c5ced18c80ae196` |
| 230.4 | 1 | 1 | 0.0 | 0 | `bec7799f4e74476d92c42384cdb63a64` |
| 232.2 | 1 | 1 | 0.0 | 0 | `07cbf0ecc26243a99a9ea098deeec90d` |
| 234.2 | 1 | 1 | 0.0 | 0 | `7213b3a72b3b4232ad012cdd8a7918a8` |
| 236.2 | 1 | 1 | 0.0 | 0 | `19b162a160c346eba332bb710e4a98b3` |
| 238.0 | 1 | 1 | 0.0 | 0 | `0ed909d049fe420abff6e2f23982b6ff` |
| 240.0 | 1 | 1 | 0.0 | 0 | `4c66c2160a114c95836615b9419f79a1` |
| 242.0 | 1 | 1 | 0.0 | 0 | `a9b191f825ba41c1a8409dc7da0866c7` |
| 244.0 | 1 | 1 | 0.0 | 0 | `13b8101b3bd142cabde79fe5351ca588` |
| 246.0 | 1 | 1 | 0.0 | 0 | `c1b794faa6fc4bc3b1fcc41407ef068e` |
| 248.0 | 1 | 1 | 0.0 | 0 | `dbc5720b79634941b47fa25021675971` |
| 249.8 | 1 | 1 | 0.0 | 0 | `c1025bf75b064c52bd91be6dd8793b63` |
| 251.8 | 1 | 1 | 0.0 | 0 | `99841e961b1e43e48f83d8b13e746a24` |
| 253.8 | 1 | 1 | 0.0 | 0 | `b8dca1fc24424b0ca75833cf83dce9a3` |
| 255.6 | 1 | 1 | 0.0 | 0 | `cb75bacffe454b7fb1a6d212a823cd64` |
| 257.2 | 1 | 1 | 0.0 | 0 | `91d4ad4122854c27ab6056c10220d2c2` |
| 259.0 | 1 | 1 | 0.0 | 0 | `926cb53bc52d4076b82287ae2ca7dc66` |
| 261.0 | 1 | 1 | 0.0 | 0 | `46bab39cd68a4eb78858202fe39e8d0d` |
| 262.6 | 1 | 1 | 0.0 | 0 | `ba3ce2ad9f1847ceb8c86a0a505ed420` |
| 264.4 | 1 | 1 | 0.0 | 0 | `9e8eb94e037d4e0d9092d18a6030506b` |
| 266.4 | 1 | 1 | 0.0 | 0 | `a15792cec6b246d99f071d0040fe14b4` |
| 268.0 | 1 | 1 | 0.0 | 0 | `d9c686b8139c45df8a529aebb7ae4de5` |
| 269.6 | 1 | 1 | 0.0 | 0 | `b634e55979c54429a65a0b839d9feecd` |
| 271.2 | 1 | 1 | 0.0 | 0 | `a1c9163f42424907926645ad2746926a` |
| 273.0 | 1 | 1 | 0.0 | 0 | `a6f1d283e25c4887ac0b288185880597` |
| 274.8 | 1 | 1 | 0.0 | 0 | `e6d74d20b21f44d894cb78d03f277715` |
| 276.6 | 1 | 1 | 0.0 | 0 | `d74b2f7ef6574b649bf7749a319004d2` |
| 278.6 | 1 | 1 | 0.0 | 0 | `7fcaa8f3e8a74fcd9c573395b263272f` |
| 280.6 | 1 | 1 | 0.0 | 0 | `6832440cee564d94938e402a5082ed84` |
| 282.2 | 1 | 1 | 0.0 | 0 | `d5ec40d3db294962ad3536a84d715dfd` |
| 284.2 | 1 | 1 | 0.0 | 0 | `7e8a7a2eb5f94d328f3d6cd9a67b514e` |
| 286.2 | 1 | 1 | 0.0 | 0 | `c105110481a340c783eadbde40e25c52` |
| 288.2 | 1 | 1 | 0.0 | 0 | `ff404d44fb1f48438548abefacbc12ef` |
| 289.8 | 1 | 1 | 0.0 | 0 | `c677d44fd1f44c239b7a557653b40043` |
| 291.4 | 1 | 1 | 0.0 | 0 | `a072df4dc48742309e7b236a2cafd2f5` |
| 293.4 | 1 | 1 | 0.0 | 0 | `1a2c3cebbfcc4cf2b895014e523c2db5` |
| 295.0 | 1 | 1 | 0.0 | 0 | `4390a1c2fada42f5975f8aebdcb5c6c9` |
| 296.8 | 1 | 1 | 0.0 | 0 | `d26a889a93664c24b6df2c1e84681583` |
| 298.6 | 1 | 1 | 0.0 | 0 | `afec5ef8a3f9407b8c37537af4141b44` |
| 300.0 | 1 | 1 | 0.0 | 0 | `206ca4a06f294a44b7bbd78e946cc331` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=8
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 597 | 0.2445183063801097 / 0.4491585810028482 | 0 / 54 | 54 / 0 | 54 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 54 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/54 | 0.0% | no attributable action-effect or objective-progress evidence (54) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 54 | 0 / 0 | 255 | 12 | 30.0 | 0 |
| 30.0–60.0 | 57 | 0 / 0 | 502 | 9 | 30.0 | 0 |
| 60.0–90.0 | 54 | 0 / 0 | 700 | 16 | 32.0 | 0 |
| 90.0–120.0 | 57 | 0 / 0 | 18 | 1 | 19.0 | 0 |
| 120.0–150.0 | 58 | 0 / 0 | 236 | 7 | 0.0 | 0 |
| 150.0–180.0 | 54 | 0 / 0 | 1257 | 35 | 0.0 | 0 |
| 180.0–210.0 | 56 | 0 / 0 | 851 | 20 | 0.0 | 0 |
| 210.0–240.0 | 57 | 0 / 0 | 1007 | 26 | 0.0 | 0 |
| 240.0–270.0 | 58 | 0 / 0 | 317 | 5 | 0.0 | 0 |
| 270.0–300.0 | 92 | 0 / 0 | 407 | 13 | 0.0 | 0 |
| 300.0–308.63799565299996 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e554b13570964d68ad4848fea94053a2` |
| 2.0 | 2 | 2 | 0.0033333333333333335 | 2 | `de942ca0caa54527a1f2b3ea7fd3eacb` |
| 4.0 | 4 | 4 | 0.006666666666666667 | 2 | `e2c3cf67492640fa87279daea765649f` |
| 6.0 | 6 | 6 | 0.01 | 2 | `2c06e536d14a4d8ca8b13575272602ce` |
| 7.6 | 7 | 7 | 0.011666666666666667 | 1 | `b0d4b3d7921a4becbb89784b073b88a9` |
| 9.2 | 9 | 9 | 0.015 | 2 | `6473472335d644f8a9c1fdaa3f76f2c9` |
| 10.8 | 10 | 10 | 0.016666666666666666 | 1 | `898260bdca7544fa8024c2a04257b280` |
| 12.4 | 12 | 12 | 0.02 | 2 | `1f4774c6ac094215ba3f691c14dd7bf4` |
| 14.2 | 14 | 14 | 0.023333333333333334 | 2 | `879e680627b4464f8912b44de0dd8094` |
| 15.4 | 15 | 15 | 0.025 | 1 | `09f75d496be34c9696632ff1521994d1` |
| 17.2 | 17 | 17 | 0.028333333333333332 | 2 | `dca8c196683c4a75b88a04ab83956144` |
| 18.8 | 19 | 19 | 0.03166666666666667 | 2 | `6cac16c532ec43728a3a95cad8becdab` |
| 20.4 | 20 | 20 | 0.03333333333333333 | 1 | `980f8b24a2064d3ebaa4b0631172ee98` |
| 22.0 | 22 | 22 | 0.03666666666666667 | 2 | `3f380db249ac487f9cd498b4da2d66d6` |
| 23.6 | 23 | 23 | 0.03833333333333333 | 1 | `df6aee5587984160a5f02893fdf3b5ae` |
| 25.2 | 25 | 25 | 0.041666666666666664 | 2 | `9054ab09dcf547bcad14e557b3f21a40` |
| 26.6 | 26 | 26 | 0.043333333333333335 | 1 | `13c11482a2f74cedb775fb941c8382cf` |
| 28.2 | 28 | 28 | 0.04666666666666667 | 2 | `85637c6734f84b389299673ce30d05d4` |
| 30.0 | 30 | 30 | 0.05 | 2 | `c44eb26f639a422ead04630aaff928f2` |
| 31.8 | 31 | 31 | 0.051666666666666666 | 1 | `b81a23a0212b48899866a73d96148f98` |
| 33.2 | 33 | 33 | 0.055 | 2 | `5ac092693fa94fd297c46c3af8ff2c8f` |
| 35.2 | 35 | 35 | 0.058333333333333334 | 2 | `b4303d5618864f5aab0c026cf46ec6d6` |
| 36.6 | 36 | 36 | 0.06 | 1 | `37139f12f88b470ab4ce6ae1291ccd69` |
| 38.4 | 38 | 38 | 0.06333333333333334 | 2 | `07c98134529143d2b9dd3d3c3e92e375` |
| 40.2 | 40 | 40 | 0.06666666666666667 | 2 | `17dcf3485a084a4cb2ce26022596a592` |
| 41.8 | 41 | 41 | 0.06833333333333333 | 1 | `99bd67f5c98341bc8e1d899efeadacc7` |
| 43.2 | 43 | 43 | 0.07166666666666667 | 2 | `9450c1c38d0147f68b29265c3619bcf6` |
| 44.8 | 45 | 45 | 0.075 | 2 | `cb4db229f67d4d24af17625b34ac1f20` |
| 46.4 | 46 | 46 | 0.07666666666666666 | 1 | `9b20fa21f65f4c86b87ef987a3b55c8a` |
| 47.8 | 48 | 48 | 0.08 | 2 | `53717706239f497490def2d946e963fb` |
| 49.4 | 49 | 49 | 0.08166666666666667 | 1 | `0841fcd84c984177bdfb30ee11f57c29` |
| 51.4 | 51 | 51 | 0.085 | 2 | `625e7c35c7f14c22be33e81553db1244` |
| 53.4 | 53 | 53 | 0.08833333333333333 | 2 | `099053fdeb3d4ff4b6f84e9b9e03f2a0` |
| 54.8 | 54 | 54 | 0.09 | 1 | `3728db0eadd54f87ba2c132204ffadf6` |
| 56.4 | 56 | 56 | 0.09333333333333334 | 2 | `4a92500d68c242f68659868f3b90599a` |
| 58.2 | 58 | 58 | 0.09666666666666666 | 2 | `818a8c3121874c31ae6b9a10d80081e8` |
| 60.2 | 60 | 60 | 0.1 | 2 | `902eaceedfab455e82a1efd42a57157f` |
| 61.8 | 62 | 62 | 0.10333333333333333 | 2 | `a7336fdfa7d14c34ba5220af34eba01d` |
| 63.6 | 63 | 63 | 0.105 | 1 | `7abbff2449644c129b496abdc9f931ed` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 2 | `98435ad101ee46f88d6d2671f71f3a51` |
| 66.8 | 67 | 67 | 0.11166666666666666 | 2 | `bfb7900f1f1e48c4a7913218b59ff76f` |
| 68.6 | 68 | 68 | 0.11333333333333333 | 1 | `17fef92d459848d98fd95910f8c2907b` |
| 70.0 | 70 | 70 | 0.11666666666666667 | 2 | `5ccb52a008c3446a96229b8982f523eb` |
| 71.6 | 71 | 71 | 0.11833333333333333 | 1 | `bd1c0eeb63ce412b829019f1b414f8d5` |
| 73.4 | 73 | 73 | 0.12166666666666667 | 2 | `f0936e1cb00d4715b033117d210de526` |
| 75.0 | 75 | 75 | 0.125 | 2 | `a813850759464e7a82a1ead69bcf1ecf` |
| 76.8 | 76 | 76 | 0.12666666666666668 | 1 | `be7299040273474199015b0f5a9a1fb8` |
| 78.2 | 78 | 78 | 0.13 | 2 | `a6e22208ad7d4997923c9b2f7a4dfbbc` |
| 80.0 | 80 | 80 | 0.13333333333333333 | 2 | `adb240bd321e4479822858cb1347f652` |
| 81.6 | 81 | 81 | 0.135 | 1 | `c05b56e705dc446d97a3777574d80938` |
| 83.2 | 83 | 83 | 0.13833333333333334 | 2 | `e4049d209c4a4c6ea727d60db260c9c5` |
| 84.6 | 84 | 84 | 0.14 | 1 | `0e0be8785fe942d5a9f9f9c252234ea5` |
| 86.4 | 86 | 86 | 0.14333333333333334 | 2 | `7398eabe94fd445b8773c5efbe7b0b1f` |
| 88.2 | 88 | 88 | 0.14666666666666667 | 2 | `09d4e5a5fc334b159da61b85ea1f3c6c` |
| 90.0 | 90 | 90 | 0.15 | 2 | `9a868dfb1687488bad0866e1c48fb743` |
| 91.8 | 91 | 91 | 0.15166666666666667 | 1 | `f9f71763b6a5477a9615446b1a9567a7` |
| 93.4 | 93 | 93 | 0.155 | 2 | `956d3248c1e5467d91810640b44b1615` |
| 95.0 | 95 | 95 | 0.15833333333333333 | 2 | `849472ad378a4d7994909e60094050cf` |
| 96.8 | 97 | 97 | 0.16166666666666665 | 2 | `adbc8427668642c38e06a22751df6473` |
| 98.6 | 98 | 98 | 0.16333333333333333 | 1 | `f39c28feb5264db98671ff13466e110d` |
| 100.0 | 100 | 100 | 0.16666666666666666 | 2 | `bb91e53f4a4d4e039fd1ae9eea3b99e3` |
| 101.8 | 102 | 102 | 0.17 | 2 | `d616156418f24b86be63940074d4b298` |
| 103.6 | 103 | 103 | 0.17166666666666666 | 1 | `93ea634c22ee428188a57c57737e2403` |
| 105.2 | 105 | 105 | 0.175 | 2 | `c32ce77843a44e4ebef465d08ade15ab` |
| 106.8 | 107 | 107 | 0.17833333333333334 | 2 | `53b635f915844835bf2fcf1a52e89c4c` |
| 108.6 | 107 | 107 | 0.17833333333333334 | 0 | `44e9f8292dfd4744af86e358ec8b3dda` |
| 110.4 | 107 | 107 | 0.17833333333333334 | 0 | `039bcc9debe54b27929daee9d7f39368` |
| 112.0 | 107 | 107 | 0.17833333333333334 | 0 | `bad0c5bf478f4d45b542206363193487` |
| 113.6 | 107 | 107 | 0.17833333333333334 | 0 | `524f5746f89048a6b0243bacdb00f85c` |
| 115.0 | 107 | 107 | 0.17833333333333334 | 0 | `6736aeefa67345029e0f434be6244f2b` |
| 116.8 | 107 | 107 | 0.17833333333333334 | 0 | `998f5ef1639a430e8fe69ed1e5b78c53` |
| 118.6 | 107 | 107 | 0.17833333333333334 | 0 | `6ad85b67ad4a449fb61acb6e7c597a38` |
| 120.4 | 107 | 107 | 0.17833333333333334 | 0 | `ed95caae7674494283f27c29e2bfebc0` |
| 121.8 | 107 | 107 | 0.17833333333333334 | 0 | `8ffe94075b8d484aafa7523c24687d81` |
| 123.6 | 107 | 107 | 0.17833333333333334 | 0 | `321ff4e2fa4a4984ad9f462b93786bfa` |
| 125.6 | 107 | 107 | 0.17833333333333334 | 0 | `8cc5b550d74b4f84b65f4693d5eb36eb` |
| 127.4 | 107 | 107 | 0.17833333333333334 | 0 | `9a1320ad892a4788abdcfb76bdf17259` |
| 129.2 | 107 | 107 | 0.17833333333333334 | 0 | `07b44007b6974c67bd9194e85eac77a2` |
| 131.0 | 107 | 107 | 0.17833333333333334 | 0 | `fa883e94cc4a40bd9db6c293f4f831fd` |
| 132.8 | 107 | 107 | 0.17833333333333334 | 0 | `af0574765c214c90a9201dd10c701dde` |
| 134.8 | 107 | 107 | 0.17833333333333334 | 0 | `7acc5a5bd15a4efb8fb0856277798110` |
| 136.4 | 107 | 107 | 0.17833333333333334 | 0 | `7bd72a9438884e95ab54b590402547ed` |
| 138.4 | 107 | 107 | 0.17833333333333334 | 0 | `13da03d5dfd44824ae973be0679c3ec6` |
| 140.2 | 107 | 107 | 0.17833333333333334 | 0 | `d6791964a4f84ead840390aad7b52079` |
| 141.8 | 107 | 107 | 0.17833333333333334 | 0 | `95d7704bbaf74dbba0abf445fe12160c` |
| 143.4 | 107 | 107 | 0.17833333333333334 | 0 | `c8498895367f4d6db5228f63407cf2ac` |
| 145.2 | 107 | 107 | 0.17833333333333334 | 0 | `06b6b94f6ecb4b60846dfcc2a2210619` |
| 146.8 | 107 | 107 | 0.17833333333333334 | 0 | `769bc3b9361c4e83b86390c0bc4588db` |
| 148.4 | 107 | 107 | 0.17833333333333334 | 0 | `cf448cf16271407eb020f3be0ac6fb37` |
| 149.8 | 107 | 107 | 0.17833333333333334 | 0 | `04b6e43a551948cebb4923f2dc7deec6` |
| 151.6 | 107 | 107 | 0.17833333333333334 | 0 | `d4a4bed8cb1b4c32a2af3039ff4217db` |
| 153.6 | 107 | 107 | 0.17833333333333334 | 0 | `22186bf1459f44bfbe7bec0588fa6415` |
| 155.6 | 107 | 107 | 0.17833333333333334 | 0 | `d83f9062e9664589a500777717505a17` |
| 157.2 | 107 | 107 | 0.17833333333333334 | 0 | `b280ebd56e1e40f2987fe4e03ee2e7ff` |
| 159.2 | 107 | 107 | 0.17833333333333334 | 0 | `6e30fb6edb834e3886a0f838b775b5d2` |
| 160.6 | 107 | 107 | 0.17833333333333334 | 0 | `d3ce967d0350479691649f3513405bf7` |
| 162.2 | 107 | 107 | 0.17833333333333334 | 0 | `d50f7cf07d84440c8060d94024ec6c37` |
| 163.8 | 107 | 107 | 0.17833333333333334 | 0 | `80ccb814ca86480e9455ca7273eb6f37` |
| 165.2 | 107 | 107 | 0.17833333333333334 | 0 | `155fc5511590460eb79374543e00c0fc` |
| 166.6 | 107 | 107 | 0.17833333333333334 | 0 | `6b5c81bfa8cf4cc9a5b30d047169dffd` |
| 168.2 | 107 | 107 | 0.17833333333333334 | 0 | `08549e3a03714c7b93bf3b29873992c8` |
| 169.8 | 107 | 107 | 0.17833333333333334 | 0 | `cc791d33d255446090361ce013f4bba0` |
| 171.2 | 107 | 107 | 0.17833333333333334 | 0 | `527bf2907a5b45b384942f46ae16814e` |
| 172.8 | 107 | 107 | 0.17833333333333334 | 0 | `00a3b7aa3731444f83233e55586b17d6` |
| 174.2 | 107 | 107 | 0.17833333333333334 | 0 | `80e34471e0724d8380b792bac15155af` |
| 175.8 | 107 | 107 | 0.17833333333333334 | 0 | `b916b8a2407e4b7fa87ec17562fd7cb7` |
| 177.4 | 107 | 107 | 0.17833333333333334 | 0 | `e1c1deda72ba4e118013703dcbcd4dac` |
| 179.0 | 107 | 107 | 0.17833333333333334 | 0 | `1f688d4a2d2e4f6ca35282682140da03` |
| 180.4 | 107 | 107 | 0.17833333333333334 | 0 | `e518c884488a4589b96a421139031d34` |
| 181.8 | 107 | 107 | 0.17833333333333334 | 0 | `598050d68c9f43a6bf7f91eada31561e` |
| 183.4 | 107 | 107 | 0.17833333333333334 | 0 | `0bdec8617d004d72a2706f515a4b1c38` |
| 185.0 | 107 | 107 | 0.17833333333333334 | 0 | `e5f7cf8447e544c8aea3a8dda7d880b6` |
| 186.4 | 107 | 107 | 0.17833333333333334 | 0 | `8a912b6f768e4fff98240539c7942d00` |
| 188.2 | 107 | 107 | 0.17833333333333334 | 0 | `5b4c73eae2514d8381ecaf6d4522e0d6` |
| 189.8 | 107 | 107 | 0.17833333333333334 | 0 | `d4f3d674f1f0483da814ade34a5f56e2` |
| 191.8 | 107 | 107 | 0.17833333333333334 | 0 | `94733cce6bd5438bb659576b1a75516a` |
| 193.6 | 107 | 107 | 0.17833333333333334 | 0 | `3d2fa6fca9d44f509676b4b96429fea8` |
| 195.4 | 107 | 107 | 0.17833333333333334 | 0 | `376358eef9864bd9b780620b38de7a34` |
| 197.2 | 107 | 107 | 0.17833333333333334 | 0 | `1d45305070a84d47832cb1b7732c92f7` |
| 199.2 | 107 | 107 | 0.17833333333333334 | 0 | `667d0d5553104e468c854c48597a3286` |
| 201.0 | 107 | 107 | 0.17833333333333334 | 0 | `7972f3202164405c9e9eeaf884e37704` |
| 202.8 | 107 | 107 | 0.17833333333333334 | 0 | `bdba009d38634a79b4b5a0038e22462e` |
| 204.2 | 107 | 107 | 0.17833333333333334 | 0 | `b2215996a47f48cd95538b2e1a388d36` |
| 205.6 | 107 | 107 | 0.17833333333333334 | 0 | `10119f6c1e194c278982ce8352c99273` |
| 207.4 | 107 | 107 | 0.17833333333333334 | 0 | `9c218689b96e4f8088ee1f0dbc4c312f` |
| 209.0 | 107 | 107 | 0.17833333333333334 | 0 | `a89e6fac25e94f04ab7c85aca827cbe6` |
| 210.6 | 107 | 107 | 0.17833333333333334 | 0 | `512f3e14aeb241c8aa69741c50e8fbfb` |
| 212.0 | 107 | 107 | 0.17833333333333334 | 0 | `b47ad7617fe443b390e299bce868dbf8` |
| 213.4 | 107 | 107 | 0.17833333333333334 | 0 | `27187a8b03574c15b9e59e6f7390e983` |
| 215.0 | 107 | 107 | 0.17833333333333334 | 0 | `ecf7b6b045174ba797ae562b3dd55096` |
| 216.6 | 107 | 107 | 0.17833333333333334 | 0 | `768e84a9f3b54d3c97b2c10cde99b9b4` |
| 218.2 | 107 | 107 | 0.17833333333333334 | 0 | `ded9add6942849499c76c99d53d48009` |
| 219.6 | 107 | 107 | 0.17833333333333334 | 0 | `4e3a1bb3c1044214b22e47b8e72aebce` |
| 221.0 | 107 | 107 | 0.17833333333333334 | 0 | `c1517b72240a40109ca3fd77629d5ad3` |
| 222.6 | 107 | 107 | 0.17833333333333334 | 0 | `fa2aab1a963d45fdb7f2596abff9f3ab` |
| 224.6 | 107 | 107 | 0.17833333333333334 | 0 | `963f667b653d4549b380a988eceda804` |
| 226.0 | 107 | 107 | 0.17833333333333334 | 0 | `16a78e68457a4753aec90de23612f20c` |
| 227.8 | 107 | 107 | 0.17833333333333334 | 0 | `ad82a43562b94aa6842d55e63a381b62` |
| 229.6 | 107 | 107 | 0.17833333333333334 | 0 | `d688240b67c64f20806a0931bf91fd80` |
| 231.6 | 107 | 107 | 0.17833333333333334 | 0 | `d5ca88e3e4e94bc198c9cc0f988c2e14` |
| 233.6 | 107 | 107 | 0.17833333333333334 | 0 | `500471884e424639ad7aa05fa3ab4f2c` |
| 235.0 | 107 | 107 | 0.17833333333333334 | 0 | `5c0dd18933e44e78ba17561299b7cdd0` |
| 236.8 | 107 | 107 | 0.17833333333333334 | 0 | `618cb02e56dc49c6807d31983a6ecfee` |
| 238.6 | 107 | 107 | 0.17833333333333334 | 0 | `0e204b0bb0eb4e18b06dc27c6e44feb0` |
| 240.6 | 107 | 107 | 0.17833333333333334 | 0 | `21292f9d9fd544fb89df1feae9d5774c` |
| 242.2 | 107 | 107 | 0.17833333333333334 | 0 | `f1f4c89b737341d289645f0f42c166b0` |
| 244.0 | 107 | 107 | 0.17833333333333334 | 0 | `f0185b841e744bb1979bd817bdd88caa` |
| 246.0 | 107 | 107 | 0.17833333333333334 | 0 | `c1a2798ba177486c8a24bd32f9e81eaf` |
| 247.6 | 107 | 107 | 0.17833333333333334 | 0 | `73b650139e804feea0c1089e0e3c69f7` |
| 249.2 | 107 | 107 | 0.17833333333333334 | 0 | `79e27901b083441a86a5ff17d49d8c33` |
| 251.0 | 107 | 107 | 0.17833333333333334 | 0 | `dd31d006ad8044ef92e459d88f21d21d` |
| 252.8 | 107 | 107 | 0.17833333333333334 | 0 | `c16a6d7ef23d4c2394e3d81543db81ce` |
| 254.2 | 107 | 107 | 0.17833333333333334 | 0 | `8c5e576bc8fd43f8b51536840adbb5ef` |
| 256.2 | 107 | 107 | 0.17833333333333334 | 0 | `e42f75553a014e93b92fc4b564ccecb3` |
| 258.2 | 107 | 107 | 0.17833333333333334 | 0 | `33f562dfcce247d4b3e52ad6bbbfec8c` |
| 260.0 | 107 | 107 | 0.17833333333333334 | 0 | `9d514a2568dc414d948734a73817bd98` |
| 261.6 | 107 | 107 | 0.17833333333333334 | 0 | `d1ba7de586bd46f8ac5f63a3ecf558fb` |
| 263.6 | 107 | 107 | 0.17833333333333334 | 0 | `988bedeab77e451387a362e498b454ec` |
| 265.6 | 107 | 107 | 0.17833333333333334 | 0 | `aafdc7ee60bf4542b4563f7400a1e031` |
| 267.2 | 107 | 107 | 0.17833333333333334 | 0 | `20ca0778fcfe40a9a0c950c14f223f03` |
| 268.6 | 107 | 107 | 0.17833333333333334 | 0 | `abcec0ca0a6048ecbdc11de662c5a913` |
| 270.2 | 107 | 107 | 0.17833333333333334 | 0 | `9a9bef5fd3cf4fea969662f7693464e7` |
| 271.8 | 107 | 107 | 0.17833333333333334 | 0 | `e20aa5450d2b4a149aff9d81fb41beaa` |
| 273.2 | 107 | 107 | 0.17833333333333334 | 0 | `6cbcfc0841744fa18c3b3c1f37a7a732` |
| 274.8 | 107 | 107 | 0.17833333333333334 | 0 | `f2ec16ebb0c14e31a66ce040c7776a93` |
| 276.2 | 107 | 107 | 0.17833333333333334 | 0 | `abf6309658ab4be38e4c3398cfb0c141` |
| 278.2 | 107 | 107 | 0.17833333333333334 | 0 | `b93447b27e264051a0ca721bb1d10ff2` |
| 280.2 | 107 | 107 | 0.17833333333333334 | 0 | `f26965eac42c4c85b6a77c6876ef627c` |
| 281.2 | 107 | 107 | 0.17833333333333334 | 0 | `4a7c909efcd342d4bc4c2272bc0e77ba` |
| 282.2 | 107 | 107 | 0.17833333333333334 | 0 | `1caba8f9081f4debbcccd1d746bb29e9` |
| 283.2 | 107 | 107 | 0.17833333333333334 | 0 | `3e53b467a9094121a62716baebfc43b8` |
| 284.2 | 107 | 107 | 0.17833333333333334 | 0 | `f57dd1c685de4e588a20ba25e4d73fbc` |
| 285.2 | 107 | 107 | 0.17833333333333334 | 0 | `56032d82ba3e44d5951533124659c531` |
| 287.2 | 107 | 107 | 0.17833333333333334 | 0 | `039f3b80634244549f46eb13e1b33da9` |
| 288.8 | 107 | 107 | 0.17833333333333334 | 0 | `da13cd586fec425691448f9d987539fa` |
| 290.4 | 107 | 107 | 0.17833333333333334 | 0 | `ff771647ca1c44aa89b5d7ca5a331ebe` |
| 292.2 | 107 | 107 | 0.17833333333333334 | 0 | `17e7c2e8430244a1a8a6888e51b06005` |
| 293.8 | 107 | 107 | 0.17833333333333334 | 0 | `e470c1fde3e1449aa2c280927e95ef2d` |
| 294.8 | 107 | 107 | 0.17833333333333334 | 0 | `6340e243ee1a4892a4084a1db90ed160` |
| 295.8 | 107 | 107 | 0.17833333333333334 | 0 | `79ee109cbfe54b52b64ca18c8fe2925a` |
| 296.8 | 107 | 107 | 0.17833333333333334 | 0 | `9be00674506441749cf146b04e580735` |
| 297.8 | 107 | 107 | 0.17833333333333334 | 0 | `4bfc702fa5704394acc1699ac6503fdf` |
| 298.8 | 107 | 107 | 0.17833333333333334 | 0 | `ec9d3c6220d344948c8a30202cec02b0` |
| 300.0 | 107 | 107 | 0.17833333333333334 | 0 | `023099509f7e47a7be5f18866a9933cd` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=54
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1142 | 0.0982817211368045 / 0.13698250000015832 | 0 / 192 | 192 / 0 | 192 / 0 | 33 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 192 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/192 | 0.0% | no attributable action-effect or objective-progress evidence (192) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 113 | 0 / 0 | 617 | 8 | 9.0 | 0 |
| 30.0–60.0 | 121 | 0 / 0 | 5 | 3 | 20.0 | 0 |
| 60.0–90.0 | 126 | 0 / 0 | 3 | 3 | 14.0 | 0 |
| 90.0–120.0 | 117 | 0 / 0 | 1069 | 17 | -36.0 | 0 |
| 120.0–150.0 | 110 | 0 / 0 | 1519 | 9 | 14.0 | 0 |
| 150.0–180.0 | 111 | 0 / 0 | 1606 | 13 | 19.0 | 0 |
| 180.0–210.0 | 114 | 0 / 0 | 2609 | 18 | -38.0 | 0 |
| 210.0–240.0 | 114 | 0 / 0 | 2566 | 15 | -32.0 | 0 |
| 240.0–270.0 | 111 | 0 / 0 | 2755 | 12 | 18.0 | 0 |
| 270.0–300.0 | 105 | 0 / 0 | 3020 | 24 | 13.0 | 0 |
| 300.0–300.4127100429905 | 0 | 0 / 0 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `f62b0f833e3a47d0bfb3e32f77d4231c` |
| 1.4 | 3 | 3 | 0.0038412291933418692 | 3 | `a45680ae30974fc2825de0c02af9f82b` |
| 2.4 | 9 | 9 | 0.011523687580025609 | 6 | `26ddcc7eb91d4e9eb98bc96455b36e36` |
| 3.4 | 15 | 15 | 0.019206145966709345 | 6 | `c81a8c579274404789fb7c343f082866` |
| 4.4 | 22 | 22 | 0.028169014084507043 | 7 | `5736e412b68e46d7a2884c7cdda5acec` |
| 5.6 | 28 | 28 | 0.03585147247119078 | 6 | `2ddac75b2b15499daa542ae8d6cb4549` |
| 6.6 | 34 | 34 | 0.04353393085787452 | 6 | `b7ed6dcf17094565a77409cc9cf43076` |
| 7.6 | 40 | 40 | 0.05121638924455826 | 6 | `d2957b8935804eba81dafa154f0450a8` |
| 8.8 | 46 | 46 | 0.058898847631242 | 6 | `c4f81e5a92c2485ca900e6b5663435a8` |
| 9.8 | 1 | 46 | 0.058898847631242 | -45 | `30d03640e8724cd88398c45878d02ea3` |
| 10.8 | 8 | 46 | 0.058898847631242 | 7 | `4536a6fbb3b4477ca14fc74edb26f21b` |
| 12.2 | 15 | 46 | 0.058898847631242 | 7 | `7e6ce24e87d14bc4bbc246c5fd0661dc` |
| 13.2 | 21 | 46 | 0.058898847631242 | 6 | `60ee446d609a4735b156d8ea4208e8d6` |
| 14.4 | 28 | 46 | 0.058898847631242 | 7 | `f75ecd4a82904bc9b95bb64baed68f0b` |
| 15.4 | 34 | 46 | 0.058898847631242 | 6 | `dd92e5cf9d0648c7943998298855830c` |
| 16.4 | 40 | 46 | 0.058898847631242 | 6 | `9a243e06ebbe46c48b09605449510614` |
| 18.0 | 46 | 46 | 0.058898847631242 | 6 | `5da67d25944d4405b3539257268a3132` |
| 19.2 | 1 | 46 | 0.058898847631242 | -45 | `0b33cf322a4f4d3c9b52f8ee06634180` |
| 20.2 | 7 | 46 | 0.058898847631242 | 6 | `38478601723a4b83b0d30a310a7cb48f` |
| 21.2 | 13 | 46 | 0.058898847631242 | 6 | `5ae95c5c3dce42699f22447fa4f2ff57` |
| 22.2 | 19 | 46 | 0.058898847631242 | 6 | `f8c49f23c5ec4ed6a7cc91cd831eafa3` |
| 23.4 | 26 | 46 | 0.058898847631242 | 7 | `57f6fea435ce4be88c39b5d5ae580469` |
| 24.4 | 32 | 46 | 0.058898847631242 | 6 | `4a906440fa984225b0621b089b561515` |
| 25.4 | 38 | 46 | 0.058898847631242 | 6 | `021c3b1681204af596e65873cc724010` |
| 26.4 | 45 | 46 | 0.058898847631242 | 7 | `15ea99612e1243f8a51b9431856e0968` |
| 27.6 | 46 | 46 | 0.058898847631242 | 1 | `27060433f5b74dd2bdf154b570984cbc` |
| 28.6 | 2 | 46 | 0.058898847631242 | -44 | `4ddc987f22394b928cc932a69d85fb60` |
| 29.8 | 9 | 46 | 0.058898847631242 | 7 | `45b5431000e844998deefe4a065fa4fd` |
| 30.8 | 15 | 46 | 0.058898847631242 | 6 | `f73f815792c9427db7d0454acbf027ef` |
| 31.8 | 21 | 46 | 0.058898847631242 | 6 | `74f8ca3334094b7391c8b2df3cde8f56` |
| 32.8 | 27 | 46 | 0.058898847631242 | 6 | `17ceb38f64184b4280b749a972913545` |
| 34.2 | 35 | 46 | 0.058898847631242 | 8 | `152949a12fdf44a88d902b2b15931562` |
| 35.2 | 41 | 46 | 0.058898847631242 | 6 | `b094839054b14dab8ec4e25a5b974fce` |
| 36.2 | 46 | 46 | 0.058898847631242 | 5 | `0b43b8d72ff04edf85eb8e006deb476e` |
| 37.4 | 1 | 46 | 0.058898847631242 | -45 | `87d664938f7c46898f1d6db2dcc545aa` |
| 38.4 | 7 | 46 | 0.058898847631242 | 6 | `6ee9e24b66d94a9082abaee48f48197b` |
| 39.4 | 13 | 46 | 0.058898847631242 | 6 | `323604f1c6264944b4e7bceb18d85d9b` |
| 40.4 | 19 | 46 | 0.058898847631242 | 6 | `042029b7d2724c58b0b12b249aa9ed5a` |
| 41.6 | 26 | 46 | 0.058898847631242 | 7 | `2d84cc12afe944259869808866738c4e` |
| 42.8 | 33 | 46 | 0.058898847631242 | 7 | `e20da98f51054295b1f5dcabedce6041` |
| 43.8 | 39 | 46 | 0.058898847631242 | 6 | `c4bb970651884ace8077f078429e97aa` |
| 44.8 | 46 | 46 | 0.058898847631242 | 7 | `07e65bd84732401dafd01a2313031b80` |
| 46.0 | 46 | 46 | 0.058898847631242 | 0 | `d677cf4b2c4e4a8b9c6ac54527e2a417` |
| 47.0 | 4 | 46 | 0.058898847631242 | -42 | `d938df343a764969ac3582b060fedf9c` |
| 48.0 | 10 | 46 | 0.058898847631242 | 6 | `b3c8dc2f818943a4bb1c5dcfe941faa9` |
| 49.0 | 16 | 46 | 0.058898847631242 | 6 | `187369598ba24826b51f38d0b32c830b` |
| 50.2 | 23 | 46 | 0.058898847631242 | 7 | `4aa27496a83243c7b7ca87081ebf2197` |
| 51.2 | 29 | 46 | 0.058898847631242 | 6 | `8a29390d7e9848239a346345c31d9ed1` |
| 52.2 | 35 | 46 | 0.058898847631242 | 6 | `80394c2bff534e97817726b63350806a` |
| 53.4 | 43 | 46 | 0.058898847631242 | 8 | `60a4539be6694cc5b6f3ddf402e8ccc7` |
| 54.4 | 46 | 46 | 0.058898847631242 | 3 | `a415d3a1d1cb452bb542fb73d14d1c8e` |
| 55.4 | 3 | 46 | 0.058898847631242 | -43 | `103bef97f88f40a0865c22fd9ab123f7` |
| 56.4 | 9 | 46 | 0.058898847631242 | 6 | `8ab5c2122bce4092bc4ef1acc407ec5e` |
| 57.4 | 15 | 46 | 0.058898847631242 | 6 | `c244d8fc004049dda37e6a9f14e3b45c` |
| 58.8 | 23 | 46 | 0.058898847631242 | 8 | `aba43a87b2324df8a50f0ea634946708` |
| 59.8 | 29 | 46 | 0.058898847631242 | 6 | `d49092957d6b4c8aa99755f7b155434e` |
| 60.8 | 35 | 46 | 0.058898847631242 | 6 | `4f809c628d7e4058a8bf81b8a7ccc185` |
| 62.0 | 43 | 46 | 0.058898847631242 | 8 | `adec05ef904d498ebcee14854054008b` |
| 63.0 | 46 | 46 | 0.058898847631242 | 3 | `0bfe28a24ca54a69ab8789e21708447a` |
| 64.0 | 46 | 46 | 0.058898847631242 | 0 | `ceffce8a699744008db1640b2f05acb4` |
| 65.0 | 5 | 46 | 0.058898847631242 | -41 | `db479ba0dc334d14a4de34857e294c4a` |
| 66.0 | 13 | 46 | 0.058898847631242 | 8 | `1932fc16c6f74fd4a3d2f6461eae3a17` |
| 67.2 | 19 | 46 | 0.058898847631242 | 6 | `b49f7f03143d46d2b2a3d463ac8dc9c6` |
| 68.2 | 25 | 46 | 0.058898847631242 | 6 | `e9eb4b4145e249fe83d1199dd5a0d2ae` |
| 69.2 | 31 | 46 | 0.058898847631242 | 6 | `ea7e8efbf02949a4839bc9cc4f2afc3b` |
| 70.4 | 38 | 46 | 0.058898847631242 | 7 | `8b6aff9937a7434b94538017542798c6` |
| 71.4 | 44 | 46 | 0.058898847631242 | 6 | `fac4dc9efce646a6bba8442f83ff55a1` |
| 72.4 | 46 | 46 | 0.058898847631242 | 2 | `f0654360fca34b71af8de02d2ec610e1` |
| 73.6 | 2 | 46 | 0.058898847631242 | -44 | `ed5153adcc194002a6f3554eb87c77dd` |
| 74.6 | 8 | 46 | 0.058898847631242 | 6 | `d2821db0ad4e4ee5ad489b0b05b27560` |
| 75.6 | 14 | 46 | 0.058898847631242 | 6 | `6d49c83f74ee4f76b16af6edde86117d` |
| 76.6 | 20 | 46 | 0.058898847631242 | 6 | `baabe6934cb14a9aada7a2ddfca48653` |
| 77.8 | 27 | 46 | 0.058898847631242 | 7 | `772496c5e0f0439782a239b3e9ad3eeb` |
| 78.8 | 33 | 46 | 0.058898847631242 | 6 | `cd05c4dd375f4afbb1b55fc0ad14c570` |
| 79.8 | 39 | 46 | 0.058898847631242 | 6 | `00bcda9b270b46be968c1f65e05b6ae9` |
| 81.0 | 46 | 46 | 0.058898847631242 | 7 | `1ac3d3d21ded4fdf96403d28cc1979cc` |
| 82.0 | 46 | 46 | 0.058898847631242 | 0 | `cdce654ef6894eb2825d315673505c29` |
| 83.0 | 4 | 46 | 0.058898847631242 | -42 | `77b655135ecc4dcb83431f1e7f45ae1c` |
| 84.0 | 10 | 46 | 0.058898847631242 | 6 | `443451d1e80d4fefbc65eee412cf6dfc` |
| 85.0 | 17 | 46 | 0.058898847631242 | 7 | `9f820d344a774819a96c52c7ef825a4e` |
| 86.2 | 23 | 46 | 0.058898847631242 | 6 | `235bd84bdb6941789600ed0d94fd423f` |
| 87.2 | 29 | 46 | 0.058898847631242 | 6 | `db2dcb46bbe84da7be271bab30435f5b` |
| 88.2 | 35 | 46 | 0.058898847631242 | 6 | `7c1e1088a0504129a2fe31d43705e818` |
| 89.4 | 43 | 46 | 0.058898847631242 | 8 | `f16c48da5de841ee88fb76681621d473` |
| 90.4 | 46 | 46 | 0.058898847631242 | 3 | `d82f48eef226437dbee12106c9ba1a5a` |
| 91.4 | 1 | 46 | 0.058898847631242 | -45 | `4ee170857df54e2696e19b5cf9cb6f35` |
| 92.4 | 7 | 46 | 0.058898847631242 | 6 | `85486be0066542dd9a6d161bafcb4045` |
| 93.6 | 14 | 46 | 0.058898847631242 | 7 | `f7fc35d6c9d346cca45c76420ff09e63` |
| 94.6 | 20 | 46 | 0.058898847631242 | 6 | `3734bd9c84524d8196939d5455b77b4a` |
| 95.6 | 26 | 46 | 0.058898847631242 | 6 | `60c49821344542bb969a23d6dd3cb660` |
| 96.8 | 34 | 46 | 0.058898847631242 | 8 | `b3de076765504fa5b0b287c053ea102b` |
| 98.0 | 40 | 46 | 0.058898847631242 | 6 | `11c5a0d85c464a8895eac1b07861e2a8` |
| 99.0 | 46 | 46 | 0.058898847631242 | 6 | `450d382b85424de1847d93c02b2b1005` |
| 100.2 | 46 | 46 | 0.058898847631242 | 0 | `778e4d47f7cb44a89ef70bdccee6261e` |
| 101.2 | 4 | 46 | 0.058898847631242 | -42 | `52d47063de914cbfb740d5a0cace4cdf` |
| 102.2 | 10 | 46 | 0.058898847631242 | 6 | `5706fd72f4314f38a323a68e53caf305` |
| 103.2 | 16 | 46 | 0.058898847631242 | 6 | `ae5791547ca4485fa8448bffb502470e` |
| 104.2 | 23 | 46 | 0.058898847631242 | 7 | `4f2de38ac5bf49718076868ebabc242d` |
| 105.4 | 29 | 46 | 0.058898847631242 | 6 | `30046833e906468288dd03531e48726b` |
| 106.4 | 35 | 46 | 0.058898847631242 | 6 | `19af947040dc414689a640c2179a2f3e` |
| 107.4 | 41 | 46 | 0.058898847631242 | 6 | `898ebf5a3adb4ab7b54f343e20454ec5` |
| 109.0 | 46 | 46 | 0.058898847631242 | 5 | `981f89986b7d46f3a52efb97d339757e` |
| 110.0 | 4 | 46 | 0.058898847631242 | -42 | `fc44ca12ea064ffda7c76a605fe4215d` |
| 111.0 | 10 | 46 | 0.058898847631242 | 6 | `f026641078c54d579c3f6b257497bbe5` |
| 112.0 | 16 | 46 | 0.058898847631242 | 6 | `fa15410ec7a8476695fc1ff20a94ed34` |
| 113.6 | 27 | 46 | 0.058898847631242 | 11 | `4c4795ba7c174d2eb66ba14a14082da0` |
| 114.8 | 33 | 46 | 0.058898847631242 | 6 | `4d6cdeba838f47a9b727492e73cbe55b` |
| 115.8 | 39 | 46 | 0.058898847631242 | 6 | `c432071180cc4b71aaf52fe55a1903ab` |
| 117.2 | 46 | 46 | 0.058898847631242 | 7 | `e2924ec94154413ba90965ca230cf9fa` |
| 118.2 | 1 | 46 | 0.058898847631242 | -45 | `017f4cfda87442038c163b7af57f8765` |
| 119.2 | 7 | 46 | 0.058898847631242 | 6 | `3710730a038743a69361b8faa63117dd` |
| 120.2 | 14 | 46 | 0.058898847631242 | 7 | `7021f11a2f6c4e6db1f997b6dd8ca454` |
| 121.4 | 20 | 46 | 0.058898847631242 | 6 | `a729b4f722c94d62866d2961caffe0fe` |
| 122.4 | 26 | 46 | 0.058898847631242 | 6 | `45b1c9c9db3e446692e2f2064d100df9` |
| 123.4 | 32 | 46 | 0.058898847631242 | 6 | `1d92cefe1ba9496094405d112b520ab0` |
| 124.6 | 40 | 46 | 0.058898847631242 | 8 | `b64955a5faf24f86b35dda4b752fe374` |
| 125.8 | 46 | 46 | 0.058898847631242 | 6 | `0c53abcf1ef44e459cd474b2b63583bb` |
| 127.0 | 46 | 46 | 0.058898847631242 | 0 | `da31a7d7401a4b6aac7a13c3d2a7e464` |
| 128.0 | 4 | 46 | 0.058898847631242 | -42 | `19ad50ce58ce434f978ebee8116cba0b` |
| 129.0 | 11 | 46 | 0.058898847631242 | 7 | `745e8f9badbd4f89ab6b7e16bb1e9015` |
| 130.2 | 17 | 46 | 0.058898847631242 | 6 | `ca347584cc5e42f3a0a25dec1d3e5690` |
| 131.2 | 23 | 46 | 0.058898847631242 | 6 | `5ba4726148294be0ac91985ae0e3aa31` |
| 132.2 | 29 | 46 | 0.058898847631242 | 6 | `2c21d77cdecb4b5693de3aa7f3e786c2` |
| 133.4 | 38 | 46 | 0.058898847631242 | 9 | `2dd9e97e2d9b4c1ca718e27350dcae13` |
| 134.8 | 45 | 46 | 0.058898847631242 | 7 | `0bd5359bc6214079a47bc6ee7cb7306a` |
| 136.2 | 46 | 46 | 0.058898847631242 | 1 | `241127a038cf4727a0490c171d3181e8` |
| 137.2 | 4 | 46 | 0.058898847631242 | -42 | `5dfe87d2b120460181167e95bf5c27a1` |
| 138.4 | 11 | 46 | 0.058898847631242 | 7 | `942c0f24ddaa4495b7d092142ae45d6f` |
| 139.4 | 17 | 46 | 0.058898847631242 | 6 | `446c776681fd4e3681ac497724269346` |
| 140.4 | 23 | 46 | 0.058898847631242 | 6 | `c8083d3677d948e882656962eb1b7e0c` |
| 141.6 | 31 | 46 | 0.058898847631242 | 8 | `3707d80373084706b829c37ed4b22f3f` |
| 142.8 | 38 | 46 | 0.058898847631242 | 7 | `c77f727e3c4f47a3898c7368a386edb9` |
| 143.8 | 44 | 46 | 0.058898847631242 | 6 | `11c31dde7f194e73afb7cdd985824c9f` |
| 144.8 | 46 | 46 | 0.058898847631242 | 2 | `45899708d6ba40548e82107523277ff7` |
| 146.0 | 2 | 46 | 0.058898847631242 | -44 | `1a2c8a419f6e4c7893e1e42849b2ee92` |
| 147.2 | 9 | 46 | 0.058898847631242 | 7 | `3f6be7c049da45d9a630205ad2924f7a` |
| 148.2 | 15 | 46 | 0.058898847631242 | 6 | `7c238e8bd75244dba85af638a26016a8` |
| 149.2 | 21 | 46 | 0.058898847631242 | 6 | `ca33652aca884c49959d6d79af6ffcfd` |
| 150.4 | 28 | 46 | 0.058898847631242 | 7 | `648aed957c0b4570ac59737b37ed68ff` |
| 151.8 | 37 | 46 | 0.058898847631242 | 9 | `604273e531a54d6fac74e0097b0c1a3a` |
| 152.8 | 43 | 46 | 0.058898847631242 | 6 | `37730b9582e647c6a3cf10afe662dca8` |
| 153.8 | 46 | 46 | 0.058898847631242 | 3 | `1f5840295b584e528686e30be8f53595` |
| 155.0 | 1 | 46 | 0.058898847631242 | -45 | `e1a6851dcb154e6d978f86b29bb45fea` |
| 156.0 | 7 | 46 | 0.058898847631242 | 6 | `f6cbc1682ceb43129cbbbe7e30fc8976` |
| 157.0 | 13 | 46 | 0.058898847631242 | 6 | `31eca115d3e74d0fa7a759f42a5b9453` |
| 158.0 | 19 | 46 | 0.058898847631242 | 6 | `223e1e96af1b409ba6d2d84ffa706ead` |
| 159.2 | 26 | 46 | 0.058898847631242 | 7 | `63fe99f63f5b4d0da58a7e28f8433304` |
| 160.2 | 33 | 46 | 0.058898847631242 | 7 | `afac9f1894ee47908925c7d6bd6885cf` |
| 161.4 | 39 | 46 | 0.058898847631242 | 6 | `4639246207b548dcbf49df531d176e0e` |
| 162.6 | 46 | 46 | 0.058898847631242 | 7 | `996596b9de114a06b81ce859c4fc8d6f` |
| 163.8 | 46 | 46 | 0.058898847631242 | 0 | `34f11684152f4f09a81c641ec9ba936d` |
| 164.8 | 4 | 46 | 0.058898847631242 | -42 | `036c2a00358e4e0abe2d6b4af1e7be23` |
| 165.8 | 10 | 46 | 0.058898847631242 | 6 | `3fe9a6a976ee4be486a8506abab0f792` |
| 166.8 | 16 | 46 | 0.058898847631242 | 6 | `8e94fbc5b9174a9da6c2ac91b92395ee` |
| 167.8 | 22 | 46 | 0.058898847631242 | 6 | `1fdbc1e6a17941f690e7e4acaa78b700` |
| 169.0 | 29 | 46 | 0.058898847631242 | 7 | `4bb1e5a59be24a6eabdad6cc2d8f21ce` |
| 170.0 | 35 | 46 | 0.058898847631242 | 6 | `4adf47628eae447394160fbf6f198b7d` |
| 171.0 | 43 | 46 | 0.058898847631242 | 8 | `cc44aaec4e6b4c8ca42cd1b3271faf8a` |
| 172.4 | 46 | 46 | 0.058898847631242 | 3 | `272d48417c784100bf2c5b2702000e67` |
| 173.4 | 2 | 46 | 0.058898847631242 | -44 | `51a9f041d7a24386b8d5f62650ab960e` |
| 174.4 | 8 | 46 | 0.058898847631242 | 6 | `cc83fccd5af74e79b4466e7722c788c5` |
| 175.4 | 14 | 46 | 0.058898847631242 | 6 | `4d2459302da14a3a897d72b7ee89d0de` |
| 176.4 | 20 | 46 | 0.058898847631242 | 6 | `037d2b0ce5ca4c778e7c16ccae1b6fc2` |
| 177.8 | 28 | 46 | 0.058898847631242 | 8 | `deda6fa485e54d6d96ac5d42f4b2eed9` |
| 178.8 | 34 | 46 | 0.058898847631242 | 6 | `23438853d399418dacbb9f3314224969` |
| 179.8 | 40 | 46 | 0.058898847631242 | 6 | `d9eb78e795df4efaa9ebaee161ca0e32` |
| 180.8 | 46 | 46 | 0.058898847631242 | 6 | `79ea253aa7ff4c0aa33f36a6d8ef59b5` |
| 182.2 | 46 | 46 | 0.058898847631242 | 0 | `cd1cfa038e874eb397b2cebe3926915c` |
| 183.2 | 5 | 46 | 0.058898847631242 | -41 | `c2e4ff92cc8d47df980bc82e05326b48` |
| 184.2 | 11 | 46 | 0.058898847631242 | 6 | `eadfeaed10ce4d739411e668d8bf1a35` |
| 185.2 | 17 | 46 | 0.058898847631242 | 6 | `eb3b9e7ddb2f4db2953d4fe9392f9b1c` |
| 186.4 | 25 | 46 | 0.058898847631242 | 8 | `1057446d24934454932b4bd0a0b7acec` |
| 187.6 | 32 | 46 | 0.058898847631242 | 7 | `cde94021b9964883a6fc855ea9806f70` |
| 188.8 | 39 | 46 | 0.058898847631242 | 7 | `eb9c5f83343a44a6bbe8fcef2bab083e` |
| 189.8 | 46 | 46 | 0.058898847631242 | 7 | `cd124bc1b43847c1af9025d3caf59192` |
| 191.0 | 46 | 46 | 0.058898847631242 | 0 | `bfcd3cea51e5469cac6e5b1b359ddd56` |
| 192.0 | 5 | 46 | 0.058898847631242 | -41 | `c4d813aa091147789c157a4f53082f01` |
| 193.0 | 11 | 46 | 0.058898847631242 | 6 | `416b722743ac4cbeb42598b3c2995ae0` |
| 194.2 | 19 | 46 | 0.058898847631242 | 8 | `cc55f459c6654b5583decea7a31ddf94` |
| 195.4 | 26 | 46 | 0.058898847631242 | 7 | `c943f55dce4e46309437d1bdebb8c2cb` |
| 196.4 | 32 | 46 | 0.058898847631242 | 6 | `83f248ef948a45f58ecb2ee5965dca3f` |
| 197.4 | 38 | 46 | 0.058898847631242 | 6 | `6e01ddf4cf834221b0e27fc19681337c` |
| 198.4 | 45 | 46 | 0.058898847631242 | 7 | `c0532719b75b43b8a9021c819e404769` |
| 199.8 | 46 | 46 | 0.058898847631242 | 1 | `95d884e45aad4f87854cc5a4ff33ed2c` |
| 200.8 | 3 | 46 | 0.058898847631242 | -43 | `59319216e72a4d09aef694ec207d9775` |
| 201.8 | 9 | 46 | 0.058898847631242 | 6 | `ed20413687c8469b899ea494a0bb8e32` |
| 202.8 | 15 | 46 | 0.058898847631242 | 6 | `35066f25ca654caa92e47d8dc841ddcf` |
| 204.0 | 22 | 46 | 0.058898847631242 | 7 | `6016ff8512cf49bb883330f12471cb4c` |
| 205.0 | 28 | 46 | 0.058898847631242 | 6 | `afb3e7fb747d47198d0dc4099c93b2a4` |
| 206.0 | 35 | 46 | 0.058898847631242 | 7 | `8249be1f2ca3417db9d336eb7ccc850a` |
| 207.2 | 43 | 46 | 0.058898847631242 | 8 | `825d87576dce4d72a2b7ff0649824c02` |
| 209.0 | 46 | 46 | 0.058898847631242 | 3 | `5daf898085da4621b05c4b36a6a00a90` |
| 210.0 | 2 | 46 | 0.058898847631242 | -44 | `516ca8c150c645c08fe707d6c5cef115` |
| 211.0 | 8 | 46 | 0.058898847631242 | 6 | `4f4aa50c347b447f81957303ba6c26d6` |
| 212.4 | 16 | 46 | 0.058898847631242 | 8 | `311164d3790f44948a41e812a8abf6b4` |
| 213.6 | 23 | 46 | 0.058898847631242 | 7 | `977376b1d0304ea39412b3b6e0283de7` |
| 214.6 | 29 | 46 | 0.058898847631242 | 6 | `c14efd810b9d4768a564ebf6687ee858` |
| 215.6 | 35 | 46 | 0.058898847631242 | 6 | `0600e656916a4ebeb76b75693477ce00` |
| 217.0 | 44 | 46 | 0.058898847631242 | 9 | `3323c037a66849f799f1ea9d91085e0d` |
| 218.2 | 46 | 46 | 0.058898847631242 | 2 | `b9bdc96521804291a1c1c90621402574` |
| 219.2 | 1 | 46 | 0.058898847631242 | -45 | `c65955c6d6cd485dbc0c7042b8083040` |
| 220.2 | 7 | 46 | 0.058898847631242 | 6 | `479092f109134bdb8e9ccdb15d399ad3` |
| 221.4 | 14 | 46 | 0.058898847631242 | 7 | `6e8d13c1b59549f3b758d45e9e0fee38` |
| 222.6 | 21 | 46 | 0.058898847631242 | 7 | `1d7091abc97c4e1388c4539063b2be60` |
| 223.8 | 29 | 46 | 0.058898847631242 | 8 | `b60274f2f48349899c0c15a29f5a8350` |
| 225.0 | 35 | 46 | 0.058898847631242 | 6 | `3d89b47ff7544e7fb93d3fbdbaa03452` |
| 226.4 | 44 | 46 | 0.058898847631242 | 9 | `e46410bfb3054d9387fe412aa5d1cda1` |
| 227.4 | 46 | 46 | 0.058898847631242 | 2 | `4a070c7c08064961b5a5c79432aef02e` |
| 228.4 | 3 | 46 | 0.058898847631242 | -43 | `63aaa8acf52246b1951bf90d0c36d333` |
| 229.4 | 10 | 46 | 0.058898847631242 | 7 | `bd40f4dc53dc4eb5afa7175b047b2830` |
| 230.8 | 17 | 46 | 0.058898847631242 | 7 | `85b69d65e9bf4d6e8dbab58150aa8788` |
| 231.8 | 23 | 46 | 0.058898847631242 | 6 | `f2c2797dfde64e7face8565d501a34f0` |
| 233.0 | 31 | 46 | 0.058898847631242 | 8 | `a0f46d47de28446d8b28e7ff6822abb9` |
| 234.0 | 38 | 46 | 0.058898847631242 | 7 | `a1da9ab00a2444af92746688d548bd18` |
| 235.6 | 46 | 46 | 0.058898847631242 | 8 | `478ffdfe80bd478ea4ce9fb5fe65c160` |
| 237.0 | 2 | 46 | 0.058898847631242 | -44 | `d8936c2b1382482a8933abbfabc1059b` |
| 238.0 | 8 | 46 | 0.058898847631242 | 6 | `7111c3bb49f24cd78ef7752f3e21ae84` |
| 239.0 | 14 | 46 | 0.058898847631242 | 6 | `dd59153a97894ba9a028bd81dac4f80e` |
| 240.2 | 21 | 46 | 0.058898847631242 | 7 | `e42af41e3f9144c39bda1ebf84b91170` |
| 241.4 | 28 | 46 | 0.058898847631242 | 7 | `3a2ae6c831e643a98791999f5154ec89` |
| 242.4 | 34 | 46 | 0.058898847631242 | 6 | `c07953523c6741a6a142066e999a076f` |
| 243.6 | 43 | 46 | 0.058898847631242 | 9 | `ab973a9282424f118fad5fc854156399` |
| 245.0 | 46 | 46 | 0.058898847631242 | 3 | `29ccc26bff7741138b1680d943531567` |
| 246.2 | 1 | 46 | 0.058898847631242 | -45 | `56ffcf66d298467eab102352f29062cc` |
| 247.2 | 7 | 46 | 0.058898847631242 | 6 | `fd0a98e364074007bf6cdc1fd41c8375` |
| 248.2 | 14 | 46 | 0.058898847631242 | 7 | `9e3f2f0eee4644d9ade0dda73aaad725` |
| 249.4 | 20 | 46 | 0.058898847631242 | 6 | `2e1462edcb32436b93b2d3590872b285` |
| 250.6 | 27 | 46 | 0.058898847631242 | 7 | `089366991c814666b2297fe12029883c` |
| 252.0 | 35 | 46 | 0.058898847631242 | 8 | `a42ed2a28be5458884ce51215c55d9ac` |
| 253.4 | 45 | 46 | 0.058898847631242 | 10 | `b10de74bc9d84f5ba188e012b272707d` |
| 254.8 | 46 | 46 | 0.058898847631242 | 1 | `2eeb8eeb1ebc4ae485c8613ac396b75f` |
| 255.8 | 3 | 46 | 0.058898847631242 | -43 | `7d6c6fb94d1a49ee9658cd36dafd060d` |
| 256.8 | 10 | 46 | 0.058898847631242 | 7 | `54bfd10fd64c4fcfa8ef27f1c6f9e40f` |
| 258.0 | 17 | 46 | 0.058898847631242 | 7 | `32fe1217514e49959ff718501c019097` |
| 259.4 | 25 | 46 | 0.058898847631242 | 8 | `4f2e2e7c099a473793e109ae3cf97b18` |
| 260.4 | 31 | 46 | 0.058898847631242 | 6 | `a50da36e864f46e6b5f5eedf245d6313` |
| 261.6 | 39 | 46 | 0.058898847631242 | 8 | `923282dfab594624908534dc7a41c313` |
| 263.0 | 46 | 46 | 0.058898847631242 | 7 | `0a77e6973d294811a7b7c1ccf0c40c8b` |
| 264.2 | 46 | 46 | 0.058898847631242 | 0 | `c0e25f7ebb504657bd27006e37523534` |
| 265.2 | 4 | 46 | 0.058898847631242 | -42 | `36e3823798084acf9ca3681430131c79` |
| 266.4 | 11 | 46 | 0.058898847631242 | 7 | `a98bc6e51b73486f9d45ab921f4a2818` |
| 267.4 | 17 | 46 | 0.058898847631242 | 6 | `53b9d36f73db4e458deaf80f976864c0` |
| 268.4 | 25 | 46 | 0.058898847631242 | 8 | `7fc2c73c98574fe6b0d0a04a993d60c9` |
| 269.8 | 32 | 46 | 0.058898847631242 | 7 | `57aaacc1540243b49d201abd08e795f3` |
| 270.8 | 38 | 46 | 0.058898847631242 | 6 | `f31f9ea0196d45b09b0dc1e75e4fde8b` |
| 272.0 | 46 | 46 | 0.058898847631242 | 8 | `c548b6d4f6bf4305bdc93b8bd83b7649` |
| 273.6 | 46 | 46 | 0.058898847631242 | 0 | `a4cb1fe350e844d995989b2badf9a559` |
| 274.8 | 4 | 46 | 0.058898847631242 | -42 | `1cc69a71452640639d319c30a9a7d705` |
| 276.0 | 11 | 46 | 0.058898847631242 | 7 | `ee41df85ec2547e2b0eca2e3d18091f9` |
| 277.6 | 21 | 46 | 0.058898847631242 | 10 | `65313f7202874dc08bbc1e470fb9bdac` |
| 278.6 | 27 | 46 | 0.058898847631242 | 6 | `9081232993234bd3bad24a26d527b860` |
| 279.8 | 34 | 46 | 0.058898847631242 | 7 | `934541edbc8c41d2ab25a6c4610576f2` |
| 281.0 | 41 | 46 | 0.058898847631242 | 7 | `29c1aef3c3374c96be428a9a2cc0bd6c` |
| 282.2 | 46 | 46 | 0.058898847631242 | 5 | `0215ec0ce8b340c7a0bc149832de2eb0` |
| 283.2 | 1 | 46 | 0.058898847631242 | -45 | `4de88ea4b28d4533b83af9014999573d` |
| 284.2 | 7 | 46 | 0.058898847631242 | 6 | `254888be19da4657998d2e36a3610a9d` |
| 285.2 | 14 | 46 | 0.058898847631242 | 7 | `69a11d9b40d649e3b78a9ebe5cbc2e27` |
| 286.6 | 21 | 46 | 0.058898847631242 | 7 | `de3949a8bbae4b08ba97b53a660b014b` |
| 287.6 | 28 | 46 | 0.058898847631242 | 7 | `d2a37c66b8404c45ae572da8f2d088d7` |
| 289.2 | 38 | 46 | 0.058898847631242 | 10 | `73d601cdc9ab45b993ca93ec06abca78` |
| 290.8 | 46 | 46 | 0.058898847631242 | 8 | `d0fd18cfc1904632a6ec3474ba386566` |
| 292.0 | 46 | 46 | 0.058898847631242 | 0 | `8288aac55f8540b5800bec998b48745c` |
| 293.0 | 4 | 46 | 0.058898847631242 | -42 | `6acbb00702564687bb8eb894946c7426` |
| 294.0 | 10 | 46 | 0.058898847631242 | 6 | `5be79a08825b4873bb8317dcd69e6104` |
| 295.0 | 17 | 46 | 0.058898847631242 | 7 | `9c1c7edb14194848be559a4111b33472` |
| 296.2 | 25 | 46 | 0.058898847631242 | 8 | `5330bb8444b746cfa9fc4c34c29a845e` |
| 297.4 | 31 | 46 | 0.058898847631242 | 6 | `dc3862d56de04b2684d6c7cc513f97ed` |
| 298.4 | 37 | 46 | 0.058898847631242 | 6 | `9822ad3c34474a5a863f9c36b6dd322e` |
| 299.6 | 44 | 46 | 0.058898847631242 | 7 | `d51d2cb95cda4b5d8114400bb9c0367a` |
| 300.0 | 45 | 46 | 0.058898847631242 | 1 | `e920427f686245849bd6affb38ede0cc` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=192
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
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 292 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 368 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 288 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=446.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=292.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=368.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=288.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: d242e11a8f354ac49cc030b98b7aea9e
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12093888c4e1401385c9f47030181647
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: de59229272ce4a3b9f7f11e2fec8be48
- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68289db03172492ebaeef85e7a3a6719
- **1.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:24; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7997904114a54e9f93990c036a42a24e
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 573}, {"buttons": [], "duration_ms":; visual=unclear; refs: da5e28d4d07f4b33b4df2a6d75059df0
- **2.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:40; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 563}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96346b4bc4fb4f56b0c3d7263d95dccd
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd452c197ea34e35b1c30ab0b6639468
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53b37f4c72ab42f7a4a1e04654eea27b
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0c4dc9ad97f49e9b00b2a95670dac7f
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 808, "y": 545}, {"buttons": ["left"], "d; visual=unclear; refs: 1cc310e81af246ccb9c2cb2fa226678b
- **4.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [808, 545], "release_at_end": false, "star; refs: c43ee83bdc274dfb9a6875128f3fc14a
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 545}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 8.0s; refs: d7d8cdbed1264f8ba79c33f5fccd1480, 694045b9f7d34c0ebbaea6233e96a8ef, 99058e04cfa64f0e8a2a76e11abea97c, +6 trace refs
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 546}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62b8ae54740d421b8603efb1d041698a
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1628540598fe4e82a49764c4424e9fed
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 592}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49041809b82a44e78caf06451dcd82c6
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 599}, {"buttons": [], "duration_ms":; visual=unclear; refs: bedf281b1e33486a8e4fa06ab464ea1f
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 611, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 126c80fe7f2c4586b0d55090686f1f0c
- **11.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aa02aff5bea455d9b3bf4a9dc5a9c41
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 628, "y": 678}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66a5a1d8df844d11b2ce970457ede187
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 590, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 65c338a7c420490780c43863d4cfd8c4
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 582, "y": 685}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8d2e36b9458a400ba022b333d1a7aa37
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 570, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: b49d2968dcb744a2a1aa4a1db41013eb
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 558, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a84b31fdda74343bde234476d023090
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 558, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c8cfb23b347430890151b9119ca976b
- **13.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 544, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: cc78bc9fa4e94f308d923924184440ae
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 544, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73556d74a7814be1ba12053a1350f419
- **14.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f65932a65ac4064a18927a20aeec3bb
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 154cbf5795a8471b987a37c9dfb824dc
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd917585f3d84dd8b49348e77f3e5c0a
- **15.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [537, 682], "release_at_end": false, "star; refs: 2f4fa749da4a4417a7dbe998eccbea3b
- **15.80s | G2** Lifecycle uncertain->active; obs=gga-1:asteroid_capitalist:316; state="active"; refs: 11e5a8d3d6fa4a64928e9f429f2636a1
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:316; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 537, "y": 682}, {"buttons": ["left"], "d; visual=unclear; refs: 776140a378d44416879a621ec9b775a1
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a7e71e22d454df1931e7c48dceb371b
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 505, "y": 756}, {"buttons": [], "duration_ms":; visual=unclear; refs: c62ce8472c88469d88d3c5ac787d8cce
- **17.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 465, "y": 760}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0962d8599d44b55be5276ea34a94cbf
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 698}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ed30a49a6254a7784b9657ea9a568d6
- **18.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 571, "y": 723}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50e975119cdf414e9722a1f49f31159d
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 550, "y": 781}, {"buttons": [], "duration_ms":; visual=unclear; refs: c33c015b991545e59427d4c8f93e7ca1
- **19.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 461, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9294bf0224949bb86a3c6f2950ec85c
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 467, "y": 714}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11e5579671fc444faa6288e834a6fec5
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 467, "y": 714}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 21.0s; refs: 8dac822e857044b4a02d0d749830b729, a0efaff2769a4a6ca1d956a157c67b79, 9c845583ec984cb497062159068f983b
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 455, "y": 754}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e72900ae6eb4446a6d0739a705c3010
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 413, "y": 789}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bcf2c17bb1140b0a0e0fb79dee44cd3
- **22.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 380, "y": 785}, {"buttons": [], "duration_ms":; visual=unclear; refs: d1e272e7d95042aeb77f33ed9b54eaed
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 201, "y": 789}, {"buttons": [], "duration_ms":; visual=unclear; refs: aadef12b20004d4d8f85c5649f005698
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 193, "y": 807}, {"buttons": [], "duration_ms":; visual=unclear; refs: b187914bc541470496ac16f9edf40a79
- **24.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 189, "y": 789}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42c35014d8834902a22930871b0b232e
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 188, "y": 775}, {"buttons": [], "duration_ms":; visual=unclear; refs: 682cc6fccda5437381409f16957e1354
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 188, "y": 768}, {"buttons": [], "duration_ms":; visual=unclear; refs: eeeb680be07e480ea696f5b67c730dd3
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 188, "y": 765}, {"buttons": [], "duration_ms":; visual=unclear; refs: 896fcf0195694031a9621f81e15c3390
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 188, "y": 765}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0e90ff08e5e446597e39c19a321717b
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 188, "y": 765}, {"buttons": ["left"], "d; visual=unclear; refs: 49e04dd0fa474c5dacc644157f1b0e56
- **26.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [188, 765], "release_at_end": false, "star; refs: de738222674b43ad90e4a4003e5726b6
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 191, "y": 775}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b210bd23868478e8a8bcc4e24901595
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 235, "y": 803}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6fdfc2781a5415481507b4cfbcbfaf8
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 277, "y": 786}, {"buttons": [], "duration_ms":; visual=unclear; refs: fde9d62bde004936b8ddb7dbe6042e6d
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 276, "y": 785}, {"buttons": [], "duration_ms":; visual=unclear; refs: b53b3569abe14bf2be8246317550b57e
- **28.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [272, 781], "release_at_end": false, "star; refs: 608723a7e4de4113995afe5526f18eb4
- **28.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:568; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 276, "y": 785}, {"buttons": [], "duratio; visual=unclear; refs: 8aa63218721741018d9d9c7c9874871b
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 272, "y": 788}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7150c88249ad495086534284a93ca3be
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 807}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc871d36e6614f0bb963a52821e97a56
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 302, "y": 806}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ca62aed6a2d4fdeb175d260a872ec99
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 296, "y": 806}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fc6324edccb41378e9bdf806b4bfc95
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 296, "y": 806}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4c2f6454d0549fdaf3a56a8a80c5d91
- **31.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [296, 806], "release_at_end": false, "star; refs: c87bf335e9c0471a893157501a6664c5
- **32.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 34ddd4cd1baf46869a25f0f023291ec7
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 296, "y": 806}, {"buttons": ["left"], "d; visual=unclear; refs: 5b6a9df103264e5ba5c6293a94cc96e5
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2e085f04d10d499cbad992e139b14277
- **32.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 274, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eed4403d2e443ebb49533f23f584db5
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 243, "y": 821}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6692cc8cc91547a6a82760fbc92cd43a
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 255, "y": 814}, {"buttons": [], "duration_ms":; visual=unclear; refs: af838b31fee648cf97ecb3845b7749d1
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 281, "y": 814}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2789aac6eeef433a9e7b777a2eb78413
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 288, "y": 814}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4fbdab18cf1b4766a3d485d8e9af6756
- **34.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 288, "y": 814}, {"buttons": ["left"], "duratio; visual=unclear; refs: 93812c7a0fea478f99583d74416983c7
- **35.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [288, 814], "release_at_end": false, "star; refs: 2432e0174a7148d2b6d72031b706202e
- **35.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 832}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0835da6e6a9c43a9b3fcaff3a390a285
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 267, "y": 861}, {"buttons": [], "duration_ms":; visual=unclear; refs: d67c07fbb2d24d7a82297c0503669a59
- **36.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 239, "y": 860}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6b710a9148e46a497c14ce81bf558d1
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 109, "y": 856}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79f79b22ff3142c49051720e002f732b
- **37.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [109, 856], "release_at_end": false, "star; refs: 5fb07182d5b54c9ba3f1ca51f7d8de66
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:748; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 109, "y": 856}, {"buttons": ["left"], "d; visual=unclear; refs: b5d4faec78c44e6ab3b07f3493985c32
- **38.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 102, "y": 880}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c231896c68d49ae893023cbc328d056
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 90, "y": 884}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6721e59c219d4048a96b291f35e37669
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 30, "y": 865}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5a423cce8be64a459bfdd5aa932de132
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 843}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d8eab2fb9c994cb2ab1ddb23af5033f6
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 817}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 91591ffbac874dbba5740254f5a6f2f3
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 24, "y": 823}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 12e09440eb2b477a9bf66cd9998fe43a
- **40.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 45, "y": 841}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 106cbfbb6bdc46db989c880e754acc5e
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 46, "y": 841}, {"buttons": [], "duration_ms": ; visual=unclear; refs: af9c21798a9c43ec840af865126dd949
- **41.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [50, 841], "release_at_end": false, "start; refs: bb4f01828f2440228150da5e276697e0
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:824; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 47, "y": 842}, {"buttons": [], "duration; visual=unclear; refs: 2989daf448704066a5df661a41a47f96
- **41.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 83, "y": 864}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 866843e6c0d942f6ac43af61a78024a8
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 145, "y": 876}, {"buttons": [], "duration_ms":; visual=unclear; refs: 513dee76030441f8983779545722baf7
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 184, "y": 852}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfcf913da1a94a5cbeedda3f61ac0003
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 495, "y": 750}, {"buttons": [], "duration_ms":; visual=unclear; refs: 48f9e0434e3c4e34947814745974bec4
- **44.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 433, "y": 733}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0290ee07812843d8a02abd840dae0634
- **44.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 433, "y": 733}, {"buttons": ["left"], "duratio; visual=unclear; refs: ab982aafd48a42b3883cb12f175457f8
- **45.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [433, 733], "release_at_end": false, "star; refs: 5a1e0f3096944c12bf2fe6d0352390a3
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 433, "y": 733}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 46.2s; refs: 368f59a8633c48d8a75734c61f18c5db, df222f425f7d40429b36e27285501d5a, 890f432fb4704f09b85437ff38c6a057, +1 trace refs
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 361, "y": 683}, {"buttons": [], "duration_ms":; visual=unclear; refs: f47cf0f499154f8f89d616c44274ef7c
- **47.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 340, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26dd4780e2c949cba03a3db0c8d22987
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea6e59e38eb24bb5bf2b8e5068cc11d4
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 483, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63068246e0fd4d0d9d7209b1ab43c5ab
- **48.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:976; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 483, "y": 745}, {"buttons": ["left"], "d; visual=unclear; refs: 57551cf7f7544b05a3d926b9930a706b
- **49.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [483, 745], "release_at_end": false, "star; refs: 7c52f390f0214f03b920bc1494690ed5
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 753}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5cac4c5213b4bcfbd437de19fdae6f4
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 634, "y": 788}, {"buttons": [], "duration_ms":; visual=unclear; refs: e795cba8839f4d62995419aab2621200
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1303, "y": 947}, {"buttons": [], "duration_ms"; visual=unclear; refs: 939ee7dc9aa7451eb014d20828af2b72
- **51.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1311, "y": 946}, {"buttons": [], "duration_ms"; visual=unclear; refs: faaefd4a9c51475ba7c4f5f71d64e96a
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1315, "y": 950}, {"buttons": [], "duration_ms"; visual=unclear; refs: c58c3856c0324294aab8c969bdce41d9
- **52.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1315, "y": 951}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36228b5ecb1f4ab8a42957b4a1d456ee
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1315, "y": 951}, {"buttons": [], "duration_ms"; visual=unclear; refs: 17392926b7f646f69957e83005c97a4b
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1334, "y": 951}, {"buttons": [], "duration_ms"; visual=unclear; refs: ea0b55cc01984a2b906c3d5ca496e8c9
- **53.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1334, "y": 951}, {"buttons": [], "duration_ms"; visual=unclear; repeated 6 times through 55.2s; refs: 4aca7cfc70194459bcfdde79e5881255, 543acc1f8e184106911aa2b3d5ab5438, 027ecd103b594663bc137f482fa1927e, +3 trace refs
- **55.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1340, "y": 952}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2c1927fb1f514087afd4dbc29ea1442d
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1340, "y": 952}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0de8439958c1473e8326cf8876ed9d4b
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1351, "y": 909}, {"buttons": [], "duration_ms"; visual=unclear; refs: f47da9afa08c4ea4b875e00f93b8bc3e
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1386, "y": 931}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7961e5a834794f4da1da51458fa4992e
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1412, "y": 953}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9f69fedd4cc24f98b0b94239928e97d7
- **58.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1419, "y": 963}, {"buttons": [], "duration_ms"; visual=unclear; refs: 77fbe04f6e0547d9aa7ec1ed16e01ada
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1180; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1413, "y": 964}, {"buttons": ["left"], "; visual=unclear; refs: acb1385764db40ec9279abc9315fe7ca
- **59.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1391, 968], "release_at_end": false, "sta; refs: 4deefeb61c2042ecb14f2122b959e66d
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 956}, {"buttons": [], "duration_ms"; visual=unclear; refs: f0c52be3b1c94793a886d0ffa8f8924e
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 956}, {"buttons": [], "duration_ms"; visual=unclear; refs: 32f778377ce84990ab0d9067f9ad668b
- **60.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1404, "y": 956}, {"buttons": [], "duration_ms"; visual=unclear; refs: f2a548d653194a0eb2106998f5c8f48e
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1411, "y": 956}, {"buttons": [], "duration_ms"; visual=unclear; refs: baa9ed847db54c9dba0be200c3424a73
- **60.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1411, "y": 956}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 62.4s; refs: 4b4fe1bc83dc45c2abc11fa592e317c5, 5ed3466466764482a77627e00ae1c490, a49db38290244378a9cb96a001d7da6f, +2 trace refs
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1392, "y": 928}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36fadace47e94201965b52cfaa1f7907
- **64.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1431, "y": 934}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7f67a1bb3458440f9239a1008b5ebc49
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1460, "y": 942}, {"buttons": [], "duration_ms"; visual=unclear; refs: f97a33f226d540b883ee2a12f74f44f6
- **64.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1477, "y": 942}, {"buttons": [], "duration_ms"; visual=unclear; refs: f525bf6511a14ca9aa1b1cedc4835a20
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1498, "y": 942}, {"buttons": [], "duration_ms"; visual=unclear; refs: fe1bda4fa1034b1684b59690e26df8e5
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1531, "y": 941}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0e164092f98b4f0ba9cfa1aa241f6a9b
- **66.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1510, "y": 940}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8aeee25c0c6742988193c851511b294e
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1509, "y": 943}, {"buttons": [], "duration_ms"; visual=unclear; refs: 011e9ade9bcd4cdb972f53d9ec1b7c4c
- **67.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1505, 954], "release_at_end": false, "sta; refs: 9869f419075847ba90d0a0378bfde05f
- **67.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8db6729fc3b04a2ea1bb93a6cec5ac56
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1356; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 1523, "y": 960}, {"buttons": ["right"],; visual=unclear; refs: 1b2ed964ff084dea8886b84897522045
- **68.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 777e4a927cf54c79a45f78af9e2191ca
- **68.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1544, "y": 963}, {"buttons": [], "duration_ms"; visual=unclear; refs: ff428a70b1c7443ebb9714c9d4bba762
- **68.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1550, "y": 962}, {"buttons": [], "duration_ms"; visual=unclear; refs: d21e23e1b55746a099962295c5b8d239
- **69.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1549, "y": 962}, {"buttons": [], "duration_ms"; visual=unclear; refs: c1b8173a19cc483699656732863fc1f0
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1549, "y": 963}, {"buttons": [], "duration_ms"; visual=unclear; refs: 45b9f7c12a8b4d429d225c2b2c7f7155
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 1549, "y": 967}, {"buttons": [], "duration_; visual=unclear; refs: 2be87b86629042879940171749cc4586
- **71.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [1549, 967], "release_at_end": false, "start_; refs: 29e0b719adb24091a2f73be0df92edd5
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1549, "y": 967}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 72.0s; refs: e7ea761a6d534ca5913613c9dfd02e55, a5ad60d38f6a44d585db15441ae1bd83
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1535, "y": 964}, {"buttons": [], "duration_ms"; visual=unclear; refs: a1139b4af4ec486e8ad54ac459e7791f
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1476; action={"params": {"dy": 4, "x": 1475, "y": 953}, "tool": "scroll"}; visual=unclear; refs: b649af32eb004af8b585c4e906e4888f
- **74.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1475, 953], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: c06307a269a14865bf72389189db297d
- **74.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 319bee0259bb405289e772bc96ceea37
- **74.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1480; action={"params": {"dy": -2, "x": 1470, "y": 948}, "tool": "scroll"}; visual=unclear; refs: 84b3826cba094a5b8d90ab0e58fa72f0
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1488; action={"params": {"dy": -6, "x": 1428, "y": 920}, "tool": "scroll"}; visual=unclear; refs: b1230c5d567a4bd79f4b94bc0a27a4d8
- **74.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1428, "y": 920}, {"buttons": [], "duration_ms"; visual=unclear; refs: 17a5b24f8559485bbea1e9c1ea5b9331
- **75.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1c7145fb04f9451e84aaf2daff0559fd
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1504; action={"params": {"dy": 8, "x": 1423, "y": 925}, "tool": "scroll"}; visual=unclear; refs: 06808ea3cfb44309abcded4008831eb5
- **75.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9628a5d7d8b148cebd68d293dc8f9f5e
- **75.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 924}, {"buttons": [], "duration_ms"; visual=unclear; refs: 53e838884a094702966cf679283d0f38
- **76.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 52ec85c6b78e4351aaa46c19caced9d6
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1520; action={"params": {"dy": 3, "x": 1423, "y": 924}, "tool": "scroll"}; visual=unclear; refs: 2342a99338de43fc8c7f191c5bb6d861
- **76.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 18c9e7f335444efdbc857105dfdba23b
- **76.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1528; action={"params": {"dy": 6, "x": 1423, "y": 929}, "tool": "scroll"}; visual=unclear; refs: 3e0d2e947b804cf2b1ea039ae188a346
- **76.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 926}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5ef313a8ddba46e893542072d935aad7
- **77.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 50468977057f49759f21f646ef6e2d20
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 926}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6cc9d5e31510425aa5bb2e86c5f1fb5e
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 1423, "y": 926}, {"buttons": [], "durat; visual=unclear; refs: fa79898567af4424828f1a8a27d2b070
- **79.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1423, 926], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 16e047622051415ebcd9d341aee7fb2a
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 1423, "y": 926}, {"buttons": [], "durat; visual=unclear; refs: 5c97ffefd04d40c79688fd72271905fb
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 926}, {"buttons": [], "duration_ms"; visual=unclear; repeated 7 times through 81.8s; refs: 56f6effbf2594acfbe7b2a14cb477bef, 4d1e280c1f014bb8b65ada6a5859894e, 51c452f4af8d4f1090c8788d42d9c7a1, +4 trace refs
- **82.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 926}, {"buttons": [], "duration_ms"; visual=unclear; refs: cfda0a54dc174c46abf410efc0268964
- **82.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1423, 926], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 1cc49ffc5e6d496ba0073cd05f3bfc21
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 1423, "y": 926}, {"buttons": [], "durat; visual=unclear; refs: f1a9537429d54a9699690aeda68b9ba9
- **83.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1423, "y": 933}, {"buttons": [], "duration_ms"; visual=unclear; refs: db53b26deac24aa18a06be9a4d74f06f
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1426, "y": 987}, {"buttons": [], "duration_ms"; visual=unclear; refs: 47a6c09977af4214ac4fa9fcdc77849b
- **84.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1418, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: ca457a32c83a404da2b4b39c3434e4c6
- **84.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1403, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: b74d115f4b2c4b838734793d6a6baa2b
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1385, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: 25b4cac5c0c94ca4803aa73ef10ffa58
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1375, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: d15510228cba46c9a63dd9c656c84b2e
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1371, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: f2d26d3b68a54fa99002df99c23f165c
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: ec155be20e204653a3f5480fc0d8058f
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 87.6s; refs: 0b6c4565ede74f5195c4719a19db42a7, 512e48b5599946dc9f6706361412f96a, c78a5bbd04874a788aace6bb810c4fef
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; refs: b994ed0a4106404b882a714fc0484341
- **88.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1367, 998], "release_at_end": false, "sta; refs: 3dc41c4398294b04af6d3446b0d43162
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1367, "y": 998}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 88.8s; refs: 3d95748763e54284940d994346191dc0, 3d6308b0b7a74f5784e4d46a22f54536
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1371, "y": 997}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7af80758014c41ffa6761f2f7bf0fc9a
- **90.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1387, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7941600fe9a5479ea80423395021bf50
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1377, "y": 999}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6c602ff866554b49a40b5dda49ad40ef
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1370, "y": 996}, {"buttons": [], "duration_ms"; visual=unclear; refs: eb446e6c1bed4050b8678f19c915b416
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1349, "y": 993}, {"buttons": [], "duration_ms"; visual=unclear; refs: c2e2986824b34fe8b6c6ebe2b4fa2968
- **91.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1373, "y": 989}, {"buttons": [], "duration_ms"; visual=unclear; refs: d452bbc514a54fd984fc17b3f8f73658
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1380, "y": 990}, {"buttons": [], "duration_ms"; visual=unclear; refs: e0d2984509f74bbf85cb8ee3b41ab140
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1380, "y": 990}, {"buttons": [], "duration_ms"; visual=unclear; refs: f0e9cbe673fd4eae86622dbcb09f6f88
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1380, "y": 990}, {"buttons": ["left"], "durati; visual=unclear; refs: 2073de11dc30428c8cec7a072e3f5b73
- **93.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1380, 990], "release_at_end": false, "sta; refs: 7cd9b67f48ce41bc8e94ef2238bc70ff
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1872; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1380, "y": 990}, {"buttons": [], "durati; visual=unclear; refs: 1998770265a44c56972fe06f56883f1a
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1395, "y": 986}, {"buttons": [], "duration_ms"; visual=unclear; refs: adc8afb16c5c4f72ab2c126d02e0add4
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1448, "y": 937}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9970aa24da4c4b0cb503ef2585e059b8
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1213, "y": 963}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4ac4cdf767bc4aba9895f354109e77fd
- **95.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1338, "y": 974}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9ff32ad1c3304e8f8aa59d4f42e57f1a
- **95.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1339, "y": 967}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9d8d7033e4e746c68115bced6826609e
- **97.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1343, "y": 937}, {"buttons": [], "duration_ms"; visual=unclear; refs: 27b6d64a517f4553b83de161ed58bbf2
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1355, "y": 930}, {"buttons": [], "duration_ms"; visual=unclear; refs: 799411d14b48418ab9d0f82de2e8a1f9
- **98.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1348, "y": 924}, {"buttons": [], "duration_ms"; visual=unclear; refs: a7822dfa679b49c680916c1e05217ec7
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1326, "y": 921}, {"buttons": [], "duration_ms"; visual=unclear; refs: c8fe633158234b8c8321e2b525280168
- **98.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1217, 910], "release_at_end": false, "sta; refs: 6240031ab2e04e9c8b708cc2042b238f
- **98.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1976; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1326, "y": 921}, {"buttons": ["left"], "; visual=unclear; refs: aee55f273f744e3f995095f1ffd2c5dd
- **99.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1322, "y": 953}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8288ca18c5064a45a2fe1da52184f935
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1301, "y": 897}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5ff9cb72f4cf4d819a9db63becfb0d61
- **100.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1316, "y": 966}, {"buttons": [], "duration_ms"; visual=unclear; refs: c0889f66499541449bc8dd404f3765c8
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1351, "y": 993}, {"buttons": ["left"], "durati; visual=unclear; refs: 5144324f9146413389610142a18285a4
- **102.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1159, 971], "release_at_end": false, "sta; refs: a781993cc9734c9cb7cb1dee227e9655
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2048; action={"params": {"dy": -2, "x": 564, "y": 895}, "tool": "scroll"}; visual=unclear; refs: 055fc381761e4bc8b32798a5d853efad
- **102.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f8af7ee00ee4845a3a51e7b9e05ab0e
- **102.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2052; action={"params": {"dy": -4, "x": 653, "y": 858}, "tool": "scroll"}; visual=unclear; refs: c040bc1da4594beb9212a2b19b90b5c0
- **103.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 718, "y": 832}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a343089c9584610ad4257226713938a
- **103.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c71c9366514b41978e7465c8578add6d
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 640, "y": 794}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd93775f520a46748e37d32868eceb90
- **103.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 666, "y": 793}, {"buttons": [], "duration_ms":; visual=unclear; refs: bad472f5c5f44945b9d239d483e730e8
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 738, "y": 825}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28f4deb5081441e8aaf811dbbce8ff46
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 810}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d383cb6350042a4856c9d4ff1629a23
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 687, "y": 810}, {"buttons": ["left"], "duratio; visual=unclear; refs: 1826cff86bc448abab319456dde5e836
- **105.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [687, 810], "release_at_end": false, "star; refs: 0a19cbca9aac4d4680cdfe8ca0fbf5eb
- **106.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07f834a4e0da4e7a8f4754afecd4152e
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 726, "y": 837}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1f7415faa66434ba85e55c1cb8948c5
- **107.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 840}, {"buttons": ["left"], "duratio; visual=unclear; refs: 34d4f93e70ba47679d009a4e812fe2b0
- **107.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [768, 851], "release_at_end": false, "star; refs: 4e3b8c6c8eb0492c81aa4d22cd959a7e
- **107.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 862}, {"buttons": [], "duration_ms":; visual=unclear; refs: 802931dd7fd7428db000b1bb4a74a6cc
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 729, "y": 861}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e9e43dc39c448d59b862b0806391b1f
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 853}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c793735df3d45a3bfac79482a1bf9a0
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 536, "y": 852}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e5f99103db0440c966a20a471a2cb9f
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 446, "y": 831}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2fe3ad88c67140e1991d94b64cb0d29f
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 422, "y": 824}, {"buttons": [], "duration_ms":; visual=unclear; refs: 974ff7569add4d91816c13cf66a739d5
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 415, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34b667d3a39d4d109bd4886d5300e13c
- **111.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 415, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf842d7f10724bafbf39e3c378f0e002
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 408, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; refs: af82cd0a7f614606a2bc02982e255986
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 380, "y": 814}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cae64de197d49d7a499b40593f7db29
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 373, "y": 810}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c67933b83c045c8a19c6f1e588627b1
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 370, "y": 810}, {"buttons": [], "duration_ms":; visual=unclear; refs: ba1ba88297a44e10aa8f05fdc33aa45c
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76cc2bc9e85b4e3887d2b8ae273491e4
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3273fbbe3bc14f1fb4649d6fa2dc9f33
- **114.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [367, 811], "release_at_end": false, "star; refs: 1142a9e412f84a658d23d2bc2d1006bc
- **114.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7037c781435243d480a6a2eb71004c08
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 367, "y": 811}, {"buttons": ["left"], "d; visual=unclear; refs: 147c45cf4ad74b6c85e72214026331db
- **114.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c2aa5df27db44a8a9e9ebb65e2021dd2
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 011d609cd0914213927727bb2cccfb9c
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2324; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 364, "y": 811}, {"buttons": [], "duratio; visual=unclear; refs: e6c9564a83d444c9affe0e3dadf21020
- **116.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [353, 811], "release_at_end": false, "star; refs: cc5e41e60aa34458b10bb4226ed95d81
- **116.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 367, "y": 811}, {"buttons": ["left"], "duratio; visual=unclear; refs: 3beab5a74ee8462fa72489ad14ab031e
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 366, "y": 817}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68cd333e810743e6bb65e3d7629e6631
- **117.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e48637d0ce0c4050a967114601fa04f7
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2356; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 317, "y": 807}, {"buttons": [], "duratio; visual=unclear; refs: c8afe7a8c4de44b38730849ec5457364
- **118.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d91975dd95594139b1d637cbafbf9c1e
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2360; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 335, "y": 821}, {"buttons": ["left"], "d; visual=unclear; refs: 9fc4d35a994d4e849b681e7e0b01a765
- **118.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 335, "y": 825}, {"buttons": [], "duration_ms":; visual=unclear; refs: 91d0d5c69af14154be16d64b75745e95
- **118.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 328, "y": 821}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3992b44edef84d3aa13f0f250d5d1ca5
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 266, "y": 759}, {"buttons": [], "duration_ms":; visual=unclear; refs: 715ee813be5d4d0cb6965918dc1bf68f
- **119.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 380, "y": 788}, {"buttons": [], "duration_ms":; visual=unclear; refs: a1d2063c3d9842d786faa533358befb9
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 756}, {"buttons": [], "duration_ms":; visual=unclear; refs: dfaef91e348f413dbebde89313099526
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 359, "y": 777}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1767cccee904999aa9096b27c8035ac
- **121.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 358, "y": 783}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0db58a87c6034db18e51409fe6f806c1
- **121.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2432; action={"params": {"dy": -8, "x": 386, "y": 769}, "tool": "scroll"}; visual=unclear; refs: ad310109008b4aa1bad730e019c69ea8
- **122.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [386, 769], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: ec5ebb8753b747d8b9ed36547aa645f6
- **122.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7e3bf8d35ff54201b81ecceabbe32c40
- **122.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 376, "y": 776}, {"buttons": [], "duration_ms":; visual=unclear; refs: ffcbd256c3d64d76a969e47e61c126bb
- **122.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 967692a5904446e09cba61dd8a33ade3
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 330, "y": 811}, {"buttons": [], "durati; visual=unclear; refs: 1b1e69a199094f879ecf0bfced6e0bde
- **124.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [330, 811], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c2728a3101e641d4b1773af906b19e04
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 330, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 126.4s; refs: 907f3190d87941fd86644e898c64b3b3, d6105643fa784bf5a128c2e03124d49f, 12337b14e84d4672abaf8e5a432d1f4f, +4 trace refs
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 330, "y": 811}, {"buttons": ["left"], "duratio; visual=unclear; refs: 530c3e9135d141b3838e89e8d399e0fb
- **128.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [330, 811], "release_at_end": false, "star; refs: 2a56e9524a49441bb3f6c0e4fef5ef9f
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2580; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 295, "y": 800}, {"buttons": ["left"], "d; visual=unclear; refs: b86c8af098344ea8a308a7b4316ac71b
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 237, "y": 783}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fd9355c60b74947b8fc89b62b52fb92
- **130.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 32fc70ff37924ab7b836236184cea8ac
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 265, "y": 794}, {"buttons": ["left"], "d; visual=unclear; refs: c73146e12b1f4287a151641181b598ed
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94a8ede59d7946bb8318b84928657b5a
- **130.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8ffbe5a1f0b4d729be5e14df8f367fb
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2616; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": ["left"], "d; visual=unclear; refs: b37f1f7cb9e84607ba2f6eb73aac0178
- **131.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 131.6s; refs: e790a39dffeb473a91dc887642360800, 102f4d42cf9649f59f22325e487ed667
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2648; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": ["left"], "d; visual=unclear; refs: ac856e3cf179423ca77380ca59c66fbe
- **132.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [319, 805], "release_at_end": false, "star; refs: 6440fe1324c448d9965041ac97c5b2ea
- **133.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5722db5448bb43b9a78de5121b3a6fd0
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3036475790b246ef93bab148619cb86b
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2676; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duratio; visual=unclear; refs: a296b756ed9d48c1bae6ab723cf9e8dd
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 805}, {"buttons": [], "duration_ms":; visual=unclear; refs: a80c6e99f1cb49608be1384bc1e7e246
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 305, "y": 791}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6633987cfbd34d6e98431066e910c7d9
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 262, "y": 710}, {"buttons": ["left"], "d; visual=unclear; refs: 70745bde790249b1aa9494a642617aa6
- **136.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [343, 615], "release_at_end": false, "star; refs: 9cb76c9d723d4aac82edce245be01065
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 243, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: f68e84662531414e8a5e5044d78cb92b
- **137.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2748; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 275, "y": 658}, {"buttons": ["left"], "d; visual=unclear; refs: 6122f0edf7704a2da0a7ea0f88b05f37
- **138.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 286, "y": 644}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20ae40a51c514f0183963d1498c7739b
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2768; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 322, "y": 647}, {"buttons": [], "duratio; visual=unclear; refs: 64f875bc1f8e4baea20318d87f424e07
- **139.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9e63e7a4a5414101b0b8c356b9b27f09
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2784; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 279, "y": 641}, {"buttons": ["left"], "d; visual=unclear; refs: 0461a2b5a39b4e93b753bd5df0e5fe7b
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f8460f85fe04fea891bb345b070e28f
- **139.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 282, "y": 641}, {"buttons": ["left"], "duratio; visual=unclear; refs: d4e8ab42b4e74b7fa90cc0ca4155e907
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 286, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 630bff15a15547c1999fb512b561ca07
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 276, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e81747426eb4be59f180cba70a71706
- **141.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 08b406dded9946b092fb373476c843b2
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 280, "y": 642}, {"buttons": ["left"], "d; visual=unclear; refs: 72219eddc81d47718d91b7800b208546
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1cb33c75d8124d919bc897197f2349a7
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 344, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85d144b197ad4f668de19e3fd55b52b6
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 359, "y": 682}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e95c92c4d374101a468d56f54db498c
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 308, "y": 620}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d0e3c0f524640708af6b8073f86ca7e
- **143.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 236, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7317498798204da0aaf2247f6bc03f37
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 466}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 2d6ed1b6b493468b93d64ac83a4ee86f
- **145.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 465}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 20df8847e4364d2bb1c0a9cf1162c777
- **145.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 465}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6d86c068a2fe4d0d8b6dd9e26a0457d4
- **145.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 465}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 1859b0a4c8f94103b4776c2216d20372
- **146.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 465], "release_at_end": false, "start_; refs: 00c218295cff496993513a4d893c84bc
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2924; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 465}, {"buttons": ["left"], "dur; visual=unclear; refs: 953f22de9dde4faebbcfc7ad5e4190c5
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 465}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: eb35036ac06447cfb5a29d22ad152e03
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 484}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: bc8072905618439aa374adc367d17bfd
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 512}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: a9609c52f13d4520b1a97410100a14c2
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 526}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: e715d792d72d4bde82bf2d25bee916d6
- **148.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 530}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 8a207577a14f474d8d7383f8279e2fb4
- **149.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: c3f5ee4236624ccb83bb9b2496cd82da
- **149.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 3 times through 150.2s; refs: aada53c706284f39aa545a5a0fcc1e12, 3a19980ade1442108d81cc0bf4966cc3, 77da5f4752e7456da749d1d86e3ee86a
- **152.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3044; action={"params": {"dy": -1, "x": 0, "y": 531}, "tool": "scroll"}; visual=unclear; refs: 32b8e240891c4311bb8902dae8c4ffcb
- **152.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [0, 531], "release_at_end": false, "steps": [{"buttons": [], "duration_ms":; refs: f08ef7f761b8451f8b93750d294df87f
- **152.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 956ec6a3dfbb4815a56dfbf02b90640f
- **152.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3052; action={"params": {"dy": 1, "x": 0, "y": 531}, "tool": "scroll"}; visual=unclear; refs: 2b641395598749c291f0e3a874231eb7
- **153.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 2 times through 153.4s; refs: f214d28118e64b0ab9958af40888147c, c2381d9b791941688b4e913ef9ef411a
- **153.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e749c040dcaa471a9865c49bcb7e578f
- **153.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 553c20c23ae94cccb4917c04e3501a39
- **154.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 4 times through 155.4s; refs: e4991b1b6cc54a1e9add79be2db1ea62, 437556a2d7ae4a87938d4675a8a1c87f, 696b2d59f79e487586cf43eecb4ace08, +1 trace refs
- **156.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1, "y": 531}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 094900f386764c5582cf85bf4bedb175
- **156.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1, 531], "release_at_end": false, "start_; refs: 1d82134636ee4f1da1ad3bbe8d11e1ad
- **156.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d8d2f8baea974bb99fd7c86e3719c5d8
- **157.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 521}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 75e3c7d92d8942269f5aa5e5ffd07e67
- **158.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cbc3c1efc9f54f3397b65055baf8425e
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 4, "y": 521}, {"buttons": ["left"], "duration_; visual=unclear; refs: 702be5aa5f0b454e8655485894b03564
- **158.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [21, 521], "release_at_end": false, "start; refs: 6a0757a9422e41e782c54a7e4cd50ae4
- **158.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 7, "y": 521}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6a6a93392ff546b8a0c18d203766c356
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 19, "y": 525}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 81cd87498b9e441e8761a06a623ce892
- **159.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 47, "y": 539}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 73d218314ac346399559b790c0f36104
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 66, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9d2aa9ca3340460d8e3146e6eca01fb6
- **160.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 67, "y": 547}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c977adebf5a748babf3904b4b2e0a7ba
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 68, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3dfaa25a9843492e8edf3d81af6facb5
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 68, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 163.2s; refs: dec0225f62e340d9adf0e04fbe0907de, d378d4362a38419a90550ce91e306b3c, 1ffeb5806a3541c88e30d87243eaab1a, +3 trace refs
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 33, "y": 535}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f7ac62e9cfd84f7e91b8cc10333728bf
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 26, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ddee8d514cbf4f9bbe1e3467ec6c51d5
- **166.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 41, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 60042d1dfe6c482ebb759252d35e8165
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 44, "y": 545}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6038542008b04277a9f0063eab97c6b4
- **166.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3336; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 44, "y": 545}, {"buttons": ["left"], "du; visual=unclear; refs: c13d2d498fe942869c2f22388d16470e
- **167.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [44, 545], "release_at_end": false, "start; refs: b090d765822f4a91b8e829d638802770
- **167.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 43, "y": 545}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3a46775456e2487e9b98aab05f5e301f
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 40, "y": 546}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2369ae46b0024103bf7dfb72729a98ae
- **168.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 444c8252132a4b0c89a179c82e959d1e
- **168.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 12b892a38ca54c57865df6b1dde7eac1
- **170.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 34, "y": 549}, {"buttons": [], "duration_m; visual=unclear; refs: bd4e8995a5634ab2a3e043012f4b7be7
- **170.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [34, 549], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 7829dd54e499414eaa6cafdc6d71200e
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0f3634de64f040908fce51953f53c034
- **170.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: bd07089a549547038fa1e63847e45188
- **171.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["down"], "x": 34, "y": 549}, {"buttons": [], "duration; visual=unclear; refs: fdcdb9df5d2e4a2fbe312fb4eda6484b
- **172.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3931cc50d3824b6d95a416be6fee54f1
- **172.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ebc547aca3d048839fdf8880ecf58960
- **173.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 52c1d42c50234f8c843510a7e5bd7d29
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 34, "y": 549}, {"buttons": [], "duratio; visual=unclear; refs: 036bba839c8748369ae87e048285c725
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37458a334d8848279f83b5b188f93d4a
- **173.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 34, "y": 549}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 25 times through 186.0s; refs: 35b0f5ec51a2415983f77474ab50ca9c, a005743fc5a64e9ab5c6506fb1f1e369, 8916ad1153d942879be22c934ed6a393, +22 trace refs
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 507}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 969888d98da74b6190537550237df9cf
- **187.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [0, 307], "release_at_end": false, "start_fra; refs: 4c9e7baf6d3b42d9a3e59ead5d2c622f
- **187.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 58e197422a2d4abcab0a25228f890c3e
- **187.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 0, "y": 453}, {"buttons": [], "duration_ms"; visual=unclear; refs: 514cc05a05654723ae7e232c5a62e701
- **187.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3176308548449fd82850451aabdf0df
- **188.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cee68737e46a4161ac5f4b20a399c013
- **188.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 42, "y": 336}, {"buttons": [], "duration_ms; visual=unclear; refs: 90611d20c7ad480b9cb22a44ab0b0eb0
- **188.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b49f35890a94134a10394519becd17d
- **188.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6871357e608b4ceea6ba04e4a056fdfe
- **188.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 443, "y": 51}, {"buttons": [], "duration_ms; visual=unclear; refs: 2776b0a867f344e79f51b007eba1624d
- **188.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a9aa0672e444cf4b6977c564d63e737
- **189.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e11ce1f48a5d4724b06f595eb427265d
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 872, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: 888e6fef63d74e0b98cd4b87400bba3b
- **189.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e041a6e060884a01acb2fe2e3518b4ec
- **189.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 641, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 260a0753fdb247c2b2cc699497fccef8
- **190.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3808; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 588, "y": 49}, {"buttons": ["le; visual=unclear; refs: de2354fb6143486fa89ed4c17ed07a17
- **190.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left", "right"], "keys": [], "mouse_endpoint": [329, 284], "release_at_end": fal; refs: 89eeab9ca32c4be0b4e47b6818712e02
- **191.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4c00ad1c60714ee787dad91e077b18e9
- **191.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 595, "y": 77}, {"buttons": [], "duration_ms; visual=unclear; refs: cdec7322e0464924a4d5e534407072c2
- **191.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39b9b7cf3f884fbfb7e510597a7fbeab
- **191.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0d431639f07743ea8e634cb2ddfed553
- **191.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3832; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 609, "y": 99}, {"buttons": ["le; visual=unclear; refs: ea2c81f7341346e687709c89dc909076
- **191.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88eb3be988244562857592c909d7d99e
- **192.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 116}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69f1968cc5944d54851d8ef6a2e634d4
- **192.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f338865922e14c0eaf2f7bbe50bc1b06
- **193.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 694, "y": 218}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12131b3802c046e1ac7a59b7f4b79ad7
- **194.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9865157c0fde495ba01b96e0b9d5dd75
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 230}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc4e9568138c44789856600218acc1a2
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 698, "y": 230}, {"buttons": ["left"], "duratio; visual=unclear; refs: aa69efc7bc11437c9a97ef8a72cd905f
- **195.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [698, 230], "release_at_end": false, "star; refs: dec432df3e784806b72773a535e043ed
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 691, "y": 227}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8a423e2ae854e079dce3fdba4b874bd
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 648, "y": 194}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41409483ab6a4de5918769f4de540220
- **195.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0276dcd4e0b1464386dcf7c898f5c2e9
- **196.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd4660e5383548cfbee65ce293c341ed
- **196.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 709, "y": 147}, {"buttons": [], "duration_ms":; visual=unclear; refs: eada6ec7a7e44829a9eb161d3dcb9f10
- **197.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 140}, {"buttons": ["left"], "duratio; visual=unclear; refs: dabc3495dc1443abb284c75292fef380
- **197.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [611, 110], "release_at_end": false, "star; refs: d6381fceda6442c68da111ee31165dd3
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 592, "y": 114}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f5717ff406d4aac9b28b5f87059acc6
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 580, "y": 106}, {"buttons": ["left"], "duratio; visual=unclear; refs: 1b88b3ead86344bd8237af9330747fc5
- **198.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [524, 67], "release_at_end": false, "start; refs: 75fd198c0fe2423480fed62a12577951
- **199.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 573, "y": 92}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d1bb06cbd73941ac801bbc3866f2efcb
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3988; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 604, "y": 56}, {"buttons": ["left"], "du; visual=unclear; refs: 7a72d37f63e54894aa6171c5be6adae9
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 655, "y": 14}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c605d04c21e54d4a9786c5a4523d0cc7
- **201.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: a0d1db9caf344dcb9392218043bf44e0
- **202.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [908, 0], "release_at_end": false, "start_fra; refs: 64c45e5292784a92aea6f8ef1278bd60
- **202.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 908, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 07dd78ebba314b0fadfdcf38866f1114
- **202.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 79ff4e5d99a4429093f15807b3e3bf9a
- **202.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: ba0c517daaee4f059b02d7762b2c70e8
- **203.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38717e71f1c347fe9c8b0bcc9c73e1b3
- **203.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: fcad87e0d5f64dd4bf5d2fb03f26fd57
- **203.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 908, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: e3d4532fac16465798dc0a96a62dc511
- **204.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0e4a02a6184e48c1bd16150cdb0b3b83
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 908, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 72e22deeaa19421b8071e490bca0b7f3
- **205.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: 44a1383bd207485aa171d636810bea6e
- **205.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 908, "y": 0}, {"buttons": [], "duration_ms"; visual=unclear; refs: f8161cb85f834ff6ac7fcf87d12869f0
- **206.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 908, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f3490a357a734263addb6be07d710657
- **206.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dacd51b14d824369b1a0d8e2f7b82120
- **206.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4136; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 908, "y": 0}, {"buttons": ["right"], "d; visual=unclear; refs: 353e5bcce426405c9c0948433fb3402c
- **207.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bff045f77cb644c994b396d67f218c3f
- **207.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 915, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d688be08b8d744ad8a1436269bdbb559
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1001, "y": 0}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8f53bc68255043f2ae5ca54d9979c454
- **208.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 891, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: e5a64999af5e492b842b3d3270394922
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 391, "y": 14}, {"buttons": ["left"], "du; visual=unclear; refs: d8857d2a21b04c22b45936d4bb4df070
- **210.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [601, 84], "release_at_end": false, "start; refs: e266c5f71d5a459a8110f7e212df2376
- **210.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 394, "y": 31}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 808b5f1250a647e09d86bf0417bae6a6
- **210.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49923c6caab64633ba63ba8d31ed72dc
- **210.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4216; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 341, "y": 27}, {"buttons": ["left"], "du; visual=unclear; refs: c54d679de7a9422ba79894ae8a6ee40c
- **211.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c758105d98d64c519e61bffdfa14cd1c
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 334, "y": 26}, {"buttons": ["left"], "duration; visual=unclear; refs: ac7b04971a6b4252a128a330269cb257
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 26}, {"buttons": [], "duration_ms": ; visual=unclear; refs: dbacb0d9b5264e3b9f1e4fcb72b4da89
- **212.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8aa50bb9171b48a7bd48a20b84eb5e6d
- **212.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4248; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 285, "y": 0}, {"buttons": [], "duration_; visual=unclear; refs: 78fd81f8bf8f48e6a14053c53d85c6e3
- **212.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9dcaab50d3145d59810f1742d837371
- **212.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 250, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6c1cb50733bc40348bc975fb526bfbb2
- **213.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 14}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 908efab7c48149048e8fdf7001d3b4cf
- **213.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 63}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2b73770869cd4af4b42b73ed35bb4e24
- **213.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 63}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 19 times through 222.2s; refs: 9c19183619c94bdab48f85f36d486df6, bddc6297cf4c436fb8dda1c8f99b3c27, b8e57585fe034942994abe14a87c94cd, +16 trace refs
- **223.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: cfa03685305f42cca516bad5ad891d1a
- **224.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 460, "y": 67}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 34879ee666e74dcf9219f5bc799ddb01
- **224.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 84}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4ad2646f306b431d99a9fd2308161959
- **224.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 84}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 4 times through 226.0s; refs: 2e6c4a77272b4a6c865c4f185053922c, 5068583ad099494eacc72254a255b47e, 9e482054f2cc42b8a8b4d2de10c19420, +1 trace refs
- **226.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 472, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: aff07a4a37334654a6b9219d50cf655a
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 465, "y": 76}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2a6fa2cb80134e9aa1564f23dffd2b3e
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 465, "y": 76}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f3cd34cdb2894da2a8d4e09a552360f4
- **227.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 476, "y": 87}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a70b56f04e8c4f3294775b3704384946
- **228.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 88}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3ed081cb0a2943ee83d7f8591d63d2c6
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 88}, {"buttons": ["left"], "duration; visual=unclear; refs: 27218f871adf45df8cb714842a856be8
- **229.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [475, 88], "release_at_end": false, "start; refs: b0620d96120647c08aed92791b7d688b
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 87}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b21209d4cb294c7c9fe1b4f0aea23630
- **230.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 475, "y": 83}, {"buttons": [], "duration_; visual=unclear; refs: 3d53f44975924a1d8b4a341032618f2d
- **231.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [475, 83], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: e788a8abc92146079a2f522d4a6106eb
- **231.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 5 times through 232.6s; refs: 90a33b43d9e9486c9b42f926175242ba, 70a9e7a65a36448bb6d609b2f0d630d7, c605283c188043fe9f0dad188cb3f129, +2 trace refs
- **234.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 475, "y": 83}, {"buttons": [], "duration; visual=unclear; repeated 10 times through 239.0s; refs: d391aef95a4d413c8bbf5e52ae62fa9c, b7698d3df3e44b9f9135e9c80946b60d, 6b8da12480dc463099add9964d2156aa, +7 trace refs
- **234.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [475, 83], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 0bf3363df2454697b1f46fd246713a9e
- **234.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d148a07f21874bd79a8ba812a1110ce8
- **235.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14769f6cd42b4db28d87dec0b1394518
- **235.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2e6b1173bdc345ccab2a0e443a7f4634
- **236.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97129f994e584e25b3b4d9906f82d980
- **236.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 578879edd83b449d816bec0aa412505b
- **237.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2407104d9d094c0583ce3e235fb71811
- **237.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9b10fde9ebf540c7b4842161849bf011
- **237.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 366279a499a34c46b72a8530986776cc
- **238.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 512d49bd57f44384af88e6abc5091b59
- **238.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 747d6ea93bf941c2a62963baf563c7bd
- **239.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 36519bce92f24379ba5f6782b670d255
- **239.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 798f5180cd2741d1a49d6faceb162a49
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["ctrl"], "x": 475, "y": 83}, {"buttons": [], "duration; visual=unclear; refs: e47dd6d5688e42148df41fdbdc8a651b
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 240.4s; refs: 9e2af7f263a740bdac18567bb32ed4b3, cccb901ea9ad414faa1076c5c52ca09f, 92ca72cf965f4f3db7823f08b25db9bd
- **241.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 475, "y": 83}, {"buttons": [], "duration_; visual=unclear; refs: da51eac4df234182b3a3d3301969c100
- **242.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [475, 83], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: 82d22cdfb39f4b09aeaf37a931d08079
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 243.0s; refs: 84bcf95120ca4d1aa441f74a7f1bc792, 7547838e298c463a88e0fa6c0400c1ac, 88a4107cd6e94f30a93c11d71bbab7be
- **243.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0ea830c267a14419b41a5345ad1d4277
- **243.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [475, 83], "release_at_end": false, "start_fr; refs: ab650f71fcad4e23a21aa683c8f1b5b6
- **243.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 475, "y": 83}, {"buttons": [], "duration_ms; visual=unclear; refs: 79f625e5baf445a9bd0494f8f4e38f23
- **244.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 245.0s; refs: afb213ff2f4b4bb2a9b33876ebd67d0f, c9f1ea7791a44fca913512db6361ce4a, 755997785af446889a010f46bab37b51
- **245.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f6a78e88dd8e45e4b1a07c45398b499f
- **246.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [475, 83], "release_at_end": false, "start_fr; refs: 0545d5ad0a9f4c268a186e67f50f91ca
- **246.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ab8e41ce1de34a4e8b2df4bd9fcbad12
- **246.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 475, "y": 83}, {"buttons": [], "durati; visual=unclear; refs: bf24971c082f4af1a78eb966189e8a2d
- **246.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2644573b9983476088e20f0161fb9a55
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 247.0s; refs: 8d65c1e7a81f4091938241c1bd402c24, 34054c7482aa41ee9fa4d9bebe5e6116
- **247.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 475, "y": 83}, {"buttons": [], "duration_ms; visual=unclear; refs: 7982aa52b5bf4e8c86db9723d03d3378
- **248.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [475, 83], "release_at_end": false, "start_fr; refs: 78c181896357424d8082bda04386b249
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 475, "y": 83}, {"buttons": ; visual=unclear; refs: 50ec3433b0fa419f932f2c05f1a2b3a5
- **249.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [475, 83], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; refs: baa5eeb8fa2f4eeebc03b11de67e811d
- **250.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5b8d4130775848ce8f0b20b91bb95c45
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 475, "y": 83}, {"buttons": [], "duratio; visual=unclear; refs: 990462c951204a1ca043453bd48309d6
- **250.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e34e347ece4412d84dada13a2d6c940
- **250.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 93de64785e50459680b70f73421db150
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 475, "y": 83}, {"buttons": ; visual=unclear; refs: a531b13e10fb48a4bb260fc536cd1027
- **250.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02c0caf23fa144fdb3a25adc68b64094
- **251.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15c7f8b60f104185b89aaf346752b441
- **251.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 475, "y": 83}, {"buttons": [], "duratio; visual=unclear; refs: a2b5ee6346434cf393ba53073876d159
- **251.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c5a43b8a3fad4f13afca8c604efd9edf
- **251.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a9b1b373ce5f4761a1523ae6d392bd27
- **251.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 475, "y": 83}, {"buttons": [], "duratio; visual=unclear; refs: 52ee621ba2b44babacfa4657e2d0c2cc
- **252.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e10e8e40f1224e6da96b8739641b969f
- **252.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6b3b19c4f43f40438bef93f32743bfbd
- **252.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock", "shift"], "x": 475, "y": 83}, {"buttons": ; visual=unclear; refs: 6481764ea1fb40ac86d3ed9e41c4e002
- **252.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b5b6c956b0194b97a0ec00e46ef13431
- **253.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 49e24664eb264758885d5066b1c02d41
- **253.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 83}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 2 times through 254.0s; refs: 025bd9afa8184be5bd62d36c27e3ae61, 14f8a4088c5f43f29727dfd76e06a0f2
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 703abbf0e48840cf92f20bb6ca5d6caf
- **254.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 475, "y": 97}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c803d40c20be49559cd643157a9ff5be
- **254.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 468, "y": 86}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 973a68fb7e7b482e95e38bf49ebeac21
- **255.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 468, "y": 86}, {"buttons": ["left"], "duration; visual=unclear; refs: 20befa573fa54962821b3a06d008130d
- **255.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [468, 86], "release_at_end": false, "start; refs: 58112c77876a4c479aad6a3b9e352cf5
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 467, "y": 90}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 289e6d95ef9d411781372f48aab05f6b
- **256.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: a809c488e5cd45ee880d979260b57145
- **256.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b0bb1ddcd9845b3b7ef8ebc83abdf3a
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 528, "y": 90}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2bc4e2b7255443e8903507cffc63d00f
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 76}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6c689df428ed45e4b63772fdb7167f1f
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 536, "y": 70}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 707f13545f4447f693704646df7242b4
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 554, "y": 92}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b0d282fd50d44d00bf89404f25730b22
- **259.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 85}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4438db8fc83241f597733eb2bbb85d9b
- **260.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 85}, {"buttons": ["left"], "duration; visual=unclear; refs: 5a4352e0148a41bbb7dd634b9fb88785
- **260.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [522, 85], "release_at_end": false, "start; refs: 9ac05be9e46e406a8290126c412b95ea
- **261.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 522, "y": 85}, {"buttons": [], "duratio; visual=unclear; repeated 3 times through 262.8s; refs: 4e71de93d3ab45519ecd02f59cb753dc, 54edf9839e814855ab106e35e9d77392, c679656b13b243629339356b14cd80df
- **262.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [522, 85], "release_at_end": false, "steps": [{"buttons": [], "duration_ms"; repeated 2 times through 264.4s; refs: 19f5fb4f666a4f8f8b4464546bc8490c, 0f64a6d88e95463ba67f90977a9bb350
- **262.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c3ad718503224df0b02006883e6d9779
- **263.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a93fb789b534fe580aa65443b9645f5
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 522, "y": 85}, {"buttons": [], "duratio; visual=unclear; refs: 3b139650aa404f879ccd294956261e8d
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 85}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 40836e7b1b334be0b55a351a03ddd3a8
- **264.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 522, "y": 85}, {"buttons": [], "duratio; visual=unclear; repeated 2 times through 264.8s; refs: e0d3074364d549f1bbb7acde9a700579, 723f82682e8f42e5983225fdcce2193b
- **264.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 95cb1b4a016e4bc78fcf08153ca88167
- **265.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3a8a7def3244b1fbdc519727a2f34cd
- **265.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 522, "y": 85}, {"buttons": [], "duratio; visual=unclear; refs: a952d44ff32f4187b36f72e64cbfc5ac
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 85}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 7 times through 268.8s; refs: cf9843a4c21944609a69db1698343aa2, 81bad6e4bdb84d98a6e6832898426e51, 39ea42daa186477c8717bc78c58bd3ad, +4 trace refs
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 530, "y": 74}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6066d59a39994826a965b546574e3c34
- **269.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 504, "y": 93}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 078640e4d5444a22a2837fcf2af35194
- **270.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 122}, {"buttons": [], "duration_ms":; visual=unclear; refs: d744da3aad6b409a8352acfe81fe559f
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 97}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8f6509419f1e49e8b01b8acb40c509c3
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 411, "y": 109}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cadded6e86e4a2d9f7fc991d0ef2801
- **271.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 525, "y": 95}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3c04c7c4a334431494ee2cac370f72ec
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 95}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0204a47b84bf4c4c82f2ac534237e5a1
- **272.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 95}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 273.2s; refs: 5b4293431da448c3b9bd529209566fe2, 602fe9b3a30f4a14aeb60080af543faf, 1bad6d1581584af89f72ca542a3dd238
- **273.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 101}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6fddebd92474304a8154a1760a226d8
- **274.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 137}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53e626111c424dec8ac316e1bf27f7bc
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 506, "y": 106}, {"buttons": [], "duration_ms":; visual=unclear; refs: 35f1bbe2a48f44aab4063bcb3229b330
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 515, "y": 60}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 434a11891ed14944bbbd68567defcc99
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 703, "y": 160}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c876eef9c6c484db45b82c271bfa407
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 684, "y": 32}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 15e178dcedf24530b7cd84e827c619e4
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 627, "y": 60}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 72d96843787b4335981123a1967e1bb7
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 56c409f2dc074a888a85418f6f4f9706
- **278.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 64}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5884e5183cb64cf7a3c2aeece93df918
- **278.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [621, 64], "release_at_end": false, "start; refs: a55e11fbee2643edb55202251914e089
- **278.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 611, "y": 79}, {"buttons": [], "duration_ms": ; visual=unclear; refs: fa5afef5cc784fbdb802f156656246c8
- **278.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 585, "y": 94}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9494355c050c42a4a070f44b5f7b55c0
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 578, "y": 66}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3d016203f28c451d8ae437bbbc72309c
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 497, "y": 105}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a3a075c05fd4f25b7320afcb607938c
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 432, "y": 98}, {"buttons": [], "duration_ms": ; visual=unclear; refs: d3d8c5a45ad4409599f5cca9f05c70fb
- **280.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 554, "y": 79}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a6869c1276134974a0909ec9209f16bd
- **280.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 89}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 148e6591b1ef4e50b51165e607b72986
- **281.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 493, "y": 92}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 893e1a6a71ca4852a2d51ab4b56f138b
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 483, "y": 103}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6e8f18bbfb346678fad904f55c49126
- **283.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 468, "y": 110}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a3bbc01365e48b29998e21bdbeabec3
- **283.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 479, "y": 141}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce6a93c6e4bb4149b5648a9fee9d38fe
- **284.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 479, "y": 106}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7268860068f04056a11615fc95ee062b
- **284.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 467, "y": 103}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08a63dc59eb34ffb8cd7d44e8c8c02bd
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 453, "y": 149}, {"buttons": [], "duration_ms":; visual=unclear; refs: d77525b0767a4cdb85539d3d76ec2c1d
- **285.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 499, "y": 88}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5665f7c337f4406092faaccb5cdb0fce
- **285.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 478, "y": 66}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 5fb8962e926e40c1a19b9cf4748f7912
- **286.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 443, "y": 97}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 4e0fd0d896e143418246a449de45a2a2
- **286.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 446, "y": 97}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6f119073ae864e449ac1ccd04696f2ed
- **287.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [457, 97], "release_at_end": false, "start; refs: 311322bd29dc47248c40a96b13d3a2f7
- **287.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5740; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 454, "y": 98}, {"buttons": [], "duration; visual=unclear; refs: 86f95da0df4f4ab88900b58768f8e066
- **287.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 471, "y": 94}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 93b0880b1f034b4abd085217b2e1b1eb
- **288.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 420, "y": 100}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49405010567647fa87138d99cb320d28
- **288.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 509, "y": 47}, {"buttons": [], "duration_ms": ; visual=unclear; refs: a5ff01d23d244f889bddbc29640f9cdc
- **290.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5800; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 950, "y": 0}, {"buttons": [], "duration_; visual=unclear; refs: e0e41760692d446abcf5d7174181faae
- **290.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [950, 0], "release_at_end": false, "start_; refs: df25eb912755497f9410c54219eee746
- **290.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 950, "y": 3}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6dd1ada6a08e433895dd3c456d4dec3b
- **291.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 935, "y": 45}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 8be5d9ed72e148cc8acdc011d999e9d8
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 928, "y": 84}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 22cd78c300b041d28c7074811e47c7f4
- **292.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 126}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a65f319d0244d23a3c007c491226063
- **292.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 119}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6a04ae74e454b4893ca2936a8b6540a
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 119}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cf80d6886fe49659b2774e9d8ac397f
- **293.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 120}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6144994fcc164ceab75b5ad29ad7afb0
- **293.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 120}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 295.6s; refs: d9ef87ec6c934a97b354e0e786c1ce7e, 60b6e127b00645a18dfbaac363dea5dd, 74626a4e95bb44f8b7ae22e40c6b0b00, +3 trace refs
- **297.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5940; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 902, "y": 120}, {"buttons": [], "duratio; visual=unclear; refs: 12566296c0744a858ec7ba04d96f4620
- **297.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [898, 120], "release_at_end": false, "star; refs: cd68464308c94f139e204d23c247fc2b
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 902, "y": 120}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f6ff63faafc4abaa315924d78583fcc
- **297.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 910, "y": 124}, {"buttons": [], "duration_ms":; visual=unclear; refs: e82988d386a24401a4aeb19276001215
- **298.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5964; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 929, "y": 116}, {"buttons": [], "duratio; visual=unclear; refs: 2b693b3929f547559e39b4319c30c170
- **298.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1004, "y": 74}, {"buttons": [], "duration_ms":; visual=unclear; refs: 955058b518564bb4ba9b9dc53dbb669e
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1079, "y": 0}, {"buttons": [], "duration_ms": ; visual=unclear; refs: cf58e13fabf547f3a4e7e7562512c218
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1012, "y": 0}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 95782ce499a94109a0e6506975d65fa9
- **299.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 0}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: ebefbe8a0c4343e0a241783db4276fa4
- **330.62s | G4** Inputs released during interruption; refs: 6af9facb16834cf79d948de2ce78af77

### blarglike — lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: b1940d0faf264cbf97390dd3af395aa7
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f2a382812914b168b5d01277a47c2d5
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 85be6efa00dc4569b6d314d65dd282a4
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:16; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 29dce3943f40410ca6175439253cf2a5
- **1.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: b2f09842a7e749458af521022ca3a2d1
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 54d48c8ccbac420ebefad10ecba38d7a
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 1.4s; refs: 0c29e9e0e0d6469b9bc1ea51c2bf5343, bf87fd48b6a3418086332abbad79fc23, 82a4097f27bc4bd19ba3765d6d72d1fc
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cb21a7e664d41dc8abde939fa7f121b
- **1.60s | G2** Lifecycle title->active; obs=gga-1:blarglike:32; state="active"; refs: e9ff33d81b5740f2af3cf7496b11175a
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 6.4s; refs: 542238fd7f434537953ec9653b4a4c83, 5b74c1b46eca40e4a16779e5f32c9173, 4f910e24b20f4a3e829637330d45b32f, +10 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b9fb0ba932a3413482a12051a42a78b4
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 9.0s; refs: 776f471f393a44ba83e66f4c231306de, 9912b187cf1c4ac485dea4985711a5c3, e17959b6a0094bafb443251556d8b1aa
- **8.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 6854eed9feec439e948f2107111b8ef9
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:188; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 3f9dd15786d245a09cd8ed574edb4009
- **9.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4343aec6f35f48c3afc53cd9e4f9c9c5
- **9.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 586d33c00e604d1baa283114b9bbfdd1
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 112f07435c3f44d89c6abb05e7c9e452
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 02ce75eaf9ff466e8735c8a8d9715294
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:196; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 10.0s; refs: 8054009420f4473f8db8536f6067f67b, 88199e2934ba4b1d9c63fe1b38baa234
- **10.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4e7c9ea2928e4d65a495928235673a08
- **10.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 53a3c8a89ecd40c6b38634cd8d5be6dc
- **10.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "release_at_end": false, "start_frame": 212, "steps": [{"button; refs: d392930170424902ad65be31e0011065
- **10.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eca214b603ae4dff9562a87afc5923f1
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 11.6s; refs: 3b524ad5755e407d8886a1c2b58a18a3, 6fba6b9b45a6456691d865cd3027aebe, 5b6cd1510ed44b378e0e53d6bdc0c787
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d87326d45f4344db80e1da9fb15b8e4f
- **11.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a7f9f5e26c324c9aaf642416705c3331
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71b17d84ffb64b39a49f181acbfcf534
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: c1e06e8ea9e44acca7606a145d4cb84e
- **12.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d6febf91de944105ab34d02cf4e28948
- **12.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: e4abbfe3bdc44fcd9c9b90c736d3cb10
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ff750291c787405cb1f2ec4f1599c946
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 4260ffee99524795833782e3dd58d854
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29390c0cf5814220841053d0dcfadde2
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 81da91c916dc46af8db7bcd7fa5d4ede
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 14.8s; refs: 8324b81da6ae478085140e7de87a1a0d, a00b6d5fef3b41a3af9e82823e5eb5c3, 6ee42a7a8a844cc39911e99fbced0618
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 16.8s; refs: 13ac154437fb450da093337afc5cbde8, 375af83613814a56861012b5e84f115a
- **16.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 3a6d0860f08348079edde2c83de83b45
- **16.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c715d01fd3e4416bb73c4de78e556190
- **17.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6610c8391eb84aeeb6c91e233da42c3d
- **17.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 3b1826a2be554b718405e584058808f1
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.8s; refs: 59fd2b387ace4a929beda9a75f1e898a, 2f93839c278c49798c092c2287a67d4b
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7504d64acd7427a8f7c2cf463a379c3
- **18.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: eb79d600c5ce4dc2b11afd0b4284b258
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: c8d6cfe0874c4c37bdfa23cd8b3be5dc
- **19.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20f248bfce82450898d3fd914e8a8fa6
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: a046f51685374fa5a1dd7fddc3fd5cd5
- **20.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: bfbae17beecd49d9bf6620c30bf145e4
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1b964789a15c473491b73f118cb98d90
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 668f591c9d674ee78d938c4ab19810ab
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 784, "y": 584}, {"buttons": ["left"], "d; visual=unclear; refs: 1318985851544f8485d29d6b2f242b40
- **21.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [784, 584], "release_at_end": false, "star; refs: 1ee24dc11b2d4641820f86ead35ae1bc
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 578}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31c9a3b9e4c34acab279632cd0d1217a
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 798, "y": 556}, {"buttons": [], "duration_m; visual=unclear; refs: f4fe4185f89047bf9077744bdba229fa
- **23.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [798, 556], "release_at_end": false, "start_f; refs: 2852d6b87acd41cd89dd896d1024c307
- **23.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: 776a21237a7849e9877e04fa9cc03ddd
- **24.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5a321e3c1bec4f12b6615d6aac2864ee
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 798, "y": 556}, {"buttons": [], "duration_m; visual=unclear; refs: 0475ac3834cc410e9f2f1f8653ecdabd
- **24.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0f0c7e458be4f45a5edd2fd7a880551
- **25.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0ec75eed2c6f45fdb51a04deb2d63713
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 798, "y": 556}, {"buttons": [], "duration_m; visual=unclear; refs: f31c7bb31b504b908a76239851ebe92f
- **25.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88e71dae87d74714a30b8680e82b27c3
- **25.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b3927d9439fa40fea927149eb724308e
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 798, "y": 556}, {"buttons": [], "durat; visual=unclear; refs: 2583403e6fad44ae98bfb72349e0c3ab
- **25.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6f4082ffffe24d5fbcbe521132b48dec
- **26.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0669e5b0955848ba8f3a26e2b0012502
- **26.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 798, "y": 556}, {"buttons": [], "durat; visual=unclear; refs: cf22ef18416040e2a2122c13b5b05c3c
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2bf1e7067ea94719b9a3cf096b7a871d
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4d433ecc18fe4f149587e8a17831f70b
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 629}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01f6556c181c4741883f80ec48d61984
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 604}, {"buttons": [], "duration_ms":; visual=unclear; refs: eae5d37d554b41e68c351cb159093c5a
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 601}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c6dcd7f79644e28831cc5e26ae6acbb
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 601}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23a45fb0573f428394e740141ee8484b
- **29.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 822, "y": 562}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2dc8effdd7f944dca2830e3f979b9c63
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 504}, {"buttons": [], "duration_ms":; visual=unclear; refs: 798a22e472a54a418a4173ee2b6eb08e
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6d7affe799f4ac4ae5d630704137b39
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 674, "y": 457}, {"buttons": [], "duration_m; visual=unclear; refs: 5dbc6bd624ea4b25a1bf8feef48d16c0
- **31.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [674, 457], "release_at_end": false, "start_f; refs: 3af8c64ecbf54ab3b1f7b2fa0699341f
- **31.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c42f2babbbc745a69c28f75b931b45dc
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 673, "y": 457}, {"buttons": [], "duration_m; visual=unclear; refs: 819274d1075b4a9dbd660e7e55a5336f
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 080978f4050d4ec49cff22ce5e2b40d0
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 672, "y": 457}, {"buttons": [], "duration_m; visual=unclear; refs: 8fe41406d0744d2d828fc6948cae92c7
- **32.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1415eb3dadb647ff9dc685470676249d
- **32.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 671, "y": 458}, {"buttons": [], "duration_m; visual=unclear; refs: 6f033160d5e54d858d4b4857d9e3ecb9
- **33.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b396c8e04c144ddc8531239fa074d5a2
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 671, "y": 458}, {"buttons": [], "duration_m; visual=unclear; refs: 24fabc5fb7ba48bca0bcc180c55c3d5d
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3663878a31946089ed8388758f685e9
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f"], "x": 671, "y": 458}, {"buttons": [], "duration_m; visual=unclear; refs: fa2dc595117b4093b443a781ac4bd690
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: eaa24ac6409344a69fcdae294c37aac5
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38819fd1dce34dfdb8a6eb29a2b018dd
- **35.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["e"], "mouse_endpoint": [671, 459], "release_at_end": false, "start_f; refs: f777cb6dfbba462a9862003334385e57
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["e"], "x": 671, "y": 459}, {"buttons": [], "duration_m; visual=unclear; refs: 96ce5d845b9d41f7b6d09f46bd221693
- **36.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 671, "y": 463}, {"buttons": [], "duration_m; visual=unclear; refs: 0e71182194f844dc8ee21d982a7b5f59
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 37.2s; refs: 4341687cce53482c8a13c956f319b0a5, 200d25bbda5f46eda5f05f592b7bf1a1, 335db2be3c8b422c8fc4857c5f564410
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "printscreen"], "x": 671, "y": 463}, {"buttons": ; visual=unclear; refs: bc2eee536a554efca5b3c9acb3d6763a
- **38.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [671, 463], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 71621bb968ab4738b36dd376ea6d7d5a
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 671, "y": 463}, {"buttons": [], "duration_m; visual=unclear; refs: fbbc4d1ec04b46c28028c3be2622c39d
- **39.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 39.8s; refs: f1c3a29c6b42454cb1a2d1a9129d255b, cbb9182f974f44c7b3a5d3bb3e030e0e, c56dc47931d24beb98d55d9103fc67ec
- **40.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cb6fa166c2e4823a176b0068d7c0390
- **40.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [671, 463], "release_at_end": false, "start_f; refs: 48a4ee5e8e9c4dad8f6f56ce4a557ade
- **41.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 649c443e25c14578889d286e8105b8e3
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 671, "y": 463}, {"buttons": [], "duration_m; visual=unclear; refs: 58874bd6bdc54f369b1f7ac4fdf7044e
- **41.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0be47cfbd1b64360b1c8bd170d1aaed8
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 671, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: ca44bea7059b41ff88d82b4dd065df9a
- **41.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 653, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0053218f9c904f618b1c284222cdd8e2
- **42.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c55d86c65ee4412ade1235e88d37629
- **42.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15238b509a294f3bacdfef0b4c280fb3
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 616, "y": 503}, {"buttons": ["left"], "d; visual=unclear; refs: 1e41af79a53e4e21b25152a7758aa599
- **43.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [616, 503], "release_at_end": false, "star; refs: 15721a5b7a114387a5e0bf336ad9294f
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 620, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: d96aa6ada3e14e998af674a3305b00d1
- **44.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 634, "y": 487}, {"buttons": [], "duration_ms":; visual=unclear; refs: bed812e270014dcd95d02880f0bfe751
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 74e860b3c4c1477c8504fb1e583f65f0
- **46.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4a08797043964af78c85214bbb86e1d4
- **46.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [704, 431], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c5b9fa714aaa444da4a71fda159445e9
- **46.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["shift"], "x": 704, "y": 431}, {"buttons": [], "durati; visual=unclear; refs: 8f13933282464adeaff12a55b8b97e3e
- **46.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 47.0s; refs: b9440a818d3440e7b6163b53c60566ac, 54efe71549a14a2a9de7c69431b2364c
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 704, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90b0b13659364519a676679901028979
- **47.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [704, 431], "release_at_end": false, "start_f; refs: 689a57d8b88e44a3903f6d7c0cc3d7a6
- **47.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 707, "y": 431}, {"buttons": [], "duration_m; visual=unclear; refs: 9a5a129222e549a187a98e3e7dfc765f
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00ecd224498d4319bf16678cd9e31e84
- **49.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f2f9be6602264d16a402c4fd1c9a00b8
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 801, "y": 379}, {"buttons": ["left"], "d; visual=unclear; refs: 82f84749058443d194d42e46f60d4b33
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 766771e05e51415d9bd256004db9c0b4
- **49.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4db41cdf6cca4310a77035088a97568f
- **50.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd9a70dfa8794a33854ea805b85a592f
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 373}, {"buttons": [], "duration_ms":; visual=unclear; refs: e512e47e35634d3095a9ef85cec59d32
- **51.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a2ca7ffeac2431484203742e7c59aa3
- **51.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0f36468e3db4e6980f1972defed2163
- **52.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 731, "y": 376}, {"buttons": [], "duration_m; visual=unclear; refs: e2edf7cfea0f49309ea44d9abfe5682b
- **52.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [731, 376], "release_at_end": false, "start_f; refs: 5fef07b31ecb46d8bdef8b1e558f0b09
- **52.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 57.6s; refs: 1b6674d9ea9b42a4b35146cdda425b94, 9cc5bf7d45904b5585cdde11c65ed4d5, 29c0c54ce7b64189b53e59537faadba8, +10 trace refs
- **58.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock"], "x": 731, "y": 376}, {"buttons": [], "dur; visual=unclear; refs: 91034105120c4e10a848303dbf788a7c
- **59.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [731, 376], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: a1c4e8affb0e40bea951b6dd92439cd8
- **59.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 376}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 60.6s; refs: 3ebbce070a9c493399b26ec15c93f82f, ed779eeab66e4c52bd22376f7f532f7c, 97214ef645824eceb4f23d3654e2858f, +2 trace refs
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; refs: ef5cc85253ef451cb97c2dbc07c3f925
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 378}, {"buttons": ["left"], "duratio; visual=unclear; refs: 45983b9b72004593ba49fca32d45b93b
- **62.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [694, 408], "release_at_end": false, "star; refs: 075012185f984e75bb5ab38b53f789f0
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 694, "y": 408}, {"buttons": [], "duration; visual=unclear; refs: 63cef42578ec48209889de7fc7fd07f3
- **63.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [694, 408], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: c5096bc5b4b94705a556ac16518bcc75
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 719, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d9d9f101e3448588d0f4e5cdfdf8ad7
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 794, "y": 353}, {"buttons": [], "duration_ms":; visual=unclear; refs: f531155cae5641c3ac39d8a4761f7063
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 813, "y": 350}, {"buttons": ["left"], "d; visual=unclear; refs: fb3c5037f93d48b5a60f2a11acc7fdae
- **64.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [904, 339], "release_at_end": false, "star; refs: ba93837466e74af589d7c22c130456df
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8fb1a43e4b484681bf91088490dcaf48
- **66.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [867, 402], "release_at_end": false, "star; refs: 1229b19029514012ba1c5d7f110186d0
- **66.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0c4cafddb83449b5a90e66a6714e8396
- **66.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 929, "y": 274}, {"buttons": [], "duration_ms":; visual=unclear; refs: eaa8e457f120458db516e665987c462b
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0c039856587141fabecc8a4f3c1271fb
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 964, "y": 203}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1073b1536db849688d2289607af5965a
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1348; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 964, "y": 203}, {"buttons": ["left"], "d; visual=unclear; refs: 7b101897e47a4e46aa55d198d11d03ee
- **67.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [964, 203], "release_at_end": false, "star; refs: 511611bf2713434ab521630f2f1354ef
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1008, "y": 203}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5a2ec003dbfd485db03073ced019229c
- **68.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1059, "y": 196}, {"buttons": [], "duration_ms"; visual=unclear; refs: f5382e57e17f4b5f982d808acd79fe0c
- **68.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1071, "y": 193}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0164a0d871774355a9a6c39dfb85ae04
- **68.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1127, 182], "release_at_end": false, "sta; refs: a8938f61472d4b549820a2b311998da8
- **68.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1068, "y": 189}, {"buttons": [], "duration_ms"; visual=unclear; refs: ec268ef4066340638c3e9e9672aee2fb
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1118, "y": 147}, {"buttons": [], "duration_ms"; visual=unclear; refs: 14585040c76f4c1f88d928ebd72c2ec5
- **70.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1085, "y": 76}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95c3c5e8c931415aada95a3aad786bb6
- **70.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1057, "y": 66}, {"buttons": [], "duration_ms":; visual=unclear; refs: f43051b9fb454adea316728862e29d06
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1057, "y": 66}, {"buttons": ["left"], "duratio; visual=unclear; refs: 7698b87ed33345d1845d86c0d35c7804
- **71.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1057, 66], "release_at_end": false, "star; refs: 479ccf5d4a5a4f0eb949dc120905dbe4
- **71.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1076, "y": 66}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99513fe767254c808b167b72a7d4097a
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1205, "y": 97}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2d48156eb2fb4f4eb605991b4f67d4a4
- **72.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1599, 248], "release_at_end": false, "sta; refs: 0fe812df550649bcad4fe77780f702f3
- **72.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bbdef4a6c99b4aa7ab7495d3e8a6d722
- **73.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1550, "y": 262}, {"buttons": [], "duration_ms"; visual=unclear; refs: e5a7252827c44053995eb6529673676e
- **73.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0e1fa78093254caa95e68c3328a7981c
- **73.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8821e3f93f28479b94288e3835f7cfce
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1476; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 1525, "y": 262}, {"buttons": ["right"],; visual=unclear; refs: 9173d0fe8b434565b7b5af09e04c8eb7
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6126158190c41e898cb303d8a0a7405
- **74.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1532, "y": 255}, {"buttons": ["left"], "durati; visual=unclear; refs: 03fa2067758e47468b9815998c8db80b
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1550, "y": 244}, {"buttons": [], "duration_ms"; visual=unclear; refs: de1d0d040cbd4cb4810edadb0b3f955f
- **75.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1557, "y": 240}, {"buttons": [], "duration_ms"; visual=unclear; refs: a2cfb47fca7c47828dd30b3b2b40162c
- **76.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15b2474ee62249ada09c682f4260ee26
- **76.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1520; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1586, "y": 225}, {"buttons": ["left"], "; visual=unclear; refs: a63b1746cec046dbb981b18f6f98e92c
- **76.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ca20b3fc2784e4789115d33d171836c
- **76.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1593, "y": 218}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9c2a3c92798a4d2ba61cb70de58a7f7f
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 214}, {"buttons": [], "duration_ms"; visual=unclear; refs: 975064b1dd984336bff5c393bf3a5db7
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1540; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 203}, {"buttons": [], "durati; visual=unclear; refs: 1163bb8aabd44d61b1e2552ec0f74ba2
- **77.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1556; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 1599, "y": 200}, {"buttons": ["right"],; visual=unclear; refs: 861108e8427c4b3b808f3c9dd739cfe0
- **78.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 200}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3440a025f04b4eef9650b415f405573a
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 200}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 79.2s; refs: 412789b5ae6a4825b90165ad06a590d5, b2425e69f4104c65b95f39fc35660b36, 808aed800fde45b48ed27ab44f0f2195
- **80.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 136}, {"buttons": [], "duration_ms"; visual=unclear; refs: 045e4aaa1ecd43a5b5eebb51218030ab
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 101}, {"buttons": [], "duration_ms"; visual=unclear; refs: abb3c80acbdc47128285539e1825721d
- **81.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1574, "y": 84}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b2aff84866c44beb1668046657dab59
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1574, "y": 84}, {"buttons": ["left"], "d; visual=unclear; refs: 083e28ddbf9c4727be4813b1b597eace
- **82.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1574, 84], "release_at_end": false, "star; refs: a45092e31dfe40c0aa214946e124094f
- **82.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1588, "y": 91}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ae313f5cd8041099622273bc2568136
- **82.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 91}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5105cb06c284f12a0be0a869362446c
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 91}, {"buttons": ["right"], "durati; visual=unclear; refs: a1ef51b4616546939a6e3ceffb5ecd52
- **83.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [1596, 91], "release_at_end": false, "sta; refs: 5f45676204854c24a8e57dab8ff920a3
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1595, "y": 94}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5908786d9df94e50a0f128e4add9b5ec
- **83.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1591, "y": 98}, {"buttons": [], "duration_ms":; visual=unclear; refs: c563a9f5369d4927a715bde7e9427076
- **84.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1588, "y": 104}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8ddac841efa14b4383ea037867a1c881
- **84.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1588, "y": 104}, {"buttons": [], "duration_ms"; visual=unclear; repeated 4 times through 86.0s; refs: 2fee563ac1af40df8f9eaf2bad7c34e4, 615b609fe92d4258b5fb9b9d160e240f, 16e5730cffb8416d8ec61cad16645799, +1 trace refs
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 1588, "y": 104}, {"buttons": [], "duratio; visual=unclear; refs: 7d091dad876c4bf6836db47d49acb537
- **87.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1588, 104], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: bc1b1b670fac428c9c1a0c36a2eedf18
- **87.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 98}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4e3b0eb22594282a0295ac53bfa4670
- **88.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1592, "y": 92}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2ecaa68ab6464fc69fe317728532bc1f
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1592, "y": 92}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9c337625aea475297cec6eb526157a3
- **88.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1592, 92], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: b5937973bb0745f6b52d9ff12508964e
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 1592, "y": 92}, {"buttons": [], "duration; visual=unclear; refs: 2c04f87583de49a6aa9c49390a8880b4
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 84}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4f25bd77b404bfcad035a15692e7dfc
- **89.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 74}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38a69dd431a4405ea0a80b4104753924
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1808; action={"params": {"dy": -8, "x": 1599, "y": 111}, "tool": "scroll"}; visual=unclear; refs: 73baf386773b46fb8854e08fad21f9f1
- **90.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1599, 111], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 1375f0516f8b434497f43d455e8aa430
- **90.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 46ec703f40404bd1b4b6d27c0d3842a9
- **90.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 111}, {"buttons": [], "duration_ms"; visual=unclear; refs: 1c05037f485245deb163c4d1e600983b
- **91.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5f2f8515b1df457091b150761abba51b
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1820; action={"params": {"dy": 7, "x": 1389, "y": 111}, "tool": "scroll"}; visual=unclear; refs: 086e67929eec4e8c9faff2ffc22b94ee
- **91.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5766ce91f06f4dd5812c74b4ac552e3b
- **91.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1828; action={"params": {"dy": 1, "x": 1431, "y": 116}, "tool": "scroll"}; visual=unclear; refs: c8baa4d7fb3f4e668db8d737435b90f9
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1844; action={"params": {"dy": 8, "x": 1436, "y": 130}, "tool": "scroll"}; visual=unclear; refs: 86e18f5c5b514a328a07b9d665088cd3
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1856; action={"params": {"dy": 4, "x": 1450, "y": 116}, "tool": "scroll"}; visual=unclear; refs: c82c0d9c469f47a9b5b0f24e55928578
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1868; action={"params": {"dy": 4, "x": 1478, "y": 95}, "tool": "scroll"}; visual=unclear; refs: e176e89a12d04c198057a6ad43151439
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1478, "y": 95}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 99.4s; refs: 94afdf3745544094bbf9e2736c3017df, 0c4abc9ec7a7476d95386b1f40056d30, a260317ff5e34966a7bd41f9c5de0425, +11 trace refs
- **94.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f487823640344000af6eccc11787dbf0
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r"], "x": 1478, "y": 95}, {"buttons": [], "duration_m; visual=unclear; refs: de402ffdccdb4ccebe7a1c4bf15eb75a
- **101.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["r"], "mouse_endpoint": [1478, 95], "release_at_end": false, "start_f; refs: 6cfb97513c214c93b716cd37632a3c5f
- **101.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1478, "y": 95}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 105.8s; refs: ff32534c420645afb5895a652627fbbb, 485f7a59cc1442649757f279bf115e03, d87473fa288345fcaaf1ca048d4b7aff, +10 trace refs
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1456, "y": 48}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1002fd263041494d8cf8dd42dca0cd3b
- **107.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1417, "y": 41}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6be8af2fd9e04e61b0e793f869ab95c7
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1538, "y": 40}, {"buttons": [], "duration_ms":; visual=unclear; refs: b26691fe639242bcab4765a639915401
- **108.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1599, 36], "release_at_end": false, "star; refs: 641637e8cfe84cbe892fa240677613af
- **108.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 285057d5976e4d9a9de062b50128d8cc
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2172; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1382, "y": 75}, {"buttons": ["left"], "d; visual=unclear; refs: 2cb5fae4585a4cb49a8611e59e33cf31
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83dbf753f17747ea8005c3af8fdef87b
- **109.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 34cbb40baf6f450990fb8b83bc7bc4c4
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2184; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1578, "y": 103}, {"buttons": ["left"], "; visual=unclear; refs: 21e0153e857045dcac3b3d98452eb990
- **109.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7373241397647f69296ebfbba7057b1
- **109.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 249fbeaf40564136b060df340a43b7d2
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1495, "y": 159}, {"buttons": ["left"], "; visual=unclear; refs: 9290194c8df743f5bcd6c69621045831
- **110.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c650d78c4c374d22a788729ec6fa8eae
- **110.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 64395bb0a12d464bb4cad579f38c77ad
- **110.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2208; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1562, "y": 241}, {"buttons": ["left"], "; visual=unclear; refs: 80d0c78d21f24b68af8cc6e0c2e5b6fc
- **110.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fc44c58fd75c43aca431e1ee66032287
- **111.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 91147caaea71466d8983d4898275770e
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2220; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1513, "y": 295}, {"buttons": ["left"], "; visual=unclear; refs: 38d77b667db140b39cf08a876e880e92
- **111.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d3ae696c4164e8e9022d56fe18c32e0
- **111.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: adb1d895b21f401cba4f77d9e00eecb6
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2232; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1524, "y": 323}, {"buttons": ["left"], "; visual=unclear; refs: f7703458089a479dbb5a7e47aca6c52a
- **111.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6de92ebd82e94aa8a42764f007647ade
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2236; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1534, "y": 331}, {"buttons": ["left"], "; visual=unclear; refs: fa61a687f9d54b52b8238d85be252987
- **112.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d21babbffdcd4659950bf982b21bc77c
- **112.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2252; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1541, "y": 330}, {"buttons": ["left"], "; visual=unclear; refs: d67d723f50e849fd98a7d863d65aa0d3
- **112.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b888e19b8fb492d8a67aa1e6f07d2ee
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2256; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1542, "y": 336}, {"buttons": ["left"], "; visual=unclear; refs: 9bbc9bd7b1454be592fa586cf795fc74
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2272; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1541, "y": 336}, {"buttons": ["left"], "; visual=unclear; refs: 42fd07be237841fcabec02580496e0de
- **114.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 02003382501040508bc68fabaad9fff7
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2284; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1541, "y": 339}, {"buttons": ["left"], "; visual=unclear; refs: 2ea6b7abcaef44bda33dc05247c7f709
- **114.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 471ce6629e374458b6623c2e029e57cc
- **114.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: effe6916f4de4ccd98f07ab10d4f8d14
- **115.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1541, "y": 350}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 115.4s; refs: 58129ed1a4de46289a2e47a9f391d6c0, 3b7cf8924597483ca350fcf118946b32
- **115.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b88e91f6e5644cd990637aa421eaca13
- **115.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2316; action={"params": {"dy": -5, "x": 1541, "y": 350}, "tool": "scroll"}; visual=unclear; refs: 636271fe175e4276a1a1dadcd8b081e9
- **116.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1541, 350], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: bb254efe11534da2811ff14c3024cf86
- **116.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f7cc71c0a4e4a4da25b5765ec5973ca
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2324; action={"params": {"dy": 2, "x": 1541, "y": 350}, "tool": "scroll"}; visual=unclear; repeated 2 times through 116.6s; refs: 7b2bf2744e1947be8f0681af8655c155, 1dfed54c09994170a9d02a2e274bce52
- **117.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1542, "y": 357}, {"buttons": [], "duration_ms"; visual=unclear; refs: 54684842c1404cb3bbfead71448b6e27
- **117.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7a8abfbfa9c3489ea7f2ad1b7a57c268
- **117.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1542, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7d00d3650fca4e1fa8651ccf4c2dc725
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1542, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; refs: 17caf6473e1b4eb988e87cc02a0a323e
- **118.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1542, 360], "release_at_end": false, "sta; refs: 3aa1c4c320634e0ba7bf2a3510d68aa0
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1542, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; repeated 10 times through 122.6s; refs: 88e0fe5627a24a92b4aa0830611b87b1, d1aa7c3a6a68471cacbc5de185c4fe95, b00a0ecd7246480d8afe6e4657abccfc, +7 trace refs
- **123.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1541, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3f410a92ae3d45e790b930fa7629a297
- **123.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1541, "y": 364}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8771918711494a8e85df8d20f7f81bb9
- **123.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1541, "y": 365}, {"buttons": [], "duration_ms"; visual=unclear; refs: d17581ad8dc943c8963815fd0b3d2a31
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1535, "y": 379}, {"buttons": [], "duration_ms"; visual=unclear; refs: a4f173ee375248ceae4d94263da146c0
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1535, "y": 379}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4b2f39bbb2534cb4a8a0657802603abb
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1535, "y": 383}, {"buttons": [], "duration_ms"; visual=unclear; refs: e9a15784612c4db1922098109aff6fc2
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1514, "y": 390}, {"buttons": [], "duration_ms"; visual=unclear; refs: 616b250ecdc1423e915b06f88f641240
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1547, "y": 398}, {"buttons": [], "duration_ms"; visual=unclear; refs: 73248f95fac1447da552fa0dbafed9cf
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1491, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3443bba795654354abecb4ea00c8a632
- **127.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1523, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8e4f054e9dc74514a2a1c164f25bd664
- **128.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 128.6s; refs: 2c632a5259c54f4f8c836bbe794aa3a7, ed6503b2dee843e98e4b27c266780d4e
- **129.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: ff5c5aaf5e954dfa9393649b9db8e14d
- **129.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1599, 402], "release_at_end": false, "sta; refs: c564099f22fc408885014a483ebc7b8c
- **129.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2588; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "durati; visual=unclear; refs: 1bb88d1d52b7460eadbe1ee7bd080688
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2596; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": ["left"], "; visual=unclear; refs: 762dcd8477814e24a9602cd18c4d225c
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": ["left"], "durati; visual=unclear; refs: 25a2106c2e674112a0c6b9981d6dab6b
- **130.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6f83574e67134bfca4d06df6fad3611c
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: d79d1eb55dd24b7a8bd64b66d00e6ae9
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2628; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "durati; visual=unclear; refs: 06813707022c4df0932f71d80845ab39
- **131.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "durati; visual=unclear; refs: 751c087fc1784caba09d96fd9dcd1fb4
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": ["left"], "; visual=unclear; repeated 4 times through 134.2s; refs: bdf6d626104442ccba3956916cd0eeb7, 30dcfaae3fd74b85bccfc6cc1d9d66f4, 1fbd48392142410798f290c0af41a259, +1 trace refs
- **133.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 61ac5443659844f78ea4e2c132394715
- **133.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cab99f10de6a4c5fb5653e55c093617c
- **133.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3e6b19a4106d4032a5aca38b367a4ec6
- **133.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c94fb3db0c74f18b700d26094e7902e
- **134.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eabbcc98372648e7a09c0d979b097db1
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05b51052a87e4810921f04e3f9119cd5
- **134.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 30c96aa616da4c5ea177e8b2638a3cd8
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 84 times through 171.8s; refs: 458117d513934825ac22e4e7245790f8, 7f27be5b73974f768e3bf79a4b5b4323, 24713ca7aaeb421d90453b0a93959fc3, +81 trace refs
- **135.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: edc7b070f29f46df8504a73e3faeb36b
- **172.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 4fe2ae7f6f154b3b8a6b13563934677b
- **173.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [1599, 402], "release_at_end": false, "start_; refs: 54cc1845bbb94be59e7d3366353dfc54
- **173.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: e61dcbea55c847fab67fedd59bce0d94
- **173.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 74d8b8f8ac524c029f3a2ff999e17fea
- **174.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: c772913a545a430ea57d4eff28704c5c
- **174.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 37647811a031416690dcb232cfd539fa
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 04cb6d2962fb4e6193d48cbe9b9aa86f
- **175.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 88454cfe0b9642df8d82fd4d445301bb
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: a4901357d6fc41a09e4f1a2878b044c0
- **176.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["e"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 4c79e121146b4adeb9a48c5b4ec52743
- **177.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["q"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 8735ca1e681b4357a561ee3120cb4452
- **177.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 111c7576b010452a8269fb202e610efb
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 06875f8fc15f43d8b8d78318e52e66e6
- **178.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: ea408383faec47d09be4041ae930a717
- **178.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 52d14e32e5714ce380dda18ba3d2c19e
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["o"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 07e9170b0e724ff8afac971565ee239b
- **179.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b2d35376e104404b1d20a5f681ca1db
- **179.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: d5e258d877144f1aafe688406fdbd3cf
- **180.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8bab115340074ddeb495564da7b5f621
- **180.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["i"], "mouse_endpoint": [1599, 402], "release_at_end": false, "start_; refs: 6f34d7b7a93f41a99300fa6f84fd6f91
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["i"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 2da66d24381c40258a0cd3a4cf6187e2
- **181.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4d8a7f10c91d4a9eaf59e4324fcf305e
- **181.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 181.8s; refs: 72ec9a96f5064f3d980a27ae99953b1c, 983d0925d6654a31ab0945ce769ddba9
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["i"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 5d7f6db8f227461cb411713f11984bb7
- **182.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["i"], "mouse_endpoint": [1599, 402], "release_at_end": false, "start_; refs: 2f6072226eb14ff89d6578be98be4b11
- **182.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["u"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: 3925d1b39fa44f0fb35aa27ae753a654
- **183.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 183.6s; refs: 03618f9603a644b1b2fb1a920fda6c6c, c44603cace0f409eaf9a875b519bd91e
- **184.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; refs: a2c0715df313477bbb06d762e973085f
- **184.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["u"], "mouse_endpoint": [1599, 402], "release_at_end": false, "start_; refs: cda30c52653947a6a2a100d86456e8c1
- **184.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["u"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: b56de7f8e08944518fdf9be43eef1494
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 185.4s; refs: 86419e6fb7674958a127f64f22aae63d, f2b910d45a6b41cfb0b5f641637277ee
- **186.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [";"], "x": 1599, "y": 402}, {"buttons": [], "duration_; visual=unclear; refs: e1a241a84b38411995c32201ffdb8ba6
- **186.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": [";"], "mouse_endpoint": [1599, 402], "release_at_end": false, "start_; refs: 36b73c3164284b6b925ca7f52147603a
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 402}, {"buttons": [], "duration_ms"; visual=unclear; repeated 13 times through 191.6s; refs: 798d9a6747704a7b9456f5766fd47c42, c688d48d805f47ba91770c0e5c246771, f8c2c25075ec4b8c92fd23ac5e4021e5, +10 trace refs
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 392}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2e216672c508479e8fc4b156ef5bb0d2
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; refs: 300d758818be4fa1b999d21a50f56269
- **194.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0640f5daced343b6a5bdfc49385211d7
- **194.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1585, 414], "release_at_end": false, "sta; refs: cc405f0712cf47e284099c72416a0d36
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": ["left"], "; visual=unclear; refs: fd23d9cc5ae541649cf3a4ae8aa041ac
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; repeated 24 times through 204.6s; refs: 0c2d2cde69934f2cb5ca0ce10846fab2, 190d2e08f52c45a0ad0001bd6c20e00d, f15c3115c4b74e6fb400d8ebc1f2f39d, +21 trace refs
- **205.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2976ca2ea61147b6bfb3349b60c72622
- **205.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["i"], "mouse_endpoint": [1585, 414], "release_at_end": false, "start_; refs: d38fde8e33b14960b6407b1b574ad248
- **205.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["i"], "x": 1585, "y": 414}, {"buttons": [], "duration_; visual=unclear; refs: 6ae3da92d48741fa924682e515f96a47
- **206.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1585, "y": 414}, {"buttons": [], "duration_ms"; visual=unclear; repeated 26 times through 216.6s; refs: bb77a5a0cf874cbab96edd532c86bf56, f68d8e33b2e84bc39dfaab9dd691449a, 8cb883951d2a4c76b1ddad9a35bf2bb3, +23 trace refs
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1592, "y": 376}, {"buttons": [], "duration_ms"; visual=unclear; refs: 29eed71be30b4783a164790eb902db2c
- **218.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 359}, {"buttons": [], "duration_ms"; visual=unclear; refs: f274b4d7a95e49bb8988ad1c24a47d93
- **218.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 359}, {"buttons": ["left"], "durati; visual=unclear; refs: 90e84b9a978e4f2d8cddd681a9d1ba10
- **219.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1596, 359], "release_at_end": false, "sta; refs: f626e9670d4b4387a5baa9f2792c3e65
- **219.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 359}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 219.4s; refs: 7888c750681f4e6d94d9fd0a345a5d16, 4641ff5850824e8e9455231b0b4d8755
- **219.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1596, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; refs: 77e369001a944be1b8b7bc4d201fddad
- **220.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 360}, {"buttons": [], "duration_ms"; visual=unclear; refs: fa331a3202c14b7b98076c47b580ea25
- **220.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 359}, {"buttons": [], "duration_ms"; visual=unclear; refs: 086c2e67452948b5a34f978ab005533e
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1591, "y": 359}, {"buttons": [], "duration_ms"; visual=unclear; refs: da1c1367dd404ca3a3d24e6bae096882
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1591, "y": 359}, {"buttons": [], "duration_ms"; visual=unclear; repeated 62 times through 247.6s; refs: 4c5fd3207564447a91b2db4081e0728c, e2d525aabc05456c85456e626c4d7a93, 277ed54791ec451ea06dea0b5972c00c, +59 trace refs
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1579, "y": 405}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4dd604f2663f44da9c55364b0b729938
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1572, "y": 447}, {"buttons": [], "duration_ms"; visual=unclear; refs: 82cd4bf6338445b8a87a6a0fc38da193
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1599, "y": 425}, {"buttons": [], "duration_ms"; visual=unclear; refs: 18aaaf72790446f8a4d3f6da1055abe1
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1598, "y": 410}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6a13a1ce34bc4903b49199dbe460ca59
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1595, "y": 410}, {"buttons": [], "duration_ms"; visual=unclear; refs: a814fe7f480b46c389757e0accce62a0
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1595, "y": 410}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 251.0s; refs: 74b7be0ddc5248939d1703fe7ee59a2c, 9de517a61cec471086b893ee05475726
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 410}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8d75b56c7ed24af0aef13942071f6658
- **251.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 410}, {"buttons": [], "duration_ms"; visual=unclear; repeated 8 times through 255.2s; refs: 755c58c17bb14a9c9b48301585a5511d, 674337bcf39c41efb1fda46401a5b79a, 1f78d4b555714d5a955359c2959dc828, +5 trace refs
- **256.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1506, "y": 457}, {"buttons": [], "duration_ms"; visual=unclear; refs: 845ea7b7796245d1bc5feef8ac3ea666
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1312, "y": 519}, {"buttons": [], "duration_ms"; visual=unclear; refs: d2aa34e7f3be4248aaedf8250d3e3e59
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1308, "y": 520}, {"buttons": ["left"], "durati; visual=unclear; refs: 204aee51427b4456bcfc321e606a5181
- **257.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1291, 524], "release_at_end": false, "sta; refs: c55538e8c0324943b9feb2a2ac5290cc
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1362, "y": 491}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36d990c7bc8848ddb3942b001a4c910f
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1522, "y": 387}, {"buttons": [], "duration_ms"; visual=unclear; refs: 340e58ba37154d0295bb260d7303f39d
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1586, "y": 373}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2cf22f53532f4ef2821d1876f9ad2336
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1590, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 663e9b9044b34385b4d21c3b3d94c94a
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: a70eac100e434b7cb0fd11a72f278eb7
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 260.2s; refs: 6b82ed4708734a81a09445e2bb964274, 7ca69651dca54ba3ab1891661d1a66ae, 6065039f78bc4979a40283a7900f04e4
- **260.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6d9404fbb7384128bcadf8cfcc61f4a5
- **261.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1589, 377], "release_at_end": false, "sta; refs: 109d3789b1a847d1b54156bfc11becba
- **261.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 47950979aa5145c68aa50471870539a0
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1589, "y": 377}, {"buttons": [], "duratio; visual=unclear; repeated 2 times through 262.4s; refs: 99845e4fcbc14ac6b32f44dfaa90441f, ea50566d98d3406797affb1222cbda65
- **262.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46992b4c164e4ea293a639765afc0202
- **262.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e591c86b747a4400ac353dea14f50876
- **262.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c9d1e018cc4492a9c2a61bb303d0ae5
- **262.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7765ae53a97b47918e03e41c2b9bf9af
- **263.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": ["left"], "durati; visual=unclear; refs: 830448644ba24956b742de6d1c6cb1bc
- **263.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1589, 377], "release_at_end": false, "sta; refs: 234c1f73c7db463e84081dad75a512aa
- **263.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; repeated 5 times through 265.2s; refs: 4f46a476cc714e2d9ff029c376c93a1a, 432d49b216964fe3b9ed4aca9fdcecd0, a072f3347df943689e7af7c114d0a486, +2 trace refs
- **265.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 84edfc7484b24045a3f07bcc7829a37f
- **266.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1589, 377], "release_at_end": false, "sta; refs: 75d3930c2d9a4700bfe31e2f56cdee92
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5320; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": ["left"], "; visual=unclear; refs: 7d051ff62dab4a4ea7324ca32f0954f5
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 36066a478d9740f2808b1b7038bb2ed2
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 711af6c970684c12bebcf7f1b6a5ec0f
- **267.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1589, 377], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 444637609fad406a859c43b6a3dc52cc
- **267.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2b7ed8d726194b90b766b87ee8bcd832
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["alt"], "x": 1589, "y": 377}, {"buttons": [], "duratio; visual=unclear; refs: 484d5f7250b54293801aaaf31a1dc52c
- **268.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2cf7a80c769b42dfa03e2f87c8ecdb95
- **269.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1589, "y": 377}, {"buttons": [], "duratio; visual=unclear; refs: ab66468e713347ac881f2f3baff8ed70
- **269.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1589, 377], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 9dd397ee95974791b92153155423c7a3
- **269.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1589, "y": 377}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8c1a1be4be064d338f8725b628e34f82
- **270.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1540, "y": 439}, {"buttons": [], "duration_ms"; visual=unclear; refs: 126c0f746409489cb1e1f09d11b51579
- **270.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1511, "y": 501}, {"buttons": [], "duration_ms"; visual=unclear; refs: a7207e375af5403290001be6a0ea2ed6
- **270.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1518, "y": 500}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9f88d42eb2a24ef899dd963a56cd372c
- **271.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1518, "y": 500}, {"buttons": ["left"], "durati; visual=unclear; refs: c979f02d5abd417c928347b8fdd6e853
- **271.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1518, 500], "release_at_end": false, "sta; refs: 1c166d5d002049859b111a5ed06cc94b
- **271.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1504, "y": 500}, {"buttons": [], "duration_ms"; visual=unclear; refs: 54922d36a3ed4de697816fabe2ee4a7c
- **272.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 972, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: 691d825666154d8bb910b4e7f9764fcd
- **272.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 715, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 84b95c22dcfa4acdaf37271cd3cd0ebe
- **273.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1118, "y": 485}, {"buttons": [], "duration_ms"; visual=unclear; refs: 052f1122e60d4b198e21c67d73098865
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1317, "y": 477}, {"buttons": [], "duration_ms"; visual=unclear; refs: f9cc1d43b1494e1c91e6ab71a8b63f86
- **274.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1416, "y": 470}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5ad59551f93a4f68a3c575f7c1433062
- **274.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1430, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: d3b3da5e0e6f42c6ad857552c66bd9fb
- **274.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1433, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: ad99c048390a4ed1ba2e7f3fc60e173c
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["home"], "x": 1444, "y": 466}, {"buttons": [], "durati; visual=unclear; refs: bf6fe2f2dc0846c89b075f20719db59d
- **276.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1444, 466], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 7cfe5290ccc240298439039262983cdb
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; repeated 11 times through 280.2s; refs: 3715d00b3a0f4356b0080ddf6d263a1d, dc12dfb1ef124c2eb67e1d62ab4781bf, 4dfca52a0c474e87980075e28ef78a15, +8 trace refs
- **280.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: cc55e631617849ac927118eb00fc10e1
- **281.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1444, 466], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 7875163c219d4a6f9607c8d3c6fc946e
- **281.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8185da21c51c42e3b1d6e5b92fbe4a09
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["capslock"], "x": 1444, "y": 466}, {"buttons": [], "du; visual=unclear; refs: 35d928d1abb142b1b1dabb9d06e81151
- **281.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 16d079a2ca78406c89bfc4338dfea824
- **282.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5644; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["ctrl"], "x": 1444, "y": 466}, {"buttons": ["lef; visual=unclear; refs: 65214c418a634d71a5a12a1065b5bff2
- **282.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["Control"], "mouse_endpoint": [1444, 466], "release_at_end": fa; refs: 1143bfc11d734ee68f48b11acb104040
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; repeated 13 times through 287.4s; refs: e6a19061a44f428fb00ead09373f9f42, 1d0c36c988324284b212bad6fedd77c8, ded64d9f882f4ea09acf3ab095ca45e8, +10 trace refs
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8d56437e137e4fbabd601e63fd44e426
- **288.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [1444, 466], "release_at_end": false, "sta; refs: 4d4820834506419dae101c8f5219ea2c
- **288.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5776; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": ["left"], "; visual=unclear; refs: 0c3c383c37d94f1ab4f5ab49338dd91f
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": ["left"], "durati; visual=unclear; refs: da12397167ef46ea82e7ad15b0d24d24
- **289.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 19903c90271a4b0cb5503464dad9b038
- **290.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0b4215852bd840bbb52b7ba146ef90fe
- **291.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1d762bd62a2a46bf9e6061a10e5401b8
- **291.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 07367ae7c1524e15b3abdacd232e457c
- **291.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b097d6b6b63479486a47f65e90b5972
- **291.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7bd8e4a9397e48708eae702db16bd5fb
- **291.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": ["left"], "; visual=unclear; refs: 1822ab09c2984e03886acbf2422760c5
- **292.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 41b39d089a62402da671d6900c269e71
- **292.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: f779b8e17725458fbe0a0c4f9d05e9b6
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5860; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": ["left"], "; visual=unclear; refs: 8b609fc6a38b41b091c9f25f84ec1f6a
- **293.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5876; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": ["left"], "; visual=unclear; refs: 8d3872a2047042ad89a9b526c59a08a4
- **295.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1444, "y": 466}, {"buttons": [], "duratio; visual=unclear; refs: 5b2fb6e636a94f4fb13e42e0a2d913b7
- **295.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1444, 466], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: 56be1671a3a240aca3b164052cb7ed55
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; repeated 6 times through 297.2s; refs: 43ae3a0126ca425f8ae74dde8af99c8e, 068ac6a4e74a4a2aa86fc72411c2c71e, 5c2eb7cc57434a2688a2e7b105438cc2, +3 trace refs
- **297.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; refs: 77cbb706748b4ab180b4a60843913ca4
- **298.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [1444, 466], "release_at_end": false, "steps": [{"buttons": [], "duration_m; refs: d3aa4d3d2bc54b7aa235d0526d8000b2
- **298.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: da62368ab5794bb8985f3dad2ecd0c28
- **298.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 1444, "y": 466}, {"buttons": [], "duratio; visual=unclear; refs: 2342db9144fc4bb095af38b5c331793b
- **298.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8659eec1f59d4217809731a8b982f7d5
- **298.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 1444, "y": 466}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 299.4s; refs: 0707bda990cb40f18b5928bcf527873a, b78107ea705b4db1b77e143bab586310, 3820c714ccfb4b88b7171a809c989f41
- **403.45s | G4** Inputs released during interruption; refs: ebc5ae7467b9407aac02663627db081e

### cavebots — lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: 8a1c10da23a2451cb06a3bf1df626f7f
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 14 times through 5.6s; refs: c5686a1c1fc44a45a03917fd6ad84b72, 11b351c6827042968b7e4257a62db1ab, bce97def1d4e408facddce4a4ae1cb14, +11 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9fa6d921b45044129d25a099a24117d8
- **3.20s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:64; state="active"; refs: 96b0b2343cff481b927fd5a4f478108d
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1ef1dac81914d7290d573dffb38e2e0
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 276}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3c66e86cde824494a8ff84366a8faaac
- **8.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: c7deba50015c4b779495d113e479e54e
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b80ddc5dfc04068b59484f01e4d9b51
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 315}, {"buttons": [], "duration_ms":; visual=unclear; refs: f53912f428d044d797cc62c5ff093e9d
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29e49ad644d64696987f43ccab3f8b68
- **10.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 791, "y": 332}, {"buttons": [], "duration_ms":; visual=unclear; refs: 69086ecb02f84b338f43ef76a6397997
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79c4e2151ae24489ad1738b14a85c232
- **11.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 341}, {"buttons": [], "duration_ms":; visual=unclear; refs: e558a8aa83694f838af837306a79c9ea
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 343}, {"buttons": [], "duration_ms":; visual=unclear; refs: ace28980b1404e58ba2b7f99404da229
- **12.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 353}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1f428e10dd2420198432afda8e3a874
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 361}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c2db6dc1f6e454ca515d16ec5e0d132
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 366}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4507a42077be48fdb8c7a050d18f1bdb
- **13.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 811, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: a8595640af43424092bb2c343ba43bcf
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 991, "y": 301}, {"buttons": [], "duration_ms":; visual=unclear; refs: aba401912c7f4f21b2212d59c3724c48
- **15.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 975, "y": 327}, {"buttons": [], "duration_ms":; visual=unclear; refs: c90408b3502f418bafc20e2d3939be70
- **15.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 969, "y": 328}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17125ac5029c41398a052d0d4e326ffe
- **16.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 963, "y": 329}, {"buttons": [], "duration_ms":; visual=unclear; refs: c0fd09729d75482ba7d859917a4e793a
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 969, "y": 328}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1a549e53ea24f26850ecdc6346ebfea
- **17.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 969, "y": 328}, {"buttons": [], "duration_ms":; visual=unclear; refs: 62373d5723984a988c889a8a9207b885
- **18.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 965, "y": 340}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a5858f03563406e8aeaeff50dd94ff2
- **18.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 941, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: 793b171611324d02a4a89f27d48a7e76
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 941, "y": 359}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28d437315d974141bf847e6a2e0ba7f3
- **19.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [941, 359], "release_at_end": false, "star; refs: c6b005f111e04d9a93eaf4075ea1ef11
- **19.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c39761b960ee4307b45bf8ce72e99460
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:396; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 941, "y": 365}, {"buttons": ["left"], "d; visual=unclear; refs: 554e5670f00040d58c398588bc2c6f6f
- **20.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 414870158f1a44fe839bf64a95ac9be5
- **20.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 709c6ae14c58484982c8a5971fa5b470
- **20.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 936, "y": 373}, {"buttons": ["left"], "d; visual=unclear; refs: 36678f0fd5dc4c31b44b75a22e19d51c
- **20.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65e9545248d04a04b9a9fccfb885da2a
- **21.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6741311b014c49ef90655b1ba57c70be
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 921, "y": 392}, {"buttons": ["left"], "d; visual=unclear; refs: eb81c62011744ca6ba43c45b2eebbe1c
- **21.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b4863ec3ac648aaae03970ffdf7611b
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 920, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 434067220fea4675bfdb7f43e6f1e5e0
- **21.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 920, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: e72b1205845e481b8b6051166b8bab22
- **22.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 120472733fb449e691cc25050ea31697
- **23.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 920, "y": 393}, {"buttons": ["left"], "d; visual=unclear; repeated 4 times through 24.6s; refs: 07d7ff4747a44d96b973b7d8e23f2c09, 88509f95e9d24204aba6e4467d6ad3ed, bd79dda43804473dbdf95666ee1b5f4b, +1 trace refs
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c090b885540940069e315f06c8408ab7
- **24.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 01a5c448b0884dc69d83576495b94ec4
- **24.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 255e4e9584e14f379833308a28ac58d2
- **24.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 64406458a7c64b7e8e770385a3a31666
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 57fd4b640e3a4978901c03c75290da82
- **25.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a6e14e30e80e4f54b4746e2f64a8774a
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 912, "y": 405}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5c967730bfc4f04a9b0bb8dafa82cec
- **26.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 13dc36f280a9402ebf4e34461a0375fe
- **26.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 908, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0991a3310bef44fa89c8bd718e005034
- **26.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: f57bc17200e64e59a9e207dfebcc3a3f
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 903, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6dba1219dece46fe837065b775fcd652
- **28.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72c74f9457504d459452b73ae5cf78da
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 896, "y": 421}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24964e3656ae4ec798674dcbe1197ba6
- **28.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: f0d6b2603bde4be1b75709ca0ffe2c8a
- **29.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: e9c2507b19884a7baffa01e963b76e1b
- **30.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c4bd2aab0354bd3bc1e23f7eff2409c
- **30.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [892, 426], "release_at_end": false, "star; refs: 4208e6bda66146638d2488eb7d746dfb
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:604; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": ["left"], "d; visual=unclear; repeated 3 times through 31.0s; refs: ed4a0450d3ee42e7b2aa1e398142a8ee, 3489e440e7ec4cbb8d5e92ca7e4d2dc7, e5e43331d38b4f3185a44401f00c5b8a
- **31.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 57ae0a18041641c2806c75029d264eb3
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": ["left"], "d; visual=unclear; refs: 3bc9815cafab4f56b4913af8de04b3ec
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83c0eae84f714aafa8b03f21028da804
- **32.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 892, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff28ee8cc66143ad8f4ad9b40bf0d17a
- **33.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 872, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: b41f6aed46554c8a9b27218ace2cb394
- **33.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 872, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 191f7271a4b84663b5a792209e4352c4
- **34.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 873, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f2cbe322fad44fb8ab5ebc971f95dbd
- **34.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c542ece37974b8d8daab106ad6d4fb0
- **35.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 871, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7758a864bd6a40feb34d220f7832559b
- **35.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [871, 451], "release_at_end": false, "star; refs: eb16866e7e0f487abe313821ee5d3978
- **35.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 28c94c881e78456eb39959e64e4f96b3
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:716; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 871, "y": 451}, {"buttons": ["left"], "d; visual=unclear; refs: ebabae0ce15141febd0f2272dd228132
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b043c2e0118421c8e1fe89f84440ad1
- **36.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 966a1bb1e74b4e5f9e18b3a5f5910a82
- **36.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:728; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 853, "y": 462}, {"buttons": [], "duratio; visual=unclear; refs: 9ee424a8fc3f4638a63b955fea3a470c
- **36.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9a10eadae04744f6b8687db402110931
- **36.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12d1d98dcff646c1b9f83277d3633b0f
- **37.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4783e820ecc44e02b5c7bc861790b19e
- **37.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: a42dc560908d4da0b94cc0ba435df980
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86cd8fe9633e4d3f87c600a45284f8ce
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56ecc6b4cb604516ad9d0af1a542207a
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28b828144deb413685d384a1507c18d1
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 216d7855ae6f4e4d899892170faf0731
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:816; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 806, "y": 466}, {"buttons": ["left"], "d; visual=unclear; refs: eb98e3aed2c547ac94aef09c49f32b4e
- **41.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [806, 466], "release_at_end": false, "star; refs: 82d043fcbfc24333973558d1cb9c4cca
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c70ba84ac054495ad3b74092abfb270
- **42.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: 543fe6729da4409f8f4dc246a64a2f06
- **43.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 458}, {"buttons": [], "duration_ms":; visual=unclear; refs: d55bcea839c24f4b85327f73d146eebe
- **43.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 839, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b763a671ec1485fb1ef8bbf96eb7e46
- **44.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: e5abc930aa8d423890fa09d1ea2c2888
- **44.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 06f79cedb68a4e2b9e632b7a877656ea
- **45.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:904; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": ["left"], "d; visual=unclear; repeated 4 times through 47.0s; refs: dd28b2eda2c4494fb7a66b195a30227c, 0c98a954128940de89dd254605c13375, 0ef6cd0cf711423589cac2b0a3f664d3, +1 trace refs
- **45.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [843, 455], "release_at_end": false, "star; refs: c942ab1ad3cd4a69a66d8165000296f3
- **45.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9d5b49c6ae214a2f87b644f99c452d30
- **46.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4dfc8c7c39f4c0caa4460d16fc848e5
- **46.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 80097c297c2043cf9874fa622663a53d
- **46.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a9feed91ce2840b98839f5484f58a6b3
- **47.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0088f1b9591846a488137b4a34469bf8
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d6fdf2c9d4f84767bdab3e3e2cbbb50d
- **47.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f464094a97b047eb881b22ccf0962186
- **47.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:952; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": ["left"], "d; visual=unclear; refs: 7563f77977a04869b08745ada9f8a435
- **47.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a40284e04896432eb2f0180564bd7489
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": ["right"], ; visual=unclear; refs: fe28cd3152844c97b0a19438b6b47dd9
- **49.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [843, 455], "release_at_end": false, "sta; refs: 8da756b1b2eb4fb5b42e643f3d1715c0
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 53.6s; refs: 670facd25709456faa0c1e39cac43b9a, e1dcf0fb333d4269a95cafdbc930ac46, 28beaf268730424e9ac2ba25292ddb0a, +9 trace refs
- **55.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1100; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": ["left"], "d; visual=unclear; repeated 3 times through 56.2s; refs: e4977aa6cf2f49949c17f16d2b49eab2, 65dcd7499e424876a8f00ac4c47d7c1f, 4453d2cea22f44efac8324f3deaef918
- **55.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [843, 455], "release_at_end": false, "star; refs: a67f934a34d6487aa833b427db603f50
- **56.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1707c34a6a624dec88e726f69cb157e4
- **56.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c040dad164d441f5b45fba2f9a8901a8
- **56.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 423cedc86faa4a7b922e5d4aae4df8e9
- **56.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1136; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": ["left"], "d; visual=unclear; refs: 1657f64aa1254197a5bf1f9558af27f9
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b219dbbb516845b9938df883670485c2
- **57.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 60.6s; refs: ea8614f1ba4b454f8bda796a7d1d58ae, be66ff78a0ce41a0984955f60d3c823b, e1497525244348b98fc7af4574074db1, +7 trace refs
- **61.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c433a7f558d4d04a0d402359e2db35b
- **62.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 008bfdaab7a74c0b9492e4f786aa4424
- **62.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8795f0ce7dd74f0994b04db8b262ab5d
- **63.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18a1d1e226454a83b01e68f8e1349df4
- **63.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cc5638f19f14451ac4b4554e0f43838
- **64.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [852, 457], "release_at_end": false, "star; refs: 4217782b8524466cbfdd7ef11ad76da8
- **64.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ea66a4b5719d4bcda12411f72ae6ca83
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1288; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 852, "y": 457}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 65.0s; refs: 897536cb9cde4d6ead553c8941701fb0, 6322d1cd580b4d4ba651538e395737ec
- **64.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 953806c547da45eda9ab72b7d481f9d5
- **65.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 12c3baf6613b4335b1b8081c8c7729e5
- **65.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f11e67ab6e754ffd853cb04c0814308d
- **65.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7b4d1e2d3624451aa3c3f45854cdc2ca
- **65.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1312; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 852, "y": 457}, {"buttons": ["left"], "d; visual=unclear; refs: a214360808b54ff08b65c6a5ec88b2f7
- **65.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe475106dbf245d38333bd3a30259a77
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3d70151c40943c5b1d0405543998092
- **66.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1332; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66fe9b7e58624c3f855f98f4b3702d94
- **66.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 488989081fe048eaac793e1fbf86cb7f
- **67.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1fbddb14ae8b4fafb101ecb56186ca28
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7af3f07bd30f4ef1a9e6325c8ce0e10b
- **69.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1384; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 850, "y": 457}, {"buttons": ["left"], "d; visual=unclear; repeated 4 times through 71.0s; refs: 5ad5bed026864894b4e7f7ce311a8040, a20fcf5ce49d4b38a8dd234394313c79, ea34804112ad4af5abffb54af92c0aba, +1 trace refs
- **69.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [850, 457], "release_at_end": false, "star; refs: 52a24aa23c0d48b688f99b962aaae101
- **69.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5389b66b2c594a90830cb8b6b8280b17
- **70.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a2b616d8f0f4834a977da8408c9fef7
- **70.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9a47e04a7624478b8936409e30df288c
- **70.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f84edbe4226c44e9831aadf13433026f
- **71.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 92299ee1561b4ead9f46b79e954befc6
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b3f97d8cd3704032964a07e98f94381b
- **71.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5e224fa2a6d542dd993f52dc8b31d5fb
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1432; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 850, "y": 457}, {"buttons": ["left"], "d; visual=unclear; refs: c62de36905114f15bcbe183fa2a643b1
- **71.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ba962d5082141d48df0091b7bab93eb
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 73.4s; refs: c8b21fab832242df85e577c7ca535a34, 9dfbc186c99c484cade01e6198742186, 354df23fec914c658eed7f608d19df71, +2 trace refs
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 347e7ec26a2644af942e0f7784c36075
- **75.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 75.8s; refs: 7ad0d2ca349c4074a41697a671cf931f, 914c89b620044cf183cb08921e122929, f64f1a7d814b4b9e9d44fb7a0d961025
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 78.0s; refs: 877ea8cb76fa41e79060c6ce4e93ec3a, 16527829cfbb4a1bb06f4bef8e7216da
- **77.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [852, 461], "release_at_end": false, "star; refs: a1c29b73e571477e8cf1defda72220c5
- **78.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2dd81d740fe24a5fa827e23cea83f44e
- **78.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71e775308cd14deea8657d503adc7955
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": ["left"], "d; visual=unclear; refs: 2d2d4cc40dc5498f88222122bccc32ee
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: db78fac68f9547578265a387ba57b0b5
- **79.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9bcd285843f49d8b71debedb7f070fc
- **79.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: df9926572f274c858db2377575aec625
- **79.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1596; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 852, "y": 461}, {"buttons": ["right"], ; visual=unclear; repeated 8 times through 83.8s; refs: 298413653887431c997806c769f818bc, 29c2f7af863b426db43ee032e535fd83, e620581e096f482f99074b9b2e68802f, +5 trace refs
- **80.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a11fead814040fa9694841e06cd6c32
- **80.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 571686390505406abcf19a7480893ab6
- **80.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c97c5df83134830aa970d6e7d2e79d9
- **81.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b24686cdc02f41dc94363d53ddf10d66
- **81.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e10bc3c7cc9545d1abe0174eb4a3890d
- **82.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ee31dfd37c95496fac88ca87f8b5999e
- **82.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ede4372e253b4880a99e76c4d687f704
- **82.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b709a0f817c44b27b6777bafcc934e1c
- **82.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c72708ad3b94d38afbf22cc7bce3c83
- **83.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: af428edb371148239543516d51e6001f
- **83.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e858d84daccb4276b75a743a2a13597a
- **83.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a49af4f181f1483e9463137e432d66e7
- **84.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a25ec245a404933b896b9a68fd7dde8
- **84.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ce2337b822ab4d12a2a4a272612c47d2
- **84.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1688; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 853, "y": 459}, {"buttons": ["right"], ; visual=unclear; refs: 9c4e1027aa4141fba26f469ba0f4d7f7
- **84.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd046a853fb04b228f3089916d1f2d04
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; refs: 02ec61e444844bcdaef16914b93f8799
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 86.4s; refs: 5f70fa2c4fc84917814c7376ae976f67, a11c7e95c0cc4b6298d499c0ef63ccb0, 865a871be0214c92aa44050480570a2a
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1744; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 858, "y": 451}, {"buttons": ["right"], ; visual=unclear; refs: b431c6190e904c80b66b7e0135c6f2f4
- **87.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [858, 451], "release_at_end": false, "sta; refs: 19fef31a7b154e48adcc9f15470b655f
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 451}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 88.6s; refs: 6d776bad1ee8450f89fb51b3f0d5bac9, be4e150561ab4568a823c5311e1319eb, c22cc9bee8534e4c914e1ae9f056df49
- **88.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e40f350de1f4e27ac30270cb9a02639
- **89.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 452}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 90.8s; refs: 23216a17d15a468fb10e1c7dea14fc72, ff23ed6314b340ee9a135c0292b9e1f9, 2d119b9fb91e4e90876a58ad7c614212, +2 trace refs
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 862, "y": 447}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b7adf1b63364bd49b2230a7b0891df3
- **92.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 441}, {"buttons": [], "duration_ms":; visual=unclear; refs: 262484735a3b48969a454939f8f0725d
- **93.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 96d415f5ed8b445ab654e25b2e547ad3
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: b6d771ee72234cf9a9ab128080654189
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 95.0s; refs: fadf9cb025904a47952249919972f29f, 683f90096975434dbf7635e7d335ceef, a84e4742cb2c4634b4ca6069204c42b6
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f3bed4f49ff49618adb1be6aa7c460b
- **95.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [853, 438], "release_at_end": false, "star; refs: cc4d9d0c24604917b68ffbbb40690d7c
- **96.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0605c764103d488bac718d551969d50e
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1924; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 853, "y": 438}, {"buttons": ["left"], "d; visual=unclear; refs: 1df38e7776e44b52921bb8659ddcdb2c
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bf3a73172f7d491f9d4f4464d028bd65
- **96.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 438}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 96.8s; refs: 253511e62d5240c3b5170af3658578a4, ff7480089c634f1486ffe46957297062
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4e0098d7b08e4403aeeeacf51ce658fc
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f6abb6535674ecdbead738e79775d74
- **98.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 435}, {"buttons": [], "duration_ms":; visual=unclear; refs: f352fc8603af417e8d25915a475ba139
- **99.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 434}, {"buttons": [], "duration_ms":; visual=unclear; refs: d271903dba9c4e0182f7e659bf6458d6
- **100.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 439}, {"buttons": [], "duration_ms":; visual=unclear; refs: 25d2acb577a04fedb1efd186ec98598c
- **100.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: a6b41d2aa4bc4ddea0259acbba00468e
- **100.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 446}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c8e4221cd4e4ce5bdf54c5211ffb9aa
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9000532d807a45d18118bfbbc809131e
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 862, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 235af8ec0e0241f883caec6caa06ba3f
- **102.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0b4c08a95eee494c8b95e9e8c6b6ce98
- **102.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 861, "y": 453}, {"buttons": [], "duration_ms":; visual=unclear; refs: 071c1bb00e0749499079e381034153c7
- **103.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 454}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3fb34e7aa7b748e9b29c6c244e792fde
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 456}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58774a5c372a467985e0a35b21434516
- **104.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86ae0cecb1ab4fef8f2ca7bc5f885c7a
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6bdbf160c6094920958fba62a127d1ba
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: f3cd4dae32dc4328984f8185dd0d7d3c
- **105.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00894e7c6dd549ceb905cfdd0d8a10c5
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 855, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 107.2s; refs: 9afd05bf5b76451ea84f19aedb800687, 68a3d0b99eca448696f6ab97edfb271c
- **107.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 572b2640b1c6448ca7bbff0d0d0d6f9f
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 848, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: 024d736964b74eb38da0037dfd01b4fc
- **109.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bae43563307484ca5e65f1953db209c
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1804218890df44e4a1d84022381e79b3
- **109.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 472}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c16976cb7cc42a68c4c883ee3a95246
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 844, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d7f1f5bae3e433983f416c4d0c7715e
- **110.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7fac794c5ea94efd9994ef68859aa85a
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 859, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: b194949b86c845a690810aa58b3b5c18
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37e085ff28df4861b35105c64ec4020b
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 862, "y": 455}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29c81dd799e64c409bb9942f1bbebd95
- **113.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 449}, {"buttons": [], "duration_ms":; visual=unclear; refs: 26a3ff6629184176990f1b7db0039355
- **113.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 824, "y": 431}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2b76f2b1efa41c5b682157f714df074
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 554, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6b84688e393241b8b8597eef739359c2
- **115.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 492, "y": 291}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82bc1a90872b4e80994516d6183d58df
- **115.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 566, "y": 323}, {"buttons": [], "duration_ms":; visual=unclear; refs: 55d4ad2e07ab4c108d897bca5ac61d3b
- **116.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 347}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ed23768f0ca44bd8d4f31c3abe36b1f
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 568, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: da6525bcfbf1416382e57e4e09c5ca58
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 537, "y": 364}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5db72e1294a74769b2ebbcc419f141ba
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 512, "y": 386}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a8c18d4f1374ab58366bad2f982669f
- **117.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7ea905a4544643b5b49b0478a767b890
- **118.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 515, "y": 368}, {"buttons": [], "duration_ms":; visual=unclear; refs: 809dc3d804284a2cacf981ad717973c6
- **118.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 546, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17f0473483ac40aea6558a5322e106ad
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 538, "y": 380}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd79c21a5df04e9598bab5768f017c73
- **119.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 526, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b5851ac65894933b5d392e6b61c72f0
- **120.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 521, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7ab19b06f934bfa87d2a3309bff0b70
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 516, "y": 394}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4111882a12114b959dfe9a2525f648f4
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 506, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: b44fd0d0eb3c403abcb8c29a49df836f
- **122.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 506, "y": 419}, {"buttons": ["left"], "duratio; visual=unclear; refs: 523b3c07e78d49c38d56e6e2bf80843b
- **122.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [506, 419], "release_at_end": false, "star; refs: 93964c08a02b4fe9bc5b98a878dee631
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 510, "y": 415}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59a0e0ae7c214e9797482edacf055329
- **123.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 510, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15d8d4bdd8994de4bc5aa4c46613a8e4
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 510, "y": 445}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d086c5fc39645bfaca4d7ba2425148e
- **124.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 510, "y": 445}, {"buttons": ["left"], "duratio; visual=unclear; refs: 4e351c36666248e589bc0f3262119f6f
- **124.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [510, 445], "release_at_end": false, "star; refs: b63674ac47a2454aba24d85d11faf9b3
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 504, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57bba657c6c94a77a22863ef7450460b
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 450, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea3fd141aafd4950a73dfd2b74b4ce29
- **125.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 478, "y": 416}, {"buttons": [], "duration_ms":; visual=unclear; refs: af620b6c938d4a008112c2c3be95fb70
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 484, "y": 417}, {"buttons": [], "duration_ms":; visual=unclear; refs: e342269de6b4472f9c40847a095aed02
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 89be6abbaccc4694a1f7b6cc50cab30a
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: ae67247478f84afeb087e558c78b5dc8
- **127.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 422}, {"buttons": [], "duration_ms":; visual=unclear; refs: c06e69e58db74797964d45b2fa40e0e4
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 420}, {"buttons": [], "duration_ms":; visual=unclear; refs: 95b94d45a23f410791cc24d24fd0c9e8
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 498, "y": 443}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9575459166e34c449f1d5634c53d4593
- **128.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: f67f4205d434453393a0e627d633ae18
- **129.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 527, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f12f8eb05af4990b93b77f2e2a846e8
- **129.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 318554a4211c4fb59581944cc1e85c40
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 514, "y": 462}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f36ccdd4745430b881ea3ffd1922ed3
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 490, "y": 460}, {"buttons": [], "duration_ms":; visual=unclear; refs: e124de46da864c6399dfa31dc641ae9a
- **131.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 466}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4fe7c109d3546c38ad6ccc02e1ca9c7
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 515, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff606dcff2d044e98bb3cd0ee5f43edb
- **132.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 484, "y": 468}, {"buttons": [], "duration_ms":; visual=unclear; refs: bec7c52cd0c643dd959cec61175af9d6
- **132.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 494, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: b743f6f621d34be3a706001c630b8fd8
- **132.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 509, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bbf90ee70fb4a72a15aeaacc5383d0a
- **133.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4873723e82124ca995d2e8c5fb9b381a
- **133.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1a99849243b4386abded759b4af31a6
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf08e9c3f2d84f509e4029d5283711d1
- **135.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 527, "y": 470}, {"buttons": ["left"], "d; visual=unclear; refs: b3b71bdaf4d3471780d131966d8982d7
- **135.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [527, 470], "release_at_end": false, "star; refs: c98ac2f2725d4e5aa57e0ce432af1024
- **135.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 527, "y": 470}, {"buttons": [], "duration_ms":; visual=unclear; refs: 686a26dd0ed14fb4834dfc9b128c7388
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 512, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64b25bfcb45247aa82212b5953d51134
- **136.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 482, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c61397df3df4cd9b3080f70b5c02e71
- **136.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 481, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c2bfaa037484abe9ef62b7120393c3e
- **137.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 496, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4b1e0601f722402a8b1c1d95717b71f2
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 507, "y": 471}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7eca7ae66ab4e508076080401d08a0f
- **138.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 509, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: a13775ebb5ed481da9f3b13507c9b2f3
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 509, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 138.8s; refs: a17f04160f7f414492bf819c85b0ff17, 6c7189c3bbfd40e69d71aa4c7a4e7de1
- **139.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 465}, {"buttons": [], "duration_ms":; visual=unclear; refs: f8ec45b474474c66ab9f088340a71340
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 499, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f4cfc3954a94e998b3ae46c9de78a22
- **140.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 519, "y": 479}, {"buttons": [], "duration_ms":; visual=unclear; refs: d796ab23011141889392911f70c75bd8
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45291d5921dd405496e64f6e8f627b23
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "dur; visual=unclear; refs: 056955cf42744003a92e095d6387e7a1
- **142.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 469], "release_at_end": false, "start_; refs: 1d5c92988448473f8f46eb93459ead56
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2852; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": [], "duration_; visual=unclear; repeated 2 times through 143.0s; refs: 9cb245a9ed804789b6d568d5a03e6278, 4cfb446f6ab24e16a864a72684f4c5bf
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: eb27f56d985e48be83be1e3e75c9af4e
- **144.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a6fa00fce44040f4b58c7a0922a38758
- **144.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "dur; visual=unclear; refs: 690ad2275d1c45759bfa5b9be5b30fb5
- **144.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 323dfc2a7ed445819e3df54f58ba4052
- **144.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2888; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": [], "duration_; visual=unclear; refs: dbb2efe3b73c47e8bc2073847e156794
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2896; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "dur; visual=unclear; refs: 92683bf618974cc6be852dfb58b2f88b
- **145.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "duration_; visual=unclear; refs: 9d806e4ae2ba4560bda3d4629908acd1
- **146.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "duration_; visual=unclear; refs: 138b1e15299141c789351ec01895dfa3
- **146.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1894db596ab84892a110fa8a0ae789c1
- **146.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2936; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "dur; visual=unclear; refs: d9c61f0ce5a54d49aa39afe8d20c020b
- **147.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 949f2c4b83ab4293b8477a94fdb4bb6a
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2940; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": ["left"], "dur; visual=unclear; refs: 7e4b85418c254f8e8504d76907e9f7b0
- **147.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 469}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d5ac37cfc9d74e5db7edc78d711a004e
- **148.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 30bc24032877451cad81051d915894f1
- **148.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2964; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 470}, {"buttons": [], "duration_; visual=unclear; refs: a3d81505cc134fd7b60a8f13ef5a7be9
- **148.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49ca2c14024e413abe80712bd428946c
- **148.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 470}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 6c21ae6aee9f4adbb67af8b4dc16780c
- **149.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 06d900a2f58747f1b4a321c802b06405
- **150.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3004; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 470}, {"buttons": [], "duration_; visual=unclear; refs: 75288e18e36b45e88fd73fbc27fea0c2
- **150.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19449b0fb7604eceab83c153693c5305
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 470}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 54cc02c97b1e43f8be0ffd86bae88e95
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 470}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 12 times through 155.2s; refs: 54892a5eb3024f8db2fc5a4085e83422, 113343cdc918436b8b9348a9b9cb89c9, d43c3ea025fc4b2c9571aaebebc3bf61, +9 trace refs
- **156.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 12, "y": 468}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 2b7337fac3d240e9b193e7f05e3be218
- **156.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 36, "y": 470}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 9b2d974c7eca49248d637bcec7d9b81f
- **157.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 4, "y": 489}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: f90dd007e20349aaa59e321055328c3a
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 2, "y": 489}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: d4ca8af7908c47ac87f6b2db901ccb72
- **158.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 20, "y": 493}, {"buttons": [], "duration_ms": ; visual=unclear; refs: b3c2a9312fcc495393e1f68a733c4cc3
- **158.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 495}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: abd6aa67bf104cb1863d4d0198bccbc1
- **159.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 495}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: a37bfc1dcb7448138594e73e8bf04776
- **159.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 495], "release_at_end": false, "start_; refs: 17b0ccae74954f55b66ace81aad50fe5
- **159.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dea776515dbf4c18a0040db5af7d91f9
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3196; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 495}, {"buttons": ["left"], "dur; visual=unclear; repeated 7 times through 163.0s; refs: 2a5e75917f50469e9fca578b8a8b6dcc, bc903a25766a46058b5676c3bf94369b, 11db3bf2a01841869d1483c485e505b3, +4 trace refs
- **160.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 295b1164b0464344a33c87441829041c
- **160.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 957a18a4003e40a2ae7e9b446937880d
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f85a6cf3dd140f0abe901a154d4e2a6
- **161.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 17ae672cf08642e8bc540a97fc397ed3
- **161.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c8a30d30092342c0ba02683d38362053
- **161.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0d603a38f8444cbf9064dee6941e5757
- **161.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a0f8375e30048799307a7af68c0c116
- **162.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4fb1638d3e9b427fa5429d919b8a9e2e
- **162.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eed8fbdbbb504673a8f36cf61dc4ccde
- **162.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b95a41ecb59e447198d81ffba1bda855
- **163.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62e69d772bb34c5284d9968b12609a59
- **163.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a5a7faf3c7c248aeb353b5b5eb4f5414
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 510}, {"buttons": ["left"], "dur; visual=unclear; refs: 513e580b1546477f95c42984ec452dd5
- **164.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8be07d0f49a1440b9cf64e8a5b630ecc
- **165.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e8a18232395f460faec303d36dde365a
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3304; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 515}, {"buttons": ["left"], "dur; visual=unclear; refs: 14ac541dc5d840fd8128eb4f11befe51
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de1cec0b71104b45ad77a455f17e3a19
- **165.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 920bf566ec19481d9504a6f52cd60b96
- **165.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3316; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 66, "y": 495}, {"buttons": ["left"], "du; visual=unclear; refs: 28a78b53d08e472fa25c0615dd1288d6
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0af9e5ba217b451b90957f9330399732
- **166.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a1642cc8df89490e8fff0cf1739d9018
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3328; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 97, "y": 477}, {"buttons": ["left"], "du; visual=unclear; refs: 1628ac5ba43b402d9903dd681a24e194
- **166.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 380f608b2ff542d48675934a6022c428
- **167.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c77f6f3a4a3748b79b718505eadf415d
- **167.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3340; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 115, "y": 458}, {"buttons": ["left"], "d; visual=unclear; refs: 482947a36d5f434a9ff8fb39ccfc63b6
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2586eea42a3a427c872a1fffd04bb1f9
- **167.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f4501f67934d45118bd367451b05e636
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3352; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 127, "y": 448}, {"buttons": ["left"], "d; visual=unclear; refs: 16c2217e8c6041039846bf8fb7bfd5f4
- **167.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9b59eb25108b4a879c3e3509460281fa
- **168.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e69726e1073845c4bbca55eae437a578
- **168.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3364; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 133, "y": 443}, {"buttons": ["left"], "d; visual=unclear; refs: 8ecb132d267940bf911cd60f963ba7d7
- **168.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c86afc68bb88401a96f08a88af05dc28
- **168.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5303c6ee62374cc180f20703fa439074
- **168.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3376; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 159, "y": 437}, {"buttons": ["left"], "d; visual=unclear; refs: aa9fca2af9b140589ad3ab78e40df909
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c910376fb01a412c94b3cfef5c6e969d
- **169.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3380; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 165, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: a50b632182584b9d9c14a66902009960
- **169.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4d3a04482d5a45929bfbecdb3f476536
- **169.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3396; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 165, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: 4df20a7c93674a48853c5f256da2fedc
- **170.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76b89f5016604a7d83ac82289bfaedc7
- **170.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a36a56c53e04453ab939aa457af37df7
- **170.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3408; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 170, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: fad1cb8fe863427cb37f42d3515f613c
- **170.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83fcdd65594d4af18ea142e651ac173c
- **171.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 80d63462f4184139aa2c5e69506f9e19
- **171.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 170, "y": 436}, {"buttons": ["left"], "d; visual=unclear; repeated 5 times through 174.2s; refs: 0ea98831c9ce4cbdb848f982ec9fc05c, c44bca02666c479da8d6d55c0651e0f3, 83e99ee41aac4f15afd8eedd368c3453, +2 trace refs
- **171.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64c1e066d30c42d79cf6310412647a9a
- **171.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e86fcf99308f4aa3862876d6c05ffcbf
- **171.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 99b57c0f55f74be39c0628415e45669f
- **172.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9ec18abd42814e0b808b19dea088a394
- **172.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 851b51509f0543bb8e5d183ae682989c
- **172.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5e4d566b6e614fcbbca9bb25fd397913
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1b51e7eed9f14b8e8d95b6fce8af9fff
- **174.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c2c06aed65c24da3a7e6dd58fc1cf35e
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d902039722b4debbd34ec9a3fd204ec
- **174.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0bacd42f63a341bea7f5d240fe38cbb1
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3496; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 171, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: a5a2ce9959cb452e9a4c0323ff326a43
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 935c43c2e11b4510a4197c090be74141
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3500; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 171, "y": 436}, {"buttons": ["left"], "d; visual=unclear; repeated 10 times through 180.2s; refs: 824d45cf5fb24b0f8002cb4615e3cda6, d04d361a5d6047da837cb1f0c68d1c47, 03d180490f224262a895b6bf359d946b, +7 trace refs
- **176.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f8f7194b4b064b4984a5e40ec82d107c
- **176.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 65c1d6d1b66940cdb292e273f1f0e786
- **176.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e71c274f6d1a4a768d9ae571c249f3c7
- **177.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40b8fe7f3fea4a77a6c5105d6c3cb561
- **177.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bf0a3fef04634405a4a1d907fbedb2b0
- **178.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 78909a29c3734d88abbddc9f43e59b2a
- **178.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c82aed1d859e4e2ea79f57a4f1d5cbc1
- **178.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e6aafddd9804b46b3edc08b74ad47e9
- **179.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fae45f46453c4f57a82db392b6f4b27a
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: adad426c42ac4c44bba46a8318ae9467
- **179.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 96759744117d4f06bb686b5fc006d153
- **179.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 448d595b1f424dad82b9c4efba34a01e
- **180.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1e22c5a13762466184b10e3046efd6a3
- **180.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dba95a8b0cb54a2abd3f1cdacc25473c
- **180.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c29f24c1826046428ae489380a8f1d1e
- **180.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3616; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 169, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: a962fca2b1914746a1a455db73406621
- **181.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 182cd48e161f4de2987b7146c8551838
- **181.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d3aca9065258481ab03fd3caa11b91af
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 143, "y": 437}, {"buttons": ["left"], "d; visual=unclear; refs: b6b33cdfe7fd4145ad928c183288fcc1
- **182.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5986ec2aa3fa47939c18b9432dfbc9b0
- **182.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 76a343057c20466fb989a2d8ee5da387
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3652; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 122, "y": 436}, {"buttons": ["left"], "d; visual=unclear; refs: 89a99841730e4bbcbcb4e4fd63aae30d
- **182.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 94f7333e0433420a9c8aa0e667b932e2
- **183.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cbf469e3331149529edfbd739e0ec5f2
- **183.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3664; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 117, "y": 430}, {"buttons": ["left"], "d; visual=unclear; refs: 227508aa8fd7438887ec6c3aca2da0e3
- **183.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fe21d06d42cd4eeb94e7260959021bc7
- **183.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 54c2639505b346ea860ac8b1a9d01f51
- **183.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3676; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 136, "y": 418}, {"buttons": ["left"], "d; visual=unclear; refs: 3db6d817bb0b4f8785023a91d20b1f8f
- **184.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 27f6a61bf1fe48f28c2e7eb138ebc41a
- **184.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 560bff2cc46344e89c39055fe3d2811b
- **184.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3688; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 162, "y": 416}, {"buttons": ["left"], "d; visual=unclear; refs: 01139818883c4b1ca05b60ce40e380ff
- **184.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97734c1e922a4d768ebd7c0c237a4ab3
- **185.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e7cccc8c630043749f3dac3637d742a0
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3700; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 184, "y": 406}, {"buttons": ["left"], "d; visual=unclear; refs: e005157781e0412e8dc974ea91821c10
- **185.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 737d928a146341b18590f2a5c238306d
- **185.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dfaf643cc7414e47a6eec964d956a313
- **185.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3712; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 179, "y": 390}, {"buttons": ["left"], "d; visual=unclear; refs: 9e49bbbb5b0f425db4e6fb98cb2d6b47
- **185.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44ef8eb1528d4146accc7c61518d44f0
- **186.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 359578827b2141b499f439c5162aed4c
- **186.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3724; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 154, "y": 385}, {"buttons": ["left"], "d; visual=unclear; refs: e9415f8f63be4b09a9baa9848ea3a066
- **186.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0ae387cdf6342ecbc1f6605a3caf172
- **186.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 62238df530284df8888aa636976d4a68
- **186.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3736; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 148, "y": 387}, {"buttons": ["left"], "d; visual=unclear; refs: 9ede26079ea1456c99ae1ceac857e24f
- **187.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ab0d3df81d3b458081ee75d0bb6b0ac6
- **187.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 148, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 51146a0e789744e59bee5205a0642ac5
- **187.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 148, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cd40cb23ad947c491792a338e1a96e4
- **187.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 148, "y": 407}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 188.6s; refs: 31f26a3a66854885a0a3805d57be8212, 2d8385f64b144142a03cd8a0647e873b, 9226e502818f483cb722db9261f2b15e
- **189.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 160, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: aef0ae1ad20f487bb375bce0c5fbcc6c
- **190.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 185, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: e557e7c6e3774a38a8172a460785c779
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d7dbb3d65d94902b8e268d3ce1ef386
- **191.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e65edf924444d49afb129c576ecf7ae
- **191.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 196, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cc2b652996b4040a7cbeaf647549df5
- **191.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 207, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: c814c7c8d6544e3085d7e1028ca9dc61
- **192.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 211, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: c608f4464fb149068053bf21652641c5
- **192.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 207, "y": 680}, {"buttons": [], "duration_ms":; visual=unclear; refs: f41755e7b9e543b3b72d201c72c3484b
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 217, "y": 729}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8c7368db5c5a44f99243cd62140211a4
- **194.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 223, "y": 755}, {"buttons": [], "duration_ms":; visual=unclear; refs: 435bc8c366bd4a6e9141437fa842718f
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 763}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2d5b7186da44253822cda7cd30791f3
- **194.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 217, "y": 771}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc9c81b97d1f4930b2d256fb215e8b3f
- **195.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 217, "y": 772}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7909b7bfc249406e98f44de4e9ff1fdc
- **195.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [217, 776], "release_at_end": false, "star; refs: 08f961fdc5f445d9943415277004f533
- **195.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3908; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 217, "y": 772}, {"buttons": ["left"], "d; visual=unclear; refs: 843dca0ac30d48dbbad6ad8400a0fb45
- **196.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3928; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 772}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c0f5da1b7ad41108d403eaf8fa55e8f
- **196.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 209, "y": 767}, {"buttons": [], "duration_ms":; visual=unclear; refs: be2e31d756974e15a5cfb0f961f4492b
- **197.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 221, "y": 758}, {"buttons": [], "duration_ms":; visual=unclear; refs: 54e3fa79797f4167aeb0d02784a42fa2
- **197.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 206, "y": 732}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61f307e7b43741c49da020333d52960c
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 220, "y": 737}, {"buttons": [], "duration_ms":; visual=unclear; refs: 353de79291574eecbff0eeb3a1f0eddf
- **198.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 232, "y": 747}, {"buttons": [], "duration_ms":; visual=unclear; refs: e3dfe08d5c3f43c7aca91cda49d0adff
- **198.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 749}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1a13192598604aaa9a6839e26aa77859
- **199.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 213, "y": 745}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2aa484a3db9541dfb235da2ea9f9147d
- **200.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 213, "y": 745}, {"buttons": ["left"], "d; visual=unclear; refs: 6a0813955f214bbca6f88e6761887e71
- **200.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [213, 745], "release_at_end": false, "star; refs: b983945f4920401b8ca79926cc6996d9
- **200.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 214, "y": 746}, {"buttons": [], "duration_ms":; visual=unclear; refs: d45ab91ca83b4e92a550267f8341dae5
- **200.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; refs: 927ab26f1f1b438ca9524dc4f00f112d
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 751}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 201.4s; refs: 05e53c110d4248d4a3473d523f6526d8, 0a50cb0ffeff462ea118a39a7f33bbd7
- **201.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 214, "y": 761}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7927674a4e6b47e794881b257fc3c2aa
- **203.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4072; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 206, "y": 849}, {"buttons": ["left"], "d; visual=unclear; refs: 8dc18ce36aa44715b414c63c8c393dd7
- **203.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [192, 899], "release_at_end": false, "star; refs: d6d9c05ff86f492a87ca8afec1ee6713
- **204.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 75114ae38b7c4a7baed8b5c4bdeb0886
- **204.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4084; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 197, "y": 881}, {"buttons": ["left"], "d; visual=unclear; refs: d0bd01b862f74cf48f1d3a41a44fd8f6
- **204.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 342b9504a06647e9a6cc871e5de92580
- **204.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15049d8b1b2145a3be0a22bdfece9436
- **204.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4096; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 196, "y": 883}, {"buttons": ["left"], "d; visual=unclear; refs: e54cb1dffb9c4f9ab8377ca2a9fa2723
- **205.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8981e0c12afc4e5aba006ce8d726b9c5
- **205.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6be35695b46c491aa37b720d88b7d5f9
- **205.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4108; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 196, "y": 883}, {"buttons": ["left"], "d; visual=unclear; repeated 11 times through 210.6s; refs: d5587a375160420493b8496f0bce470c, be7b4221764b4bc5898d9555024f4222, db089281e77e4646947fb7b9dd482170, +8 trace refs
- **205.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c0d7d3d8877544e5be07986673549d2d
- **206.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7324111e3594409e95b52b1b3d667c40
- **207.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a0ea6ffcf774589964e9b04f1267ce7
- **207.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1579e3ae553746409cae6c92d93e49b0
- **208.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68af2ba5abb6483baf6869031247fc4a
- **208.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e6bb45cfb158427983049497769b9550
- **208.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 296c2f58e06146ddbfe0f39536927fe7
- **209.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 215222f94f5b4752962effa09bba6296
- **209.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f710d8e6e8d4b08b4e52559114ecc89
- **210.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 083ceadc3d4143ce997b6decc435124f
- **210.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 193c3f73cf0f45879722989359a97615
- **210.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 582f6e56e8df412d8b6dc8e083401e46
- **210.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c0edaeb5ad341afbdba20d80c511540
- **211.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99ff6a5cb26e4886a35224c997a199d1
- **212.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4240; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 196, "y": 883}, {"buttons": ["l; visual=unclear; refs: f0b622c2fa3544da96a8c515d0594f88
- **212.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 72ac9222cbb24bd3b7bdb476f19fb6f3
- **212.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 15630d1c7cba452d8e49af5d61c31c14
- **212.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4252; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 200, "y": 894}, {"buttons": ["l; visual=unclear; refs: 232a3db851d44b8eb7f2da0b53c4d366
- **212.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c5b8a7f57664c08bb02439f55cbabe1
- **213.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f1424c6b8409451d8f6f582628375698
- **213.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4264; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 208, "y": 899}, {"buttons": ["l; visual=unclear; refs: 48b23c8bb51a403c9d49ccd081ae6c85
- **213.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5159a82dc941452ea57bd10ab685d84e
- **213.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2bd96a4ba199424bbed025c9c59b920c
- **213.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4276; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 218, "y": 899}, {"buttons": ["l; visual=unclear; refs: ce219498afee4a0185f4eb876cee2af9
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 496212349e714df699d367a8d9782f9a
- **214.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f35e4d8cd9f46219f0eee83b50030b0
- **214.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4288; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 222, "y": 899}, {"buttons": ["l; visual=unclear; refs: c620790ebe8542988b20c8a5abd43617
- **214.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a161eb6489b421aae6e7ff12de6bb9f
- **215.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99e7cb64bd1f45478ac15d65c643a3c0
- **215.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4300; action={"params": {"steps": [{"buttons": ["left", "right"], "duration_ms": 33, "keys": [], "x": 222, "y": 899}, {"buttons": ["l; visual=unclear; refs: f128377dd6cc497596cf2663921ade0c
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 166c2d2e326041fdb9c31fbabbc544cb
- **215.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0b85f7a571cb45f9be99904969bbcaa7
- **215.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4312; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 222, "y": 899}, {"buttons": ["right"], ; visual=unclear; repeated 3 times through 216.2s; refs: 233337e7163146e7981d04a233f71209, 3a918a24a08a4ee2a2350d6f1fca9d7d, 904122717bc14bbfa31e18871d5b1180
- **215.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f27316911edd4243812f80933afbe6e6
- **217.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41e03a53781f40918f61ea023efcabf2
- **217.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4340; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 220, "y": 885}, {"buttons": ["right"], ; visual=unclear; refs: a595e0a35d534a46be55d1903ba9c706
- **217.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a08633021c1a4193878be28902eaf93b
- **217.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b0fc6a3461884679a5d79bc375cf9fea
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4352; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 215, "y": 866}, {"buttons": ["right"], ; visual=unclear; refs: 5cc94bac975849a29aa8b0ad89f6de45
- **217.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c9c4be9eac247deb6dab50a1c25edcb
- **218.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: af06f4d855364251ab14805d2848e35e
- **218.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4364; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 201, "y": 842}, {"buttons": ["right"], ; visual=unclear; refs: 9a7d389186b3492ea55625f4f0093186
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6868b21401b245cd9822a693219b5eec
- **218.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3e17f07d9a384b22b55d842f83b498a0
- **218.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4376; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 185, "y": 823}, {"buttons": ["right"], ; visual=unclear; refs: 92a71539131446b2ab7efac9e9a6962b
- **219.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82aced02ddcb46f1bcecbbef080248ea
- **219.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f4cd8db30041453da41eea14f35ecf4d
- **219.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4388; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 181, "y": 821}, {"buttons": ["right"], ; visual=unclear; refs: f4ef5598516e47b8b299cf9a018ca79b
- **219.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa14ca6ca2134f0383376e87ff064807
- **220.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 76387fdbea0e44f7bbc0f115821aee72
- **220.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4416; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 167, "y": 813}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 221.4s; refs: 897db5f53b5a4ee4b2757786344f18f5, 0022dd49e2ea48a58b8d9cf059e75b21
- **221.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c57339842b1842c5832814900de5bf3d
- **221.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 501d6060ccce429b8254f7db9fd7ed29
- **221.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 73ba12bf202d4823a3278592b2b1c307
- **222.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 87a53a32f6f9432993ed78b961bb72fc
- **222.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4440; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 165, "y": 807}, {"buttons": ["left"], "d; visual=unclear; refs: d6957b99f5d6463ca167f3194ccee826
- **222.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 771ace7686684b7f9c83be5fec62d0c4
- **222.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 165, "y": 806}, {"buttons": [], "duration_ms":; visual=unclear; refs: c373c1f552d2429a9c42c239299f585c
- **222.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 165, "y": 806}, {"buttons": [], "duration_ms":; visual=unclear; refs: 914ff6475fd942ddb991e2f0ed07049a
- **223.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 169, "y": 804}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6e6400752c64699bda5aab9d6b75d87
- **223.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 174, "y": 810}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23f2fc1d559d4f428b08603521528404
- **223.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 174, "y": 811}, {"buttons": [], "duration_ms":; visual=unclear; refs: 675b0ae99f2048bfa107f5ee05664dab
- **224.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [174, 815], "release_at_end": false, "star; refs: c363f72403864a14996bcd9408e41ce0
- **224.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 144451a9597c441ca10b45ccbc140137
- **224.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4492; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 174, "y": 817}, {"buttons": ["left"], "d; visual=unclear; refs: f947c359eddd44da9dc46a7ae21572ca
- **224.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cfeb93a3d6e4d72b355a6b07170b324
- **225.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8e8d91e56dca4442aabdb88b7541b40c
- **225.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4504; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 174, "y": 821}, {"buttons": ["left"], "d; visual=unclear; refs: 221503f84c0f47c6b1ecae1b17fbfb05
- **225.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 93203f50a2b3455598545f7f5aed6074
- **225.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae435479b00440c399e4edbb69b20a68
- **225.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4516; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 174, "y": 821}, {"buttons": ["left"], "d; visual=unclear; refs: 89983cb02c9c4b3e8779c204d78ff424
- **226.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7f3e5816dc4c4fb49a3c161fb42c0a11
- **226.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 174, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; refs: b3a498b46e3046c6879860720188263c
- **226.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 174, "y": 820}, {"buttons": [], "duration_ms":; visual=unclear; repeated 16 times through 233.2s; refs: ba60991d47a54f1c8598b0742792a4c9, 6bf6cbe6c7464bbc8feb655a902d2b83, e922a784e1734945846247f5e3f231a5, +13 trace refs
- **234.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 165, "y": 832}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11280144c3f74695a238869ede87488d
- **235.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 157, "y": 857}, {"buttons": [], "duration_ms":; visual=unclear; refs: ac896750727242cdba68b466ba0ff5ee
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 182, "y": 849}, {"buttons": [], "duration_ms":; visual=unclear; refs: a36ac44ad455466f89051594adcd1251
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 191, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6971c273785e456da8fe4dd25307de46
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 195, "y": 840}, {"buttons": [], "duration_ms":; visual=unclear; refs: bab60a80a2374428b5eafa9e2d0f4c32
- **236.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 184, "y": 846}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cc6059c794d44a4a0f67c3f29dc7bae
- **237.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 182, "y": 842}, {"buttons": [], "duration_ms":; visual=unclear; refs: 00a84fd6766e4169954f131e68248b97
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4812529f82845d3a4e8a47f87f73cde
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": ["left"], "duratio; visual=unclear; refs: bf8a2dcdc2774547a678fe2747121310
- **238.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [186, 841], "release_at_end": false, "star; refs: 9eac2bdf9b844134a950ef4fe6f0ef88
- **238.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 240.2s; refs: 0e39e288d55e43628686102e012929bf, cff024e4728b4a498b4c5d2f32d0753c, 97e962c4f1cb448d9e468a6399ba7050, +2 trace refs
- **241.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 186, "y": 841}, {"buttons": [], "duration; visual=unclear; refs: 9e2e21076e8c44af8f4ae3e220eaf006
- **241.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [186, 841], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 4455887677204ba9a9e3f5084a9d6bd8
- **242.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ecc173c5e899437f9a6f7ca515612ae7
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["f12"], "x": 186, "y": 841}, {"buttons": [], "duration; visual=unclear; refs: 8735736724ee4c7bb84033a27c8803be
- **242.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f6616cc46a04a709ad174591a285432
- **242.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: dd8df00a24a342a4b8efd8c70931aa94
- **242.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: 81954bcf5de04851ae18fd86edcbb38d
- **243.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["k"], "x": 186, "y": 841}, {"buttons": [], "duration_m; visual=unclear; refs: dbccb8042f934a42adfb832525037a46
- **243.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 245.6s; refs: 87beb9a9831a456bb1a6c89db73782eb, 114a4a9bcf6e40a99ce674e4e2b6e3a9, 0214243c9ae0469e86b577df69f40d87, +3 trace refs
- **247.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["-"], "x": 186, "y": 841}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 248.2s; refs: 2ca9c22bfe984c2097b0e58099c25472, 8097fb9131684f229007bfc2623fd07a, 74a9ceafb2f84f9fae55e9de716ab83c
- **247.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["-"], "mouse_endpoint": [186, 841], "release_at_end": false, "start_f; refs: 0d2fca0f6e0e49a3b013209ab4b1b380
- **247.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7d7dab5b48d24738a34a71e16ba72ee8
- **247.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 404916d38e484c3e8897826468de911d
- **248.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0a10cea84d7c42c59079b3830985551e
- **248.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90845091adc1431abb9c90166c6766bf
- **248.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 186, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f90c519d6dc4c149be24bc57dca8833
- **248.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: 10f0975481084bdb962b3de38410917a
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 178, "y": 841}, {"buttons": ["left"], "duratio; visual=unclear; refs: 7363d51f8f0349bdabff02be1f4a8b76
- **249.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [178, 841], "release_at_end": false, "star; refs: 5af133b39a4a43fe9c350ce15bc81d6a
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 183, "y": 841}, {"buttons": [], "duration_ms":; visual=unclear; refs: e1e25f3c824b49d5b0f813f677afaa06
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 193, "y": 839}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5f9afceddf94bebb9e0caf48f112d1d
- **250.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 193, "y": 839}, {"buttons": [], "duration_ms":; visual=unclear; refs: efbeea82c3a24a34bc5b018035d8e141
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 843}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7242944b621740ee80e8856d612065bc
- **251.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 839}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5cbc780875e48d5b36dcbf09dd0ba10
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 839}, {"buttons": ["left"], "duratio; visual=unclear; refs: 24bbe3b685584870a30afe5179202081
- **252.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [208, 839], "release_at_end": false, "star; refs: 2d844df867664cdabe86e8943ded46ea
- **252.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 208, "y": 839}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 252.8s; refs: b6c888c2614d4aa8a48e48ee05e2285e, 8c244efd16014266af9aabc1b4288c50
- **254.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 216, "y": 857}, {"buttons": [], "duration_ms":; visual=unclear; refs: 83fe7dc31140423e912d74bb7595f96b
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 227, "y": 867}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0c94b0c8f5c4bc8890e3ee0aa2b1057
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 252, "y": 843}, {"buttons": [], "duration_ms":; visual=unclear; refs: 94f5e8cd7e874fc1a0d5f15875429dba
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 222, "y": 821}, {"buttons": [], "duration_ms":; visual=unclear; refs: fd99f8fed623416ab4b3586209250404
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 212, "y": 821}, {"buttons": [], "duration_ms":; visual=unclear; refs: c495e79d6164473289c7682c3b5f261f
- **256.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 212, "y": 821}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 256.6s; refs: db968ad71ab84b4d8c4878a797b30bac, 6b8bc8092dca4b7c8a5bb3043f6b7859
- **257.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 210, "y": 831}, {"buttons": [], "duration_ms":; visual=unclear; refs: dfa9757b9c254ec6b256c776e10b0b15
- **257.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 831}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20e93ec36d814e69a2807fbbd014c544
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 215, "y": 831}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34c31d583f844c21a60b6ba6d7a21735
- **258.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [215, 831], "release_at_end": false, "star; refs: 66345a72a4764f5fbaf0b63b26cc1dd6
- **258.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5164; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 215, "y": 831}, {"buttons": [], "duratio; visual=unclear; refs: 3fc49a5b3055411e86fe7fa5213b8aac
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 209, "y": 819}, {"buttons": [], "duration_ms":; visual=unclear; refs: 44dd09c4bc514d53ac15d768b3c2f74a
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 209, "y": 785}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2f24120293644e7a35961e78e272cb4
- **260.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 253, "y": 791}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c61b6eb31d4442c9d314cf71469a500
- **260.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 473, "y": 816}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 265.2s; refs: f603e441771a488e9a237c552fbf7353, 6b4e5478b71244a79f417ab66621e0e7, d5c690fb4ec34ac0890aceaa04af7de3, +9 trace refs
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 471, "y": 802}, {"buttons": [], "duration_ms":; visual=unclear; refs: d512ed1131c94024933d3069e2d24f37
- **266.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 477, "y": 774}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23f54b7e6fbc4ad8b1eed0052e596e2d
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["`"], "x": 502, "y": 638}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 275.4s; refs: a51a28c6937f44bc8b7997a0ce8ef606, 4755aa2462c54ce9926e8b1bea26167d, c9ab88f027a244ce9df6bc8a5245e26e, +11 trace refs
- **268.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["`"], "mouse_endpoint": [502, 638], "release_at_end": false, "start_f; refs: 63cb418169934bc5a6c0b31e1ef22dc8
- **268.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 81d3a402703844b6b38329317e188689
- **268.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 62e3b1bc486045b68effe1253a23c00a
- **269.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 76e7ef40039e429cb921bc925ac1679e
- **269.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fa3a585675af4222acf3667ced19df01
- **270.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b992e20345f04ad5b42d3425476c9650
- **270.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1a50bbae4b4d41a1b51d5b86cb6f9fbb
- **270.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 90c635c3539a4c6a906fe11157bcc57c
- **270.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a76f5bf1621d4e37bab7dcb05bed06d3
- **271.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 736b73a5c32f4731abd982c90b2bd2a6
- **271.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 435f614d57c7439fbd8380e65be06c73
- **271.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 546044632f3b4820a5cc2721d897ec62
- **272.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 503d2665012c4b1ab7adeac6f5e5bee4
- **272.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7efcdfc214dd40e6ab2260198ccdefc0
- **272.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 394b5450cebf455e8a340e94e283a941
- **273.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c751dc0ce3e04ca6807186f57c841f49
- **273.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cb7fd3046af4ae88a10aecb15ccfde0
- **273.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fe644145eea044629f85342188ca2657
- **273.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b4ff59996800461cbfa96c78af4ac8a9
- **274.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dd282d3061de4337acd1a4ec66462d29
- **274.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5f645d8d4884aa8a405ce5b2482f188
- **274.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d7ed86ae40934832bb6a8a84f26e197b
- **275.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 253ae42e928047d8ac52b180cb332b00
- **275.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc51ea66e0644751b4b5ae1ca7bcaeac
- **275.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abe1eccc89fc4a16898f625c48776a87
- **276.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: eb022b5a2f484d228718afbaa9c9b334
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 276.6s; refs: ad1ccc9698504871ad434a659b90707e, bd617aec4973415fbc4e031d52af979e
- **276.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2dd54625cbdb45a1988f1dd1be15c9bc
- **277.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: bbd7f28d1ab342209fe342f5a3e7971f
- **277.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [502, 638], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 36770f66f6fb41aaa65b5064b60f40d2
- **277.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["esc"], "x": 502, "y": 638}, {"buttons": [], "duration; visual=unclear; refs: 598356ea7e6c4c129ea0d3e5a3d0ac3b
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ce71e703ec04c978444f8a95df9fb7f
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c877030176346a6940bd7badd50a5c1
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duratio; visual=unclear; refs: a4fa0f4c3f2e480bafc7e03e36059bcb
- **279.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 279.8s; refs: 731e04c9b5c34001a15820c1c848e3fc, 14e4372a90f04d7397f6672e54d394fa, 22b1821d9fa84c3f8c30c21aac9966ad
- **280.20s | G2** Lifecycle active->title; obs=gga-1:cavebots:5604; state="title"; refs: 59be33156e7b456b95405356e26000eb
- **280.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5604; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: adb5e385b9d94329815226cfe0dac2ef
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5608; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 285.0s; refs: 6735beb2984f46c7b62269f8a6446143, 0c747c9444c643c9854d608dd9026e7c, b5f0088dfb5b4ecc9261fb4c81c4669e, +21 trace refs
- **280.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ffb205a57226417e9bb8122b0fc911f7
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 286.4s; refs: 09d37d617b7848d39322f03f55162f83, 3b9d8065d03f428cbd39b3e1fb571003, 9931aecea6e94cd6bbb6f8ee8b6d1a7d, +1 trace refs
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 70b0be1e233e4c6eab8eed552ce83bf4
- **287.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 587}, {"buttons": [], "duration_ms":; visual=unclear; refs: b9187f9ed652423a96fc6b78d0c98170
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 535, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5d19b8ad8c8468ea69c65c1636ebe50
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 549, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 76ca154d3c424c6cb12c0da7cd4374f5
- **289.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 517, "y": 541}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4942021cdb924cbcb9b08cf25e5bc657
- **289.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 455, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07733e635648482cb728bf1113d98bb9
- **290.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 430, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a62909550864355a950be6cbae68995
- **290.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 454, "y": 556}, {"buttons": [], "duration_ms":; visual=unclear; refs: 34905073ab9e4e2aa59a01d190451cb7
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 510, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8987d5cae8f44033864453bd7586bb1f
- **291.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: c637cf499bf34d9a8ea752a18fd8ca56
- **292.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 549}, {"buttons": ["left"], "duratio; visual=unclear; refs: 01dc75b1f00447db98a746aaef938a04
- **292.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [522, 549], "release_at_end": false, "star; refs: 849fa77e76434b09a87ff9da9cb7c7c9
- **292.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: cb32b9438b98415ea7f0b0e2f0628e6d
- **292.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 550}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c21f66523724c188fd4298e4bda7ae0
- **293.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5872; action={"params": {"x": 800, "y": 334}, "tool": "click"}; visual=unclear; refs: 35442a0b13a94e16afef035dff7ebbb0
- **293.80s | G4** Physical input dispatched: click; action={"action": "click", "x": 800, "y": 334}; refs: 4e4842fa0ff14ce3aac2e0c9eae7a89a
- **293.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 64d1325c6e8d467984dfb1186060f02c
- **293.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5876; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 299.2s; refs: c089ee49a52947dbba1e957406c175d8, 74d94b8d11654e5ebe9f3ada618484bf, 4332fabcdeeb468681145374b7bf6f6b, +25 trace refs
- **294.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91c1c7d40caa40028ba5dbf1acfef54d
- **299.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 360}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9786e11d8fb54a148760b37f33f4024b
- **299.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9f9b651731b54834b73f6901aa323679
- **299.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90cf1720a2904d8ebff25fe0875dcdb5
- **308.64s | G4** Inputs released during interruption; refs: d839ea7702f94e238cda9fbffd382be4

### off_line — lumine2-cpu_four_games_300_seed67_verified_recovery_01_r01_04_off_line_off_line

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:off_line:4; state="title"; refs: 5d180d6c3f194012bd23eaaf7a82df70
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0f5b09b88e204c578162b5976f953a9c
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eea8ac464ee44c3a9a2208fc7cb1531d
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:16; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 85582ea668ac412bad3a018cc7717aed
- **1.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 265f1eb6a0134e73ae5c8d368d721aed
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b49322c786944ab2a74fbd1d4cf643ff
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 1.6s; refs: a21c56793d0a4df2849da03c228f9827, 743af144ff594c0697842b196cc46fc4, 8cf6b3b7c02c410193f1e757e5b2e391, +1 trace refs
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d3a07c32662949879648ad0c323d58e4
- **1.80s | G2** Lifecycle title->active; obs=gga-1:off_line:36; state="active"; refs: b36d1df539e84a2ba79e7970f9059ebb
- **1.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:36; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 26 times through 7.6s; refs: 98a1302f352346c28b48ae3bf67038ab, 78116af8351242eca3403ea89d63bb85, 29da1c24736347e680154b178c90946c, +23 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6749547ef1a94060aa7d0d8df76dd106
- **8.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: eb9a53170fb84f6d814dfc5d9f3eaa93
- **8.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: c29b7c7d65ac4dcfa78e736296c858a6
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 9.4s; refs: 107165b1f28e4787afbb49abab52e99c, 8bb4be1bce3e4ee8963e423cf0557073, 5194a5779566467f85e32adb76b89cc5, +1 trace refs
- **9.60s | G2** Lifecycle active->title; obs=gga-1:off_line:192; state="title"; refs: e2bae9977f144c518631e52196be15e5
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 28988e068c0e4f359cf74a5284057586
- **9.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1409c04cd1744af5a84be531f7a44754
- **9.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 396b23ce1fdd407eb86fbd7a8ed52bb2
- **9.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 10.6s; refs: 2785b7beef414b4a882ba6b0c273ae31, b0f13aed3d3d449484f8dc2242c455d6, e320304aad394a48bdb64edc2aa39915, +2 trace refs
- **10.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b17596dbeb64ff1a81eb5e0de2939fa
- **10.80s | G2** Lifecycle title->active; obs=gga-1:off_line:216; state="active"; refs: 056877aabbd84b589786f81ec59ac93c
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5cc43a84c21f4f1c9be09cea444d31a4
- **11.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: c2fc8bf87e9f49a2bfd76947547e868f
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6d74c3d015441839db2d2423492c537
- **11.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 14a2aa790af84f9689966f1dcc6695c1
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 0e2c92f0d4be43e1a6a7442ce711c6d7
- **12.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 14.8s; refs: d36750eee5b64c33894073430b63187c, 1e6c7442ff4b4c8a805ec7b36cdbad10, aa2145d0cd61420b995fedc0ce948856, +6 trace refs
- **15.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 392f0621bf9d49249afcebd06c71602b
- **15.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 1c165d1a31ef4ca6affa7cf1a246d73e
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 16.6s; refs: 97d7784212b447ec82fdeb3521bd3dd3, a0ba96fc8fc1489d8308f788f69b2829, 187adbfc932b49c8960ffca67b63f6da, +5 trace refs
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2aaf737442b84adb9f3cc279010fbf8e
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 17.6s; refs: b0bbecc6600741b2b7fea445956205a0, 5c6ae637fdf643b4886b292dfa0f6f2a
- **18.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d998a05992364c16939da86eb29f5836
- **19.00s | G2** Lifecycle active->title; obs=gga-1:off_line:380; state="title"; refs: 3d2dbc0c444d441d942a5965ada16205
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:380; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: bcb174efa91d438da49e0ae171aed10b
- **19.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 97b5cc9a7b5e4abd916fe4af580b17b6
- **19.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 40e588fdc20544c1874144562e2aee6f
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:384; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 20.0s; refs: 39158125a1264a349abe2e45b588847d, ffd0e84a7f864398ad2d71f35cfd396f, 56b71af8d42c42a68f3d7864d3ee7a23, +2 trace refs
- **19.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f4a99af4cbe412c9c9b4e1b36e0c1e4
- **20.20s | G2** Lifecycle title->active; obs=gga-1:off_line:404; state="active"; refs: 267ded8164374cd5bb9a12f7ed6732e4
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 21 times through 24.8s; refs: c162d39571ca4bf498cb5e0113e99ce8, ac0aaae21aee4ca5b1e56cca465c81de, 58ed60081a3547898f10f493c756b9b8, +18 trace refs
- **20.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 98c3b4185b5f40afa5d81f7c62d2af46
- **25.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7189a55ecf4141fb9b00bbe5ce0ed402
- **25.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 05b45ebe2e184fe3bc522ddfb52bc08d
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 54995e2ef9004a098dcbf6b9580da1e0
- **25.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 26.2s; refs: 177eef16a3664136a77b59ffbc59b751, 36458d6b396946b18879b309079e418b, 7fbbde293c2c4729b5fb3ee90fc4f57e, +2 trace refs
- **27.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b32ec8d4623341ddb4ded78774a6cace
- **27.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: f0a430e2ea594251bebad70be2abcb23
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 28.0s; refs: 35101f1682794201b174c1ac32ed6b3a, a2ec653bf1d341c786315ee09649248a, 14db8678f43744f0922466ad792c5067, +2 trace refs
- **28.20s | G2** Lifecycle active->title; obs=gga-1:off_line:564; state="title"; refs: b7694af976634d17ba041217e9757fa1
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:564; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2dd4f25b0c06412f9e132e281870d915
- **28.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; repeated 3 times through 46.4s; refs: 5a5074dc64ee47e2a8804efd8a2ec670, e2f60201aa244650962c966572aa17b6, 9e98891365db4e96b8be1787db3e9486
- **28.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 79d6d76ac13c4a039d680f8764a31751
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.2s; refs: 3f5d59ab85c94d2aadc39ec7c0381861, b264b3b571214f6db20eca7345227ad0, dd371e6114e34bb68f16611770e6ad4a, +2 trace refs
- **28.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebcd3d99de04408881ee9b46ebf9a5ee
- **29.40s | G2** Lifecycle title->active; obs=gga-1:off_line:588; state="active"; refs: 10599b60417e4c038260fedf079082b1
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 26 times through 36.0s; refs: 38ee8d0f568b468b85e687816d100ace, 4cfdc4ec423b4a749df8fd1e76799071, 2f95d41df3744365a827f354d7bc2014, +23 trace refs
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: caa8f58d2f2d490fb28197c59970d8ac
- **37.20s | G2** Lifecycle active->title; obs=gga-1:off_line:744; state="title"; refs: dcb074cd4ce448d58d31c6422ac54322
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:744; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1a05d2fc408345a68548fcc814811078
- **37.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8f7b5ae031ac4eb2acb74ee126d81bfb
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:748; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 38.2s; refs: c415633cf054421db1fc5c83e5553afc, 0d542eb27b174ef9b17ff55f45f5c4e5, c6dbe30e8ca149c39edbdea163312b4f, +2 trace refs
- **37.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81597b1678b0449db236dd3fd9703edb
- **38.40s | G2** Lifecycle title->active; obs=gga-1:off_line:768; state="active"; refs: 4248864229024bfd98d546ba970f9940
- **38.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 31 times through 46.0s; refs: 9968b34914194dea9cf5d0b5181423ac, a0c673ce24a742c489a97e0df55005fa, 40f992f72c514ac9a95088bd8e75eed4, +28 trace refs
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 582a01599f234b458cdbbf86358dc44c
- **46.20s | G2** Lifecycle active->title; obs=gga-1:off_line:924; state="title"; refs: 491df7b1a3a24de08fde82e1d2a2d05e
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c8ec93d1c9424fec9653634d2b216647
- **46.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 10b8b1c283334fba95e7bd42e062065c
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 47.2s; refs: 86d9533feee5468a9ed89bfb52e0a10d, 578212d965ca45e6948e3adf4d4d47ac, 0f453fb347844bcb9018d08017956da0, +2 trace refs
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7dba7b43d0c54eb4b56635b69ac55c1d
- **47.40s | G2** Lifecycle title->active; obs=gga-1:off_line:948; state="active"; refs: 2ae6b81304664d10b29db1a6693a9f98
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 49.4s; refs: 3bfae65907cd477fb26dddd0a756d116, af8edc88d86745818d3150ca9ccff63f, 059b0df7eb9d4eb4bd24b5ea27c62507, +8 trace refs
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c85e17d2b50944c79ec21242fdb4271e
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["up"], "x": 320, "y": 320}, {"buttons": [], "duration_; visual=unclear; refs: d2f45556d5ad49fdbe3399adc655d6bd
- **50.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 10cd2f863c2e4a749511286053a3f7a1
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 54.6s; refs: 98c56440929948c7b499eb277cea78d7, 5ff4a72d3c9d424fb93768d10642882e, 8af3ab9ff29743df95e1ad7a08d3637a, +15 trace refs
- **54.80s | G2** Lifecycle active->title; obs=gga-1:off_line:1096; state="title"; refs: 92f531e6ffc146d59502ff7a1feedf59
- **54.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1096; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b1dd7de7178347bbbd6895eceed63918
- **55.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; repeated 5 times through 91.4s; refs: 3559d378a7a34e0494f0310cb53f274f, dfe8c94f8a0147719132c1203fdf3b6c, 4b5f2700d9ad47b09afe797d8045f431, +2 trace refs
- **55.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8424c975beba4262b4de86504e4f4dae
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1100; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 55.8s; refs: 5831e3754b334bb49e505334beea2fd5, f384f28b7296406fb43c5920c5bc588c, fd0384a948a04b878e2ac33b5ccb8ffa, +2 trace refs
- **55.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 739a3c01bfba42ecaa1efee0b81b32e6
- **56.00s | G2** Lifecycle title->active; obs=gga-1:off_line:1120; state="active"; refs: efc850936ed94c5ca282745a7941b34e
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 33 times through 63.8s; refs: 3e36f7e6f42840adb900b179230d5f4b, a32f88aee2804f1facb136e862fb833b, f28ac95ddc7741a1b69bdd1444c32a85, +30 trace refs
- **56.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9c56b101146c454a9c8987140be9e7e2
- **64.00s | G2** Lifecycle active->title; obs=gga-1:off_line:1280; state="title"; refs: 64bb53cb0c5248a99ab61a8b905ef80f
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1280; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9c3a1a4fd71a4982998e1730d4a399d3
- **64.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a3ef41d8a0724d9ba964972ed8c5e51e
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 65.0s; refs: e1ea15e751fd45189cfce6b26f26b667, 2edc0f7fc4f3426aa81ad541e0f950d7, a3b0568b6dab4fcf84667d4095298ba4, +2 trace refs
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 584d62165c534128a0922d32f060f08c
- **65.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1304; state="active"; refs: 48069dd3e6d14e9189197c9923bfddb5
- **65.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 32 times through 72.6s; refs: fce841ed67264d329d45ffc7d3646077, 4ddabb81109f40e9862c1c0a4b8af8fa, 4618a99775f54fb380fca63dce2ea1c5, +29 trace refs
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d7d472f40cc643f787ae5fc13ae10f59
- **73.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1464; state="title"; refs: 2b4f6a68609b4ca4b09516f1fbaf3b18
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1464; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1decac7efda34c42b3dd60febbc17259
- **73.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8249cbd51f3c4b26ae9fd8e2f7e59925
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1468; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 74.0s; refs: 8ce3462a036c4356ba70d381507f8814, eda05ae8dff0477590ccf9cd9d3f7e7c, 1c7d8ca88e2c4cfabc912979b9de0408, +1 trace refs
- **73.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 466e314f38f644f58154a43947b7dcdb
- **74.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1484; state="active"; refs: e83ae3211f0f44ca99202b2a69d1a974
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 34 times through 82.0s; refs: 1e9ed857f01047ad928f34d968279848, 93c8d31b4288435387e730f1504651f0, 9b497be98eb04799b783c76fc425fe46, +31 trace refs
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9e57196f84194225abb005b6443b8008
- **82.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1644; state="title"; refs: 59fcc7da320d44f6926e31d637ef4fc8
- **82.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1644; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ab27c48ecdb84e4bba0b79cf40860499
- **82.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fbd305c7db6e408fb29a92bee5ef4d38
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1648; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 83.2s; refs: e0240e27b2b74b17ad06fbd714785f83, 7706575500dd4cb0b8c76e67f81d3887, 02cd59ac5a3946a891c16858ee601bc8, +2 trace refs
- **82.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba49122b4cc7498aa33049c62b545d25
- **83.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1668; state="active"; refs: 508cca261c0144a286d5733c702aaa05
- **83.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 32 times through 91.0s; refs: 87728af0fc93476a815791b04011480e, 083e73ad362f487d9a32cf32ee92a7f7, 6fe292a0791b480cb24e7bc2525e31e6, +29 trace refs
- **83.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9036f31a4b7e4d95a0ab03fb9d3e8d79
- **91.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1824; state="title"; refs: 60f51ade4d4d48059f6ee20f03eed16f
- **91.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1824; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 457d7622d9e64dd89276d55e2bd60005
- **91.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c06cf8df9ab9475e971f74fe2972fda0
- **91.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1828; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 92.2s; refs: f0ea12e343454d7ebd693db16e054135, 93c2ff305db445c6a06c1f9c3b1b0c91, 37eb4293d9054831b1703b67c0c8e7d0, +2 trace refs
- **91.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fdd7cb69fa6f48eabb6f831b3da35be6
- **92.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1848; state="active"; refs: 61d7feb7efde4956a1325150f35c8474
- **92.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 92.6s; refs: 339f3ddaf0b84671ae06d329cc99bf1f, 98c6a486b3f84198a6efaa915b6d3ec6
- **92.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 21d6dec766f9464eaa7815df700ec7f0
- **92.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: da4628bf4e0e4d329e9b8b49a5aea1c9
- **93.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 487b9d8c238e4c898daf2c10f0f798e8
- **93.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a5a9c4b3c5a24ae1973f555919e3ac7e
- **93.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3a1dae96912b4ecba653b5582b9b9b7d
- **93.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 94.2s; refs: a735b61ecf5b4e478d4ed77682584e10, a0ad814ce559472db916c968b1228b2f, fe16ed893c6b41b5a554f1c8ea2c823f
- **94.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 86d16d4033fa447493cdc622c9c717cc
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 96.6s; refs: bf29b5f62920461dbc01c8be85130235, ef3a4555fb28472684471469ed44f453, dcbcd7bef5f94e12b67697e026d43c5a, +8 trace refs
- **97.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dc5c16d022f24f26987a4ffdacf2b427
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 99.0s; refs: c08d48a484f14863b34b2c6c65630b40, 19bd6079daaf4d58a01c25cd31734ea6, 6a18b7d90e7a4df281743a9cb7de724c, +5 trace refs
- **97.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 91a4ef75974f431e84b9118376bafb79
- **99.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 471b58937aa64793bf55c6d2a402f342
- **99.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 6965ad8855d54adfbf52a61a93882fb2
- **99.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14c17079368740d390ae19fd31df8287
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fd1d495936145b78bb8c231746ec990
- **100.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c1ecdd2f5f454a738e9dd2e89231d7e8
- **100.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2008; state="title"; refs: 440ac59ea8f74dafa8af4e34c345f9dc
- **100.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2008; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2362e1aa9a3a4ea18ce6193658cd4014
- **100.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 879fc6ac42e244638e30f2b2dac3ec6f
- **100.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ff37f02d4262405c9f064ed85bffbac6
- **100.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2012; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 101.4s; refs: d932a82b5563435cac6f8e00963a68d8, 5f5dd582e1de40998db43a9c7ed4f0e9, 8c83a836d6024a41895554de0a076b89, +2 trace refs
- **100.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 956c888ef38246a0a59c0d087446af1e
- **101.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2032; state="active"; refs: 3dc2e8032d424c809c54a501fbe87f88
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 103.2s; refs: 3b0070ce91464cecaa3d89666c82ef42, 5a69be7f85064eeeba0bc890db2b2c5c, f557ef48cdae47c4af392454a9bff3a3, +6 trace refs
- **101.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 343a6ada0ab64c12991c318ca9259e27
- **103.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5dfd2903a98c448a82130f06e8e03c46
- **103.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 60106cbe8d9449f5bfe7c81b120b4f5f
- **103.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 104.0s; refs: 1fda0d78799940a8843157dc23259e78, bec8cbc5998747559a702f4a47fb8c8d, 43ff4841ef944a4cab13b0173004a8fa
- **104.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 66e7e84c466a49bc83d4cd67f9994f61
- **104.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7387cb6743c145fea542fd68ffb61197
- **105.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 647cc2d00cbe46969d67b469fe2baf69
- **105.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d025c7f07904ae288b7a88cf9f9955c
- **105.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 34f2cd072ba54ac798bc0d3447b4a4c8
- **105.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 108.2s; refs: a11bcd54c7da45d7b67511960e002138, b3be169a82564c538e84ebdee0250995, 7fba8973517f4e39b6bd07d3e83d88e4, +9 trace refs
- **109.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 320, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: e2e45100c9ba4aa3a2e45a96fd196c25
- **109.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [320, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: afe2e8b80f274afab8e2488d490977a1
- **109.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b1e726c76984ea8b337891cc4544642
- **109.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2192; state="title"; refs: 77e3f8d403e64e8daacf9974ed18c37c
- **109.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2192; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: bdced2df55df436cb5a500ada47f8c4d
- **109.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: edb9c3b1ac424f2b98f6c4a628336952
- **109.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 31367b67e77a4d08a7b99259f8d21fa5
- **109.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 110.4s; refs: dab7a595906e41ff9e88417c4c3b5308, 3a79b284ff6e4627bcc07a6ad7b81bab, 66a1946d4e3c4e4ba8c0665fba990767, +1 trace refs
- **110.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c6aa367fb504cc396c3e9b51f435ddb
- **110.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2212; state="active"; refs: b9ef7d116d614ad68add61522ef2000e
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 111.8s; refs: 0bd437cf4b9545cd8b83ccbb1f7aeb51, 6831629b4d794ba1ae7e01d21a8575ba, 89b99e6e9db24aa2b7e0e78fe4a667a1, +4 trace refs
- **110.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58b32e25b3f3405a8f5e8de9196624aa
- **112.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20efce06d20c4ee98d3d5b8c50c5e7ee
- **112.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 21e53e15a718402a9974035422cf60ad
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 112.4s; refs: 6407bc8114ab450d93740c6a6adde8ba, c08a957c6f314634a836262a0444e3a0
- **112.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7c19a9e38b71402498c1785a8020c8d4
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e370e2c3197f4aaca256ebc8bcf5c704
- **114.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c47a12bafde64c00be9e13c8cf70f189
- **114.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: fb4b818b1344433e8784e9a79b51d00c
- **114.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e0dca6f5c8194db786b8528227e852cf
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 7 times through 115.8s; refs: f29faf3a11364aa096611ff405427c2c, 496e8c0960df4bd08a6b435e06ced895, 075d35397eab486f83311c2d0df60b06, +4 trace refs
- **116.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: c4ff8984af494d09b8eaacfcd0a931b5
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 117.8s; refs: d1168b7ad3bf4d46a3f9645f7b3d16e9, 2ed20a4164dd423fa1f0d2d912fe2897, b0c8e0ae16d849f5b130803e54dd5de1, +2 trace refs
- **118.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2360; state="title"; refs: ebda99d8d3494724a5bd9fa50f353bc0
- **118.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2360; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8c453d029d814fd5a48ac6bdd5a1f8ef
- **118.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1ea470135f1d43e496a1d697793f512d
- **118.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e9322482e76d4551b93eb3884f9d1936
- **118.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2364; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 119.0s; refs: af70b4cc3b2c466ea484c0e5665215d2, dfd731f655ed417b8a99444653b641d9, 9bf11c87ab944b8aa2515963c64b85b5, +2 trace refs
- **118.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 209be89f353c4b94bbfabc6445b689a4
- **119.20s | G2** Lifecycle title->active; obs=gga-1:off_line:2384; state="active"; refs: d7374476a95746c08ceaad1ddac52381
- **119.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 120.0s; refs: 672d1517dc164e3ea8f8343b89bac411, 9c9b395e7e7a4cb68e6599a44ec3c097, 65915274366b4b48b2475559951d8c8a, +2 trace refs
- **119.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 64b7d68855db44f0ba4f4999bc2e4ee4
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 123.4s; refs: c6050fcdeae3440496369835d28d2c99, 4f9ddbb98ac64da290d55c94492c7219, 77938076ea1741cdabeaf893b4314826, +11 trace refs
- **121.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 36a2635f4ef64c5b9759c5c3b8b3c624
- **124.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a63678c4f20649d5a01331f87c982d60
- **124.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 125.8s; refs: edc622c9c1854b9abf7c00e5e9b48c25, 1dfb60b73d8147328c0f543fd48cba02, 766ad6d8ccd84d96b7f72ff5c62225c7
- **124.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 6be9b076ec1c444b80460bd976ee49ee
- **126.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 827d749b28ff4b90ab296030019c4374
- **126.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 81824152e5b343dcab1a0c947ec744b4
- **126.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 7e5b6dc3097c4f7383bf092b5860bc1e
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 127.0s; refs: 24cbca451afa4fc1b8d5ed7a4fc2fe14, b0dceb2023a24955b158c1b8ec37e20a, 0cf39c7f171448a0b08ca51a415f1ff0
- **127.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2544; state="title"; refs: d6a6d1c15ef349d5862d58d75fd3db6d
- **127.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2544; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e4381eb681394f09b83818c104a5bccf
- **127.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 97cf61b46db94683b01160d28c773f78
- **127.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f74c0a8055e8477eacd11d9d39bd0cb5
- **127.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2548; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 128.2s; refs: fa2c6bd910b842f393ce275acbbc9401, df3bafd9a0cb4b13a9ed1880bbe94f9c, 68cc62ec70e3440680e49082fcd6ad17, +2 trace refs
- **127.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ababdbb61d8d4f09a06b661c21435602
- **128.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2568; state="active"; refs: 11acd5bb925b4f2380e3ef8990607731
- **128.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 128.8s; refs: 61dfcc2500c44a29bc593b07520645a9, 6385a96a464b489ab47d03323449a32f, 119ef829121e422f89f445c8e0e67820
- **128.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4c451682bb3b4b93aa727c6644afaae8
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 132.4s; refs: df2d77a0f69b4cb085bbec3fe580214d, ded0924e5aa446fb823667edde48a5d7, 5539886f0c9c4a6ca7c08c1d3f3dad3d, +11 trace refs
- **130.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 1449e00fe7504ba1a3f6d10838db9d70
- **133.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8fb93ffdb01f438dbe90d681bdb9de56
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 2766313a58324ea6bd0d36ef6967252d
- **133.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 911e2cd228334776972729b541bba330
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 2d54cd54f03c40beb4d10e57ef11583c
- **134.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2680; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: d2acebec371c448c8eab28c4c9e5a078
- **134.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 3e6f7104e51f4a52b5e9c6b982c7cabe
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 134.8s; refs: 3772bbf64d4540ce84c9e28195209447, f9426ebe613f42939d76899b567e85b1
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: b19784c998f24b28afead5fda6e5f15d
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 320}, {"buttons": [], "durat; visual=unclear; refs: 4f2fa9adada0419cb7e21f6948f40372
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 26f27fe9d5e5414fa8d3ea5e655a20dd
- **136.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 136.2s; refs: d491378a2bbb4ff8b2110fdecd7a054d, 0c1d718a43704613abe0b5bc8985ba70
- **136.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2728; state="title"; refs: 1139164a2e55400aba2be2a517134fbb
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2728; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8dc1bf50bb6148ab9eb044cc416ef0b2
- **136.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b8eb9fbbd4be4f1f999daaba9f29ed9d
- **136.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c37d3a37fa154a49899e252decaaed0a
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2732; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 137.4s; refs: 72b7c82e76db4b07aac998f0287780d8, 11e74b6a450d47e383b06d8666f59e43, 22a459f9481a45e88d75acd8c8f5fbb9, +2 trace refs
- **136.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e498c6bb2bc40d4a518c916209becae
- **137.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2752; state="active"; refs: 95419201489f4f519e7501328233e550
- **138.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 138.8s; refs: 6efcf3353a204953814a0be06d4cec3b, 0f55599880c4432eaf3cad75a08f5ca9, 51dd52f9e8b545bc938e5e0fd1db0e05
- **138.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 00c84e83a94f4ac4bdd5901a0f8126e0
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 5039aa7b48cd4e77a4c4c09dfc101c09
- **139.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 04e6f0deb1b04128aa61cf0108718e4d
- **139.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 141.0s; refs: 691e0eab916c408b8ed96872cdf84402, 8c15c4fb59884ecd94c02abeaa91f1d0, 4574fdf11721403a87dd9d166776d99a, +7 trace refs
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: ac70c342ea14417fac530d3891d8ec2a
- **142.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 2fbaaf1f998549bcb709785052ec988a
- **142.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 8b498e2efccd4b42aa3e642e6781a21d
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 145.0s; refs: 94584e32627a489a9010fc683c01b5ee, e0f486c47f4049b9a1f647a63f2c439b, eea035f37d854503a5893672d351ac38, +9 trace refs
- **145.60s | G2** Lifecycle active->title; obs=gga-1:off_line:2912; state="title"; refs: 253cac007a0c44efbf4b78c4d9591ef9
- **145.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2912; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 38892caa238249838d34d3f19ab495f7
- **145.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3b8969edeb254db493b844e2a2633a73
- **145.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eedffbd162094e22bcee2970f99fc339
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2916; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 146.4s; refs: ed64044ff196433a87bff12a16374201, d96f5972ee7a4206b6d2b49d5595bebc, 367e12ccb53c4ab1bb9cd56fb543f785, +1 trace refs
- **146.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 05a67c70d37143e997765b323a3d2cd7
- **146.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2932; state="active"; refs: 9759f9a6ff0a47068eb05e21650313af
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 4ffcbdfd179a421c879d6836964cd0ae
- **147.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 33417af234ae4ceaa9f63342fd77971e
- **147.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d37a493b17e46118c98e4055eab686f
- **147.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 45885a53ef3842dd8baf83718f93707d
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 149.4s; refs: b047bfd631b74416b9cd5ee291062a7b, 8f03cadd56e14fb7b940d2710970ab2d, f8a565d97a8d438eb4fb32a2cb934c3b, +9 trace refs
- **150.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 153.6s; refs: 2ead0bc0e3a84ed4a8538cac3eca6c0c, 5c5c4d06b4694473a92f9d2138da199b, c15f99db128d401d85b5652400b048bd, +11 trace refs
- **151.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 165a809689bc49439d8183d1bf680ff7
- **154.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 82b336d6974d4ffb8fb4ffafab9e205e
- **154.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3096; state="title"; refs: f91bd04053764cc69a62d47af37d3dc3
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3096; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6589df7db0de43d9be9a28b0c3c4f10b
- **155.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; repeated 2 times through 164.2s; refs: bedd4faeddcf4629abbfb5c76b497da2, 122fb376c32b422ea08b92d15906cc0b
- **155.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 646ad43468a0472183469f6e4aa2e0e5
- **155.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3100; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 155.8s; refs: e609fd67dd914ec3b77ed0d61c2874f9, 4a19cb36577448ce91505b0bb5c750ee, 415db22a09fd41779ea7b7706ef5b4ff, +2 trace refs
- **155.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd3320bb8e954b9da3db2b19a278f669
- **156.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3120; state="active"; refs: 8f4aa5740ddf424492c8f9d9e15c7618
- **156.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 158.4s; refs: d3c90698129b44c0840672b966c54df9, 7e5d7cd19de741ea94802e87cb96febf, c6d1cb33966f4ee7ac88c4c537dc35e7, +10 trace refs
- **156.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1959750a2c854483aaf2fde89e22f22f
- **158.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 319}, {"buttons": [], "duration_ms":; visual=unclear; refs: e521ceb4f2594ce8a192fd09f788a322
- **159.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 314}, {"buttons": [], "duration_ms":; visual=unclear; refs: b86b899359554549bfc69e7a9ad65e0f
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 313}, {"buttons": [], "duration_ms":; visual=unclear; refs: 53d2316678e24f268a127c458ab5470e
- **160.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 90377bd583c14ccd935d11f3232f3036
- **160.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: ed05ca5ffa7449cd970b9d74a1ac06e9
- **160.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 56b71f33a1824661a74f73d115bc9e98
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 312}, {"buttons": [], "duration_ms":; visual=unclear; refs: 80d25051d15545f3853fdd3215a53b4c
- **160.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 7bd5cdf6d81a4274adfad27fcf08217f
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 311}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36755b0f1e074e29a9664e23b810c940
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2529cd3794f6432fa3023e72da77d1d2
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 310}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8529f7f57c6843669d47314b3a1655b0
- **161.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: 22d8f9de04594d25a5ee350a40b07040
- **161.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 309}, {"buttons": [], "duration_ms":; visual=unclear; refs: d58bede2172f4b5787a684a4eee59bb1
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfd55d577c3f4e6185d75e789ba7de2d
- **161.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 304}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a47b67a854642f992350b46e5ce30f6
- **161.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 301}, {"buttons": [], "duration_ms":; visual=unclear; refs: 727536717c6d453d918f6fbcf6d715d1
- **162.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bbd3e1d40c3a45b29c1c8789a62d8806
- **162.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 768e8a5d970440fca781888246716418
- **162.40s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: c2edcde083d94fe38e098ee73504992b
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 162.8s; refs: 491f871a03e5437f84288a25f3ab8bcb, 02671d192f0c4dbeb4c4e6d64cd60e9b, 0cb19b8f0f1f46b89b38317f26854a6e
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4193766cecf34e9092233c8fdedb470b
- **164.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3280; state="title"; refs: d4fa31bca08b4a8d8d89fc520df055d9
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3280; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: dc694e88fd1b460a9c91ed91a377742d
- **164.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1b8a9eb329c14aa69063ed3d060795eb
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 165.0s; refs: 5bfe0492e23d435587d35a290040ac23, 5a02ac6bba084c5bb4002cb831685c87, 6a4280a4b5714dee9115cd2e0a6163cc, +2 trace refs
- **164.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdd2138e128a4340bbd9c3b12a4364f7
- **165.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3304; state="active"; refs: 8339756e784e4f3581649ff5fa0b0289
- **165.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 166.0s; refs: 5dc422656614485bbfa97a74ecdaaa55, 0ef7d78a2dd043c0bd2e7507e424a08a, 7a96f24f2c6a4579ae123c430dcd52ae, +2 trace refs
- **165.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c18af879e76042b58365672176b04077
- **166.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3ba8fce49ef34125beaf2eb17615b456
- **166.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 4d1774a860d8438092a6116721dea946
- **166.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 22 times through 171.6s; refs: 34620347e5914da2b6acbe7349d3fb99, 40ab8cfa4cbf4ef5a5834afda0589e50, 7c692291edd44572b16862374daf0d88, +19 trace refs
- **168.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e761bd7c271041f4885eb3743415427a
- **169.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: daa92acfe2274360a76b43f8207937ba
- **172.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5278cba7cb1441e6bb4784e01057a7da
- **172.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 172.8s; refs: d7194303fc764878b5ccdc62f9d6ba52, d7892e12edbd446ba1d111066adc04ed
- **172.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8614d76c84944053b11656ddcb56d52c
- **173.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3460; state="title"; refs: 9a91b73369524d9c80868003c1539800
- **173.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3460; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 72697bd527d24f3bb562e9e72c35c6b4
- **173.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: aee6f552176c4020a7a5e524225144a2
- **173.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: cbb4642b79804801a2166f5fb7c4edb3
- **173.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3464; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 174.0s; refs: a1679b8babf5448db958a7dfe7fc0528, 7f07fc768007453e9dad3554479ed7d4, ccb4d1e7b2ca4899970af5012d659c63, +2 trace refs
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cbe001755404826beba2f2b2cbf1165
- **174.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3484; state="active"; refs: 87eb2f4508684cb39e4d802ce99c1c13
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 176.4s; refs: 00238f35400b40e6851cc1c024c624c6, 7cb9a9efa394469888d11069393cd2e4, 81f7442a791d439fa87980cd717fcef5, +9 trace refs
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d73747975c1641a4a6fac27bc5fecbac
- **178.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 180.8s; refs: bdd802b4cf314465a5606abf47bc3901, f34068321fc04ed2a62ca1b935570b30, afcc996e908e4960879f33e461098eaf, +11 trace refs
- **178.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: f70d1fe6006f46e28539254d18ab5e48
- **181.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 25b23593b8074b469d000e11ef704289
- **182.20s | G2** Lifecycle active->title; obs=gga-1:off_line:3644; state="title"; refs: e8dca54073c94d3fb98e08288f88da97
- **182.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3644; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1bd96b5b79f64e1d8bac1a07d7d18f43
- **182.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 07ae09f3c1d34b5cb39406145a654882
- **182.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9039e96129e446b0920ac75bb0c4fc7a
- **182.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3648; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 183.0s; refs: 274533c28875448f96c26e1107ea42a9, 4ac581cb97d242d1b9fa86a875f6a307, d9d3f31b7f61441589a2b43c4dc9f6b1, +1 trace refs
- **182.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5bad9c7f1064527956cdaf7f9901764
- **183.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3664; state="active"; refs: 566df11dc4014253aed42312ce7bd06c
- **183.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 184.6s; refs: 29525cd25b1b4228b9f0d84b69074a6f, 1fd446f6795c491d86df5d03ced651bc, 37ad8c6faa654ffdaa3eb17cf68ba767, +5 trace refs
- **183.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: ca79b8fd856f42409e23276360c7f674
- **183.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7d095293af034b9d99333d37e7cd244b
- **184.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: e4239c74662b47bba1d40130c33833c3
- **185.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 185.8s; refs: f1868f757fd4495f926adf0e60a9de18, 45017f5eb20e49ebabea6d2d9b839037, 8625a066fac8454a888ebd63da0030ae, +2 trace refs
- **186.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 189.6s; refs: a42a0f8bc4d24c53bd0abf31073cb227, fb4c06917aa94bdfbee0bf7e189c092f, e23b50b056ba47a794dce43fb36f048e, +11 trace refs
- **187.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: aecb587d4cce4ad7a24715aaadc731e1
- **190.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 473fd6c2060b4e3a9423c419aa5e6541
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 190.8s; refs: efbcbfc6cf8345979273520f823ed59a, 1b816fa156584ac8bd153a21bdd7b67a
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fc9a98e56cb14a82adeea544ebd881d7
- **191.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3820; state="title"; refs: b6b86fd5891348868178c3edc9eabf60
- **191.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3820; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a33ff92b9d544a3a9fceaa93680d6d0f
- **191.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3260797b6862450c8ba461a94a10d6ee
- **191.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 233152d02a8f4291b02d115200369734
- **191.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3824; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 192.0s; refs: dc08e0f45c62444382bc15c62b91aedb, 73a91d4080aa46998340ff2d60b60263, cabfeb385812431eab8cfb41e22606a3, +2 trace refs
- **191.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5017f17a25c54eac8d6ce41de5cd3fea
- **192.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3844; state="active"; refs: 057377dea4184aefaf0842379893ade0
- **192.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 193.2s; refs: 946c5f71247b411496823443f4480b89, d7881ac9e96841b38091a1abea539e80, 796fdf5288e0407bb0f93d3121a849c8, +3 trace refs
- **192.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0cc546351ed549728c5fbdf9766c6320
- **193.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 375411eb3e7841798f1c56fc52c071dd
- **193.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 80488e4802dd40af9e535d520a652584
- **193.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 21 times through 199.4s; refs: 12bce5cfe9464e01ad88b115b0280ed1, b40e4b06976940fb8654871dfa7b4f35, 43dc8b9e690b41369d7272e574488c15, +18 trace refs
- **195.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 77de84fb65564e5a8e3abadc8f9c084b
- **195.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ce15941256dc4d0380eccb3b2129fc33
- **198.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b94f4c937a3e4d1eba5c0070c74f5bd3
- **199.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c015f2eacbe41e3bca1647cc02fd755
- **199.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 200.0s; refs: 118214ef759544a7bdaf46b9004bde6e, 068d794912cd41ac98a2a8111c636a9a, 5d85b077371f43c188a5eca087beaf09
- **200.20s | G2** Lifecycle active->title; obs=gga-1:off_line:4004; state="title"; refs: db13b49954f740fda96197eab56f5fa5
- **200.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4004; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 50cacb45fcc4476ebb179b2a70213f79
- **200.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: dd1b99aaf3794151897474ce85015ca2
- **200.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ac33ad4b2191435b8ef86c0cbb26176a
- **200.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4008; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 201.2s; refs: 2a503a3a751544f4906ab54f832b5c31, ffd795052e5f4ce3ab743fbfbfa594ee, cbad2e58fd7c45e48cf0ef7d9bdd8c0f, +2 trace refs
- **200.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 65a8d172e16144ce95aaf6ff8da8c7db
- **201.40s | G2** Lifecycle title->active; obs=gga-1:off_line:4028; state="active"; refs: 1e8c22e176c748ac875fec1ade863ee5
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 203.0s; refs: 521b037e516441ff97a3a76ee880f7fd, 74efe0af455d44aca02157c4dfb7a9f7, 477eab7390a14a6c915eead4b8558338, +6 trace refs
- **201.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 363026cb74664b06ae369080fac2ea29
- **204.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 207.0s; refs: ade9373dfff84106b104f936887692df, 3250f32ad3ab481791d5cf0971001359, 67d17ef07bbf465c83f489998cbb137c, +11 trace refs
- **204.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 633e681b2c6d49e292070f4438a7fb44
- **207.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1c752fff750840c994052ab6dad4a34d
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 208.2s; refs: 154b49993b9d41f3b83a906e5a79a1b2, e8eb1bba189a4d07bfb4d5c8f2ac223e
- **208.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8e0aabd136cd43569cf7e63637a4dba1
- **208.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: e6b0b4111d0140598e91c618946af11c
- **209.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 209.2s; refs: 1dee26e00f894e86a4fe6089f2583adc, 0f12f38ccd064da0bae8ce63728cd14c
- **209.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 86860d1fef4440e18ce1ebcdcae80c04
- **209.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4192; state="title"; refs: b36f017ded644d92b090dd9277cec342
- **209.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4192; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 3103efe404b8453db5b33e62349ff101
- **209.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 31c2ffe804de45268b70e058c6fc8474
- **209.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e7cd890866c64d409f80376d9448127e
- **209.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 210.6s; refs: bece8040143e4f6eacf714a767a9e79d, 93b1baf48fbb4323be29643a1e9aa79f, 541e7fe6e4564deda822302a043c2b19, +2 trace refs
- **210.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 955c8d3d90ea4e959fccb0f357d3a0e5
- **210.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4216; state="active"; refs: 3caa54ee06894cf78b9f18ad36c73add
- **210.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 250fb0f830c74f3eb2deac3c85edb3e8
- **211.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: caf4d54bc96f45f6b1845dc1cde91dcb
- **211.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 246b50bb667e4fa39710dd477bf2928b
- **211.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: cae8787919de455ebd7cadebbe7f9682
- **211.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 8599a0e9370f4b01adde79e6dbd25d7e
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 03d89770c2b1452ab0aaa29050f0d90f
- **211.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: f2c26371bb9749f0834f842e03ef1562
- **212.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: bd9b60c2531646ea853a0d29c203b39e
- **212.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: a330f2bd47804fe1b7da06d4b33638a3
- **212.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 16 times through 216.4s; refs: 9d13c582757340b2a13a79cade4cf15b, 0478a91762a145afa8bd1dc7a3956c9e, 552cfebba276487cb718470a7e679a75, +13 trace refs
- **212.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81d176a19b1341318272699536e5eefb
- **213.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0eae8405c607425ca10de0ad27028b5e
- **213.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af8869ab7ce64c0fb443467a397cc440
- **217.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 71ce50f9a9014b9bbe6deb90a82afa05
- **217.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 8cd8156a74f84b4c80c7f191868ba2ec
- **217.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83b86185f6cd41b7a4368d0dcae98312
- **217.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 217.8s; refs: bba52718029f4366bf164f8ad6727181, 61adff472b9149d186c62f2fe9eaf634
- **218.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: b26b453cc4b44ecbaddc0231a864a930
- **218.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 218.8s; refs: 85ef45c322db47e8a9ebcd2f9bd01e6f, 69d27e836ffa464dbade25ba7ac10e38, 2ecbdd3b6ca448a89fff62e4194a3d0c, +1 trace refs
- **219.00s | G2** Lifecycle active->title; obs=gga-1:off_line:4380; state="title"; refs: 444bc9e930324535af1f57997264a0c0
- **219.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4380; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d92531120a2d4e3495b87ecaeedc4658
- **219.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 896ac0a97cfc4d8b975ae935857d9346
- **219.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4ca57df1a0ce4edabad493181b8dcd9e
- **219.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4384; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 220.0s; refs: ba97516d603c47659eff6b17fb28c6ed, 00022eec0a474a03aee4d2fb780495ad, 8b5045f0f0644e13a488ebf6e3649630, +2 trace refs
- **219.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5d0ba4b84db4a74868fe8d71b176418
- **220.20s | G2** Lifecycle title->active; obs=gga-1:off_line:4404; state="active"; refs: b44a03276eb64cbdbf4dfde3fa73ec2d
- **220.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2aa4daf14794f0faeff76645e370a22
- **220.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 3a80e827af67419fa6be6ad1bcaa9611
- **220.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a0850cda531469583894df3d6fe32bd
- **220.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 223.2s; refs: 1ceb6d287b504cf8b395fd4e9d98fbb7, 03250ba261404f4ea483669cafd73b4b, e6fb3ad295b94ec6ba29f1aa7ae36c5f, +8 trace refs
- **222.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 74252f2c3467493ca75a4e5d51f14e57
- **222.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac4274745341429c9797a052e57d2c63
- **223.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 1005b8746099432baa91b2e83ab1e095
- **223.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 12 times through 227.0s; refs: c7f991f95e0f4aa4b5c76d7e243a8a70, 771f086a0b9b49daa56d90677b9fde1f, 11b9df6889b54a76a595fae6d10c638b, +9 trace refs
- **225.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6bd9fe58f0824bf4ae91c34c3995cdfe
- **226.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb3b28adf15a4150b0b78a9157d0d82c
- **227.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 509be08e6b93403eb7dc98f58eaa8353
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 227.6s; refs: 600635a5a9b545a6b90c654b37619c78, cdc84c7c232d47659d2d322db789a4f8
- **227.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4556; state="title"; refs: 8324075113be4c82b368bbabc64fc0dc
- **227.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4556; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b7b93ae0e12f4f6e8429fb768580a0b1
- **228.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7243c10a96fb41f49ac8dbba90f9760e
- **228.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3ca1c36dca374b79801ae9d20bf78449
- **228.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4560; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 228.8s; refs: e2a0389dfd12401cacccc454a1919c35, 85f79d645f9e4f1bbff6402c3a389c5c, 0909f3add71149ae905d8ee0a19ea2b2, +2 trace refs
- **228.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4e46c4ecf9da4f038d0b7c331271bcd8
- **229.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4580; state="active"; refs: e8bc02edf23d4dbdb82f1d9e7725014c
- **229.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 229.2s; refs: 1b9f1645889c4b62bdd64f69a954cc1b, 10d0de8bf08745499797963d433328c0
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1d7aa3f9ddda4374aa6bbc299a0b78aa
- **229.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 229.8s; refs: 6c351e67cb2f47339e87eaa0722969d8, 673cc6b4519c40c3bdf1637290f4ac14
- **229.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: b12bf8d990f8494fab50a7a2ee032792
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 80b7b88e7bfa455fb31f372eb4e42020
- **230.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 231.0s; refs: a223bd7658b341c891cecc0f07d5d7a1, 014f015146ed415c97a9d3fb9c6e786e
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8bbc74240cac4e7bbd6602e2133df2fe
- **231.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 637996c143b444afbaf2d942720c7c23
- **231.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1954dac42d06462f97cace6a05a2b9bb
- **231.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 231.8s; refs: 97c67c004c084fc0852554ba0835c636, 733390b653ea47ddb05946005afc7a22
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: c53da9544c6f466693f125454a817819
- **232.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 5a5f734e627b424cb009109747122632
- **232.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e2b69beac594344866726a6c3879b7c
- **232.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: c7113cb788c34c468c64d97303f28648
- **233.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 29f2426105794153bc65ea123f7cdbad
- **233.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 41d3e48c172749698824fd9c08c81bb8
- **233.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3bb89d02f3ad466082e6752a9d4926a3
- **233.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: f858e8fba4c148b39d923c04ff2e9ca4
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86dce0aaa8ef4272aecc4a046a932cea
- **234.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: afd5a757167a40148aea9c0cc83c759b
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 213e0061d6b0465fb7a7e7ff99a97cae
- **234.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4aa4b304591843818fc603868cfafc31
- **234.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; repeated 2 times through 235.2s; refs: 0e933e8a4f484c3788bfe2ebd16a3074, e7b85ecd96a64f6c9d1d9edf317c63d7
- **235.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 1bc7790a41644ef2a2cb447823e93406
- **236.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 05f12de27dba451ea9f50d014508b062
- **236.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 7d8136efec1d4597a6cf853716f403fb
- **236.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4732; state="title"; refs: 4f5e9d054ea947e4a8e5e48ba550a616
- **236.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4732; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 432c636796ff4e02a3eafd60ff40d8de
- **236.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 666d958ba88c43ae9aa19900cb8fee19
- **236.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 17dce6a08d9c4082a28d76a175cb78ed
- **236.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4736; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 237.6s; refs: e1ee94a8d55242759e8b1eb90149aa1e, 64d78a6d988f43e0badbf39af27e67e0, 0e96923b2fe5460fad61f7c58227353d, +2 trace refs
- **237.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45662fcfe2dd40809866c21f48880b35
- **237.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4756; state="active"; refs: cd772f6dacf244b6b2bf16392b9152c3
- **237.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 238.0s; refs: b645bb2d4e734dd39904e8c3b884df39, cc9265778bf145b192a9bbd58a92a39b
- **238.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 213667378f6b45098568d6b4983fca43
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8be7aace51a4d8fbeba790aac2bc4c6
- **238.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 2df810ca5e3043ac84682aaf8c06ea8b
- **238.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 239.0s; refs: d6fa8f4a0d5946b3b29d6de8eaf42cf5, af80b3f3733b40fea5cb3f10e0167242, 873fca2c8089406c9534b490776ce144, +1 trace refs
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 0a2132a379d243bc90979a0253dcd75c
- **239.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 782ae2aa3e3a43adbaebcb3dc92ff8c9
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 242.8s; refs: fbde7f264dbd42df8f0b8e34b2ba15fa, 647107125def441ea32b4d19035ec93e, 47901a2b486f4fea82c4eb855ce93745, +11 trace refs
- **240.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d40733834b894dc98db07d62ff3e7773
- **243.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 790f987d45c04059882e80647e19b56f
- **243.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 31140330071543579c520d70031511a8
- **244.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39d9dc48d7134948a0b32031256053c3
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 244.8s; refs: a41abfe42039471aba7d2eeb04a16438, ddf643d16079469a94647c0701d2f457, f160b660137f40c287bb91df932f6845, +1 trace refs
- **245.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: dd6f8dcaa609493fbdf70fc7f247fa1c
- **245.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 245.8s; refs: c90c95f547eb4c069255bf2ea8ad649d, 074cf00dc3ca46639a0a29237b0d6a7a, c305da6d4074443da6c36b155a1a1a60
- **246.00s | G2** Lifecycle active->title; obs=gga-1:off_line:4920; state="title"; refs: ade191bd65af46a283e125e61c82155e
- **246.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4920; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c7b057030e284586a3cc860be8b7f87f
- **246.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d5e704c49beb494182cafb2a99101b52
- **246.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fc2cf5ce85f14395bc5434d22337ae96
- **246.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4924; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 247.0s; refs: 252765209a77458e855be124cff8a00f, 372ee141fa3144a0b108baab332c3f89, e1adf9bbb3cd405e87bb989026627abf, +2 trace refs
- **246.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1ef373ebbb0b417880b0ddba9fc13329
- **247.20s | G2** Lifecycle title->active; obs=gga-1:off_line:4944; state="active"; refs: 41a5ce91fd7448e98ae24a65089ce0ef
- **247.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 248.0s; refs: 81def0f37bb44d7080eeb34216b95bfd, ef7ef1671d104c2688fcff5593d48b60, f60ad6254bc5487a9218192566bcfb41, +2 trace refs
- **247.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4027c9d29fbf4ecf86e5b8dbdd991391
- **248.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 249.2s; refs: ec5de23aa2d24248bffb8d47ecfb7f9c, e82a0dc08d0f421fabc689e0f53bb2cc, 51cf4a7883a74342b14a917f1c75935a
- **249.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 87bdd483b93044a18d505aacd349d584
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 146ee234f16a42d6b2baf89550c790f6
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: d2beab37817f4614aefd264459f8d8e5
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 250.6s; refs: f95e38970c754989b6859ca98435ecb1, b94ad948c81f4d78ba318c09c2f8e75c, 7edc84cd642e4dc4abea07fd72ad8730, +1 trace refs
- **250.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 93ef334519ec41a1b9eaa57e8a8a2ea7
- **251.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: e3b5a6cad9a54178a9592d53929c998e
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 252.0s; refs: 9ee7c863db9d47be803a721cfd1f66c9, 116813e2447b4e808b5eaa867b981fe8, f47e4461f5804adbaf6786bb6c917d22
- **252.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a816230fd2184f6883c8dc9082f8f237
- **252.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: b9a501aff56240c8926c1bdd52e6e37e
- **253.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2b3306037fad4bcfb7a144f2feeae685
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: bb44c5e998954590a13ed801c14cfd4a
- **253.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 3d8e7a6c7d6f4cbeb1ffbb4ac84f7231
- **253.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 254.2s; refs: bf5b7d789c81487ab2af566f4c3c45e4, 06665204403d453da72fca8d4477483e
- **254.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 2b4227a8d92e4fb08e5135d7533f4fb6
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 255.0s; refs: 013f54732d524ad1bbd800322a86a028, 681fc2f017e540e0972a8146c4031a0f, c1ef3e708c0a424f897103bfb31bb80b
- **255.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5104; state="title"; refs: 1c3d73ffed4d49e6b5747429cb1c14b6
- **255.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5104; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7d26e8157b9c42f79be629b60d5622d4
- **255.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d7f9d8f4aba94f9d89ee322a964eae56
- **255.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 069fd76fa20442e7888d194c4a364694
- **255.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 256.2s; refs: 095951d8279c4a66aa06d964a56480a5, f1eac3264b4943edb5474c4b99b5b65c, d722152c61dc4e80921489a619f713e8, +2 trace refs
- **255.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5b7fa59aa65439292ca2ff62ace31b5
- **256.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5128; state="active"; refs: 3a453ee45e5d4cc69563b16b184a88ad
- **256.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 256.6s; refs: 0abda1951c8f4f9fb69f0f964bfdffae, 59cf7d4b77f042f0a29dce544f552b77
- **256.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c7e9d27325864602bc1ca7a289993a3b
- **257.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 30b5a711f42a410d8a36c2152391bbc5
- **257.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 39cf8cdf8a58481f982cf4a2bd46ffac
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07ac7eb89c344c7d99164f73260730a9
- **257.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcf48a22ed9749f19eec8861ee77981e
- **258.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 1959b81f6a574ffc8a497e8682e05fc7
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 436eb9033bcb4d219910513345f0c90a
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 261.4s; refs: cbc8576541514efcb4550f99e58bb32d, d6fb34ac27e04db4b397290f0832617b, bbf1d41118204fb9a02edf675847eaa7, +7 trace refs
- **261.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fcaced4499b648edae442cb86d4150aa
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4d532ec67d64128b37ea75cdd80e1de
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 6da5f0df43484c22959b7e64b0b7a3f0
- **262.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 262.4s; refs: 5f9241b35e56425e9d4b20df892f83cf, 737d1af919f04f4bbaf546b7167bea21, 368f0b1f6d7b419d8a45b4b0908fecd9
- **262.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 985082e01e60439cb8e97d0cc6931ddf
- **263.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: eb597d9ef02e4c2cb6db75105f7c62a5
- **263.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 263.4s; refs: e67bb74e981847298392b025741d43df, d692b3e6323b4ef8ac65380fdd6bfa52
- **263.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 97b5b18d9e7342aca2834c8063c99873
- **264.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 264.2s; refs: a62b053107484910ada391a7a2c07b7d, 6c0271bfe5fc4d9d87c28274854c74b6
- **264.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5288; state="title"; refs: 106ba0a8ebce4401820ab4b1c42c1a85
- **264.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5288; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1e60f1bf29f54bd39f353445dac5c303
- **264.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1874e0e6bb864fd2b783357cde3af723
- **264.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b1b912dc038941ce98cd797a2ea25040
- **264.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5292; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 265.4s; refs: 0905081140144cf39443c70a7488c9c1, 0f3f9ab0e3ac4f24a7824af96e871c37, d6c85c7b0f9043f7a128fc1af355e7dd, +2 trace refs
- **264.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e48d2d23d50c433d92cb0ec5ebf4613e
- **265.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5312; state="active"; refs: 85915bb0425c40c1a1c8440cc994ff5e
- **266.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 268.2s; refs: ca44ad6f5bec4219aeff919ca92abde5, bf082897a4ae4997a25e2a80e4fefd26, f1f04518e7e24bd49a77551891251fc1, +7 trace refs
- **266.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: a80d80719140411d8b39f158a4e4ee6e
- **266.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fdfb29a85b20486fa0d198684059fb1a
- **268.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: f749c9fd1a764fc5828a17abe06b6253
- **268.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5376; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 12 times through 271.8s; refs: 2b15be8372cc4128b822018c94aa4b89, b99ef844600d4d1fa9a68ab6566499d3, e39007b4928b4067b53c50618daeeb14, +9 trace refs
- **269.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: abcf9e7c3df44e308e73a957ffe025f6
- **270.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3fb9a2b44a784c9faf2e7ff7be6f12a5
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: e86cbb2ba670403f991f2f067b238870
- **272.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 9aafc2e22dc246b8a1b8449f68940532
- **272.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 8e765efeb9374b5a820c4546aa26ad7d
- **273.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 97ff907ee2b14a10a6f085812a24fa13
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5d35ab04509b40bda9fd4f3330854218
- **274.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5480; state="title"; refs: 80388198a6584d41aa3a9aaf52e97a7e
- **274.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5480; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 635976f2ccea477984c13462a6bd4095
- **274.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b31061e47aa4499fb57d8646aa84ab38
- **274.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a9d6d647b52c49dd9e3be2f354e4b91c
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5484; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 274.8s; refs: 8a51267fa9d3465eac4d6442b35fcd21, cbcf27e66cc249519db3d5c4d8dad05d, 84aed2c42bbb4190aa8c2ca617c04c3a, +1 trace refs
- **274.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 998249c56a1f4171bb109e6219cfb5fd
- **275.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5500; state="active"; refs: 1bcca422a08d4b45b9d49cfbb75964b5
- **275.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 81f2c5a2ed7c4595a1dd9658f5a42361
- **275.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: cde0fed1f83a4cbd971daa97efb7a10c
- **275.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 83f81b63cd334288ae94b656b54e1d4f
- **275.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14caf780a334476eb804b12292a4700c
- **276.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: def68f91bd894c65bb8ffcfc492f5673
- **276.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6a95ae4256f4a4d9de89e32e4609bd1
- **276.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 47ca5d34c6c443759318bd9acaf09dd4
- **276.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5536; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 26195a069beb4fffbd4dba5ac26e4a6b
- **277.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b32012a5462d4147a5c4ec370331911d
- **277.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: ff11bc39e1f84e5aa27ab2fb53a2f73d
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 279.0s; refs: e084d2c303104437a9206cde39be736d, ef124379b38049d792829e0ef3e7a801, 335d2a5735b54a5b8da4409637c50c4f, +5 trace refs
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: c4c8324bea7f40ab9e87d0bf5d7681b1
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 282.4s; refs: bcfd816e1a2f4c58a6a53ae988437e8e, a3e98e0bac9e4e2ca9da9112b7307d3f, 881906437c554fc8aa17c2f931ef997a, +7 trace refs
- **280.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bddb76c449a94657b7d8de5f83265a7e
- **281.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ecba28d0b7f46eebcbdbdd9aa24a085
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 78b32b65f13440a0a2e2c31292ba7a65
- **282.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: f20f18787f864ff882ddc791419b9cb1
- **283.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5660; state="title"; refs: 360b042a668d41f4b17ce20230ce7e75
- **283.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5660; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1689870686634f05bb7f50d27f46a69b
- **283.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: aca4cc1f12be48329c0e3926971a6f05
- **283.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 61d0799a35084416829192ca3c119836
- **283.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5664; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 284.0s; refs: f4a33415a1ad4c0cb32e6e30c0f6dbdb, 372dbc08ea4d496caa811737ed01c2b8, 563fe9248701403db1e421962116fc4d, +2 trace refs
- **283.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71f043c56263492abb4d2a1076f4c7b0
- **284.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5684; state="active"; refs: 9b262f40eae148a2ba3ba2eedcd0537f
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61844b286c544560bb40bf34338344ef
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 414f2200ddcd49e68e8639fee90bed00
- **284.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6029ce9c7eb44553a8da96cad0cdbfb3
- **284.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 26e7772f093e43f6a19fa47fa83b7276
- **284.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 10 times through 287.4s; refs: 0e994d0fb4534077b88936ea41ed1e81, c130a901fdd64d16951bf2e915194677, abba575dd6a141028ca9d7ea0a0d0cbd, +7 trace refs
- **285.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: df373a152f9c44328810923b758f02f3
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1c068da1ee714553b2d41f96681758cf
- **287.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 0c6a222ba54e43ca9364bebc8a10acd2
- **288.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 98ea2d5d9d534416a383da653e7059d5
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: a7ad0824fcbf47a48c2110c68986fa6b
- **288.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 289.0s; refs: 06787c632dd140bf98bedbc7030db3d5, d772f2ece11a428f96b9cb8caa78e775
- **289.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: e02744b8175c4f8790efd79e538bb512
- **289.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 320, "y": 298}, {"buttons": [], "durat; visual=unclear; refs: 122577757f2743c29743c6ef86703135
- **290.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8ded75134f704a19bfc8116e9183c3e3
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 291.2s; refs: e8b72cbc933940bd8251519a7f8811fa, 6080bb0adad14040826cb86b523b2bbd, c85ff929011e48da8e3f21a6154b3739
- **291.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c360b587e7b34df5b97b8744b32f0b6c
- **291.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; refs: 29ca0a44007a410dbb32d743592bbdca
- **291.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 292.0s; refs: e16f5844a56144799e1b28f7b68e3490, 631dd3b5a9214613a9d2f1d9b8ee65a6
- **292.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5844; state="title"; refs: e8f8fae80e3f491bb3f70eeec40ad6fe
- **292.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5844; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7c980f5470fa43729d1c8254902e4209
- **292.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f9dafaae05544aa5818f02e6137d8a94
- **292.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c3c1ffd80f2c467486c6c9395a9e34a8
- **292.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5848; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 293.2s; refs: bfac8605624b4b8b921ff88805adfd17, fe193408c2f04f62879efe5d0f4003b4, 04b875fb097744eb9ce169c17b789041, +2 trace refs
- **292.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 59d289f1580a4da7992732fc1b6a0aa0
- **293.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5868; state="active"; refs: d03c03fe02ab43d5b6b34d98d9a5ed5d
- **293.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 293.6s; refs: a1e4ff6d097741e59a370cf8c2c47304, 3d7d8a1f414c464d8c229736b4b36bd9
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fd29203a97004b468e11ab289f3f1a62
- **293.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cb6fc4c39124e40bad20617b4b7447b
- **294.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 298], "release_at_end": false, "start_f; refs: 2297cedbc9384480bf803e409e5393ef
- **294.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 298}, {"buttons": [], "duration_m; visual=unclear; repeated 21 times through 299.8s; refs: 2e142c7a585e4cf383fb79396878195a, a3dacafddc1541acaf08fedd4b9b57e0, 2db92b125f5a46af8c0fa539ce0ff0d2, +18 trace refs
- **295.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f60c529ddc24f3da9ff2b50f6afc287
- **296.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d84858e87b04d9b84121c41edb6eb08
- **299.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fce8427920274e50b21d7552289daf51
- **299.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b50a6af7db8424e8d2b5f0b31895298
- **300.41s | G4** Inputs released during interruption; refs: 431a22c567f241cb91c6e116a7ad22d8

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `33.835s`; investigation duration this resume: `179.113s`; cumulative investigation duration: `366.851s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `4`; reused results: `2`; remaining budget: `1369.738s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| R09-01 | incomplete | incomplete | 50.957 | 200.0 |  |
| V81-05 | complete | complete | 128.157 | 200.0 |  |
| G3-VISUAL-QUALITY | incomplete | incomplete | 121.478 | 200.0 |  |
| V10.2.76-B01 | incomplete | incomplete | 66.259 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


