# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "lumine2-cpu", "benchmark_version": "V10.2.72-lumine2-cpu", "duration_override_s": 300.0, "duration_s_per_game": 300.0, "games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "headless": true, "model": "Lumine2-EN", "reasoning_effort": null, "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: NOT_APPLICABLE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: V10 spatial world modelling is disabled by the execution profile.

### S-02 — Validated player identity evidence: NOT_APPLICABLE
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: V10 spatial world modelling is disabled by the execution profile.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": {"count": 4, "samples": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 4, "expected": 4, "missing": {"count": 0, "samples": []}, "run_id": "lumine2-cpu_four_games_300_seed67_promptfix_02_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.07835976401337318, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.07835976401337318, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "incomplete_reference", "compatible": false, "reference": "V10.2.70-lumine2-cpu"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 58287, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 4, "samples": [{"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 357, "inference_events": {"count": 357, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.28118052300123964, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009829386995988898, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.29226197001116816, "observation_id": "gga-1:asteroid_capitalist:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.15461476999917068, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0071692210040055215, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16220788699865807, "observation_id": "gga-1:asteroid_capitalist:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 1.0173474329931196, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.009535454999422655, "image_source": "observation.image", "image_width": 1152, "latency_s": 1.0271777010057122, "observation_id": "gga-1:asteroid_capitalist:24", "observation_index": 2, "raw_output": "<|thought_start|>The Asteroid Capitalist title screen is currently displayed, with the game description, control instructions, and creator credits in the center, along with a prominent \"Play\" button at the lower center. Based on the earlier reading, I understand the overall mechanics: this is a minimalist action game that offers a back-story and control tips through on-screen text, without unnecessary UI complexity, mainly using mouse and keyboard to control and spend points. To start the game, ", "reasoning_context_rounds": 0, "reasoning_emitted": true, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.18427773799339775, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010888986987993121, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.19543246300600003, "observation_id": "gga-1:asteroid_capitalist:48", "observation_index": 3, "raw_output": "<|action_start|>-5 80 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}, {"elapsed_gameplay_s": 2.8, "http_request_latency_s": 0.1758067119953921, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.010104243003297597, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.1863089120015502, "observation_id": "gga-1:asteroid_capitalist:56", "observation_index": 4, "raw_output": "<|action_start|>-15 35 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 1, "reasoning_emitted": false, "stage": "action_translation", "state": "completed", "status_code": 200, "valid_empty_action": false}]}, "model_calls": 357, "owner_transitions": {"count": 62, "samples": [{"from": "cpu", "observation_id": "gga-1:asteroid_capitalist:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:344", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:444", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:asteroid_capitalist:544", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:asteroid_capitalist:644", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 23997636, "dropped": 0, "dropped_essential": 0, "events": 16281, "finalized": true, "flush_complete": true, "flush_duration_s": 0.006431626999983564, "instrumentation_overhead_s": 0.7095162968034856, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 949, "saturation": 0, "serialization_s": 0.26139430837065447, "total_instrumentation_overhead_s": 0.7095162968034856, "trace_bytes": 23997636, "trace_writer": {"bytes_written": 23997636, "dropped": 0, "dropped_essential": 0, "events": 16281, "flush_complete": true, "flush_duration_s": 0.006431626999983564, "instrumentation_overhead_s": 0.7095162968034856, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 949, "saturation": 0, "serialization_s": 0.26139430837065447, "total_instrumentation_overhead_s": 0.7095162968034856, "trace_bytes": 23997636, "write_errors": 0, "writer_busy_s": 0.6954597203584854, "writer_terminated": true, "written": 16281}, "write_errors": 0, "writer_busy_s": 0.6954597203584854, "writer_terminated": true, "written": 16281}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 387, "inference_events": {"count": 387, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2662265379913151, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.013893497991375625, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.2806405640003504, "observation_id": "gga-1:blarglike:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.15229505699244328, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.008266112010460347, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16088419500738382, "observation_id": "gga-1:blarglike:32", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.1517870529933134, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00644777700654231, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15855988999828696, "observation_id": "gga-1:blarglike:40", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.4, "http_request_latency_s": 0.14990885699808132, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.003938103996915743, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.15411414300615434, "observation_id": "gga-1:blarglike:48", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.8, "http_request_latency_s": 0.15406302700284868, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.006347118003759533, "image_source": "observation.image", "image_width": 1152, "latency_s": 0.16075713699683547, "observation_id": "gga-1:blarglike:56", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 387, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:blarglike:32", "reason": "active_gameplay_confirmed", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:96", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:196", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:blarglike:296", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:blarglike:396", "reason": "ownership_watchdog", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 17584106, "dropped": 0, "dropped_essential": 0, "events": 13670, "finalized": true, "flush_complete": true, "flush_duration_s": 0.005612280001514591, "instrumentation_overhead_s": 0.6670874269620981, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 869, "saturation": 0, "serialization_s": 0.23277933252393268, "total_instrumentation_overhead_s": 0.6670874269620981, "trace_bytes": 17584106, "trace_writer": {"bytes_written": 17584106, "dropped": 0, "dropped_essential": 0, "events": 13670, "flush_complete": true, "flush_duration_s": 0.005612280001514591, "instrumentation_overhead_s": 0.6670874269620981, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 869, "saturation": 0, "serialization_s": 0.23277933252393268, "total_instrumentation_overhead_s": 0.6670874269620981, "trace_bytes": 17584106, "write_errors": 0, "writer_busy_s": 0.6677265289763454, "writer_terminated": true, "written": 13670}, "write_errors": 0, "writer_busy_s": 0.6677265289763454, "writer_terminated": true, "written": 13670}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 334, "inference_events": {"count": 334, "samples": [{"elapsed_gameplay_s": 0.2, "http_request_latency_s": 0.2843679270008579, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.011092853004811332, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.2960219110100297, "observation_id": "gga-1:cavebots:4", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 0.8, "http_request_latency_s": 0.16182649199618027, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0076995819981675595, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1698917689936934, "observation_id": "gga-1:cavebots:16", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.2, "http_request_latency_s": 0.16232673099148087, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.007259256992256269, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.16982941300375387, "observation_id": "gga-1:cavebots:24", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 1.6, "http_request_latency_s": 0.17384779600251932, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.0070327019930118695, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.1811519470065832, "observation_id": "gga-1:cavebots:32", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 2.0, "http_request_latency_s": 0.1636550709954463, "image_height": 720, "image_original_jpeg_reused": false, "image_preparation_latency_s": 0.00864642699889373, "image_source": "observation.image", "image_width": 1280, "latency_s": 0.17261310199683066, "observation_id": "gga-1:cavebots:40", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 334, "owner_transitions": {"count": 60, "samples": [{"from": "cpu", "observation_id": "gga-1:cavebots:4", "reason": "lumine_gameplay_policy_selected", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:64", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:104", "reason": "visible_progress", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:cavebots:204", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:cavebots:212", "reason": "visible_progress", "to": "lumine2"}]}, "tokens": null}, "bytes_written": 9106196, "dropped": 0, "dropped_essential": 0, "events": 9047, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0040642739913892, "instrumentation_overhead_s": 0.3931724198773736, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 507, "saturation": 0, "serialization_s": 0.1607868475257419, "total_instrumentation_overhead_s": 0.3931724198773736, "trace_bytes": 9106196, "trace_writer": {"bytes_written": 9106196, "dropped": 0, "dropped_essential": 0, "events": 9047, "flush_complete": true, "flush_duration_s": 0.0040642739913892, "instrumentation_overhead_s": 0.3931724198773736, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 507, "saturation": 0, "serialization_s": 0.1607868475257419, "total_instrumentation_overhead_s": 0.3931724198773736, "trace_bytes": 9106196, "write_errors": 0, "writer_busy_s": 0.5410907821787987, "writer_terminated": true, "written": 9047}, "write_errors": 0, "writer_busy_s": 0.5410907821787987, "writer_terminated": true, "written": 9047}, {"agent_metrics": {"cpu_lifecycle_takeovers": 0, "cpu_recovery_returns": 0, "cpu_recovery_takeovers": 0, "cpu_visual_assessments": 0, "inference_attempts": 478, "inference_events": {"count": 478, "samples": [{"elapsed_gameplay_s": 0.4, "http_request_latency_s": 0.2081152979953913, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 5.3921001381240785e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.20869069699256215, "observation_id": "gga-1:off_line:8", "observation_index": 0, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.0, "http_request_latency_s": 0.09792066899535712, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 1.0068994015455246e-05, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09813969999959227, "observation_id": "gga-1:off_line:140", "observation_index": 1, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.2, "http_request_latency_s": 0.09826152799359988, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.172988262027502e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09855430699826684, "observation_id": "gga-1:off_line:144", "observation_index": 2, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.4, "http_request_latency_s": 0.09833855299802963, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 9.116993169300258e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09865270300360862, "observation_id": "gga-1:off_line:148", "observation_index": 3, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}, {"elapsed_gameplay_s": 7.6, "http_request_latency_s": 0.09844806900946423, "image_height": 640, "image_original_jpeg_reused": true, "image_preparation_latency_s": 7.634007488377392e-06, "image_source": "observation.image", "image_width": 640, "latency_s": 0.09868035500403494, "observation_id": "gga-1:off_line:152", "observation_index": 4, "raw_output": "<|action_start|>0 0 0<|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_sep|><|action_end|>", "reasoning_context_rounds": 0, "reasoning_emitted": false, "stage": "action_translation", "state": "completed_empty", "status_code": 200, "valid_empty_action": true}]}, "model_calls": 478, "owner_transitions": {"count": 64, "samples": [{"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:2952", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:3052", "reason": "prolonged_visual_stagnation", "to": "cpu-recovery"}, {"from": "cpu-recovery", "observation_id": "gga-1:off_line:3092", "reason": "lifecycle_title", "to": "cpu-lifecycle"}, {"from": "cpu-lifecycle", "observation_id": "gga-1:off_line:3152", "reason": "ownership_watchdog", "to": "lumine2"}, {"from": "lumine2", "observation_id": "gga-1:off_line:3180", "reason": "lifecycle_title", "to": "cpu-lifecycle"}]}, "tokens": null}, "bytes_written": 24039246, "dropped": 0, "dropped_essential": 0, "events": 18308, "finalized": true, "flush_complete": true, "flush_duration_s": 0.008148098990204744, "instrumentation_overhead_s": 0.6579494610487018, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1123, "saturation": 0, "serialization_s": 0.26432211308565456, "total_instrumentation_overhead_s": 0.6579494610487018, "trace_bytes": 24039246, "trace_writer": {"bytes_written": 24039246, "dropped": 0, "dropped_essential": 0, "events": 18308, "flush_complete": true, "flush_duration_s": 0.008148098990204744, "instrumentation_overhead_s": 0.6579494610487018, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1123, "saturation": 0, "serialization_s": 0.26432211308565456, "total_instrumentation_overhead_s": 0.6579494610487018, "trace_bytes": 24039246, "write_errors": 0, "writer_busy_s": 0.6819885548757156, "writer_terminated": true, "written": 18308}, "write_errors": 0, "writer_busy_s": 0.6819885548757156, "writer_terminated": true, "written": 18308}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4852, "mean_s": 0.054163, "p95_s": 0.0715, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4321, "mean_s": 0.07237069755636961, "p95_s": 0.3938884570088703, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 4852, "mean_s": 0.119929, "p95_s": 0.2715, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: FAIL
Expected: No action execution errors or decision timeouts occur.
Observed: Action errors or decision timeouts occurred.
Value: `{"result_errors_and_timeouts": 366, "trace_errors": 366}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `2b854af000ea47f5bc323f16e2c0ded7` at `0.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `d44fab4989d64766b8b819514ede7860` at `1.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `95a3d2cc4e5048439577382f36bd1f96` at `10.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `5ae4c698fc4a4cc9839bc2242e3701d2` at `23.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `be8b92a21b374a0e983283d157b0341d` at `23.6s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `1202bbb5ba7e4ad38521ea1505cfed7a` at `26.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `c6035b34622a40a8ae8e617b9c14473e` at `36.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `0aa5cdb2149749ce99f949890c0025ca` at `42.8s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `432ede82b49d49c491da215fbc1c0bd8` at `44.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `b3df26f595ff4cc99ec2e0ea98fa2a09` at `51.2s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `850cb651b76a4da99ae3d322c015fbae` at `55.0s`.
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `15c2d0caa4d640a59ac7b72c91bbb97b` at `55.6s`.

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 1556, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 1556, "valid_empty_actions": 693}`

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
Value: `{"count": 8, "samples": [{"duration_s": 14.0, "end_s": 70.2, "first_observation_id": "gga-1:blarglike:1124", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1396", "lifecycle_owned": false, "preceding_execution_id": "690a3a2727c64560a95ca42ec026e609", "start_s": 56.2}, {"duration_s": 9.2, "end_s": 82.8, "first_observation_id": "gga-1:blarglike:1472", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:1652", "lifecycle_owned": false, "preceding_execution_id": "639c86e4455d4d09a2d80bb240cdd627", "start_s": 73.6}, {"duration_s": 23.6, "end_s": 151.6, "first_observation_id": "gga-1:cavebots:2560", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:3024", "lifecycle_owned": false, "preceding_execution_id": "c798c1ad2d244b41a92e73f852df15f6", "start_s": 128.0}, {"duration_s": 17.2, "end_s": 179.8, "first_observation_id": "gga-1:cavebots:3252", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:3592", "lifecycle_owned": false, "preceding_execution_id": "ecf93782f9a74530ae4ddc5ebad6de7b", "start_s": 162.6}, {"duration_s": 36.8, "end_s": 217.4, "first_observation_id": "gga-1:cavebots:3612", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:4344", "lifecycle_owned": false, "preceding_execution_id": "3e210199d2e9442687298d38f6f1e528", "start_s": 180.6}]}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4f751ecb1f664e8680469b3da0eecbc2` at `56.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90cd655ea68f487d845e927a4c70fa15` at `73.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `1e08b9d8dc97485993d346b8bd3b5e13` at `128.0s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `e49cb8328c9740d1bb8964c00cbdc888` at `162.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `715a8d869f6d4788b9e492a983052d10` at `180.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `3a6cd1a9c7c24c3682e768ec79379fd1` at `218.6s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `49180e0c3ee14c7faeecb81a15a1657a` at `250.8s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `063865d80dfb4be2933d2692217b86db` at `282.4s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 977, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 994, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1019, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1331, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: FAIL
Expected: Completed high-level action counts reconcile to executor events.
Observed: An action count exceeds the observed selected non-skip decision count.
Value: `{"accounting_faults": {"count": 2, "samples": [{"effective_actions": 1155, "game": "asteroid_capitalist", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 902}, {"effective_actions": 1146, "game": "blarglike", "issue": "effective actions exceed selected non-skip decisions", "selected_action_decisions": 902}]}, "asteroid_capitalist": {"completed_actions": 661, "completed_programs": 75, "completed_without_physical_dispatch": 6, "cpu_opportunities": 977, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 797, "effective_actions": 1155, "physical_inputs": 5998, "selected_action_decisions": 902, "selected_decisions": 977}, "blarglike": {"completed_actions": 607, "completed_programs": 27, "completed_without_physical_dispatch": 17, "cpu_opportunities": 994, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 689, "effective_actions": 1146, "physical_inputs": 3851, "selected_action_decisions": 902, "selected_decisions": 994}, "cavebots": {"completed_actions": 193, "completed_programs": 49, "completed_without_physical_dispatch": 10, "cpu_opportunities": 1019, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 215, "effective_actions": 345, "physical_inputs": 470, "selected_action_decisions": 499, "selected_decisions": 1019}, "off_line": {"completed_actions": 506, "completed_programs": 212, "completed_without_physical_dispatch": 20, "cpu_opportunities": 1331, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": 632, "effective_actions": 774, "physical_inputs": 5212, "selected_action_decisions": 906, "selected_decisions": 1331}}`
Evidence: `None` event `None` at `Nones`.
Evidence: `None` event `None` at `Nones`.

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 363, "interrupted": 41, "started": 1758}, "terminal_executions": 363}`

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
Value: `{"episodes": {"lumine2-cpu_four_games_300_seed67_promptfix_02_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_promptfix_02_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_promptfix_02_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}, "lumine2-cpu_four_games_300_seed67_promptfix_02_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "initialization_outcome": "not_observed", "objective_request_delay_s": null, "provisional_before_first_decision": false, "request_id": null, "stage_timings_s": {"commit_s": null, "eligible_wait_s": null, "inference_s": null, "request_preparation_s": null, "route_to_request_created_s": null, "scheduling_s": null, "validation_s": null}, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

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
| CPU | 4321 | 199.012 | 0.07237069755636961 / 0.3938884570088703 | 0 / 2866 | 2866 / 0 | 0 | 0 | 2866 / 0 | 1445 | 0.2107648215632863 / 0.2552296310022939 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 2866 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {"cpu": 1429, "lumine2": 578, "lumine2-cpu-recovery": 16}.

## asteroid_capitalist

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 977 | 0.08922641933573927 / 0.397754506993806 | 0 / 642 | 642 / 0 | 642 / 0 | 500 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 642 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/642 | 0.0% | no attributable action-effect or objective-progress evidence (642) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 85 | 0 / 0 | 68 | 11 | 0.0 | 0 |
| 30.0–60.0 | 108 | 0 / 0 | 68 | 47 | 20.0 | 0 |
| 60.0–90.0 | 87 | 0 / 0 | 176 | 43 | 80.0 | 0 |
| 90.0–120.0 | 103 | 0 / 0 | 481 | 70 | -100.0 | 0 |
| 120.0–150.0 | 96 | 0 / 0 | 1253 | 71 | 330.0 | 0 |
| 150.0–180.0 | 97 | 0 / 0 | 1760 | 98 | 120.0 | 0 |
| 180.0–210.0 | 94 | 0 / 0 | 1167 | 80 | 40.0 | 0 |
| 210.0–240.0 | 106 | 0 / 0 | 97 | 62 | 0.0 | 0 |
| 240.0–270.0 | 94 | 0 / 0 | 347 | 34 | -490.0 | 0 |
| 270.0–300.0 | 107 | 0 / 0 | 581 | 70 | 60.0 | 0 |
| 300.0–305.59061842599476 | 0 | 0 / 0 | 0 | 0 | 10.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `40c4b6fbf6d241f3be8163718dee4f84` |
| 1.8 | 0 | 0 | 0.0 | 0 | `7ae77129205548318ec91300eeaabf5e` |
| 3.2 | 0 | 0 | 0.0 | 0 | `e4bea75c14fb4ec6b3be6d1e538932c4` |
| 5.2 | 0 | 0 | 0.0 | 0 | `5027862d6d234ab1a2f9c83aa218cdb0` |
| 7.2 | 0 | 0 | 0.0 | 0 | `74894313c5aa4b8f9491c05f2f40a0d5` |
| 9.2 | 0 | 0 | 0.0 | 0 | `a392504c22ed4edaae544981ce15f5fc` |
| 10.8 | 0 | 0 | 0.0 | 0 | `18abf4c7c4294c5082233e1d4ab8cc69` |
| 12.8 | 0 | 0 | 0.0 | 0 | `8740e0222c9f4a8f8aba0c97ec5e8cf3` |
| 14.8 | 0 | 0 | 0.0 | 0 | `f7f277eb77b14619860f25ba8299b673` |
| 16.8 | 0 | 0 | 0.0 | 0 | `b84cd8dfe1ba421b8fe920867f5b9095` |
| 18.0 | 0 | 0 | 0.0 | 0 | `59fa8e713de14767927d5bf98661dd7d` |
| 19.0 | 0 | 0 | 0.0 | 0 | `cdb64422274b4da6b941d33b6f9d30da` |
| 20.0 | 0 | 0 | 0.0 | 0 | `bcc147ddc4e64b99b2e87c0b3afc360a` |
| 21.0 | 0 | 0 | 0.0 | 0 | `6fdf6327d24a43528d5f271238d82382` |
| 22.0 | 0 | 0 | 0.0 | 0 | `6f0126ef34c34ec6a1a0477b0c716d39` |
| 23.6 | 0 | 0 | 0.0 | 0 | `c3883a2dec57495fa1d6e08faefb5339` |
| 25.2 | 0 | 0 | 0.0 | 0 | `e961931e600d4033b147b4a070972b18` |
| 27.2 | 0 | 0 | 0.0 | 0 | `2ee8875cd15f44ff82de4c489f108814` |
| 28.2 | 0 | 0 | 0.0 | 0 | `5a73379295d9451a928c64e923b535ef` |
| 29.2 | 0 | 0 | 0.0 | 0 | `db46ba3bb71541a6a78ac1f9941ad689` |
| 30.2 | 0 | 0 | 0.0 | 0 | `07be67a71cc44fce87b39d93f56feac4` |
| 31.2 | 0 | 0 | 0.0 | 0 | `e829a3c06e2447039363c21966976402` |
| 32.2 | 0 | 0 | 0.0 | 0 | `6a56013b2b0944c78dc411076dc27361` |
| 34.2 | 0 | 0 | 0.0 | 0 | `1c10ff14977e495191ef54253f6e8e28` |
| 36.2 | 0 | 0 | 0.0 | 0 | `0610d2a0af234e33b289ff1aefcea568` |
| 37.6 | 0 | 0 | 0.0 | 0 | `6557c3939b0143c694646bd7011939c6` |
| 38.6 | 0 | 0 | 0.0 | 0 | `6bb257f1830849c3a4ae95117d552212` |
| 39.6 | 0 | 0 | 0.0 | 0 | `ee7805a445a14debbf851f39b79a9ec9` |
| 40.6 | 0 | 0 | 0.0 | 0 | `facc55111bba4c0eb14e83f6423909de` |
| 42.0 | 0 | 0 | 0.0 | 0 | `b0c07073a90344c8831ad1c18bffa2cd` |
| 43.6 | 0 | 0 | 0.0 | 0 | `a75ad5298ec14649afbe805762c9c487` |
| 45.4 | 0 | 0 | 0.0 | 0 | `e32ab2f0ee6d4813abb0f1c2eeed8e7a` |
| 46.8 | 0 | 0 | 0.0 | 0 | `b970ad38f43d49519290666231049bd4` |
| 47.8 | 0 | 0 | 0.0 | 0 | `fe9ba51765d046c28ba2afd337b4bfa3` |
| 48.8 | 20 | 20 | 0.003472222222222222 | 20 | `a47fdd44642e46688223d29a37e32bc3` |
| 49.8 | 20 | 20 | 0.003472222222222222 | 0 | `1ce8387c369249f2b1a61943a3eaa8e8` |
| 50.8 | 20 | 20 | 0.003472222222222222 | 0 | `4f3bf0a00b3f400cbf04a6dbc4d64814` |
| 52.2 | 20 | 20 | 0.003472222222222222 | 0 | `0fe181a617124e2c8cd8856ccb7a4f73` |
| 54.2 | 20 | 20 | 0.003472222222222222 | 0 | `e967c8c4399441579cae33da86a9a68a` |
| 56.0 | 20 | 20 | 0.003472222222222222 | 0 | `8095de9cdd7b49d4b2cf072625be7b1b` |
| 57.0 | 20 | 20 | 0.003472222222222222 | 0 | `32691c4c13c842bf82a01921e6f24670` |
| 58.0 | 20 | 20 | 0.003472222222222222 | 0 | `bc476d4042194860b338856c60188c3c` |
| 59.0 | 20 | 20 | 0.003472222222222222 | 0 | `f578d0a0862e40a3a4d5fc019e1d8fd5` |
| 60.0 | 20 | 20 | 0.003472222222222222 | 0 | `cde2ceaddb334c82bb58684ede265a6c` |
| 61.0 | 20 | 20 | 0.003472222222222222 | 0 | `a4e4c54bf82847889d54a623c70096b7` |
| 62.4 | 20 | 20 | 0.003472222222222222 | 0 | `62f218734c044db6836944f98c6bbccd` |
| 63.8 | 20 | 20 | 0.003472222222222222 | 0 | `9c257c906b4f4d588c71050b48a59a08` |
| 65.8 | 30 | 30 | 0.005208333333333333 | 10 | `278d3e32ff694271b3433222cf8d1aea` |
| 67.0 | 50 | 50 | 0.008680555555555556 | 20 | `eb99a28118fa4dfda34f4f73080610d6` |
| 68.0 | 60 | 60 | 0.010416666666666666 | 10 | `39d757cd3f034cd798ea67b9fb016074` |
| 69.0 | 60 | 60 | 0.010416666666666666 | 0 | `4983a3c685fe4c91a12f4c9a583540bd` |
| 70.0 | 80 | 80 | 0.013888888888888888 | 20 | `25bd824afe4545bab0f82b4c9c5cbfd9` |
| 71.0 | 90 | 90 | 0.015625 | 10 | `3c30301cf70a4b14bee8f6c9665502db` |
| 72.6 | 90 | 90 | 0.015625 | 0 | `36429a8a58ff473e838381cfbc06cdd7` |
| 74.2 | 90 | 90 | 0.015625 | 0 | `40e201430aa4404eaf49e5c7081955e5` |
| 76.2 | 90 | 90 | 0.015625 | 0 | `ef3d7feb3d034c5dad392fd6f7644154` |
| 77.2 | 90 | 90 | 0.015625 | 0 | `3f766cc9dd1a418a85922dc3119d4b12` |
| 78.8 | 90 | 90 | 0.015625 | 0 | `1be02b26d9454ee1b55dfa2ecabd2624` |
| 80.6 | 90 | 90 | 0.015625 | 0 | `ad52811ba67947c2b99de0a3b4417089` |
| 82.2 | 90 | 90 | 0.015625 | 0 | `78935dfef05842eabea60cebad90b7cd` |
| 83.6 | 90 | 90 | 0.015625 | 0 | `ab044f9f14f14371826a9e6e1d30e657` |
| 85.2 | 100 | 100 | 0.017361111111111112 | 10 | `86b562c90a3f4f6cba16932feb1eab68` |
| 87.2 | 100 | 100 | 0.017361111111111112 | 0 | `c8b1d451de9c4dddb363e377d24638a4` |
| 88.6 | 100 | 100 | 0.017361111111111112 | 0 | `878af8421609416a8efd24d8a9c038ef` |
| 89.6 | 100 | 100 | 0.017361111111111112 | 0 | `38714bea2a114d9aba539a1554d3aff2` |
| 90.6 | 100 | 100 | 0.017361111111111112 | 0 | `3a5487f76546444386ecc0fd637c9ead` |
| 91.6 | 100 | 100 | 0.017361111111111112 | 0 | `c75d7ad2241d4281a4cdb4264a218749` |
| 92.6 | 100 | 100 | 0.017361111111111112 | 0 | `c4f548fca36848479e67cd1661f829cc` |
| 93.8 | 100 | 100 | 0.017361111111111112 | 0 | `7ba7f96937b946c68c66a5b65797fa03` |
| 95.6 | 100 | 100 | 0.017361111111111112 | 0 | `29f0834ec5ee4f42a26bbe886e59b400` |
| 97.0 | 140 | 140 | 0.024305555555555556 | 40 | `faad54ac712549929d1928f044d0037f` |
| 98.6 | 150 | 150 | 0.026041666666666668 | 10 | `c7720188293647be962ca80cc53583de` |
| 99.8 | 150 | 150 | 0.026041666666666668 | 0 | `939d390ee44a425190c142330db7e5e3` |
| 100.8 | 150 | 150 | 0.026041666666666668 | 0 | `e8b8d52ae2994d7cb90a24a69a6a998a` |
| 101.8 | 150 | 150 | 0.026041666666666668 | 0 | `e921507cd6f9423a81b59df5da8be16d` |
| 102.8 | 150 | 150 | 0.026041666666666668 | 0 | `6acb093e65204ea4b7a91e2382e90eff` |
| 103.8 | 150 | 150 | 0.026041666666666668 | 0 | `f84787c5266e4cf09c2cdb03da6571ed` |
| 105.6 | 150 | 150 | 0.026041666666666668 | 0 | `d7b6c313d9ad418189fd851523780e42` |
| 107.6 | 150 | 150 | 0.026041666666666668 | 0 | `b704de4c54eb48ab90a39ec401f70c80` |
| 109.2 | 150 | 150 | 0.026041666666666668 | 0 | `5f831be2725a435a8ef3fe83a9601403` |
| 110.6 | 0 | 150 | 0.026041666666666668 | -150 | `8c6f1d0afebb4308bc4037bb6b2697bf` |
| 112.4 | 0 | 150 | 0.026041666666666668 | 0 | `84262a2c7e2d4289a7346094f6f76699` |
| 114.2 | 0 | 150 | 0.026041666666666668 | 0 | `246626dbd5314fb2940941a4e419e063` |
| 115.6 | 0 | 150 | 0.026041666666666668 | 0 | `3e9de944c1474f088753bf4bed44364d` |
| 116.6 | 0 | 150 | 0.026041666666666668 | 0 | `f6084c3037dd4e75b1608bb3089aa46d` |
| 117.6 | 0 | 150 | 0.026041666666666668 | 0 | `724cf26f41864b5f918ec3c3ec41432e` |
| 118.6 | 0 | 150 | 0.026041666666666668 | 0 | `40dbfa42939346769633ff9f4f6e0c55` |
| 119.6 | 0 | 150 | 0.026041666666666668 | 0 | `3a6b83a55ea241be998d71e8c58099e2` |
| 120.8 | 0 | 150 | 0.026041666666666668 | 0 | `cae7f5a6414c4f009f27f56fddbc750d` |
| 122.6 | 0 | 150 | 0.026041666666666668 | 0 | `b09de3ed30a14e8086186054e99119b2` |
| 124.2 | 0 | 150 | 0.026041666666666668 | 0 | `5330436b26b1486bb1446e7f4137abec` |
| 125.4 | 0 | 150 | 0.026041666666666668 | 0 | `4e0af1bd3e6c4e17a2821b358a2ffb33` |
| 126.4 | 0 | 150 | 0.026041666666666668 | 0 | `00c63d743c674cf49494cb9cb67dcef9` |
| 127.4 | 30 | 150 | 0.026041666666666668 | 30 | `58337febdc6e40c888d7003c25e747b8` |
| 128.4 | 60 | 150 | 0.026041666666666668 | 30 | `01c46166482c4deaa2786ec25350f0cf` |
| 129.4 | 90 | 150 | 0.026041666666666668 | 30 | `dcc390e8409a406cb905cebe80f70473` |
| 130.8 | 130 | 150 | 0.026041666666666668 | 40 | `de8ed95bfeb24531bed9f79a379cf7d9` |
| 132.2 | 130 | 150 | 0.026041666666666668 | 0 | `c2c41d885c60472f80f4fe7c475e07a3` |
| 133.4 | 130 | 150 | 0.026041666666666668 | 0 | `e4a09bbe68634a18b1e9dde4ab45d93e` |
| 135.0 | 160 | 160 | 0.027777777777777776 | 30 | `f741f23db1bc42feabb36f069cb6429a` |
| 136.0 | 180 | 180 | 0.03125 | 20 | `be85c8739d964367abf9956720791328` |
| 137.0 | 180 | 180 | 0.03125 | 0 | `5c8b7dcace254c2e953ac55923b35f37` |
| 138.0 | 180 | 180 | 0.03125 | 0 | `c6e25ba5412b49e4acc9b3e3067f2b8d` |
| 139.0 | 180 | 180 | 0.03125 | 0 | `d3091f5693dc430d8db7b996a3944c9d` |
| 140.0 | 180 | 180 | 0.03125 | 0 | `8b7b71926f4545f994e5d86c42b92db5` |
| 141.6 | 220 | 220 | 0.03819444444444445 | 40 | `49599311063a4d8d9e84473a38f2a3d6` |
| 143.0 | 230 | 230 | 0.03993055555555555 | 10 | `490ed10736344689b08d6d7a74d440c0` |
| 144.6 | 240 | 240 | 0.041666666666666664 | 10 | `451b35d719d74586ae59b45e56e2315a` |
| 145.8 | 260 | 260 | 0.04513888888888889 | 20 | `94ef508539bb4e5aa828fbcd45556ff9` |
| 146.8 | 270 | 270 | 0.046875 | 10 | `08eaf2a7fb5d40cf93c40c003816961c` |
| 147.8 | 290 | 290 | 0.050347222222222224 | 20 | `908cb149bbab43829075c1508d58de9e` |
| 148.8 | 320 | 320 | 0.05555555555555555 | 30 | `d33bf9ce33ea491f854943390744b680` |
| 149.8 | 330 | 330 | 0.057291666666666664 | 10 | `7bde3671512b4bb58ca4cbd6f359b418` |
| 151.0 | 350 | 350 | 0.06076388888888889 | 20 | `15c4f620b3ee4c2e836829e8a67862cb` |
| 152.6 | 350 | 350 | 0.06076388888888889 | 0 | `1e6829c3d30b4ce7ac644e15ad83db5e` |
| 154.0 | 350 | 350 | 0.06076388888888889 | 0 | `9ceef86020bc4cd9831a3948aea37faf` |
| 155.4 | 350 | 350 | 0.06076388888888889 | 0 | `476e1b7f32ad40a7a73c491d47b9e456` |
| 156.4 | 360 | 360 | 0.0625 | 10 | `23f5185ce19e44f2811f4b7a53953a72` |
| 157.4 | 380 | 380 | 0.06597222222222222 | 20 | `fc709a4e9ff24909977ee4046d98f154` |
| 158.4 | 400 | 400 | 0.06944444444444445 | 20 | `1815f38c4c8b4dfca15516846a492645` |
| 159.4 | 410 | 410 | 0.07118055555555555 | 10 | `7ba7b347bb754adca8efde4777214d19` |
| 160.4 | 420 | 420 | 0.07291666666666667 | 10 | `dbdcf0f03ae84f25bc9d59c01d9d1e38` |
| 162.0 | 430 | 430 | 0.07465277777777778 | 10 | `2fc26bc74f0040e9b32e02bf4394f294` |
| 163.4 | 450 | 450 | 0.078125 | 20 | `e930f8869408400599412310df9c228d` |
| 165.0 | 450 | 450 | 0.078125 | 0 | `f27c3252578542eb93a35d4da5a97d26` |
| 166.2 | 450 | 450 | 0.078125 | 0 | `f1e7b75e217e4451a0123ab445f2ce40` |
| 167.2 | 450 | 450 | 0.078125 | 0 | `e362b6ae7ee840309b7be1d5ae857347` |
| 168.2 | 450 | 450 | 0.078125 | 0 | `e493448be63441169e9c94c74a231f72` |
| 169.2 | 450 | 450 | 0.078125 | 0 | `427949c98c8f4bce932544dce6c491f9` |
| 170.2 | 450 | 450 | 0.078125 | 0 | `8f5043026860407d8718d0857c7b9f7e` |
| 171.4 | 450 | 450 | 0.078125 | 0 | `87085e3346b24555b3a2b92f9702c6f3` |
| 173.0 | 450 | 450 | 0.078125 | 0 | `f8522361781148049133a40427f469fb` |
| 174.4 | 450 | 450 | 0.078125 | 0 | `68af7c639fd5469383fbb3a45e22b0f7` |
| 176.0 | 450 | 450 | 0.078125 | 0 | `dbc3915aefb246c881eff78548f8cc1d` |
| 177.0 | 450 | 450 | 0.078125 | 0 | `7ff649e25d9341ad8f028474c74d4dd0` |
| 178.0 | 450 | 450 | 0.078125 | 0 | `cae5a40a669645baadaec7e034dfd35b` |
| 179.0 | 450 | 450 | 0.078125 | 0 | `7fb5380d794b44b7a170d1ad2e0b22e8` |
| 180.0 | 450 | 450 | 0.078125 | 0 | `67dccde780944444adecb0af496af9c9` |
| 181.4 | 450 | 450 | 0.078125 | 0 | `ba7ca1386e734462b39271d3480bc788` |
| 183.0 | 450 | 450 | 0.078125 | 0 | `1c9efb04f651407d994c5e339277cb0a` |
| 184.4 | 450 | 450 | 0.078125 | 0 | `d186424f7eef4082b7c4f1eee9a2ef8f` |
| 185.6 | 450 | 450 | 0.078125 | 0 | `dbffd07b5aeb4502b0f959f38dd7d5f6` |
| 186.6 | 450 | 450 | 0.078125 | 0 | `8b9d18a13cc649ac98febbf521d372e6` |
| 187.8 | 470 | 470 | 0.08159722222222222 | 20 | `45fdd375746d4b6ea9c68e3ae033016d` |
| 189.4 | 470 | 470 | 0.08159722222222222 | 0 | `61442379d9ad4056b39188865abf26c3` |
| 190.8 | 470 | 470 | 0.08159722222222222 | 0 | `d4b167f5d9c9492fa6964fe110c72dfc` |
| 192.4 | 490 | 490 | 0.08506944444444445 | 20 | `ac9fd2f57877448c972b03bf79f9eed2` |
| 193.4 | 490 | 490 | 0.08506944444444445 | 0 | `8dbee71faf214cb2bc8768062b7feb11` |
| 194.4 | 490 | 490 | 0.08506944444444445 | 0 | `47b514256ea34a158c2c57bf000a1296` |
| 195.4 | 490 | 490 | 0.08506944444444445 | 0 | `5afe7b8d00024b5aa7ba370e937f890f` |
| 196.4 | 490 | 490 | 0.08506944444444445 | 0 | `35f4e12d4153428ca52f5109003a7697` |
| 197.4 | 490 | 490 | 0.08506944444444445 | 0 | `303d4cf5b5614d328ed7c25d67e0a771` |
| 198.8 | 490 | 490 | 0.08506944444444445 | 0 | `c764350fcbe94d57b7dc70385baafd6f` |
| 200.8 | 490 | 490 | 0.08506944444444445 | 0 | `8aa4012bc23943188fe94ac1b10be9fc` |
| 202.8 | 490 | 490 | 0.08506944444444445 | 0 | `74e97e7751684d79a11bf2075cf28d33` |
| 203.8 | 490 | 490 | 0.08506944444444445 | 0 | `ac6e7a97a2514603a8a18920a2ad282c` |
| 204.8 | 490 | 490 | 0.08506944444444445 | 0 | `7bc5d75783d04e8aba6105543f558c45` |
| 205.8 | 490 | 490 | 0.08506944444444445 | 0 | `dd66e3a7985c4fb2b439e2f62445dab0` |
| 206.8 | 490 | 490 | 0.08506944444444445 | 0 | `f451ce2f6cda4db09ed154b671a332b3` |
| 207.8 | 490 | 490 | 0.08506944444444445 | 0 | `ba087f4e409544228552223d2b109cb1` |
| 209.8 | 490 | 490 | 0.08506944444444445 | 0 | `d3f49934bab6498988526a4f285501ae` |
| 211.6 | 490 | 490 | 0.08506944444444445 | 0 | `76b521835dbf4f1c8252a5b6944b32ba` |
| 213.2 | 490 | 490 | 0.08506944444444445 | 0 | `b2c63c2591a04d95b394b85100d4c861` |
| 214.2 | 490 | 490 | 0.08506944444444445 | 0 | `d41314b7f32147b3b37934928090fbe4` |
| 215.2 | 490 | 490 | 0.08506944444444445 | 0 | `d5fe4a119ac341f1a2b6254b420d4eb3` |
| 216.2 | 490 | 490 | 0.08506944444444445 | 0 | `3f27d588ca1a425eb9b68f0df709f55f` |
| 217.2 | 490 | 490 | 0.08506944444444445 | 0 | `d1c87c6f42d54ab3bc94a9cac33ac7fe` |
| 218.4 | 490 | 490 | 0.08506944444444445 | 0 | `b727b8c511624dd9a50fd9c6f4990c24` |
| 220.2 | 490 | 490 | 0.08506944444444445 | 0 | `6ce9009545854bf9bd3fa8730b8b1a72` |
| 221.8 | 490 | 490 | 0.08506944444444445 | 0 | `b8a209aaf7fd4c3ca0b661a3fbfad521` |
| 223.4 | 490 | 490 | 0.08506944444444445 | 0 | `617a4af0c46e4720ab830b6d26dec073` |
| 224.4 | 490 | 490 | 0.08506944444444445 | 0 | `4af10f25f2bc4249b3d702dc22b598e1` |
| 225.4 | 490 | 490 | 0.08506944444444445 | 0 | `063fe099cce14b7a91174497fb1ae86b` |
| 226.4 | 490 | 490 | 0.08506944444444445 | 0 | `34f49af33e7d4d6997e20e5d2c999426` |
| 227.4 | 490 | 490 | 0.08506944444444445 | 0 | `e58b6d02d8374c2fb1e8fbb96a5d0b99` |
| 228.8 | 490 | 490 | 0.08506944444444445 | 0 | `68693a08b5014bad94345fb881329511` |
| 230.8 | 490 | 490 | 0.08506944444444445 | 0 | `ae8b174efd3f4f1a84c4a6752f90fdbf` |
| 232.8 | 490 | 490 | 0.08506944444444445 | 0 | `5f1eb3ee5aaa43be8ad0e607da05a91e` |
| 234.0 | 490 | 490 | 0.08506944444444445 | 0 | `00293d46dd4248a1a14a5ba19f791a0b` |
| 235.0 | 490 | 490 | 0.08506944444444445 | 0 | `fb7ee8c8dbf04be1ae2db1e97ea1c513` |
| 236.0 | 490 | 490 | 0.08506944444444445 | 0 | `227e5c5a2511400394ec21beb356e7ee` |
| 237.0 | 490 | 490 | 0.08506944444444445 | 0 | `2c44a56d37c34db1b9c65713b7f23563` |
| 238.0 | 490 | 490 | 0.08506944444444445 | 0 | `0d18d31730ed4e6692e44aff3c3b2008` |
| 239.6 | 490 | 490 | 0.08506944444444445 | 0 | `ed7b50ed6efb4fceb34de7f92737bed1` |
| 241.6 | 490 | 490 | 0.08506944444444445 | 0 | `40df5e65723e43c9abde654a2ef04ba3` |
| 243.4 | 490 | 490 | 0.08506944444444445 | 0 | `e9ba6ac755b0405287ca23e131837e9c` |
| 244.4 | 490 | 490 | 0.08506944444444445 | 0 | `731a753560374519bdd831dddebdee1d` |
| 245.4 | 490 | 490 | 0.08506944444444445 | 0 | `3b423385541b4117a7932d0fb9983a42` |
| 246.4 | 490 | 490 | 0.08506944444444445 | 0 | `bd831aee52394e7991613ded3bf9d57a` |
| 247.4 | 490 | 490 | 0.08506944444444445 | 0 | `0b789dc7816a4cce93036a3336413270` |
| 248.6 | 490 | 490 | 0.08506944444444445 | 0 | `b2da91b87e7b4ca38232940bbfd7b6b7` |
| 250.6 | 490 | 490 | 0.08506944444444445 | 0 | `c325cdb1089245fda1c7aa3eb0f523ff` |
| 252.4 | 490 | 490 | 0.08506944444444445 | 0 | `e0354dde2b1c4bad8187f07b8fe74800` |
| 253.8 | 0 | 490 | 0.08506944444444445 | -490 | `8f8afe229b314a4ab5b23cc64a690d84` |
| 255.4 | 0 | 490 | 0.08506944444444445 | 0 | `a3ea71021dbf4e83b00a9c6cf1b08f44` |
| 257.2 | 0 | 490 | 0.08506944444444445 | 0 | `977a12300c9540f081acae4dfd2a70af` |
| 259.0 | 0 | 490 | 0.08506944444444445 | 0 | `824dc1e36f7f464a83451aacafc38c95` |
| 260.0 | 0 | 490 | 0.08506944444444445 | 0 | `d8ccb4b82c0b4e788d41d701d49a2c01` |
| 261.0 | 0 | 490 | 0.08506944444444445 | 0 | `ea482a526b21407cb7b1c7046926bc1c` |
| 262.0 | 0 | 490 | 0.08506944444444445 | 0 | `5387e7eb491444af97eaa0556f0720fe` |
| 263.0 | 0 | 490 | 0.08506944444444445 | 0 | `036423ae971348b88b706f0bb5f57d70` |
| 264.0 | 0 | 490 | 0.08506944444444445 | 0 | `858a39777343406e80a5c90d2b5c9181` |
| 265.4 | 0 | 490 | 0.08506944444444445 | 0 | `6304497df6864f49aba7147a14ec6661` |
| 267.0 | 0 | 490 | 0.08506944444444445 | 0 | `d79d8f580c354fbfa9cf1155dbdf31ab` |
| 269.0 | 0 | 490 | 0.08506944444444445 | 0 | `37a00213dbb4456481f3a9d8d0d28d61` |
| 270.0 | 0 | 490 | 0.08506944444444445 | 0 | `81594c7cea87427989305232c9cae50e` |
| 271.0 | 0 | 490 | 0.08506944444444445 | 0 | `145ecc56bc94425fa12c9978993fb063` |
| 272.0 | 0 | 490 | 0.08506944444444445 | 0 | `5698f478693d4f559b1e78688834978e` |
| 273.0 | 0 | 490 | 0.08506944444444445 | 0 | `87a3073bde08461d91560653683f51bb` |
| 274.0 | 0 | 490 | 0.08506944444444445 | 0 | `f57049d0d29c49749716d74adf03cd40` |
| 275.8 | 30 | 490 | 0.08506944444444445 | 30 | `02185dcc0cee4c1e8995033d385a2b12` |
| 277.8 | 30 | 490 | 0.08506944444444445 | 0 | `c53b412f8dc24e76a34e10c7df052563` |
| 279.4 | 30 | 490 | 0.08506944444444445 | 0 | `9c17fedee835449e94f1ada520e2c459` |
| 280.4 | 30 | 490 | 0.08506944444444445 | 0 | `6aa4e4be52074ef692ca56be3a94aaff` |
| 281.4 | 30 | 490 | 0.08506944444444445 | 0 | `3ba6340672e54792b8e9cd2a805a5915` |
| 282.4 | 30 | 490 | 0.08506944444444445 | 0 | `86bded1b77e64baba090362b671c2434` |
| 283.4 | 30 | 490 | 0.08506944444444445 | 0 | `81dc7e39699e42fa8dd6d0047bbb6732` |
| 284.6 | 30 | 490 | 0.08506944444444445 | 0 | `4e1553f7820346eb8c6d3dae0b403db0` |
| 286.2 | 30 | 490 | 0.08506944444444445 | 0 | `7e45fbd826f74a17a47b98cf516cc31e` |
| 288.0 | 30 | 490 | 0.08506944444444445 | 0 | `07389ac70ce745bfbc1cc031c730670a` |
| 289.4 | 30 | 490 | 0.08506944444444445 | 0 | `b4d4b063537d46e5bd8dd7a50232621c` |
| 290.4 | 40 | 490 | 0.08506944444444445 | 10 | `83c386f6217b491ab1a6ad2f0b4f7f22` |
| 291.4 | 40 | 490 | 0.08506944444444445 | 0 | `bbe9948fb55c457b92ac4afb0d788b33` |
| 292.4 | 40 | 490 | 0.08506944444444445 | 0 | `e019a2c8d228485da7f82ef32a989909` |
| 293.4 | 40 | 490 | 0.08506944444444445 | 0 | `c560478ecd074009a6f43f2ce1eb3099` |
| 294.6 | 50 | 490 | 0.08506944444444445 | 10 | `20ced2717b184452af712f2b4b2879e0` |
| 296.6 | 50 | 490 | 0.08506944444444445 | 0 | `b3c8634501804ba68f0ca7334c819006` |
| 298.2 | 50 | 490 | 0.08506944444444445 | 0 | `a08eab740ae04e3f917cf678daaec5d2` |
| 299.6 | 50 | 490 | 0.08506944444444445 | 0 | `fdff877d799f4cf99302eaf6ebab55b4` |
| 300.0 | 60 | 490 | 0.08506944444444445 | 10 | `283c53e313454f8897f87c3ad4502567` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=642
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 994 | 0.08958011158752903 / 0.5074451309919823 | 0 / 629 | 629 / 0 | 629 / 0 | 536 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 629 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/629 | 0.0% | no attributable action-effect or objective-progress evidence (629) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 105 | 0 / 0 | 279 | 64 | 0.0 | 0 |
| 30.0–60.0 | 109 | 0 / 0 | 339 | 64 | 1.0 | 0 |
| 60.0–90.0 | 70 | 0 / 0 | 39 | 1 | -1.0 | 0 |
| 90.0–120.0 | 104 | 0 / 0 | 99 | 62 | 0.0 | 0 |
| 120.0–150.0 | 102 | 0 / 0 | 433 | 68 | 0.0 | 0 |
| 150.0–180.0 | 102 | 0 / 0 | 486 | 63 | 0.0 | 0 |
| 180.0–210.0 | 99 | 0 / 0 | 281 | 63 | 0.0 | 0 |
| 210.0–240.0 | 101 | 0 / 0 | 572 | 63 | 0.0 | 0 |
| 240.0–270.0 | 103 | 0 / 0 | 312 | 60 | 0.0 | 0 |
| 270.0–300.0 | 99 | 0 / 0 | 1011 | 73 | 0.0 | 0 |
| 300.0–330.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 330.0–360.0 | 0 | 0 / 0 | 0 | 0 | None | 0 |
| 360.0–389.66127188599785 | 0 | 0 / 0 | 0 | 0 | None | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e85d113dc0404bf9868ee63b599decc0` |
| 1.4 | 0 | 0 | 0.0 | 0 | `6e2075ff109b43b0ba01312c8b0c1feb` |
| 3.2 | 0 | 0 | 0.0 | 0 | `d4991bc11d764ad0a783f0f705b524cd` |
| 5.0 | 1 | 1 | 0.0 | 1 | `b025e28e85a04ee280352ed62a3f767f` |
| 6.0 | 1 | 1 | 0.0 | 0 | `b8bb8e36643f41178bc18a1a0c668182` |
| 7.0 | 1 | 1 | 0.0 | 0 | `8279c64d33184600b62c083da9e5c064` |
| 8.0 | 1 | 1 | 0.0 | 0 | `a993e3ab5862476892c41b8a4784fff0` |
| 9.0 | 1 | 1 | 0.0 | 0 | `67c045f1b1594320967c417746380ca1` |
| 10.2 | 1 | 1 | 0.0 | 0 | `e716997aae53425b84b3aa864f61aeae` |
| 12.2 | 1 | 1 | 0.0 | 0 | `9191fc7327f84be0a22a2975c6a17a01` |
| 14.0 | 1 | 1 | 0.0 | 0 | `abcc3f2aa58c4795b09c473115190dac` |
| 15.4 | 1 | 1 | 0.0 | 0 | `3006e37ca0174ca5b9e6705137849cce` |
| 16.4 | 1 | 1 | 0.0 | 0 | `92b1c0d427ca4c8380fa9b337f395d2a` |
| 17.4 | 1 | 1 | 0.0 | 0 | `1ca3ce221f664590a9adab126c5e4162` |
| 18.4 | 1 | 1 | 0.0 | 0 | `c76affa761f64443b91e410d9ece49b4` |
| 19.4 | 1 | 1 | 0.0 | 0 | `ff90cacca8e7424493810f8f758b7324` |
| 21.0 | 1 | 1 | 0.0 | 0 | `1a1e2614c72b439a91e4ad182af56585` |
| 22.6 | 1 | 1 | 0.0 | 0 | `02c9c3e6b7b1437287d8186e3d98e510` |
| 24.0 | 1 | 1 | 0.0 | 0 | `9587ab86396d4021a14a8a24a8456e77` |
| 25.4 | 1 | 1 | 0.0 | 0 | `91a7df2673d54f5eb61dd89b789a346b` |
| 26.4 | 1 | 1 | 0.0 | 0 | `128d4762bfe34a2ba37f70a97a5abdb1` |
| 27.4 | 0 | 1 | 0.0 | -1 | `06396522dce64d1cb3ba4aa4923f6ef7` |
| 28.6 | 0 | 1 | 0.0 | 0 | `46e03f6c7e70483abf1cdc300c006b3b` |
| 30.4 | 0 | 1 | 0.0 | 0 | `efc805e922aa4149b8f6babbdac2605c` |
| 32.0 | 0 | 1 | 0.0 | 0 | `bef5e714aa8849178b8c264ba7f56edc` |
| 33.6 | 0 | 1 | 0.0 | 0 | `3a173e61701341fd9023608c61bc1867` |
| 34.6 | 1 | 1 | 0.0 | 1 | `3bcb508e3a5e42dbbe28920ff1c55973` |
| 35.6 | 1 | 1 | 0.0 | 0 | `534bdf3737d540d193988eb25d12b01f` |
| 36.6 | 1 | 1 | 0.0 | 0 | `9a0bed3ce6054262b4142a2681db5673` |
| 37.6 | 1 | 1 | 0.0 | 0 | `4a96f51584c5462abda1d8d314b94458` |
| 38.6 | 1 | 1 | 0.0 | 0 | `6a14d8e0702d4ff9bdceff9e2042b6aa` |
| 40.4 | 1 | 1 | 0.0 | 0 | `e007cf4a09a24c5d888087d0937e1b53` |
| 42.4 | 1 | 1 | 0.0 | 0 | `1c9529c016434230ac966721dbe53e53` |
| 44.0 | 1 | 1 | 0.0 | 0 | `4d2e095280d347c9b478899ae61d3df4` |
| 45.0 | 1 | 1 | 0.0 | 0 | `3bfd32f156644b648895c675156353f8` |
| 46.0 | 1 | 1 | 0.0 | 0 | `fac622afaa1a48a2b4149c139108687b` |
| 47.0 | 1 | 1 | 0.0 | 0 | `a35e4601ec9946a6834531330faba106` |
| 48.0 | 1 | 1 | 0.0 | 0 | `84a6c87882454f8e8ec571fb72c9bc6e` |
| 49.2 | 1 | 1 | 0.0 | 0 | `a1571284a30a491e951549d8f7b94866` |
| 50.6 | 1 | 1 | 0.0 | 0 | `bcafa23f35b444aca936c757b6a63bed` |
| 52.6 | 1 | 1 | 0.0 | 0 | `842ffe6e31644396bb96cc3d375667ec` |
| 54.2 | 1 | 1 | 0.0 | 0 | `2d7494d24bb54986a65b1be1c7853641` |
| 55.2 | 1 | 1 | 0.0 | 0 | `48a57d1fcf24464bba37004c48d04be1` |
| 56.2 | 1 | 1 | 0.0 | 0 | `5f8b0cb047fe4915a430dc45c51c9abb` |
| 57.2 | 1 | 1 | 0.0 | 0 | `64604fc4624d470d860864b093c51a33` |
| 58.2 | 1 | 1 | 0.0 | 0 | `58bff60209cf452dbd3dbcf6aac47ecc` |
| 59.2 | 1 | 1 | 0.0 | 0 | `d699c0037c4f447f84c9c7eb5aca348f` |
| 60.2 | 1 | 1 | 0.0 | 0 | `24729dc61fde400483f8ebf75b3cd03b` |
| 61.4 | 1 | 1 | 0.0 | 0 | `b9a28f21ea6f43eb8ca8f11fdb2f98b3` |
| 63.4 | 1 | 1 | 0.0 | 0 | `ffbff77fb57f43e3bf7fb04486428d1c` |
| 65.2 | 1 | 1 | 0.0 | 0 | `7fb7ef2584454e0b966cba96024fb64a` |
| 67.0 | 1 | 1 | 0.0 | 0 | `b167eaca53fd491da1fcbc737f77569f` |
| 69.0 | 1 | 1 | 0.0 | 0 | `f46372b0fd7b4b4dae981756c682b074` |
| 71.0 | 1 | 1 | 0.0 | 0 | `8e3d53eae9ee4af58ae83c3981773410` |
| 72.6 | 1 | 1 | 0.0 | 0 | `400d7eb298154ae6b1c039ba0d939a73` |
| 74.4 | 1 | 1 | 0.0 | 0 | `26f199cde2bc48ee8971437387c46df3` |
| 76.2 | 1 | 1 | 0.0 | 0 | `1a00c5d543394ed8a6d9122a0ce9a493` |
| 78.2 | 1 | 1 | 0.0 | 0 | `0463e699f1b8419e863acc4d4a4f21cc` |
| 80.2 | 1 | 1 | 0.0 | 0 | `ead11bdf5aa3449bb751991bbf5aa417` |
| 82.2 | 1 | 1 | 0.0 | 0 | `75860f4f80124c438afe9008029e26d9` |
| 84.0 | 0 | 1 | 0.0 | -1 | `dcd00bed9f3e43a5ac94f7b94bd02647` |
| 85.6 | 0 | 1 | 0.0 | 0 | `5418b1a438a14903a2a996c2cd7f129e` |
| 87.6 | 0 | 1 | 0.0 | 0 | `27ec3747a573481d8b930c8573fd0ffb` |
| 89.6 | 0 | 1 | 0.0 | 0 | `ac551c5b95d3486caff3418785e589d5` |
| 91.6 | 0 | 1 | 0.0 | 0 | `f3067ed1ad26485781a4cc8a8681bad7` |
| 93.2 | 1 | 1 | 0.0 | 1 | `c498690954144d3ca063a0309891fbc7` |
| 94.2 | 1 | 1 | 0.0 | 0 | `77de0a4dd5af4677b1cfb6b12698c9dd` |
| 95.2 | 1 | 1 | 0.0 | 0 | `303f02e8276c42a89cd2a265fc9c9455` |
| 96.2 | 1 | 1 | 0.0 | 0 | `c0670d509923421e9a51769441da87b8` |
| 97.2 | 1 | 1 | 0.0 | 0 | `f11481c8c45e4d8fbd5f5926cdb64a0f` |
| 98.6 | 1 | 1 | 0.0 | 0 | `65455023d613421eb9377467f5e3fe07` |
| 99.8 | 1 | 1 | 0.0 | 0 | `005e4e7f73c042878e6cbef5e9254a65` |
| 101.8 | 1 | 1 | 0.0 | 0 | `f78fd8716cef4f4d823bb03ed5a96c74` |
| 103.4 | 1 | 1 | 0.0 | 0 | `799c4a3a13be4639be5dde8b565b0649` |
| 104.4 | 1 | 1 | 0.0 | 0 | `9db6b38048b04f7c8446ff58e7cb776a` |
| 105.4 | 1 | 1 | 0.0 | 0 | `ef0e9554d7cb49fe95d464af922fe2e8` |
| 106.4 | 1 | 1 | 0.0 | 0 | `8ce5c8494e6947229ec9c6caab680085` |
| 107.4 | 1 | 1 | 0.0 | 0 | `05ea0b0cf5fc4e71884cc3f51b471d92` |
| 108.8 | 1 | 1 | 0.0 | 0 | `a2561d9f3f184e1c9fe556faca8023a3` |
| 110.8 | 1 | 1 | 0.0 | 0 | `fadb0432740b451b81b6e53671060e56` |
| 112.4 | 1 | 1 | 0.0 | 0 | `87678cedfa494654a92d6450c9b9a472` |
| 113.8 | 1 | 1 | 0.0 | 0 | `76df29eb22fa42298696b4a883b26380` |
| 114.8 | 1 | 1 | 0.0 | 0 | `e637bf7ecf4c4c788f009c838189958c` |
| 115.8 | 1 | 1 | 0.0 | 0 | `b5236a36a587478d8f29c437542c166e` |
| 116.8 | 0 | 1 | 0.0 | -1 | `99f50a63663e404baa91d3c38e492e4b` |
| 118.4 | 0 | 1 | 0.0 | 0 | `6b14da26bebb459b9555bba48c85511e` |
| 120.2 | 0 | 1 | 0.0 | 0 | `83be28f0f7764620b1d3abbabfa0878d` |
| 122.0 | 0 | 1 | 0.0 | 0 | `ef36ea5c91474067aeb6ecac5ca17bc7` |
| 123.6 | 0 | 1 | 0.0 | 0 | `44091c46400b4655a541bbd2a1ecff50` |
| 125.0 | 0 | 1 | 0.0 | 0 | `44886b00cea646b58eb1aa7ed05f7885` |
| 126.4 | 1 | 1 | 0.0 | 1 | `176bd27cb250434ab5d30bb84c7559e1` |
| 127.4 | 1 | 1 | 0.0 | 0 | `d40a05be8d2741e788bdcdf1e1056b7c` |
| 128.4 | 1 | 1 | 0.0 | 0 | `4aea7b5256d6443182f0413c02765d01` |
| 129.4 | 1 | 1 | 0.0 | 0 | `df8c99db46154334b0de22cf522acf1c` |
| 130.4 | 1 | 1 | 0.0 | 0 | `540e2686a080401985c38c5ce128a266` |
| 132.0 | 1 | 1 | 0.0 | 0 | `5962c38c6a794dba83b64cecba83afd1` |
| 133.6 | 1 | 1 | 0.0 | 0 | `cc02af0b7ca14f6ea0183a50cd0e752a` |
| 135.4 | 1 | 1 | 0.0 | 0 | `59a17bacd275487fb657844280b875b2` |
| 136.6 | 1 | 1 | 0.0 | 0 | `4180b3ce900149938182948cfb06c48d` |
| 137.6 | 1 | 1 | 0.0 | 0 | `ccb72fcb55dd40248956fea4989945c1` |
| 138.6 | 1 | 1 | 0.0 | 0 | `610bceb1aef04622abd81857d7b7f4c0` |
| 139.6 | 1 | 1 | 0.0 | 0 | `efa11a96e60d4765953990687903932d` |
| 140.6 | 1 | 1 | 0.0 | 0 | `bf6c604b4dab4487b529333463fb1438` |
| 142.0 | 1 | 1 | 0.0 | 0 | `a3b6bfbe9d5945729f2d30d495f69738` |
| 143.8 | 1 | 1 | 0.0 | 0 | `5f4e5219815b4f4fbf4467f889d1a8b4` |
| 145.8 | 1 | 1 | 0.0 | 0 | `36787d3e1bc1495a91f5f177c5105908` |
| 146.8 | 1 | 1 | 0.0 | 0 | `f1e4fb365159403ca83d2fd6e41ac0c3` |
| 147.8 | 1 | 1 | 0.0 | 0 | `e66ea514a4704be8ad4f196251b91898` |
| 148.8 | 0 | 1 | 0.0 | -1 | `651f93b58f7943bb9d086672a794a3bc` |
| 149.8 | 0 | 1 | 0.0 | 0 | `7b0748f587bb416983cc2153699f6a8d` |
| 151.6 | 0 | 1 | 0.0 | 0 | `3efeb223ee524e1aa6c8223bc73544ef` |
| 153.6 | 0 | 1 | 0.0 | 0 | `ec3a224fe0fd40a2b485a1e98a5da0ee` |
| 155.4 | 0 | 1 | 0.0 | 0 | `1c8d9b6a86c3438599292ad899cfc8bc` |
| 156.4 | 1 | 1 | 0.0 | 1 | `e56eff3008874463a69223ed877b0c82` |
| 157.4 | 1 | 1 | 0.0 | 0 | `33a5239acff34e84a07e6a5c3b25ff9f` |
| 158.4 | 1 | 1 | 0.0 | 0 | `5cbb1ac01919455cb049d5e6dd5b932b` |
| 159.4 | 1 | 1 | 0.0 | 0 | `a48267b5ba1044ce97d434775d697671` |
| 160.4 | 1 | 1 | 0.0 | 0 | `7562f8923ce147b9ac596985ba69f8bc` |
| 162.2 | 1 | 1 | 0.0 | 0 | `5bb914315ce64081b1863a46e00eb57d` |
| 164.0 | 1 | 1 | 0.0 | 0 | `8d97d354f55d4457953ba85e09b0b641` |
| 165.6 | 1 | 1 | 0.0 | 0 | `8ff7df729e934992b9dc8e9388c3a9b2` |
| 166.6 | 1 | 1 | 0.0 | 0 | `2b0de6f6d0b5446d81a0427806e5564f` |
| 167.6 | 1 | 1 | 0.0 | 0 | `c2f75ba3b97240aabd8169dd867802e3` |
| 168.6 | 1 | 1 | 0.0 | 0 | `3bfe065b1f58428ca4627fa85645c817` |
| 169.6 | 1 | 1 | 0.0 | 0 | `539f176ec3834632a5af2207875d2c6b` |
| 170.6 | 1 | 1 | 0.0 | 0 | `61f48bf429cd4615821f4cf8f8177748` |
| 172.6 | 1 | 1 | 0.0 | 0 | `3e109e64ab3a4d4eb14c051c14af2bc7` |
| 174.6 | 1 | 1 | 0.0 | 0 | `b3c1f0ba81f442fca3ac9c8932bda230` |
| 176.2 | 1 | 1 | 0.0 | 0 | `682725c9589c4b6aa3b0d5ef2e5e6785` |
| 177.2 | 1 | 1 | 0.0 | 0 | `9bce4275f22944dd9fcca349e331d1c5` |
| 178.2 | 0 | 1 | 0.0 | -1 | `ee2642e8ecda435a967a81175641d18c` |
| 179.6 | 0 | 1 | 0.0 | 0 | `87007555deef4d9cb9548ba6cea51bdc` |
| 181.6 | 0 | 1 | 0.0 | 0 | `81b0ffaf10284a888ede472e30ac9988` |
| 183.4 | 0 | 1 | 0.0 | 0 | `29cd9244680149b6be86fe179e80b03a` |
| 184.8 | 1 | 1 | 0.0 | 1 | `2145f791fc6643b0a81b2fcbda96ebf2` |
| 185.8 | 1 | 1 | 0.0 | 0 | `b09454e702b7466ca5d993724ebf70f3` |
| 186.8 | 1 | 1 | 0.0 | 0 | `60ce082495b24c6ba711c902aca55bd2` |
| 187.8 | 1 | 1 | 0.0 | 0 | `4764ad9bec6645d281c15654689334cf` |
| 188.8 | 1 | 1 | 0.0 | 0 | `1d541b91c8044099b65ba415ed1197c4` |
| 190.4 | 1 | 1 | 0.0 | 0 | `e2e8b71e62184d879d031a9c295f2ab8` |
| 192.2 | 1 | 1 | 0.0 | 0 | `9cdcbcceb86d427fae14a454c651aa0c` |
| 194.2 | 1 | 1 | 0.0 | 0 | `fdeb3635c99645cf8b622b62c383eca9` |
| 195.2 | 1 | 1 | 0.0 | 0 | `64cfcfb5292346ebb2bea9f9bb9015da` |
| 196.2 | 1 | 1 | 0.0 | 0 | `aba7ff014ffd461eaaaff3a166301b9c` |
| 197.2 | 1 | 1 | 0.0 | 0 | `b6e92d12ce2346858f5739d363068faa` |
| 198.2 | 1 | 1 | 0.0 | 0 | `594b84f1b387494c8ea1b44c498bc523` |
| 199.2 | 1 | 1 | 0.0 | 0 | `fb5b0b0b415a4d4e9c3b155bfe516ab1` |
| 200.8 | 1 | 1 | 0.0 | 0 | `1bb3f5ef6faa48578bca9886749c32d1` |
| 202.4 | 1 | 1 | 0.0 | 0 | `8fadc16f09c04f9380ee8f81416d22aa` |
| 204.0 | 1 | 1 | 0.0 | 0 | `5a02b11648ae45b7ab81bc486ca84f33` |
| 205.2 | 1 | 1 | 0.0 | 0 | `8c35d59f4e9f46c582d67a3ce20cf7a2` |
| 206.2 | 1 | 1 | 0.0 | 0 | `6df3053fcd144cb39f7e54e15ddd75bc` |
| 207.2 | 0 | 1 | 0.0 | -1 | `a56cd89120bd49929013ac40a8ce7569` |
| 208.2 | 0 | 1 | 0.0 | 0 | `b6743253d57d4f10a5be420f60668c98` |
| 209.6 | 0 | 1 | 0.0 | 0 | `3698d7ec711b4173b556de63759127d5` |
| 211.4 | 0 | 1 | 0.0 | 0 | `ddba3bd2383647909a9fba5078d98d4e` |
| 213.2 | 0 | 1 | 0.0 | 0 | `55c8ccc5375a4575a0f894401537f672` |
| 214.4 | 1 | 1 | 0.0 | 1 | `c4810f6ce2fd41fb82070e83a3881b96` |
| 215.4 | 1 | 1 | 0.0 | 0 | `e690ac2fcc794a5f88575b8a2dc5fd40` |
| 216.4 | 1 | 1 | 0.0 | 0 | `415632ea2d13404f896368f175a5f725` |
| 217.4 | 1 | 1 | 0.0 | 0 | `ee064267588946109729818d72bba845` |
| 218.4 | 1 | 1 | 0.0 | 0 | `56af0e51f7a04eafb7a4883e5ea69f74` |
| 220.2 | 1 | 1 | 0.0 | 0 | `903aa6fa56424445bafda60db8899c2e` |
| 222.2 | 1 | 1 | 0.0 | 0 | `b6eebce7e3c744c1ae46bb49b2934b65` |
| 223.8 | 1 | 1 | 0.0 | 0 | `b990385965604ee7baa507574a1e7ad6` |
| 224.8 | 1 | 1 | 0.0 | 0 | `1d780e9ab0844aa39d0fd75a6a7daac2` |
| 225.8 | 1 | 1 | 0.0 | 0 | `b5c9a75c50b04211a4669ba1a79a0e17` |
| 226.8 | 1 | 1 | 0.0 | 0 | `69863a1e12dc44209eb97da87749318c` |
| 227.8 | 1 | 1 | 0.0 | 0 | `7b3e2c10c6f9486ab7edbd5ec550d782` |
| 228.8 | 1 | 1 | 0.0 | 0 | `df08f515c9fe406291f763975aa0dfde` |
| 230.6 | 1 | 1 | 0.0 | 0 | `b5916444e2284cf9a87c17de27e9da01` |
| 232.2 | 1 | 1 | 0.0 | 0 | `4012aa7be3f549cdb56fab2fdcb68055` |
| 234.0 | 1 | 1 | 0.0 | 0 | `9f5c582fc8434f8d95bbf25761bbe41d` |
| 235.0 | 1 | 1 | 0.0 | 0 | `20ca37b0eab346d6af70542574a8c81a` |
| 236.0 | 0 | 1 | 0.0 | -1 | `7e2a76b86ce54be6adf73c863641e2cc` |
| 237.0 | 0 | 1 | 0.0 | 0 | `7e166043b4724beab740184afea50fe4` |
| 239.0 | 0 | 1 | 0.0 | 0 | `fc170382f9194098bb6fec554f1ca108` |
| 240.6 | 0 | 1 | 0.0 | 0 | `b37453da51724cfa8e46fced899c0b13` |
| 242.6 | 0 | 1 | 0.0 | 0 | `a5419d1faf53416eab038a1287b45640` |
| 244.6 | 0 | 1 | 0.0 | 0 | `da6e12bb892c4ec0bb75c464bd2423b7` |
| 246.0 | 1 | 1 | 0.0 | 1 | `301e6987ef7842368215e5e63f0028e8` |
| 247.0 | 1 | 1 | 0.0 | 0 | `e5b4250df52b41c69eede874e32040d1` |
| 248.0 | 1 | 1 | 0.0 | 0 | `7818409f82c74622bba06eae01d2251b` |
| 249.0 | 1 | 1 | 0.0 | 0 | `14a66b93360d4ff19b2324223ba18a9a` |
| 250.0 | 1 | 1 | 0.0 | 0 | `53bc6b33083646ccb84de7f330db01ab` |
| 251.2 | 1 | 1 | 0.0 | 0 | `223c4d9fc79a4fdda22aa44e21806e2e` |
| 252.8 | 1 | 1 | 0.0 | 0 | `3ea71ef4cab6442a8cfe42d781139eda` |
| 254.4 | 1 | 1 | 0.0 | 0 | `cf22f40092764451a00343b3817517c6` |
| 256.0 | 1 | 1 | 0.0 | 0 | `5deb0ecc6202494d82386ae776d8066e` |
| 257.0 | 1 | 1 | 0.0 | 0 | `1672bb2c43d94478b1464fd4492c4cbb` |
| 258.0 | 1 | 1 | 0.0 | 0 | `94482fa848ad41b495d20cbf02f7845c` |
| 259.0 | 1 | 1 | 0.0 | 0 | `030eba178228426fb995756f3f03d770` |
| 260.0 | 1 | 1 | 0.0 | 0 | `72658275464742c3ab20aac46c3a424a` |
| 261.2 | 1 | 1 | 0.0 | 0 | `4ff9fa70580446f78d1901a6d474f1a7` |
| 263.2 | 1 | 1 | 0.0 | 0 | `b54379efeb634fbe803edd2c03c7edf7` |
| 265.2 | 1 | 1 | 0.0 | 0 | `2062d674a9c1438bada557e23c5ed741` |
| 266.4 | 1 | 1 | 0.0 | 0 | `3685dae79e7b43e7bae86506fade04c1` |
| 267.4 | 1 | 1 | 0.0 | 0 | `031d59445b774519ae839f42832e542a` |
| 268.4 | 0 | 1 | 0.0 | -1 | `17ae043acb0e4281a0410c86b172e1e1` |
| 270.2 | 0 | 1 | 0.0 | 0 | `221c8185e29f4e059ff30bc318bf584c` |
| 271.8 | 0 | 1 | 0.0 | 0 | `f0d4da75a11349b5ad0972d036d5bda3` |
| 273.4 | 0 | 1 | 0.0 | 0 | `f2b37788692e4b728c5c1ac1691ea643` |
| 274.6 | 1 | 1 | 0.0 | 1 | `96e8eee4abfa47ccaf85cf6795501814` |
| 275.6 | 1 | 1 | 0.0 | 0 | `feccabb706a4482d86cf63c28f7cdb64` |
| 276.6 | 1 | 1 | 0.0 | 0 | `eb5a1439503442ef8ed6949b01ba6680` |
| 277.6 | 1 | 1 | 0.0 | 0 | `6ef4fc28e8624a958cf9e77c588f8778` |
| 278.6 | 1 | 1 | 0.0 | 0 | `5ef4a2f43f2443cb8da1c3fdc2bc3e83` |
| 280.0 | 1 | 1 | 0.0 | 0 | `d24350327e79472a8b4fce87fb16b992` |
| 282.0 | 1 | 1 | 0.0 | 0 | `81fb7fe9c50b4946ab184736b20d222b` |
| 284.0 | 1 | 1 | 0.0 | 0 | `f5caab1dfb7a4a439b5e7d446765b846` |
| 285.2 | 1 | 1 | 0.0 | 0 | `69ec10f16ceb4429801b41f8c37b0373` |
| 286.2 | 1 | 1 | 0.0 | 0 | `4ced5d580a0941ef9b7df6f1ef550b58` |
| 287.2 | 1 | 1 | 0.0 | 0 | `42e1329c34864e76a497f900f40e45ac` |
| 288.2 | 1 | 1 | 0.0 | 0 | `325be042dc824d5e9d005727c0ae87b5` |
| 289.2 | 1 | 1 | 0.0 | 0 | `aa1ae0b7a4344557ad68118f2a7ee652` |
| 290.6 | 1 | 1 | 0.0 | 0 | `420de49f21fe48d1876449757772c4c2` |
| 292.4 | 1 | 1 | 0.0 | 0 | `9cfa45339d7f4e1a84865f09399584cb` |
| 293.8 | 1 | 1 | 0.0 | 0 | `a923afb397be4341824bcd5c1b259e06` |
| 295.0 | 1 | 1 | 0.0 | 0 | `074ff317e9b345d487ab0037428f9776` |
| 296.0 | 1 | 1 | 0.0 | 0 | `cdba213dd2574bc0b5b8a3a481849466` |
| 297.0 | 1 | 1 | 0.0 | 0 | `893c66930cfb4c3aa994988b24860882` |
| 298.0 | 0 | 1 | 0.0 | -1 | `f74dbc34a66544909a4fe7acade396ad` |
| 299.4 | 0 | 1 | 0.0 | 0 | `e0ca5ab436b64853bf4e50dda3044782` |
| 300.0 | 0 | 1 | 0.0 | 0 | `d187456d75f945a7acf5ce8cf07707c2` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=629
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## cavebots

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1019 | 0.08118591168000829 / 0.39927950999117456 | 0 / 708 | 708 / 0 | 708 / 0 | 133 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 708 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/708 | 0.0% | no attributable action-effect or objective-progress evidence (708) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 87 | 0 / 0 | 42 | 11 | 29.0 | 0 |
| 30.0–60.0 | 104 | 0 / 0 | 69 | 63 | 30.0 | 0 |
| 60.0–90.0 | 101 | 0 / 0 | 98 | 49 | 29.0 | 0 |
| 90.0–120.0 | 101 | 0 / 0 | 33 | 12 | 6.0 | 0 |
| 120.0–150.0 | 90 | 0 / 0 | 6 | 1 | 0.0 | 0 |
| 150.0–180.0 | 115 | 0 / 0 | 15 | 0 | 0.0 | 0 |
| 180.0–210.0 | 117 | 0 / 0 | 1 | 0 | 0.0 | 0 |
| 210.0–240.0 | 111 | 0 / 0 | 9 | 0 | 0.0 | 0 |
| 240.0–270.0 | 111 | 0 / 0 | 8 | 2 | 0.0 | 0 |
| 270.0–300.0 | 82 | 0 / 0 | 189 | 7 | 0.0 | 0 |
| 300.0–307.0931228880072 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b984f1278c7f495d8de3005dee3ee4c9` |
| 2.0 | 2 | 2 | 0.0033333333333333335 | 2 | `c27e5a63d0854fbc81a20270f3af242a` |
| 3.6 | 3 | 3 | 0.005 | 1 | `fdb2b0f202c54c3ab24fc600b33c5063` |
| 4.6 | 4 | 4 | 0.006666666666666667 | 1 | `7494173d4f1f427dbd2c3cb08309935f` |
| 6.0 | 6 | 6 | 0.01 | 2 | `1d8c70dff61d4ec18ed449fb9a877553` |
| 7.8 | 8 | 8 | 0.013333333333333334 | 2 | `45a89256e5cc4b62b55eb1255ae3aafd` |
| 9.8 | 10 | 10 | 0.016666666666666666 | 2 | `caabe6d1859c48b9a01b7d202323a0d6` |
| 11.2 | 11 | 11 | 0.018333333333333333 | 1 | `6f5625125e7a4de4a199e61c73ff312d` |
| 12.8 | 12 | 12 | 0.02 | 1 | `1b2cbad0063e4297a5a861a1fe06daa7` |
| 14.4 | 14 | 14 | 0.023333333333333334 | 2 | `cd60fe1fb7eb4d24b3d5f55efed5e6cd` |
| 16.0 | 16 | 16 | 0.02666666666666667 | 2 | `61a272695bae479ca6747fe6f2e5fa16` |
| 17.2 | 17 | 17 | 0.028333333333333332 | 1 | `50b4864591cf4e22ad02f0c7bb108440` |
| 18.8 | 19 | 19 | 0.03166666666666667 | 2 | `4df680d128324d60a2806a3c09b760fc` |
| 20.4 | 20 | 20 | 0.03333333333333333 | 1 | `bf717310e87d468f8bff31d1de04e609` |
| 22.0 | 22 | 22 | 0.03666666666666667 | 2 | `518d88f9883647b4a73c6ce60691eb6a` |
| 23.0 | 23 | 23 | 0.03833333333333333 | 1 | `2352a79b42184e4ebae2907696a2421a` |
| 24.0 | 24 | 24 | 0.04 | 1 | `671accf5d87c4912a16f27f3b2bb42ec` |
| 25.0 | 25 | 25 | 0.041666666666666664 | 1 | `98f59c2a34d644b788ad5af528892597` |
| 26.0 | 26 | 26 | 0.043333333333333335 | 1 | `21e97f1c0d6e4eeea39754092ead98b7` |
| 27.2 | 27 | 27 | 0.045 | 1 | `4bb6cf00f8114e43bf988eb547cf84b3` |
| 29.0 | 29 | 29 | 0.04833333333333333 | 2 | `5999f296bbff4e79a35c5fec9d4d7be7` |
| 30.6 | 30 | 30 | 0.05 | 1 | `fa5b49ee1a4d4d81ae9c7fa9ee103b10` |
| 32.2 | 32 | 32 | 0.05333333333333334 | 2 | `6798b81942f94085b1b56388bac45d8d` |
| 33.2 | 33 | 33 | 0.055 | 1 | `57e28397cb1b4f08a81d14513e687cf7` |
| 34.2 | 34 | 34 | 0.056666666666666664 | 1 | `a1e15b8240e54c4a92f21c3e141e5641` |
| 35.2 | 35 | 35 | 0.058333333333333334 | 1 | `41cbfcca2ccf4a0087d67b44a98594e3` |
| 36.2 | 36 | 36 | 0.06 | 1 | `52b6638611cf4452b4d1c46b93e59ad2` |
| 37.4 | 37 | 37 | 0.06166666666666667 | 1 | `e220488ea56342ca86ef5a50c1c21831` |
| 38.8 | 39 | 39 | 0.065 | 2 | `8dd6c89941b74a4497480863216be69d` |
| 40.4 | 40 | 40 | 0.06666666666666667 | 1 | `17852f5fbdda4035baefa5a60c53e307` |
| 42.2 | 42 | 42 | 0.07 | 2 | `ee55dfb4f2f045d48253dd66dac37fbf` |
| 43.2 | 43 | 43 | 0.07166666666666667 | 1 | `53e7f85ca65440268fe2c98be76e4d64` |
| 44.2 | 44 | 44 | 0.07333333333333333 | 1 | `1c9829f3d823420e87fd41323e8312af` |
| 45.2 | 45 | 45 | 0.075 | 1 | `9c7b8a3aede34f7eb9c1ea9e1424b760` |
| 46.2 | 46 | 46 | 0.07666666666666666 | 1 | `a9c2ccf7ebdf489bbd8e108194587666` |
| 47.2 | 47 | 47 | 0.07833333333333334 | 1 | `78b103ec8e7841c28155833a7eaeb040` |
| 48.8 | 49 | 49 | 0.08166666666666667 | 2 | `13b8bb1d8ec54c088c29498c7135822e` |
| 50.4 | 50 | 50 | 0.08333333333333333 | 1 | `779eb2ebdda44b9cbb909da0a64c4350` |
| 52.2 | 52 | 52 | 0.08666666666666667 | 2 | `0300e5e14b4944619b7eb4fcd2d41412` |
| 53.2 | 53 | 53 | 0.08833333333333333 | 1 | `e95b85fe51b8428cbd5ecd8425655bd0` |
| 54.2 | 54 | 54 | 0.09 | 1 | `4f0eafd921bd4ce0856041748361817d` |
| 55.2 | 55 | 55 | 0.09166666666666666 | 1 | `4d14ab842dd044da96dba8f23ff87601` |
| 56.2 | 56 | 56 | 0.09333333333333334 | 1 | `c83b300b2dbf4c6aac44ce49835cb5e5` |
| 57.2 | 57 | 57 | 0.095 | 1 | `d56cd1a04a824ffa90d1c50d6e7b8453` |
| 58.8 | 59 | 59 | 0.09833333333333333 | 2 | `1fbf30a2d0774adf9a2b339e6b862163` |
| 60.6 | 60 | 60 | 0.1 | 1 | `09e60a961c9b4171a9cf669d34c8b850` |
| 62.2 | 62 | 62 | 0.10333333333333333 | 2 | `a3077fca05ae45edaff945d1e8b585af` |
| 63.2 | 63 | 63 | 0.105 | 1 | `64b4415f13804befa7c4936458a093a8` |
| 64.2 | 64 | 64 | 0.10666666666666667 | 1 | `7dc513cfd59744baa057c290674ed30b` |
| 65.2 | 65 | 65 | 0.10833333333333334 | 1 | `e8233f80dc0847afb21e8db7310b882c` |
| 66.2 | 66 | 66 | 0.11 | 1 | `d888745b720b4b49865a4dcba21c6ed2` |
| 67.2 | 67 | 67 | 0.11166666666666666 | 1 | `b128930044614749b8bb2389931eebb8` |
| 69.0 | 69 | 69 | 0.115 | 2 | `8ee36240102c492185e189d0a05276a0` |
| 70.8 | 71 | 71 | 0.11833333333333333 | 2 | `59ad9d3124be410e9d019ce4d4bb8d27` |
| 72.4 | 72 | 72 | 0.12 | 1 | `c0ad0a52ab824a1396cdd9f3a0e93d82` |
| 73.4 | 73 | 73 | 0.12166666666666667 | 1 | `3c0fa8967d8245c3b0a359693bdb947d` |
| 74.4 | 74 | 74 | 0.12333333333333334 | 1 | `247fe666a5d643fc8fc60a3f800c77e9` |
| 75.4 | 75 | 75 | 0.125 | 1 | `9327ed6f42e34ea3a7edd23e3ed561c0` |
| 76.4 | 76 | 76 | 0.12666666666666668 | 1 | `8dd02183f2744380b1f3d01ae27c016c` |
| 77.4 | 77 | 77 | 0.12833333333333333 | 1 | `bf5f821024a743f3b5621b8e7a55fb63` |
| 79.0 | 79 | 79 | 0.13166666666666665 | 2 | `33597d15fbbb4c5ca827a7db0ff93706` |
| 80.6 | 80 | 80 | 0.13333333333333333 | 1 | `800a16e7bc6d4fe488720ec469f7b522` |
| 82.0 | 82 | 82 | 0.13666666666666666 | 2 | `b3ebf5b9858841728e23fd3e7f78a822` |
| 83.2 | 83 | 83 | 0.13833333333333334 | 1 | `b2f19de89ad04a6ba375939d5977f834` |
| 84.2 | 84 | 84 | 0.14 | 1 | `e2c47f76ea6d438c8f2ce41b38fee94b` |
| 85.2 | 85 | 85 | 0.14166666666666666 | 1 | `feacb23bdb394128bcc017980f714e14` |
| 86.2 | 86 | 86 | 0.14333333333333334 | 1 | `84282efec22e4a97bb71f2d48ffb18a5` |
| 87.2 | 87 | 87 | 0.145 | 1 | `3926bbaab6ae4669ba165ff96e4cf532` |
| 88.6 | 88 | 88 | 0.14666666666666667 | 1 | `a0ce083df1c54940a6b07aa55f9ac190` |
| 90.4 | 90 | 90 | 0.15 | 2 | `2139c96d90c849c3a64cfedffde8da29` |
| 92.0 | 92 | 92 | 0.15333333333333332 | 2 | `4858f4d1dbd146f9888d478a5ed78594` |
| 93.2 | 93 | 93 | 0.155 | 1 | `61706fdd98ac4a54be5d6141f86416fb` |
| 94.6 | 94 | 94 | 0.15666666666666668 | 1 | `cc2c61dd87784726bd1acbd714c09884` |
| 96.2 | 94 | 94 | 0.15666666666666668 | 0 | `683931199aba4de6a424daafdd256b57` |
| 97.8 | 94 | 94 | 0.15666666666666668 | 0 | `d602f626005f49bdaaa46a0845f36b53` |
| 99.4 | 94 | 94 | 0.15666666666666668 | 0 | `f531f8509e174c4c9eab04db62ee1a46` |
| 100.4 | 94 | 94 | 0.15666666666666668 | 0 | `fd9eb35ca0fc41a185d745710f8d214b` |
| 101.4 | 94 | 94 | 0.15666666666666668 | 0 | `00e1ba9d30f84405aa61fb4102795cba` |
| 102.6 | 94 | 94 | 0.15666666666666668 | 0 | `4c4bbb24eb6f4e06854ce8d63b50a2e6` |
| 103.6 | 94 | 94 | 0.15666666666666668 | 0 | `32d8dda483b84ee8af54d9f7f559b85d` |
| 104.6 | 94 | 94 | 0.15666666666666668 | 0 | `ab26428da67e4c158ed302f100dbaece` |
| 105.6 | 94 | 94 | 0.15666666666666668 | 0 | `61eeb5856ff64a3ea884c9cf62307d84` |
| 106.6 | 94 | 94 | 0.15666666666666668 | 0 | `1008ae13996b4e34b8f15f2060c8ae60` |
| 107.6 | 94 | 94 | 0.15666666666666668 | 0 | `2399a5df5d214c3b846b0356303d0bbc` |
| 108.6 | 94 | 94 | 0.15666666666666668 | 0 | `1785d932389841d9a7006d9a565e5503` |
| 110.4 | 94 | 94 | 0.15666666666666668 | 0 | `7db5c1218ad24ac7b56a5f41d1ac3968` |
| 111.6 | 94 | 94 | 0.15666666666666668 | 0 | `bd2f1ebcf23e4014b7be1c2f1b586b2e` |
| 112.6 | 94 | 94 | 0.15666666666666668 | 0 | `6e2a3dbec6d3454b96e6aafaf208e909` |
| 113.6 | 94 | 94 | 0.15666666666666668 | 0 | `e1d01f51d1a74ed18c21f8d83a618027` |
| 114.6 | 94 | 94 | 0.15666666666666668 | 0 | `2dac4894937b402bbc48f346a8d22e95` |
| 115.6 | 94 | 94 | 0.15666666666666668 | 0 | `7b6c6c90b1be4fd195caf5eae09a9875` |
| 117.2 | 94 | 94 | 0.15666666666666668 | 0 | `b5adbdbfc1264317aa8144039d4b1e28` |
| 119.0 | 94 | 94 | 0.15666666666666668 | 0 | `b9388dae42b54ac58f44b9a512ba1044` |
| 120.2 | 94 | 94 | 0.15666666666666668 | 0 | `f4208f0c5cb04e18b50697cc9c291d58` |
| 121.2 | 94 | 94 | 0.15666666666666668 | 0 | `9b5dffe9088c4fa1baf110aa1cae7e5b` |
| 122.2 | 94 | 94 | 0.15666666666666668 | 0 | `35df6876e4024da5b323e41035b796f5` |
| 123.2 | 94 | 94 | 0.15666666666666668 | 0 | `df23073c636849eebaf27a98fcb8c453` |
| 124.2 | 94 | 94 | 0.15666666666666668 | 0 | `53eef31a0db34975b7fbadf23ae11300` |
| 125.8 | 94 | 94 | 0.15666666666666668 | 0 | `97d3c60000434ed689813cd75413d32f` |
| 127.6 | 94 | 94 | 0.15666666666666668 | 0 | `26871a448539438ba130332e75cd7a2a` |
| 129.0 | 94 | 94 | 0.15666666666666668 | 0 | `15f406280ea34f71ba91c4e75046c5fa` |
| 130.0 | 94 | 94 | 0.15666666666666668 | 0 | `fec66c6952b24340a820ea6762f9acf4` |
| 131.0 | 94 | 94 | 0.15666666666666668 | 0 | `e0cfd658b785457785947e19231bcfe9` |
| 132.0 | 94 | 94 | 0.15666666666666668 | 0 | `791443a4f8f142a0affb24a39995e772` |
| 133.0 | 94 | 94 | 0.15666666666666668 | 0 | `5af92fee030a4873acf5511d18d71dff` |
| 134.2 | 94 | 94 | 0.15666666666666668 | 0 | `30577f8e72c14f78a67cf509b6a0519f` |
| 136.2 | 94 | 94 | 0.15666666666666668 | 0 | `28d2a1643c48488ea9eb81733ef84fb5` |
| 137.8 | 94 | 94 | 0.15666666666666668 | 0 | `1e613d4810e64a808ab499276f013d6c` |
| 139.4 | 94 | 94 | 0.15666666666666668 | 0 | `f8abf2f6bc774607836e8213ce713f38` |
| 141.0 | 94 | 94 | 0.15666666666666668 | 0 | `7115668d502f410c919d739412e14f05` |
| 143.0 | 94 | 94 | 0.15666666666666668 | 0 | `02f5a506eeb04de69a61dfd787f5d7ba` |
| 144.6 | 94 | 94 | 0.15666666666666668 | 0 | `a20cb9e314ec421d95de0b18982d5258` |
| 146.2 | 94 | 94 | 0.15666666666666668 | 0 | `a2176dbd759543ce89b5bc71495dcba8` |
| 147.8 | 94 | 94 | 0.15666666666666668 | 0 | `1ad6a4747006424f83d8964bcd212055` |
| 149.2 | 94 | 94 | 0.15666666666666668 | 0 | `0b5e74254e0e40a68410d4edaf4196c3` |
| 151.2 | 94 | 94 | 0.15666666666666668 | 0 | `e43baf5b2bdf42439b59c184962d381c` |
| 153.2 | 94 | 94 | 0.15666666666666668 | 0 | `0f7b1a88919b46a2a9189e5798341dc2` |
| 155.2 | 94 | 94 | 0.15666666666666668 | 0 | `39c3a6793d3142f79ee0ec7f58d4155e` |
| 156.6 | 94 | 94 | 0.15666666666666668 | 0 | `2902209b883a48d2ac1b4d3475b801c1` |
| 157.6 | 94 | 94 | 0.15666666666666668 | 0 | `9cd8abac60f14bda8322c2de31289d08` |
| 158.6 | 94 | 94 | 0.15666666666666668 | 0 | `69d5e75f299348099d3dcc367b502915` |
| 159.6 | 94 | 94 | 0.15666666666666668 | 0 | `401a09c14422452fbc837615d46719a2` |
| 160.6 | 94 | 94 | 0.15666666666666668 | 0 | `f8ed0d77bf33496abcd9c02b3dc90185` |
| 162.0 | 94 | 94 | 0.15666666666666668 | 0 | `f4b84407ae9f4c14997d8250560ade7f` |
| 163.6 | 94 | 94 | 0.15666666666666668 | 0 | `50532470cb74486ba04f29b919401158` |
| 165.0 | 94 | 94 | 0.15666666666666668 | 0 | `e3ab1e3b6c854abd9cb22bd6b7480a95` |
| 166.0 | 94 | 94 | 0.15666666666666668 | 0 | `b9dd19773bb54ba0bcbac5efc40b669d` |
| 167.0 | 94 | 94 | 0.15666666666666668 | 0 | `bf2a4eedf46544f8b0e00c0a5f9f52d1` |
| 168.0 | 94 | 94 | 0.15666666666666668 | 0 | `40362e646f2b4fa898e9778955df5e96` |
| 169.0 | 94 | 94 | 0.15666666666666668 | 0 | `fd291d96818e4b48a1c20acae64d7a6f` |
| 170.0 | 94 | 94 | 0.15666666666666668 | 0 | `ea07e4cf57a64f0fa469bc1c1fb2a205` |
| 171.6 | 94 | 94 | 0.15666666666666668 | 0 | `ed2611f0c5944f3fbd74d0bbdcd2fcb2` |
| 172.8 | 94 | 94 | 0.15666666666666668 | 0 | `963b29ecb11b4f309c51041b808d8224` |
| 173.8 | 94 | 94 | 0.15666666666666668 | 0 | `0ff840ece27841ab8ed4877753e85ba9` |
| 174.8 | 94 | 94 | 0.15666666666666668 | 0 | `4c25e7c2530244db9c250357e8f18379` |
| 175.8 | 94 | 94 | 0.15666666666666668 | 0 | `a000902e32ba49f8aac215e3bc1d3cf8` |
| 176.8 | 94 | 94 | 0.15666666666666668 | 0 | `a11adffa80064d1e9ce0bcd6036f3c4b` |
| 177.8 | 94 | 94 | 0.15666666666666668 | 0 | `fecbd3b414664db1b970c3c32951366d` |
| 179.0 | 94 | 94 | 0.15666666666666668 | 0 | `d99afc63c4514245890216dbc152a840` |
| 180.6 | 94 | 94 | 0.15666666666666668 | 0 | `70b141adada24c39bb26cfbd913f6fec` |
| 181.8 | 94 | 94 | 0.15666666666666668 | 0 | `04cefcbf4c5645059edfabcb99eb0ffa` |
| 182.8 | 94 | 94 | 0.15666666666666668 | 0 | `71d286e1fcbc4da8a1d1c7587236a9da` |
| 183.8 | 94 | 94 | 0.15666666666666668 | 0 | `ed08650b76fa48b2bf3ee34d4c9c8c13` |
| 184.8 | 94 | 94 | 0.15666666666666668 | 0 | `04ddf5bb4b75467dabe5437e9fbbe951` |
| 185.8 | 94 | 94 | 0.15666666666666668 | 0 | `927546e29a4641efade2df5ef710c2d0` |
| 186.8 | 94 | 94 | 0.15666666666666668 | 0 | `c6126484a7384a9981d9b6dafd03ff3f` |
| 188.0 | 94 | 94 | 0.15666666666666668 | 0 | `7ba97c1cd6f84ac0a058d15811bd8851` |
| 189.6 | 94 | 94 | 0.15666666666666668 | 0 | `cbffceefeef6460194cc5abeb5ca8cf9` |
| 190.6 | 94 | 94 | 0.15666666666666668 | 0 | `12ea5a48f7ea48629f973a1aae541d78` |
| 191.6 | 94 | 94 | 0.15666666666666668 | 0 | `bc91e0196d6d4a35aec9c31fe5f0c56f` |
| 192.6 | 94 | 94 | 0.15666666666666668 | 0 | `01e21b3aa110445cba86765b404d7786` |
| 193.6 | 94 | 94 | 0.15666666666666668 | 0 | `91cb6b2531664190ad99cc12cced6958` |
| 194.6 | 94 | 94 | 0.15666666666666668 | 0 | `d2bf2fa81de74a2cbfff159b0b441f2a` |
| 195.8 | 94 | 94 | 0.15666666666666668 | 0 | `6e2fb4982d874c749d80bd71bd9382e9` |
| 197.2 | 94 | 94 | 0.15666666666666668 | 0 | `76242835dd4647208663d790a2ba62ba` |
| 199.0 | 94 | 94 | 0.15666666666666668 | 0 | `a43263cfc32d4047887da5636c7caa84` |
| 200.2 | 94 | 94 | 0.15666666666666668 | 0 | `b7ce24f7dcdc4bc5a6e481f557a4989f` |
| 201.2 | 94 | 94 | 0.15666666666666668 | 0 | `bcd535ef7ee240f0baed734f1a2bc9f6` |
| 202.2 | 94 | 94 | 0.15666666666666668 | 0 | `6d3d83fafc3e42bcaf8e20fc3020b55d` |
| 203.2 | 94 | 94 | 0.15666666666666668 | 0 | `22de5e6cedea470380227f390ed3d8c3` |
| 204.2 | 94 | 94 | 0.15666666666666668 | 0 | `890975efb2a34e27ba21b17e8137f766` |
| 205.2 | 94 | 94 | 0.15666666666666668 | 0 | `cfb51e6be58b4477848d7eb4182a3991` |
| 206.2 | 94 | 94 | 0.15666666666666668 | 0 | `523c9e5b05ba4313a57c6fe0f703e1ae` |
| 208.2 | 94 | 94 | 0.15666666666666668 | 0 | `e4acac07621c48d190b0c4e49d0249b4` |
| 209.8 | 94 | 94 | 0.15666666666666668 | 0 | `8942c63a0a5048ac92169aae09e0902b` |
| 211.6 | 94 | 94 | 0.15666666666666668 | 0 | `bdc8648464b342f7aee46b88984c0947` |
| 212.6 | 94 | 94 | 0.15666666666666668 | 0 | `16d79d8f9b054c3dbedfb406fdfbc91f` |
| 213.6 | 94 | 94 | 0.15666666666666668 | 0 | `09498c2aa2344aa8bf0b5d5974a28769` |
| 214.6 | 94 | 94 | 0.15666666666666668 | 0 | `80e75d914422410bb109fb735ea4749d` |
| 215.6 | 94 | 94 | 0.15666666666666668 | 0 | `b7efbd9ffd99448da7ed3603ecb4acb8` |
| 216.6 | 94 | 94 | 0.15666666666666668 | 0 | `ab693de7ccbb4c269f58c02aba859ebb` |
| 217.8 | 94 | 94 | 0.15666666666666668 | 0 | `2cd4e24602e041a58a1d860dffa2456f` |
| 219.4 | 94 | 94 | 0.15666666666666668 | 0 | `98827dc35a374a02a3c1d656264f2fb5` |
| 221.0 | 94 | 94 | 0.15666666666666668 | 0 | `5f3c89d8eed646208fe779eb600a5b25` |
| 222.4 | 94 | 94 | 0.15666666666666668 | 0 | `7d99d8c1071948a58ce800670a074983` |
| 223.4 | 94 | 94 | 0.15666666666666668 | 0 | `f0168d2089f648beb8121577b9dde4d7` |
| 224.4 | 94 | 94 | 0.15666666666666668 | 0 | `9b98d6cd29bd4ff7b4c7c24587469631` |
| 225.4 | 94 | 94 | 0.15666666666666668 | 0 | `e31489e2d6c94c9fb28d95a8f7eba2d4` |
| 226.4 | 94 | 94 | 0.15666666666666668 | 0 | `729889a584d74bb980056e2a2fc7fe0c` |
| 227.8 | 94 | 94 | 0.15666666666666668 | 0 | `c9be806458334ad2a3a150136bd49375` |
| 229.2 | 94 | 94 | 0.15666666666666668 | 0 | `3f204b08339348e3a0c3b28744401e9b` |
| 230.2 | 94 | 94 | 0.15666666666666668 | 0 | `715db886b2f14a4bbc334552021512ad` |
| 231.2 | 94 | 94 | 0.15666666666666668 | 0 | `ae64928dbbe54a2c962e00f2832329dc` |
| 232.2 | 94 | 94 | 0.15666666666666668 | 0 | `701ff76844f84185ae98803794190687` |
| 233.2 | 94 | 94 | 0.15666666666666668 | 0 | `b486c13f30f7445a9ac1c8a2eb907798` |
| 234.6 | 94 | 94 | 0.15666666666666668 | 0 | `ffc16cb1d1964a24931e77e428c55cce` |
| 236.2 | 94 | 94 | 0.15666666666666668 | 0 | `03424019efd2494f8423088297874895` |
| 238.0 | 94 | 94 | 0.15666666666666668 | 0 | `c05edba5032042ee8d40dedb543da1eb` |
| 239.0 | 94 | 94 | 0.15666666666666668 | 0 | `45d4b931ef8f4f9baa776efbc4cbea61` |
| 240.0 | 94 | 94 | 0.15666666666666668 | 0 | `13787b97d90e43c2a7e4c1ccb3138e84` |
| 241.0 | 94 | 94 | 0.15666666666666668 | 0 | `8a966fe0de1e4776bd919703e8f9208a` |
| 242.0 | 94 | 94 | 0.15666666666666668 | 0 | `56ecf96418ee4bbeb36320de639c8944` |
| 243.0 | 94 | 94 | 0.15666666666666668 | 0 | `e61e49402adb4cf3acd810a85adb4ee0` |
| 244.0 | 94 | 94 | 0.15666666666666668 | 0 | `8deece10783d4db895e6404288f1f89b` |
| 246.0 | 94 | 94 | 0.15666666666666668 | 0 | `8a51bfc5dc234a138df1401bd2621a12` |
| 247.8 | 94 | 94 | 0.15666666666666668 | 0 | `6f85ac4d93054f65ad69c3704234ba80` |
| 249.6 | 94 | 94 | 0.15666666666666668 | 0 | `e85a7c69a6b54723a0d27921ef37404c` |
| 251.2 | 94 | 94 | 0.15666666666666668 | 0 | `199e3bb6398249ba828cddc47de86cac` |
| 252.2 | 94 | 94 | 0.15666666666666668 | 0 | `1f4f19af8b35459a95212971da848c95` |
| 253.2 | 94 | 94 | 0.15666666666666668 | 0 | `ef5220c8da514e229772b53054ff7df2` |
| 254.2 | 94 | 94 | 0.15666666666666668 | 0 | `d8443fc20978422ba337fdc2e97ab17d` |
| 255.2 | 94 | 94 | 0.15666666666666668 | 0 | `77fda709e8b9438297e40e8b0a42134d` |
| 256.2 | 94 | 94 | 0.15666666666666668 | 0 | `40b508b8f7a4405f96d4bee621125bea` |
| 257.2 | 94 | 94 | 0.15666666666666668 | 0 | `497e9611c7cd49858e36331262a447e1` |
| 258.6 | 94 | 94 | 0.15666666666666668 | 0 | `fb9cd337a92d4af493fe3a029a4c4e97` |
| 260.0 | 94 | 94 | 0.15666666666666668 | 0 | `382edc7a13244ba695475d3d227def56` |
| 261.0 | 94 | 94 | 0.15666666666666668 | 0 | `164403b4ea3b4576a870131087390caf` |
| 262.0 | 94 | 94 | 0.15666666666666668 | 0 | `6d9cee191bd14a12bc72e9ae6782da25` |
| 263.0 | 94 | 94 | 0.15666666666666668 | 0 | `4f95496bcc704dbfa6bb0b274f2ab12d` |
| 264.0 | 94 | 94 | 0.15666666666666668 | 0 | `d888634735004286870d73bb42253173` |
| 265.0 | 94 | 94 | 0.15666666666666668 | 0 | `7ceffbfe8de648a0960e5e7ccf79aa5a` |
| 266.6 | 94 | 94 | 0.15666666666666668 | 0 | `e916d0f055e3403eb17dfcff40c64c13` |
| 268.4 | 94 | 94 | 0.15666666666666668 | 0 | `de7fe175f5354567ba196d625d773072` |
| 270.4 | 94 | 94 | 0.15666666666666668 | 0 | `3e0e7208fdee455eb757b1e4cb261425` |
| 272.4 | 94 | 94 | 0.15666666666666668 | 0 | `91fe84bf1c624d7a83df0e334048fae5` |
| 274.4 | 94 | 94 | 0.15666666666666668 | 0 | `fc61af7093ef4ff5bb32bcc4847e1c1f` |
| 276.2 | 94 | 94 | 0.15666666666666668 | 0 | `c65bc52cb9b14aaabed2efc122a24536` |
| 278.2 | 94 | 94 | 0.15666666666666668 | 0 | `75ae9590846c4d498f0f63ea43d3ab23` |
| 280.0 | 94 | 94 | 0.15666666666666668 | 0 | `7a2f3e68ded748eda4e05a84d2eeaa4b` |
| 281.8 | 94 | 94 | 0.15666666666666668 | 0 | `c8484c0b6f6f4cdb8d51e038507a6cfb` |
| 283.4 | 94 | 94 | 0.15666666666666668 | 0 | `6e6fb86bf2b841fbafed97695e52b74e` |
| 284.8 | 94 | 94 | 0.15666666666666668 | 0 | `ef2b1c2bf2c2496da9618ae5001fa5bc` |
| 285.8 | 94 | 94 | 0.15666666666666668 | 0 | `7cda92f5b2cd457881ed3dec6e41bf98` |
| 286.8 | 94 | 94 | 0.15666666666666668 | 0 | `1b1c7dec16df4124b966a30df5f1db5b` |
| 287.8 | 94 | 94 | 0.15666666666666668 | 0 | `49071ced95ab438f89c1e22a1fc8281d` |
| 288.8 | 94 | 94 | 0.15666666666666668 | 0 | `d052e3590e694aae88b46c8453a01844` |
| 289.8 | 94 | 94 | 0.15666666666666668 | 0 | `2d3ca9bdb8e64e138fa97b3482b077ca` |
| 291.6 | 94 | 94 | 0.15666666666666668 | 0 | `3467cbb570fe46cda2d9d7590467b83a` |
| 293.0 | 94 | 94 | 0.15666666666666668 | 0 | `d80d4b7a740b4bef9cbfb015fd76cb8a` |
| 294.4 | 94 | 94 | 0.15666666666666668 | 0 | `a974f5cdc1634c8681c0fd9fb9d8e9c9` |
| 296.2 | 94 | 94 | 0.15666666666666668 | 0 | `0e20aa4394e146a1902112d85780f340` |
| 297.8 | 94 | 94 | 0.15666666666666668 | 0 | `5496aefe84d347b78c6e25421b4f696a` |
| 299.0 | 94 | 94 | 0.15666666666666668 | 0 | `20944b49b748456ba3d3bdc58907d7be` |
| 300.0 | 94 | 94 | 0.15666666666666668 | 0 | `4a854100097e43a2b2af8e2022ca5fcc` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=708
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## off_line

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 1331 | 0.04039706801662176 / 0.1270341589988675 | 0 / 887 | 887 / 0 | 887 / 0 | 276 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 887 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/887 | 0.0% | no attributable action-effect or objective-progress evidence (887) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 138 | 0 / 0 | 59 | 13 | 9.0 | 0 |
| 30.0–60.0 | 135 | 0 / 0 | 318 | 48 | 7.0 | 0 |
| 60.0–90.0 | 140 | 0 / 0 | 661 | 48 | 18.0 | 0 |
| 90.0–120.0 | 127 | 0 / 0 | 512 | 36 | 1.0 | 0 |
| 120.0–150.0 | 133 | 0 / 0 | 642 | 8 | -5.0 | 0 |
| 150.0–180.0 | 136 | 0 / 0 | 52 | 12 | 5.0 | 0 |
| 180.0–210.0 | 131 | 0 / 0 | 62 | 37 | -13.0 | 0 |
| 210.0–240.0 | 133 | 0 / 0 | 1310 | 46 | 39.0 | 0 |
| 240.0–270.0 | 131 | 0 / 0 | 1103 | 25 | -38.0 | 0 |
| 270.0–300.0 | 127 | 0 / 0 | 493 | 21 | 14.0 | 0 |
| 300.0–300.38946530400426 | 0 | 0 / 0 | 0 | 0 | 2.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `e5cdc85bb075469ba9fe1578d54fb39a` |
| 1.4 | 2 | 2 | 0.002560819462227913 | 2 | `e0643b6499c94795b0c7fa95fa657ff9` |
| 2.4 | 8 | 8 | 0.010243277848911651 | 6 | `ee776a50a6ec4bdaaf09a82e0fd25236` |
| 3.4 | 14 | 14 | 0.01792573623559539 | 6 | `0ced0ce34e6a4268807069c835f20868` |
| 4.4 | 16 | 16 | 0.020486555697823303 | 2 | `f364c8bc77814ac79b08e0d3ced659f9` |
| 5.4 | 1 | 16 | 0.020486555697823303 | -15 | `3e116538b1e4405fb0b8f493c0adc4c6` |
| 6.4 | 7 | 16 | 0.020486555697823303 | 6 | `a23da6f09de44d1795914c4289ca21a3` |
| 7.4 | 8 | 16 | 0.020486555697823303 | 1 | `5654251e1a7d4174b87e92a226a1352a` |
| 8.4 | 8 | 16 | 0.020486555697823303 | 0 | `332f82b5df7846238b79d45af29ebae6` |
| 9.4 | 8 | 16 | 0.020486555697823303 | 0 | `e1b79cc24f5447fcacc09b4651e7ea49` |
| 10.4 | 5 | 16 | 0.020486555697823303 | -3 | `c94a09f5b601424488193fee7564e738` |
| 11.4 | 11 | 16 | 0.020486555697823303 | 6 | `df02a508cc054a40b84e66b8deae04de` |
| 12.6 | 19 | 19 | 0.024327784891165175 | 8 | `29490010a69c4f24a01ebae137467350` |
| 13.6 | 25 | 25 | 0.03201024327784891 | 6 | `39eff45cba5d47cfa6b18fda45745648` |
| 14.6 | 28 | 28 | 0.03585147247119078 | 3 | `c3a3e3eb5d6d4c24966a7eae503dab24` |
| 15.6 | 29 | 29 | 0.03713188220230474 | 1 | `e3bd06f2e7be4f7596454f4825fbdea7` |
| 16.6 | 35 | 35 | 0.04481434058898848 | 6 | `e86891903acd49fb9f144b695391304f` |
| 17.6 | 36 | 36 | 0.046094750320102434 | 1 | `d894671bd2d342568ef92421f2b35c90` |
| 18.6 | 5 | 36 | 0.046094750320102434 | -31 | `ff4fd163aa044d83ae54685b948962ac` |
| 19.8 | 13 | 36 | 0.046094750320102434 | 8 | `3e9621a4afc6401f93e96f0a401c87df` |
| 20.8 | 19 | 36 | 0.046094750320102434 | 6 | `715eccbc368643aa804ff3f66ea407ce` |
| 21.8 | 25 | 36 | 0.046094750320102434 | 6 | `4d671b844dfa46eeac9478599a68b47d` |
| 22.8 | 30 | 36 | 0.046094750320102434 | 5 | `d845df4879f04ee4a7c964bb913c294a` |
| 23.8 | 30 | 36 | 0.046094750320102434 | 0 | `6258652393304294934e413f7198a1f2` |
| 24.8 | 3 | 36 | 0.046094750320102434 | -27 | `67510d118af44551ae040494cc73f0e9` |
| 25.8 | 9 | 36 | 0.046094750320102434 | 6 | `43fd8be1fce64f0ea6e93eadbed1a15d` |
| 26.8 | 15 | 36 | 0.046094750320102434 | 6 | `6bdf9d0ad08344a7a98efa81b3709e83` |
| 27.8 | 17 | 36 | 0.046094750320102434 | 2 | `0cb86616cd9a4ea3806fb0c535978b27` |
| 28.8 | 2 | 36 | 0.046094750320102434 | -15 | `5f85b395daaf471c916ac11eea7c5b49` |
| 30.0 | 9 | 36 | 0.046094750320102434 | 7 | `89997d505540494cb1ca70fdbcc39866` |
| 31.0 | 15 | 36 | 0.046094750320102434 | 6 | `d103f7f3ee544182b7b8f8ba642a9855` |
| 32.0 | 21 | 36 | 0.046094750320102434 | 6 | `379c5ec9383f49d6bb0199da888bf7fb` |
| 33.0 | 25 | 36 | 0.046094750320102434 | 4 | `6c0a8c44883f4c4eaaf709e0c8590cb0` |
| 34.0 | 25 | 36 | 0.046094750320102434 | 0 | `2898fae047f84d14b587bea6a394995a` |
| 35.0 | 4 | 36 | 0.046094750320102434 | -21 | `91b6ccdac9d04486b17b37bd31b4fbcb` |
| 36.0 | 10 | 36 | 0.046094750320102434 | 6 | `78538ae1a5f64cefb3462d3ed461c06c` |
| 37.0 | 16 | 36 | 0.046094750320102434 | 6 | `17075c584c8d49d79fd3b0b9e927c445` |
| 38.0 | 22 | 36 | 0.046094750320102434 | 6 | `2aa12b1212ef4f5ab6346104441f033f` |
| 39.0 | 29 | 36 | 0.046094750320102434 | 7 | `b130424c3173437c9721c9e4509ef38e` |
| 40.4 | 38 | 38 | 0.04865556978233035 | 9 | `9d21f21622494bddb5e3ef223270e61a` |
| 41.6 | 44 | 44 | 0.056338028169014086 | 6 | `998096a0a6484af7a041dcd8cb8b9877` |
| 42.6 | 50 | 50 | 0.06402048655569782 | 6 | `90d8a25097224b75b511984415339fd6` |
| 43.6 | 56 | 56 | 0.07170294494238157 | 6 | `f32c257c2c8a4922b2825534cccf8605` |
| 44.6 | 56 | 56 | 0.07170294494238157 | 0 | `33096e1d2d56426ba08f698f54a269d5` |
| 45.6 | 3 | 56 | 0.07170294494238157 | -53 | `e7bbe7a17ac64043a741fbd5d315d334` |
| 46.6 | 9 | 56 | 0.07170294494238157 | 6 | `86885fb4cd7d44df8545daaa09543a06` |
| 47.6 | 9 | 56 | 0.07170294494238157 | 0 | `4a632bdd20bc43f29da6375bb93416a2` |
| 48.6 | 9 | 56 | 0.07170294494238157 | 0 | `474068615cb647e0a4d1042de4060076` |
| 49.6 | 2 | 56 | 0.07170294494238157 | -7 | `90461a054f004d458b71709eb5fc9141` |
| 50.6 | 8 | 56 | 0.07170294494238157 | 6 | `fae5a3283abc417d8faa825e3351f2bc` |
| 51.8 | 15 | 56 | 0.07170294494238157 | 7 | `cf5442fff48a4e6aa4ef1485bfb9c7ba` |
| 52.8 | 21 | 56 | 0.07170294494238157 | 6 | `bdf928ece9944aeaab2916d9d6a91c5e` |
| 53.8 | 27 | 56 | 0.07170294494238157 | 6 | `dc647e8186f242b4b6a4b81dec2ee55b` |
| 54.8 | 33 | 56 | 0.07170294494238157 | 6 | `dcb377d6ba42485fa67c411018676fd3` |
| 55.8 | 39 | 56 | 0.07170294494238157 | 6 | `7f4b57c9066c4f9b9bfc6408110ef7a3` |
| 56.8 | 45 | 56 | 0.07170294494238157 | 6 | `aa24eeb07b434d218ca853c7fe1eec0c` |
| 57.8 | 47 | 56 | 0.07170294494238157 | 2 | `0026e9bce3544521826ea73f66450879` |
| 58.8 | 3 | 56 | 0.07170294494238157 | -44 | `b4687587b664440687485a4f3455ec2a` |
| 59.8 | 9 | 56 | 0.07170294494238157 | 6 | `ab255788893a467cbd532eb58b612afa` |
| 60.8 | 15 | 56 | 0.07170294494238157 | 6 | `a09d574b7e28418aa8f5eb4d836f4395` |
| 62.0 | 22 | 56 | 0.07170294494238157 | 7 | `40d4daae36084147a664b1e7d4dbddb8` |
| 63.0 | 26 | 56 | 0.07170294494238157 | 4 | `9cc85fb74ea84768912ba9e97634bbb7` |
| 64.0 | 26 | 56 | 0.07170294494238157 | 0 | `94ec935f05af43a092bdd6f873a8bb40` |
| 65.0 | 1 | 56 | 0.07170294494238157 | -25 | `72528d68ae494d4fa0ff0d2e0aa3afbf` |
| 66.0 | 7 | 56 | 0.07170294494238157 | 6 | `f0c64f273785477787a118371b0bcef2` |
| 67.0 | 9 | 56 | 0.07170294494238157 | 2 | `8a0a4303654840d78e5b4e7393682ae1` |
| 68.0 | 9 | 56 | 0.07170294494238157 | 0 | `960d88a6d202413bbe40f5d136397bc6` |
| 69.0 | 9 | 56 | 0.07170294494238157 | 0 | `d0eb7718953445539d6bd4743ac63492` |
| 70.0 | 5 | 56 | 0.07170294494238157 | -4 | `e569a6cd81e2442fabcf8d4a75833379` |
| 71.0 | 11 | 56 | 0.07170294494238157 | 6 | `b128319d107f494baf5a02655b490fde` |
| 72.2 | 19 | 56 | 0.07170294494238157 | 8 | `462195e527a04ac6b0ae8f8df67dff90` |
| 73.2 | 25 | 56 | 0.07170294494238157 | 6 | `b2b6041b46eb46f380f13d0fbd8e7a21` |
| 74.2 | 31 | 56 | 0.07170294494238157 | 6 | `d946d0a7979c4e43a2b00ff3999f4bc9` |
| 75.2 | 37 | 56 | 0.07170294494238157 | 6 | `a19994b169bd4a16982e9003867c1f7c` |
| 76.2 | 42 | 56 | 0.07170294494238157 | 5 | `fdbc79d536e7475bbf53a8673abca60d` |
| 77.2 | 42 | 56 | 0.07170294494238157 | 0 | `83c85806bd634d88b69026fb09bcd2b7` |
| 78.2 | 4 | 56 | 0.07170294494238157 | -38 | `a00c2932dc8349a484554bef414e75cc` |
| 79.2 | 10 | 56 | 0.07170294494238157 | 6 | `625135f8e6fd4f158078d70f573e4b08` |
| 80.2 | 17 | 56 | 0.07170294494238157 | 7 | `e9198351b8f64d3c9a33c482ed8b3092` |
| 81.4 | 23 | 56 | 0.07170294494238157 | 6 | `9ace72642dbd423a84f2a1bf18dddf86` |
| 82.4 | 29 | 56 | 0.07170294494238157 | 6 | `a414bdddf9414fa6a240013dacda82c4` |
| 83.4 | 31 | 56 | 0.07170294494238157 | 2 | `5ae55db5e0a34734abfefdbd4d3dad3f` |
| 84.4 | 31 | 56 | 0.07170294494238157 | 0 | `2ac0f202246a4fc08f832925d252e78b` |
| 85.4 | 3 | 56 | 0.07170294494238157 | -28 | `5f50896517174f9098f575176e587d9b` |
| 86.4 | 9 | 56 | 0.07170294494238157 | 6 | `06c2577568034c89add765811fccfb76` |
| 87.4 | 15 | 56 | 0.07170294494238157 | 6 | `202090e31f9e42c283eebb3290514309` |
| 88.4 | 21 | 56 | 0.07170294494238157 | 6 | `5842680e750f4a6382dc3a2615753c0d` |
| 89.4 | 27 | 56 | 0.07170294494238157 | 6 | `e48f47d8ef1c409bbf277786e6bd499f` |
| 90.6 | 34 | 56 | 0.07170294494238157 | 7 | `c9ca11e733c44f2b92c4b8f3c49b16cd` |
| 91.8 | 41 | 56 | 0.07170294494238157 | 7 | `125ea6c6f1e14e72a5a06b4ee9732fdd` |
| 92.8 | 46 | 56 | 0.07170294494238157 | 5 | `35ed56bc2c3740d1824d226d227adcc3` |
| 93.8 | 46 | 56 | 0.07170294494238157 | 0 | `8b8213b5a61142fa94352d46ff2d2d89` |
| 94.8 | 5 | 56 | 0.07170294494238157 | -41 | `e1b1eeaee08d46c685f8aa47267c840b` |
| 95.8 | 9 | 56 | 0.07170294494238157 | 4 | `52b36c74e1fb4aa79274e740f14b531d` |
| 96.8 | 9 | 56 | 0.07170294494238157 | 0 | `2f847e8830a4405c8db36d090b9030d0` |
| 98.0 | 9 | 56 | 0.07170294494238157 | 0 | `03d782227e334abcbffef8c90a4be076` |
| 99.0 | 4 | 56 | 0.07170294494238157 | -5 | `0e96c25510b84a989fd87a6c1b9808e1` |
| 100.0 | 10 | 56 | 0.07170294494238157 | 6 | `1891281cbf0f4578893ca0a1ed76f93a` |
| 101.2 | 17 | 56 | 0.07170294494238157 | 7 | `d68037e013fc463aaff6b6336bf06981` |
| 102.2 | 23 | 56 | 0.07170294494238157 | 6 | `8ac2a8d3bf524945a507d4e6b92cfe72` |
| 103.2 | 29 | 56 | 0.07170294494238157 | 6 | `af15ba07746d491a817a7f509b06b6c0` |
| 104.2 | 35 | 56 | 0.07170294494238157 | 6 | `3b404f724f4f4a2a8784649863fd18b5` |
| 105.2 | 41 | 56 | 0.07170294494238157 | 6 | `10d540e6e9cf4b1bb65e6672e220588c` |
| 106.2 | 47 | 56 | 0.07170294494238157 | 6 | `5617e8fecd154713a27a1b37dc8e043c` |
| 107.2 | 47 | 56 | 0.07170294494238157 | 0 | `7e7f5f88738c4a2ca8e712ceb026d69b` |
| 108.2 | 4 | 56 | 0.07170294494238157 | -43 | `47c05a2d38c24947ad8278b5d3a0f7c5` |
| 109.2 | 10 | 56 | 0.07170294494238157 | 6 | `5e0340395bdd44ffa38e8c0bfa76fbf0` |
| 110.4 | 17 | 56 | 0.07170294494238157 | 7 | `f6afb85c554e4a93bf4fd9ee2c5a4367` |
| 111.6 | 25 | 56 | 0.07170294494238157 | 8 | `40e87ebc45934facadc788ed3f06557b` |
| 112.8 | 32 | 56 | 0.07170294494238157 | 7 | `3512ed0a28f14f22a7f2acebd5d42bda` |
| 113.8 | 32 | 56 | 0.07170294494238157 | 0 | `59762c61a8a54d9385aa02b850eb295c` |
| 114.8 | 32 | 56 | 0.07170294494238157 | 0 | `162953127bf14b84b7f6defbea2da0b5` |
| 115.8 | 4 | 56 | 0.07170294494238157 | -28 | `c781fd368e0a41fabc76f518b73436b5` |
| 116.8 | 10 | 56 | 0.07170294494238157 | 6 | `6928533f012443e6829f40387b1ba11c` |
| 117.8 | 16 | 56 | 0.07170294494238157 | 6 | `e64e296f6441437ead8af7a51251de05` |
| 118.8 | 22 | 56 | 0.07170294494238157 | 6 | `f7a86f6c83ed4fe9a7605b910beead32` |
| 119.8 | 28 | 56 | 0.07170294494238157 | 6 | `f7055b5719de4c0daca8b2915ac00c53` |
| 120.8 | 34 | 56 | 0.07170294494238157 | 6 | `4dfa33d9be72414fbcf6b9c333970e9f` |
| 122.0 | 41 | 56 | 0.07170294494238157 | 7 | `e2bfee4a24bb4de093871802c248dac7` |
| 123.0 | 47 | 56 | 0.07170294494238157 | 6 | `b74beb5931c64c9dbb562c58223def8f` |
| 124.0 | 47 | 56 | 0.07170294494238157 | 0 | `7a03c53cfd8b4fd5baa54cbb6e5d8b09` |
| 125.0 | 5 | 56 | 0.07170294494238157 | -42 | `b3ed8e81926a4f7fb2df837dafe88de9` |
| 126.0 | 9 | 56 | 0.07170294494238157 | 4 | `11b8abaea43248c3b541ef30e6c79d18` |
| 127.0 | 9 | 56 | 0.07170294494238157 | 0 | `11e559c270944cbba266ed2a050905ba` |
| 128.0 | 9 | 56 | 0.07170294494238157 | 0 | `5b938ff27530418aa654cb599bda896e` |
| 129.0 | 4 | 56 | 0.07170294494238157 | -5 | `71cabd4538ab4a0aad01ce2ae5578814` |
| 130.2 | 11 | 56 | 0.07170294494238157 | 7 | `c42b4213c5e747b7bc89aefdf651c86f` |
| 131.6 | 20 | 56 | 0.07170294494238157 | 9 | `d5477fff823045afb616b3e4d6ef1df2` |
| 133.0 | 28 | 56 | 0.07170294494238157 | 8 | `c09ee6dee1c145458ecd281a02897c20` |
| 134.0 | 28 | 56 | 0.07170294494238157 | 0 | `f1af550121de42e3bedbace6d53b4c7f` |
| 135.0 | 28 | 56 | 0.07170294494238157 | 0 | `6e1b89e4521343089e880efa4b6ceec2` |
| 136.0 | 4 | 56 | 0.07170294494238157 | -24 | `df077e63f2d64ef5a86aff255beb3730` |
| 137.0 | 9 | 56 | 0.07170294494238157 | 5 | `febe9f075168459bb501d7a3f23b2e09` |
| 138.0 | 9 | 56 | 0.07170294494238157 | 0 | `6142763f6148443899ab77a8dfea2a35` |
| 139.0 | 9 | 56 | 0.07170294494238157 | 0 | `544719e2ea3d404bae0a62b9c2a03bd6` |
| 140.0 | 3 | 56 | 0.07170294494238157 | -6 | `5a2b92b3f2464b2a9f30a30d2b4928ea` |
| 141.2 | 10 | 56 | 0.07170294494238157 | 7 | `0f236d91869841459064325e47f69ac6` |
| 142.4 | 17 | 56 | 0.07170294494238157 | 7 | `b0ba520be05a4a0eaa01c7f7a7ec0fd1` |
| 143.4 | 23 | 56 | 0.07170294494238157 | 6 | `9b66ca4579454e01841bcf88a4d11338` |
| 144.4 | 28 | 56 | 0.07170294494238157 | 5 | `2a50bf63ce144f6d8b31ac3d33c2b2b3` |
| 145.4 | 28 | 56 | 0.07170294494238157 | 0 | `e401d3a0b2724391838d767f7ddb44f9` |
| 146.4 | 2 | 56 | 0.07170294494238157 | -26 | `e181fe39f5e94145af6785fc4a688ef3` |
| 147.4 | 8 | 56 | 0.07170294494238157 | 6 | `51aac94e5080427fb70d91247287acab` |
| 148.8 | 16 | 56 | 0.07170294494238157 | 8 | `b309ce46fc9048f2a1c236d644735a23` |
| 150.0 | 23 | 56 | 0.07170294494238157 | 7 | `1004fa17d86548e987f10080a0265bdc` |
| 151.0 | 29 | 56 | 0.07170294494238157 | 6 | `9fb4964bfea54f78b33b1c77465a0b23` |
| 152.0 | 37 | 56 | 0.07170294494238157 | 8 | `0765a0af7d25477aa3def40ef8657252` |
| 153.2 | 42 | 56 | 0.07170294494238157 | 5 | `49b63b4d415d48d59f37da99ea20194a` |
| 154.2 | 42 | 56 | 0.07170294494238157 | 0 | `085ec85188774e67a2ab57c316337441` |
| 155.2 | 3 | 56 | 0.07170294494238157 | -39 | `81aa1095c7b9479691fea0c552ea33ed` |
| 156.2 | 9 | 56 | 0.07170294494238157 | 6 | `1c7db4b3e6c74eed99f64d808cad1007` |
| 157.2 | 15 | 56 | 0.07170294494238157 | 6 | `66a6d00504414356acc06775d1c53697` |
| 158.2 | 15 | 56 | 0.07170294494238157 | 0 | `5971709406b741e0a3661a3b3abbc3ad` |
| 159.4 | 2 | 56 | 0.07170294494238157 | -13 | `b1b76af3a51f4f6d86708283fb029fa9` |
| 160.6 | 9 | 56 | 0.07170294494238157 | 7 | `1c670f6a349f48dd80a4bea78466c2cd` |
| 161.6 | 15 | 56 | 0.07170294494238157 | 6 | `6f826622dc0a4fda85370696874d0d06` |
| 162.6 | 21 | 56 | 0.07170294494238157 | 6 | `c1835b9136d14dfd8cc4ff4da6402609` |
| 163.6 | 24 | 56 | 0.07170294494238157 | 3 | `7b6caceb43e041a08bc429ec7411e39d` |
| 164.6 | 24 | 56 | 0.07170294494238157 | 0 | `2bd04eeddea0460e9d5c8b007f1179eb` |
| 165.6 | 5 | 56 | 0.07170294494238157 | -19 | `baf3b0e25764406cb375b13c08785d48` |
| 166.6 | 9 | 56 | 0.07170294494238157 | 4 | `93806c2ab2d2499f994184f4366d3519` |
| 167.6 | 9 | 56 | 0.07170294494238157 | 0 | `35de6989855049e9a22c3a0df1c6b784` |
| 168.6 | 9 | 56 | 0.07170294494238157 | 0 | `9964740e7c154fe1809e8b9b5167dc8b` |
| 169.6 | 4 | 56 | 0.07170294494238157 | -5 | `c13b967777ee45109ee3811df16ed5df` |
| 170.6 | 10 | 56 | 0.07170294494238157 | 6 | `db9b56bd33c140d5b1de64d17119e363` |
| 171.8 | 17 | 56 | 0.07170294494238157 | 7 | `99205172bf1b4c77870a3cffb3b01065` |
| 172.8 | 23 | 56 | 0.07170294494238157 | 6 | `ad6a2876065d424dba75ec6134d04403` |
| 173.8 | 29 | 56 | 0.07170294494238157 | 6 | `65dfcc6ccb8b4b00b7a9f94573a731ed` |
| 174.8 | 32 | 56 | 0.07170294494238157 | 3 | `ce4ee578c7634382ab3b7b5acdcb793f` |
| 175.8 | 32 | 56 | 0.07170294494238157 | 0 | `abd97c17e9f641188d66a4a4bc6fe803` |
| 176.8 | 3 | 56 | 0.07170294494238157 | -29 | `5542c979326e4166b2b28d6c6f6a185b` |
| 177.8 | 9 | 56 | 0.07170294494238157 | 6 | `66e7a4f8c718470b9dcf5dbbd41d4a86` |
| 178.8 | 15 | 56 | 0.07170294494238157 | 6 | `4b655231d7184ab3b2ecc35d326de584` |
| 179.8 | 21 | 56 | 0.07170294494238157 | 6 | `3d5834faca3e4be09c9880dac1ca5ed2` |
| 180.8 | 28 | 56 | 0.07170294494238157 | 7 | `dffb685a3aa14f72b19353aba2f11f41` |
| 182.0 | 34 | 56 | 0.07170294494238157 | 6 | `0e0d5ec531f6421eb44180fde9e22772` |
| 183.0 | 40 | 56 | 0.07170294494238157 | 6 | `ece969ade4c84b228e84895a20491fe7` |
| 184.0 | 40 | 56 | 0.07170294494238157 | 0 | `06ae85fa0e1d453c967dbc96876958d4` |
| 185.0 | 40 | 56 | 0.07170294494238157 | 0 | `27b5932efaac48d589aab0088ce692dd` |
| 186.0 | 40 | 56 | 0.07170294494238157 | 0 | `64757e21d8334fa5b3057093d059b944` |
| 187.0 | 5 | 56 | 0.07170294494238157 | -35 | `c1ed6bf73a8e42c3a43d6040c4fb2b85` |
| 188.0 | 8 | 56 | 0.07170294494238157 | 3 | `ba1676fadfd4406881c0639f46dcc796` |
| 189.0 | 8 | 56 | 0.07170294494238157 | 0 | `42a39aa8c94e4668a1164cfda28bf76b` |
| 190.0 | 8 | 56 | 0.07170294494238157 | 0 | `f737b93065c548f1bc6600c56eca78ca` |
| 191.0 | 4 | 56 | 0.07170294494238157 | -4 | `2366e6e51a0242d7b6cf67f111823e25` |
| 192.2 | 11 | 56 | 0.07170294494238157 | 7 | `c45e3cf056e9417c80fb7456b6f80a9c` |
| 193.2 | 16 | 56 | 0.07170294494238157 | 5 | `4450ec617a514362b5007b469079e5db` |
| 194.2 | 16 | 56 | 0.07170294494238157 | 0 | `3c6f7287177e420f800d4891028d2f1f` |
| 195.2 | 4 | 56 | 0.07170294494238157 | -12 | `668456fa31c2427bab332771b85edf80` |
| 196.2 | 10 | 56 | 0.07170294494238157 | 6 | `5b82b2ec137c490195ed5c2536d9157f` |
| 197.2 | 16 | 56 | 0.07170294494238157 | 6 | `45dcb4496bdc4be9b187265fe95c919d` |
| 198.4 | 3 | 56 | 0.07170294494238157 | -13 | `a6968ce13bea41cdadc52ff928844133` |
| 199.4 | 9 | 56 | 0.07170294494238157 | 6 | `2779270f0a4d4532a5ad27df870ceb7f` |
| 200.4 | 15 | 56 | 0.07170294494238157 | 6 | `0c2e72d6f35e4caab00ac760bf50eff2` |
| 201.4 | 21 | 56 | 0.07170294494238157 | 6 | `7b31ec2a6359422691fe63746bff8e1a` |
| 202.4 | 27 | 56 | 0.07170294494238157 | 6 | `9c88927d779c40faa0ed368070a8b864` |
| 203.4 | 31 | 56 | 0.07170294494238157 | 4 | `0132b5750a534fc19ee73bb7d3fb730f` |
| 204.4 | 31 | 56 | 0.07170294494238157 | 0 | `b5493c93644146ab84df9de0189d1687` |
| 205.4 | 4 | 56 | 0.07170294494238157 | -27 | `b8ab341c259447e5bb76418838351b09` |
| 206.4 | 8 | 56 | 0.07170294494238157 | 4 | `0a188f01866c417faafe1f5db170bc79` |
| 207.4 | 8 | 56 | 0.07170294494238157 | 0 | `aff5479eca3f4494ac6c7749837f665b` |
| 208.8 | 8 | 56 | 0.07170294494238157 | 0 | `fb40114abb1e480a937963e207cc6c1a` |
| 210.0 | 8 | 56 | 0.07170294494238157 | 0 | `c7202fae7c3448a0987b4fbbfb4a9550` |
| 211.0 | 2 | 56 | 0.07170294494238157 | -6 | `a41bf814a2054cb69ef445dff9976843` |
| 212.0 | 8 | 56 | 0.07170294494238157 | 6 | `10c923bd0b374cfab2c1faae9a27c18d` |
| 213.0 | 14 | 56 | 0.07170294494238157 | 6 | `c63118b726704ffda76ec05e32c16699` |
| 214.0 | 20 | 56 | 0.07170294494238157 | 6 | `5abdad83228b42159ae4714fe4c6c737` |
| 215.0 | 21 | 56 | 0.07170294494238157 | 1 | `6c12cd18de244cd9b46b0ecc06099a10` |
| 216.0 | 21 | 56 | 0.07170294494238157 | 0 | `ca6fccbdbe0c47f58661a4057daa0d8d` |
| 217.0 | 3 | 56 | 0.07170294494238157 | -18 | `e6524f47bfcc4d139f0502a2cacf4715` |
| 218.2 | 11 | 56 | 0.07170294494238157 | 8 | `5f7cc7e8dd754d62885881a08e94eeed` |
| 219.8 | 20 | 56 | 0.07170294494238157 | 9 | `b5202f30ff5745b3b674b9387d5f5143` |
| 220.8 | 26 | 56 | 0.07170294494238157 | 6 | `6b77a113487147f3b1a018305495f8fb` |
| 221.8 | 32 | 56 | 0.07170294494238157 | 6 | `42b306c9b41e4e97b0cbbe6c7ee0b48b` |
| 222.8 | 38 | 56 | 0.07170294494238157 | 6 | `08a309c50be6411590eb752e913a9796` |
| 223.8 | 44 | 56 | 0.07170294494238157 | 6 | `7519272b927a42c79c22dc8b27ceece7` |
| 224.8 | 45 | 56 | 0.07170294494238157 | 1 | `15213f5c937f4aa99519246dcf623859` |
| 225.8 | 5 | 56 | 0.07170294494238157 | -40 | `223a09da2d05405ab0ab790ae76851f6` |
| 226.8 | 11 | 56 | 0.07170294494238157 | 6 | `d5817d3c44c04a2593c9056de6595fc9` |
| 228.0 | 19 | 56 | 0.07170294494238157 | 8 | `055c916125204b72aacb69ecb288a7ac` |
| 229.0 | 25 | 56 | 0.07170294494238157 | 6 | `0f17ef02760a48ca8c89ebe8b24a33f8` |
| 230.2 | 32 | 56 | 0.07170294494238157 | 7 | `d3de6d71bc3d4417880564822f71f7b2` |
| 231.4 | 33 | 56 | 0.07170294494238157 | 1 | `555dab8be9ee4e418abf1bab7d6d4bb8` |
| 232.4 | 5 | 56 | 0.07170294494238157 | -28 | `fd2e5ca19a0b4180a570af92ed35ebf7` |
| 233.4 | 11 | 56 | 0.07170294494238157 | 6 | `11c48e9cd9564c9c826bcf967e72ebaa` |
| 234.4 | 17 | 56 | 0.07170294494238157 | 6 | `e5ae3b82eb304abfb99bd59dbebbc1b4` |
| 235.4 | 23 | 56 | 0.07170294494238157 | 6 | `b89faacca2664654bcf3129deb2b1185` |
| 236.4 | 29 | 56 | 0.07170294494238157 | 6 | `5fd12aa2fa1a41e1ba3322e0f29be6a6` |
| 237.4 | 35 | 56 | 0.07170294494238157 | 6 | `249c62fa8d184245b65a575fbbd3d421` |
| 238.6 | 43 | 56 | 0.07170294494238157 | 8 | `cd70c3036c61431592bc34cae72ea61f` |
| 239.8 | 47 | 56 | 0.07170294494238157 | 4 | `894594b9ef2842edb9723707c2fd0c00` |
| 241.0 | 2 | 56 | 0.07170294494238157 | -45 | `f88056fadb074ee6a8459137b77e61e1` |
| 242.2 | 9 | 56 | 0.07170294494238157 | 7 | `bf8f627e8d7149179b16683a3ec208c8` |
| 243.2 | 14 | 56 | 0.07170294494238157 | 5 | `dcd5e992e21742b1a4db76e6f8c3e35f` |
| 244.2 | 14 | 56 | 0.07170294494238157 | 0 | `d84f8119594f4341ae53c071bd3f432b` |
| 245.2 | 14 | 56 | 0.07170294494238157 | 0 | `c405b4e3698942b584991be523f1f09e` |
| 246.2 | 3 | 56 | 0.07170294494238157 | -11 | `b3feff5f219b466c83776832db32c4ae` |
| 247.2 | 9 | 56 | 0.07170294494238157 | 6 | `6833e03de17f4946945c1ce04b4d8ad4` |
| 248.2 | 9 | 56 | 0.07170294494238157 | 0 | `a0650304f3bf463b9bb7c7e642c44a63` |
| 249.2 | 9 | 56 | 0.07170294494238157 | 0 | `8f63ad33bd9c4adfa883493b63fa094e` |
| 250.2 | 2 | 56 | 0.07170294494238157 | -7 | `15f8abbb055744abb8969726e47fbf59` |
| 251.2 | 8 | 56 | 0.07170294494238157 | 6 | `dd743693127e48dbae94afc5523e77de` |
| 252.2 | 14 | 56 | 0.07170294494238157 | 6 | `c835fec91f7c4d56ab682ac8734ff85e` |
| 253.2 | 20 | 56 | 0.07170294494238157 | 6 | `bd1721b7f1c244e3aaffe02edc700512` |
| 254.2 | 26 | 56 | 0.07170294494238157 | 6 | `baadf6f0993049c6bebbd22767b1a90a` |
| 255.2 | 26 | 56 | 0.07170294494238157 | 0 | `38d38ad68cb2404b81160aa8e41d6ced` |
| 256.2 | 26 | 56 | 0.07170294494238157 | 0 | `6f1f722fdfad4254b3ea2207670a33f3` |
| 257.2 | 4 | 56 | 0.07170294494238157 | -22 | `ff30eea461434859939b148510809a04` |
| 258.4 | 11 | 56 | 0.07170294494238157 | 7 | `1a166739211247199ad3ee83e074b718` |
| 259.4 | 17 | 56 | 0.07170294494238157 | 6 | `388933c417204cf78cf9399ab6e04156` |
| 260.6 | 25 | 56 | 0.07170294494238157 | 8 | `b82036f4d09e4289ab78b3c47c924b37` |
| 262.0 | 33 | 56 | 0.07170294494238157 | 8 | `bcd5f5ab0f824a6a9b6acf8e531eabee` |
| 263.0 | 39 | 56 | 0.07170294494238157 | 6 | `6ab6ff28921542fda24b3a8c477ebed9` |
| 264.0 | 39 | 56 | 0.07170294494238157 | 0 | `ec5b9e1537084bf8b021ef9070d577a0` |
| 265.0 | 39 | 56 | 0.07170294494238157 | 0 | `62e26037ceb3408aadd7c45e9d161397` |
| 266.0 | 3 | 56 | 0.07170294494238157 | -36 | `e6e2305753ce4550a7e6ff626b0ff570` |
| 267.0 | 9 | 56 | 0.07170294494238157 | 6 | `45bb07fc7c2045bcbf5b5cf1b2ce92f5` |
| 268.2 | 9 | 56 | 0.07170294494238157 | 0 | `c51213fa87014c78a583224a3f1653da` |
| 270.0 | 9 | 56 | 0.07170294494238157 | 0 | `4279b6654497472a862edb6c763eb96f` |
| 271.0 | 7 | 56 | 0.07170294494238157 | -2 | `79a21908942a44b99aa543784beb6b31` |
| 272.4 | 14 | 56 | 0.07170294494238157 | 7 | `1557f4f6fa3447c2a25af1b87e4070ba` |
| 273.4 | 18 | 56 | 0.07170294494238157 | 4 | `7893f57db5b9493987c18e0d13e57af9` |
| 274.4 | 2 | 56 | 0.07170294494238157 | -16 | `00fddeb25509420ca73a2ea93055d776` |
| 275.4 | 8 | 56 | 0.07170294494238157 | 6 | `65c741e23b914c6f882e49f0df262b2e` |
| 276.4 | 14 | 56 | 0.07170294494238157 | 6 | `503cc18fdd4b434eb62666135e53f183` |
| 277.4 | 17 | 56 | 0.07170294494238157 | 3 | `23f5f733887a4620b05ac259c9759ad0` |
| 278.4 | 1 | 56 | 0.07170294494238157 | -16 | `2acd900d803149649aa9ec4353a3c4cd` |
| 279.4 | 7 | 56 | 0.07170294494238157 | 6 | `25f37d23766c40609ad14f492e501b02` |
| 280.6 | 14 | 56 | 0.07170294494238157 | 7 | `ecb4fe447069441f93ba10e28d3eb861` |
| 281.6 | 20 | 56 | 0.07170294494238157 | 6 | `b4cf3707fa934be6891e83bd7ebea682` |
| 283.0 | 28 | 56 | 0.07170294494238157 | 8 | `12cf10ae464c47898a1453a25fabc977` |
| 284.0 | 34 | 56 | 0.07170294494238157 | 6 | `32e760702c5e407fb09b059943716f1c` |
| 285.0 | 36 | 56 | 0.07170294494238157 | 2 | `7e00dce7aa774e1082ec67e158dcf7c1` |
| 286.0 | 36 | 56 | 0.07170294494238157 | 0 | `c30187030f92494d853e7401c80497a3` |
| 287.0 | 1 | 56 | 0.07170294494238157 | -35 | `c0519ae3c86747f6a1c41db810cfb7f5` |
| 288.0 | 8 | 56 | 0.07170294494238157 | 7 | `5acc27cd360a4caca7600a22e9c30ad7` |
| 289.2 | 14 | 56 | 0.07170294494238157 | 6 | `7f2b55eefd7d434c9a3bc2eed670c8f9` |
| 290.2 | 20 | 56 | 0.07170294494238157 | 6 | `b06ed5d1b8ac4414a0a4838a8dec10e2` |
| 291.2 | 26 | 56 | 0.07170294494238157 | 6 | `a7565f75a4884ebf8c00e30d30fa3d23` |
| 292.2 | 32 | 56 | 0.07170294494238157 | 6 | `fddb19616ed04d6fbeae4385cdd14e87` |
| 293.2 | 38 | 56 | 0.07170294494238157 | 6 | `021dabc50fed47f196159dd4a7e6b29c` |
| 294.2 | 44 | 56 | 0.07170294494238157 | 6 | `48bed6ece1f54a91ba8ef0cd627f4f2b` |
| 295.2 | 45 | 56 | 0.07170294494238157 | 1 | `d5e0118e4faa4ca39093d19df4e8ca2b` |
| 296.2 | 2 | 56 | 0.07170294494238157 | -43 | `3571cb85e4dc4c96bebf729c5a854e07` |
| 297.2 | 8 | 56 | 0.07170294494238157 | 6 | `1cad25544d8d4b0299276fbc53ec4307` |
| 298.4 | 15 | 56 | 0.07170294494238157 | 7 | `75866fcc2b0b45d9a408bfd2621b3fc2` |
| 299.4 | 21 | 56 | 0.07170294494238157 | 6 | `675a359f65fe40268f0cba92cf0c3ae2` |
| 300.0 | 23 | 56 | 0.07170294494238157 | 2 | `e6937963ea414f028d8858f53b895acc` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=887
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
| asteroid_capitalist | 0 | 0 | 0 | 0 | 0 | 0 / 488 | 0 | 0 |
| blarglike | 0 | 0 | 0 | 0 | 0 | 0 / 235 | 0 | 0 |
| cavebots | 0 | 0 | 0 | 0 | 0 | 0 / 394 | 0 | 0 |
| off_line | 0 | 0 | 0 | 0 | 0 | 0 / 615 | 0 | 0 |

### asteroid_capitalist evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=488.

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=235.

### cavebots evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=394.

### off_line evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=615.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### asteroid_capitalist — lumine2-cpu_four_games_300_seed67_promptfix_02_r01_01_asteroid_capitalist_asteroid_capitalist

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:asteroid_capitalist:4; state="uncertain"; refs: c72cd39bdc754d439b3175ecf287f5e6
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 0.8s; refs: e45d8cb82581416fbd1f6b865e8ac768, 70908217d74042f48745d2fe32c159e5
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f47f9178447f455899edeb1d27c98662
- **2.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0182bdb0b1c541529b66b1d8b263614f
- **2.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 527}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cf8bf5cde044021a9d8a34a586e8160
- **3.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 531}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce9635da1a66407a856e4697e1d8346b
- **3.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 60b5914b00c449f79a6f7ea88d171e0a
- **4.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 936ad9a2d37e44438d2b5343dfcae677
- **4.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4ff92f1fd9b743958940aaa26dbb91e0
- **4.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 796, "y": 544}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6642aad6510649ea885051414d99e771
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: abbf4b46abfb4bffba78b4c8f4fb9825
- **5.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:112; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 772, "y": 586}, {"buttons": [], "duration_ms":; visual=unclear; refs: 768a757fee2245f1aed814419977006c
- **6.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9c7b4571b083407f90b6dc788b693888
- **6.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:128; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0877bbac1c224cbb94d3cb8f237731e7
- **6.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9b0afaa75f694c31b8f45b379418afa1
- **7.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa5aacdd219340a78facab5494e1036b
- **7.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:152; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 787, "y": 533}, {"buttons": ["left"], "d; visual=unclear; refs: 810437cb5b444fb1adb27a5a130c4ed1
- **8.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [787, 533], "release_at_end": false, "star; refs: f401d2c9f3654cad9604802a29010755
- **8.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a84c4adac8f4e99924884ed3c586c28
- **8.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 793, "y": 537}, {"buttons": [], "duration_ms":; visual=unclear; refs: bc2cd71c681740dd97dda694bc6fc40a
- **8.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 426762f4a4d44809a0b74deddebe3ed2
- **9.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 774, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2491a162955d460fa7898a5546acf3c0
- **9.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 78b79529f6a646d6b71ca33c8a76574c
- **10.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:216; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 858, "y": 506}, {"buttons": ["left"], "d; visual=unclear; refs: bc250b6b14c94bcf9e424bf7310c1153
- **11.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [858, 506], "release_at_end": false, "star; refs: 62a8ed06138948d48b245111dce7e604
- **11.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 858, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 13.6s; refs: b9aae4b5cba145fb95520c043bdcd967, 0e67a50945aa4cb98d68805dbe5f257a, 674441764be74ac9a472ae728b653ec5, +4 trace refs
- **14.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 843, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0ff1678e5b8c4e9a978b45dfe2cbe76e
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: f13450c1e29743448c363fc31a69a6ce
- **14.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 780, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01a84bff1f264e1ea4167f80905e4d53
- **15.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: d230d4cbd10d4a9185ee962b187956cf
- **15.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 362441f20a15423cbed3a19b71980a90
- **16.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38bc7119d3d742888d9596fb1ea12bb3
- **16.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf6a6378a8ba4f3fbf74713ce755307f
- **16.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [809, 508], "release_at_end": false, "star; refs: 0a5a091ea1b24ec998afcaacefb102a4
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5a5046d07ae54799a837571e78d67e28
- **17.20s | G2** Lifecycle uncertain->active; obs=gga-1:asteroid_capitalist:344; state="active"; refs: 09aabfc2115646039433d769c05e2e25
- **17.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:344; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 1f27b80e79004fc8be8661359999e6fd
- **17.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 88566ba58363469a8a4271db07c78b95
- **17.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b824f3c4115c45aea80b29878b0e2d35
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:348; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc39f8bc9103467ea334f0f8458a5b62
- **17.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51b2133597b641498d8ea12f50d09677
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:352; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8af3110c1a2f4c6ea65af348e15cef79
- **17.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 356}; refs: 368bf723ebe2460d8b63540eebe8814f
- **17.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22d2ddb022624769a135adf97b16ea58
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:356; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 60a4fa29b27a4cc0beec720082db4d07
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 955ae3a096aa4cd58d085e658e291fee
- **18.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 37a26e93b0264e7b83321e40d5039335
- **18.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3aa372654c749c59f7bb3209c7c26a5
- **18.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:364; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8a34513632b4ba0af542dd71d8a2f1c
- **18.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35039879d842480abb345d70d17d675e
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:368; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 631758df99cf4977bc505b352de3f1e1
- **18.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c4ddb22bb47d4937928a179177212b64
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:372; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8b495bdebc6450fa964a074d06e8f24
- **18.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc2bce253154458d8f5fed42fb22a86c
- **18.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:376; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 19.0s; refs: ec68de1ae0f74347881cecf1570cbee6, d069463c3ad44f9d9a8ec1f732547948
- **19.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d93122ba184e431ebfd8059d41f44206
- **19.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c91153c5637a4f44bcf58d671e4659f7
- **19.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9b6d40012b3c4327a0328649b36c8980
- **19.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 388}; refs: 1a3f91a6e5ee4ed68e0602a4027a9132
- **19.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2706c1a7598344abb9187ff25b5f97ec
- **19.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da601198f1814cd5999baf57c301d8da
- **19.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d09ec1cf763b4effb21bf525116b98e3
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f5ef3026c765407a856ab2cdf9d2f563
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebf9e2f2108d4cedaf9d0b6fe78eb24f
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:396; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 695b848f4935441b979b85a859d0bd1c
- **20.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 47b8c57004ac46fca0917f363442677e
- **20.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:400; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: eef958597c8b45188efcdeded281726f
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4f45be69e644e8c8b0ab45a6889aa41
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:404; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f3729437c6048d9b40a2b9b802f8b77
- **20.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c0492ef2c5041cab73e150e19606af5
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:408; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 20.6s; refs: 925150215afd40cc9adca291dc0357a0, 4e5a67dfc2754cb0817adb97866519ff
- **20.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 008a40b6ed714744839259c85a806215
- **20.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d55b394692ae40cd9aebce085a3541fe
- **20.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 6f7f879c23524ada8a5cd4cc02ebf3e5
- **21.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 420}; refs: b1ca72e359c045a8902ffcda0f7eb7f3
- **21.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 965112da9642484ab2e345249bf548c0
- **21.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:420; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 256c8e1b9ec54ece9b07e1874bb96d22
- **21.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71559c196dfa45ddbee96c2befde90e7
- **21.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 021713c4c8b74e389744b7822891fbc7
- **21.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bee513a522845a49d175cbe13213026
- **21.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:428; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 457706abeaf9451bb96d6a9ead874d5d
- **21.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0148befdf1a541b98f3f1cba404a1d1b
- **21.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:432; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 082e49064e184a0c929421ea7c0d985a
- **21.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9f6d13ce21d4199b68f5014a0a390bd
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:436; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43e9a92dcc404297bbc54731e7f1cac6
- **22.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f57fc6e4b0554b6fb0ba3ea7d0417241
- **22.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:440; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 854a26a6420a428d91d07efee3d09a78
- **22.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 7782c391d1a84ae2aed9f9cf7485513f
- **22.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 60c513a3d57a44c58d41f715205f7b26
- **22.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 809, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c9f4091154748be9c04d091b3569f06
- **22.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 091c733551954fe29e4174c66c5c43f6
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: caf8950383034378b47005969e544c95
- **23.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4aef00dab4934e7cb8d59868c6833bb2
- **23.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [810, 502], "release_at_end": false, "star; refs: d89f12b508834191a22c21b64a00f59c
- **24.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4bf7d8c14c6e47eb8e4a49136ed2485c
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 810, "y": 502}, {"buttons": [], "durati; visual=unclear; refs: 6b7da0bf79b1456692b2f04ba31ffb26
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ba5d6dee95c4e85a7f79c10c75bf6ac
- **24.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ae37b1b043e4fb0ab7796f3eb642fa7
- **25.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:504; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 810, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b211863cff444808d60c2e8ee17f3f8
- **25.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:512; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4c9838b615c4fcf88180bd1a615833d
- **26.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:520; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37ee84f456ee463d88593db74f648317
- **26.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:528; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7268c117aae948fd8c80896d9174ce53
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 2565270fbae24239b522c5718577f2e5
- **27.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 548}; refs: c720d0ca1fff4e548cfa3af8f832589f
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 43f55cfd30dd477e93616fc2a1f44802
- **27.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9d4a8ec84a1941858559eb1fafeb3d64
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:552; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 57cb5fac73f043dba4b7c28067b36b58
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1d4f33815f264e4cb8ec4d15a2229744
- **27.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:556; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f94e6cec9e34e5d98beeb6215a433d9
- **28.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e59ae94b43b54161b038196c7e3fc58c
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:560; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: d79613c72a9446b8a845aa2be972a6b2
- **28.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b723f48b68b44f8bb5cd261416c4124a
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:564; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff8838874ebe40179ff2c45af76a7ab4
- **28.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06a7cc77b35045d486481c95a2e2d3af
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:568; action={"params": {"hold_ms": 50, "key": "a"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 28.6s; refs: 690d61d444864166b31be25b8dbb4299, 2c1515a8dbd740588ceb465b3247ca7a
- **28.60s | G4** Physical input dispatched: a; action={"action": "press_key", "duration": 0.05, "key": "a"}; refs: a6a6825fe8f647edb1c9be18a27453f6
- **28.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3e7a5e2044f34ef19579406a2432b8fa
- **28.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:576; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 13c03d85754a452087e4c716b4c71fe8
- **29.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 580}; refs: d010eb5e47df4ce2ad1d766572d314a4
- **29.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b92b44891ff4070990306c57c4396c9
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:580; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4352ebdb2a17406fa722a3ba6523492c
- **29.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5db837899935458780a692c7957c76df
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:584; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5c8bb9573a4a47bcbce27c9af865f339
- **29.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6aef6c45dc5b4281883aa1e8f3c0c612
- **29.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d48cb659b5674e988b89fd3de88ebe99
- **29.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 04e7c103c5be4df19dd1970c229cbf6e
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 9308ba41420747dbbb3d60bd915d9ad5
- **29.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56a8f8beb95441e5b76873f97890a14d
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5142863bb6e41a8ac199ae56aeea291
- **30.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f81e54bd2e754a378a3b93781a41f107
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:600; action={"params": {"hold_ms": 50, "key": "d"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 30.2s; refs: d43bf994ef9e4022814e8c41279e3499, 71a6da685cc3404aa606a192f4049297
- **30.20s | G4** Physical input dispatched: d; action={"action": "press_key", "duration": 0.05, "key": "d"}; refs: eb4fa7461c48402182d407860e167010
- **30.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7686462e4f684d26bbbea552f2215bc8
- **30.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 909917361fa94cffb83795781e125b8c
- **30.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 612}; refs: f2a48f17d5da4f64b14fe75a613abdbc
- **30.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3aa94f9c82e4a1b8a9102bcf68fc6a9
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:612; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a55e6af9e1f440be8e186bcfd4cbf75a
- **30.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6d44af057ddf40e9a62dab0be1af50d1
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 694e58ea441e46aaab6c27ff7176b92d
- **31.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a1ef7120b8b142c087c986904e12257f
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:620; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c703480c14346878f9cbf2b1ae04202
- **31.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7436ef4d6cec4a65b9bd4098beaa2724
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 13e8c869ab9045b09b6e82cf8e40efcc
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bb11cdadbfe0426fb4e06e3baa5002af
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:628; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 88442d366f6840c49a94ac44ca45e394
- **31.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c5dfab2f11d473fa1741b92f86deadb
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:632; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 31.8s; refs: 100a201ec61f43978b22c0518bc62b9d, 6ed53cc7a91b4fc1925c6e3879a638a2
- **31.80s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 6018006d1f6d4fd9bf95f40ca6cc04cf
- **31.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 81aa65df2c6849dc9d54875fe808348e
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e199dfd0bc134f4795dcad6a44e68973
- **32.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["s"], "start_frame": 644}; refs: 9cf62297c2374d8ebc42b23dabda2740
- **32.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d0ce18b7613b40b6ba3c977ea339035a
- **32.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:644; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 32.6s; refs: 826305cb658649cabc4dfe60235130a7, c48ad0dcd3374561a65b5f114c0345c9
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: df9bfe627dd1442282a50c24d343fd18
- **33.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: 85476d05be0e437787603cb4b2ff3d8a
- **33.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: d767e3cb2da24cbdbe942a0c9fc4ac52
- **34.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 526}, {"buttons": [], "duration_ms":; visual=unclear; refs: ddf1cb066d5b4a79b1a694fb033b551c
- **34.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 766, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: af33540e20324c09ae3587cf738055da
- **35.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: c8d661d0b5e04db19dcef3186ac62ed9
- **35.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 528}, {"buttons": ["left"], "duratio; visual=unclear; refs: ebf96a49a2724189bebe31a3599a2321
- **35.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [763, 528], "release_at_end": false, "star; refs: a9959b54b451479a82d69cfd72f6a11d
- **35.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 763, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 36.8s; refs: e6c1c8d296bc4650aac70268b39ae032, 5546bcdd36fe4974bcf964cba58f2156, b3cae5cc8ce84dbd8b88ebbe3097c0b3
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:744; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; refs: 395099f779ab41368de1e3c59fc7dd81
- **37.40s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 3a1c3dcea35f44dab3b055195e81bfb8
- **37.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1f9cbfb059a4fa0a9108847b6ca10a6
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6aa67f0ea021409fb7cecd4a9ceda71c
- **37.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91567f170f204bc288dad7b0ac54a487
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:752; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 993d110568c84caaba3ebb9df0fbe465
- **37.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 756}; refs: 742fdf1eb3454216a092133f513d9acf
- **37.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dae488812ae9480db78f18ca89ca445d
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1bca3c77eb434b8194b8a0fd11bf47a4
- **38.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 36fe069f8b58481f93ad353116ffcde5
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 690a6cd787c9460f8390b78c903971a6
- **38.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f519da1802ea48a2be0d4e79e9f01946
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35071203f29c4d27bd3f72a01f9c20f1
- **38.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0f8c22cc9258445aa9ef721391c705ad
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:768; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b67746d1734a45b0a4b817f769ab5bf4
- **38.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 097ab9df9e4b45d5b904c4ec514f1751
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5393abf30c8445cb9743f30dd1b069ff
- **38.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 381911f9acc14073a60bae0a4035ef81
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b29673a0cc554feaa3042770447060b8
- **39.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9018213d54a40e589cf378e43c8a870
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5130e55bd3aa497db6501abd038507aa
- **39.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fa3bc5b5cb3049ecb20deec04400119f
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8f03c0dadc3a480f8cc555b6213ce792
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 714bcd6152044250b3319b93c3c0521c
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 529398432387471192ae47bb408d7183
- **39.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ced75d98f844924a079ce59006b74a8
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ccbe7bcfd2084b27bc0bf8f4eff9f2dd
- **39.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10183036c1914656b9d9decd0fb2d546
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f17859c5c22d4ef8abad82b7ce4fb94f
- **40.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a0a1e4727364ef3a32d0ff383147353
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:800; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 2 times through 40.2s; refs: 1b347d8a3e564e8790f4f025b2b65fe6, 4baff5d86d874134ae8e5c997b26a20b
- **40.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: 2483a64ab5a843839e04d9d1651bb7cf
- **40.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 69fd781e89434d16b6c0fc55fb96a533
- **40.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:808; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 2 times through 40.6s; refs: 252d8b7dc8914b8dbe7fdab19b4ae6a6, 8b58459c47b44e2ab2c588ea0c652700
- **40.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:816; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 2 times through 41.0s; refs: 20238bc240554c06b38f147e9741ad20, eba45da021494477817cb1251fb5b7c2
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 42.4s; refs: a50aa4a54ed943e891c75792572f0d34, 6bf167d3a4e845eeab339b96f7c6d2f1, 29104cfe939a4fc39f063dc186e07983, +1 trace refs
- **41.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 54ea87e4448541e4ba016ab6cb19a761
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 622}, {"buttons": [], "duration_ms":; visual=unclear; refs: 039b73a7f9c64357be58af3198a675a1
- **44.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 830, "y": 597}, {"buttons": [], "duration_ms":; visual=unclear; refs: adb9b8d89c4c4050abd9df16618a1af2
- **44.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 594}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4dd1c1234e104d3c900e0f7b09556b2c
- **45.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: b14bc79bd7be43ef9e90eff71b8daf6b
- **45.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 587}, {"buttons": [], "duration_ms":; visual=unclear; refs: 87633cbbba8d4f4fa653ecc04a3bb9e3
- **45.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 572}, {"buttons": [], "duration_ms":; visual=unclear; refs: 063b9b43cd304e6ca0996895aad5e84c
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:924; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 2 times through 46.4s; refs: ea800f621ae64e6ab24b87cc0fea38da, de2e846678054ad196621b27c3440287
- **46.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: 74c5c9f61daa4acb95f9b9790b3aff8f
- **46.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 30426f8521b645f3b361759c268116a3
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:932; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 2 times through 46.8s; refs: 40c18241869a44ac813bba282e959dcd, beeec621adf64abeafb50fa26ce74a3b
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:940; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 500, "y2": 500}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.2s; refs: 9219c3e49aa04206b47fd022fcc5c615, c92a1d2445464092b9e879da79753b56
- **47.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 500.0}; refs: ab9b338a8de34361b08823fd7a7c1c08
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:948; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 2 times through 47.6s; refs: 9fec2128f28d409bb74ef7dd31fc063c, db760db0d12f4156b984404b8adeca7c
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:956; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 2 times through 48.0s; refs: 13edc8bc6ca343638e76b27f04fdaaf1, aeb3198973da4801bdb45fd368ab1c38
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:964; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 2 times through 48.4s; refs: 7c811c33417a4b3e882ffe4d4bd9fa90, 2ce87a4607d64c08a03e5256135ba5d5
- **48.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:972; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 850, "y2": 850}, "tool": "drag"}; visual=unclear; repeated 2 times through 48.8s; refs: 4c22f652cf854437889ed259a42868ed, e4040774389f42858d559b6841c9da9a
- **49.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:980; action={"params": {"x": 800, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 49.2s; refs: fa6cf197487c4e8da0b8befa40b7312f, b7572fc6a1cf450d87abc5eebd8cdf5d
- **49.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: df217afe32f34c7dbcb64ff66031b42d
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:988; action={"params": {"x": 400, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 49.6s; refs: c56cf201ffb94849b184203c76d580a2, d1cd2312bb864acabcfef89abeae458b
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:996; action={"params": {"x": 1200, "y": 500}, "tool": "move"}; visual=unclear; repeated 2 times through 50.0s; refs: 927674e8d0e54501978a5c0f1ba0e03e, 5d8489fc2c424b919e093d2944cd8e6b
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1004; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 2 times through 50.4s; refs: 61335493dddb4da9b766551752b1f0b4, 2d887c5400624e419ea064974e3c56ab
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1012; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 3 times through 51.0s; refs: 498193f685d24f3686e79168c730e41f, 2874f3dd912a4e1abf946284c8f574d8, 56547dc95b0f42af9973abbd5169cf0e
- **51.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 717}, {"buttons": [], "duration_ms":; visual=unclear; refs: 41efe8550fd347cbb6e4e8893b640e42
- **51.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 43326dff135a40d8b57f9e2682fa419c
- **51.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1036; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 645, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: 807c1c4455974704a8d1219e0899e1d3
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 689, "y": 714}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4cffa6fbf11b4f15ad942f180a987098
- **52.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0d34302ffbd14a9aa800c414c02105c6
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0b2e17026b04d379f3d91c772fa7384
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbae8401f9354140b957adff4aed1ac2
- **53.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1076; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 662, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1828ba8826d14c56b7edbaf9c3c448d6
- **54.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1084; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 652}, {"buttons": [], "duration_ms":; visual=unclear; refs: eaf4f097e07749788c317991834b410d
- **54.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 692, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: f2a1390fd3c2411eaa9f4d1b0b9814cd
- **55.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 685, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ac17b527c444417b2c4e12487c8c8cf
- **56.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1120; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 613, "y": 616}, {"buttons": [], "duration_ms":; visual=unclear; refs: cd11acaaac194b0382d4f78761ec37d0
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; repeated 2 times through 56.4s; refs: 6c64516cac5441dc8d2cd307391dea6f, 04b63c5391cd4058a9a097342f9bff11
- **56.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1128}; refs: 25f1c5c868d54477a8c2765b424de95c
- **56.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 8eac4eee5b344905bfe35f070a7abc71
- **56.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6a89e2570ad54094996ab9008dbbea16
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1132; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d928ec21004a4f76bed708836d63e3d1
- **56.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 56bcad7e937c406cae747eba658bbc98
- **56.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5ec5755a58df44ae8a0d3a55426e0838
- **57.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 41e6a735504a4c0aa5d99bf53921c0d2
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1140; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c5a6de688c5460badf08cb96936fb99
- **57.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1b0cf753e4245fdb119b038be6419a7
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4fe039c6e28548fcac357d9d41a1cfa1
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b290b2cd0abc4c83963332ee09c66628
- **57.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1148; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 77826777f3dc45a096c492df9a319812
- **57.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f56421bbd50446deba94032541f6264d
- **57.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1152; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 700, "y2": 700}, "tool": "drag"}; visual=unclear; repeated 18 times through 61.0s; refs: de32080fa2ab41468b8e94b384bb0c1c, 43f3a18704f34423bdba1381666bc7cf, 85dcb0c0feab43cebb09dd5d1c4874de, +15 trace refs
- **57.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 700.0}; refs: 8d80dce365da4b7bbef98893af0fb43a
- **57.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 45aead9dc47d4525829d6b5109135267
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 781, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7adbe8db8a449d8915eddf97b0e549f
- **61.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7b0a14a51fb0446a94448518f96909d6
- **62.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 821, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9bdcb1584365443bb2f462b2b409994a
- **63.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 989, "y": 655}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8eb0f0949e334de59d062e7d374df944
- **63.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 946, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: de5d9e9bc9de4135bafbf626711c67ee
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 928, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9dbb696a2bc42c7a79777fa9b9d7efe
- **64.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [841, 571], "release_at_end": false, "star; refs: 7c00e3bdf51e4e9983ab0d283fc1f5ee
- **64.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1292; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 928, "y": 623}, {"buttons": ["left"], "d; visual=unclear; refs: 25cbfde1ac3044f0a39da5b62cad866d
- **65.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 945, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: a39f5eb625b84ad08c63fe62249fde3e
- **65.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 952, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 856609d22b8c43c4993b82965e68e765
- **65.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 952, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: c93cedacfeba4f58884a52f4d0a66255
- **66.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1324; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; refs: 7cfa49e073c1479a94db8e543f51fbe1
- **66.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: b0d68cadedd84d1cb9d0553228794ef5
- **66.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0847a7ece9884c98a3667339937e3e69
- **66.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37a3e97b7b2b457bb9f7e53df82a2361
- **66.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ead56b3b83914856a5e65f2f29c4ccd9
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1332; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 23 times through 71.0s; refs: 6e9c0e3f0e1e45a788cba96c793adc66, a0404b2ab4a547aa8f045b0ece111f32, 87ff1eb8a2d044acab055ea3ec028852, +20 trace refs
- **66.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f0169c4c0fae4fca9555539ac0c13432
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: d175c62f135f4a5ea692bd4138efe3ae
- **71.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2ae20e444b7f4715a4f89bac1dce3b52
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 703}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8f48dee75be645bc8e4d58fa4ea5808e
- **72.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 756, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6b876ccb97849dc91e393aec65365a0
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92d67e03910147cc8c90285933679784
- **73.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b05209d8bea44e2ac4c98646fef7987
- **74.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 75.0s; refs: a748afdc6ef3431ead595722f2d79a0d, 4bfee87380ae41f8b5ae8202cb90578a, a9e5de6bfc0849e8ba0f3bf0ce39789b
- **75.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 662}, {"buttons": [], "duration_ms":; visual=unclear; refs: f1defe806c7a4e378dc273885d9d88c3
- **75.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 734, "y": 670}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a9c46a2555f4e07a386245ded0f6267
- **76.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1524; action={"params": {"hold_ms": 50, "key": "s"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 77.2s; refs: 039919e2fe1c472c8e52750246135c06, 2137cc2c7bee4028869faa4ff3a90ef4, a3c4317a361c4efe9df8e3f1a38636cd, +3 trace refs
- **76.40s | G4** Physical input dispatched: s; action={"action": "press_key", "duration": 0.05, "key": "s"}; refs: 039974c8ca8b4fb1862e550096c2bd39
- **76.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f7dec3dde3b14b62bd1567adee7e4b84
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 761, "y": 688}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61ee46934009439e80e782074dfae7cb
- **77.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 332c259825c14a0da5b9be6961c79349
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 681}, {"buttons": [], "duration_ms":; visual=unclear; refs: 568ad91814094cad997b3d658c639c62
- **78.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 645}, {"buttons": [], "duration_ms":; visual=unclear; refs: 729d6e0a37874a14b5cf123c574f38bc
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 758, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: ecdbc197112b4734a550ef1270f45017
- **79.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: 839ffc7357c7440b9ceb29d5e1b8da1b
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 637}, {"buttons": [], "duration_ms":; visual=unclear; refs: 15dfe543e8814bfca7ec41384362f929
- **80.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [765, 637], "release_at_end": false, "start_f; refs: ad39f4b35f7a4e0c9859177cfa5a7963
- **80.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 364495e60af44c2ea38effa6e74c4f82
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 766, "y": 638}, {"buttons": [], "duration_m; visual=unclear; refs: f702a48b4a6143e3ac07cc0397c5897e
- **80.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37dfa2c725ec415bb052857ad0e62f86
- **81.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f633f6ac173d40a6a75e036cbf703315
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 780, "y": 632}, {"buttons": [], "duration_m; visual=unclear; refs: e1fa69191d4748e8bb1f825111d67aec
- **81.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de1fdc2277ab4549807caa7df60ccb49
- **81.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 780, "y": 613}, {"buttons": [], "duration_m; visual=unclear; refs: 5b53443c0da7405191934071189d7adf
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 766, "y": 607}, {"buttons": [], "duration_m; visual=unclear; refs: 785e2fb3a37240f4bbb6c9695da0bd2a
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 621}, {"buttons": [], "duration_ms":; visual=unclear; refs: 990081a5cce941ddaa3ad0e34a4202f4
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1656; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 2 times through 83.0s; refs: 59b38b0aacd24047b471fb49acfd79e6, 34cc5f0aecad4a0fa959f3cd95b22bf8
- **83.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: e797aa5ade59476189e2add9338e4607
- **83.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 32822e3bd4db41ecb8f8ea59eb6ae2aa
- **84.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1680; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 761, "y": 685}, {"buttons": [], "duratio; visual=unclear; refs: d4a340792469468a96b2da76b5cfaf13
- **84.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [761, 702], "release_at_end": false, "star; refs: 7411a124aa8d46eda72c87dc6369f95c
- **84.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f52532c0f9a2466ab84533f24ca61313
- **84.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1688; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: bcf1008cbbf24c088806fb96f2b6bde3
- **84.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1696; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 776, "y": 686}, {"buttons": [], "duration_ms":; visual=unclear; refs: be1dffbad2f84b6f8ef56de6dd91e83b
- **85.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 674}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9ac4789591e040afb00d0adbac4a322e
- **85.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1712; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b575fe774264953a8df09657250fdf9
- **86.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 653}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4879a803ec394c5696290721ae8bf42d
- **86.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1728; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 602}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9e4599b3333841158af7200463dc8055
- **86.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 777, "y": 596}, {"buttons": [], "duration_ms":; visual=unclear; refs: 705858ba2858491fa5d40ff261328d70
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 778, "y": 592}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a6c636310ad4f6887bff978a5c54f92
- **88.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 5ec812367cd849a59672b1e04953589c
- **88.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 1768}; refs: e72b29e3ae4b46dfae4555630ecddfe5
- **88.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1768; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 71df714876424ca5b86254f95b03f06f
- **88.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: db649b7a06694fa7a70924658a3c5156
- **88.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ed8f32bd5fb040b188874457211f3ee9
- **88.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7dbe019b93ef459990c544cffdb3d302
- **88.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1776; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92b379eb5c7e42eaa1d6eb9cad10aa2d
- **89.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d5739ebd7b524fd5af4afe67b4794913
- **89.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1780; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 76f8b9d2aa9044e586bbc3db8e42293e
- **89.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9d717543200c493e8bf08a4631fe7d51
- **89.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1784; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d1e24d9bcebe4caa95312c4c41ce11f8
- **89.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 38b6ab66522143b59e3f8c5b24c181dc
- **89.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1788; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 19 times through 93.0s; refs: 37dde573f0344357ab4fbe414e340201, 12a2566b52de46a8bb87cc4284cb675d, 3994fde26a7c4ab28d2b5ebbeeaae8a4, +16 trace refs
- **89.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: ff42b241dddc4b71b7641d84a1a04f94
- **89.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: be2a240133f34dcfacfc2041f9b3e7e1
- **93.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 246}, {"buttons": [], "duration_m; visual=unclear; refs: 53a903f0a59f4b8e956673416596c6af
- **93.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 229], "release_at_end": false, "start_f; refs: 890feeb2aec548a79b8a8b0983ec4998
- **93.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf6a5a0650a44fbf88db6dd7995ed15e
- **94.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 274b0b3b5aef4b13968a483bf85efa4b
- **94.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 235}, {"buttons": [], "duration_m; visual=unclear; refs: e3d367fb17cc46bfb09d120ef552dacc
- **94.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b6c3ab471e584c8c97bbdd6ac3df80cd
- **94.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 825, "y": 295}, {"buttons": [], "duration_m; visual=unclear; refs: 587b3dcd8c654b9394b22a5731db4687
- **94.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 832, "y": 366}, {"buttons": [], "duration_m; visual=unclear; refs: 91b0cf62c2f94cd79cecc3761bf2477b
- **95.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bc5814557c524f0c822d4c074beef212
- **95.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1912; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 814, "y": 394}, {"buttons": [], "duration_m; visual=unclear; refs: e6a9fa4edf014270907794aebe5fa8ec
- **95.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52275b70a1e34f74801f3ea6d24af624
- **96.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6bc8e532a0f2458da47e51c6b009bfa7
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 814, "y": 397}, {"buttons": [], "duration_m; visual=unclear; refs: 06206fc9ef2e4255a243241010789ad7
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5d02e2226b94b829387aa56444e2c11
- **96.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3bea94bfdaed4accbe6ccb65af8e6b92
- **96.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 821, "y": 404}, {"buttons": [], "duration_m; visual=unclear; refs: 7e1e9a5524c446d985cfe0c9e0599a75
- **97.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7be11a0d506540f18680bcbce96a9045
- **97.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8f0d7a3529a842679a0117065cb99460
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 813, "y": 408}, {"buttons": [], "duration_m; visual=unclear; refs: d072ff68bc624028b32e55d97cbc9189
- **97.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1c8e16d36774cc8a4381093fa883c97
- **97.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 814, "y": 427}, {"buttons": [], "duration_m; visual=unclear; refs: ed195d564059411eb582d1f5d2ede72a
- **98.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7028c0e87ba4446e99e300ce46371e09
- **98.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:1968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 815, "y": 438}, {"buttons": [], "duration_m; visual=unclear; refs: 5ccf2be84fde4b949f1d4a59b316a674
- **98.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d1a5a9b10f884c8087dd2d788ed630da
- **99.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3d2f3088870b4b96b0721d7f5bc85e4a
- **99.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1980; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: d1210e27e3f747a094243e7a940d4252
- **99.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 1984}; refs: 1f72966dc65b4529b9977b37c70717ba
- **99.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23517bebb36146278ed4e8335d358b9d
- **99.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1984; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff22fbef08324d71a6b5df9613a82050
- **99.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52ad2974d84b4f9f91c6abfb1c36cd4e
- **99.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: e710352248e04db4bd29a1f432646c21
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f716c074374a4742ae9c804d82bf6088
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe22c545fc6941a99a056691e956b3ae
- **99.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1170c7be3c746188de3801362de2b7e
- **99.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: f3936a09a7be42078647cc3797bbf2b6
- **100.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d55fd37d91da45f99434bb16e753ab28
- **100.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2000; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4290e8845f2d496da51543b72999ab3d
- **100.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d82388fa4da4af5aae120b724ee0d9e
- **100.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2004; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 103.8s; refs: 264103b16a8f43b1b009c656a5f765dd, 229133786a3b482ba074ecf58fdf508a, 9cf6c3ba0c3b4c4f84849de02fc8dcbb, +16 trace refs
- **100.40s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 67a2dc8f1a7a439cabf2dfc20846b98f
- **100.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c3c93aa4e39a4c18a20b54871b6193d5
- **104.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 819, "y": 490}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 106.4s; refs: 8c23cd7c1ae44258be8661e8bddde7ed, 0900e0b0a76d40e2a381968475fb6120, 2bfea894293545f582bd67b345b750ae, +4 trace refs
- **104.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce5a7ef1fdfd48c98de9b9264f6b5fca
- **106.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: e6972528013c472bbea6f21d0dc93e68
- **107.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: b24919c786f54a339c51e390b389d4b1
- **108.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [810, 576], "release_at_end": false, "star; refs: c7750716996a4f9b89ea45ae794c8cd0
- **108.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2160; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 814, "y": 516}, {"buttons": ["left"], "d; visual=unclear; refs: f3ef331719034267bf04602944fd8a04
- **108.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0673139b9ceb4b1a8de15744f2a5554b
- **108.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 516}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58340e5d2e2a4c46ab2312dfe38da138
- **109.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2184; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 625, "y2": 625}, "tool": "drag"}; visual=unclear; repeated 3 times through 109.6s; refs: b04a4c46af2f4645a9e3c65819333b10, d94d3ca819324142a4062d33b9833a97, 7df4d7de46fd4cb99c663e9e2e1a88f7
- **109.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 625.0}; refs: c9f889d0d95a45629c1dada7aeea5dd1
- **109.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 52fa0141663b4ef7b5826ffba937ad99
- **109.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 825, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31f8f04d793b45daacccf8364eea2bca
- **110.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e7e14a1a69d84aa3a484a87c33b8987c
- **110.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 618}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27860a56c51a438ea0a2709edd9fc8f2
- **110.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 850, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 38d7ee99e498488db46800ecc41dafa1
- **111.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 849, "y": 575}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66bde20b28e540e4b6d495340b5e1068
- **111.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [845, 558], "release_at_end": false, "star; refs: 8151650fe20b4e18bb1ff87c3c9c02c0
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2228; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 849, "y": 575}, {"buttons": ["left"], "d; visual=unclear; refs: 12010c66c0e8432bb07bca1cbf2590d4
- **112.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 835, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8ae5695fba234ef0be2f8e73bf7b7e34
- **112.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 831, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52dfbef085894e529a0b16eb6b51a04b
- **113.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2264; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 831, "y": 560}, {"buttons": ["left"], "d; visual=unclear; refs: 9cb8d3e61b93494ca988bbd8c6ddcdb0
- **113.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [831, 560], "release_at_end": false, "star; refs: 6cfcccc43aab47f9858ff7421968246b
- **113.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 834, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1218ec1fa2142829ed9a276741cf846
- **113.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 835, "y": 561}, {"buttons": [], "duration_m; visual=unclear; refs: ebabd4fbbe1a47d18cd2ec8813838e96
- **114.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 877, "y": 557}, {"buttons": [], "duration_ms":; visual=unclear; refs: df8adafaad3a47238ae1327fd48673dc
- **114.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 891, "y": 561}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32f4091998d74bde99887c10173fed65
- **115.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2300; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 25 times through 119.8s; refs: 007fcb788c0141e3af7778d79a9223bf, 260f15b118a3464da7cc5b0649a49986, 6c8e9d581f534240a8bedf996ac5a752, +22 trace refs
- **115.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: 08fcead2961f45cfa9f6634dd864814b
- **115.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8077127e25a49dc8673c83888f04ec3
- **120.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 951, "y": 578}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 122.6s; refs: 77cf9452144340b98ae4e1b1eb514eac, 79876530ddf34f4f9644889a255f8167, 2207497dde25496fae508285ac786529, +1 trace refs
- **121.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [951, 578], "release_at_end": false, "start_f; refs: eb0579fb9f754d1f9a2c46b21834f7b2
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e35713d6f8984536bdd2c4d413ef18d6
- **122.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9212cf0f23b946c88ac88c6047cc7138
- **122.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 56eaeb17c8f94f3c9e49e889bf57f2ea
- **122.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d6c5047470c64da9a23ef269ee61d3fe
- **122.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05329af3e6b347669f0ce9f5a4d1425e
- **122.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 950, "y": 577}, {"buttons": [], "duration_m; visual=unclear; refs: 5fa2a2825040406fb3f030b16f2a5c2a
- **123.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 394057678176491f893c837fe9498b26
- **123.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 946, "y": 574}, {"buttons": [], "duration_m; visual=unclear; refs: 74e07aa9f1604cd6bf0cc8f3e66be115
- **123.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d30fefe1bb7c4cc896c2b153bc04b357
- **124.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 939cfcc6300a4bc1906f8ef68708d4c6
- **124.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 932, "y": 570}, {"buttons": [], "duration_m; visual=unclear; refs: 2f044286571b4d68aa49f9983df33835
- **124.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f4c84ef761d4fcc8af09616517d4771
- **124.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 41fa67467b8244639465e83d50ba0c76
- **124.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 908, "y": 558}, {"buttons": [], "duration_m; visual=unclear; refs: e7c545ffb0b544e9aaa1a262f523c681
- **125.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b0c09424b01e4599926779b5e4cbb712
- **125.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2500; action={"params": {"button": "left", "x": 800, "y": 500}, "tool": "click"}; visual=unclear; repeated 24 times through 129.6s; refs: c226a1b482754c57b406713e32b2f969, 83f5872ec4bc4a5f9cca462d7e364c2a, 255e01c279ba4ae49cef9e455b815cc9, +21 trace refs
- **125.20s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 500.0}; refs: ae0836b3e7ca409f94b725bb8d8545ff
- **125.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7faf06a4f6be46949ff2dad2db161011
- **130.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 2604, "steps": [{"butto; refs: df9e3e80829a408383c50da80496c108
- **130.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e3568ee4a5b24713a1e35a9edf2f22be
- **130.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 792, "y": 496}, {"buttons": [], "duration_m; visual=unclear; refs: 74cba5fb477d4ceb90159b5115b02509
- **130.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ed5d7ca5075b44999621f11b3db792e2
- **130.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8dfe3145ee2244feaa6bcb17a18dadac
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 785, "y": 495}, {"buttons": [], "duration_m; visual=unclear; refs: 8b8f9e86216b47f8b498df2d4836bc08
- **131.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e43effd07a64bb58d555a8436c63c34
- **131.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 236e09e6395243b1b4b5d917f67ae0b9
- **131.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 781, "y": 495}, {"buttons": [], "duration_m; visual=unclear; refs: e2d38e0ef02a401daad92f507990fd71
- **131.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8499ea2cf5084e2cb34714840c3b3bd7
- **132.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a5c10f82961246349277b4fc56a85af2
- **132.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 780, "y": 492}, {"buttons": [], "duration_m; visual=unclear; refs: e01048551e6e481793f364ec8abee654
- **132.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 230918d6723f4ac6ab9739279365f514
- **132.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d6b75998dec14658955bf62b8b1f361c
- **133.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2668; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 776, "y": 481}, {"buttons": ["left"], "d; visual=unclear; repeated 2 times through 134.2s; refs: a594a1a74dea4f42ba3c4c27e764586d, 06515b46dfa3431b897bdea67e7a9071
- **133.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77effa3ff920493aa46f8589bb0a4417
- **134.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3187be5d04fe4889a7fbc2dd32b50757
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4185b61d7c09445c81cb90577f77d021
- **134.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ebc57a9c77b44f0794a6c6f5aed977fd
- **134.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2696; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 769, "y": 482}, {"buttons": ["left"], "d; visual=unclear; refs: f6eb37c0e34b46d28d28211d53248957
- **135.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0ed09d19bb6f4007a201c8b346775811
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; repeated 2 times through 135.2s; refs: 4455dca455cd4ac98d4a930d661ea2e8, a291913271934c989fd79dcd8906aa3d
- **135.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 2704}; refs: ef7ba957df7a4262a336fc7024aaddc9
- **135.20s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 1430fc95aace46ee951adf9b5caac9cb
- **135.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7de857a4e44747ac85fdf0db5328a1ee
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2708; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae2bd9638eaa47919b34c2164d59ba79
- **135.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e9c42299c3f4fad8cf85e1a8570566f
- **135.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2712; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 95d751a336084600849f35bd46116ae3
- **135.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70dbc639116c4f01b4a2594bac1274ec
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2716; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eb980e9543da46c59639ede244fcb020
- **136.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d02f8b14c4e4abeb5dd1e62806ce01f
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2720; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 6ba3484b6c5445ad8d41d42d9ea86123
- **136.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ad9282672c149d5aa5a57b2d2014b01
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2724; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f4360bef9ad144398cbaaf339432cf47
- **136.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: defc49057e02403691a09db4db4e9f5a
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2f3428c789164460be24306f683194c7
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd2eaa6ecc454245aeb87a01c9a492a4
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c010d3bc22fd46aaa9a1e756aab282af
- **136.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b09c7d061b854205b3048466862a611e
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 0246e6a5aa6a4aa0bb56a021ce25d221
- **137.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fab3bc992814da994990ed6ae180b24
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66da814c25a44c159c26d4eac2fd23af
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bdacdad9142442f4b6cea3b6fa5c2cba
- **137.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: dd09c416f5e54b02883641d7dfe24b29
- **137.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 929aae79e4c9429082a5ecfaef80ded0
- **137.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97db8aa356a24442920a20076f81f97b
- **137.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 862c876066b14c0d837e069527ffedff
- **137.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 62253a837f384521bdc636882923c264
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f83b0a11422a4b4abe8b3626b5db79c2
- **137.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2756; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0341a64b9d4d4b16b54f73cdb706ebe6
- **138.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15dc296e7e3d4195b66fc58af98160e0
- **138.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2760; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d03e811a302145e984a7011ac34963b0
- **138.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 15f7875e4394437eb85a011c157a9cf9
- **138.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2764; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86edef7c1c294b3ca681212a24e91c7b
- **138.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3aff59122ba249cba71a071425dc2f08
- **138.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2768; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 66ff2ee2eed8449d8949fbe66cbde921
- **138.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e5ad7c08144149c7ac820851c05576a2
- **138.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2772; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 660ccd405f5446bfa581a1a5b2bd0efb
- **138.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91d54724da9c4cf1a83f3564d78e45a8
- **138.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2776; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: e5cc6926a16d4f6c81f429b7346a75f8
- **139.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7af0bd6a686746f5a89c9274600ab2a9
- **139.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2780; action={"params": {}, "tool": "skip"}; visual=unclear; refs: efd94114170f469c85f8aedcd6c336f0
- **139.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 379ac2942fa64904811addbea736c748
- **139.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2784; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: b59b3537ff53472682fdb2080b3895b8
- **139.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ab2ef9f719e47ef9c70dc48b995ed82
- **139.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8b9e429afbaa4376ae885296c676238e
- **139.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c373484313d84d12a301281579466d29
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2792; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: e9b05b5c64a34e5e86932f0719a15452
- **139.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b92e7f262e10459e8fcf37d640fe8a03
- **139.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2796; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81312341c1544e7a9b3b334d8b046342
- **140.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7df8e96ee969405e84ce30b67f1f33d9
- **140.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "release_at_end": false, "start_frame": 2808, "steps": [{"bu; refs: a40aced7428b421eade3cb454117a1fd
- **140.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a58e8d5f68a34431aae258ec32c0c43a
- **140.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2808; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 741, "y": 485}, {"buttons": ["left"], "d; visual=unclear; refs: 071c16b7bb65467abe9b3d4a205d82f6
- **140.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c77c8c21d3ae44a89950870a500c15c1
- **141.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9f1abc81ca3f43fc88f0ef7ea6ecdb05
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2820; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 735, "y": 485}, {"buttons": ["left"],; visual=unclear; refs: 9f43826f9ff84d0c9eca91e561cf2815
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18e781a83cb24e0c96b78ef6c228e2f6
- **141.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 13bdc971004d46828bb1eaaade8d0377
- **141.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2832; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 725, "y": 484}, {"buttons": ["left"],; visual=unclear; refs: b963919fb5184c0cb1bf4fce9e0751b2
- **141.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 202ef5abbe564b70b685f1d35116ed59
- **142.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: deda5e621c104e95aa3a52f45ac8009c
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2844; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 724, "y": 483}, {"buttons": ["left"],; visual=unclear; refs: 0023b872836b41b7b18f0526f11b0c5a
- **142.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5e02b11ebb3491ca272f5c81dc5ff8e
- **142.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8686ecd736e141a4b8788e6892f67022
- **142.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2856; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["d"], "x": 717, "y": 477}, {"buttons": ["left"],; visual=unclear; refs: 7fb59e8fb75a44f1ab084977f36c2a1a
- **143.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0442cedbe1f24973a211adfe856448da
- **143.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d9dc32f06dda4ef0b115594f985f411d
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2868; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 682, "y": 471}, {"buttons": ["left"],; visual=unclear; refs: 86ad368e156b4588a0d1936af0cc4fe0
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3771aadbc8f645168e665abcb8f10fd3
- **144.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 99f1d5abfe484d89a52387d991e2e55a
- **144.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2880; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 672, "y": 470}, {"buttons": ["left"],; visual=unclear; refs: 1effe596e63b45efb99e2dc2c975347a
- **144.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 84a6671134a2473bb1d71ba3bde2c798
- **144.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bac0f59c7d8341ddbe4f0188da8b9ad5
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2892; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 657, "y": 469}, {"buttons": ["left"],; visual=unclear; refs: 9bc477af6bb544f8a7b50e20ac3da3bb
- **144.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7cec9c56405f43628ce9def98b4660b6
- **145.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a6fd1d56b7d945feacc2b8786d4fc1fe
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:2904; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 657, "y": 469}, {"buttons": ["left"],; visual=unclear; refs: 869fb0e5200a4a6cb1165583220faedd
- **145.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 77e1a705f88e4db3b4f9c1913e7d01d7
- **145.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2908; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: 3b360154e6064861bc388a5eecf48884
- **145.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 625.0}; refs: d406232cdb3e4fa4b93ff75ed9d2a03d
- **145.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4992e5b52dfe4038a16dd36685bc9258
- **145.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a0122676bcc5460189ad76c651fbf797
- **145.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 605f2e02b9e544829f52a8555800bd2a
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:2916; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 23 times through 150.2s; refs: 4116e9181be9410fb36d8de4d3b48a6c, bb79738faf524cf9aecd156466a2cce3, b68f2e28218b4a4c92f78517c2b17d1b, +20 trace refs
- **146.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0eed2a119781491692b1646e08449d46
- **150.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 3016, "steps": [{; refs: ee42977a0edd4664946ed416dc4a66fc
- **150.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d9c2900786fb47c48c7d893a8cec2d25
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3016; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": ["left"],; visual=unclear; repeated 7 times through 154.4s; refs: 8e00e39d4e33489b9a8c9db766f3baeb, 0a064619731d4a3cb112d24392d48c82, 2eebf4e8750c4399a98e45eae3e535cd, +4 trace refs
- **151.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 44d074ba6082433f9f0a648a0db2922e
- **151.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f9d823ba07fe48bca5383529d4f1b132
- **151.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 920678eca13948c3a502f23aee435aff
- **152.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bb16df0361ae4466a5a4668861d0568c
- **152.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87a12141b72b4631bdf2b225f9b3a8d9
- **152.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: bc1dd874e19b464e8d4afc6184d64bab
- **152.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1187ad1b25364f4494e49158c37308ba
- **153.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5dec6d7688f54f588030ca3b8360a46a
- **153.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7aa18d90d1e249d1b6a677e25c3d2b24
- **153.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 52205ba5f0894ea69e71a5602e3ac616
- **154.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46792106a2f74af88dd956aac88d10ea
- **154.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 51a03d47fc0b404099e32d427313476b
- **154.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2802a156f7043bdabe8114c044acb7b
- **155.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d31aad5ac6604d23bcc9ffab6d1b6c8b
- **155.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3108; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; refs: 0c6aad4e5289470b9f945323304b2cd6
- **155.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 700.0}; refs: b5c0f1699aed49d9b0ad6edc0641b438
- **155.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f01b025883a84a11baa7666a9b018342
- **155.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3112; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c42e72b1658e4d8386b0c03e4086a5e9
- **155.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b01310326f04a92b9bf333b17fe186c
- **155.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3116; action={"params": {"button": "left", "x": 800, "y": 700}, "tool": "click"}; visual=unclear; repeated 23 times through 160.2s; refs: 7d89e9fc648345f3b8b5653a3b531800, 346756574a064e47af732dead1f12dd3, 07b3913026ae4c3db80319b45e649040, +20 trace refs
- **156.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fa694681422448edbc1379315135a3f5
- **160.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 3216, "steps": [{; refs: a99b622178bf46f3a7d60ec07575dbee
- **160.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6a7a04683b474cdbb0500cbdf4ac6c57
- **160.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3216; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "s"], "x": 800, "y": 700}, {"buttons": ["le; visual=unclear; refs: c19bcdbcd5664beeaa7011e7e5281edd
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0644eee22b8c479e8c1dcff25e62ee1c
- **161.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f0f0b470ebd245e6ba7445e0b3da9bbd
- **161.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3228; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a", "s"], "x": 800, "y": 700}, {"buttons": ["le; visual=unclear; refs: b2e6f67b1f794085840c18709f292de9
- **161.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f50e247464b1438c8d6615ab7c572ae5
- **162.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a843e9bb63134418999d96e722d3836a
- **162.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 794, "y": 707}, {"buttons": [], "durat; visual=unclear; refs: 6767c8a74b3f44fe8af7f6332e115a79
- **162.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7504758fe1544fdfb8eb00d72b537ca0
- **162.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7b4b9bd0984f4ab08b28b770e24bd0b5
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 793, "y": 713}, {"buttons": [], "durat; visual=unclear; refs: 944057da3e144885945dc62f433d5914
- **162.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec247a06180c4d6d919fa7ddf7f10c7c
- **163.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 22d328d1131c49d7bdc4b1506bbaa6a7
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 794, "y": 748}, {"buttons": [], "durat; visual=unclear; refs: a6b7ccdb847147b791766bbd24a332e6
- **163.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58a4cf9ab6804e93beafff27afe8873b
- **163.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: da41585f37d3416a90fab648af528cf8
- **163.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 776, "y": 776}, {"buttons": [], "durat; visual=unclear; refs: 17500c84de844283bdeec572688d4dec
- **164.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fed3a5452cb1406ab68fa08351269a3f
- **164.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2a2741bff08b45cd8a4257d9d0d26c90
- **164.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 787, "y": 770}, {"buttons": [], "durat; visual=unclear; refs: 1a2e26ff775c4b25a12b668bd7071d87
- **164.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d60e5466974e4fa795bf084ed6908d2b
- **165.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4875bb7d214643a4b2625ad7fbc38894
- **165.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3300; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "s"], "x": 791, "y": 777}, {"buttons": [], "durat; visual=unclear; refs: 8618a16d40e4419a9057f29a7199cf7a
- **165.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9d83e21191f48fb98478d9db1737a84
- **165.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7c7aed72a7dd48b0a2856074b3f4ea2d
- **165.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3312; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 795, "y": 791}, {"buttons": [], "durat; visual=unclear; refs: d81cf6846ccc43eb9cb623901f251783
- **165.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24ec68d1db3b41ba8c392c2cb5b09318
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3316; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 170.6s; refs: 43f69bb5e9a54780b936913eadeab729, ca1f00afa49d424faec5633ac5c75c53, 4b4546d4c0cb4b72ba70189d14e25aec, +22 trace refs
- **166.00s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 1a5a1167daf64548bd8108c951443b2b
- **166.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: af9e29b5d8b34b398a9fb0b288782372
- **171.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d", "s"], "release_at_end": false, "start_frame": 3424, "steps": [{"; refs: 726730ce83ea4461a8902eea3079f699
- **171.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 10667aee2e554e1a80b9c8354db68a57
- **171.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 805, "y": 844}, {"buttons": [], "durat; visual=unclear; refs: 568bde12e84e4ca59eb024b99098df1f
- **171.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4e39f8e2c6034e4183ded55a76829589
- **171.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d4d861ea430a489b94d035f11bb7b395
- **171.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 817, "y": 841}, {"buttons": [], "durat; visual=unclear; refs: ca6647ec93a6405fa0232667bb532934
- **172.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b547e510a21d434c806a1a82c51e57e6
- **172.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 34ec1f3ad0184b2493de814f4378b18b
- **172.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 809, "y": 852}, {"buttons": [], "durat; visual=unclear; refs: 3b2e907c26484706b3de81afb9f0d171
- **172.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 030308db18f1456aac922078c7b9cea1
- **173.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fa7f584187fb44b6896249b3d9374cbc
- **173.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 794, "y": 862}, {"buttons": [], "durat; visual=unclear; refs: 22a17248e2904edbaafb45072e04ff93
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e00aa68db45549a58c19326ac179ea0e
- **173.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f472e3b2e5664758838cea97757bc135
- **173.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 793, "y": 873}, {"buttons": [], "duration_m; visual=unclear; refs: 6d9bf5ae8ca94870b39e396b932cb7eb
- **173.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5385d5453d804a35889248b701fd0a57
- **174.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b12e856c66904eecace25255b23b9e31
- **174.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 793, "y": 899}, {"buttons": [], "duration_m; visual=unclear; refs: 62c39b1950fb420e810b1a38a15c59a8
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eebdfa84eff544a5bf0386731ab7469f
- **174.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 144739d778aa420aa49626554d885e8d
- **174.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3496; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 779, "y": 911}, {"buttons": [], "duration_m; visual=unclear; refs: 5b4cd04560e64d6d954215f92718867f
- **175.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d7c3a0ab7554427abf1460a44916d0c
- **175.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 779, "y": 930}, {"buttons": [], "duration_m; visual=unclear; refs: d3409e9227a54d81826668f68082821f
- **175.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 202cc94dbe8c416b84fefe8440ff33da
- **175.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 786, "y": 955}, {"buttons": [], "duration_m; visual=unclear; refs: eab19ee5691f4ad9b4260d3eca3cdde2
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 24b5e06368ad4457987a1cfcbd01e460
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3520; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 179.8s; refs: dcf87a7ffdf448c4b7038b87ed53bcaf, 8fa55828d19b408c934365b88fc01a27, 172669b316794465a6be14b67c531ab7, +17 trace refs
- **176.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 6d4cc02d27b841368386f49a91eaf43d
- **176.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9a7b4b7d44984f0aa6c443ee2d3fb3ff
- **180.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "release_at_end": false, "start_frame": 3608, "steps": [{"butto; refs: f6dbd8060acd479689f65dd6ea106af1
- **180.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9358fcd1190d477ab14a190dd248b1a3
- **180.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 825, "y": 980}, {"buttons": [], "duration_m; visual=unclear; refs: f3bd4fbb60d941e68fec4e564492d513
- **180.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3ca3a19bf516450384c175240e580f1d
- **181.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 30d5dd1f7e7c4c959a534d90b1aa96bd
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3636; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 930, "y": 889}, {"buttons": ["left"], "d; visual=unclear; refs: 4333c592857e45af8d800b94ed6ebd0c
- **182.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 313229ced5de47b98eb83c361c5c6b60
- **182.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 576a4018be764008bf2e3f00c5ac0989
- **182.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3648; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 915, "y": 890}, {"buttons": ["left"], "d; visual=unclear; refs: d611ae73603b4b95aeea5838082dfad7
- **182.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7ba0e039bd8c4fa4953fa6711bc96dd8
- **183.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b34bb53555314a47a09c44749cc26887
- **183.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3660; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 908, "y": 893}, {"buttons": ["left"],; visual=unclear; refs: b657bf778e094496b66d9ff01bfd7272
- **183.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d7117e13a76649588ff2d1c07aab4abc
- **183.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: de0274315cdb44b489350dff817ef273
- **183.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3672; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 904, "y": 897}, {"buttons": ["left"],; visual=unclear; refs: 0e222e97ab944c2497b6eefca899244c
- **183.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74715a7bd0cc430c9e3b7c1d71dd6b6d
- **184.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8e6af798a03e4fe29039df2d3fb5ad1e
- **184.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3684; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 887, "y": 905}, {"buttons": ["left"],; visual=unclear; refs: 592f24fb360c4544bcb416cd58c79b34
- **184.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fae8179434f342f1a5e12a360876aa37
- **184.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 563970c21c054c3cb935e1b79e2277d8
- **184.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3696; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 866, "y": 912}, {"buttons": ["left"],; visual=unclear; refs: f9f808e23f8345b0a749a5a79dcd1a46
- **185.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4f4f5a2692554bb7af74749070613fd3
- **185.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3700; action={"params": {"x": 800, "y": 750}, "tool": "move"}; visual=unclear; repeated 11 times through 187.0s; refs: 9952c2aa5daa41a4991de40f0902d8e9, c34d280c75604ccda467784a809f6ab9, bc1a8e08dae04542b967f4a4e48afe10, +8 trace refs
- **185.20s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 750.0}; refs: d0c7a7dcbf344b0589a8df456442e2f2
- **185.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a9fe5cada654ed2a2fafd032e81d781
- **187.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": ["a"], "release_at_end": false, "start_frame": 3752, "steps": [{; refs: c2d86f8aea8c4ee1b8465d3e7c949e9e
- **187.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4f0bf7bf86a14e15b9101acdfc99bee4
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3752; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 803, "y": 757}, {"buttons": ["left"],; visual=unclear; refs: b450953b53be44ef8492ece4568a9a21
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 353b56cb6ac244cea8e0423b304fee63
- **188.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5243a8146e6f4a2b8dbcb4cd1ddc9780
- **188.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3764; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["s"], "x": 827, "y": 751}, {"buttons": ["left"],; visual=unclear; refs: 7930d97019b74c42bf41ca23c212c49d
- **188.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80787989f71d4c0cbfdac8ea0f52c1c4
- **188.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: be6a8fd2a5fd4f149f94d79156bf4352
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3776; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["s"], "x": 759, "y": 752}, {"buttons": ["left"],; visual=unclear; refs: 86d877ff5df640f08afed1a43e174650
- **189.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a53d67b6f7674f07b9405eb562f3e0ce
- **189.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5b7da3fccd0a4c148457bdae2d8bc037
- **189.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3788; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 808, "y": 742}, {"buttons": ["left"],; visual=unclear; refs: 51b25d01c2be4dce8df53b5e68864c61
- **189.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5cb7aa7511d64d3ca9fe9c3d17b79f4e
- **190.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5f6cf4578933449993a766e7d8a6dfdb
- **190.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3800; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 833, "y": 728}, {"buttons": ["left"],; visual=unclear; refs: ef5009dd25c24e2c8f70fbee8ded4655
- **190.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8841b2afdd2f4dddad76d317b90bc0a2
- **190.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5cfc470277f346cf8076c3618952a56c
- **190.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3812; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 818, "y": 729}, {"buttons": ["left"],; visual=unclear; refs: 4562ee009e7d4c958c70f5032271f5fa
- **190.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d2e1bd5b749430e9243715fbd47b745
- **191.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4c86e342b0a64e459836098eebc426d4
- **191.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3824; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 808, "y": 733}, {"buttons": ["left"],; visual=unclear; refs: 7846689c396b486d8758b0aced41ed6a
- **191.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5dc007b70b1d47c493b44373dcbc9008
- **191.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d855d1296d3f4bbc97637db4144e0fd8
- **191.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3836; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 820, "y": 722}, {"buttons": ["left"],; visual=unclear; refs: 076ebbd21a5a497b89add82f4e311d28
- **192.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7a10a25c153b408ab872e4cf066a2441
- **192.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1224420bb36a403097286e09b332f054
- **192.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": ["a"], "x": 831, "y": 715}, {"buttons": ["left"],; visual=unclear; refs: d42a2cce40304cc2a15f36acfe3aec3e
- **192.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68f5f0d98a6c4c8fb1a3f103fbabd9c4
- **192.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:3852; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 25 times through 197.4s; refs: cf8ea77bf9d945df9860a274b252db50, 0a89473f26ff4cb0a93c9477bf1576ed, 9ce980fc23a3421bb87283781d3cc9c6, +22 trace refs
- **192.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: e19733c476f14f879f334632c0019f6c
- **192.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 83cb38bbe8bb4763b9655dcb0c456f9d
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 929, "y": 701}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8975eb37aa744e5ebefb69ee9a538013
- **198.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 20f928ef9d1349e28821757e8c9d0162
- **198.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 869, "y": 718}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ec02d8e3fef46b9abc2c0e9ebf91828
- **199.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 869, "y": 692}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3b1d81483a9048aab9d3ac8b4516c54a
- **199.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:3992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 869, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6c53cd42e3914c2aa3595b6dff85774a
- **200.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4000; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 869, "y": 691}, {"buttons": ["left"], "d; visual=unclear; refs: 518ebd46efc14fc1923c73c012ce3164
- **200.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [869, 691], "release_at_end": false, "star; refs: 204a0e90e55e43a9be6a5662ad361898
- **200.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 869, "y": 691}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 200.8s; refs: b2c0138f9bae427d8fadb58f0b1ec3bc, 6168826e9b534d52b1ca58847e8eee2d
- **201.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 870, "y": 694}, {"buttons": [], "duration_ms":; visual=unclear; refs: 821a03c916584c66b1784b14cdd5ce86
- **201.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c03935635b0423e8ad3acf65650a419
- **202.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 874, "y": 706}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 202.4s; refs: f20ba346c6844f97bef18658bdad778e, 36098961403b499ea721e42cba8e4c36
- **202.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4056; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; refs: d7364ec342954fa49710ea426e0512fc
- **203.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 375.0}; refs: 6418f26799b24beab887cea6a6783ab1
- **203.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4860a99638fc457ea6b00633299cf90b
- **203.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4060; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 58b5698f272742ccbbcdbc06a6212293
- **203.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e1fd35c7e6d84bd8a6f292eacc1341d0
- **203.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4064; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 375, "y2": 375}, "tool": "drag"}; visual=unclear; repeated 23 times through 207.6s; refs: 09a6000316f6483d8dfd6939f5f97348, 468066f124544fcdb37e1a2822ba3357, 3c3d521fb54441b1a8fb73d76d3566d1, +20 trace refs
- **203.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 96ee109d984f43448158d9c6c93cb352
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 375}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 208.2s; refs: 3a843eb3e5044324ad422fbebe46cc11, 7bd78621e9094cb1a078e532b6f6da7f
- **208.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a2f4a47345064862a2802043bc26f83e
- **208.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 381}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1339784c5e5945ce9ebe16f4226cc6dd
- **209.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 389}, {"buttons": [], "duration_ms":; visual=unclear; refs: 072153fcf57e4c4090684a15fd17b07f
- **209.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1c1cf8f68d0d4c2cbc111601e877333b
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 392}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 210.6s; refs: 42fb396056344f638a9e116a8aeb7166, 9c2f87b5c198450b968c6838e307e9d4, 4249b8335bd24bcb8354c8b78aa9f1eb
- **211.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 814, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9817ff513b1a4cef8941731c7000dc01
- **212.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 266}, {"buttons": [], "duration_ms":; visual=unclear; refs: 32614c5110fd49db90723d2a9c76691d
- **212.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 260}, {"buttons": [], "duration_ms":; visual=unclear; refs: f44e7861162247839e2f00cbc5438913
- **213.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4260; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 217.8s; refs: d4c0e42e9d5a468f9f9601777f81318b, cb661ef315f84e8eb19bd74db791a7f3, e651ae14aa3a4fa2af95be04da37c95e, +22 trace refs
- **213.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a2cf647ea11e499d9d757e8e0ebae48b
- **213.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: dbfe7276667947c0826c59edf6170cc1
- **218.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 249}, {"buttons": [], "duration_ms":; visual=unclear; refs: e4183afd26d64f0a95d0bbe7cee744bb
- **218.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1dd22cdc2c1e4eeab7733fcc633ca177
- **218.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4376; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 779, "y": 249}, {"buttons": ["left"], "d; visual=unclear; refs: 6b2b7fa0e62f4d5cb72ec4cb9bbf6af9
- **219.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [779, 249], "release_at_end": false, "star; refs: 0300168912274770a54415438ed9ad61
- **219.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4380; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 255}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0392e3b2a99c45cea5725185c21bcdee
- **219.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 845, "y": 297}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5bd23be3b76143f39872a1d760da8049
- **220.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 860, "y": 333}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6fe5ddff528840a5982484c834779f9e
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4420; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 931, "y": 513}, {"buttons": [], "duratio; visual=unclear; refs: 84d89eb483c94c66907bbe8c4a063816
- **221.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [920, 517], "release_at_end": false, "star; refs: f1220194bb8a4933b8f7fdabeb942105
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 938, "y": 567}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7daadb988b234ccfb59fc8a88543bf2a
- **221.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 945, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: f007d9805c334433afa32caf32c197ca
- **222.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 952, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: e7e6b3705fe847a88323705c23901e3d
- **222.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 952, "y": 595}, {"buttons": [], "duration_ms":; visual=unclear; refs: 31287f37b5be4987a75d976a3a956795
- **223.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [952, 595], "release_at_end": false, "star; refs: 05d44c5e98b74e81b30bfbc423222ecf
- **223.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 315fe566255e40c0b5deab675b5df995
- **223.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 4464}; refs: cfa36e34a8e14c56986e7efda5732270
- **223.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 238a71d8e7a0415da5022d3c1706dc6c
- **223.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 989be577cd9b41eb84402e3649ead1e8
- **223.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f66ea60023d04e279254d6f29ee94785
- **223.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5995f749c21e4e64a1b833e539442171
- **223.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7fe0cb0e565644dba5200ef61c31f7d2
- **223.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 660b853baa414477983d49409a9f58e5
- **223.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 0f6503cb9cb742f8bbf2955dba2f275a
- **224.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef1b3a2eb0f345a0a05cea1403e5061d
- **224.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1ca8f147f14d4cda86737308669ad01f
- **224.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9b886364cc3b4733831cbcd052951902
- **224.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4484; action={"params": {"button": "left", "x": 800, "y": 850}, "tool": "click"}; visual=unclear; repeated 19 times through 227.8s; refs: 525e79e4d15a41a8a0404fee4f61c3be, d8b14ab87cf14fcd893ed884fc42a04a, e7ac50defd5949ebb27d8c9155421163, +16 trace refs
- **224.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 850.0}; refs: 91e076cf3c514e5f9dda354658ea1ac3
- **224.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ae7499f4d12842f0aace30cadb591ce0
- **228.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4560; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 799, "y": 840}, {"buttons": [], "duratio; visual=unclear; refs: 456578832fc14d3d94bfd5ae2c985375
- **228.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [795, 794], "release_at_end": false, "star; refs: 3d96b7f7b7974f1882260b69ab97e3bf
- **228.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37fbdbdcb9c84454b3082e63d91fae2a
- **228.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4568; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 784, "y": 765}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d1ce8e2767b483398c72ce790c48c53
- **228.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 806, "y": 747}, {"buttons": [], "duration_ms":; visual=unclear; refs: 50001e6731e5426193135f7422d364bb
- **229.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 758}, {"buttons": [], "duration_ms":; visual=unclear; refs: 023d70945fc54ac299e71be9c828accd
- **229.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 779}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8c6c8dc05be476481531d3d436a3e7f
- **230.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 787, "y": 779}, {"buttons": [], "duration_ms":; visual=unclear; refs: d32192ab777d463597141332db580057
- **230.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 776}, {"buttons": [], "duration_ms":; visual=unclear; refs: c80ef432190c4b7ca848a6a91c2994d4
- **230.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 805, "y": 776}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82a2755618d44a91aa8ebcd384b85d46
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 768}, {"buttons": [], "duration_ms":; visual=unclear; refs: fbae4d8646ee4ec09a4ed1c3cef76193
- **231.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 767}, {"buttons": [], "duration_ms":; visual=unclear; refs: f68a93aac43943aeaad2e2c3e6c31b4f
- **232.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4640; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 790, "y": 767}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbdc35a5d8fc400eaa0694a45989b147
- **232.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [790, 767], "release_at_end": false, "star; refs: 44f45b89b2914ec1b2cd51cecfcaac71
- **232.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4648; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 790, "y": 767}, {"buttons": ["left"], "d; visual=unclear; refs: 7f90e33006f34760ae686dc41bf945e2
- **232.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 760}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3cc2864e849d467693a65d0847db55ac
- **233.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4664; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; repeated 2 times through 233.4s; refs: ef8311bea7c34e6ba788675efd6791b6, d8c09b90850f431eb5c971db9efab79f
- **233.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 4668}; refs: 937ec47ba2974f6ba3c87911de829e57
- **233.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 80f108345b4f4ab18c2ae7777f2f3a44
- **233.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c3773b46e5a34a968e55800bac67292e
- **233.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a9d862503ee945ff862214957b342462
- **233.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 95bc6ea6749c4be291768a01ff1b0f41
- **233.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: a768e6cca6d64aa89e0f8d3b3632484e
- **234.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d88497bc529c42e2a8062cca56bd1bcf
- **234.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a76b2cfab9e34f11a240f2f95524b557
- **234.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1460c68d4b4e45cf91dc026e46e5648c
- **234.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: f093202b7d6d4bff85697b08757eb91b
- **234.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cda3b9128c84e5aaef9d49c2a6eb2e2
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b681721fa1fd4e98a85e52eae8f80c8f
- **234.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a56de177390d404f94751285947c1c90
- **234.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4692; action={"params": {"button": "left", "x": 800, "y": 375}, "tool": "click"}; visual=unclear; repeated 18 times through 238.0s; refs: c76f5c72e7b3498a8bbd929a912a5d06, f5b98615a733408f86a35d8806727a99, 48bda5202d0244658a2b41162c979d69, +15 trace refs
- **234.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 375.0}; refs: c0ee2caa11b2428c905cb8d8be01842c
- **234.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6ed037d06a44bee9815550072cda1b7
- **238.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4df6d912703d4025a3679bb265599ca0
- **238.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5a094d2db53042a99613c84e8852fe58
- **239.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 481}, {"buttons": [], "duration_ms":; visual=unclear; refs: 062ce0cce0b94353b8ae81a0dc59646b
- **239.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 727, "y": 502}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b9bf18a1b944ca2a647ca6d01679cab
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: d7518e4f283d455a9c77580d244b2014
- **240.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 510}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c6829ef7a84407cb3cde2cfc9771dd1
- **240.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 724, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6949b5e0568943cb9d8f5bf240c70086
- **241.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 730, "y": 509}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8517cab408fb4d70ad417c77f8be7287
- **241.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4832; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7c49271eb7884d19af6ffd790a1f7b62
- **242.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9d15b93162db48d68923add1365e7780
- **242.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d19b0e327b04a39810d0a3d7b589734
- **242.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4856; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 722, "y": 505}, {"buttons": [], "duration_ms":; visual=unclear; refs: 879880a2e3bc4460ab0245e266e99a73
- **243.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [722, 505], "release_at_end": false, "star; refs: 8c40bfc4a4eb40ba8f3fdfe445f7941e
- **243.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4864; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e6d5be167d044f5fb7a0e7433836f0be
- **243.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["a"], "start_frame": 4868}; refs: c0bd93f0830c4d4894ff468de3bbfa9d
- **243.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4868; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d36008e2d74c43fc87934decf35c3ded
- **243.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3489c060e814ffc9d409dbcf30127bc
- **243.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4872; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 6531299365c14ce4b67470d3778a91e4
- **243.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6751b36e987f47beb594842d04cbdc70
- **243.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4876; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 167c2746a4b943b0afed3586e1a9f3e4
- **244.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ddcb10c41414df79a7f38b7a8022d0a
- **244.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3d177a07c18d4249beee5e99b9feda97
- **244.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b65e87b446994c86b85a5d51bd7cd847
- **244.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4884; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d535c35538944dc8bfd4084aa439fbad
- **244.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 52f6b59bf84c4ca58ca849281efc0262
- **244.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:4888; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 19 times through 248.0s; refs: 036df5311fc74fab8e25819e0e7253dd, d9f73d00edca468c881eb81feed1c650, a22aa4ac5ab143e8a13dcfee3a0d5484, +16 trace refs
- **244.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 4bd8aab12c0f46e99e63025dca899dc9
- **244.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c19d13840fb4467d92721a8671538536
- **248.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 808, "y": 246}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f2b6de81ae84b95ae9da3b8b8f2059d
- **248.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bbea62db3e0b4d3689ac02ba43a1cad8
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 840, "y": 225}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f7b5bda50864232be1de3f7b9cc898b
- **249.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 828, "y": 196}, {"buttons": [], "duration_ms":; visual=unclear; refs: d503f9aad6574db2a5b3863ddb2f6f6b
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 193}, {"buttons": [], "duration_ms":; visual=unclear; refs: f05120f61ceb49cabbc50ed0aedc3e42
- **249.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:4996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 823, "y": 192}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8a7db4321124b188c381e7a614f5296
- **250.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 185}, {"buttons": [], "duration_ms":; visual=unclear; refs: cfc16385ddd044ea9ce8546d33bfa0c5
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 783, "y": 179}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf7ad5dcfe954174a012b1db05ef7b29
- **251.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [713, 157], "release_at_end": false, "star; refs: ec5bd081086042af8cdb6c61f6de18c9
- **251.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5024; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 783, "y": 179}, {"buttons": ["left"], "d; visual=unclear; refs: c0fad1632ead48979d014f5f1946501b
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 175}, {"buttons": [], "duration_ms":; visual=unclear; refs: d134517aa12d4aaebf29d1670cc2a9c1
- **252.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 881, "y": 158}, {"buttons": [], "durati; visual=unclear; refs: 97c43889df5148788bde0790a6d910d4
- **253.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [881, 158], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: efd113db02f54204b44ad5d522e90a8c
- **253.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 881, "y": 158}, {"buttons": [], "duration_ms":; visual=unclear; refs: f295af2f9e1e4cd9ab102e31cd0e4f82
- **253.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5068; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: f76b84059b094549b9273ffba2b80de7
- **253.60s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 625.0}; refs: cd02e692d73242d58830e7463fd514e7
- **253.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 03de609d029b4036ab24d45bd65912c5
- **253.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d10a3a9b5a5948eda2bf17be27a57dab
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f627198d1e564e468039d7718f252d9b
- **254.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 882, "y": 162}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1aa8fc7abc04403fa4cfcc457c41659b
- **255.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0606727cb787486a92207d418777071c
- **255.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5100; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 888, "y": 168}, {"buttons": [], "duration_ms":; visual=unclear; refs: 17e56ea1c36c4b0888e457ac26714bc6
- **255.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 900, "y": 176}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a0c905299e9468aa6f326ab083306c9
- **255.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5116; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 894, "y": 177}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36dfc1c5d9fc4c3ab82b815fc6547e7b
- **256.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [872, 181], "release_at_end": false, "start_f; refs: 717acd42e52d40f49ac7b4292c06ca9b
- **256.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 554cd53d6640438a9bf631cfcce76799
- **256.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 926, "y": 173}, {"buttons": [], "duration_m; visual=unclear; refs: f1f0e68bd11e4c188d4fef4735d6386c
- **256.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1d32cce6c5c438280b3f10cf8b7ead2
- **256.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5136; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 965, "y": 169}, {"buttons": [], "duration_m; visual=unclear; refs: 2f6c824ebb2f4560981ade52e3872233
- **257.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 986, "y": 169}, {"buttons": [], "duration_m; visual=unclear; refs: d5e8c096e8284baebb097995ff20290e
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 979, "y": 169}, {"buttons": [], "duration_ms":; visual=unclear; refs: ad9d4e0e9db24c75b61964f1b03c2e0f
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 955, "y": 170}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd7983ff0b104ddc9b63424bf7eac535
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 949, "y": 170}, {"buttons": [], "duration_ms":; visual=unclear; refs: bf5ffa14b8d94586b3370e88ed2190eb
- **259.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [927, 170], "release_at_end": false, "start_f; refs: edb716cffa0242099419246ec1048ec2
- **259.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 259.4s; refs: 2f2481b5c0474fe0a915a4d26970f20b, 7600dc2ebd374e78b967ceae49bdbe81
- **259.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 5188}; refs: 7b5ce189955f435681cce4998751be65
- **259.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 1436f5087e164b7c9d42fc41c9cae5b4
- **259.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a0297b5d71845e0964d305636ecbf8a
- **259.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5192; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 611422becbd24bf3b867056e5e2ec408
- **259.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: caee1bfae49d4633bd7c7ffb62ac49f6
- **259.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5196; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 2b274d5d7fdc4219a9c215e7db4c5c5f
- **260.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ecca4e1c3ffe440eb2bdb90a788676cf
- **260.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5200; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c4c708659604eb3bfbaef6c67323ac8
- **260.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f11e42a994a4955879cc03365e917ee
- **260.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5204; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 8af27107d3b04a71b58082f83a5b845f
- **260.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bd5ce8b04fe42fbb560a0d64cf3abca
- **260.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4abc3a6a68944182b42693802d66d0d5
- **260.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 94bd56f9942745b990567b3bf23dcf31
- **260.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5212; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 33a2b00605ce4cc49b3e1e4c5f71c314
- **260.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 88156694e7454b7cb62bf4affb28c965
- **260.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5216; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6f9113b6e2a0494bb371b362b45977da
- **261.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5801578d96ed40eaba82dc209b20cb85
- **261.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["s"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e51a35e61d08473da14871740d33fcf1
- **261.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05c7667da0e94cc1b03636ac497794d1
- **261.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5224; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a3b74c07b444437b831abb624c0808d
- **261.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0c2fb925a6be493cbaf37ec527b85441
- **261.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5228; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 80e742728c9c4624bcfca0942ab22532
- **261.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 557add6c69e24788a25ff2e643dc927b
- **261.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5232; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d643d8e73ed448dc80ee1eb2527f1c2c
- **261.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60bfdf41fb694c42993851e3c697245b
- **261.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5236; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f4d93c02666f4845b0ed1fb434a8e05d
- **262.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 53b5a44669b74b8ab4e0b2ccd2c9abba
- **262.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5240; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cefa3862e2244d3095210a309719ffe5
- **262.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 29603b71ecd94d2ba3cd65b80514c0bf
- **262.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5244; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["a"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: c451cafbb10c487f8d5adf71f481380f
- **262.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bc124ab8ba794811af1fa862d636fa26
- **262.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 128c8206c246477481d06d529791547e
- **262.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8548bc1dc4454984a96787447d35c834
- **262.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5252; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 264.0s; refs: 0ef8f24071974166a61137d76219b039, 26c9426dafdd4d62bf17254baa49f4a4, 2310bc187c17447eb5a6b44aea4db04c, +5 trace refs
- **262.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 44e848c1504443ee8ecce57cbbcfc7d1
- **262.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6ccaed8cb9a7474ba87bb33abb7c7bc6
- **264.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "release_at_end": false, "start_frame": 5292, "steps": [{"butto; refs: 6e17bc9d1c964374831150c773bb32a7
- **264.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ede208de1fbb44be95ca205ab95e2d5e
- **264.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 921, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 8b8a2989afb84d458e59fa0485be8367
- **264.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e52fee3d775f4747858b9e8775812acc
- **265.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: dd3055d2c10c4c3eb46ea7c624ea5b98
- **265.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5304; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 917, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 097adcde6e2f45eb86e89ae4feecc562
- **265.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ddd89110d32e486587deceec9356f4d1
- **265.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7148850332984542ad5582cda890f71c
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 913, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 462d02e830264a06b7cbd8eaeb36054d
- **266.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6e00bdf625d64896bcdbc1f3ee037165
- **266.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5320; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 170}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ed2819d723d45439815a4d91a85f056
- **266.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 900, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 71e9a99e29ec419995057f6668722260
- **267.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [878, 170], "release_at_end": false, "start_f; refs: 886b200a334b4a03bceaf9258c8ca6e6
- **267.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 897, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 0885134254824374bfb8a600848457e8
- **267.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 897, "y": 170}, {"buttons": [], "duration_m; visual=unclear; refs: 8cfe0f09061d48c396e1217021cc0e83
- **267.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 896, "y": 173}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9d0061e9f9342a5a549f6aa3a11b78c
- **268.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 895, "y": 174}, {"buttons": [], "duration_ms":; visual=unclear; refs: ab307e9b869f43f1b2cc398e36ad81c6
- **269.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5384; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; refs: f95c0fd1b08a411ab431cbe02192178d
- **269.40s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 625.0}; refs: d34bbff38ad24695bd01d57b102a5be0
- **269.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f447407c543a4831befc5e02bce962ca
- **269.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5388; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f34817603cc940ec8a7c14a701559512
- **269.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1c349f0dfb2a470a8e6750664221c1be
- **269.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5392; action={"params": {"button": "left", "x": 800, "y": 625}, "tool": "click"}; visual=unclear; repeated 23 times through 274.0s; refs: 2a02ae281c1e4ec692a83120586e3985, f30b276b114546b394a47760ed0c65f7, cef09e662aa84514981cd4de37d0d0fe, +20 trace refs
- **269.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c8605fe71aeb467ba2707126742adc4a
- **274.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5484; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 275.0s; refs: dda8b830eab24266b3f5b40516c6d1e1, 69db44f4977047fea2dcdb5c3ac1b6f8, 654802133330463ebbfced75e7ad69da
- **274.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 76e8cf300aa148d09c004b0129529f3e
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2f5144a20ead44efbaeeacffb6112314
- **275.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: deb8b9f5a7ec4d78bf76bf3d4f87ba4a
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; refs: 34dd7971c81b45c18c42cafe53c37400
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 276.6s; refs: 1bce1c864f684d38bab25fd14af1d294, 2ada56ae65034dc983cea5be97242587
- **277.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 625}, {"buttons": [], "duration_ms":; visual=unclear; refs: 39579687ec0b43cca0aefb19dcb6a5c9
- **277.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 625], "release_at_end": false, "start_f; refs: 08e6c36c7b1c4d39b73ea9682ddfe149
- **277.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6dec8aead1d74512a6f380523407e308
- **277.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 625}, {"buttons": [], "duration_m; visual=unclear; repeated 4 times through 278.8s; refs: 6d55a69fac3c47fa97e0f36977d69a86, ab11171fabfb40ce93acfae61dbba2de, 322961ea04994be0ad1e211ae1efe3c7, +1 trace refs
- **278.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 89c3f59ab91a45aa9a64cb547ea5cf4b
- **279.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: effe97c61ef7468cafe5d1447e77b27b
- **279.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["d"], "start_frame": 5588}; refs: fd4c1408f88843ea9a4a3bd34cb0f927
- **279.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5588; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3e665f552d6485ea4152f71201066c3
- **279.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 840d61e46f374241ae6baa91e6917c19
- **279.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 5a3c4ce813bc441686fe03c18500596e
- **279.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b7bd49aa04024f6b939c4e7356f94fd2
- **279.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5596; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2a7c5abae874200aee83444f383db46
- **280.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6779da3503304e37ba250e2b6c5884b0
- **280.00s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["d"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ae712621a6384b30be71fb5fa77ed182
- **280.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fa8dd40e1a64d839c9ab24565180dd1
- **280.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5604; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57abe61b37d04ff2901317c613dfebda
- **280.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a3cf639f99cf467ca3b2b3b54589997e
- **280.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5608; action={"params": {"x": 800, "y": 250}, "tool": "move"}; visual=unclear; repeated 19 times through 284.0s; refs: 801dd7ef9e804ef29977fa9d899bcdc7, 07b0e95cd8f74458b17a8eae0145d4fd, 6fccc64ff5664aacbc0e039fdad3dcfb, +16 trace refs
- **280.60s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 250.0}; refs: 23461d4bebe1447ebd6ff9a295e6193d
- **280.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c2f3c2481f014612b6b42352d7210a32
- **284.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 800, "y": 250}, {"buttons": [], "duration_m; visual=unclear; refs: 5b3a28ee6fc74da6bbb3d0ddb440b018
- **284.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [800, 250], "release_at_end": false, "start_f; refs: 284dc3960b434687aff15b6fe987b3bf
- **284.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebdfb61c6bc84d999e8fb2305021a7ec
- **285.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 250}, {"buttons": [], "duration_m; visual=unclear; refs: 029e72f9f6374177b06387c3d7710280
- **285.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5704; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 799, "y": 250}, {"buttons": [], "duration_m; visual=unclear; refs: b0d135fc7d734e929d315d8a41be18bc
- **286.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 20fb45b4d8b348db99423bea28348f0c
- **286.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5720; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 799, "y": 250}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 286.6s; refs: c09ec333df4b4a9dbec0cd0dff756caa, bd5f0998e23942f5a92dcc8bd9966c61
- **286.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dfecafdb3d8d420e90b19d5d43da9697
- **286.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0029e26fd1634c1daa0a3c114e560e44
- **286.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ffe7ebb7732548abb7bb20778e1d44cb
- **286.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5736; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 799, "y": 250}, {"buttons": [], "duration_m; visual=unclear; refs: d1b95154f526465199ba220851f83ba5
- **287.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 799, "y": 250}, {"buttons": [], "duration_ms":; visual=unclear; refs: 36058896cd6a47a7ac97bcf9d974e7d4
- **288.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 799, "y": 250}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 288.8s; refs: 43960a6b0b6d4684bd53b52e27200df6, 7fdea8a3e4d74a18bdd21df0e274e31b
- **288.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [799, 250], "release_at_end": false, "start_f; refs: a2f7da561b484fbf99585ae588bb72b3
- **289.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5784; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 1cbc8ff042df404095885f7d950b55a5
- **289.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f91209c675c140da842567a2f04d192b
- **289.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: af82601df92f4e2a8f132ebdf42e98ca
- **289.40s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5788; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6708c0560a1b47afbc2d97acac22ec9b
- **289.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cfe5fb440d14bd6a77a348d92e883d1
- **289.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5792; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 294.0s; refs: ad129924cb5a48a9b016e4d6bf797f4a, 3dafe5f8f53e4e4bb4d8d7c72000975c, 8c4a195824054ca6aac4c299f5f87b52, +20 trace refs
- **289.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fbb94e8528884cfab4bd44721f5c5b09
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 246}, {"buttons": [], "duration_ms":; visual=unclear; refs: b0a9baf599a1422695e76e77d6d2b9eb
- **294.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [804, 229], "release_at_end": false, "start_f; refs: 850d847e08864d1f95035c3c2dfe6907
- **294.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a651646ac662405d926f7f91424dc2e1
- **294.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 801, "y": 245}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9fef4240b59c4d999fe18eb9d024b751
- **295.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 815, "y": 216}, {"buttons": [], "duration_ms":; visual=unclear; refs: 043ac88e421e43429554eafe1e138a64
- **295.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 826, "y": 191}, {"buttons": [], "duration_ms":; visual=unclear; refs: de37411e2fe6473b8c8fc24d597212d1
- **295.80s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 190}, {"buttons": [], "duration_ms":; visual=unclear; refs: e524188bee7a406bbd88d371812271b1
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 838, "y": 190}, {"buttons": [], "duration_ms":; visual=unclear; refs: b7444bdbaf3c42148f6a5602cec84233
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 841, "y": 194}, {"buttons": [], "duration_ms":; visual=unclear; refs: 670ea22306fc4f289fd7c5d395a402f6
- **297.40s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 842, "y": 197}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a82851890d243288036ab9ae70903e7
- **297.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [846, 208], "release_at_end": false, "start_f; refs: abb29ebf994f43debf0b01bcb51c454c
- **298.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9c03584f34fa4527afa7482f5b290968
- **298.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 843, "y": 198}, {"buttons": [], "duration_m; visual=unclear; refs: 9551b90faa954123856474d80c3bd4d5
- **298.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f645555a90084918b7f33e405ec78f89
- **298.20s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 843, "y": 198}, {"buttons": [], "duration_m; visual=unclear; refs: 35af0944b1c64c2c84a4ec90569eb1fb
- **299.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ff31003076754c909631270eda723e14
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:asteroid_capitalist:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 847, "y": 198}, {"buttons": [], "duration_m; visual=unclear; refs: 453a89dc7952423c8f6f8b1986f7a1a7
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7e3e545745404d81b0ffa70114dea4d2
- **299.20s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5984; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 299.4s; refs: 513c8afb7eb44f9984d76e2d6c9c5d21, 9a86673ebd18417f97c76e18afce171c
- **299.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 5988}; refs: 73c9f00cbe564202b0605f63bdc69f65
- **299.40s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 0c8f88270ba743da85be27835c5101dd
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e28380c856ba49e89c183eb66ccb85db
- **299.60s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5992; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3fee3bcdb1634aa6b63207700a883766
- **299.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7077b76147354476a1a58595f1d3de8e
- **299.80s | G3** Final behaviour source=cpu; obs=gga-1:asteroid_capitalist:5996; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 8eb2d28f3b0f42bf8fdd90374d7c33f4
- **305.59s | G4** Inputs released during interruption; refs: 8320dcfec85d456883093d783a1d6d0f

### blarglike — lumine2-cpu_four_games_300_seed67_promptfix_02_r01_02_blarglike_blarglike

- **0.20s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:4; state="title"; refs: a06299e86c1d4525ab292249a7cfd6b6
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 24e8c0f1d30b450b87636f8867aff1c7
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 55064724d33a452aad14cf2cf33fa7c3
- **0.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:16; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: c6ebfa5303594b1398fe819b4dbcca8a
- **1.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 56ee59a082744fa68f1c00cb04f30cc4
- **1.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d63c5174a7dd40b991900dc676865b3d
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:20; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 1.4s; refs: e6d8955a9e4845eab47f413c293aab90, 56ffdd946c6b407b8c86d3bef10c4f1c, e62999e3edbc4c6e8abaa735a409ba70
- **1.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ee2bc625ec5547ffbeeaf0483541df4a
- **1.60s | G2** Lifecycle title->active; obs=gga-1:blarglike:32; state="active"; refs: b4277b5939364512a8dfbe665f227b82
- **1.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:32; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 4.4s; refs: 9c08cf3183d24ae484c1bda1a03ab030, 8bbbaadde38149238b5959612883cfaf, f65c4818a6e743629e6ce5161f695710, +5 trace refs
- **2.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f9f3a6c6dfa74788a84151d952b05056
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:96; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 2e05b5e3052840688acc096c535725df
- **5.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: bb9170a2914d4edda5381ef53574088f
- **5.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 369a2e69b87f4f9b97ae1bca8474225f
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e984ca224734d668eed079c6b047b3e
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e166b120a7244e0b9980e417413ccb91
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:104; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.4s; refs: cee086c4bd924fbebde45de10c415eef, 244735b923c548ec910a9457d1f3955e
- **5.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 09d5d095412646608eca8485509b32be
- **5.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b64afe5008304f0eafe0dc3b854a5165
- **5.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:112; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.8s; refs: 769e10d6c2e4412885dca4c3299d99e1, 7cf658e6c78c4d0e90c16980c67d247f
- **5.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 16128af9905b439d9b8971d428df1525
- **6.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:120; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 9.6s; refs: fc5b96b1dd174af7af30c156ea27216b, ebd17fe0e606467fb9c5f93518a2fa11, 1ba1aaca2f084a16b248b5e384e5fb27, +16 trace refs
- **6.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f3e6dc5402ab4fe2aa180b8837326fa3
- **9.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 11.8s; refs: ec81d92c23984a12854ed9289539bc61, 826e2d9feb294a59a5204ef56cb4c296, 3de7e51e82e943208f0f7599c21506a8, +3 trace refs
- **10.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ded2c1418cfc47d5a82a8ccd4b7d342c
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: 648470000cce49b2afad1b1b0a5f5cde
- **13.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: b873fc5a1daa4c3499230a3d2c5baeed
- **13.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 14.4s; refs: cd623791f05847668257b0a68250db21, 0ac81451fa774fd682501dc91f6ddd07, 18c9c74e461440a092517259de9c263f, +1 trace refs
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 428fa8cea8874a9d9e03c296b87be749
- **15.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 632ed55643954d21bfcbc389b7f0f8c8
- **15.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e8c956b775574d1a9692cddb419b8b14
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28577089cf0842438348927afadfad79
- **15.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b2299aa67be649cb9b824d601063a46c
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 19.6s; refs: 6d3cf23cd4bc41e7bd13c3b755fe7809, 1d78e4179fef4f37ae35d8e28df19ca2, c570f2bd55894bc787da9b8e5deb4f6d, +20 trace refs
- **15.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fada63c572f24b2fa7c95722322f92d2
- **19.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:396; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 20.2s; refs: 164063fb3fa54acba46b1f5e094462b4, a003320c8f014599838ee35ba45fda49
- **20.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 43cfae687d1c4daba884f025fd566a2e
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: abff8bca193c456fa427d8707e665507
- **21.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: cd03fd8986e3443197ac1cf2898856f7
- **21.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 22.0s; refs: 1fae1a9867fb4acb86cccfc07b4dfb83, 6c1ff744adcc450397f007aa4c3b2453
- **22.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2ecf95a2be6d493898fe6a8d8c0ff7db
- **22.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 39dc94252a0f426ab4856675a57b9438
- **22.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 14b0555ee5b1483f8442dbab81cba159
- **22.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: d10e0202b1cd4dda836293ef06c98c54
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b44ac1de69d4186856a0aa54ac24503
- **23.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6f3d3724e04245688ab8d339365c6906
- **23.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 800, "y": 500}, {"buttons": [], "durat; visual=unclear; refs: c0598b289aec4460a21eb6805e624c47
- **23.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 90359a33886c40138b606404a1d47972
- **23.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9834c4defb5e45fab39cbb422afe2a37
- **23.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: cba56ee39e334ec0bcd190bc13f3c638
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e41ebc7c66db4516a2976f29f089884d
- **24.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:480; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; refs: fb83ef5bf54545df973a526df80b4700
- **24.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:488; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37494f38afd248cd9f11a9aea6c85d2e
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: d75c9c37edd84a7d8387a3e3fc930060
- **25.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aa67845844bb43e3a15a4cf082049428
- **25.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c9a40074123147b183baca7ee2ef8475
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 31adb475a63e4f5e9551e7f154abab8e
- **25.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 977c14aa00b142138ab3c0a7836911d7
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 26.8s; refs: 051a9301703f4c46b6df744d0c6dc588, 60674ba599b14719a52e260ba44f7810, 0ac4d5a492f94a839d4eefd7da536da9, +6 trace refs
- **25.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b8aeb63310d24958b8d5bf16988bcb64
- **27.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:540; state="success"; refs: 3f949097f3ca44e68f3109c434299bb5
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b51fee9e14be4bf18928bb0f38d6fede
- **27.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: eb60d49eed6944e98f51d1bb1991f332
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.0s; refs: cf7f1f7a41a14259ba3b0bba8cf2507d, dafad29f365947f482289b13a9de4a5e, 688a09399e0b475482a8ec003cddca2a, +2 trace refs
- **28.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 950e94f430a64dcdbdc44d3e4f109334
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 29.4s; refs: 99c7d8038ac6405fbc0fad52edaf730d, a9f8edd9792843598a2d647f2f324c9d, 45e093041df0451ab97e95a7392b77ed, +1 trace refs
- **28.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c8ca6fdd045d4e788a1b02e9ea3bd750
- **28.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:572; state="active"; refs: 4d085d149b1a47fda17d6eced7912e19
- **30.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 31.0s; refs: 4e78af6111a244e182b20f79007e094f, 6354b72c6a324231a6458b7f27457432
- **31.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [800, 500], "release_at_end": false, "start_f; refs: 57b2938d369d47fe87f189e27740588f
- **31.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d502a9c6f5fd49e58c4e24fc749773fb
- **31.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 800, "y": 500}, {"buttons": [], "durat; visual=unclear; refs: 37592da5773d4df8915913dec98b45c8
- **32.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 647486abcda14504bd90bd7f26047c64
- **32.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 2f142871cff7489189df16740149b112
- **32.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "s"], "x": 800, "y": 500}, {"buttons": [], "durat; visual=unclear; refs: f3a9c90965054708b00488396e97d911
- **32.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 619c1b8f0505481a90f72241270016fd
- **33.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: efe681bc65a14021b21174cfbb7b6291
- **33.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 800, "y": 500}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 33.6s; refs: 055a1e7ccdc34daa89f86e122cad4417, 19d63e8df06d480c946afe1888adc0d9
- **33.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2ca5bdbbbb864a07930ad3f2b30ba8ef
- **33.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 64ab7282830f43a5b5f659833a886bbb
- **33.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be66d9962c684857b2992c3e28c5d094
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:676; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: c8b56238bef740e98a07f8dea1b8b59e
- **34.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 08fe34e4c5b940db87e3d74109d60001
- **34.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 56e5e233a84d47b6a41416fa7356f838
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 828b5cdfbf0f4caa82dad6759a37d313
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a6535bf0da2c48049377340bd4946adf
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:684; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 38.6s; refs: ecde685834c541cc8cd69c5b4ee9860f, 0535c771978942eb856b704135b5a6a2, d5b2ca3bfe7945688db5f8a2f572fc1d, +20 trace refs
- **34.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 884c8e1cdbbe40259169d6e8247bc215
- **38.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0a6d873aefbb46d1baaa95bae846fdb7
- **39.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 58f54a7e6c5848f8b08c5081e6b3114a
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 788, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6930f32fdf46492d8b9d814ff8de3e98
- **39.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:792; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3d7cf7fc607a4d3c9018dfe51d991bf3
- **40.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 42.8s; refs: 9358e5b2f8ab473a8b86ade277c667e3, 8a54c3ad84c943eea132626efb4377d1, 3de25559f3724e448419ce5f43fe4842, +5 trace refs
- **43.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:872; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0111450a05854ee59b64ae9812fc8a12
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:876; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 48.6s; refs: a82b71b94f3f485ba083deb14d5c2883, 5c0f7a498bb248b6ad0833f4d34e1d20, 44245de2f2e84e57b5dfc0e36c3011fe, +22 trace refs
- **44.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 416f91c20d594bdda26c0fc172c2cb6c
- **44.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0bd45d8b715146a3bba9ee11f6e718f4
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 750, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: b594cab61c1b4daa87762c6382a78e61
- **49.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 285562ec6ce64a1daa85c5dd32e27a8c
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r"], "x": 720, "y": 486}, {"buttons": [], "duration_m; visual=unclear; refs: 5e251e030e2043228cbb378e6d0663be
- **50.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["r"], "mouse_endpoint": [720, 482], "release_at_end": false, "start_f; refs: 7d720a28de3b4149b286d4b6a562814b
- **50.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 52.6s; refs: 2a13b1174c1440e389f32ab7a0abbf23, 5ab2350396dc43e2b37b438d4bb14f22, 26c229a014e34e0b8a7443140969e914, +3 trace refs
- **53.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1060; action={"params": {"dy": -1, "x": 720, "y": 486}, "tool": "scroll"}; visual=unclear; refs: 698cddde0483424e8eb3790eef8014f1
- **53.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [720, 486], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: d62a41815d7b4dcbba47477408baa373
- **53.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7bab563f18874b98b4f017b5fc835e44
- **53.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: de7ecc04faec49099d1c82c568b219e4
- **53.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 875a9caa210e4918887448d8a885a46b
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 241c6899d2a24211a69c4c7cfbd2d61a
- **54.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 71b88f3269434879967a9c241988c053
- **54.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a167a91b4a8c451ba6d448f90b21195d
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b2b003d6e5f94c90bcc208e9b44ee09a
- **54.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff37cb5e98c44e779065ae243e26186d
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 55.8s; refs: 0e84a51682304fc1a25192385b894c96, d51e4d9466fb454c8ff75e417d04b061, 9de966c1eb344a84bd875df2baead2b0, +6 trace refs
- **54.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a534b07deb2b4443b91758aabfa3b82a
- **56.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1120; state="success"; refs: 89dd5c5bba5f4f60a816fe030fda31c3
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: f41a7c0c5cbe463baeafe2f4bb160ce4
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1124; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 60.8s; refs: 4f751ecb1f664e8680469b3da0eecbc2, 45fa87d7fa8049f0b62ac53bda124ae8, 125db5a5433a4beb863305e28d4f98de, +21 trace refs
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 720, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 63.4s; refs: 4ca9a212398b4c8dbc681e5b27a41c98, dadd6bf3ad454915b1d19db5ba505ebf, c4bb20ed9e0a4bef849a58e7ba4efde1, +4 trace refs
- **61.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 77b6b370ecca45f3871ff565f09c5d55
- **64.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 512}, {"buttons": [], "duration_ms":; visual=unclear; refs: 171b7dc2aa964561a29cd63306c7e95c
- **64.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 623, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08dee11eee654412a4127f51323e23ff
- **64.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 623, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 69.8s; refs: 10e7d7b4531b41689d0547e6a3b13216, e3e009c3a8cd4e6b93adcb9b57745693, ec7d7a3faa584b1f883413f707a17bf0, +9 trace refs
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 623, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59f34b16f8c54b8c82fc545055511d65
- **70.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [623, 519], "release_at_end": false, "sta; refs: a044e40627914861923d8969330e0e33
- **71.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3e661ad7b4734a18b36b9d19ec2b1245
- **71.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1420; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 623, "y": 519}, {"buttons": ["right"], ; visual=unclear; refs: bc65d95995a14577b1f7e7ecfc00d38b
- **71.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a78d04124554aceadf9422015f6420a
- **71.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 616, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7e748a22e79541ccbe1af1b6a3fbd8ae
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 522, "y": 565}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7a95d95583824a40834483227b099b19
- **72.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 422, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: 197e62bebe4d469187157ebf6c41e44d
- **73.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 436, "y": 587}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2258cf53a00f4bb8a222f515916c9b80
- **73.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [506, 570], "release_at_end": false, "star; refs: 4e40c344406748e280a920afb6e1b528
- **73.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1464; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: 606592e2eb4e442899753c009c0c6714
- **73.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1472; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 583}, {"buttons": [], "duration_ms":; visual=unclear; refs: 90cd655ea68f487d845e927a4c70fa15
- **74.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 437, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 76.2s; refs: 10277d26060f40b6866edcb094abc260, 9f38c47645364bddb736801cda453709, 36b3cb7340c049abaa17f78cd499794f, +2 trace refs
- **76.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 422, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 70eeea9449604f68a7a2a58dc995417a
- **77.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3ba10b315374488ab5d5a193a99ded9
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 81.8s; refs: 03328b50891b41388319ff20ef224eef, 9d3a5a493d464528b15b2694ede23b78, 281237cfa39445f2b5fd1bca74d08b2c, +9 trace refs
- **82.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5c2c2d6eb516410bb17d8073ad5129d9
- **82.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["r"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: c6fdb92a256a445aaf5616ef64218bbc
- **82.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1656; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["r"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 98bdfc82b16945128fff286673382b0c
- **83.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1664; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 22 times through 92.4s; refs: ed71551aaff14283a78a41bc1f5bc405, 4be89a6223f44944b2b605ccccc1b853, e1e4c2f1c0c84c618a1c76a642aa2009, +19 trace refs
- **83.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1672; state="uncertain"; refs: 028c0803e45745dfab50157b8af8d4a3
- **87.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1752; state="active"; refs: ee2f57110fff4c10ba562dcfc4ddbc95
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1856; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 0ad5fd50be034c2f820996b5d5e05946
- **93.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b0d54793eb8942889e2a6920b557ccbc
- **93.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b361e231d4bf4f0fa76b570a1ff5f77a
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1860; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8fc284162e9d46e39beb964bdc72f61e
- **93.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cbef74cccdfe46e181bb424c04a2b105
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1864; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 97.6s; refs: 4251df4dd23747158719eb7cd50ad5f0, 1928e4b5740842669baebd7acb158736, 9749c21d46b048c5bf50af7e1af372d8, +20 trace refs
- **93.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d43c12d679e14da7baed46151277765c
- **97.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82b0abdfe44f4c7babd5014c8b8d5cd8
- **98.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ec828795605741c5bf8360505c70d41f
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 1ac7b8d584e74428a5f4c4173aa397c3
- **99.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 29502a4de4de44009740cefe96891526
- **99.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:1996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 269ccaa784e64acc95cf412d55d169cf
- **100.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 102.6s; refs: fc91b808728d43c9bfed6580f3437e25, 6769a842dc5c4c5385d8e957403ded72, 0f22ebd2ee9a46cfb4495b47434e2ef7, +4 trace refs
- **103.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2060; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 799f1abe95974b919b50f1dd118aaf29
- **103.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: bb1a13d77946466d8f2dbc875d974762
- **103.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9522d96ccd3c4423a5d94cc238027155
- **103.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b89dbfb1784c4f06896f148e005d91c9
- **103.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5e289fe61392429882e3ccaaa12d3980
- **103.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2068; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 107.8s; refs: 2ca8bc334eef4958b37ce6d6d4819619, cc0beda0a9734413be78d72d95a8191a, b24534f7baf54f528b48d448fc94dd76, +20 trace refs
- **103.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 70ec77c58d6f4552bc84b48c60732fa6
- **108.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 11 times through 112.8s; refs: e914c0a4911f4055938baa53a40905d8, 17ed4ed23e2048ada2b3c7e4aa99f6ef, 40403e2a8769448582d44a27c8270d1d, +8 trace refs
- **108.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3a16171e1a8e4f7d947d6225a6d1de06
- **113.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2264; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 32f40b0bfd7f4c5a8b81757c76fff222
- **113.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7568406c7349449fbd9fc126cbc18331
- **113.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d7109e48f213422d801aace8150e4b1c
- **113.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dbe0db21742147469d2a6d185c472a75
- **113.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a194c555ab8741a2b0a6b364d64f3a5d
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2272; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 115.8s; refs: fbf83963b4f740ca82b7741d3f794ea6, 884622cff7b94647808bf07ab583400e, d9c15632f8c94078839ab066eb7c85b1, +9 trace refs
- **113.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 78098974c1dc4c4ea11fcd9a72b20b6e
- **116.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:2320; state="success"; refs: abbdc0782c74451f82683aa9cce5e5d9
- **116.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2320; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: e97f3bd9326f40208414ac1f17d9ab08
- **116.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dccc3b4ab43f4d73a5ae2c03c90b3d08
- **116.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2324; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 117.0s; refs: b7d4eb411bbc4f9896e47d9f1e944f0e, deb94eebdd324e47819ecc2ad0d0e50d, baffc685abab42a4bc5a6e4cb317d351, +2 trace refs
- **117.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2344; state="uncertain"; refs: 29a249b3b0ea41349a901024c94de4dd
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 119.8s; refs: e671724198554badbde923c4397096a8, 7bee0afe518944218bb75613fb986e80, 7ff2551cfab9475bb42ae86c6d5e50c5, +3 trace refs
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9b201202134e44d6baaed5757b65789d
- **120.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 601ef6f4bb594386ac072036a7136b0e
- **120.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 1d78e374da0a4b8fb7611ffedfbd4999
- **120.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:2412; state="active"; refs: be32088bc9294882820df56509a3dd4c
- **121.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: f49d154fb9274d80889e66d558b82909
- **121.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; repeated 8 times through 124.8s; refs: 8a5bbf1736c74cb19f9268c05658ce5e, 078e65431f1c4aee86876dc5da1f5ffe, 5733c1a4358d4185a8b478d97b3b4c04, +5 trace refs
- **121.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3dda80a661bc4464b6b127962b07a10b
- **122.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4b6d8716431049eaa70191f6dda02d25
- **122.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 30448fae758745cebf83a013b45b8046
- **123.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 674fd8f202e54503aad3babb6e58011c
- **123.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3081dd6b71524f17bdaa06d5cc36bfe2
- **123.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1987c9e38aee4f659bbefa2f7db745f8
- **123.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f1598dc237594b2790913e2031772151
- **124.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8ac5a134799048549d1aed0d93975b1c
- **124.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f92461550fef4b85aa82be4d82ec356b
- **124.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ef7276ec787d40379065ab2529863f17
- **125.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7fc2af9fa4514c08b702d519ac566f3a
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 125.4s; refs: a505ce56fcc94c95a670dbac5f5d0891, 6de431a6aa5343fbbe9db131f9902e4a
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2516; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: f5ae21eb95fa4c8aa30b6421502ab42f
- **126.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a535a31dc9aa4a1e846b7b9c62cfe460
- **126.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7b44c46c44264ea3a59a3088039cd6bb
- **126.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7537eda2df746af94ff72bd49ee601f
- **126.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92661d1ef62b49f4bf80ded0d3f8a11d
- **126.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2524; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 130.6s; refs: bb6a67889b234b4cbd948eb42e1a3467, e15104ac7d13425f8dccae4ceb07f6ca, 68c9e0f4338041e4bedd8946798ada12, +20 trace refs
- **126.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 24da3c4e22e3400195f8e7c6d5f78a58
- **130.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2616; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 132.4s; refs: 3415622a134d4b429be9a00152cf3a8f, 8661ffc439634ab199cf97cb51722a8e, e150ae690d784643bdc19c58c2ac2306, +2 trace refs
- **131.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cc47e6dcc1334fa8b22c2fcccaf15dff
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 134.2s; refs: 436a8853b81a4b48bf0b13a42d8dba1f, d1f68b2f2a864b2eba913676189f1788
- **134.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 46beccdc72684a76bc082f7daa03343d
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 65049370fcd5446f8b2d82abbe294a29
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 135.4s; refs: 368d849b0edf4ebcb254ac989131b96b, 881f6397e15c4befb65c12e8ac1b6c8c
- **135.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2716; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: f93e1c89e8b143dcb3d00bd478131436
- **136.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1119b9a475e64ed88c58d245154293c8
- **136.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 47a92b94d5674979ae684550380554dc
- **136.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 777618c1f9624469b87273600c9fb268
- **136.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69f253f9eb5243258a470869dbfb5a7d
- **136.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 140.6s; refs: 4bdd1f71c0754996bd23fbd6816ce835, 66cc583e8f4a4e4e9bda4516cb75a03d, 0fe317ac49774b8ca6c7d404051b9bc6, +20 trace refs
- **136.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bc653b56bf1748d0a9f552137687957f
- **140.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 145.4s; refs: 9cd1a251c31b4492a5717c0714b94ba5, cda6c06f31ec439bb8cf4587c85e2217, 072b8b9eb60641df80ab84e814adbdc8, +7 trace refs
- **141.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e35355dfb670453596a1f8c115c8509f
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2916; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 5ce5316706e347fcb4856066fc76a635
- **146.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aa3f89918728469d8503da9c7af94e9a
- **146.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 427b4fb6595c41098863735d91f3c1e0
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 54a0415e85d04950bb8ab488ed7b17e5
- **146.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 019b8c5f62d94fe3a93d111f79d08a31
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2924; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 148.4s; refs: 8917fd4105154a89bec1056c102ed302, 74a111491cbd44dfa83c5016e83b4268, edbaebee385d4d9785e40e4181512a0e, +9 trace refs
- **146.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5538c6948de04c3f9ef0056a0cf70d47
- **148.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:2972; state="success"; refs: 660c4aedcc34475087a9aba53821f051
- **148.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2972; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7b42a12b2a7e4f47990cb3579b7125d9
- **148.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: ad44c64d98f7429e99c4d1fd554b79f9
- **148.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:2976; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 149.6s; refs: 57ead978ff294655890ef9d7f94743c8, a9c6600906a64c9797a8a62ccd5791ae, f39a2c841d804f3b9d40c50cd2025d1b, +2 trace refs
- **149.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:2996; state="uncertain"; refs: e2da2619cd514306830612d330984db5
- **149.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:2996; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 150.6s; refs: 6db7e3468ec84fa48df502da3748e94f, 45c4a007b3974ac8965e79a9c661052f, e2bd07a0fca94ae7a6f45a94543ea3a2
- **150.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7100feea287d47d4b62b0db4ea2b89fb
- **150.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3004; state="active"; refs: 8e904dde2aa448ba885cc05757d5fc92
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 153.6s; refs: 9efc0d4310d047a19310bd73520503ef, 718efce3ca364daa8f755729aee0f8e3, e217c158159b4fdd819d1aed4e51b01f, +3 trace refs
- **152.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 18955cd157df416b882c472ce1e70974
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 26a4093b01fd4fefb977789e7017c355
- **154.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 87b13360936e438689183245ed981bf8
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: ab979ec1670c4942970510926ecbaea1
- **155.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 64b7a13ecd75488ea81aaa1e473c3d69
- **155.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3779acb746ad40228e76fc4ca5752b5d
- **155.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3108; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 1d3fb8ec45e64befa0e72fa2de1ffc18
- **155.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: aa5d761818fe435d90166b4fbec4989c
- **155.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3112; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 6439fa56616e4d6f96833b0aa4bf9313
- **155.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 15a08f9df4414808985fc0fe2ee22483
- **155.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 147619be3f0e43d9bddf2c05771a3637
- **155.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 25254de441264f928daa090bb41ea28a
- **156.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 045d420fc286464a9bcc9db804674a5c
- **156.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3120; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 160.4s; refs: d0bc09bbcfa6455d8b0c7ce8bc5015e0, ce65efd945384258b29c497d50ddd484, 79dca90246094701aff9ead50b0e894e, +20 trace refs
- **156.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 43d92bf407f2470493e62aff2c5c9953
- **160.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 37537a3d5c804382b4796bda16913563
- **161.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: a06f0a00a6a743dfa9a900470e6fd2be
- **161.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6dc5c6454ab4f9084d9407b90bc5869
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 162.2s; refs: b6e97dc5e570486fa44ddc9596c0a4dd, e62baee5e9a64e19906c9376f21da04d, 9ff78e59effb41f6ab334e96deb0f835
- **162.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 67af671f943944eabc57f92275bad813
- **162.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be7db49cb5bf470a951738ce7be7f9ca
- **162.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 162.8s; refs: 51b8c8380464440698b35eff2bdd9ab3, 266a74d1596548ee8c92dd89bfb685f2
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: c459c76d941f489e933a45d97175ff11
- **163.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 495c4ef44a3f42d1896700c5b87df218
- **164.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b68cf08367e449d49a835e6ab299610e
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: f4d1672b864f41f498e7d5734a3a2a00
- **164.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9cb40ecbbe4d4cf6832792a2af2662e1
- **164.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 62ea8678cde74926ac35c6f58a342865
- **164.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3292; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 548adfcc383243308163ab327df63cb0
- **165.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9b4f82cc595c41e2a9f8acab26920c46
- **165.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3312; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 63e6b54e06b549ebb45314b9cc00b42a
- **165.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6b3cdea5de44490ca49952b912872acf
- **165.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 947d0d4fedef479c81c1bb9bfee1c8ea
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2890fbe0426647f797992418ce7a97a0
- **166.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9de9f441a8bd4a6087879074cb36bcc3
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3320; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 170.4s; refs: 7dbfdbf9a0c74ad3bdbb2d2e31489b29, f318e51d63524f6db5b85d242f876b37, 2f67a391e11a4e21be7e442283b5c109, +20 trace refs
- **166.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e05af61c61bf4c439759d393bd9a6b23
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 175.4s; refs: 5616a962a90b4aac83ab33bd48fd0bf9, a8f1512e60b24de3a66b56296aef826b, 127a28e01fef418ab89e29548916d463, +10 trace refs
- **171.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a915449d80194c3d8db14c2c0040b18a
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3516; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: d82cac7a8da048d196576b73e36669b9
- **176.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 50bd6aad94d94d5cb57af15c784fb773
- **176.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4cde2bb59e314ade93f7da5e3eb476a2
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 169c72d2ba8e421b9973125aeaf001fb
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cad3f9af46e64a9485285065d6d69dc6
- **176.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3524; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 177.4s; refs: 1e46802c32d2487dac72184e5286ab28, b893f95d6e7048dcbb9126ba56f24b55, 626c9e3ba5884143bc8880ec090379fa, +4 trace refs
- **176.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 11219617e8aa479299596cbe287dcb99
- **177.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:3552; state="success"; refs: 2e5f734088524137a4d25e14b1d4b56f
- **177.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3552; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 71f0534bab27414b90741dba6ed8d559
- **177.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7ae69f822cc147a9a16c2f46b61666e9
- **177.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3556; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 178.6s; refs: 710e2d980e3d47e795e6cccc7418ad1d, be6bfe114e1c4c5195414471d610902c, a78a910f08ec490a848919996f3da661, +2 trace refs
- **178.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:3576; state="uncertain"; refs: d0e26e4fde9445d78ec7f5f9c9f16704
- **178.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 180.8s; refs: d29aa51faefb47e9a76cae4400b989d7, 31e739fd99f546b29d79eb197ec60da1, 88beeec333874cdcb535424eabb7d74c, +3 trace refs
- **179.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: a842fe2759af449e87de5e47df636978
- **179.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:3584; state="active"; refs: a254215018664a6696fc19b14cd7ae3d
- **181.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 182.2s; refs: 80a6b1233a314bc39495f1dd8d6c02e0, 0d1d06d8d8f942b7ae742b661e122f85
- **182.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 63aacfdb1a774d32b3a5c35c6090e298
- **182.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 183.8s; refs: 612c5e12085d481889fb20e33787c650, 23ba057f8fa846e891b86aeb272f8c48, dd794fc4089f4094953944082d7c5384, +1 trace refs
- **184.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3684; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 26884b989fda4cebaf27359bf8828583
- **184.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 85ea91ca40024a028d3deba13027c7f1
- **184.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 52ac17c2236d4a74b86474ea35b85059
- **184.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86f8dad9f3324c4a9c47ffcbf34fd4b5
- **184.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4a9829e23e3540108be6999db4204ffb
- **184.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3692; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 189.0s; refs: 022e9df47eae4fa6b359eb028db651a4, 211a0faf6b684f7abf11675b70bb9f0f, 79678f3aef8c49d4ba0605fc0eb6e7dd, +20 trace refs
- **184.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c772827a6cfd4c99a6fba31a5b036194
- **189.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 193.4s; refs: 798c7e1851b6413c8f07fc8e6e803671, ec8a9106ef704187828a541433f48246, 305b9459005b4c4186e6e4eaaa3a6223, +7 trace refs
- **189.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 043b9174510149c996b10464e1a5ec5c
- **194.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f1cdb0998474c45b94e32097a2c7a63
- **194.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: 887bfa2c346b472e96d64784e1e31c55
- **194.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3888; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: f287df07e7f14c52ad41ccf6ec6fb842
- **194.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b6a60b073d114426a10f992d84dcc988
- **194.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eba15280dbc748afa33505573e0f30fd
- **194.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 550db03dbe8445f2b7b1cf31eafb1569
- **194.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3954e738db034fed8ea979cf7f7d66ef
- **194.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:3896; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 199.2s; refs: 272657f85bbc458f9f0bf0249287bfc6, b1bf637834944f799810c10bc89af970, cfad6cc174bf47bf878f2be7adaaa753, +20 trace refs
- **195.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 159a6cc9e380408499112db48e8ef10f
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 199.8s; refs: e850ca2910094163a390b4e94beb6509, 9c48cb933011445e810e2c242c1cdedb
- **199.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e721c9a95ba146eaa92709f8d1cb3114
- **200.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4012; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: b8525f6d92824160ac928b636f0fbabe
- **200.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [410, 579], "release_at_end": false, "start_f; refs: f326445a718246d1b4177e3faf4aaa0f
- **201.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: d009db1ef73c4d9aa248a36ffca1f352
- **201.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 94e253104d5c422dbd484a0bd32e35c2
- **201.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e34ea3198dd842ae82510a0d2ddd46d1
- **201.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4028; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: d404e94ca9984e0c82951869116b7f1f
- **202.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 579}, {"buttons": [], "duration_ms":; visual=unclear; refs: cedfd193ce5444ca926546c6283741d2
- **202.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5f98ed1e6efc4551b0c597114683eaf1
- **202.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: 223766136d3c45328296d215ee0fee1e
- **203.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 49081adce630489fba46d284e93e1408
- **203.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 68be48e9ccbc4acba2876bf4ecc19bc8
- **203.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 410, "y": 579}, {"buttons": [], "duration_m; visual=unclear; refs: d27c4084256e46ff86965a39fe952368
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a92bcf477b04bf59003aec403f0d1ef
- **204.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 389, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3e3b3f6881f7486ea5e47e4921b900d9
- **204.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4092; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 278, "y": 552}, {"buttons": [], "duration_ms":; visual=unclear; refs: cf36f01d2dc043d9980ba33d6fdcf782
- **204.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4096; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 206.8s; refs: cbbf78fa8fb948b6bf38306abdf0f082, e1278951dfb646f49ded20f865505e2d, 315c36e4c49e4b9197dae7e2afd86688, +8 trace refs
- **205.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 731e8f93759c4ab8a425b8cfb34016de
- **205.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 851d177a557f41cd9d94a330cefaf03c
- **207.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:4140; state="success"; refs: 5921173fed6a430188811334f57d60e7
- **207.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4140; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: da93b1b702404d6b9f5564be1ad59050
- **207.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 023f0c51e3174f0da7ce427994911b0c
- **207.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4144; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 208.0s; refs: 0b38e3a82d3e41968cb99d469500de7f, 7f9246999e50430bb721cf73fb543ca1, d85ebd95f49f47b6a404b25c7c0b948b, +2 trace refs
- **208.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:4164; state="uncertain"; refs: 903c9def50f24849a315fba59ac12c33
- **208.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4172; state="active"; refs: 82304ecec8c74ef098b86ae54247936d
- **209.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 471}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 6d953930e9b84bc0ab6fdb77d0f56dea
- **209.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 3b3a0e1a534a484981b7b1e3152d062b
- **209.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 481}, {"buttons": [], "duration_ms": ; visual=unclear; refs: c54d00f4f2c240cb8c1c8f171a0d9f60
- **210.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 484}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 28e049ec18904dc6a3913f6d91e52746
- **210.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 484}, {"buttons": [], "duration_ms": ; visual=unclear; refs: f8f10eab2fe54b2cada928fc23feacbc
- **211.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 484}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 1f1cbfa09c7e44998a17170e924279ee
- **211.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [35, 484], "release_at_end": false, "start_fr; refs: 723c33bca8ab494fbdc7d579e6f001c3
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 35, "y": 484}, {"buttons": [], "duration_ms; visual=unclear; refs: 728b8718eca44f6a8985689f43e3f870
- **212.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 0d998b78c42a4ff4ba964d07b41100ca
- **212.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 35, "y": 484}, {"buttons": [], "duration_ms; visual=unclear; refs: 8369dba27d714fafb728c15b405ed36f
- **212.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07d1905d0d1640a2bfd72119a6590907
- **212.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4248; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 484}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 213.2s; refs: 1549bc76d88e42f79385691e1338f4e3, 278bfe72c23140c1aab05dc71c1269f2, 7dc1dd1532b046fc98ffcebf2cf139a2
- **213.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4272; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: d5a4a1dfeb3a4daf88b0b70b244d35ce
- **213.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9363face5321485482b477fd7e0e493a
- **213.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 587631382f98427596ab056bacf1f6b5
- **213.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20ae11cdc9a44ebd86076c50a98a0d45
- **214.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 16ba3c417fcb4af3945cb5328c4033c4
- **214.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4280; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 218.4s; refs: ce7d2cecee5145ceb34596f522a63816, 0b577969cd524285910abe4ec866081c, 4cd39c3a67f248b294c3b6a36e718d6b, +20 trace refs
- **214.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0c347cd51f5842b4a3aa0e0cc9983114
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 35, "y": 484}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 220.6s; refs: e6d91706963e4114bfd14f820d1e90fd, 4b46962059a94b0eac6810f8e366d9a0, 5da372462e264ed7936217908f070490, +3 trace refs
- **219.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 036551d71b4c44c1ac1374d6825527ee
- **221.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 28, "y": 488}, {"buttons": [], "duration_ms": ; visual=unclear; refs: de683af5c6cb471bbc3ec31885741faa
- **221.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 99c14070d77a44af8f06efa6e89fbbf0
- **221.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; refs: ba13ab70fbbd487b90d4aab775edcba6
- **222.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; repeated 2 times through 223.6s; refs: 1aacf16939fc4a86a1eda46c051d9494, 52502bf5b1244cb384f478c09b70269b
- **223.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [14, 495], "release_at_end": false, "start_fr; refs: 71de28b4b9644d55899b8e91427d930f
- **223.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5f44689d88fe48239e2d5cdf8f2861eb
- **223.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef7836d96f804de18256cf217fc66125
- **223.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4476; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: d605abe4223546e9a57aad740cc70bb5
- **224.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 47de8d5893be4f789a15871ee2dad24c
- **224.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c8da2ac1bb7442838ee2a558dd275797
- **224.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6e921276e6254cb2baf69a097fea2c0f
- **224.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: de7c3ca645604b33bc84341d868f8306
- **224.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4484; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 228.6s; refs: 6ee825db3cfd4cc68692938bb1a9cc5c, 6fc51509224c4d5f8a8ff628504133ff, 6e4d3029e3c142f896cbbf5ca7c3e4d6, +20 trace refs
- **224.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a6e5ec63498c42789562a663961c2a02
- **228.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; repeated 10 times through 233.4s; refs: f2b268a41c0b46d19e4d8da719563d3d, d69facc753cf4241b7546b328de1770d, 836677213a2344a8873cc950062ebf08, +7 trace refs
- **229.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [14, 495], "release_at_end": false, "start_fr; refs: d43923c3c1d44eaa81a75691f64fea0d
- **229.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f46239f0d57a4f82a5bbe7aad27c9dac
- **229.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: e120e93d9df1478e9a746a0cfd66e87a
- **229.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5a7998ad31304e2b9df68778fa587c2c
- **230.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a2fafdf0640f46d1a2bd482417d63c93
- **230.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0c02cd42f6844db7a65b99f67a167a04
- **231.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 54b0a7155e0c40c4907ef7269a5c2bed
- **231.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d145bb317881485f8d682d43528aa12a
- **233.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 5d08dd3d613744c2b42ed31038fbb82a
- **233.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d5a88e41ede7466c91057f9b9f01dd1d
- **233.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4672; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; refs: b90360e3518949618521f4dcb30856e8
- **234.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4680; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: cb6ddfbffebd4f128a994e08af53040d
- **234.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 689e09194a5a418fb6fb51d8ee61749a
- **234.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f85250b1610c46ab8ce37a1a92bdbebe
- **234.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4684; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ba142ddef3c4738b86882c251756847
- **234.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 340130e5558f430e8d16c2af88233b58
- **234.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4688; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 235.6s; refs: d9fefad0849840458883b7c7501ba0ca, eacc028623f04652adc058caf6b45f32, bda1120d40ef426597aafb26d732f19d, +4 trace refs
- **234.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3bda4b3ad9974edb96921b79a1bbddce
- **235.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:4716; state="success"; refs: df5a18ae00944323884cbf5c0855fa48
- **235.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4716; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: feeb7c2bfeab41eb9d1dde88488542fb
- **236.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b98e18d01a104129b38aff5f88b8b9a1
- **236.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4720; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 236.8s; refs: e570addccd8f4cb6a5876f73f6991f65, 2c36b492f3ff4c19a6a05d0ea476c846, 4a7429604d294337b3889991db532ccb, +2 trace refs
- **237.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:4740; state="uncertain"; refs: d681350da93c44e69a411414a34c3deb
- **237.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 6 times through 239.0s; refs: 536c14336d9d403fbecbac1693f5e76d, c31ca85dc5a04cadb11b9b5094fc7334, da7106f98204428cb3d5219d28091ea2, +3 trace refs
- **237.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 657b2682608347c18609004f6e32ad52
- **240.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; refs: 747ac3f9c81448c4badf842faa875f90
- **240.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [14, 495], "release_at_end": false, "start_fr; refs: 4c6e48827fed4a9bbf66bbb6398d94a4
- **240.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:4812; state="active"; refs: 3b0487bb4b3d493fa37fb6f7c7b6810e
- **240.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; refs: a3edfde189cf4faea96241fd83b7a261
- **241.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; repeated 3 times through 241.8s; refs: 6f33cb1a65634fb5936fb041f15dc6a0, 359393c669544b899a3d870b15e2697f, 9d4d97fc21c8407f979896aececa62f4
- **242.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 14, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 0401d980a5e94e3aa30ed8356f3464a8
- **242.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [14, 495], "release_at_end": false, "start_fr; refs: d210039207f84cd0a75fdfcc0d873192
- **242.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; refs: 507a3051f858444ab9bf242f52124e5f
- **243.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 14, "y": 495}, {"buttons": [], "duration_ms; visual=unclear; refs: 94e36005afc44072aa7caa46af39e2c5
- **243.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 18, "y": 495}, {"buttons": [], "duration_ms": ; visual=unclear; refs: 3a3163fc243a43729778c6fa6dcab1c3
- **243.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 4, "y": 495}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 48ca7397ee4743fc8472cb6bd912483b
- **244.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 466}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 5865049489a64b0fa5f9d67141c83396
- **244.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 24c955d225c247178da4c157d45dde4a
- **245.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:4904; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": ["left"], "dur; visual=unclear; refs: 401cae83a9954f42b297e8913a31bd5d
- **245.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [0, 444], "release_at_end": false, "start_; refs: 6df8939a8e624d24b545b67ae79e319a
- **245.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4912; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: c1e9f60ec81e489da46726f6b6ee9f06
- **245.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5e05c1043eb24f0cb4e915ec59629f26
- **245.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 44295d288d454b159c56395df63bd8a4
- **245.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e097c3bb64d64c728dca588fcddc51de
- **246.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2d38ec7f4cac4e8583ac7ba3a054176c
- **246.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:4920; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 250.4s; refs: e216dd5dea27429eb6002eb5c908d858, 352c97fcca404c338a10d90e883c53b3, 9494cca426344944978d902114bdb63c, +20 trace refs
- **246.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d922c2a4f2dd49d682412dbd899b8095
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 45f989b37add46e689e51e595af77949
- **251.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [0, 444], "release_at_end": false, "start_fra; refs: b55967aa52404c959ac6da78a1ddb71b
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9bb4ef20346c40dfab6029f38b84f3f7
- **251.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 93d3dc7fae76487cacb78a09749467a8
- **251.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 252.2s; refs: 8b25831a928b4be5b39a3df7cea3c1f9, 8ea6b9b9b2fe4845a576fe94ce19562c
- **251.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3edc8e086d954c82b140f14819c76b27
- **252.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 379da87580bb4fe091f194d15da0f910
- **252.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 20318444f9894e54ac7b94265464c2d2
- **252.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5048; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: a4322dbb4d7d43aab0120a4c0aef17ac
- **252.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 4 times through 254.8s; refs: c7b55a0fc273441da0e26c5e225bdd72, 2cf01551b9ec4ab497d1e30d1ac5c128, 4cb18c26d92a413584d6c91f7294a222, +1 trace refs
- **255.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 8eb1533cee024c4296b620f0ffb1a691
- **255.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [0, 444], "release_at_end": false, "start_fra; refs: 758116361c81450da8960b226619dee5
- **255.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5112; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 3c22d3b9a2c645ffb066478df26a214a
- **255.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8e8c56c03b60435981dc7b9837cd7951
- **255.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 74f32d0577d845c0830f9f5cba8a641a
- **255.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5116; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21411e43ca594f7aa0b02a74103eaf29
- **256.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a5b6b152c5994674b35dd38c685c4ff5
- **256.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5120; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 260.4s; refs: d18711bc9cfe487c8c8c79d64d4660c5, 251f25fbe58649069ba63460b0f35266, a60b37bcd5824f9eb1f2f86b4af1c7c7, +20 trace refs
- **256.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 81f50c04b44a4ceabe71cc32829bff7d
- **261.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "release_at_end": false, "start_frame": 5220, "steps": [{"butto; refs: d6e57895df0a4c0ca0dd123a97354909
- **261.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 20bac6ce69eb49459e36affedaa0b2ff
- **261.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 261.2s; refs: ba814d4dd3cd4011a5dd2b4d1b99fabf, ca6ed227826e47eeabe549b3cf5f7f65
- **261.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76688099f350461da962f6a33ddb9a59
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6c171e8ea9de417aba09dba036b3a02c
- **262.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5240; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 9 times through 265.2s; refs: 12e38166d4cf46aa85514e07f3cf21b6, 9bf3c5970328407e874dbf7e6c44c771, 0184537c26274aaf82b5acc32ee5297f, +6 trace refs
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5312; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: b6be2aafa5ce4cab9283c0998fd32b76
- **265.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 52678453bf62471a8ab6ffb0d85cf5ce
- **265.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5d60283bdea04a019f277bdd9cadf45f
- **265.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 84120227100e424c99fa8601a3c73fba
- **266.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 169937f193ca4b1c9f4cce6e4e3402ad
- **266.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5320; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 267.2s; refs: 063a67e64aef41b99ec343f6b2d85271, 2163e2e41c0c41518b2b1beb4d7eb227, a9866bdcc3c14e2490a4ef7612bed13f, +4 trace refs
- **266.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f6fdf36ca5304350a80ccaf75097c4ae
- **267.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:5348; state="success"; refs: 6113d228d4e9403c8b6b4870b559cfd3
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5348; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 5db0f94974a54f5a8fed25e06f96c5ea
- **267.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4f4559a444164da18a0842bb2a23d6b6
- **267.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5352; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 268.4s; refs: 8e95118b71a44068a529a7768fd40d92, 6fa98a7e8faf46a785ad4c6a85a8afb7, 4d1d2bec95fe44ba827ccdc708a0f45e, +2 trace refs
- **268.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:5372; state="uncertain"; refs: ade8a77a4ad14401adb66f8f056b2811
- **268.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 4 times through 269.8s; refs: 16b98b8446fd4c32ad00e2770e369544, 4610b9bc299f44dc9ddfddeb71279872, cdbea07e5b664312bf32efe0d7f568d6, +1 trace refs
- **269.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 75c0d9c785be461e84abde60b0476b98
- **269.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:5380; state="active"; refs: c435fb91bf604513bf1a61499f6a2ddb
- **271.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5424; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: 77474c8f136d45e39f4f4d227ca4ac77
- **271.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [0, 444], "release_at_end": false, "start_fra; refs: 1daadb6e74c54ffe86a7dfca874c173a
- **271.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 3a3728e35caf49f5b33afba9c654f12a
- **271.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d", "w"], "x": 0, "y": 444}, {"buttons": [], "duratio; visual=unclear; refs: f7cdcbac0d8a428f82273eb76b50da41
- **272.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 651e11985d9f412c86ce9d9d40e96419
- **272.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: de5b07536980480a828eb1bcef3f4718
- **272.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 8b89ebf5c2674bc3b59b40f321e3b6e6
- **272.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5456; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: b0dbc60677cc4879ae4ac328400a08d0
- **273.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e8f6d15711e94a40bf559d899161ec8d
- **273.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 4f13206535e945a891d43ee57cc1e393
- **273.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; repeated 2 times through 274.0s; refs: 1f98aa6f88644940bb708e110b9fa6f1, 3e610e001a7a48859e90556a328121a8
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b8d2ba6717264424908df3059039661e
- **274.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: ae81bb9128db47f4a885eab957acaff7
- **274.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 70045dab6f554274aa5a126c0993926e
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5484; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 64f7731a17a144e7a095d6b7b028fe66
- **274.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 71a575d9913c48f1b02aac857b484119
- **274.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9bfd611901694213bb40feac8d2a13e1
- **274.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 39c42a0576bb4076a71a8d4696bc3680
- **274.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 51e1a3ae7bed4119b91711e14c218595
- **274.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5492; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 279.0s; refs: c6092cfdc82946f285499478818651b8, b5a61ac326de4ef4a7458a02beb189c0, e54046ffa0ee4a44afd68701fee078eb, +20 trace refs
- **274.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ba426e5ae2414c4c9dd22141f1317f83
- **279.20s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5584; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; refs: 64851d4bfc4d4676a2cbb5965c786ba5
- **279.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [0, 444], "release_at_end": false, "start_fra; refs: 1977fd75734247ce8e8af320d3d30c99
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c89528014dc44561b4bc3373b2d97991
- **279.60s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: f4e37ceadcad4cee84dbad22aeabdb5a
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 0, "y": 444}, {"buttons": [], "duration_ms": 3; visual=unclear; repeated 11 times through 284.0s; refs: 1613fd587c8a45f08bce137a2a642080, 4b14154383b14c9da6109550df6e2064, 83605fa86c444da59f8c23f2ce2b5264, +8 trace refs
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5688; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: e0c5570fcf8a4a2c92c7cb2fea3a4ef0
- **284.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 54b7c52dae5d4658abd91b766c60171d
- **284.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 826b12f646934684814d1e78a53b0562
- **284.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5692; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bf88b7629e4640848a07e264d8f0fbf4
- **284.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1e30e54335454847903e6c8e47e4da46
- **284.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5696; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 289.2s; refs: 23fad2fc166c41829b85f7655f01fc46, 92e924e744b94528b82d75a968b8c917, f7c091b0d9984af996d4aa7d267e5186, +20 trace refs
- **285.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a9ff25f316e467bbb43ba0185997b79
- **290.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; repeated 3 times through 291.0s; refs: 18b93856429f4cd4b430e3928f474fa9, 829d6d4c68174d76b2573bd934894d32, e31fd58949474ba8ab5721833310d57e
- **290.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [0, 444], "release_at_end": false, "start_fra; refs: 5ed126063a1d48848baaa7401eed8019
- **290.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4d3a6d24c4f446fb5b13f114ae9b3fd
- **291.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b66129a3aa99495580bc2fe358986e7c
- **291.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 0, "y": 444}, {"buttons": [], "duration_ms"; visual=unclear; refs: 35b498e2e9844a02a00b5d4bba685d02
- **292.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74bf98aeddf74813ac617eab3b7cb0c0
- **292.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c230605ec3f54568a0c801153fe1287e
- **292.40s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5848; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 0, "y": 444}, {"buttons": [], "duratio; visual=unclear; repeated 4 times through 294.2s; refs: dc126b1fc9304565ba233fefbe65f168, ce34318c368e4559a3869da3cfe0c5f8, b94a81ba11bd4b67a7c5c8250e6251ce, +1 trace refs
- **292.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76bfcac8436349429d89af0e865322b7
- **293.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b3c8827b6b744585a4cd886415603369
- **293.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 97193b4ab5e4459cbbf9d827393fdbc0
- **293.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c96106ec061b4f6686abc85c9363265d
- **293.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 29d145da35774c3f82d0146a74dae4da
- **294.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 97367502d4ff468b8af7344a9416c639
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 18ad1dcfb48f421a8cc8b399e2884f31
- **294.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5888; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: afb7e02ab6484da2920409f883dab6b1
- **294.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 658ca1425c5e4d629dc9e2065670aff7
- **294.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb9d5737f34443bc96a3c6a04390aea8
- **294.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5892; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ffc8e3b0c4c4fcd9a826809a635b43e
- **294.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a1dd97978fff4f6ca8d728991e9230a1
- **294.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5896; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 297.0s; refs: ac16561db0754d23a7a1dad72e63abfb, e0f395e24fbd412380692e26730d8c4c, 5ab9e8c4ff6e4c4bab28f343cfda3077, +9 trace refs
- **295.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ff42b04b84d947ac803cee918f1765b6
- **297.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:5944; state="success"; refs: 6f355d61b9e8462e9b4d4b9fdf43cb77
- **297.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5944; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: aa5c49a5daed4fb0a8ed4c19d5846d74
- **297.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 5378846449c44448adf6a944763a49b3
- **297.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:5948; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 298.2s; refs: 44d3b881f9ae438caeb1eda77ac7f7b2, b020e3cbe8f64810bad6a5f199bb6bd2, 0ccc3c28362848859f5b3e3c5ac9e17b, +2 trace refs
- **298.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:5968; state="uncertain"; refs: 250069d5a7f4406a9137762a5fc33802
- **298.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "release_at_end": false, "start_frame": 5976, "steps": [{"; refs: fd71704af409488cbce47ca5cb6d4144
- **298.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: b411418461b448fab14af378d8cce4d5
- **298.80s | G3** Final behaviour source=lumine2; obs=gga-1:blarglike:5976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 0, "y": 444}, {"buttons": [], "duratio; visual=unclear; repeated 2 times through 299.4s; refs: 39ed90cb7f524308b07f3ea6c41b9b28, ea1488854d83438886c0c5ecd9149521
- **299.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5c3febd8863a4180804e0d811d94abf3
- **299.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:5980; state="active"; refs: 908e8985268d445aa8ccdf7b98bf2fe4
- **299.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 029cd7df57e74a18a102dd865904ed5a
- **299.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8aebab3c117f49098b02b803f7453c0d
- **389.66s | G4** Inputs released during interruption; refs: 037f6799368d4194b4a210019f729cd4

### cavebots — lumine2-cpu_four_games_300_seed67_promptfix_02_r01_03_cavebots_cavebots

- **0.20s | G2** Lifecycle unknown->uncertain; obs=gga-1:cavebots:4; state="uncertain"; refs: 30c75dfe746b4e97836e6a0277f78d27
- **0.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:12; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 2.8s; refs: fe35b19ecb2246af9f42e37860c54492, d000995e87c04121b1799068df3f39bb, e3f83b1c315f48d89c5f65fa74ec323f, +4 trace refs
- **0.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 7cd3997862884895ab80349dd0ed1f90
- **3.20s | G2** Lifecycle uncertain->active; obs=gga-1:cavebots:64; state="active"; refs: 74e1d202674f4542b2a6ea96c7807e47
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:64; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: efffee76eddb40e5a3e909e1ad5bc666
- **3.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b519fb5fe71d4f0cbe39a21c2e7ac35d
- **3.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0b5e7efd88c843fb9b0976211254336c
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f7673e4b38694c8dbf6da75c620ebe74
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1aec9a84e3274cf588901e875929206c
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:72; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6ae0283186ac46b088af2a7afef70db7
- **3.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 76}; refs: b7cee87504a54d9d960215725884df07
- **3.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3cdca3af150e4010beadc02533ae098d
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:76; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3c136f6892be4e0e9940851ebed5d753
- **4.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b5eb3099f0143f58725c52d776b39e5
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f2ab88e6b97e4f5ea73efe9d2e088644
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2addbaa83f624de289e418ff4d97eb77
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1503a37a1e4244cc925367987a1d9b71
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9377694f501486fb484e2c1407981fe
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e8da9d16db4f418faf05dc221aabdfcd
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5107a491d8e34aa5bc0ae9ca63658c1c
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 66449b07fde74ba0a264679c8362caab
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b407469a4d244c6381892028c0b12e62
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:96; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 5.0s; refs: 6e5d927aad554313b09be047c3d42c15, a49d6ca1961e4630a9385b69758e0275
- **5.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7858540e40be4e8f9d1f63b7d8b3ab43
- **5.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 15da6dcc238a4911858d38eeeb14d536
- **5.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:104; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 335}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 9.8s; refs: 660cc3bc7b1f462b88a0d4de79c3c2bb, 9ab5e08c450045ae862fd70308ce17c5, e87860f282d94d07afbe67d8e6fee9af, +9 trace refs
- **5.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d56b66aaaf224a3081890083d7c140d0
- **10.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:204; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 30bbd09f777d4e5da37633b71e1d3e8a
- **10.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 208}; refs: 65827af38ca34fc7903466bbba7b5aa2
- **10.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:208; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 050b963b1fc04ae28ef1c7380eead735
- **10.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 91265cacd733428fa8c6c1ea1a107f3f
- **11.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 324}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f67ec37e09142549b69763ee289b0ee
- **11.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 032c2f6a9205411381190b8223b40677
- **12.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:244; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 764, "y": 298}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb51f7b8736c401084320eee440a8a75
- **12.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40fd71efaed649bf97cee61f188e2cab
- **13.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 760, "y": 292}, {"buttons": [], "duration_ms":; visual=unclear; refs: c1e5b2beb983468c964765b053aa7ca1
- **13.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c52afa443424ee2be7a85aff707804d
- **14.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; refs: efb7b2a63af8431b84293560947ccf82
- **14.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [759, 296], "release_at_end": false, "star; refs: d10730006ec842eb968c2c60255bd0e5
- **14.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:288; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 15.2s; refs: 5ad5f738dbb44650ad0511f6d1498ac6, d2476afe110a4740a52cc8970de50e57, 464616ad329a48e4a8d91f0ebee50705
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:312; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 203be54b4755482c830266cfabddcc69
- **15.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: cee884c24337458d9e04308cffa74ff7
- **15.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7ef162fc1d414fb7968bc2c5ba14624f
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8e0c56c176b74948a4cd07b7e79a134b
- **16.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3ab3a99075d440e89db707f3a114960
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: fbd1a15da49f4fefb255a31d854020c2
- **16.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 324}; refs: 5ac652c8c69a4913b955b9b59b3fd318
- **16.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9529cd165d0d4442bc15cd1099a85b4e
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 612338b804a345df8e5f70eeca4e09e7
- **16.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ad162978f5140c9ad0c75f01af77c11
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:328; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 5fd3e4698d22472dab1ca0ba3e1f0b93
- **16.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cf63d44fcb704e6aabed9e89754a848e
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 08720688da6c4c43bed1fcde25e264ba
- **16.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 81de701db3244618be20ddc82ebedfb2
- **16.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 296}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.2s; refs: 2e722f8d6e8f419a8e0ecbcf63c53673, 49a5a76b08bd48888c92ef8e90ed0b3a
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2cfbbcf126fe4a458e9a482005d17acd
- **18.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 317}, {"buttons": [], "duration_ms":; visual=unclear; refs: cbd561980bb54b6fa327376d9f1dbdfb
- **18.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; refs: e254c491f8364a09b19b381669ea672a
- **19.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:384; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 318}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 19.4s; refs: 7ba08bcfb5f745bd9fbb6002d5be7575, 21d51b66a24e42569e22d70020a50689
- **20.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 765, "y": 306}, {"buttons": [], "duration_ms":; visual=unclear; refs: d0feabc4933f4da4ab388943b6e5256b
- **20.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 256}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2554c4b41614095aac0e6b0c23a3041
- **21.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 744, "y": 256}, {"buttons": [], "duration_ms":; visual=unclear; refs: 59cb04f9709b44c3a8bb4c53f8d17c74
- **21.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 745, "y": 265}, {"buttons": [], "duration_ms":; visual=unclear; refs: be12aaf03f3d48b88b6edb5911baf740
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:436; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 22.0s; refs: ef806e756da046709d670bc156f50ff3, e6799aa84c33449e9e9fb52643de1242
- **22.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 82537ce4b5b4468f9e7a86809fe10beb
- **22.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 644dc686d3f9402ca01474e6fd39530e
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: c6c0a201630940b4b0d5e122ecc75bfb
- **22.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 448}; refs: 47ca9a7c725140e8a2af89212931bc07
- **22.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68c38910f9e14ca395d197ca3333fc53
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 86d04b4f77264f8aa913c33e51429dd5
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ba27cf8a132e4bfe8ae7788df28b1537
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: aab641d4c3dd45cd88ef6b3eba314ef0
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f2f37a90add436787bdabf824cbc55d
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b456829fef6b434bbeae781fca8417ff
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0747ea3be8f4ef5aeef6a6d492e5252
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 23c82efd26a74f57a32b079694e74db8
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8cfb83dda728428a89b21bb8cc7ec022
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 293827319ff148c4b76ca61ee5de5dd3
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5ba0ed323025401cb8eead974c428906
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:468; action={"params": {"hold_ms": 50, "key": "e"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 23.6s; refs: 5e81505ed55140878bbe04aa5bbc4d4e, c02532e7648547088903349271437d81
- **23.60s | G4** Physical input dispatched: e; action={"action": "press_key", "duration": 0.05, "key": "e"}; refs: 1b7688df239a4814a0722d12976534fa
- **23.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2b7706394ee046d8813145f63783d8eb
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: bba1659f90db42d1831560b285564214
- **24.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["e"], "start_frame": 480}; refs: b7a6e3383b054e8283536ba9391a2c37
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3a657f6cce594e8c827152c447864835
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6ad82d216ead41b6aab464f178316d81
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc61ed60efee4370a275a9f562b413b1
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 7bfe5214f3494a0e841fae5f01f336d1
- **24.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8cedeeafcf544ab191f1bdad1e697a5c
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b08f05dd51dd407198b16b41cc6ad35e
- **24.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cdd7bfc77b9b4633b4f8bfe9075e5631
- **24.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:492; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["e"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: db8cf3dafd7340cc9eb5680faa1259bf
- **24.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 14a177bf32994027afe44f931f63de69
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a611834ded5546cd84448a81ea286309
- **25.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69c9d2f955854051aead5f705f053be6
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:500; action={"params": {"hold_ms": 50, "key": "q"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 25.2s; refs: 92facd917bd648d79c4a4d0efea211c7, 8f0884598f3740b9a1be4147fbeeecac
- **25.20s | G4** Physical input dispatched: q; action={"action": "press_key", "duration": 0.05, "key": "q"}; refs: 969232803c5747ae88ca2e456318e82f
- **25.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f7cfc9b2938740ec87e2493c6fff8c49
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 38826317ad6e46e58a53db31c20da8f9
- **25.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["q"], "start_frame": 512}; refs: 0bdfdb41279c462981019d2cf0448df0
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 51078feecfe140c38ca7d7cf73b78274
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 00e7eedd1a71448abf4fc024431c95d6
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c12d210d2ce54b26b6ff65d4b439329a
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 9da1f7a2f7324bb29adf903f37f3cee6
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6d757f48f264aaaab71e8c08d2cd284
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cce7e4aada4740cbb9227a529a9afdc5
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0d5a271f5c54267b3b9ed2640706ffd
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["q"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 69b88d7f4f79471f827c34232b6eb8df
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3966d3d77f414bc894f3571c1e02bb35
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: af6e0e3cffd14dbeb22657441d30c30e
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6cd9e184a59d4c10b9fc35b0d233fc37
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:532; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: df00efaa846649c793d04e3a08c2d1e3
- **26.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 663e366392e148b2a49ca8f9fda50664
- **26.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: eb92b29c5de441b9adcefb39373b4bb6
- **27.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6cc97965ccd4879ba2de3b6f2a99f7a
- **27.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ec8a18f485ce4e8690a19a9c4265c2cf
- **27.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 388}, {"buttons": [], "duration_ms":; visual=unclear; refs: 72b1adf71b12409fb72ea502fa534d18
- **28.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: 27bb086aa0154b34813bc906637f61d9
- **28.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 737, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11a8f9f362954fb3bda1eac137da5040
- **29.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 379}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9242ddc2b894de3a06c709bc2ca9764
- **29.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 399}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2e3a60c690e04389910ba8485f991b68
- **30.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:608; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 707, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9190775ee7254627be29c83b4648c8b1
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 697, "y": 425}, {"buttons": [], "duration_ms":; visual=unclear; refs: 99e9b3453c9943aa888fcb064f929c32
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 688, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 082942a4ae5d4dcc904219eaf7f2cc85
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 676, "y": 429}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8888cac5d2274d11b1d4185d646e7f8d
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:640; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; repeated 2 times through 32.2s; refs: c4c9002b1ef84b6c8a211d57d2c4e44e, fd26ae4d67254d5586f6abde919d4d66
- **32.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["r"], "start_frame": 644}; refs: d92720e0f4c1469b9fd6f9202897b9d4
- **32.20s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 745259ddb9a74af9bc2df8608701beae
- **32.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9522762a969d4d5ca402d508d92097b4
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9a5686a5bd7847259007e0480317a40e
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b7cb5f796c140bb859226d04dbca284
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:652; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e77ca3baa376408589337e3ec9241d91
- **32.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc3e4f42f712456195845f7bf2013e47
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 658d6ebfac78448abc89cd88572d5af0
- **33.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc1e7800edab439fa0e30bdbe2e37261
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:660; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 33.2s; refs: 8977df77f9a84a9b982d498d36487bed, 7b6e818df6c34faf92f5233d6efe7fc7
- **33.20s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: 371a0496b05248f5bc5d9558eca504a7
- **33.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b510ed761b814c03b785861b4a384d42
- **33.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:668; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ad7bf0c70cc3410b8e9cc501aa0aa00a
- **33.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 672}; refs: c9c2e74a2beb4b4bb0867a1b8e53c3b8
- **33.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a335936c77ab4c318c9ea64530c226a9
- **33.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5dde416f192b49ac81ed29925101e71a
- **33.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c93c43423944bbe8ba014ccb0b46697
- **33.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: f74ff2c0720b4848af1564efd2989ebb
- **34.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 011404ec26cd4b4fac70075f76f3da59
- **34.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 618632cd59dd4270bba17aaf37a90ff7
- **34.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cfc4488c06ff4515a05f047141c53171
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 98f531a806024a7caccdbaa9103de013
- **34.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: eef971de35734a7ea13d8412a0ac2ee6
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d79ea4c6eef14eb2aed901a613895f38
- **34.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ff9844a12db4c2f87800caa23001a76
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:692; action={"params": {"button": "left", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 34.8s; refs: 5e6a3bd451d84c0e927a29d2db88afd6, e2163210c9bc47ac8fbf093829c685b2
- **34.80s | G4** Physical input dispatched: click; action={"action": "click", "button": "left", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 46b4544913424a6c830ceabe3c0bd83d
- **34.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7f8c838a87994bc5a40672da155d3267
- **35.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:700; action={"params": {"button": "left", "x": 800, "y": 338}, "tool": "click"}; visual=unclear; repeated 2 times through 35.2s; refs: f909f04dd9cd467a96baccb1b6dbdcdf, 8cf7db0e8edb4710992a734d59743c63
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:708; action={"params": {"button": "left", "x": 800, "y": 562}, "tool": "click"}; visual=unclear; repeated 2 times through 35.6s; refs: 6e775457322341c19d4ad3ecaffe598c, 40bae1a8549344e895e1cf4124cc6f22
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:716; action={"params": {"button": "left", "x": 800, "y": 630}, "tool": "click"}; visual=unclear; repeated 2 times through 36.0s; refs: 543ba1e8922240fe9064fc5bad39c664, e846633c3a0a4bf988b25848d3aeb63f
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:724; action={"params": {"button": "left", "x": 800, "y": 765}, "tool": "click"}; visual=unclear; repeated 2 times through 36.4s; refs: d3238b173747467e90cbe534a75cf3f1, f7dd2aaf26334e0f86d4efe7c0b4ffe3
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:732; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 450, "y2": 450}, "tool": "drag"}; visual=unclear; repeated 2 times through 36.8s; refs: dcd05b8865af40faa5a9439b116baba7, e3f15c2c9710479599b449973e30eff0
- **36.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 450.0}; refs: 171338db441f44b4860758026a21504d
- **37.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 779, "y": 432}, {"buttons": [], "duration_ms":; visual=unclear; refs: e608e9ed18144589a02472f0d7bd9d91
- **37.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e63d55596d66457f9eebe5afe2809446
- **38.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 437}, {"buttons": [], "duration_ms":; visual=unclear; refs: a508c01d213b4e46aeda9d2eec906ecb
- **38.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 749, "y": 457}, {"buttons": [], "duration_ms":; visual=unclear; refs: 82be1b0c89204f28a7520f496d9855d9
- **39.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 725, "y": 482}, {"buttons": [], "duration_ms":; visual=unclear; refs: f40fe47dc45948ff89069b9f81b0484e
- **39.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 716, "y": 488}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d67f75792574a0dacf039aa25faf576
- **40.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 706, "y": 480}, {"buttons": [], "duration_ms":; visual=unclear; refs: f075ac49622e410c9d4ae54edcbdc750
- **40.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 677, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc30c16251464784abd2dfedba0186b8
- **41.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 661, "y": 459}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6ea4c17be694543b61e6a87a95b44d3
- **41.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 461}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73c9edb287f6405b9663d0d7ff4a0ffc
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:844; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; refs: 707ca9bb303243f0b66e90d1aec83e8f
- **42.40s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: b8f52513143a41d28649c793c2a51623
- **42.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: e48a4e24f992482383765d7caa7b4664
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 585c4cffb16b4332a54557b0d0af6db7
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 77a7bf80f217487abc7479a85793a40c
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:852; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 562, "y2": 562}, "tool": "drag"}; visual=unclear; repeated 2 times through 42.8s; refs: 49d348871fef4901b296cc62a3973c1d, 9fc7a2e3fcb145fa80eb6e6d3f462010
- **42.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d778b7ad928b4e059c611976e2e9642b
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:860; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 2 times through 43.2s; refs: b7e89f4dbb5b46899e1430ff9ffc5d8d, d454908fea264f27baccd3e67bdeb48d
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:868; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 765, "y2": 765}, "tool": "drag"}; visual=unclear; repeated 2 times through 43.6s; refs: 82ce1734ca0945ef8d73e44bde73188e, de4ce2a79c944b3abe41333925673893
- **43.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:876; action={"params": {"button": "right", "x": 800, "y": 450}, "tool": "click"}; visual=unclear; repeated 2 times through 44.0s; refs: f0a3f1f31db14b39bc66ae5566a4aa22, 8e79c5c6c9de465d9860e166b777afd3
- **44.00s | G4** Physical input dispatched: click; action={"action": "click", "button": "right", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: 713f881ca70448fc84868e9d8658d139
- **44.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:884; action={"params": {"x": 800, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.4s; refs: 5842e3b4a17c4d53b0ac308a81a66e46, d6bcfdadaea6493aba94d005bb84f061
- **44.40s | G4** Physical input dispatched: mouse_move; action={"action": "mouse_move", "coordinate_space": "pixels", "x": 800.0, "y": 450.0}; refs: f77c19d7358243faa7de8c69d2127cc4
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:892; action={"params": {"x": 400, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 44.8s; refs: 1152606ba0344464a50e5b2c951bbe9f, c20edde23c1f4933ae012f834b8bd93e
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:900; action={"params": {"x": 1200, "y": 450}, "tool": "move"}; visual=unclear; repeated 2 times through 45.2s; refs: b707da48bd264362a91caa8b49d42466, f3d435b28b594bd094ff9d96027f6644
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:908; action={"params": {"x": 800, "y": 225}, "tool": "move"}; visual=unclear; repeated 2 times through 45.6s; refs: 9851f9fcafa14866a132492695f4478b, 06c8cb72f40740ffb898ffdfcb6376e1
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:916; action={"params": {"x": 800, "y": 675}, "tool": "move"}; visual=unclear; repeated 7 times through 47.0s; refs: 91c0f1d589054707b2501f3b4cbe85da, 9fe27ec4fdb4471c81466d626dacb3b1, 5260f97ed3e94136bf3140c0b66b1563, +4 trace refs
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 865, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6e935a4945754ca19f4f7f1b416a596e
- **47.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 15ce2c0df69b41179fc35e858db0016b
- **48.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 851, "y": 614}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8db53601495a4988a97e4be6f78fc96d
- **48.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 333508cc1bc14adfb8626032acda7356
- **49.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb76cc1c02074ae7881ba6cf44ccf529
- **49.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 798, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: e230a15a852a464da51e227daf223fc9
- **50.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1004; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 624}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2df63ecef69e4e5e8bcb9355ebc73a59
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 674113bb195e40b1a3fa19055fc7964c
- **50.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 51.6s; refs: e1acbe93fe2f465fbceda1f81530dec5, faa5bdf1853b45de9384f0a4e19755bd
- **52.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: 014523870df64f798742192b279d2ade
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1048; action={"params": {"hold_ms": 50, "key": "w"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 57.2s; refs: 0cec3cbfc0d2442ead40e65b099640f8, cb50cb3fa3874af0ab6751a1940b20d8, b7237a267c0141e6821a61ddba4df9d7, +22 trace refs
- **52.60s | G4** Physical input dispatched: w; action={"action": "press_key", "duration": 0.05, "key": "w"}; refs: d4db41c9a8ac423f9b9a1a4c083fa678
- **52.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a48809d1960b471585d28b627b38b839
- **57.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6db549c897614765b255c84b95f1d10e
- **58.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 64a3a2d72bd5475bb831631bdb679271
- **58.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1160; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 743, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 58.8s; refs: 463833748f184bfbac0a718e32360ffc, 4aceb9fc92e944a8b324c22adcfa752d, 9196c183c52041dc9e62a6cb1de9f38d
- **59.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 741, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea096425d14248ab9a1b46be138a1f0c
- **59.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 740, "y": 640}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9522bcbc17e4e039e3f6e5f460229a8
- **60.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1208; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 736, "y": 634}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9dd81c5c14c24f30b67973a832cc052b
- **61.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 731, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58746cc25d45435ea87aed6280f5e0a6
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 789, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: 040f5bb3fe314ff5a526048659ab7941
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: d83facf617d541d0b75547a08a74ae45
- **62.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 1252}; refs: bed2285c4e964abbba7f4a681d4842a0
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 51386441e5494a12950f63fd8256820d
- **62.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d4a984c832b3446fa2eac840b45b0644
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 3d8c2f97ba384e22b470880421cc82a7
- **63.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0dabc9acde554ae991eac710f58d2f60
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e4b4659828c84b519eb8a1aedeca7b30
- **63.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ad14e7666fd64e45ae01741fcb0d5487
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: ecc7f1351bb24bddaef5c1e7000c85fa
- **63.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2d4efb0c521242a4b99c6ff9ded46e43
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c3c98033f014696866d77478906ee2e
- **63.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7110e7f961624a6b8fa68b05b2323e11
- **63.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1272; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 8eb98a6e2d464a19aa52eaaab47509f2
- **63.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e1e81c97812a42a49f9dc41d5dbf53c2
- **63.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38ac6f0e23c74f819bdd07475642e99e
- **64.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55da3a265e144833af68a6f183d4c05f
- **64.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 1a7ee00edfb548f099133b77201a5791
- **64.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f213df092ae4cf9a9b51d6ee927664b
- **64.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 28eb190e329344d5ace66db43603ae2d
- **64.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b1d98fa108ff4b18a64bc71701b0e04a
- **64.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1288; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 93f23cd8de0a49d3a5a75f75aea70a3b
- **64.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4304bf5092bd4bb3bc4cfc8ad0b691dc
- **64.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f658f16f60464490ab6156c00f361503
- **64.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e8e9067f4dfa4b9a826cd549972c9551
- **64.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1296; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5386f33c1ab24e679c1677b9f03207a0
- **65.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a59b18ef62b46299df9d82f68cb9ec2
- **65.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1300; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb9730dacbee4a19ae502ffceee734ec
- **65.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00d91f6486ea4bfe905bd2fa4c58f917
- **65.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1304; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 6224a956c5724ede946f26333020b58d
- **65.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d367c8d361142b7a87f7dd982d48f35
- **65.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1308; action={"params": {}, "tool": "skip"}; visual=unclear; refs: effe65d46e4b4366a54c9776d76183cd
- **65.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 889e8cb1c79444a6bce8e08f230c9e15
- **65.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1312; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f311a63554144a6eb767821f244c1064
- **65.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a4da47f5514c40e6a0eb1ef2707ca791
- **65.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1316; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fe0fe75c720642edb3ae1b52ed2a91d3
- **66.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 07f0be41d1be4b599ad03b8c8da7fc0f
- **66.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1320; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 7 times through 67.2s; refs: 2d81ddd57f014454917dc9ca6ddddf43, 0897399637ac4cd38f13b3e47927c077, 8ba6e38486274436992165be3e6aca93, +4 trace refs
- **66.20s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: c187d96f531e43f5ac4f8d4652885a4d
- **66.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5826c40070fb49c1818db9bbe050ca5a
- **67.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1348; action={"params": {"steps": [{"buttons": ["right"], "duration_ms": 33, "keys": [], "x": 800, "y": 338}, {"buttons": ["right"], ; visual=unclear; refs: bb4cbb1101bb47ba91ebf82cd87e133a
- **67.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [800, 338], "release_at_end": false, "sta; refs: 54ad1e5daa204582b84e9045904d300b
- **67.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8f7a0085aabb4155afa4a6be57459c08
- **67.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1356; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 338}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 69.0s; refs: 36f15ca835794b2d8d50bcfe9e3b3181, 4a0d13665e834cf9ab182def5d0da600, 89bade5d5b3d4a2fa5e755f0ea355731, +1 trace refs
- **69.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 775, "y": 354}, {"buttons": [], "duration_ms":; visual=unclear; refs: a0e6fe0fdda645aea2dfdc138900f7d0
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 383}, {"buttons": [], "duration_ms":; visual=unclear; refs: c6b140ab066b443bbc487ef93da9eef9
- **70.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3aa7147532c64143a1d6431be374c126
- **70.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1416; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 773, "y": 413}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0e1bc988037a4f8389efe48110b4dc12
- **71.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 771, "y": 419}, {"buttons": [], "duration_ms":; visual=unclear; refs: 727eeca98b7a40e39ba16037ba732f0d
- **72.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 767, "y": 424}, {"buttons": [], "duration_ms":; visual=unclear; refs: f839a5c9bd7d4e85b4c3efad8d80244b
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; repeated 2 times through 72.6s; refs: 92b15d4e507d46618e71e2ade099bf1a, 2f6cf0636dbb4a39a415418cdad49e2a
- **72.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 1452}; refs: 5ef6dcd590d643a78aa436a428e1bd5b
- **72.60s | G4** Action feedback: interrupted owner=unknown; actual_input=true; refs: 5d759105abe2417ead49aa9ff1f3cece
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6dc419f6793744cda555e879e7ed9dd5
- **72.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34e93b801a4549e8be07de06c9c3e0d4
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e0878d7a00544b918feed63a6e879c73
- **73.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ab57ba87f21042378f4e6fe044ff2438
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b172c967c5364947ab2379e897b5e524
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 7c94689b640f4a429865b7a9041a7e87
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b8620dad17545278dbd8694eaca9f00
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b5180fa624a345b19f5da9193f89d6bd
- **73.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4a9d2dabc869407287a8290257516b14
- **73.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f473493036a94412b9fc29b3e85908b9
- **73.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14771628a6eb475a86526f12f67df1a8
- **73.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b828a1de9ec74827a1c8972a1841d983
- **74.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 961ee6bfb53d482d871bd81842882e7d
- **74.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e420c02ad2ed4296839c3398f65d7354
- **74.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c5bd57b0233549369114d64b5e75aad2
- **74.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["r"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: b5f5c5129f424e778dfb0244d5c8cbbd
- **74.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc65c7c25b9a4c7aab9279abc184d2a6
- **74.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b546c9683e9e4246a5902a37641c6f58
- **74.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60a516d3e0474852a662034877d41885
- **74.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1492; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 14 times through 77.2s; refs: d27f252d3d9e4b2eb83c1195224b505e, c92f8624681c4ae982193f2db90b653e, 787476b944324f3889b66ea09c08baa6, +11 trace refs
- **74.80s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 630.0}; refs: ec029569fbea410dbf0b8b14e1e6a18a
- **74.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 528c33877c044d7c9ea9221df8709d23
- **77.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: e0f344d7096441aeaae47cd5da3e7ebf
- **77.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 8263a1d0afa04e5bae9470772006fcff
- **78.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 795, "y": 628}, {"buttons": [], "duration_ms":; visual=unclear; refs: eac7575d487342598c91dfcc459c6258
- **78.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1576; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 770, "y": 627}, {"buttons": [], "duration_ms":; visual=unclear; refs: a7ebfeb8ac1a4bdca6e4af866e48e9ea
- **79.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 768, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 0c65395d4db64c2e99eeeb47bd73db4e
- **80.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 762, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: 92160c1421b64a49ac2d50dcfb7b238a
- **80.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 754, "y": 659}, {"buttons": [], "duration_ms":; visual=unclear; refs: 01346fc0fb6241debf73866eddb52dd4
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: d9340d0beb9f4a43bc4dc1af63a45d0f
- **81.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 753, "y": 661}, {"buttons": [], "duration_ms":; visual=unclear; refs: d80bb53f536b477cbacb864bf5bb8253
- **82.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "mouse_endpoint": [753, 661], "release_at_end": false, "sta; refs: 9873aff20c854f9e983aa1edc0852bf8
- **82.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6cc2d05bb233493f9f3be63badf00126
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1648; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; refs: a02dbabb55dc4c6d84baf6be1c94c89a
- **82.60s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 337.5}; refs: a4799370403740ceb180c2e0d6ec9366
- **82.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bf2d1aa0994b4669b757ddab0688fa88
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1652; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 175d91aed8cf444189d573b46c3dabdf
- **82.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 48b7cd7f44ad490594ee4335d6b064d4
- **82.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1656; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 338, "y2": 338}, "tool": "drag"}; visual=unclear; repeated 23 times through 87.2s; refs: 02744f6c825a4919bbf6c551b3421f4d, bbc6f93bc5014cd89f3611c4f7a7ef96, 09c762c0e5ae4c08917c2df46eb8ecbd, +20 trace refs
- **83.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb1afa9e5d2147859bbd7fa536a5cc17
- **87.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["right"], "keys": [], "release_at_end": false, "start_frame": 1756, "steps": [{"b; refs: 099035f5c0bd411d8f3931249645b038
- **87.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 056f2bd3e7b04f569b2ec340f610fbef
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 759, "y": 667}, {"buttons": [], "duration_ms":; visual=unclear; refs: cce1e096ac7e47bf9bedd42ba7e77700
- **88.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c65b1ac107de443690737689e693c4c0
- **88.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9f2b2be37b464adc9718f30b9c5126c2
- **89.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 747, "y": 668}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 89.6s; refs: 0f8c3750f5cc406d83a75631d0977c6b, b5693292e8ea4aa6b2a9531cf4b5fbca
- **90.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 733, "y": 672}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6461c409756f4e2a9da29900cc42bd19
- **91.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: a9d3e0fd70e74b13aaf970702ae2da24
- **91.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 711, "y": 671}, {"buttons": [], "duration_ms":; visual=unclear; refs: 18280194d5824d88839cb31e1af4e48a
- **92.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1840; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 690, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: eed754dede714147b4d5dbba9643a8f6
- **92.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 669}, {"buttons": [], "duration_ms":; visual=unclear; refs: 617dee06ea7e4a4eba9100aad923eb74
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1852; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 93.4s; refs: f011b976b61f4078b760a8c016648247, c898e1af0ac64933ba59979b49e7d5ba, 824551350ac2453b97eb675736d09ef5, +2 trace refs
- **92.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c6f920384e134700bc16a33d99461f7d
- **92.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ddd1482008214baf925a26baa44f0b17
- **94.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 598, "y": 660}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3095ca2ba9d465a82bbd2e89d0ed012
- **94.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1a20607dcf3d4125a66d40eb44c66d99
- **94.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 654}, {"buttons": [], "duration_ms":; visual=unclear; refs: 73786f9cca884c0392b004cbd54bdcc2
- **95.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 667, "y": 663}, {"buttons": [], "duration_ms":; visual=unclear; refs: b54c2454675344709490c75dc4ed9b0a
- **95.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 651, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4012e10c98164e8482cc51b820dc7a10
- **96.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 639, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7b0f642af9d046228f1d001c9182d7e9
- **96.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6f88fbb448ae467c8a97d94512cf6ca4
- **97.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 631, "y": 675}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcfd25373c844351aede3bdd20288671
- **97.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; refs: 11ddbbbb4a604377822e08e1dfab01e2
- **98.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:1964; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 676}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 98.8s; refs: 299fcf164189402d924399fb9e3aaad7, 108e055da20247fa9cb561a8663a6579
- **99.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1992; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: 56da6fc478f44e129084205cd5bae5e4
- **99.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["w"], "start_frame": 1996}; refs: df0beeba44cf422b8d1d96dda95c661a
- **99.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:1996; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b8902e69948e4cbbbd87ae1eab29833a
- **100.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 64a3f8f422594ffa8783c8a8c8e0dcf6
- **100.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2000; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: e49cd7d1c0bb41609aa91b37fb59a573
- **100.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e3cbed9c79444f1b0381982cf31c95f
- **100.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2004; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 79f99467972f4e2bac3a82acf7344b1c
- **100.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a6aa9f33f2248c2bbed556ee3a93ccc
- **100.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2008; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["w"]}, {"buttons": [], "duration_ms": 0, "keys": []}]},; visual=unclear; refs: a655b6a70d894dd28bd71a3f381f95c4
- **100.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d2a91a3a306b4075812d5d9984a9544d
- **100.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2012; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bff262ae6d114008ae44c393c9b07a3c
- **100.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 15d045587e56443bb013b251ce81eb19
- **100.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2016; action={"params": {"button": "left", "hold_ms": 200, "x": 800, "x2": 800, "y": 630, "y2": 630}, "tool": "drag"}; visual=unclear; repeated 7 times through 102.0s; refs: 70461b69103d4674a78f95347abeee3a, eef37ba4eb4b4e12b0a8024211587fb8, c3d9a97a202b418e8f3c65c7ba5251ca, +4 trace refs
- **101.00s | G4** Physical input dispatched: click_hold; action={"action": "click_hold", "button": "left", "coordinate_space": "pixels", "duration": 0.2, "x": 800.0, "y": 630.0}; refs: 103e8fa1aa43463a91ab1c309c9e0214
- **101.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: df711c958b514bc0a59b90c179c0617a
- **102.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cf86aefd1234d458bd76c0a58d42d98
- **102.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 731dfc103cfc426796f95261624512e2
- **102.60s | G2** Lifecycle active->title; obs=gga-1:cavebots:2052; state="title"; refs: eb5af95a5c024e5fa1fbccb72c85fd44
- **102.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2052; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ea5450782e514b6bbe299a2c86385bf1
- **102.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2056; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 29 times through 108.4s; refs: fc1113c44bcf4e1ea4fe8c26793383dd, f6a1f2c9a58b44d5a784bd05a145ba72, fc6b415b44fa4a2c9b4fcc6215d23f10, +26 trace refs
- **103.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cac25b55d1854dcf9401f5b55a5fcde9
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8290269667154b16926004d9c74a8eae
- **109.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: cced0cddc5744a5f97eb9791d66d71c9
- **109.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 630}, {"buttons": ["left"], "duratio; visual=unclear; refs: f7658ba745e84d86b91c6a6d3a9b2df5
- **109.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [800, 630], "release_at_end": false, "star; refs: 80fea86a7bde43ecabade0a14914dbe8
- **110.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 800, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 110.4s; refs: e0efdb0385cc4818a02e95055e504abe, 70d43be07e364274b59b619a5fe9e2f1
- **110.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2216; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 11fc91fb37484879ba460aa752fb1e02
- **111.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2220; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 115.6s; refs: 76aa12a9f1a84b8bb0baf02b09719bdf, 1083e5020838449c876eb3a2b7b59ea5, c7fe49eda25b48eea7ec0ae30cf76211, +21 trace refs
- **111.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f0ff5a35a574a8f8bd7855c935e3416
- **116.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2328; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 812, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: 641e8664c2ba4e7499751ba6380d39f8
- **116.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 81a8d4e675d7475b8287a398ed9e6112
- **116.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2336; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 610}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ee9f9f12d8d49d5a9ecb9619ca1951f
- **117.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 786, "y": 622}, {"buttons": [], "duration_ms":; visual=unclear; refs: a2e20f4a7abd437aaa91f31c026dcd63
- **117.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [735, 677], "release_at_end": false, "star; refs: 8c7d3036cac84daabd75e0cad8a934cd
- **117.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2352; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 786, "y": 622}, {"buttons": [], "duratio; visual=unclear; refs: 499d4044a8f948c8a3f062450082337c
- **118.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2360; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 797, "y": 617}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9308fa20ae144774a8377aaa12b74abe
- **119.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 854, "y": 607}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ae0aa9e245f42f8b48c3c2f945176d6
- **119.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2392; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 933963210a0e49e4b26f38f46e99f7a8
- **119.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2396; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 124.4s; refs: 070afdcc10504da0bbaa976a3b33f79f, 3399ed8efdee410ea2de299e6fff0343, e3b017e576b44c30944332032631812f, +21 trace refs
- **124.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2492; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 866, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: c131f5aa8cff42ed99393202ff57d4f8
- **125.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2500; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 857, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a448f0f210346798f5e3d0cbe98b918
- **125.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 853, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: ea7f57523d544e7893af451647114295
- **125.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2516; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 852, "y": 647}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9608411e18641669765b3dede5c670f
- **126.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23af064dbfde45d0886b41526aef31fc
- **126.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9cfca4d3d2e14a93bc480b4837a5893d
- **127.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [846, 646], "release_at_end": false, "star; refs: 71f8e6f2602944fc862f79baceb7c00f
- **127.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7a74bf4ee330445186ad5a393706c928
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2548; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 846, "y": 646}, {"buttons": ["left"], "d; visual=unclear; refs: e90f9e96eb6c4a3bb785c7f0c3157bb9
- **127.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40078936de3243ba8225b1c3b6e0a64e
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 128.0s; refs: 123f0755181f41a88a89a09322d2f05f, 1e08b9d8dc97485993d346b8bd3b5e13
- **128.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2568; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: c645072194a843a8a7113f85b88a5135
- **128.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:2572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 26 times through 133.6s; refs: 873ea2998b3d47d28d216a380b18aaaf, 1623c46511254ed7a0e2148fa88ec58b, ef52c31f61e64d30a3f958dd27c67406, +23 trace refs
- **128.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71d2e56f51e74029b85b013b18b1448b
- **133.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 846, "y": 646}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 134.2s; refs: f6b6418a5e944afa876cdea68bfacc5b, 27c57ed3c65c47b69fcae0403dd56781
- **134.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4eb5f1191b4742f1a53a3997a0eb1fd9
- **134.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 638}, {"buttons": [], "duration_ms":; visual=unclear; refs: a98474b112f64d00ab489a86fd0a3e40
- **135.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2700; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 864, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: c46970725c9e404584c7955cb445e6dd
- **135.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: 63dd0ba30b4f4206a240dc495d2ed14c
- **135.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 868, "y": 620}, {"buttons": [], "duration_ms":; visual=unclear; refs: ce0278410bde4c3a81bd992ae765c776
- **136.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 867, "y": 589}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5eff0df654df4a8182c7e848927ad489
- **137.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 816, "y": 571}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1dd80e2448ac4175bcd75668c1365047
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 827, "y": 577}, {"buttons": [], "duration_ms":; visual=unclear; refs: be38bd45949f496c8ba699e8413d744f
- **138.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2772; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 876, "y": 622}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e98451b0a624662ac535afa7687ac58
- **139.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2780; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 886, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: b44bae6a16aa429daeca10ec6b1290aa
- **139.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 875, "y": 611}, {"buttons": [], "duration_ms":; visual=unclear; refs: affb96744d8044fcbd8e24ccbe2729d1
- **140.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 906, "y": 600}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd7f43513f324e0da3b4c495efe5a8c8
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 921, "y": 581}, {"buttons": [], "duration_ms":; visual=unclear; refs: b040a4323c364e00844c14d14c1144d6
- **141.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2820; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 921, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: d3a6e098927a47d48ae61cedd7da670d
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 913, "y": 566}, {"buttons": [], "duration_ms":; visual=unclear; refs: 07ef34e382ed4fddb8a6d321e601caf6
- **141.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2836; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 913, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6ddafd495ee141a487319d938d43605f
- **142.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2844; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 899, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: 40d55601262c4e3589dad273f39d8300
- **142.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 897, "y": 518}, {"buttons": [], "duration_ms":; visual=unclear; refs: 906f523fe2454d3caffbd82dbb5817c2
- **143.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 893, "y": 548}, {"buttons": [], "duration_ms":; visual=unclear; refs: 28fd7ec617364e95a81c53070455237b
- **144.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 909, "y": 542}, {"buttons": [], "duration_ms":; visual=unclear; refs: a4301325523e4ebd86523a8ab012c67a
- **144.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 878, "y": 536}, {"buttons": [], "duration_ms":; visual=unclear; refs: db0852cdf64d40aa8371ffe439c2412c
- **144.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 902, "y": 517}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2cd1a1a514ba4071a741de4f2aaa6d7c
- **145.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 923, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: e876590037a648dbaac51fa5fcbf06cb
- **146.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 885, "y": 533}, {"buttons": [], "duration_ms":; visual=unclear; refs: 08dd1b50cd224868b02527d5e1e03e6b
- **146.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 916, "y": 495}, {"buttons": [], "duration_ms":; visual=unclear; refs: e68278a448d54b3ab6a4ff582df35234
- **147.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 898, "y": 501}, {"buttons": [], "duration_ms":; visual=unclear; refs: fa471e6ed17b45fda90f91d915027d47
- **147.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2956; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 904, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 66971a9f977d4eefbc7e04ea807702d8
- **148.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2976; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 934, "y": 475}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5fae90f474fa4b0a82db1e9df3bbc198
- **149.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 934, "y": 463}, {"buttons": [], "duration_ms":; visual=unclear; refs: 001d0ddcc1584c318da97be3a82c97bc
- **149.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:2992; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 930, "y": 427}, {"buttons": [], "duration_ms":; visual=unclear; refs: f929645af5dd464aa31f9605626d5679
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 918, "y": 401}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5f070887eadc49c8b8cb0c8dd3643d59
- **150.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 930b7621f3d1492e91d0e3df9a0a50db
- **150.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: b94ae52659dc460dacd40aca5c12e5a1
- **151.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3024; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; refs: 13dd8874996f4517a7f8c178bbf31a5d
- **151.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [907, 393], "release_at_end": false, "star; refs: 18ce82a556dd4f71a1a4cc4985a408b5
- **151.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3032; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 907, "y": 393}, {"buttons": [], "duratio; visual=unclear; refs: e993b1c85de34553a449bddead1b5486
- **152.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3040; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 907, "y": 393}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 152.4s; refs: 652cbdf4335f4b4cb46afb7b9a4d4fe4, ae5dcb5ca0294224a350012620b43198
- **152.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3056; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 913, "y": 402}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5474b765cb4b4868af6a1d32d0e1b832
- **153.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3064; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 925, "y": 412}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9633f645383943f49f1b068bb457f7de
- **153.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3072; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: f5ce26b783284fc380b816cbffc7d2dc
- **154.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3080; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: 68dd12264a4b4d65adf6062173d62019
- **154.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3088; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 418}, {"buttons": ["left"], "duratio; visual=unclear; refs: bbb2897dfc344a6aa1d84cf8f2b7f9c9
- **154.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [933, 418], "release_at_end": false, "star; refs: 445eaf1f0f7a4534b3c244d6e1f76398
- **154.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3096; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 155.6s; refs: df292934f7fd4d49aa524a9adabce86d, 3f8f8c72152f49d7b243efca5acfe491, 616a2c687f954662a70e3df923a6b92b
- **156.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3120; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 8ed2d845450e4831a3103a1e599f41dc
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3124; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 160.8s; refs: 0596443231ca4134bb5c14fc4d467f1a, 42f0ec9030a04e7f8158dddcc98ad399, ec915fbfe7db44a2848c4875eb99c41c, +21 trace refs
- **156.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce71edc05787425d81504d0157e6693b
- **161.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3220; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 933, "y": 418}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4f4b6331c7545498238c9c98f3afd74
- **161.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 1b6fa87d0d8b4d038552d7536b97d422
- **162.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 928, "y": 469}, {"buttons": [], "duration_ms":; visual=unclear; refs: e49cb8328c9740d1bb8964c00cbdc888
- **162.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3256; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 928, "y": 511}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9675e3427c314408b04757015bc3e8da
- **163.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3264; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 934, "y": 529}, {"buttons": [], "duration_ms":; visual=unclear; refs: 900948ad7f0e44a79df4733a216be85e
- **163.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3272; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 914, "y": 535}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6a19c23627194c94be0aee7289e78066
- **164.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3280; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 863, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 962c4619b5bb4bef8fcf49731bdb2d1e
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3288; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: c2e4ad984f4e4413a57e4a0eeaa17830
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3292; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 170.0s; refs: 9b2f39af2def4e8f80a48b3c19ba8977, e2152d2ff0f4426aadf49f96f796f42e, e7cc10c507cc4e6a8bfc553ce8cbe764, +25 trace refs
- **170.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 732, "y": 515}, {"buttons": [], "duration_ms":; visual=unclear; refs: d4ed0e5db4ec4300bba6f2e83ab317aa
- **170.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 757, "y": 503}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8a40fbaa06894535959078f489f1e9eb
- **171.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3428; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 782, "y": 498}, {"buttons": [], "duration_ms":; visual=unclear; refs: 12ded4b3666645248a365ac7f1e4afad
- **171.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3432; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 751, "y": 499}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49293bb9d97e42618e75c228be73e4e5
- **172.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3440; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 70e572d1f7b940e69387b6ae02a74065
- **172.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3444; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 178.4s; refs: 2b2646ceb15d417a887ddf2519024834, bcd0d0cb718e4462ad92efe1801e6653, 534bcda0c4604defbee93464d19ad754, +29 trace refs
- **179.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3580; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 143231371a274d8991ec5435ee373054
- **179.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3592; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: e8318e3270574b4c9b6d8d3a7e47e33d
- **179.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [674, 500], "release_at_end": false, "star; refs: b2b437d57bcd45d4913af029f0d81b79
- **179.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3596; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 674, "y": 500}, {"buttons": [], "duratio; visual=unclear; refs: 0f1dc5afe8b04448bbd21d2266fac4cc
- **180.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 500}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2c850f05e26b413bb11d4a8bf148049b
- **180.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 670, "y": 494}, {"buttons": [], "duration_ms":; visual=unclear; refs: 715a8d869f6d4788b9e492a983052d10
- **181.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3620; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 16809d111c854a7b981a05d2b4b5cf40
- **181.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3624; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 187.4s; refs: 387349b97c224a3c8c07f2c351d095dd, 730c62e139fd42c081a709a40aebc9e1, 267c8dc0b7254ad691389f148212cc72, +29 trace refs
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 659, "y": 474}, {"buttons": [], "duration_ms":; visual=unclear; refs: 86ff43d7354d47a195507724337e1d1f
- **188.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 679, "y": 464}, {"buttons": [], "duration_ms":; visual=unclear; refs: 609533cf6e754deba3119119e3a73adf
- **188.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3776; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 710, "y": 426}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1cac93af6a364f9ea73e0ffae590b022
- **189.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3788; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 696, "y": 476}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2adcf23ca8f4646b037b49a6c4033de
- **189.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3792; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 3609cd7d23aa42d79b1e9e83ccad926b
- **189.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3796; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 195.2s; refs: 917512f5cf034314804b9af0ae4a5320, 6e8dc8c4820d4c26a67f7a362f0628fc, 4375369d5c734cc494287b08878df2cd, +25 trace refs
- **195.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3916; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: 513f7a19bdc1428f8b6703d5c3e0460b
- **196.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3936; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 654, "y": 622}, {"buttons": [], "duration_ms":; visual=unclear; refs: f4a9bcdf87e94d5a837279ac10775683
- **197.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 642, "y": 590}, {"buttons": [], "duration_ms":; visual=unclear; refs: b1b9fc7790e04667b2bd485364bc76f0
- **197.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 632, "y": 555}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6cc822e91fe0406899fc1ca08e33f0c2
- **198.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3968; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 543}, {"buttons": [], "duration_ms":; visual=unclear; refs: b4a22716d3f44f5d87b62c48aac65ce7
- **198.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 699, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b9f5d7df0ad4d5fb8b77068de5773d6
- **199.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:3988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 693, "y": 569}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9638aa0489c3495ea6507b12b9593bc0
- **199.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3992; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 828016afea9a44a28f070d41000b0d27
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:3996; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 206.0s; refs: 6b40a00ad9f44513925c2870ca48c587, 46d398c6388b47e199f045e61cae08c7, 4bc3448352c541e6ae9aca4415e42a61, +29 trace refs
- **206.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4124; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 620, "y": 641}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4022864382034c09af7a4e58932a9926
- **206.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4132; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 674, "y": 626}, {"buttons": [], "duration_ms":; visual=unclear; refs: 475bf358bca9430eaabadff96bf3faf6
- **207.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 638, "y": 642}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb4f6fd05c9040f49abdb4fd6bf2eccf
- **207.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 663, "y": 631}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8b619f1b14f34c358228a4517ad7a639
- **207.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4156; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 635, "y": 635}, {"buttons": [], "duration_ms":; visual=unclear; refs: c3c1179e921649ea92756ee6802ec54a
- **208.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4164; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 646, "y": 627}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2a36ecc88a5e4f3c86f81ca98a741bfc
- **209.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 621, "y": 635}, {"buttons": [], "duration_ms":; visual=unclear; refs: d6ae90fb0bbf4139861b58d9ef3edcda
- **209.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 619, "y": 633}, {"buttons": [], "duration_ms":; visual=unclear; refs: 20c29bf27f984f1ea91a2d9311179cc7
- **209.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4196; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 633, "y": 627}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7f134e33db6c4d90bd4563809c68648b
- **210.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4204; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 622, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: eb738f12e0c74c67849ecc2757711cd9
- **210.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 612, "y": 632}, {"buttons": [], "duration_ms":; visual=unclear; refs: b770e7cc63ff4cbdab0d4ca8d47622ea
- **211.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 606, "y": 630}, {"buttons": [], "duration_ms":; visual=unclear; refs: d57e5f36a8e144cabd6fc241ec0ac6ee
- **211.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4232; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: db5ac89fe0604dd6a224e4375e990d5c
- **211.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4236; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 217.2s; refs: 9ea6fae8888248ffb9d96da7a8d5df2f, c4a69065e39c441a89848910bf0b11b8, 3714ada35af24ec087464b30f5da833a, +25 trace refs
- **217.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 588, "y": 623}, {"buttons": [], "duration_ms":; visual=unclear; refs: 47d0d8e1cdce4074ac62150b29f3c4af
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 587, "y": 619}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3a6cd1a9c7c24c3682e768ec79379fd1
- **219.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4388; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 521, "y": 597}, {"buttons": [], "duration_ms":; visual=unclear; refs: 031aa0160d0c413e951a0451bd3862bc
- **219.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 506, "y": 591}, {"buttons": [], "duration_ms":; visual=unclear; refs: c2d1846f686c4694a51459b251b50a93
- **220.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4408; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: 57558a09b9cc4b65ab82607892d3617b
- **220.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4412; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 502, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 221.0s; refs: dbe5b00ea2c940d2a64a04ff7714523a, 6b2a68720548493598aa7362386d28da
- **221.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 500, "y": 585}, {"buttons": [], "duration_ms":; visual=unclear; refs: e058a616e50c48aca3aa661cf916b229
- **222.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4440; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b67afdd345a849ad87c4b43651081d1b
- **222.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4444; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 226.8s; refs: 91d39609b3684f4bb1a5975332b7b348, cbfc8a4bffbc493f8e6352f8b297d977, e9c76bf71cbe4e41b9232d93a7373a43, +21 trace refs
- **227.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4540; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 486, "y": 584}, {"buttons": [], "duration_ms":; visual=unclear; refs: b5b8645c69a7410495fee0bea6d1e5f4
- **227.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 485, "y": 580}, {"buttons": [], "duration_ms":; visual=unclear; refs: f852f612474c4029a5187f918fcc6b83
- **227.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4556; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 420, "y": 540}, {"buttons": [], "duration_ms":; visual=unclear; refs: dfcec65acea44933b259e7e49e0666b6
- **228.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 396, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: bb61df261ca046149d0c95a49977c9d0
- **228.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4576; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: ef2f9959f2744907b7961f7e8ad34d09
- **229.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4580; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 24 times through 233.6s; refs: c2ecae34620a485f96b7e09d1b8e467e, 61d9f4468db64a69b3178af17309578f, af968a311b734821bb78a85950bea18c, +21 trace refs
- **233.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 496}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c3ef478d6284697b78c7ead8149ff61
- **234.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4692; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 309, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 42758acee01d4f4aa160489307eabf9c
- **235.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4704; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 308, "y": 491}, {"buttons": ["left"], "d; visual=unclear; refs: 9d634bef35574344af9729e0cc08bf97
- **235.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [304, 491], "release_at_end": false, "star; refs: 79aa429c53b44f3da58669c5ccf69f63
- **235.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4708; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 308, "y": 491}, {"buttons": [], "duration_ms":; visual=unclear; refs: 671cff0bdc094395841dccbee9e965f8
- **235.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4716; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 330, "y": 486}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1211eebf015444b4acba15523ea8d414
- **236.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4724; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 518, "y": 467}, {"buttons": [], "duration_ms":; visual=unclear; refs: ff245b5ecdd84f94816232db0e8745f2
- **236.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4732; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 586, "y": 478}, {"buttons": [], "duration_ms":; visual=unclear; refs: 850f51b5a7ce41c3b9f7278e95dba92a
- **237.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4740; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 577, "y": 477}, {"buttons": [], "duration_ms":; visual=unclear; refs: fc5f7cf438484c94871b7dd3c7860d28
- **238.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4764; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: eefe2ac0d1f4480ab86c89f2cb197c0f
- **238.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:4768; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 243.8s; refs: 65cdb8adc70e4de58fed6309d295614c, b8a6f2481c8048b9be82ff05584f872a, 33ff1d378450498aa872e1f65266f5c7, +25 trace refs
- **238.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2a0786684000441e834032bf2eadb527
- **244.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4880; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 534, "y": 473}, {"buttons": [], "durati; visual=unclear; refs: 1fcf5578a9154fcd9ce459e6a0ab764c
- **244.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [534, 473], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: def3eddbccf14675a2874db5eb7d1c12
- **244.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 50b4cce3d739405395f907d0fd509a15
- **244.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 245.2s; refs: 219247af5b094016bdd99b6aea52a76d, a431fe401eed45d5832465487cc3bb10, 3d7efbb4ba8c48228170ad78ea962223
- **246.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; refs: 778038e78ec642ac8523c2842bdd7461
- **246.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [534, 473], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: f50a85715a024610a00117ad14b2c725
- **246.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["right"], "x": 534, "y": 473}, {"buttons": [], "durati; visual=unclear; refs: ca66385459364966a0398180b624c58d
- **246.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 534, "y": 473}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 248.2s; refs: 08c5de9f1a2646d8af1676d481fb4935, 6593950ef18c406d862e1bde8fe61985, 5b0e0fe66707457c880b21898870ae03, +2 trace refs
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 540, "y": 485}, {"buttons": [], "duration_ms":; visual=unclear; refs: 58fbde6f17084ed0a7898033e19d597f
- **249.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4988; action={"params": {"dy": 10, "x": 550, "y": 490}, "tool": "scroll"}; visual=unclear; refs: 3f128f28150d40c385c7138cc438d51f
- **249.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [550, 490], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 8a25fdca3386443e93fdc08a033e493b
- **249.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fca3e57337174a41ae184e58775e6a22
- **249.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:4992; action={"params": {"dy": 1, "x": 586, "y": 516}, "tool": "scroll"}; visual=unclear; refs: 93dc6910a64940c1a90e218a609674ac
- **250.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 607, "y": 528}, {"buttons": [], "duration_ms":; visual=unclear; refs: 61c95e7ea83b4fde994b6bf5eec2e18e
- **250.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5870698ff72348538754335f914f8bf1
- **250.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5016; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 561, "y": 538}, {"buttons": [], "duration_ms":; visual=unclear; refs: 49180e0c3ee14c7faeecb81a15a1657a
- **251.00s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5020; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 0ae447c314b94c39861b9dff260c4363
- **251.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5024; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 32 times through 257.4s; refs: 280f1d11352542a2873ef23809f1a650, dd40dffb7f424eeaad3aabf6da312fb5, 7e6f513338814b6580309ac6b28246d9, +29 trace refs
- **257.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 461, "y": 549}, {"buttons": [], "duration_ms":; visual=unclear; refs: f170dedeab0545d9a4dc5c08fd7924ca
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 449, "y": 568}, {"buttons": [], "duration_ms":; visual=unclear; refs: c9b70c592d854959b87ad305b1038345
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 434, "y": 560}, {"buttons": [], "duration_ms":; visual=unclear; refs: 52ba862e7e7a4653bd8e46da2d1bc668
- **259.60s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5192; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: d640df4181f34affaf7918a6b9ff5d53
- **259.80s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5196; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 265.2s; refs: 91cb5e9e35d144e78799d13fc2be9ea5, 277417aac7284d9e830c7576b4bcce73, 38726c88e9a449f1befbc9d721af6263, +25 trace refs
- **260.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2c2e3844ef1f4105ba0e5c080e9a36d1
- **265.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5308; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 363, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: b202b431e598482d9b6efbb41b4e70df
- **265.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2072eaeed4f040ab99829b6d4c33b032
- **265.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5316; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 368, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 56d5e054258943dd8e64eb2ded3ba69a
- **266.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5324; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 368, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; refs: 876ee140813c479cb6c64448c46face2
- **267.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["enter"], "x": 368, "y": 522}, {"buttons": [], "durati; visual=unclear; refs: 58b7a30f3772409188516c2e3d8f741c
- **267.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [368, 522], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 372b2a27ef7c472a97254df92f1717d9
- **267.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 368, "y": 522}, {"buttons": [], "duration_ms":; visual=unclear; repeated 18 times through 274.4s; refs: 9d15adb4cadb4cd2bbb1752c6758f8dd, ac2278b3118641628acbd163e4047a43, 71b0fdbdab9245829a7b0b3c3c29aa7d, +15 trace refs
- **275.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5508; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 368, "y": 523}, {"buttons": [], "duration_ms":; visual=unclear; refs: 6dbd949a1c1640e7878d167f70b53c97
- **275.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["middle"], "keys": [], "mouse_endpoint": [368, 527], "release_at_end": false, "st; refs: 4c35979ca94e4d48b79e600a0acc3407
- **275.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5516; action={"params": {"steps": [{"buttons": ["middle"], "duration_ms": 33, "keys": [], "x": 368, "y": 522}, {"buttons": [], "durat; visual=unclear; refs: 16aece1f5bde4137a33a2c69a4198b8c
- **276.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5524; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 369, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: f07a35544d1e484a936e644dffef6f37
- **276.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5532; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 369, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 277.8s; refs: 428ba1504ef141bdbfb947cdcb196fde, b4d5b7b03d5c4a89945f90c7490c8b2e, 1a9a8681644a45f2b8d3f56ca2a9bf32, +1 trace refs
- **278.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5564; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 369, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: c5c0d6fe302d49b99cf4065bb7c0d8fb
- **278.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [369, 521], "release_at_end": false, "start_f; refs: d002388bf4ee4289aebb0b1970850f87
- **278.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 369, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 45845d3265fd4fd49e9c70cd50da4aef
- **280.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 369, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: c7bf97ecb9604645bab0ceddd5cfc377
- **280.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [369, 521], "release_at_end": false, "start_f; refs: 84fcb3b5dbfc43508fee708bf021f41c
- **280.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 369, "y": 521}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4c89d99ed03b41d897a7940cdd253cdc
- **280.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5612; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 369, "y": 521}, {"buttons": [], "duration_m; visual=unclear; refs: 8fdf6a84561f48739fc39800497f8a5b
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 375, "y": 520}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1e1d91cb3ae44ff9afead6e04ed2175c
- **282.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5648; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 410, "y": 506}, {"buttons": [], "duration_ms":; visual=unclear; refs: 063865d80dfb4be2933d2692217b86db
- **282.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 421, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 8258f9b7aadd403198d753932b7a3bf4
- **283.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 421, "y": 508}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d683b871dbd4b06ab7267380dcda96c
- **283.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 415, "y": 513}, {"buttons": [], "duration_ms":; visual=unclear; refs: b99155bb7424455dbeb86b0d82cdbe65
- **283.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 391, "y": 519}, {"buttons": [], "duration_ms":; visual=unclear; refs: cae745408e9d4ef0995565a98e476b32
- **284.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5684; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: b49dfe1eac6940a786c4d171b0a328d5
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5688; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 28 times through 289.8s; refs: b597feef01b34e92914dc5ebc106ad54, 2fdc00939ccc4acfa5019f9e287d39f3, c83efd709c62418785542efe8066c6c2, +25 trace refs
- **290.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 325, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 33f8caa9ce7248d09adbec233f729225
- **290.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5808; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 329, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 23ff85b7a0c8453bbbe7edd0c8d01fe4
- **290.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5816; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 331, "y": 534}, {"buttons": [], "duration_ms":; visual=unclear; refs: 846de5b3f30443fab6974b9a699873bc
- **291.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [339, 534], "release_at_end": false, "star; refs: 28fdd15b9f9047f0beeff4901874f748
- **291.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 37d63a3622e6496fa8fbf32c04c4bcc0
- **292.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5848; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 333, "y": 569}, {"buttons": ["left"], "d; visual=unclear; refs: 3eed8b59362f4a46a0e9d94cf7a8059f
- **292.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 81cc33fead4d472d876868aeb956c9b5
- **293.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: fc725b16ca6043fc9463705da948bfd9
- **293.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5860; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 355, "y": 640}, {"buttons": ["left"], "d; visual=unclear; refs: 47bc2ffc94a84d0fb6e6a2676ab0daca
- **293.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9221f9b375a24ff7bd3ccc355a160ecf
- **293.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: a218ee1f91264c96ba4049ee6e5ef8e9
- **293.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5872; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 427, "y": 684}, {"buttons": ["left"], "d; visual=unclear; refs: 1d710a9e8c064ae289591933faeb9dbe
- **293.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 01aec9e3ad3044099ab419ebfebdce13
- **294.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 6fba7ca7aee4494681b8856365a86a88
- **294.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5884; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 407, "y": 645}, {"buttons": ["left"], "d; visual=unclear; refs: 6b7ffaeccff34933ba9139ea0778244b
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 496bb9f8d7224182ac54be4af42ac81f
- **294.40s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5888; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 359, "y": 621}, {"buttons": [], "duration_ms":; visual=unclear; refs: 966ee65922c749afb99fb5e6be7d7306
- **294.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5896; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 409, "y": 639}, {"buttons": [], "duration_ms":; visual=unclear; refs: 67c1fcdb33f8431cacd0adafe04d813e
- **295.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5904; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 395, "y": 660}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3047f7613f5c489e9912f084a7716b31
- **296.00s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5920; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 360, "y": 679}, {"buttons": [], "duration_ms":; visual=unclear; refs: 5ed87471e4c247b2bf559e72607be86a
- **296.20s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5924; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 398, "y": 700}, {"buttons": [], "duration_ms":; visual=unclear; refs: 9a06c2dca5ce4aca88b85f21b1b00d0c
- **296.60s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5932; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 428, "y": 709}, {"buttons": [], "duration_ms":; visual=unclear; refs: 4f126fe534e94371a60b598557d3a627
- **297.80s | G3** Final behaviour source=lumine2; obs=gga-1:cavebots:5956; action={"params": {"steps": [{"buttons": ["left"], "duration_ms": 33, "keys": [], "x": 574, "y": 752}, {"buttons": ["left"], "d; visual=unclear; refs: 988976ae13a146b9a890fb47ae2ec80d
- **298.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": ["left"], "keys": [], "mouse_endpoint": [574, 752], "release_at_end": false, "star; refs: eb7b5785466d4ba0b66627b60623549b
- **298.20s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5964; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 54e5972176144d60b55aede973a02b6d
- **298.40s | G3** Final behaviour source=cpu; obs=gga-1:cavebots:5968; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 8 times through 299.8s; refs: 4226f5338e5d4165830872fc2049ca1e, 3b8d0da1f0be4c3b851adf1ccab6ec9e, cb91727ffef64a94a821eafda211c355, +5 trace refs
- **298.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b954bd55c6a4acbb28c662541480f1c
- **307.09s | G4** Inputs released during interruption; refs: 0347f7e798ed4ff8b85b501c2e8db5db

### off_line — lumine2-cpu_four_games_300_seed67_promptfix_02_r01_04_off_line_off_line

- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:off_line:8; state="title"; refs: d5330f08dbef4d3aa7c174c63258efca
- **0.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:16; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: e2988047f9e3469ba766852d58cdf879
- **1.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4a528097021a483e8e37513ced43df4c
- **1.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:20; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4c5b7689d3474bd7820a9f4667d63578
- **1.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f30ede3550f648d4932c8d5c6dd27327
- **1.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bd6d33d518534ce79a228df0690fbff0
- **1.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:24; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 1.8s; refs: 2c036565227d4ecc8f9a552dd133ceba, 35a82c55271c4006bda5317d681074e0, 767b7c14361c43fa98cb46847315e624, +1 trace refs
- **1.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9a353990d55d48c4b419e700fc666e9c
- **2.00s | G2** Lifecycle title->active; obs=gga-1:off_line:40; state="active"; refs: f7baab75f081436ea5f2d9ebad2a51dc
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:40; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 87523756242f498db3181993a19be43e, 1fb773c36d454d9998a5b0235bc0c2cb
- **2.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c89d6227adf7459a822ecb2e0482d129
- **2.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d04a2f070812434b941f007f7ef5ae95
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:48; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4c077fb7b1f54a8cb66fb4930891990c
- **2.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 52}; refs: 97211c2e7d4a453b9b05a25bed17ed98
- **2.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b60be842653a4452b2e37a2bb7c82ca3
- **2.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:52; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d205eded3fef4b2392ccb7e32fcad11e
- **2.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e93b00be7b34a1fa9f50fe8b3681ed3
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:56; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0d890d320d354d76a637f66c18b32ef1
- **3.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c19b438c377c4d9f915ae3a3c786b2cc
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:60; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b106268e80184dfb80cb002cc0a80813
- **3.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ce3d02fa3e304ca4a77a7837d1830563
- **3.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:64; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ab673626638a4c37b21c8e5e6d5fc3c1
- **3.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1001d22da2614decbf496e023c7a938c
- **3.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:68; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3d9af05fc474087ae0372dd5e412a01
- **3.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7e55bb32d91e416e882e06ab25890aa8
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:72; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 3.8s; refs: ae79fc9e95bf413fa43efef0646ad7a4, 1c9c89be08d3485697d68ea5444b02e6
- **3.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6782f49d7b3c48a89bfa390f41afda5d
- **3.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9448139b6eaf4999b12540249418f5e3
- **4.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:80; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3d4ad2442c56449e9687a2e3d0045d7a
- **4.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 84}; refs: 98494eb3feb446c696899de653513aee
- **4.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54f11c45b979435786c1e61a1fd9bd0b
- **4.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:84; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 50d4df6432fc4241bf45c0f49ce9a5e4
- **4.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dda715cc0665497fb44b751d2c498868
- **4.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:88; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 70e726353340471cb623801b7b093f5e
- **4.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0a334f16913e469694451d66b0f70761
- **4.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:92; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3b4f6d5687c4055b7603f8620506f20
- **4.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6599cc579fa54971b3268e6d677c24c3
- **4.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:96; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e11884ff64854fafb9d179ab11e85819
- **5.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6b1668bf4e254b53aaace55f42b1dcad
- **5.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:100; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da5e77af2f214bfa9408f2d6194a1cab
- **5.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 76217b7df78242c4ad28114397ad2ac8
- **5.20s | G2** Lifecycle active->title; obs=gga-1:off_line:104; state="title"; refs: 6695c6dba9d9469bb06e17d243184ac8
- **5.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:104; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: af6ab462970540e1accc92e928ff6045
- **5.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3282fedffe2846aeb0cffa3c6938e460
- **5.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ccdf9fb6a38b48d1a2a5f908b54c6692
- **5.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 6.2s; refs: 4a5ac94630754846b7fa707db624e0d5, 9b6a7fa85dcd403683a548ab30609417, 6456677536214b8c85609deb50a5f4fa, +2 trace refs
- **6.40s | G2** Lifecycle title->active; obs=gga-1:off_line:128; state="active"; refs: f3f2b24b59e44c1f8c3f755377f000c7
- **6.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:128; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 6.6s; refs: b8f5b267277540359df8af91e8109703, d3aadc0d355841e7bdec4d9fc35643ca
- **6.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 6c12a1d2414949f89b4968b51f4ce9da
- **6.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:136; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 0ed7899d522242779b9de6d204d7c485
- **7.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 140}; refs: daaa151aba764ad6ba23c4bb1cb8d19c
- **7.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dbbef648d0ae46b8b5c6a0c9d6f412be
- **7.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:140; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 12 times through 9.2s; refs: 56f11a3d24a64f27b0e99dbd9354adbe, 277ffa174a8c495482333374651aca19, ec076fd082b04ea19ca102629bf69fb6, +9 trace refs
- **9.40s | G2** Lifecycle active->title; obs=gga-1:off_line:188; state="title"; refs: da592e1c73c9454f8576555822adfc0d
- **9.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:188; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 27e2248ce85845d59ef60765a8bb7dd4
- **9.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 62e6421790d04751941669e136f3c18a
- **9.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8a3ad2cd6aeb4b4795ac1de28cd2873f
- **9.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:192; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 10.4s; refs: d25b31228873447d8b280d7187fb792f, 5b005f13763444b5a3d9b9651284c5c4, 96f8600461f34d1ba5f33986691e2ed6, +2 trace refs
- **9.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a6b10abcd0142998c552b9966430de1
- **10.60s | G2** Lifecycle title->active; obs=gga-1:off_line:212; state="active"; refs: ecb669304c0d403192d194ce2827e873
- **10.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:212; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 11.6s; refs: 9713f06203e84944a4568dd41b742376, 4219f8f2f1d9481d8ddd34a14b3299a9, d05a74260c804fd8a71473ff8f3759f6, +3 trace refs
- **10.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f746e6d90a4f487c86800a2374cb639c
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:244; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 73fdf5c8010441fe929cc0c5b47b86de
- **12.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5dd23d1b2091492fa2ff36711f01bb0c
- **12.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: afef1764d2e1487ea9b0f3217fe966e3
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d13d6a92ea0a46f1ad68e8b382440e7d
- **12.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1b22118c2a0f424ca014bf583b645e36
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 676ff900c7ae4e188af6bb7f1d322aa2
- **12.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 256}; refs: 2733c507ea6b4abaa0f6e3a3213e2d7a
- **12.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7c69c3bc03ff44afb05a660024ea865f
- **12.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 97deed65dc0a485b9d5e0610cb688bc9
- **13.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34ef392e41444a898765e8afe3827aa6
- **13.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: cb99dd361d3d404bbfd54f3c3e9e8b67
- **13.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6fcfd9e067c44a2398a29564ebf9b8a5
- **13.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 72ffb3d40bec4b3eb59ba31b170924e7
- **13.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 122bbff02dd54365a7f80eb0d3e5c854
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 64ea2e955b09432b8953a959e6defb1d
- **13.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 37cdfa55fbc143a8b0db3f6e2e359578
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 23e61c2fe54645fb88c46b8e38c95647
- **13.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ec5946bac3b54c5680f85ad338d05e76
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 0b4f1848d87040febecb919bb0b25d88
- **14.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 520bb0f8dc86461b82e7159fee687cb6
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1c30a2f8f4d5421db1af14532dc66da6
- **14.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71caec8c7f0345d9b16212593d1b9906
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 848cffcbf43341d6bd9cfb046e67cd2a
- **14.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8be5f71df6c042be8e28e0fa4efa8077
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0d75a84fff494d29b5778ab2f12ce674
- **14.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f635476f51ff4383a9479240d2bda304
- **14.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 26ff6bbbac49404d838a6b891e05cc56
- **14.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6cb71aa3d9ef43298a12fec8c50ac14e
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0217ab3526ff43b1bbc86f75395eeea1
- **15.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 03abc449c2f44aad96995166e5486c1b
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7c49bf796b57452484b466809f9c1f81
- **15.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 220aa8c1632b4d2ab080861bd4bda3fa
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8ee5b5c4bc344bf6924e037a8e32cfb6
- **15.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f24b4c53635743b7a292dd4ec54cd2f9
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 30f06109296648c590177981cabb1ded
- **15.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a2bf788e3d454627b13f7d9f9f037df4
- **15.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 572d435eb12340d48eee68b33934fe08
- **15.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b86c33acd6354b5284c9c411b01c6cc9
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7a9669c34e6943fe8fba48c0b159fabe
- **16.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0bc760bfe5014c0e97922ed3840d12f6
- **16.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2808c8775d5240489368392ab7daf132
- **16.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 72f3f5519d07437db4da23f6e2fb2ef5
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: db1384c0b8a0439db44143acde421e8a
- **16.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8b73a47736834cfbaebfc1933f6134c5
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b021b5945124e9db9a3d3f3387391ab
- **16.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 446b862bd1204cfba2f4150e7013d20b
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 48767f5543774cf0b0941883b31acc53
- **16.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 02ad95eed2774068af78c4a3302c6db9
- **16.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 85f78fff4d5f4e70aadd08f8fa1c2815
- **17.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 465e73620be7419280ee2af7d60586e2
- **17.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e6058a469665415eaca26b785c83fccc
- **17.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e23406a18b2347b6a887a19a8ea0393a
- **17.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 17.4s; refs: 732584dfd5724ca99f49f4c5f9a5e674, 83c4cd499275451c8f17dc276370408b
- **17.60s | G2** Lifecycle active->title; obs=gga-1:off_line:352; state="title"; refs: 14b626212cc346728b84e26b4bba85d8
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:352; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f18da4d58a064fa88ba410966395da08
- **17.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 26f5dd68a9524f2494eee7cdeca4a378
- **17.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: daf5fd3d5559414e9455709d275e14e4
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:356; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 18.6s; refs: 9e4d51a023f24ebd9519f950af17c204, 758f0daaf4034acea5645216bc6f11e6, 2c7217a83f6c4b06884bacd18a81a73f, +2 trace refs
- **18.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c2fb47dd13c941eab2b8a1cac1baabdd
- **18.80s | G2** Lifecycle title->active; obs=gga-1:off_line:376; state="active"; refs: 54355aeff40c44109d6faf08a75d85ac
- **19.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:392; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 22.0s; refs: dfad9484bdfb4bf38fd301d2648d0770, 830c1f86cb084407a23a75a1822b105a, 1cb1a8c9316e4392a3df7f355acaebeb, +10 trace refs
- **19.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e848e159433e43af8a48e35fd81e6e85
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 93d8c5bdc4a64a5cb06f785e4e89b045
- **22.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 448}; refs: 493b0bb9b91540158505986013a8610c
- **22.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: acdb7c08ffa241d2b3ccc0689b99eb0c
- **22.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: aec80c456b2340f4b83e41ed3c587b78
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 71357e2055014393a38605256297861b
- **22.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d857e30ace643d088162a95f52dc5cf
- **22.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8855c27a794f459a9c5566627b8b4aea
- **23.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 74dc1b2d048241f48f78ac8b39f150e7
- **23.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b67abe79e4084ffd97d33065f2154843
- **23.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0507af237f2c4eb98dd84c87181460ee
- **23.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 090141d5d1774b15b8873c705643816b
- **23.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f03421a2fb454bfba0781544e471bc29
- **23.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9f00b0e2eafe4076871d7ab1d08385f3
- **23.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a886993afa7f42bab5e7c6ca399c4690
- **23.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc21fa39011345e799690d6591835810
- **23.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75dcb04d23884257b8e7b865f4ae11a4
- **23.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: c2b999739e5d4e278cf43904003c785f
- **24.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5905c0b6827d4ed4876a840090a1ef0d
- **24.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad2d79791d054eb49b6f78bdc456304c
- **24.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 057fcc968e2c42549086138dfae649d0
- **24.20s | G2** Lifecycle active->title; obs=gga-1:off_line:484; state="title"; refs: d36fbbd6cf3141739c2db5fd0b58c016
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:484; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d7d23daa1c65475da10318fd0e6f2c1d
- **24.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 954f9b3e707145b388d253b53ab0ae0c
- **24.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 4caa123984b34b6a84c87c5b549f7947
- **24.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:488; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 25.2s; refs: 2d66c3921dfa4241a1b2fd2ee690c554, 9a90980a1ec14280924ed1375b66f8fd, 1ad1fbe6b36c4967a67eb0362ec1cb18, +2 trace refs
- **25.40s | G2** Lifecycle title->active; obs=gga-1:off_line:508; state="active"; refs: b55d87919b224bb0a2d737dcb98e3a2e
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 6ed8e4fc35ac47ecab7edc3b6ef2ae61
- **25.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 512}; refs: 7dcdcacc353e4d77aed4668ecbe60695
- **25.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 95ddc662cd4143ffb59e2ddc0154897e
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d15eca1a72794de5a2b95a89eab17f91
- **25.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ab6696418ce849d8aff7faee58287ece
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 72af5498db0c48bda04586169ac0cb84
- **26.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c77adb26ffcd48ac985a48caa9d783e4
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 154fa62298754efa93a3c07f66ef9503
- **26.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e52d5aafd794b88b1458de0b6593383
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:524; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 855d11b252914560b79e242a462500ce
- **26.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af753fe73b724cca819b4c2188a68f82
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:528; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 710fc3567a71403e849b1f093702dfda
- **26.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 24a88fbd841c46dfb6283068eee08858
- **26.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:532; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ddea0848d8d149e3817d200c3b2bcef9
- **26.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87da6ddd88c44b559ce9083f7f2b4a70
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:536; action={"params": {}, "tool": "skip"}; visual=unclear; refs: be5555cbf1b84830ae9e46ea327efa2e
- **27.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5965b0f821014dfd85bc2cab960c1ae4
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:540; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3a669f516992419f93e4b2ab6a4af975
- **27.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9ae6aaf4ddc24ee8a852fae09d2190bd
- **27.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 28.2s; refs: 4033305502484562a106f2fb3f89cd1f, 78ec4b17f2bd401e973bdd6d5170df82, 7eb360be745b46dca3f1c8f5de0b871b, +3 trace refs
- **28.40s | G2** Lifecycle active->title; obs=gga-1:off_line:568; state="title"; refs: 6cd800e647c043f2b33b65771c1bf0e8
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:568; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7f927ccfd2ab48cd8952ee243c898d8c
- **28.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 780585d698004d8ca538357e8705d699
- **28.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a20131d6eff54fb7b54d9ae3d7bc4bbc
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.4s; refs: 51a95db443064e2f8be165cf36f0a390, f5aadc6a2f214d92b1962d7d64e32eff, a403cfa49fd74e679a6d0761e3121629, +2 trace refs
- **28.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 359a11551eec4ccf920c25a611888739
- **29.60s | G2** Lifecycle title->active; obs=gga-1:off_line:592; state="active"; refs: e306e7589d3b4cc686bfd3d3cfea29a0
- **30.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:604; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 30.8s; refs: 8588aea5016d4b90beac007eb1dfc318, 8ae8470d5e584f06b63d4a933009c631, 7c67da865cb341019ea5fabeb048cc50, +1 trace refs
- **30.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2350b8991cae4f2e972b04e604143159
- **31.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: ebb0e83dd870489caa95a716e7c492bb
- **31.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: da1732b8efc24537bece458eb9f1db42
- **31.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: a3a439f6e80f450489a59807270f8b27
- **31.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 4e840802b65d4bd8b13f2b19e149fee0
- **31.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 32.0s; refs: 57508148a58645668f3d5a1b266dfbf4, 4605c2aa89ae4071b25ad2173cf61887, 97e1b05801d3443b957e44db35ba87af
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:644; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 9c0fcfb818f54389914256877a4c9306
- **32.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b5c1720117474ae6a5f828ca6f7d07fb
- **32.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6a90321f0d5f4951ae63ab980be6b518
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 42dc452ab4514e2bb929c4aefb29c06e
- **32.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 49623bfc92324facad196d3e84feac55
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:652; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 34.0s; refs: f58245c25c3d4a528b20e773fdaf6322, e79385a77c5441bd9a13f73a61da7d22, 0ecc5cf2944643a6a9b907310e560ba3, +5 trace refs
- **32.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6cc75961f0c24f6cbea29ab5a8e0b846
- **34.20s | G2** Lifecycle active->title; obs=gga-1:off_line:684; state="title"; refs: 78dbf9c279664732b8dfa28f8cf51b80
- **34.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:684; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8e76010f24a649b894785bb692eca287
- **34.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: c7dcb136f04040af8b53062b1e7f9dc0
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:688; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 35.2s; refs: 76b6a500ccc6406ab3610d864178f8e1, e1acab6d3ff84136b90960ca029cfd71, a7a136928149413a877d4173d5d3265a, +2 trace refs
- **35.40s | G2** Lifecycle title->active; obs=gga-1:off_line:708; state="active"; refs: 1a04cfd57bfa4254a0b1c6a50423408a
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d15ea489a0e44afa94be7d89992f22bb
- **35.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 712}; refs: 0ff8d5b73d054ce2bb69d94cba3b4799
- **35.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e667334bf08a4195a17ebbbfd362bc25
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5b22bef2c6bc41f99ae4dbddc35d46a5
- **35.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1de4b0e51a8041f3a89b810d57e88e2c
- **35.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0965aaaccabc4497967cab262a94ab16
- **36.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 42b6ddb18e2f40b58aef9a6f117c3e8b
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 877d6f6ff3d145d988651797a314bea5
- **36.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b42bff6afe94ce58e772b18be289f90
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:724; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6eec1b24535b453895025350492cfebb
- **36.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 74991102f6b44e6fa424c035146e3c24
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:728; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ef181d85b969482fb94e147115a567ba
- **36.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 275bdd619f9546718dac7494abf3c495
- **36.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:732; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 37.0s; refs: 3c9e0df136e54da1b8592c0876e43d45, 5844333e71c140a4ad8cdd0363c7931a, 7f10806754a34eb39d51f3a98dca8acb
- **36.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cf0fa8a42e0944fdb3b12260a376aac2
- **36.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 766c07d9ed314af4bf97d93aedaff61d
- **37.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 40.0s; refs: b02e0a62f2164f66998fc6824ea58391, db362ff50feb43b582b9681aac3c7a61, 4747faaf80f14d78917e1ec77246e19b, +7 trace refs
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b0124b8f6f5b4306b2cc1f0910ed320d
- **41.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 42.0s; refs: 7fc5f0217d774239b0a99098c53cdeab, 0326fd0b3ba04e2a88546a91432c7657, c0aba220943944d0a28494bc5e26880b, +2 trace refs
- **41.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: bbedf8b4455b47dcafbfdcfe551db5ac
- **42.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:844; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2ca713a031a747e09f7ffd4f117f3ef4
- **42.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 848}; refs: 11508de9ddf34c988271ad968e333b42
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d54d0ddb198e44a692f67efe9e9c0a86
- **42.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c37f485b893b4375bc0789164b54891b
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: a60617eb59db4a0ba39ef0a55d0a0f10
- **42.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3406d42e3a3148e8b690f014bbfb4131
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 376616f0549243f29b42f2c70987ba13
- **43.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93365b37d34947b1b55ed638b335143c
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6f23d1fa2124468cad3c9c53bf0f2986
- **43.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3843028121f84344a762c4accebdb363
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d8b8c43a69e940a0be4af7f30d7bbfb1
- **43.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 816124312c2948848406b44f04e025bc
- **43.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:868; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 44.8s; refs: e0a955796ca8415a93fb61a6cdb858fa, 5183a60b4fd2437f83cf2a4b2e9d7c32, cafca6c0943f4b52af174fcd18d6516f, +5 trace refs
- **43.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 414b34d193a5490cb5c2f820159eeb07
- **43.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1f919c92cfe465ca438da5c95b728cf
- **45.00s | G2** Lifecycle active->title; obs=gga-1:off_line:900; state="title"; refs: cef424d3368248059a5fbf930d9ef1a3
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:900; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: d88f4c8914a6421a916ade1675ee8cb0
- **45.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 8729a9df8ecc46f8a1acdcea5bcc8c83
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:904; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.0s; refs: 69d951de338b4ef4b6b73e3499e3fa46, 354dcedda94d4cd5a3332b8a1c9050a3, aa3fee5d17984d9c985b2d41080af0ee, +2 trace refs
- **46.20s | G2** Lifecycle title->active; obs=gga-1:off_line:924; state="active"; refs: 22c82229e0554bf99469f0b011f9d3fb
- **46.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 5b488dce29cc43f798b4d5b2188a3b84
- **46.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 928}; refs: 05fd3c76b826438cb00e5de63b7587ba
- **46.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: be750c44d0264014b393994c77d40257
- **46.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 931e12e5b1b3425baee9c3fed6db7e82
- **46.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ef45d5febfa94b78b0e83eef0ba5b5a6
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b5b78416a97a4c6bbb32288bf622d4b9
- **46.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31782f7f04014a86a35de71a4fb25aa5
- **46.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63983aeb82fb4d56ac7785b7318aee12
- **47.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d1802896bc854c46b28a0b378a4c02e8
- **47.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:940; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 4d2a9977ab274d7e94f2112a09708f42
- **47.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a50d9bd1689a496aa4b3891d0fea3cfe
- **47.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:944; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 320, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 39c19e7264cd4613a047ad771cf128ae
- **47.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [320, 320], "release_at_end": false, "start_f; refs: 2a71827e74ed4dc7a3ed24e577237127
- **47.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:948; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 320, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 48.8s; refs: 239e10b536a149de9d658e8e269e81a6, 548b3f1af9df4089aa332f38ac0b955c, d8f75bfef4804b588dea111cffccaf9a, +5 trace refs
- **49.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 319, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: dcd3445de46c4cefa97aee81c371f696
- **49.20s | G2** Lifecycle active->title; obs=gga-1:off_line:984; state="title"; refs: 22989485a8a641f789e0eed74233284c
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:984; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: de3898ea68ac4d57bd79fa5c58f1a1fe
- **49.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7d02686054594a49a8562aa0a2be246e
- **49.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c33edc9dc6094504aad2dfd091ba092f
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:988; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 50.2s; refs: 2f543d6a3a1c4ddd822fb5c2ac0b0abe, e2ae3233eb5347fbbc1498222f027a8c, 7b1c85cbb4724c0a85da5acfc35f076f, +2 trace refs
- **50.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1008; state="active"; refs: 7220c7135a9e49cc89c4d66eadbab447
- **50.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1008; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 52.0s; refs: 27cbf428137a421eaec38dbdfc71cfa5, 3fa1aa3d98d6478f87f284cffec0d238, 70a76e746f9e4d36aa8d421250ba5250, +2 trace refs
- **50.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c07c9e0655204fb3bf1ac2382a600c99
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1044; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: d6bfd9d22fad4c67af566fa7b5eb56a2
- **52.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e989156599164d5bac46f2202355298d
- **52.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 799075816eb2414a8234c66ea43d95da
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b3617aa4b3e64001834b94814dac8a85
- **52.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10b4e0d5333e4718954556d9aace3c62
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1052; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 57.0s; refs: 7051184cb5fb4c9cb5aca594fdf169a0, 0c86436be2f349d8bb391d93a13e132a, bf6e4bdafb354e1f9d9cff6ead2c2c90, +20 trace refs
- **52.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1795bea2e4ee43eeb3c17041efc30352
- **57.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 3f8e8cf65df74829929efc81e2d15cc4
- **57.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 802e3fc3106b45dfa6fc8793d078ae44
- **57.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ebc38f62e3d7432e9356e33b63e8e24e
- **57.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1148; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 58.0s; refs: 5e007b4344dc4ef289f27032be5cf2de, 7c564c089a1a45fc8c1c6becfb0608de, d568091c4d7b47deb32630eb33f0170b, +1 trace refs
- **58.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1164; state="title"; refs: 22fedb131f344ebb88a794b5c7a0528f
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1164; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 70bbd83cc89942f28a1b7d62a87f82c1
- **58.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f382dbc2dd004ae5b4b1d0cf9920ff05
- **58.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ab25fc35d3464dc78243a11f9e778354
- **58.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1168; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.2s; refs: f23ee729fa4c49178200c37773bda093, 44c110390422498cb1c7f3999f31c9e4, 9ebbc0a3c06649d2a6436f78f86b1d5f, +2 trace refs
- **58.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f3f39171150d4e3cb3a7053deb690053
- **59.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1188; state="active"; refs: 5d5bb07843e14aefbe2501f922858cfe
- **59.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 60.8s; refs: b540f0d544bd4f5c90762c207305317c, d96d1c2eed674d1185f92eb1d93f9568, acbd0c47d6414a918eb918081694ccb1, +5 trace refs
- **59.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eeca0e24771b442b8fd76d91cf5c1415
- **61.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 62.0s; refs: ef3e59faa2e446af9e8b10d5f24a4a07, 479047d9e42c46b89f5c5c7d494e80c1, d4600365da6e4d6a883f2412d3f383cd
- **61.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: e2d2c5c70ddf4dbbae7b15d62914cc07
- **62.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1244; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0f6fcf99240f475b8d14a0fc77fb4159
- **62.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1248}; refs: 26fbc2b7dcfa4a849b4d8fb0c877cc36
- **62.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1248; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 46dcb533bfaf4e13ab6c32854c4aed7e
- **62.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8633f27048cb4c62b1c870b1d2466f07
- **62.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5812b4e81568429abe9b3e53dc9dae8f
- **62.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e47104fce6a24a6c992e434d12241923
- **62.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e20ae2473f84bc2a043a282f4da67a0
- **63.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 89954ded731e4b3d84a014eb8b58761f
- **63.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: d9fe6f85dfa1484491f057ba5ff04a2d
- **63.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07face94a99043449489b42484cfb19d
- **63.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eaa26015bd38492d9688ac15c2f1aa71
- **63.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 69cce3b7d3864c319e8b62cbc64b110f
- **63.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1268; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 64.6s; refs: 07fc6be662f64a6590c705660828e945, d57c43e9f4a9423cbab6ab0b8ad8b28a, 000e477b32b84c4e9dcdbf22af97c4ad, +4 trace refs
- **63.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5b619ec961564fb7ae3de21995b8fefc
- **63.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8aa6a0e6a25346a79a132da78ae5f502
- **64.80s | G2** Lifecycle active->title; obs=gga-1:off_line:1296; state="title"; refs: 16ccb4913e884ce09ef5399bd2206ae4
- **64.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1296; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4cf8457f46c5422189a952ced20f4a46
- **65.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: e4a66501074b4fb89cdf2e0727f7074f
- **65.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1300; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 65.8s; refs: 427e320a5dee46f78400e5b0f2ce8b15, d3558917f17548d383805a4759dfb41b, 619369edd9c144bf8410e1835a301308, +2 trace refs
- **66.00s | G2** Lifecycle title->active; obs=gga-1:off_line:1320; state="active"; refs: bd240765632c4b65a6786842bc98d496
- **66.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1320; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 71769a09e94c4536a757f323ce40f9fc
- **66.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 1324}; refs: c0f2a8e1522542389d3dcaf3e79bbafd
- **66.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0b059dd80c184910b3b5789bd39fcd77
- **66.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1324; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e08ae2adee2f4af8b57faa5a49919199
- **66.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 601177e4b39c424c943c844a93c68b87
- **66.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1328; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2e8032d1407b4506a94a601b0591762e
- **66.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 47fd9a41fa1d48b5ae7bcfd88eac7b16
- **66.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1332; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 371e2a5eee5d46f5aca368b18559363e
- **66.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 995f86699c014144a688e4d795c5b40f
- **66.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1336; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: ce964a8fc0514f6f967e4f43fa6ea904
- **67.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3972151547ae400fbf00218bb99cf936
- **67.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1340; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57888d1b407a40b08a39f80aa85f3f39
- **67.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8e55e5aa90b64fdeb6ffebbac1998333
- **67.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1344; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 68.8s; refs: 566f785da4324ae68259cc64629de3f5, 1b8ef8e822ea44cea25d23f3910472e1, 23f07254d07d49eea51b65b90557d2b3, +6 trace refs
- **67.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: f033b69ee0b848dd8fcb9ea234da9455
- **69.00s | G2** Lifecycle active->title; obs=gga-1:off_line:1380; state="title"; refs: 1aaaa7598dbf41ac99e2ff4552325773
- **69.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1380; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: fdca2c54b7f0441d818d33df785c84ec
- **69.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 158a9deb87484c429ff96ad0eb4d1661
- **69.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8529dc858a4f44ca9091ab0aa4b58448
- **69.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1384; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 70.0s; refs: 4789c899f95b41cc8b84b2b424b4cb83, 25bb3d9e66d144c1aa7ef35d5678a354, 694ef14be53f4f739216f04f489a1c9d, +2 trace refs
- **69.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 75effc24ffb545f1b3ee4affb75c871b
- **70.20s | G2** Lifecycle title->active; obs=gga-1:off_line:1404; state="active"; refs: d9dc907166654a138e97156f981f549e
- **70.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1404; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 71.2s; refs: a8f5146cc45d4726995b2fea1503cc12, 00662df77d1e4c23b144ec09fb982119, 00ce2ae579dd4a7fb52c4e5a627a89dc, +3 trace refs
- **70.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 4d4e6c9bf9d3438899494388943bd74e
- **71.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2332465bcde54bb497d86387b7a12e67
- **72.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 6918052e66d241a3a5ef9aac2c195412
- **72.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1440; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c4cb983daa3743daa065fa515521b325
- **72.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1444; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 89a897c09f9e45ceb2f5df53d58ae63a
- **72.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 1448}; refs: 3c3c70ad06324c468a0a8418400fee43
- **72.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1448; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 53a18baf815f4d06b27edf0ca24c14b2
- **72.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6bbcb070ff274387b5181492e7a043a0
- **72.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 08eefc37d4c547ccb45b0de485c1e252
- **72.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a51ba3e506d4b389d84757e291f27c7
- **72.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ac89b848f46f4ff2aa9909892157858a
- **73.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b08f74d1c2be403a888f892d8bb355fa
- **73.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 875bd53a79114842b3ced196cf886bf6
- **73.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5e627915596747e493834948379afa9c
- **73.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c4c319c77f94b37b5839f9065cf2424
- **73.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b5a3e4bb9d864106a6d5a3b2aafd80f2
- **73.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1468; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 77.0s; refs: c7bf4254c9df4c0aa01e4315575e9983, 5bebafbc97a84c009f11ab80ef344843, 4294ea8321264e8495b9fb7f0f0e8780, +16 trace refs
- **73.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 7c1a3ae112cb44af8d8aff5ed5516f0b
- **73.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 47f400c2e310496ab85ecaa24b0205ac
- **77.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1544; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 319e59fd190647dcb1c45abd87eed8d1
- **77.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: b84d928e348845328d083e80f3d8327f
- **77.40s | G2** Lifecycle active->title; obs=gga-1:off_line:1548; state="title"; refs: a01cec65ac2344c68324f909929b2c43
- **77.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1548; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e3083cbc1bd1467b949c9f6740506517
- **77.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a3d4a2b6f046400e80a78a8b14743d0f
- **77.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 80661b1abf914e978aadd5abb7e39a48
- **77.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1552; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 78.4s; refs: d213a268cab5425fb688392eafbf0a06, 02ac11a730be4dec986447dc93784c60, c9784afabd3b4d25a47da277c89d67fa, +2 trace refs
- **77.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bd9ffeebd1a940cbac0bdfbf3c90184a
- **78.60s | G2** Lifecycle title->active; obs=gga-1:off_line:1572; state="active"; refs: e5fc9f8b70274ae899d2e3524816abb2
- **78.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 80.0s; refs: abe8c21f0c8244aaa5266f56263be66c, 59d481806a15489ca03951df515918d0, 7cbf6da97e8c497f888287bd162ff8ed, +5 trace refs
- **78.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2ecb15285a49418380babbc703331423
- **81.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 82.0s; refs: 1045eac014454b42aacd428015cf383f, 6ac0ca78298841adb774e949c06f6ac1, 628d63d091274144850c2efaad234794, +2 trace refs
- **81.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 0584008ed515420b8e7b44c8820a9bb2
- **82.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1644; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 5c956821d99b4cb4970db580265da20f
- **82.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e4b5970f3c794d13ae03d73d088ee0b9
- **82.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 2c8eebb3d0de4182afc1ed14024284a3
- **82.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1648; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5f4b50a596c9448ea4bd127f1858b563
- **82.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bc16cfa00c814a258ca579d0edb91588
- **82.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1652; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 84.6s; refs: f94b207aa0214a6a866e7f7f87e3b6cf, 7bfdb7f83d4b435e92f70a5234b5c915, 3328f819839645d4ba2360dc79051bdc, +8 trace refs
- **82.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3de37f0ac4a640baaceee59314e52571
- **84.80s | G2** Lifecycle active->title; obs=gga-1:off_line:1696; state="title"; refs: 9216b260f0e94813842662f8f69266c9
- **84.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1696; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 05ba01fe0c2440c8b2ac5a49efbacaa7
- **85.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: ab37abed94c9460dbf7291c1385ae378
- **85.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1700; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 85.8s; refs: 9e5334040f034780a33cd46dd3ccf598, 7364a322db784869af1bfa7f7b63d97a, b37defba3a834340a677576b98031b19, +2 trace refs
- **86.00s | G2** Lifecycle title->active; obs=gga-1:off_line:1720; state="active"; refs: d1d1a733c8f24000be9f5292d097124c
- **86.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1720; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 87.0s; refs: b0825be18b714bc3bb567798db4376cc, 1ab3847b372f416fa4d988a30fe87ee6, 78d7cac6922e44b4abfcce0ac32d8d02, +3 trace refs
- **86.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4fb5b479b4714fa7910afec4341ddb08
- **87.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1744; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["d"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: aa44f23f9f954086b8a043d2820cfaa8
- **87.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["d"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: b22953fb5d8c4974b9cbfb35bd9a003b
- **87.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 68d8fe89a243412f9708498f0b6d034e
- **87.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1748; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 88.0s; refs: a93fb75861654f129726b0953d65ee04, 5821a778b5c546fcadc7ea95a9631be5, c7505c7b169148adac533b018e18b724, +1 trace refs
- **88.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1764; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: a05ff1f8a0114b8eaf70ceda1e17da3a
- **88.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: cc0e6c9596cc410c8ed72532e3cbce07
- **88.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1768; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 14 times through 92.0s; refs: feda780ce28e4f8d919f2afc828b2cb4, 9539035690604cc290092309b723f9a2, 7a3df95e85444b1088f8f7eabade044f, +11 trace refs
- **90.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 21aac73674164768a2147fa4318c126a
- **91.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 882ca1def0f14814b52a5f0583f2f139
- **92.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1844; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5f914a43b1404ec388363da2aac1ba1d
- **92.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 1848}; refs: 88de66e60bd4497cb3b7fbf681b8f992
- **92.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1848; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4cf3f1c4032b4aa193962257bfcf5d6a
- **92.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e06c02e167fb4d11af67234fb0795ca0
- **92.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a1c29f02a98545a8a028924a50637da9
- **92.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7603f09059c0476a9365ad1cdfdedc9f
- **92.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b1d93cab828c438081b90df1a3435eb9
- **93.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9cf00c5bfac24afaadb5a286e28f7594
- **93.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fefadb1ec6db4fda8a01c6de91ad630e
- **93.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4b5a9e2d145c4060a445dac65684f455
- **93.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 98185f3e4db74c34b3adaa2006bec691
- **93.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f21118396f534870b62ea93b757dff53
- **93.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f15a2a13861a4d2b98a92184a693176a
- **93.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 506b251229784cdc82c244be8b453632
- **93.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: da915dc43b7d4d7bb37046cf7950a4f6
- **93.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b91b07f581ef443e9faa1d4d5a00fbd3
- **93.80s | G2** Lifecycle active->title; obs=gga-1:off_line:1876; state="title"; refs: ebb350ed91f34283af041f73ce2aec34
- **93.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1876; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 87e55b3e67cd4854bb05e031e69e86e2
- **94.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 628d6854a73f4df0898651991404576a
- **94.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 21783d4c261c43558701f0cff2f61d2b
- **94.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1880; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 94.8s; refs: 7c33cdc06a5645e8809933054596b3c3, cbcf744f47ec4a3e9d0135ccfded5992, bf714d97f0b34320aff255c6e290c5e9, +2 trace refs
- **95.00s | G2** Lifecycle title->active; obs=gga-1:off_line:1900; state="active"; refs: 8768bb34e9df4c559bf526fbe3959a37
- **95.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: d86771a3d3004905bba306badf5573ac
- **95.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 1904}; refs: cea73fcfa3b347f6aa050ad619dee59d
- **95.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5d432d7bf5fe465cb55ae3f10274c2ad
- **95.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 24a2b16fefa24c0f9f0993d01b933a05
- **95.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7cd26b72d106402ba15237f6b3e6a694
- **95.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 46f5d8da081a4599b662d49429dbebc5
- **95.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e067a0900a304d369bcba39f6df731d4
- **95.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2e81f8f143604485a5af7d2287fc9ed9
- **95.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5252dc883b324c62b5a2d763a235badf
- **95.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 589c0eb8cbe14ba09bad1eca0c0b9886
- **96.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d99ef642a954259b907b77cb21c0b9f
- **96.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1920; action={"params": {}, "tool": "skip"}; visual=unclear; refs: eebfc19731374c3790e1849b269803ad
- **96.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 605e58d9c9544aa69087720e17d4e059
- **96.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1924; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ff9530aec4784eeeb613b76ddf9cacd2
- **96.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80168e07506c49d4829177c36890d9ac
- **96.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1928; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a7e877f6071b4e418c8554699905b29b
- **96.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b0f88105bbae4744a21a3a0c33bda5f9
- **96.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1932; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 417e6e12aeb34d989826d7d3de14622f
- **96.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd11d18f8ca84d5cb0a7295695f2cdf9
- **96.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1936; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3194db1fce1440fbbe5633a15bdb0772
- **97.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fbdbb513a5c486fa202ac3927c750d0
- **97.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1940; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: e450a78381e24a6289dc0cbdc150460f
- **97.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 753d9ec4c3254bec999070654c929b2c
- **97.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 1952, "steps": [{"butto; refs: 9903ddd12ec54ae5843acacb6db90a44
- **97.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7f5642d0082149989b2a1b0b791fc835
- **98.20s | G2** Lifecycle active->title; obs=gga-1:off_line:1964; state="title"; refs: d346b06ef9464b76a72dc0ee51263539
- **98.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1964; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c032175f31f240f9842292b4ca059acb
- **98.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 64c82bc2b58b46ef891c029a6ca82ed8
- **98.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1027f5b5724441669b119f6eb5aa3496
- **98.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:1968; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 99.2s; refs: b52af57bfe724511ac3658065cb4a702, 09c844bcb66a482a9e6b314ba17dfc8d, 0ca29fdcb931412f964055e8a6c92efd, +2 trace refs
- **98.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6fde4502d04347b28580e7a4bb427c63
- **99.40s | G2** Lifecycle title->active; obs=gga-1:off_line:1988; state="active"; refs: 4f37ab9d50d944d0bcc861aaa3bab76c
- **99.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:1988; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 100.6s; refs: fca791693fc84ff6831648ee70f8f38c, aa128d2faf72493aa5930906a4dfbad9, 26b65a6a85574e21ad29bbcbb25d67a3, +4 trace refs
- **99.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 5d3fe7d30eb647529a8551cb39a3ee9b
- **101.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2032; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 102.0s; refs: 357bff8278e84da39faec25c36191790, 514a4da1f4154f7291cc95f7cae600ad, 863088b8a5fa4b6e81d813bc52d818eb
- **101.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 29e4021803d84a64ae32b7a6a3add2f2
- **102.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2044; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: afbf5dd35d354d02a52266b3b1acb15a
- **102.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a7a3ae2fa00f4d19b4a02000ace55b50
- **102.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: f8c86142ae6f4f9d8cd7ce4e2bd246ea
- **102.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2048; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 57f85fc256d24dbb9496049ec1beafd9
- **102.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7410fe94af04217a3a2388eab97844f
- **102.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2052; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 107.0s; refs: 8cf30cf237414feb98bac081778485f0, bc53f41b83324a2cb27c336a364c8b70, b81fd053e1d04e599396b55045036ca4, +20 trace refs
- **102.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 377b3a199af54ee387c52373ae5993a7
- **107.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2144; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 5653a5ef2dd7466da06d8ed809ae2555
- **107.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 5744337dcd2a4a378e13fb62b0305461
- **107.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08a996533d994e39a5759d3220f1f5b4
- **107.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2148; state="title"; refs: 4c34c1c333424828812a037bb9a7d949
- **107.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2148; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f9e6b27e5d8f422188dbcf4992eda1f4
- **107.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 8d67be7f8bbd4136b2a1fd8f9ecbdec7
- **107.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5042e0fc87f04694b92b761f0bc616e2
- **107.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2152; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 108.4s; refs: 615709c2ba57426797c51710cd82811b, 374f1b5343714d47b59eb2af4eb7bc64, 412313d99d7c4b5c89d467e29d97800f, +2 trace refs
- **107.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ef4b710f0474185bcaa112d0742bb69
- **108.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2172; state="active"; refs: 2cee7491ab8d43c7baebfbb7d8c57f68
- **108.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 7 times through 109.8s; refs: ab2308b1dcf84ac1b35bb38fe3ac109f, c13af19e8d6f4b81bd12058e19b07563, 57e80044b74042338a1ae191a7fdae4b, +4 trace refs
- **108.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: bcd6999e20d545248d48a510d0e1d453
- **111.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2228; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 3e7a5949116e407b8f2ae627422e2b2f
- **111.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 9c56670088074e8bb1f6bf52456972c6
- **111.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 98ace9d234964c7b81c1b92cfb5f8ee9
- **111.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 79bb62bae21e4d4282dcc6a56bad72ec
- **112.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2248; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: c3561e13c9a74555ab88a24158939454
- **112.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 2252}; refs: 2d18a4e0b52b4d2489feae0458f1db55
- **112.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2252; action={"params": {}, "tool": "skip"}; visual=unclear; refs: aa8d31b99dc24763babaa7acdea72c9b
- **112.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eab07aa92f014b2ebe07755dcb503ee9
- **112.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2256; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: eb6e0d4fbeed472ebec91173c31bb071
- **113.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 54cdebeab31540d58a2b3d0adf429c3f
- **113.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2260; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0dfb5fcc9b25488abeebb602b0cd419a
- **113.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c7354a46f12245209775b98515e47db7
- **113.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2264; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: a71780700cd64d34ad7481088d9e6174
- **113.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 289aab1483234062a8cc2465fdc3830f
- **113.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2268; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 338d0fb5cb8f4cb0a8ea57e2fc52982b
- **113.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 227f49e7d9864fbfaed34e1216f423dd
- **113.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2272; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a94b1887e8bd45de82d9bedfd06e3997
- **113.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 23f0f688ab2e4769b58c28e5b219fcb5
- **113.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2276; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0ac5859a9f124ea99579728e427085cb
- **114.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 06db8f6f8c614215bf6bc93e7d393aa0
- **114.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2280; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8c083562247742c6a48ef2dc52d23b1d
- **114.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e176a81f325f44888832b6c5e0b726cc
- **114.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2284; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bb0fcf52b9594a31b28ddbe093df8d26
- **114.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7f839a461fc14fd29848715148cf061e
- **114.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2288; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: c895b78d40eb4826ae4e9b184ec67c44
- **114.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f6dc88635034451eafbd0e1caeb57dec
- **114.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2292; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b9654a0f16204568b8856a0d117c18e6
- **114.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b432608178f4f5abcebaf84a0a26581
- **114.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2296; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 5793ac54b128462ba3fc41a4a63a85c2
- **115.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3ec9779721544ee28e5218cc31fdbae5
- **115.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 75122d6140ee413386643816bd9b69b2
- **115.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2300; state="title"; refs: 92d829d83b4a48828d7bcdf36d225d6a
- **115.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2300; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 84f8c656412940b087c23a981ff6459a
- **115.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 21862daf099e4a10818be24266f120cf
- **115.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2304; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 116.0s; refs: cb1a3245e153450cab14820d7d0ed35d, 0d6d73068a7348129249d39ca47a7369, 213894f6871748969657a1766e57d3ca, +2 trace refs
- **116.20s | G2** Lifecycle title->active; obs=gga-1:off_line:2324; state="active"; refs: b303d03ab373452f8e3849c170ea8415
- **116.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 426095d07f914016a6567d23913036d7
- **116.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 2328}; refs: 64f676d1c8e64b2f8ca6780e1377e2f3
- **116.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e6df3a6eedeb440f82c44eef50caed41
- **116.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35f74602cc9b46ce9562ce48ba5cec42
- **116.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45c7cae2765e4601ad39412dd48df64f
- **116.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 4f13c4df8f1247a8b0a1d158de4040f3
- **116.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a732dcffbb1a42fc9989467a1535e663
- **116.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8906fc310fe64efbb4c965045b61a120
- **117.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8b5d8e37895f4eeaa7d7606d731b428a
- **117.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 85ebc1682ae0471d944a400c0c9eadae
- **117.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3887ba78f4784e46852362e8e65da3b9
- **117.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61c3c80e5007418481b3321f63f00e7e
- **117.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d9a119beb717459e87237538ca2a16cb
- **117.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2348; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 121.0s; refs: 3023749f93fa4f359ae2769786bcbd8b, 7fd73f7bcfe342cfa224fffef01695d0, 6e22ea270cf547b5ae0433343a2fd530, +16 trace refs
- **117.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2c4a9a02e572495dbfc7d2ceb8982393
- **121.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2436; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 3 times through 122.2s; refs: c49d3b4f76a844de8aec5b6f352049ce, 6bbf3bbf2fcb4bf8bae0550dc0900413, a2d622571e6c46a39a4d195ddcb4fde6
- **122.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 3a3c12bcb86a40c4b30812661e1dd7c7
- **122.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2448; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6a4109c59e2b4108a06f8645376c6982
- **122.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2452}; refs: dfb83f41cfc64d7bbfb3861db98f1cf0
- **122.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2452; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 859a74ab4d3241a39926e38554326dac
- **122.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9f49ec26064418c9cd17240ebb59c64
- **122.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2456; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: a3933e0c14f14d34acb5d159894b8095
- **123.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 40c3d7ddfb6b4aa48f207d61561df97e
- **123.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2460; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 61b4793371ac4ecaad19d32df4400a52
- **123.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a33e4f3cf1d54b23b5ddaef0618208b7
- **123.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2464; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 6e07c60ad7a0437c8a10a123ccf19871
- **123.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e7c1a092d5324a3f878a2ace1aaf0ad5
- **123.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2468; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d471fcf6721e4e7baa2003e7c49291ac
- **123.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fba9e06512134f34af1ea19ae96f6b6b
- **123.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2472; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 123.8s; refs: 65125821bf9f46999cb7d7b3d0dd2d77, c98b317e4dc646a2aa73ba858a0b6aa6
- **123.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a698b146edcc47338a33429fab0282f2
- **123.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b3d4c4b391bb4cdbaadc80a4e09d044b
- **124.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2480; state="title"; refs: 81d8ab868d9b4b3bacf4d64c7539d791
- **124.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2480; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1fef8e1145bb4eee8bf584ce2e3b1fe2
- **124.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 32e6313ba76e4ea592ef49c19e14b7c2
- **124.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2484; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 125.0s; refs: 5cd00dfbacc548929d040c62063d6af0, 2234713c13de4ff68378fa27aacab6c2, ddc0c88de32b4c0eab13d98b1883ea6a, +2 trace refs
- **125.20s | G2** Lifecycle title->active; obs=gga-1:off_line:2504; state="active"; refs: 258f4a4c663746aa991c60e90e3369e7
- **125.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 02dd6f421cc4466a8a5759eeb4c59c3e
- **125.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 2508}; refs: bd3ccd17ab364cdeabc2cc0607cdbc7c
- **125.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 148a39ff665b42b5bf8df7e36531614a
- **125.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 80b62521e6f04f58bb49fed182eaba74
- **125.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a2e6cdbe54484098a26fcafef7762d71
- **125.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2512; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b4e10544468840fb9385770b24ca3e87
- **125.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c96da216d83545348d70c2bf5391f9af
- **125.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4f95ba5c6a04941b0eb648a475da694
- **126.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7e3b7f8176847fdab6c76b51d8c8908
- **126.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2520; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 42673c88a0fd4827ad60f6356072194b
- **126.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: edf78159719d4502a392e573c8f37c6a
- **126.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1252fe0d34264c068ffc13cdedab06ce
- **126.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b3f2b3467444b05b54efb061c10c2d7
- **126.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2528; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d38d66fba5cc4f7b899082d2eed66f5e
- **126.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3d253689e592473f9a2ce19256086bf3
- **126.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 34fcf43570ea47d99b2ef9899178b383
- **126.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b736c16b8bd849e6b584dabb74462ff2
- **126.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2536; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3cab5f0ed5c340f291b7c3e278d08b04
- **127.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d4fea49a1d4842a5aa3233a9903e95ac
- **127.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8f78975fc8a445748e9300c8a98f86be
- **127.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f2ec275b8d464a929826b0b502cc87f7
- **127.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 73a5494c2b014a45a3b2d82655608051
- **127.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58bcb8c99f2d427d9a7410c331c0bef1
- **127.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2548; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: f0f4901a546b4df9b938c23833c9a2e0
- **127.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: ad88eefbe941404898494fb3be2964d2
- **127.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 128.0s; refs: 6fc1b0387d2f43a6bd31a5bc0b4a3997, 5b1e9229abf34c31aeee0573f1f17a50, 5c6dda8a24724e2a8039d4a7fe188765
- **128.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2564; state="title"; refs: f958188203df4a01aebcd44ed0e763b5
- **128.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2564; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4be991565fa34a218144db7703936d05
- **128.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 7bef5971843042a395fc098a1f2adee3
- **128.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 890d902dab5043b4bccd5a1ec5fbedfc
- **128.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2568; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 129.2s; refs: b939a2b368a44c6c9c20f6e05d21b3be, 788c7ca5e0a24b138a730d4a9b2fde3d, 623c27effdfd49beae8c3105adf22b25, +2 trace refs
- **128.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d7bcefffd625474faa9f58bd8fefbf32
- **129.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2588; state="active"; refs: 948c4bd0b887430aba44e9908231031c
- **129.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2596; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 751ba89f9eea4d37ab8b73fadae4cbc9
- **130.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [316, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 91bfde4bc89d4447bf3e2f2c68d126e7
- **130.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6c422f67d704419198edc0f372bac6db
- **130.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2600; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 316, "y": 320}, {"buttons": [], "durati; visual=unclear; repeated 9 times through 132.2s; refs: 022d66328d68455aae32cb894b45e60a, 7bc82a6cfb3f4021a2c519ab2dad4dcc, 45bd14cb7fc94a15aeee9d30f9c7d328, +6 trace refs
- **132.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2652; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 12914e58ec564eb7a1deef06ed12cddb
- **132.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowLeft"], "start_frame": 2656}; refs: 3a42382fe0de4fd68f4e7fd4901fd5dd
- **132.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cc992c9eaaa74fde83c73dc73145db56
- **133.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 60fc40d6fc7e41c0b6e43aec12fa4f66
- **133.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2660; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: a31940259c0441169184c13ebedd427a
- **133.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: af326297040d45a8946e5b1826de50df
- **133.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f8f675f9cd764c70bd93cb6e34c388f0
- **133.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 45e5ef83336e4167ae7faa2350c3e5b7
- **133.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2668; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: f76f8fd7c9604289b92fac49b59234df
- **133.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 448a7dbfef554f3883284add66a9f59d
- **133.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3281a670a0ee4cfeb8bf199e45b7cabd
- **133.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6631c6a417cb40ce8a8c8a8331a5439f
- **133.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 5ed62a8b27034a3fb09e5bb4d0417bc5
- **134.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ae8d9efc4e44799af7a6f84eb1514ef
- **134.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c10d11796544a23a53e47c13b0fa6a7
- **134.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4774746f85fb4bb9acc3e7aca98b5c24
- **134.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 62d7e16a03d949f8ad485ed8fd72c865
- **134.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7edbc2b1ac9c4b5da6aec8e1922129ec
- **134.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc0dd78e4c9642939810570a9522b35c
- **134.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d2aee01019694e22b5ac1ce10f03a4b2
- **134.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 17c8f293de0c4ef293432afc2f851003
- **134.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 796299e5730945cdbf79faef4e01f892
- **134.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d9621b872507476cbb1d0f6f3c0eb0d4
- **135.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5762fa0bd6b54f2ea59ed63af4f13b08
- **135.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2700; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 1fa2454e89254bfc90c0e25dcdf7a4f3
- **135.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4534520fb10a49dfaa78e86ed1b54a37
- **135.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c922cba7e7bc4fc594d0f2ee665bcebe
- **135.20s | G2** Lifecycle active->title; obs=gga-1:off_line:2704; state="title"; refs: d0edf6375e5144f58c3254bd161ef049
- **135.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2704; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 9962c48e264f48c3871388b72688510a
- **135.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: fae1e17f566340f0a8f7dd8da9ece729
- **135.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2708; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 136.2s; refs: f6d9115119a8460aaf71fe6384138c8d, f3ed8b57eb2d43eea8eea807b0fd41a3, 1bb7f35ed63145b682149b94398f847d, +2 trace refs
- **136.40s | G2** Lifecycle title->active; obs=gga-1:off_line:2728; state="active"; refs: d619b8c3951746d19836f8187db3f4a1
- **136.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2728; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7f1f8a280b904b2d88defe744f165681
- **136.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowRight"], "start_frame": 2732}; refs: 1cde3c810f644ad3b4dfecc8fdd0cad5
- **136.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 597e255926f949f4962b0bfcc3b8c1d1
- **136.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2732; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 76719fff207d4c9db7d6cb56c77964ab
- **136.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9389b68e923042239436cbe7518b067b
- **136.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2736; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 6f6452ee8aa34265b9bdbe7af40ed5fc
- **137.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 09e222db559b42498169ad44bf1c2692
- **137.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2740; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 63bb86a5fd714287b573e8e5399453c6
- **137.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 41c3e393256749a084725ea941b867a7
- **137.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2744; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 7051f4f316f749c2b1b98ddda2c9fbbb
- **137.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 36936978e09345b681655a086d2d96aa
- **137.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1278c02d4a374ecc86e2ba204e7ecf96
- **137.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d20e561364b24993baf02327b5acb584
- **137.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 316, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: dc860eab784c4f53a6aa9efda50a321b
- **137.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [316, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 8bc29f5573fd449a8dc9532238b45685
- **137.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46c228ada7334f22bf7004afd1a8056f
- **137.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2756; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 139.2s; refs: 7a88240a66c04355bb431e25f0bc41a2, 3a50c86b252e40b8a4b0f08738cfd966, 3adaaf7a767148cb8b9c6425341c03f7, +5 trace refs
- **139.40s | G2** Lifecycle active->title; obs=gga-1:off_line:2788; state="title"; refs: bb0e2fb0f0b24818bfa9b1051bc9ce26
- **139.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2788; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b9b7d41136294bf6b97bfb50ed053101
- **139.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 70f45447b17d4aea86dd998946688570
- **139.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d1c8fe7c969541f58b1ce6b4d5b1fdd4
- **139.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2792; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 140.4s; refs: 5721ae012e4a41618ef776a2a7526d88, 3caaeb5046ff4dc3a623b78916787668, f377419a994c4944b157184d02f1fad5, +2 trace refs
- **139.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be138c2963f44043b3fa020a2c334758
- **140.60s | G2** Lifecycle title->active; obs=gga-1:off_line:2812; state="active"; refs: 98dbf0eefa8d481490c8a929f164a0dc
- **140.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2812; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 64167e166eb24331b251285c4e504805
- **140.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 82eda3d6b7a041fd83223eb429276678
- **141.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2824; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: bd9d8acda70945a4bbe27c0bc963cbeb
- **141.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 8da7da317adc498891249e4db6935a2d
- **141.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 142.4s; refs: abb28a9378f64fe58e3635b2d89a3ad1, 116bc8d813634bd78376873887ae65c1, 1e3f7ebd3dd9465595120aed5aabd5ea, +2 trace refs
- **142.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 7650e17ba3284607907f1e9768cb67d6
- **142.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2856}; refs: c3e1a709280b4e4d9740156ed52f7187
- **142.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca3634298bf942568b30c648cc6671e3
- **143.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 27e5b21cacdd4541a3c21b76adcf168b
- **143.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8421693daf7444dfa0dc0cbf528e3eca
- **143.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ba0b9cfad264028b254d4615febe67a
- **143.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: fec8c9b684a744beb656c39ecda8af88
- **143.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3effe48ecfaf4c1aa3bc5408b04649ea
- **143.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 69bcd997b087415d91ac5fa1d60cabf9
- **143.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2c40ce825efc499e892f0c68d38da90d
- **143.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 433655da2e6b4c2e8689f8d27a56fb0a
- **143.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f7c55d2bb13247e9937c38865b70212e
- **143.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 636fe9d49cad4a3289113f6701cdd53f
- **144.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: da6132d4f24c44099828eb71e26a1232
- **144.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0a3e6effd49247849d79e9efb732a3e7
- **144.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3ed3be147cbd49d188d892304c27d94d
- **144.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c9a9eda0133d4e67bd248ba9faffa4c0
- **144.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52c55f88effc4ce889fa0f5b593b52bd
- **144.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ff452a6bee0649ae9e5494773a6c806d
- **144.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d466840fb6c346b58a100d062c8e5868
- **144.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 30314dd1271e49b4be101ff7bd870147
- **144.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b98d81d3071e4664bdbc8678c3124588
- **144.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3dd4359e97ab426089a67e5c58871a2a
- **145.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0de0e1041caf48f68781e244959b803a
- **145.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 52a3b4f96ca34cb9849861ca4c9bab5c
- **145.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2f824c5d8d5b4193a7cc03b41ff73518
- **145.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a24ec6cf55a46c4802d6a58cd72ca37
- **145.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c0530b0ac6274144a82c20fc36319fb7
- **145.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 131dbad79ed74d469282edd91b5898b0
- **145.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d89692180d7b4851a6febfbbba8b6124
- **145.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 007c9b86ac134f649ab0421ae116dd04
- **145.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8321e20c02f84505a2d16a58a2cde1cd
- **145.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2916; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 9c1c22921c40411a95402fc893375600
- **146.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ec0106b0f22c4d03ade820e3eb449ffb
- **146.00s | G2** Lifecycle active->title; obs=gga-1:off_line:2920; state="title"; refs: 1251d4714b9b41d9a55a94a6368e40be
- **146.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2920; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1263db2abd824a9ea8c93b8228ae0a01
- **146.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 8f48b5af9d2f4497a86c985fdb2ae61e
- **146.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8b1a57f7781748b88b5e0e1d5eed89a2
- **146.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2924; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 147.0s; refs: e1299925da024a0e9e43ad1191959b4a, 52b9dd5df0b14bd0ace316ee8d99bdca, 08de2892c23d4b5eb4f77a4e4afb74b1, +2 trace refs
- **146.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c028f4aee8a442eb814278534cba88f2
- **147.20s | G2** Lifecycle title->active; obs=gga-1:off_line:2944; state="active"; refs: e9259f9ba2a9440ea616665045a15486
- **147.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 3a4dde6fb4304638bbd20e6f69c88067
- **147.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 2948}; refs: 6052cde61ac2411282f8dbba115b9221
- **147.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0da4a6b44c5547f98272e84eda82a05b
- **147.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:2948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2b9522cd88a84a89a99cb23516ff69c5
- **147.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 99cd6d70d3eb41cf842cf8a54d583459
- **147.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 6 times through 149.0s; refs: 56cec9f0efd344f9af058f06d51ff6ab, adf56037a3864188b0d65071a27f1b26, def2beaeb80c46b39c482ad5de70693d, +3 trace refs
- **148.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 53493bca56d14cf7ac3570d8d1a03e96
- **148.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fd5f3820cec547a590e4e4850464b7f0
- **149.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:2984; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 5650a45159bf42c3a9b6e93bcaabab84
- **150.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3000; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 10 times through 151.8s; refs: a52df8e743d34dc7bd207e39b2946100, 86df166ad07e4306af1dba05a7b4a279, a10dac07e6a841dcb1f10df79a47a50f, +7 trace refs
- **152.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3052; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: e3f34540e71943f9947806d3774f61cb
- **152.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight"], "start_frame": 3056}; refs: e3c786b7c3af4042ab3211660e7af248
- **152.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a4e36cfb857d4d5b94aad38a50f40268
- **153.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2cf6911bf09f4e6d8736eea5b9b2edf6
- **153.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3060; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: ad921fb38fdb436799544e56368beb31
- **153.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 504a76ceb4be40b1942ed0c7a76e4ecb
- **153.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35486dd18b824de5a9388af34d899808
- **153.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e95e1929f5cb4c518b32240e2e3fbb9e
- **153.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3068; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: b2d63cddbee6410f9cf7dc7898123282
- **153.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bec21b4eeaf04408bbc25e23cbbe1cdb
- **153.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9fbffd8f3677435cac5b74587c2967a4
- **153.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7394a7d6a28942a2bfdfff4b29785241
- **153.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3076; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 154.4s; refs: 21b687a36b0f4ccf82c09b9a602da781, d874c7f62e714df88f35ce18067f00eb, 3443db315d7246dea62ae8d9cf80a479, +1 trace refs
- **154.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fc66adf5b26846ec932879a2616c3310
- **154.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0ceaaa927ec24309bc64225eb8c00472
- **154.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3092; state="title"; refs: fbcecefc77624132a0813e36160f2b63
- **154.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3092; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 7c149fc77a9845199ffc54715d5273a7
- **154.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a04e799ccc6b40678e3a26378698f98f
- **154.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3096; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 155.6s; refs: e6b709a176504bf8972381517be96906, c761047d1faf400d9efcb9716b85ff27, eaa5ee84a7284a80b26293a5ca05a787, +2 trace refs
- **155.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3116; state="active"; refs: 2a61f61a88664bcb825534ba24502ac5
- **155.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3116; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 766c7545aa364718ba92e1351ea37f74
- **156.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 3120}; refs: 5a1c1903421642a29e976a56662e2864
- **156.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 80e686d6f9044c05a20d7929ddb9ed7e
- **156.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bc8fae685fc14f3a8566b0f904cb2a91
- **156.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c5da7303ba5410e96542bc4f35d0281
- **156.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3124; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f490232b16584396adf00d40b4e8db9f
- **156.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 797ba87227af4437bc22c6dca5f10439
- **156.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3128; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c7a3ba318f56434f9c11c29a2e0788cf
- **156.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5dd175b09ce34afdb2c4925207bb15d6
- **156.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3132; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: f43f23268dc6400aa70f66b8a8c4477c
- **156.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc994ce85fd8449d812ff8b46d6611ab
- **156.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3136; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f1c0401368984c109e43e636ebb04506
- **157.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ac517d8ea1fb419c85c19a89bd6fd050
- **157.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3140; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 157.4s; refs: 68327fe89f5d44e98907ee0d30660c35, 93bccce49ea847e182a8bf3d6960afbf, 37d64a8bfedd46389b6ff69224901e09
- **157.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 87df5b27c5044cdfbcfdda1ef9ada450
- **157.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 7c54339ac5244e29b19196366e26cac1
- **157.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3152; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 5 times through 158.4s; refs: 9e81cfcca28f44c6aca7632822a35464, e96c10b7c8a245a9be4ab06b81057a9b, db3555ea053441948bed69085be854a1, +2 trace refs
- **157.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 2a3b9563121f4da887d2164556c5ff0a
- **159.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3180; state="title"; refs: edcddd511aa3449bac2192d86a402b3d
- **159.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3180; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 88286f3082d0471292145ce2fa0f5a1f
- **159.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 3986629b32224765ac97e2186f554094
- **159.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fc0df783cbba4f84886c167a5c6b26f1
- **159.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3184; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 159.8s; refs: 3ff2833875a8443182414a3b285971a0, 0391bc769f634e91aa7b3d18ec44c458, c843ddd51b2145b7bab97d277b743b59, +1 trace refs
- **159.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78e7190aec2043e48c5505b538c2a2d9
- **160.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3200; state="active"; refs: 9dfb02005ea04f91add7c6a0ab80a903
- **160.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3200; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 9 times through 162.4s; refs: 89fb4bcaf6904964adfe26faa387399f, 96b3e1936ba44a61a5d1c3f192d8ccb5, b07b0cf678984cf09cd465a6f38c97b4, +6 trace refs
- **160.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 456f240c68574f82a62aec35e30ac2c9
- **162.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: ec814e7a56bd485892b3b0014e7ffa7d
- **162.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 3256}; refs: 66d0805389504ce1b24a133be69d2676
- **162.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 049461e14bf341c7a77ce862ded76ec9
- **163.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5556c14b5ee449188aa6c28590d84cdb
- **163.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 681b8bd24ad34ea49cb3a5cea73d5f22
- **163.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 87e9769832a949b783dc7aeaae809ca4
- **163.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 176596e59dfa407684a6cdc78793c44d
- **163.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 35206d1c68af4ffb95c7f3f14928063c
- **163.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 9b4676e052ef46db9f6bd5c57f2a8322
- **163.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 175be1e5342a4b8d9ca667059a762aed
- **163.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 713126cc191849b69e8df1c1fbf02924
- **163.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a229e0b8ad5449259c4f0f4a5d2c27cb
- **163.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: a0cc47cf3d354ceb894c94c6ef94c5a3
- **164.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 418c1c360ef74d6ba723434e74c8d2e1
- **164.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e297031b59a54c71809f198079f79199
- **164.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c4a1f7f7d9ec4586939e5d51efaf0fcb
- **164.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 64222965ee9247178e45703abf5c0eeb
- **164.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d86b39b3e5db4a52822cd3466dfcece5
- **164.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e46d272738b04a2a9329d713238eea28
- **164.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 729e2821a0ba406983bb0fee6f1bc8c7
- **164.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3292; state="title"; refs: e9ef483a73c44158ac0de0b36a51f678
- **164.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3292; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 8b5dffb1a6c44af09dc776cb26ce477e
- **164.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d160eb9e44c04ff98fec5b8177ae9c84
- **164.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: be21a1f69190423dade81d63984b28fe
- **164.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3296; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 165.6s; refs: 1e95e1285f1c4597ad98c77e0c488518, 3a823f11cb4a42629239e76c6c11a08e, 8fa0e88d6f6541b09ffa595bd5a6627e, +2 trace refs
- **165.80s | G2** Lifecycle title->active; obs=gga-1:off_line:3316; state="active"; refs: 47ab1da54aea4cda8b966a328257a80d
- **165.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5adad257196a4130bf3e4182b7322e7b
- **166.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 3320}; refs: 522e71f03b744b3fb669ca8c5107c06e
- **166.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 10cb4a0fd4fc480485f3b7184085006c
- **166.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ea2e574a62fb4e13857a3bdf6585eea0
- **166.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 70e3336b034843bf981bfbef51b98db9
- **166.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3324; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0b7abc28bf494dfba1a1636f37cdafe4
- **166.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a5946940aa614712b2d4a6779d971d2e
- **166.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3328; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 468e6a2f80c84a08b7f6eebb6c670200
- **166.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b9ce786b36cb4b7da79afdda5e8298ea
- **166.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 1481a207248045e1bac77badf958091d
- **166.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d9e2dad40d9141c4a86c7afdbf63f5d5
- **166.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c2195961d9dd4dd8be7ddd3ab1563b73
- **167.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: be6dcbac16db4855811077fc7d84cbc6
- **167.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ff8a11150154416a9a380d07237e8c40
- **167.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3497b3d8236b4c06833224d7270f8179
- **167.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5463e9600b594c5e8d5e269aa0eede3f
- **167.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebfd0634c66945e4b2bf08d485bbf4f1
- **167.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3348; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 985716de1ffe43dd87b6d741d0de3019
- **167.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 19346ab26e5e4d8b9fb3decd5dafb00c
- **167.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 168.6s; refs: f255399fd5d342d6b9f1b99bdf36b104, 64a8a3048ecf46b9a73ffa3ef7374475, b6a6f35de1784befa78c27d0b6f465fe, +3 trace refs
- **168.80s | G2** Lifecycle active->title; obs=gga-1:off_line:3376; state="title"; refs: 9a63425eb1df4d7180e1328416fca935
- **168.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3376; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 67abde17a44944de92e7ab3f93e5eba8
- **169.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: f9f4baaa307e4389a36d39b0db751eea
- **169.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 77ee31f27c8d47dfa058afa597dee758
- **169.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3380; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 169.8s; refs: 296e41f9bd7a4a649326050b76cd562f, cbd352cbb2e24265be42add17dc8238f, 5fe1e60073a44d49a55864d9684a4908, +2 trace refs
- **169.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8c3c7d71247d43878076f773bb958e76
- **170.00s | G2** Lifecycle title->active; obs=gga-1:off_line:3400; state="active"; refs: 60cd5495981c430d8537373e43177595
- **170.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3400; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 172.4s; refs: 31f3ee1ad8bb4691bed5f64cd91094e9, a36ea116706d43cc9a93a2a2c04fdd4c, 0ce727cf3d3a4d129950e03634c080f0, +5 trace refs
- **170.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 568574f1fb2d46fda8cca7c006995ca8
- **172.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5ce9749c3faf4d7ea538bb6693fb9cb9
- **172.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 3456}; refs: c33107128fff4b9b8f063b91b7303e3c
- **172.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f411b820b2e949db9e48a67bb959f1a0
- **173.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0d5f9522e19a43148cce52387a6945cd
- **173.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 7876c0147f9f464c81fb6370758e75b2
- **173.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f7278093646c40f78d33bee272d2080f
- **173.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 92e701c28b744cd2b73fbf6ed7793576
- **173.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9419039c10234918912e20c364295fc3
- **173.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f6aa86bb6f624434a8c27d7b5266c5fc
- **173.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7771f57ef82b4289b1df5adad4fcb245
- **173.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2c13b8eb4933486faa91d5e4c1e69b47
- **173.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5672023c737e4f74a5f51239f323081a
- **173.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: ff1de0c0875b4e78879bda23bc0679f0
- **174.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 82eed2f4683640a2bb12fe904139bfe9
- **174.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3480; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e1e14418b1e34c54833002b762217b7c
- **174.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 31fc675c04bf4b5fb787c4ac22871a7e
- **174.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3484; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: f284eb7d60654be6bce2bc95660e2636
- **174.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: fad37767fa934849bcb7927c75840b11
- **174.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3488; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad889a1e78514db58a9c21ca0124812c
- **174.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b4487c6433ce45c7b731f84a1117c174
- **174.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3492; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: b8070c1a0de042edabf7d1e30f15739e
- **174.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: bd5f53f347834f3b9886f60dfa9dfa5a
- **174.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3496; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5771ea6e79e47fe91d40507db8209d8
- **175.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7b432a6d8f6e4cbca2649c775a67f5f2
- **175.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3500; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b0ef04bce6db49ea95a44ca560b69faa
- **175.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c6af5121312941eda21311a05b273382
- **175.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3504; action={"params": {}, "tool": "skip"}; visual=unclear; refs: de76b41f45704390bf797180c08b09f1
- **175.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd87a65847f14b0d98e2a3ce7d4c0dca
- **175.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3508; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4451cea710c84b9e923dd9aff1f4b7e6
- **175.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4796c378d7fd46a092acceee50ef5779
- **175.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3512; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 37c6cd3de50a411189c09e2678690fcf
- **175.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: dc0cd173191a4f1aaf8746cb64d61ccd
- **175.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3516; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5fbf32fbb7af4c159b175b1c5cf21105
- **176.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 2002eb519f794c04aaf5b25dc79e1b61
- **176.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3520; action={"params": {}, "tool": "skip"}; visual=unclear; refs: edfa3f7e2a134592ac0bbb0e30235af5
- **176.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5b062d2389b545eaa6b322de9b7610d6
- **176.20s | G2** Lifecycle active->title; obs=gga-1:off_line:3524; state="title"; refs: ec1b3c321f1347e2a01ed748c4017fc4
- **176.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3524; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e7995ad586de4ccc9926877db7337737
- **176.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 6d3990ae728147a2a698d53e749ab74f
- **176.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d4a526439b46481fb24f8e60e015b3e4
- **176.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 177.2s; refs: 189c93f91dbf43448e32d86e570bdcae, 54047bb96da6425ca42bda8911777157, 015c113e77ce474893cd47a8a7251f9b, +2 trace refs
- **177.40s | G2** Lifecycle title->active; obs=gga-1:off_line:3548; state="active"; refs: fd731d750b2b4791a58e81b95162c671
- **177.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3548; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 52fd299d819748019d9ad05b9a58f4a4
- **177.60s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 3552}; refs: bdbb5408180b40da99396694ae8a2b4e
- **177.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ba28fc3ec3ea4b9b895aa2bf6340bdcf
- **177.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 20 times through 182.4s; refs: 560f98f7bd7e4d70963859765f0f2c4b, 73a86a4d52d14732b6d7d15df33290f3, c9c47e0716984cd9a82b8eab91318d00, +17 trace refs
- **182.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3652; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 81bd37e1309d4fc09d0e4e0f1379880a
- **182.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c7c2bad0930946ac8433514fa2c52101
- **182.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 196cf85638e24a0e9b3aa6207d36e7b0
- **182.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4c28e073272e4376be0ecd966bdaea6c
- **183.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: bfa813d9a07044bfb17225c32393826f
- **183.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3660; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 185.8s; refs: 0ed42bed8f704becb9b954afc79cf09e, 4396354499d1489ab42e0b1c2933e07f, f7739db403ef4d41bd340fb144b416fa, +12 trace refs
- **183.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 8261309a7fee48249ef289fc6d2cf2f1
- **186.00s | G2** Lifecycle active->title; obs=gga-1:off_line:3720; state="title"; refs: bd46f0d5856f469caae8e5e19782fa5c
- **186.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3720; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: dd84d17e36e3434b888f6eb6e5d60bda
- **186.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a8c4562aa8644774a18c473da609a9cd
- **186.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3724; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 187.0s; refs: 517617df20794dd4ba88b84434750c4e, 0be583e86fab4ac79f5a09afccd3c9a4, 43cfdfc570b145d495c4d2af2258aad5, +2 trace refs
- **187.20s | G2** Lifecycle title->active; obs=gga-1:off_line:3744; state="active"; refs: ff218aed06b64f85ab0c0656356f7489
- **187.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3744; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 187.4s; refs: bd861126c8e54f278e6706510bfc0971, b3c4c106bd274d2eb74a2ddf91f2a7c1
- **187.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 64e74c3013134b3289b9ff65ddf230e3
- **187.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 13 times through 190.0s; refs: 1ba4c9f2d9274ab288d596cb57dd501c, 31f95feadf21482cb06c66ff2d576987, a6efd3b2045043dea3b6379c19dec137, +10 trace refs
- **187.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 85e00c3249aa4d309ef5fe1f16d87487
- **190.20s | G2** Lifecycle active->title; obs=gga-1:off_line:3804; state="title"; refs: 3f9aea4bdd9a4f95b14cc9b7eecac909
- **190.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3804; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 6a97a8db8ef84c1eb4a2a94e148130da
- **190.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: a6d2682a62af4625ac89f54e15a101f9
- **190.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 54ab92216c834fca8bfdda1eb4799316
- **190.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3808; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 191.2s; refs: 72faaa056d1245e0bce3783f385d5fdb, 9439ab743c81421e8459d5931f705e9d, aba375463fcd4dab8c1525213baadb76, +2 trace refs
- **190.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9f47effb56b24f808edf7cc2a2c909d2
- **191.40s | G2** Lifecycle title->active; obs=gga-1:off_line:3828; state="active"; refs: cc67d791352f4e60b81dfe0edeade2bf
- **191.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3828; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 191.6s; refs: 7a5cbdf298c54885b6ed4cdbc38de074, 7aeb47ccce9749bb86afac12917a7d79
- **191.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce4c6f45cfd94584a4ca6dfc15085cf8
- **192.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0140c916e0d341a7ba39562edf8593b7
- **192.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 3856}; refs: 8a48e925ea4f45a886727d37a64a3e2d
- **192.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ccd5f8890922479b922d63bb74fd5ffa
- **193.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: cd177547148242a494c64dfa07a24631
- **193.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0f6a9e839cc945139776002c6e874ec5
- **193.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cba8eba01b1645db8ee64def10128074
- **193.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: abf17576b4304fe8b2d43b2246671646
- **193.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 480f5ecdbf4443cbb7af9acc1136a41e
- **193.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 96e42ab18f7e4122b19aea585d09d97e
- **193.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 00cb075431c844f0a14be6f1d7975a48
- **193.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2e576d5064944d5a1e1532ff840a1dd
- **193.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 211d7bc496a748d0a4ee29d5fcd96ae3
- **193.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 8409ffce157844c7ad5b3dc17c0bc8e1
- **194.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 71f8a2a644344124ab7da704df696f9e
- **194.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ca6b593353934ad5a22d3e9be5fcc127
- **194.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a33cf9cb883c4339946cf3275bef2bbe
- **194.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 2690161f93de4b4380a41c7606a645de
- **194.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e38783dabd644750a170ff5d26ee3133
- **194.40s | G2** Lifecycle active->title; obs=gga-1:off_line:3888; state="title"; refs: aa1f98ca715546adac55ae1db8eb3b75
- **194.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3888; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1f87c621fa1f4db396b84d8b88691186
- **194.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 0c5b054d02204cc4b736ddf906608a2e
- **194.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 635e5822ca654b1fa8045b61566863d7
- **194.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3892; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 195.4s; refs: a361c22a086f4d17929f4b777aa5ff9d, 0ddaecc832ab488994d331f870c70042, 84678fa5c4a4420bb64406af4c011be5, +2 trace refs
- **194.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7706936770a4480d8f3c02485d67cdf2
- **195.60s | G2** Lifecycle title->active; obs=gga-1:off_line:3912; state="active"; refs: 5901cd5e60604cdb811bca38aff1a79a
- **195.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3912; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 33a6bbd31ea442a089845981dba8d92d
- **195.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowRight", "ArrowUp"], "start_frame": 3916}; refs: fc2e99dae8e64eef8ed5bf0746efc23b
- **195.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b2826dae07a84580916237d3b2cfcd27
- **195.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3916; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0759d1d431f5489abf930bfbdefe2b2f
- **196.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 34a1655fc26443d583570bd30b6b6efe
- **196.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3920; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 1f9f5fde4fe844468e0e4cf0d6e05599
- **196.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac20b55db3c644cd818c143ddde3260d
- **196.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3924; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e163d45254e14545b88b2818f614cb88
- **196.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 522b26b8eadb449a9cf62837d9a16e4d
- **196.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3928; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight", "ArrowUp"]}, {"buttons": [], "duration_ms; visual=unclear; refs: 8355a3d185d4492a9b2ba61652abcc48
- **196.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ad33d518cdbd4b2099d026aa255d5d52
- **196.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3932; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dce821dd38b14e3f841cb7bcdb7d55fe
- **196.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d10744485e12447f83022463ce7da915
- **196.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3936; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 197.4s; refs: 548180871ec845dcb323a5a34b3c9d6d, 7528f895515840ddb8502396de373aac, 9b8780bc50d342e8aa32f22f68d51b49, +1 trace refs
- **197.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7e680b82625e417091accf05b904042f
- **197.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3c54644a5848418bbfcade34279afd06
- **197.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["space"], "x": 316, "y": 320}, {"buttons": [], "durati; visual=unclear; refs: b568cba62214465cac55e08449abc54b
- **198.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "mouse_endpoint": [316, 320], "release_at_end": false, "steps": [{"buttons": [], "duration_ms; refs: 07c1bc56a67d4e5486cf47864c2cab06
- **198.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d3633f26f70449c1bd94d112d78064fd
- **198.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:3960; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 198.4s; refs: 082980f2bd794471b69fe90d0b790296, c0d2fb573b85494eb83b1c3f93bf4bf8, 1ea62726944240bbb3cff5a8f1ca4c5d
- **198.60s | G2** Lifecycle active->title; obs=gga-1:off_line:3972; state="title"; refs: bdb6c7993aeb42a191812a2afd1d0f56
- **198.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3972; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 3da3606c52ec4a67979dbaa5e0864303
- **198.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; repeated 2 times through 200.0s; refs: 9a5ffcc14a334cfaa49472c914b47c36, c7dd0bb73d1240b9a7e9359d66e7bf41
- **198.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: b23293fad23945ba8d54b58d9555fffe
- **198.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3976; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 199.6s; refs: 759648fe65144fdab33f13ac1580261b, 567e362758ea48ff97fe60453a81aa31, 0f2e475c674c4005846d629f7afad232, +2 trace refs
- **199.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 87a416565975413089829e858db57c2a
- **199.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:3996; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f041bef2008849e7801caed8fd7558db
- **200.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 35daeaa0fa9c49f3a26502037a8542f7
- **200.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4000; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 200.8s; refs: 73cd0fbafbff434384af1b9d874c1a75, 784746c05fda4ebbb2476f70f5eb1820, 01b4d03069f143388d23efc2417e209d, +2 trace refs
- **201.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4020; state="active"; refs: 18fd6c169c904776af3961abd8c8c20c
- **201.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 8 times through 202.4s; refs: ad8376bb1d7e43b3b19a7a84e305519c, 57556a81bf7746d7a2c3d67e61c859c9, 83cbe0402aef41baa12557a5f90ecad9, +5 trace refs
- **201.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 0fdda46372d844c99f6a224a985dc034
- **202.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4052; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0bf9b9a3e81a4e22bd47a19abe9e6fa0
- **202.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 4056}; refs: 8f4dda9a2a2e4e9ca443fac612e1fbca
- **202.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d0b3d58f76f94eceae855bc0c1239b90
- **203.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 26b1dcf589fd4deda0f02d5be9fbc847
- **203.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4060; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: a235afe8716f4047aab51546f2be6205
- **203.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7b1686042f5d4f1a920ba6c9102d3afa
- **203.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d3e8c6f988bb4be08a08caaf4d4d0065
- **203.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 44c7f8930089464ca562cc8db50468c3
- **203.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4068; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e82a612babd543c4a33da119a5935edd
- **203.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cae771b5a4c747cabb6caa8929a7676d
- **203.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1a80b749bb8344659219f2f954b503fa
- **203.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c63d76077de548df8710351c200485fb
- **203.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4076; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: 8513e05618db4d13b36d12171c892425
- **204.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 52294c3c09b44df1975b1f61374d4742
- **204.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d90a38cb3b594decac32e46564e34182
- **204.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a4e7ccbe1d0d4af8ad9c6e1a5d5ff1fb
- **204.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4084; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowRight"]}, {"buttons": [], "duration_ms": 0, "keys; visual=unclear; refs: d065aa9a918b411a89184874e3aa549d
- **204.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ca15c47209e7440fa0c535dabfc06267
- **204.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: bcbbcabe6b1d4bb9925ef4e4ec8676d8
- **204.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 966f484a13ea431892e48db6eb35a76f
- **204.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4092; state="title"; refs: 2ee05ada393a4f0f8ae46dd1ba67b82e
- **204.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4092; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 4b4e97bff99b4cddbc5755c6bca8780b
- **204.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d6bf60818f8c4b9fbd5f29c11ee20a5f
- **204.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6e9e0e8f93b545e0a1e4d22d10ec26c0
- **204.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4096; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 205.6s; refs: de7812cfad3743f987d9ee6c4049f1b4, f0a8dd3f8e514503a477c525ca3cef78, b2afef3c75c945bb9f877f38aadc3730, +2 trace refs
- **205.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4116; state="active"; refs: f4bd456ff06b4483aaf37c89f1cce65c
- **205.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4116; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 207.4s; refs: bea6d952a0c6423499d9ea9d85091d3b, 027c5e551cfd4505934060d0f22c466a, a1925fa0929e4d4984f2a6a30e92dca8, +6 trace refs
- **206.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9e8045790f79486885d1995c86c6b96a
- **208.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 210.4s; refs: 384a18822f694b5ead7a31f914b70287, 80442a74fd314fcc96c4171aa33be780, 49b10520fb2d45dba82b7910f6dd0755, +3 trace refs
- **208.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: d2803ac785db43a88a83e9a48aeeb490
- **210.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4212; state="title"; refs: 8f1c134702904e63aeeab86de71d4acf
- **210.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4212; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 82072a58ca0e4620bdff17bef75ead88
- **210.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: be1b685b06804024bedcda2fc3e4b398
- **210.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c9182266cdd04df38924ea555207d53c
- **210.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4216; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 211.6s; refs: f3bc9bc259604b4f884c2a96a694dcdd, f407a1e32d35493e911de70264c7d813, af696c67c8ce4135b036a81df4ace798, +2 trace refs
- **211.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 61b6db8bf0fa4e978db7449c5589d07e
- **211.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4236; state="active"; refs: 664f77294efd4f1399568cba118c8cf8
- **211.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4236; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 4 times through 212.4s; refs: 0857e42b1bbb4f48aab200fbe76a6d51, bfdd207aaacf410d94ddfecb6617b276, 93a18b112c14477eadec14a2311c5d5a, +1 trace refs
- **212.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c1f5ffdb6f7e4c97a595566a74b40564
- **212.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 2a13d822e84b417b9043665788d978df
- **212.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowUp"], "start_frame": 4256}; refs: bdd3ea21ba3e48fcbc8e486c053e8a81
- **212.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c947ded932e64e4abc910838b174378d
- **213.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 820755d0dc96499eabaf80afcca69f8a
- **213.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 0231c46bfae3412b88fa2950ce413cf9
- **213.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21a4b3bcfc5e43a0a6e9895ea0dcb5b5
- **213.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a8a15ab912d643a0a25316e1e2ac3b10
- **213.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f0831dc960be4ca3abe2ac7e303dff6f
- **213.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 5ffa2e2ccb414e4698f29e0717c897b1
- **213.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e4631c5e5c7a44198a125246578ac473
- **213.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e46c592e72db41479e6751ba6084fe92
- **213.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fd4a68af1bdc4cfe9da66e2e3f0d346b
- **213.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4276; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b41dd40f9cf74f15b3d01c66c5129b5e
- **214.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8888ae8332a0437fbec4f6617fa5a063
- **214.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4280; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0bc0880cc4f540d0b5de7bdaa01bc4e8
- **214.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 39778b9f61a7475e868dd009f34c9fc5
- **214.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4284; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 916cf9f5c3064fcead4b2ddfbde98d28
- **214.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 76149c8742574768b79b765fc3de38d8
- **214.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4288; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 20c0412baea049f1a909185743f43712
- **214.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b3e2df10025248138bd19ff4ad23d31f
- **214.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4292; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 490a437a9b684ac492b90f0d18636826
- **214.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 13bbe8def3a44289b103426110bc7a49
- **214.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4296; action={"params": {}, "tool": "skip"}; visual=unclear; refs: b5f3a1f73f0f416e92958ba3f191a524
- **215.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9c85319e62524b1bb19a5c114faeeb47
- **215.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4300; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 9c31df07d9fa41208a244f1ce64c4c5b
- **215.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f4b3e62d08594a2297b1652a9b107b06
- **215.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4304; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 004304255708448e865b2d7de3437326
- **215.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3bdae1b5f0fa42978b2f247ed7b86ed1
- **215.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4308; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d25563f50a034e108034237d9795f84a
- **215.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 6d3177ea55514086bb9d7da92ace1a4a
- **215.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4312; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 848756ca5a7843b0942cd133956e26a5
- **215.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 5f1d217574c04fd9a4c647e5cad4141b
- **215.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4316; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 108fd070a7754ddebd77283939e1357f
- **216.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7bcc2acf4a4e4511b935416b2a98686b
- **216.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4320; action={"params": {}, "tool": "skip"}; visual=unclear; refs: a6ead50cbdc74a488178fbb08bb9ab4b
- **216.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3743f5d7b94549e9a770700a2f8655ab
- **216.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4324; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 38db83120b184982be0e109dcbe1e366
- **216.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 46225943c110446e8215576616bfa160
- **216.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9988898329024ce3b42afa4a16777202
- **216.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4328; state="title"; refs: c568bed3bc8a46848794aeee7e7c9be4
- **216.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4328; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 1beb0b5df3044ef8b574ed5900561154
- **216.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 013703d6f60d459a88ecb2867708fd85
- **216.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4332; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 217.4s; refs: 3a6c289852a84a4ab51457a21f4d1466, bef5cbbf4e7f4157900720cb2169398c, d04c5962bc124441afa95599c0cc7226, +2 trace refs
- **217.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4352; state="active"; refs: af65f758759d4c2bad257d07f7d87d6d
- **218.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4364; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: c22b1fca80f34c4da99a7b818f1887d0
- **218.60s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 431d5e3c7b5946b3abfd632fd78a3b1d
- **218.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 08f31b7d48f245b59ca77bbd49dbc774
- **218.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4372; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 18 times through 222.4s; refs: 72ba710454af4102b00638fc7ec40e02, 9878f4f2d1444fd0a8b6e45fc98bfe3f, d2292865fbb04242abce239fc3b743eb, +15 trace refs
- **222.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4452; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: db0f176d71734b7083efc2f27c21592e
- **222.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a3765d59bb2b4c0b8b2b603707838de8
- **222.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d141dbf3bfcf4baf84ab969a69e6b146
- **222.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2debc9d1ad542d185ec1f5f1829c177
- **223.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff5be50cd195422e9bc7e692dc67ef3d
- **223.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4460; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 224.6s; refs: 98d5338f049940f98c45786e910d9b26, eeb41aeb241241879234a7771d118eda, f7e727ae4dd443a6ae73815dc200b7f7, +6 trace refs
- **223.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 0e2ee27ae9d045ca899028d1d0c50efe
- **224.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4496; state="title"; refs: c3c081c684274bda98d398a414566060
- **224.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4496; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: efc5a90c72184b94872921bb2fe4132b
- **225.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 60947472fd304d139d4ab89fb38141ab
- **225.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4500; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 225.8s; refs: 04e1b3a4f978482bacca844b3cd3ee46, e3a0aca3508d4b68872a90b9fd3288d1, fc77f54fb086485fb698ad8e81f90438, +2 trace refs
- **226.00s | G2** Lifecycle title->active; obs=gga-1:off_line:4520; state="active"; refs: 58461c39fbcc44d5bf11650a5f919ebc
- **226.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4520; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: fd7739b68ec24c43aa19c00f770ce524
- **226.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 4524}; refs: 238791d515fa475990b2bb3b973988c0
- **226.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8fa3b85fc10f413abe33ea613dcf21c5
- **226.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f2123550db234745a8c00910dd5a5119
- **226.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4cac4ba0473e42a2a48f7652d33d231b
- **226.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4528; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 3fdacf6eb68a4c82ae14cd9b11597b36
- **226.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 46110e45677d4bb9abe3ba55fe59159c
- **226.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 99c9cb3245864a6784d6e5d5af1664be
- **226.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 71fff6a8997a462296fd57826d9aa642
- **226.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4536; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: cae52e2a1e5647c9ae539e192a96e759
- **227.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f0c022a3bd3e40a285596a961066a50e
- **227.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1145d524867c4cb6a8b47102c608bfd8
- **227.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c1fd7d4629884eaf8a72229c744cbf26
- **227.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 48dd829af5c94f84ae3f09c0df29ea0e
- **227.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 132ddfb3a7f849679d9f3f966870811e
- **227.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 933dfce7dec34644befe8dd9dd82b170
- **227.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b799b2334d7e4c46b19e3c78c4e9144d
- **228.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 4560, "steps": [{"butto; refs: 1ec2e96cc98b4501b45af25123d2ec76
- **228.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 9eba89a65be24e8aa60562a9b077c5c9
- **228.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4572; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 11 times through 230.8s; refs: 9bbadd2fb1ae4b63b76e15897084f37e, 10ebc415d4074ccaa288b2d33b9176fe, c3f869383dae4a9287031d13dfebc49e, +8 trace refs
- **228.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 701e74885a1b4c6a86140e3ee4f23bc7
- **231.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; refs: 6d65564122d34c35975df48d21d41419
- **231.40s | G2** Lifecycle active->title; obs=gga-1:off_line:4628; state="title"; refs: 9a2a40b7c42e4cd082037f26e1a01ef3
- **231.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4628; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 0370970d602244feaa9c24f3bca6f830
- **231.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 758cb95e4db947aab1c89c393298be84
- **231.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 18eb48dce3b947af830314350f1d6787
- **231.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4632; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 232.4s; refs: c522ef8ad529473c97ca254450e22a5d, 893cc213fd134dd298edd48e30bef65b, 3bd68a65920f4c1d9775f46e72a6514c, +2 trace refs
- **231.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55113833147c4942a9ebeb37df8b711b
- **232.60s | G2** Lifecycle title->active; obs=gga-1:off_line:4652; state="active"; refs: 4634b40859474d478352cf675a271328
- **232.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4652; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 237.4s; refs: 590f0663706c4499b351448f5cb7dd44, 56856901421c43b3bba1cfe8c9a548d3, a3b8cf7bf33f4b2bb69c183e0fadb0f1, +22 trace refs
- **232.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 83b5c9a775b84171916a13184b499c6d
- **232.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1b2839e8c5a442b8a08bf0709ddc1a6f
- **237.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4752; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 316, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; repeated 2 times through 237.8s; refs: a6e8a49d7ba946608764613e90e1e6cd, 6b3e205b5c6c4af8b84ac04eb38294e1
- **237.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ce71898b7a49481a8ddbe5a580d0d402
- **238.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4760; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 316, "y": 320}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 239.0s; refs: c0c31428b0f943e08cd3eb84c49d5f9d, 04741a2be2204741b3b843c059d4b3c1, 57b5077aa1914f978c50afab497d58c2, +2 trace refs
- **238.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [316, 320], "release_at_end": false, "start_f; refs: 65a4afd79c7441aa9cb7e510091da110
- **239.60s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 442d570fe85347a4bef4fbc0b9fa7b90
- **239.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4796; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 314, "y": 320}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2b47cb827f014e7d9f28d6cd22f01b9c
- **240.00s | G4** Action feedback: running owner=unknown; actual_input=false; refs: 9184eff8f4284dc9a064e50bab412cdd
- **240.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4800; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 279, "y": 350}, {"buttons": [], "duration_ms":; visual=unclear; refs: f9c2123df55f4903b291b73ad88f994a
- **240.20s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: e246952071b749d5837d1b1cb915540e
- **240.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4804; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 266, "y": 358}, {"buttons": [], "duration_ms":; visual=unclear; refs: 2bab9853d5364836b5466ca592a9e866
- **240.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: e0652dab1ebb46f7b2515f3096046e7f
- **240.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4812; state="title"; refs: 81685bb42e25490cb6d67a4c729ff7d7
- **240.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4812; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 5b4f622fcba94f8b982866d7baf5591e
- **240.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 1decd8bec4384c33b6b05cd5c3da8a90
- **240.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c6161d8bf1c74e178a5e5f035dae45d1
- **240.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4816; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 241.6s; refs: 39eb4da4ff144d02af4c11aa4e5ec084, d76b0c5634b64fae97ccf538c1bd266e, 1c302fa977134a998e522bbeac7fc34e, +2 trace refs
- **241.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4836; state="active"; refs: 21e06658fbba4b29b9380e8ed7f0a0ce
- **242.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4852; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 0807c2bf20c043d1b6a9d7fe4999f422
- **242.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 4856}; refs: bfcdb597d43e4f2697d3ca2aa2d8cae7
- **242.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 31a6c37dd1f64ba78c7ff63ac2b5d811
- **242.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4856; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1b5a811c4606488d9fb05db99f1cb421
- **243.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7ac5ffa1ad784a498733a91fbd08312b
- **243.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e856ba9eb2574730969109f828fb0d1b
- **243.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: d31182a857224d0c9aca145605990155
- **243.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6570abf59bcd4d27be4ac6ffeba59182
- **243.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b6ae8841e44446c98b77c99fb1385bbe
- **243.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c4c462d3ac8a445c861bc71e9d2fc967
- **243.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: f703fc6c4e3d4ac491836b88939b3ccf
- **243.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4ed2400eeba246bca272a887410a77e6
- **243.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7892a401fc2848459b98438a0797f887
- **243.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: dfff0082585d4cbfa017a8945acc26f0
- **244.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8a871e53ba8f40428c8d1b8077ba386f
- **244.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: c05cd9a1f65f4e98a4c63ade699ede8b
- **244.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 92eb3f41bbd6438da484d6a8f8a05f21
- **244.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 09e4bba9040d443c8521c327d05d8457
- **244.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cfd135f057804aee894ea98dc15c9222
- **244.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 686983f680334a8eb42ab36d61ff3628
- **244.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8a8feea4d5874228a95f98b096774999
- **244.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b3798e2353584671a6e4cdbff7d4850a
- **244.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3c57f2b72e9b432cbc011759f7d3c07f
- **244.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ddc2a048a88443a2ac8dd6da244b1fdf
- **245.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 40ba0d34bcec45c0bf4c2cc5e6800890
- **245.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: c67f3d3c8d3f4e82bd6a90af854fe98f
- **245.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 760d185933974d2b806976b98eff3d42
- **245.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2af4a76a40e143569db6abcdbeae798e
- **245.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 55f3c69b28b646fd9d0a42e79cc9a64d
- **245.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: fc49e0b4fcc6467990b6da9a292a9fbc
- **245.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 21417465c37d4bcc850192d7f00e1df8
- **245.60s | G2** Lifecycle active->title; obs=gga-1:off_line:4912; state="title"; refs: 7966608295c3473daa230fe3ff6de2dc
- **245.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4912; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: c825966041ab4d3dbee2f9537033faeb
- **245.80s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: b16cd4a950244441b6c60bd7f92ac5b5
- **245.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 71cdc639c4a44f1ca0527d2cb62aef29
- **245.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4916; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 246.6s; refs: 4b67fe20065d4ff083a7351a9f2b5267, f728bea461954ee19ba35d61b5a6bfcc, 66097858a4b74fb181b97bc5b8223fca, +2 trace refs
- **246.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: c130c273dccb48b495b7a26afdfc67f3
- **246.80s | G2** Lifecycle title->active; obs=gga-1:off_line:4936; state="active"; refs: e51de12a74d34392a91bbb554d40d45a
- **246.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4936; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 85e8b0f3770247f7b37e6ad2099a6a3f
- **247.00s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft"], "start_frame": 4940}; refs: 568f38f5d4db422b8d3b0ed9404e989a
- **247.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 22a086bf600247be919b6c961a11df20
- **247.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4940; action={"params": {}, "tool": "skip"}; visual=unclear; refs: dc428f01c2d1487086f1940320126dd0
- **247.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1522efa824dc447e9f1023f04378b74f
- **247.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4944; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a1048bb3ed6945feb405a7412d654e07
- **247.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 91fe14cf257049da8f7b5a59822f5d3f
- **247.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4948; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8fe427b8635b49b28f60c2b4df411948
- **247.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 9ec22b448ff94043aa4d5d3496d3969a
- **247.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4952; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 395}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 248.4s; refs: 10c4da80b78140929183fef5c4633dc6, 7b9d4bd9ab8c4ce7930904e5dfa55d50, 08315eeb551f4056b6585e68442e670a, +2 trace refs
- **247.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 395], "release_at_end": false, "start_f; refs: 78720c9690874035a99ed9c5912febd8
- **247.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 0206a89f20674ee99b6f0cf3b7bd663f
- **248.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:4972; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 249.6s; refs: 15627bedbd4b4f51b4b38713e7d0ec1e, 38a260e3e97746629c0b943fb274cc1a, e20e9b5c0a964bd3b93806eaee9a166f, +3 trace refs
- **249.80s | G2** Lifecycle active->title; obs=gga-1:off_line:4996; state="title"; refs: e74e550143434eadb131207a12be11d2
- **249.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:4996; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: a0e4f6245af74690abb3d0c24d681189
- **250.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: fa41b5606e8249f68b591743a549ba02
- **250.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d4c162e6f146467faacc86eec19b7d69
- **250.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5000; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 250.8s; refs: 4eff13d5237041b2998652877f1a43a7, de158a6f54174551bbca9c4b17c3043d, 11c7b76948ec4038bd5e41cf0bfed6e2, +2 trace refs
- **250.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86cd2fe5924140158a26e87d8fb0dcbd
- **251.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5020; state="active"; refs: 2e1b1f1e50c7435ba44aa81abbb3e7fe
- **251.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5020; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 395}, {"buttons": [], "duration_ms":; visual=unclear; repeated 6 times through 252.0s; refs: e037659b2ceb4089af06d648778b8f5c, 514301b9947641129266323f36698969, 4ec8cae4f7a14414bd2c0db529c6f562, +3 trace refs
- **251.20s | G4** Action feedback: running owner=unknown; actual_input=false; refs: fad9139035b84a469b9a8ac94807daaa
- **252.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5044; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 395}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 252.4s; refs: 739c1936cce14e0f996229b2d52786d2, 4bad8e3bdbe74fb48e7dd062e5754aff
- **252.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 395], "release_at_end": false, "start_f; refs: dcf4b8f7365740f9b6941931c7f45257
- **252.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5052; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 5ddf5954c6cc4db687be470df4b13554
- **252.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 5056}; refs: b9bfb8c6f5664fb39bc3ad85d8f52b17
- **252.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5056; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 822b2fda9ed14fc285f96a18b7ea34fc
- **253.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a819dd51a40e463a86f1701a46ea7d93
- **253.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5060; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 0bc74a75550b4041933d40c2092b54f1
- **253.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb81282a509343588f50482465e9759d
- **253.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5064; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2ce0f4f867264a68b2b7aa6ce645e782
- **253.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: eca62db63d584b528bbd7072e5090594
- **253.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5068; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 8ab5aa0c2abe482db8e2ba7da64d8d0d
- **253.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 11952f18623441328c04e095bdabba8e
- **253.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5072; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 8bae877c8db8404da17a3a9ef74606cf
- **253.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 6595c1dbb4f9484280d3c33dc9ba4c55
- **253.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5076; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5722d6dd77cf4b18b5def38b78d8b19b
- **254.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9c6ab16bcf0c413a80be1a6e320b470b
- **254.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5080; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2f6a760bbf4c43b49abc958c3fd522f3
- **254.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1f4ec8a2a8134af0a5cedefd27654bd1
- **254.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5084; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8093c04879fa46f5af89ddadc6329956
- **254.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 58c3361b13f24da3ac28d8a413a4654d
- **254.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5088; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 839858a5e4c2484c9615f8d3e405ee34
- **254.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ebe842c9c5c8450b803ab5ff03822f61
- **254.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5092; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 8d7fc4b18f454d85b23bbb26f89c1040
- **254.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 28869789b02047e686cddc20d064e667
- **254.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5096; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cf965fb344244b2fac8c7f296c168a51
- **255.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 78d28b36e1054759b3abe109d607dc2d
- **255.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5100; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 256.2s; refs: 23b5ca486b1140fab433755fa5b21b59, 8bd4b49b38344c4d97df69d918fd55c6, 5de6460de6e14724a8976a20d922636a, +4 trace refs
- **255.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b4565a2f49e046d68313d488663f3522
- **255.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 1eca20e339dc4b64b57bf7c506b40c41
- **256.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5128; state="title"; refs: 656accff784e48a390c9a9621f26c3f5
- **256.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5128; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: f6e45b829f0e460b84a1e0f14504298f
- **256.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: aa210147ed6d42bea516e03c73994e35
- **256.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5132; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 257.4s; refs: c6d5c8b1787e46e4a90535cbc5a06727, eb9cf595d29b4b8f93c5df28948904db, 6fd2aa9c82da4b4590e29a391d984e4c, +2 trace refs
- **257.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5152; state="active"; refs: 5444535b4179446781cdd3a449f098e8
- **258.00s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "release_at_end": false, "start_frame": 5160, "steps": [{"butto; refs: 74f34f074f4f469ea90f49bcde83c1a2
- **258.00s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 7e30be5ed2894501bb03a2766618779a
- **258.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5168; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 385}, {"buttons": [], "duration_ms":; visual=unclear; refs: d88aaeee3e5649a1bb550008892886d4
- **258.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: c6eb2b0ab9b64fa9bc05522ef89137af
- **258.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5172; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 372}, {"buttons": [], "duration_ms":; visual=unclear; refs: 77b30b06cd19438d8a3b68c693cb27da
- **258.80s | G4** Action feedback: interrupted owner=unknown; actual_input=false; refs: c18c29fa139e4a9194c71d584a946418
- **258.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5176; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 356}, {"buttons": [], "duration_ms":; visual=unclear; refs: 1ab0f98a087545949ea607bee5a15c9e
- **259.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5180; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: 04b542e8ec1a46d9a13d87bd9be412c1
- **259.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5184; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 346}, {"buttons": [], "duration_ms":; visual=unclear; refs: b294c927e9cf419f9f312d7f861fd9a1
- **259.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 346], "release_at_end": false, "start_f; refs: 364cbf6c91914d9b9df39189883a49ae
- **259.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5188; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: 4e79a1a035514b6cb723396be7c438f6
- **259.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: abd09965a18a43d7aeda98aef24a1040
- **259.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5192; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 260.6s; refs: b5e0c36ec8dc421a95c6bef617138855, 768d7d8df2b3449596ea9b31131cf393, 58ef521f745d45f4b10d1f26d4b5783e, +2 trace refs
- **260.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5216; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: 1f813c632b914a64b428e1f1cd4247f7
- **261.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5224; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 204, "y": 344}, {"buttons": [], "durat; visual=unclear; refs: 1c11643753b64040b02712e8f1d5a971
- **261.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5232; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 262.4s; refs: 01ee2afd408b4741a414349d09e07ddc, c1199e75667541f0a3c1b14832006a19, fb53076e09834284841c57d8a14ad112, +2 trace refs
- **262.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5252; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 96c61bab9ebf4c80928d1927c8a9993c
- **262.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 5256}; refs: b82969fd8c5f46fca857e78fc5ac2de6
- **262.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5256; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2333be0c80114402acf98cf84d01714f
- **263.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d22c818bbc5c41dca91956d24015917c
- **263.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5260; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 5248d677ca6e4ada9ffa8ac3e9403e96
- **263.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 376230d96b1140b4b4ea5dde6287dd16
- **263.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5264; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 19140dc72bd646299e8d95d2c9e1d2cd
- **263.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f407a5ad659e414eb38ec501c06fea53
- **263.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5268; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 1fdea8b3640c49b9a4c6c2936ba623c1
- **263.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e3891b894425420ca133b4716bf9a5e3
- **263.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5272; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 81b4444714a04f5da35d463fdb701823
- **263.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3703967b8f4e4c1682ce7294e954079a
- **263.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5276; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 265.2s; refs: 1761b97fc49848598400f15b152589ff, f05e3797e9e44e1b9044c0cc2d0fe1d2, 08ba7e8d058d4c19a04d0369f5afd8cb, +5 trace refs
- **264.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 69c0e99da2ed4bbb86fc517ffa32ba01
- **264.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: d07ce07a143a43b5ae01f9d8d2f55b68
- **265.40s | G2** Lifecycle active->title; obs=gga-1:off_line:5308; state="title"; refs: 11421dbeee434f279ec8bc65bf4d0a70
- **265.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5308; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: 2577cccb168c456fb2e5e72560f84193
- **265.60s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 781aec506f7e4d638bca28f96a6dae6f
- **265.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5312; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 266.4s; refs: 30413fc7bc0d4e629cdccec367ae657a, b7052f86d54241a78de06370474a5c38, 538dab4e5b744b71ab91885a179fb6f7, +2 trace refs
- **266.60s | G2** Lifecycle title->active; obs=gga-1:off_line:5332; state="active"; refs: 21308fd319e14902a19e55ff14e1edb9
- **266.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5332; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 80e6dcdf70d74436914b927544d2aa08
- **266.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown", "ArrowRight"], "start_frame": 5336}; refs: 808869ce07134cc398b1c3ef2cfb5e44
- **266.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3352c4dd99474d81a63aa53fb7aebe5a
- **266.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5336; action={"params": {}, "tool": "skip"}; visual=unclear; refs: df00b9aa86ca44f2906c5aab3862641b
- **267.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e5ffe8378e284f25a45a1d51b8af9d49
- **267.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5340; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: e123a19ec9004410aa731998718956ac
- **267.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c9fa1d63173345b1827ddd069d528cf2
- **267.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5344; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2a4cdbd4ec9a4579a02024cd9fd73b67
- **267.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 93a8c4f571614e54b23e29e26af05334
- **267.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5348; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: b15b002a4be9447a9a4f9b2f85e48d8d
- **267.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 60006173a87e43caadaa8754ac4ebe10
- **267.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5352; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: 347650913ecc45379671bdc056fc8225
- **267.80s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 344], "release_at_end": false, "start_f; refs: bc5d13d616d1400eabc9f05b2cd49189
- **268.20s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: cdc288c6f6644818a1cdacc036a4bfc1
- **268.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5368; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 204, "y": 344}, {"buttons": [], "durat; visual=unclear; repeated 4 times through 269.6s; refs: ef6836c7db5e41f1b2b64f1b7c3a588f, 2278529077ff4491bce931e3076c20a8, 09294a4735ea4baba3822ac99d057a08, +1 trace refs
- **268.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 05353aed35fe4c89a37d445ecc215b95
- **270.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5400; state="title"; refs: 92670bf4e38d4f8ebc938a66befe8c73
- **270.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5400; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: b5b7ee04d92243e29125e77a5101526d
- **270.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 94ddb468efc748d39da87818ae71f7c2
- **270.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: da2efe63fc9e404ab3fa8eb5cf56b526
- **270.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5404; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 4 times through 270.8s; refs: fa42fb57cd064509b6e874770c6fab66, e0b71e189b234bbbb701c2966c597181, 4ba94b763d1f4e909b44b26a8e415717, +1 trace refs
- **270.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7a58601e1160425b9b7556b3d5c6b9b4
- **271.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5420; state="active"; refs: 2d2d8a87f61840d593ebac99934dce33
- **271.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5420; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a", "w"], "x": 204, "y": 344}, {"buttons": [], "durat; visual=unclear; refs: a3cd690c15544c148cfdad19d55babf6
- **271.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["a", "w"], "mouse_endpoint": [204, 344], "release_at_end": false, "st; refs: e831b10e5943431dad840e9877fea19e
- **271.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 07690927461548c7bdb9d58f8da62be2
- **271.80s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: c6c74d0a7b4e4896922a8a05333e6af9
- **272.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5444; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["a"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: e636f1b402974b6abbe10530ef43b5d1
- **272.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 79db6fe531d644bcba5507d24b4465d1
- **272.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5448; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: a3a6501e024d431cb8b9e7274a0bc001
- **272.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5452; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0769115d28ae43479a885af2e99869c7
- **272.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowDown"], "start_frame": 5456}; refs: c64dfd7c0b8745439c197f61e2ea1817
- **272.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5456; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9d4aaf50da724bc29fb8bdcaef2332af
- **273.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 14b0869c677444e5a548182157d84229
- **273.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5460; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e8ce66b2d668498c807d72fdcb2e61a6
- **273.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 375f04ccddf7401aa82f99b979d90e26
- **273.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5464; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 5a5163ee10e8477790d9f7e050140789
- **273.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 4c7a1b31f08f4f7794c9fccbd45b47d2
- **273.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5468; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5b16acf5472849f6b775b7620d8cff9f
- **273.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 26e4020a85a04c7ebf6f8bdd22bf30fa
- **273.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5472; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 142b8fcfeca047f284e70cc78c2c36f6
- **273.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3510b0977d7e447eb944f8fdfac4ff6b
- **273.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5476; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d935d2b2bddf47129a9d00fde75d99d2
- **274.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3f67d9e03474401382799fbdf80dba3d
- **274.00s | G2** Lifecycle active->title; obs=gga-1:off_line:5480; state="title"; refs: d2a4676fd6334786906abbcc10705328
- **274.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5480; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: e389af31f0904343a50c06e4da6c618a
- **274.20s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: cd7230ded0b74343ae91166622304e0c
- **274.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6faa7f18a6804cee8ab8a1ecb88ec6f7
- **274.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5484; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 275.0s; refs: d9da85328b78495185c920918663f0e6, 821a0ccd64454a9b859da2138cd4b390, 3dcb115321fe4aa8b0e01a10dea5605c, +2 trace refs
- **274.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 0b8f56a81ff44de595f9c64c50155d02
- **275.20s | G2** Lifecycle title->active; obs=gga-1:off_line:5504; state="active"; refs: a79147d3e80543deb79af6bad9f0e3a9
- **275.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5504; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: 259e8b2ffec340dfa9370b6ff8ffe25b
- **275.40s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowUp"], "start_frame": 5508}; refs: ee52221f4c9a421098d951dfbf89632e
- **275.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 337ed974f2ef420a802d7c4dcee6ddbd
- **275.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5508; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ad4cbe04ae1c41acadb23d1a184c404b
- **275.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 10138eeb43fd49f49127c60aba6751b4
- **275.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5512; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: ed30309d5388444b971f8f522b4337ed
- **275.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8c61f0c47a0040da910ec0a00b609b27
- **275.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5516; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 313de6111e244c1aac0ad390982ec399
- **276.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: f1100055d9db4c13bd11b9abfeadd06d
- **276.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5520; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowUp"]}, {"buttons": [], "duration_ms": 0, "keys": ; visual=unclear; refs: f30391d4ba754d5fa4e8a77634a26eb2
- **276.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 86e4e86772394cc3b05d5c005e52ec44
- **276.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5524; action={"params": {}, "tool": "skip"}; visual=unclear; refs: f94c910640714315acd8c85ae2ed7898
- **276.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 30fde7b6282d421a9da01cbd174a816c
- **276.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5528; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: dcc22531bad34e5db4d87a663faf1ebe
- **276.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: dc951684a302406c840130682d2c9270
- **276.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5532; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4f030fa9b9a349c0b00de9d4b8f0ff0c
- **276.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 289bc74d282b457e879b3e849658c70e
- **276.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5536; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 0a338b80534a45b487aea85fdda51cde
- **277.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1ff17937094a4e968a2fe16b13501a07
- **277.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5540; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 21ee45bd374b4eaaa41ff22d007f449c
- **277.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: fce1ec02af50449a83b26972e3211b6a
- **277.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5544; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 5809d5f07c244d1980fc0739f35e3a4a
- **277.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cb0ed8a94e9a49e7a54c95eebb76b25f
- **277.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5548; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e39f732cb1ad4ed98c3576ee7868b633
- **277.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ff04b899f17c4837a1ad03dd9175d639
- **277.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5552; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 278.0s; refs: b21034a961a546048235aaf162cfd238, 0daf2721cd6a40b7b52f9ee8ee3e6f21, 0734a5b8331246a8a54d4bb85b7579dc
- **277.80s | G4** Action feedback: running owner=unknown; actual_input=false; refs: eec98af493f74ac395f437e23139d756
- **278.20s | G2** Lifecycle active->title; obs=gga-1:off_line:5564; state="title"; refs: 9155a492a6ee4dfe8d5440e4459816f5
- **278.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5564; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: dd69205fe37240d7b0ba111b8ca758aa
- **278.40s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 2687e98a867548ea9477ee710c5a71f6
- **278.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 43f78a61fc094a338f7850ea79412b66
- **278.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5568; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 279.2s; refs: c8758644719148c0950bbd1b0b7fb148, f6cdb354638346d684774b11fedc26d4, 425f6df67e464dac94ac5b1b95872311, +2 trace refs
- **278.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e6e87549a31f4f57892cf0b23bef1899
- **279.40s | G2** Lifecycle title->active; obs=gga-1:off_line:5588; state="active"; refs: 65a478009ab949c2826db9818d1bdec7
- **279.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5588; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; repeated 3 times through 279.8s; refs: 4abd834ed7a748e99a04e4fce227c0e7, fe279be62c314ef3a94afa39ba45ed44, 73e9ecc1d51a454ea8d810e5e38c07e7
- **279.60s | G4** Action feedback: running owner=unknown; actual_input=false; refs: deaa96c4cd6848a5ae50bbdd6c88a4eb
- **281.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5620; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: c81c5a8e1fba41abbb377ccaaf3de685
- **281.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 344], "release_at_end": false, "start_f; refs: c7fc5c3b4d08468aa398902f64b72012
- **281.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5624; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; refs: 57b72645fd794de7b408dc4d6744cc8c
- **281.40s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5628; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: dc20dab054ef44528d20386212d46fdd
- **281.60s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5632; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; refs: 7d99225c42104fa7a9b5d4c3e9e2f5ca
- **281.80s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5636; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["s"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; repeated 2 times through 282.2s; refs: 043342aad6614cb0beee40b90b30391d, c32455e2dd74475a92c9e5f8b94765e7
- **282.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5652; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: bed2e89747014d1c8ec2ae7461e05239
- **282.80s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 5656}; refs: 0985e100f37c4ffc81f6648bdf27935f
- **282.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5656; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 785b207ab6174f36b4cce1afa2002b51
- **283.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a01bd0a15e92423e9bb95a7b7d3e5f7b
- **283.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5660; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: b4db0c28877b4e30852113fec1035087
- **283.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: cd213775ef144a9da8a1811c523bdcbd
- **283.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5664; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 0020e3038a754a6b980ba3b1eb828c5d
- **283.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1d8c5edffbf64d9da77d513199be862f
- **283.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5668; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: be07c7709b7c45f8be123283a4414a2d
- **283.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 467598066862446fa13392b656480c1a
- **283.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5672; action={"params": {}, "tool": "skip"}; visual=unclear; refs: cd66f32149964a9d91ecf45a76cfc0bb
- **283.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 8ef0db02d0524c3892732b591ad980c3
- **283.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5676; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: 34b12cbd09a14596afa932d4895050d2
- **284.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 3b36a71ee91848c58672c4209425e060
- **284.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5680; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 2cec2ea924b24c2bb3a4fd0caef54e87
- **284.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 3a391612217c48548adbcb79614b8fad
- **284.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5684; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ed27ff78d24849f59ca8ac9f071c0a5d
- **284.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e32e9dafbbd840c696f23bd3dab5ae25
- **284.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5688; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 35afdc00fe1a46498a1f9e188efd8a07
- **284.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b8c7a6031f714d47b2d4cbd9f5b91648
- **284.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5692; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowLeft"]}, {"buttons": [], "duration_m; visual=unclear; refs: ba81c65b76ea48488b29705b7dae3ba5
- **284.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 59d3aee7b0cf4f0f88138e2bf876d2a7
- **284.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5696; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 710384ea78f34705883e1804c74b4a64
- **285.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7c617610019c4657a5ca6e49189c2caa
- **285.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5700; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: a991119e93404152a7d83e2943924027
- **285.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 9353997d7ca64be1b0d4c6572eb00479
- **285.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6de709480e704fd594387f485dca560f
- **285.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 7fb548d6b1114cc48fda2a592507d51c
- **285.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5708; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: 9dc8890843d143c69880691f57cf01d5
- **285.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 5870a5d7f178439484162175c18111aa
- **285.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5712; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 38d2701de2c846d79d506f3ca24f01b3
- **285.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 43ccf841d3fc44a4b762610822d9f1bb
- **285.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5716; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft"]}, {"buttons": [], "duration_ms": 0, "keys"; visual=unclear; refs: e7763f59862c46118061674bd3284981
- **286.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 1105170c15644e18ab25bb5861d77fdb
- **286.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5720; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4a32dd79de48479ca3f277dc4fea9eff
- **286.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: d96de52ec05a46afa8004806a716bfe4
- **286.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5724; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 286.6s; refs: 67328a680b114b00bd6620b78518b52f, d2cf4a5aa855490ca2d2304b362d518e, e70a1a01e7404267996a5bdd247beac9
- **286.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ebb5640b18124bfc9751a1f9ac540998
- **286.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9e63c66ecf764cf4b590834825506b3b
- **286.80s | G2** Lifecycle active->title; obs=gga-1:off_line:5736; state="title"; refs: 6ecd2c06c3614f85942db5caec957dab
- **286.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5736; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: fa9126708bbc43a8b1dc27d76e5cc9c8
- **287.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: d5bcc5fdc71546a5b7610de9147415ff
- **287.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5740; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 287.8s; refs: 52c2b03a49474ef89cdd4078c3a8b085, 35e10bef195f4f28907fd01458c1e13b, e12d3d888d364a1e927f11a5986551cb, +2 trace refs
- **288.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5760; state="active"; refs: 1090bb2fb2334558962eefad00fdb3fc
- **288.40s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["s"], "release_at_end": false, "start_frame": 5768, "steps": [{"butto; refs: 6c92bba6c4704896bc88a789a87f8292
- **288.40s | G4** Action feedback: completed owner=lumine2; actual_input=true; refs: 1e811dedcb2042628a5f5a32cb00a5f4
- **289.20s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5784; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": [], "x": 204, "y": 344}, {"buttons": [], "duration_ms":; visual=unclear; repeated 19 times through 292.8s; refs: 1e2f619b72c34c14889c052116296e52, ad69a4333ae0470291c8404e3e68b4d0, ddc6e79546cd4d6c8e8ee04b2885e2b8, +16 trace refs
- **289.40s | G4** Action feedback: running owner=unknown; actual_input=false; refs: ea349800671e4086a5ccb31049cf05ef
- **293.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5860; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: f8ee6757bfc94581b6ce0a8c6e4b1abd
- **293.20s | G4** Physical input dispatched: set_keys; action={"action": "set_keys", "buttons": [], "keys": ["ArrowLeft", "ArrowUp"], "start_frame": 5864}; refs: 3133b524cd4d46cb98f94bc4b499caa2
- **293.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5864; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d2d36454a7c646068a9610929ef2eb13
- **293.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: ada3403893514e728692279f774187fd
- **293.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5868; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 4d25b5c7c8494512aaf5db4bc0d13fd3
- **293.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c963ade2792b4378b9a20d694b0ac16c
- **293.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5872; action={"params": {}, "tool": "skip"}; visual=unclear; refs: e55695f9df874bcaa775a0fbc5f4a865
- **293.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b66eac9696d84fd084c81107a1d301b3
- **293.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5876; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 8b3adb39ec344093b9ad44663f6ac5e3
- **294.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: de1ab47aa9e94f9885b0b4186064436e
- **294.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5880; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 4e61f35f231f4be1898b6a1e277fa4e8
- **294.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 86db5239ffbc4ba5a2f53bb2341985c3
- **294.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5884; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: d55036aef6b54205830e8d5fe505e962
- **294.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4dcc2e0212874559ba9e45a0cfced143
- **294.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5888; action={"params": {}, "tool": "skip"}; visual=unclear; refs: d108be737e9f4d2cb72addedf23e7f12
- **294.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: a25c0921ce7f4cef946bd3e1daf2f8f0
- **294.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5892; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: 519c68a40bdb4331b81bfbc9a4221453
- **294.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ef7763e96a1d4c329414f624afc5c503
- **294.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5896; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 83deb8f6e9e24f0fb0cf1803f278416a
- **295.00s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 66e8eaa8084b43faaa267ea7273da887
- **295.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5900; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowDown", "ArrowUp"]}, {"buttons": [], "duration_ms"; visual=unclear; refs: e9fceaf7542b40d89665ac6e8e6b22f2
- **295.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: a753a907b09547f695df4c233172b3aa
- **295.20s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5904; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 699693cdab6342d48ea306d14ef1b93d
- **295.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 00286e555fbd47b19c424cde9b17dd48
- **295.40s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5908; action={"params": {"steps": [{"buttons": [], "duration_ms": 1, "keys": ["ArrowLeft", "ArrowRight"]}, {"buttons": [], "duration_; visual=unclear; refs: 2f1e237ba422449397f1cfb42439d846
- **295.60s | G4** Action feedback: running owner=unknown; actual_input=true; refs: ac0310e5bc7e4dcfb04f5164e8b6d606
- **295.60s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5912; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 6c07e78da36149208ffd53a9ebe127e2
- **295.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: e3b0793e1d9942ac8c1126bf8393dac2
- **295.80s | G2** Lifecycle active->title; obs=gga-1:off_line:5916; state="title"; refs: f1a3d8ce4d8749cabcaea7bcb0cc0bc7
- **295.80s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5916; action={"params": {"hold_ms": 50, "key": "Space"}, "tool": "press_key"}; visual=unclear; refs: ef9ace5fb353413dbc0ad4c7ace6e6ac
- **296.00s | G4** Physical input dispatched: Space; action={"action": "press_key", "duration": 0.05, "key": "Space"}; refs: 85fd37c65dfe47aca738d666b34c0b9d
- **296.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3c8316e69f824647abfb43f206a817c7
- **296.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5920; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 296.8s; refs: c592be5b5e44466a81a21bec4dc3f2e0, eeba0ca894f34b92ab426e73df339ff9, fa662c0d325d4734a04ea3c97250560b, +2 trace refs
- **297.00s | G2** Lifecycle title->active; obs=gga-1:off_line:5940; state="active"; refs: 28815d1edd7240ca9c388edd50c2b805
- **297.00s | G3** Final behaviour source=cpu; obs=gga-1:off_line:5940; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 297.8s; refs: dc3be52b89c74c56a54366731bd2f619, 6d2cc1a3d20f48cab7b4d3a71543f3a9, 70906a138d154fde84e38f6e812627ee, +2 trace refs
- **297.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f79018da08b84a29bdc1249fc5281db9
- **299.00s | G3** Final behaviour source=lumine2; obs=gga-1:off_line:5980; action={"params": {"steps": [{"buttons": [], "duration_ms": 33, "keys": ["w"], "x": 204, "y": 344}, {"buttons": [], "duration_m; visual=unclear; repeated 5 times through 299.8s; refs: ff222078a0bf42e38d8688443b4fdf85, db2455e7e7984635977c44099dde0b1c, 3fb9f42684144611a0fb07fc1d3bf454, +2 trace refs
- **299.20s | G4** Physical input dispatched: lumine_chunk; action={"action": "lumine_chunk", "buttons": [], "keys": ["w"], "mouse_endpoint": [204, 344], "release_at_end": false, "start_f; refs: ca94e18a7c274d6c90998b910b66ae57
- **299.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: b9fbf83c231140918144b2b896c9d6ee
- **300.39s | G4** Inputs released during interruption; refs: 40901f58157849e09cac23172c77ce40

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 12; Missing evidence: 7; Not applicable: 6; Partial: 8; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 1, "incomplete": 3, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 1, "incomplete": 3, "timed_out": 0}

Classification freshness: `current`; classification duration: `39.346s`; investigation duration this resume: `547.786s`; cumulative investigation duration: `547.786s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1271.143s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| R-09 | incomplete | incomplete | 186.055 | 200.0 |  |
| asteroid_capitalist:lifecycle_uncertainty | failed | failed | 162.593 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V10.2' is unresolved or invalid |
| R-05 | incomplete | incomplete | 143.765 | 200.0 |  |
| R-12 | incomplete | incomplete | 55.373 | 200.0 |  |
| G3-visual-quality-evidence | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


