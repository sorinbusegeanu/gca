# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2", "duration_override_s": null, "duration_s_per_game": 300.0, "games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: INSUFFICIENT_EVIDENCE
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: No spatial.world_state trace events were recorded.

### S-02 — Input-grounded player identity evidence: INSUFFICIENT_EVIDENCE
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No input-grounded spatial identity events were recorded.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 4/4 across 1/1 repetitions.
Value: `{"configured_games": ["asteroid_capitalist", "blarglike", "cavebots", "off_line"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 4, "expected": 4, "missing": [], "run_id": "20261207_v102_submission_routing_300_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.7510210156138853, "errors": [], "expected_aggregate": 0.7510210156138853, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "historical_context", "compatible": false, "reference": "V8.8.9"}, {"classification": "historical_context", "compatible": false, "reference": "V8.1b"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 7210, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": [{"agent_metrics": {"action_effect_samples": 0, "capability_request_routes": [], "context_assembly_s": [], "context_budget_chars": [], "context_image_counts": [], "context_text_chars": [], "controller_active_input_s": 0.0, "controller_decision_latency_s": [], "controller_decisions": 0, "controller_directives_rejected": 0, "controller_events": [], "controller_generation_latency_s": [], "controller_handoff_reasons": {}, "controller_lifetime_s": [], "controller_ownership_s": 0.0, "controller_sources": [], "controller_waiting_s": 0.0, "controllers_activated": 0, "controllers_generated": 0, "controllers_rejected": 0, "controllers_terminated": 0, "controllers_validated": 0, "inference_errors": [], "inference_events": [], "inference_latency_s": [], "inference_requests_cancelled": 0, "inference_requests_completed": 0, "inference_requests_started": 0, "inference_requests_timed_out": 0, "lifecycle": {"recovery_failures": 0, "recovery_latency_s": [], "restart_attempts": 0, "start_attempts": 0, "states": {}, "successful_transitions": 0, "transitions": 0}, "lifecycle_evidence_chain": [], "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0, "macro_compilation_attempts": 0, "macro_compilation_failure_reasons": {}, "macro_compilation_successes": 0, "macro_duration_samples_s": [], "macro_events": [], "macro_execution_attempts": 0, "macro_execution_failures": 0, "macro_execution_successes": 0, "macro_failure_reasons": {}, "macro_generation_attempts": 0, "macro_horizon_completions": 0, "macro_ids": [], "macro_normalizations": [], "macro_parse_failures": 0, "macro_recent_failures": [], "macro_scene_invalidations": 0, "macro_seconds": 0.0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_failure_reasons": {}, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 0, "objective_reward_config": {"evaluator_data_available_to_agent": false, "mode": "coach", "weights": {"controllability": 0.25, "exploration": 0.4, "objective": 0.35}}, "objective_reward_events": [], "objective_reward_execution_feedback": [], "objective_reward_learning_updates": [], "objective_reward_measurements": [], "rejection_cue_events": [], "rejection_penalty_events": [], "rejection_reasons": {}, "rejection_selection_changes": 0, "response_executed_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_mode_events": [], "response_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_requested_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_selected_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tactical_worker": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tokens": {}, "visual_signatures_learned": 0, "visual_signatures_recognized": 0}, "bytes_written": 1125367, "dropped": 0, "dropped_essential": 0, "events": 1500, "finalized": true, "flush_complete": true, "flush_duration_s": 6.900995504111052e-05, "instrumentation_overhead_s": 0.09682428813539445, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.048364068265073, "total_instrumentation_overhead_s": 0.09682428813539445, "trace_bytes": 1125367, "trace_writer": {"bytes_written": 1125367, "dropped": 0, "dropped_essential": 0, "events": 1500, "flush_complete": true, "flush_duration_s": 6.900995504111052e-05, "instrumentation_overhead_s": 0.09682428813539445, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.048364068265073, "total_instrumentation_overhead_s": 0.09682428813539445, "trace_bytes": 1125367, "write_errors": 0, "writer_busy_s": 0.11511593766044825, "writer_terminated": true, "written": 1500}, "write_errors": 0, "writer_busy_s": 0.11511593766044825, "writer_terminated": true, "written": 1500}, {"agent_metrics": {"action_effect_samples": 0, "capability_request_routes": [], "context_assembly_s": [], "context_budget_chars": [], "context_image_counts": [], "context_text_chars": [], "controller_active_input_s": 0.0, "controller_decision_latency_s": [], "controller_decisions": 0, "controller_directives_rejected": 0, "controller_events": [], "controller_generation_latency_s": [], "controller_handoff_reasons": {}, "controller_lifetime_s": [], "controller_ownership_s": 0.0, "controller_sources": [], "controller_waiting_s": 0.0, "controllers_activated": 0, "controllers_generated": 0, "controllers_rejected": 0, "controllers_terminated": 0, "controllers_validated": 0, "inference_errors": [], "inference_events": [], "inference_latency_s": [], "inference_requests_cancelled": 0, "inference_requests_completed": 0, "inference_requests_started": 0, "inference_requests_timed_out": 0, "lifecycle": {"recovery_failures": 0, "recovery_latency_s": [], "restart_attempts": 0, "start_attempts": 0, "states": {}, "successful_transitions": 0, "transitions": 0}, "lifecycle_evidence_chain": [], "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0, "macro_compilation_attempts": 0, "macro_compilation_failure_reasons": {}, "macro_compilation_successes": 0, "macro_duration_samples_s": [], "macro_events": [], "macro_execution_attempts": 0, "macro_execution_failures": 0, "macro_execution_successes": 0, "macro_failure_reasons": {}, "macro_generation_attempts": 0, "macro_horizon_completions": 0, "macro_ids": [], "macro_normalizations": [], "macro_parse_failures": 0, "macro_recent_failures": [], "macro_scene_invalidations": 0, "macro_seconds": 0.0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_failure_reasons": {}, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 0, "objective_reward_config": {"evaluator_data_available_to_agent": false, "mode": "coach", "weights": {"controllability": 0.25, "exploration": 0.4, "objective": 0.35}}, "objective_reward_events": [], "objective_reward_execution_feedback": [], "objective_reward_learning_updates": [], "objective_reward_measurements": [], "rejection_cue_events": [], "rejection_penalty_events": [], "rejection_reasons": {}, "rejection_selection_changes": 0, "response_executed_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_mode_events": [], "response_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_requested_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_selected_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tactical_worker": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tokens": {}, "visual_signatures_learned": 0, "visual_signatures_recognized": 0}, "bytes_written": 1053629, "dropped": 0, "dropped_essential": 0, "events": 1501, "finalized": true, "flush_complete": true, "flush_duration_s": 9.934697300195694e-05, "instrumentation_overhead_s": 0.08036659483332187, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 2, "saturation": 0, "serialization_s": 0.046757672796957195, "total_instrumentation_overhead_s": 0.08036659483332187, "trace_bytes": 1053629, "trace_writer": {"bytes_written": 1053629, "dropped": 0, "dropped_essential": 0, "events": 1501, "flush_complete": true, "flush_duration_s": 9.934697300195694e-05, "instrumentation_overhead_s": 0.08036659483332187, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 2, "saturation": 0, "serialization_s": 0.046757672796957195, "total_instrumentation_overhead_s": 0.08036659483332187, "trace_bytes": 1053629, "write_errors": 0, "writer_busy_s": 0.09948582190554589, "writer_terminated": true, "written": 1501}, "write_errors": 0, "writer_busy_s": 0.09948582190554589, "writer_terminated": true, "written": 1501}, {"agent_metrics": {"action_effect_samples": 0, "capability_request_routes": [], "context_assembly_s": [], "context_budget_chars": [], "context_image_counts": [], "context_text_chars": [], "controller_active_input_s": 0.0, "controller_decision_latency_s": [], "controller_decisions": 0, "controller_directives_rejected": 0, "controller_events": [], "controller_generation_latency_s": [], "controller_handoff_reasons": {}, "controller_lifetime_s": [], "controller_ownership_s": 0.0, "controller_sources": [], "controller_waiting_s": 0.0, "controllers_activated": 0, "controllers_generated": 0, "controllers_rejected": 0, "controllers_terminated": 0, "controllers_validated": 0, "inference_errors": [], "inference_events": [], "inference_latency_s": [], "inference_requests_cancelled": 0, "inference_requests_completed": 0, "inference_requests_started": 0, "inference_requests_timed_out": 0, "lifecycle": {"recovery_failures": 0, "recovery_latency_s": [], "restart_attempts": 0, "start_attempts": 0, "states": {}, "successful_transitions": 0, "transitions": 0}, "lifecycle_evidence_chain": [], "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0, "macro_compilation_attempts": 0, "macro_compilation_failure_reasons": {}, "macro_compilation_successes": 0, "macro_duration_samples_s": [], "macro_events": [], "macro_execution_attempts": 0, "macro_execution_failures": 0, "macro_execution_successes": 0, "macro_failure_reasons": {}, "macro_generation_attempts": 0, "macro_horizon_completions": 0, "macro_ids": [], "macro_normalizations": [], "macro_parse_failures": 0, "macro_recent_failures": [], "macro_scene_invalidations": 0, "macro_seconds": 0.0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_failure_reasons": {}, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 0, "objective_reward_config": {"evaluator_data_available_to_agent": false, "mode": "coach", "weights": {"controllability": 0.25, "exploration": 0.4, "objective": 0.35}}, "objective_reward_events": [], "objective_reward_execution_feedback": [], "objective_reward_learning_updates": [], "objective_reward_measurements": [], "rejection_cue_events": [], "rejection_penalty_events": [], "rejection_reasons": {}, "rejection_selection_changes": 0, "response_executed_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_mode_events": [], "response_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_requested_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_selected_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tactical_worker": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tokens": {}, "visual_signatures_learned": 0, "visual_signatures_recognized": 0}, "bytes_written": 912417, "dropped": 0, "dropped_essential": 0, "events": 1500, "finalized": true, "flush_complete": true, "flush_duration_s": 8.180399890989065e-05, "instrumentation_overhead_s": 0.0786648674402386, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.04202417307533324, "total_instrumentation_overhead_s": 0.0786648674402386, "trace_bytes": 912417, "trace_writer": {"bytes_written": 912417, "dropped": 0, "dropped_essential": 0, "events": 1500, "flush_complete": true, "flush_duration_s": 8.180399890989065e-05, "instrumentation_overhead_s": 0.0786648674402386, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.04202417307533324, "total_instrumentation_overhead_s": 0.0786648674402386, "trace_bytes": 912417, "write_errors": 0, "writer_busy_s": 0.1052521065576002, "writer_terminated": true, "written": 1500}, "write_errors": 0, "writer_busy_s": 0.1052521065576002, "writer_terminated": true, "written": 1500}, {"agent_metrics": {"action_effect_samples": 0, "capability_request_routes": [], "context_assembly_s": [], "context_budget_chars": [], "context_image_counts": [], "context_text_chars": [], "controller_active_input_s": 0.0, "controller_decision_latency_s": [], "controller_decisions": 0, "controller_directives_rejected": 0, "controller_events": [], "controller_generation_latency_s": [], "controller_handoff_reasons": {}, "controller_lifetime_s": [], "controller_ownership_s": 0.0, "controller_sources": [], "controller_waiting_s": 0.0, "controllers_activated": 0, "controllers_generated": 0, "controllers_rejected": 0, "controllers_terminated": 0, "controllers_validated": 0, "inference_errors": [], "inference_events": [], "inference_latency_s": [], "inference_requests_cancelled": 0, "inference_requests_completed": 0, "inference_requests_started": 0, "inference_requests_timed_out": 0, "lifecycle": {"recovery_failures": 0, "recovery_latency_s": [], "restart_attempts": 0, "start_attempts": 0, "states": {}, "successful_transitions": 0, "transitions": 0}, "lifecycle_evidence_chain": [], "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0, "macro_compilation_attempts": 0, "macro_compilation_failure_reasons": {}, "macro_compilation_successes": 0, "macro_duration_samples_s": [], "macro_events": [], "macro_execution_attempts": 0, "macro_execution_failures": 0, "macro_execution_successes": 0, "macro_failure_reasons": {}, "macro_generation_attempts": 0, "macro_horizon_completions": 0, "macro_ids": [], "macro_normalizations": [], "macro_parse_failures": 0, "macro_recent_failures": [], "macro_scene_invalidations": 0, "macro_seconds": 0.0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_failure_reasons": {}, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 0, "objective_reward_config": {"evaluator_data_available_to_agent": false, "mode": "coach", "weights": {"controllability": 0.25, "exploration": 0.4, "objective": 0.35}}, "objective_reward_events": [], "objective_reward_execution_feedback": [], "objective_reward_learning_updates": [], "objective_reward_measurements": [], "rejection_cue_events": [], "rejection_penalty_events": [], "rejection_reasons": {}, "rejection_selection_changes": 0, "response_executed_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_mode_events": [], "response_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_requested_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_selected_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tactical_worker": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "event_sink_errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "last_event_sink_error": null, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tokens": {}, "visual_signatures_learned": 0, "visual_signatures_recognized": 0}, "bytes_written": 1188021, "dropped": 0, "dropped_essential": 0, "events": 1501, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00012421398423612118, "instrumentation_overhead_s": 0.06842629623133689, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.040324741625227034, "total_instrumentation_overhead_s": 0.06842629623133689, "trace_bytes": 1188021, "trace_writer": {"bytes_written": 1188021, "dropped": 0, "dropped_essential": 0, "events": 1501, "flush_complete": true, "flush_duration_s": 0.00012421398423612118, "instrumentation_overhead_s": 0.06842629623133689, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 1, "saturation": 0, "serialization_s": 0.040324741625227034, "total_instrumentation_overhead_s": 0.06842629623133689, "trace_bytes": 1188021, "write_errors": 0, "writer_busy_s": 0.07935135695151985, "writer_terminated": true, "written": 1501}, "write_errors": 0, "writer_busy_s": 0.07935135695151985, "writer_terminated": true, "written": 1501}]}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": [], "missing": []}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.056886, "p95_s": 0.0825, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.019438, "p95_s": 0.0311, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 5994, "mean_s": 0.076324, "p95_s": 0.107, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": [], "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: INSUFFICIENT_EVIDENCE
Expected: Model inference and response parsing complete successfully.
Observed: No inference lifecycle evidence.
Value: `{"completed_requests": 0, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 0}`

### T-04 — Tactical recommendation age and processing stages: INSUFFICIENT_EVIDENCE
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is unavailable s; successful requests 0/0; stage samples 0.
Value: `{"recommendation_age_s": {}, "stage_latency_s": {}, "submitted": 0, "successful": 0}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 0, "selected": 0, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: INSUFFICIENT_EVIDENCE
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Lifecycle evidence not available.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": [], "proposals": 0, "requests": 0, "responses": 0, "unmatched": 0}`

### R-08 — Input ownership and cleanup: INSUFFICIENT_EVIDENCE
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Input ownership evidence unavailable.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": [], "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: FAIL
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: Prolonged gaps with valid action proposals.
Value: `[{"duration_s": 299.6, "end_s": 299.8, "first_observation_id": "gga-1:asteroid_capitalist:4", "game_id": "asteroid_capitalist", "last_observation_id": "gga-1:asteroid_capitalist:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.2}, {"duration_s": 299.6, "end_s": 299.8, "first_observation_id": "gga-1:blarglike:4", "game_id": "blarglike", "last_observation_id": "gga-1:blarglike:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.2}, {"duration_s": 299.6, "end_s": 299.8, "first_observation_id": "gga-1:cavebots:4", "game_id": "cavebots", "last_observation_id": "gga-1:cavebots:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.2}, {"duration_s": 299.6, "end_s": 299.8, "first_observation_id": "gga-1:off_line:4", "game_id": "off_line", "last_observation_id": "gga-1:off_line:5996", "lifecycle_owned": false, "preceding_execution_id": null, "start_s": 0.2}]`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `82fd5ce847a94d11bf4c5d0c31963c7b` at `0.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d7db4a87a87d44f3b7dca736a2f99ac8` at `0.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `2cfbb01e2e454793a49fc534d7825423` at `0.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `5234f60641794ddd9616b9b2d107e819` at `0.2s`.

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"asteroid_capitalist": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "blarglike": {"decision_count": 1499, "lifecycle_samples": 0, "recovery": null}, "cavebots": {"decision_count": 1498, "lifecycle_samples": 0, "recovery": null}, "off_line": {"decision_count": 1499, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": [], "asteroid_capitalist": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 6, "physical_inputs": null, "selected_action_decisions": 1498, "selected_decisions": 1498}, "blarglike": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 6, "physical_inputs": null, "selected_action_decisions": 591, "selected_decisions": 1499}, "cavebots": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 1498, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 76, "physical_inputs": null, "selected_action_decisions": 100, "selected_decisions": 1498}, "off_line": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 1499, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 4, "physical_inputs": null, "selected_action_decisions": 1495, "selected_decisions": 1499}}`

### R-13 — Action persistence and cancellation: INSUFFICIENT_EVIDENCE
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: No terminal action execution evidence was available.
Value: `{"cancelled_fraction": null, "execution_states": {}, "terminal_executions": 0}`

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
Value: `{"failed_references": [], "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: FAIL
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 4, "first_recorded_s_by_episode": {}}`
Evidence: `episodes/gga-1:asteroid_capitalist/trace.jsonl` event `82fd5ce847a94d11bf4c5d0c31963c7b` at `0.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d7db4a87a87d44f3b7dca736a2f99ac8` at `0.2s`.
Evidence: `episodes/gga-1:cavebots/trace.jsonl` event `2cfbb01e2e454793a49fc534d7825423` at `0.2s`.
Evidence: `episodes/gga-1:off_line/trace.jsonl` event `5234f60641794ddd9616b9b2d107e819` at `0.2s`.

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

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective initialization timing compared with 2s/15s/20s targets.
Value: `{"episodes": {"20261207_v102_submission_routing_300_r01_01_asteroid_capitalist_asteroid_capitalist": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261207_v102_submission_routing_300_r01_02_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261207_v102_submission_routing_300_r01_03_cavebots_cavebots": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}, "20261207_v102_submission_routing_300_r01_04_off_line_off_line": {"actionable_guidance_delay_s": null, "first_observation_id": null, "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261207_v102_submission_routing_300_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/20261207_v102_submission_routing_300_r01_02_blarglike_blarglike/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/20261207_v102_submission_routing_300_r01_03_cavebots_cavebots/trace.jsonl` event `None` at `Nones`.
Evidence: `episodes/20261207_v102_submission_routing_300_r01_04_off_line_off_line/trace.jsonl` event `None` at `Nones`.

### E-06 — Strategic intervention effectiveness: INSUFFICIENT_EVIDENCE
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 0, "association_rate": null, "associations": [], "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`

### V82-01 — Indicator discovery and objective association: WARNING
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 0/0.
Value: `{"discovery_events": 0, "invalid": 0}`

### V82-02 — Indicator measurement integrity: INSUFFICIENT_EVIDENCE
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 0}`

### V82-03 — Indicator temporal consistency: INSUFFICIENT_EVIDENCE
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 0}`

### V82-04 — Objective reward semantics: INSUFFICIENT_EVIDENCE
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 0, "invalid": 0}`

### V82-05 — Reward attribution: INSUFFICIENT_EVIDENCE
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 0, "unmatched": 0}`

### V82-06 — Objective reward learning influence: INSUFFICIENT_EVIDENCE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 0}`

### V82-07 — Objective reward duplicate prevention: INSUFFICIENT_EVIDENCE
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 0}`

### V82-08 — Evaluator isolation: INSUFFICIENT_EVIDENCE
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 0}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": [], "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 0, "pairs": 0, "reward_events": 0, "score_samples": 1204, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: INSUFFICIENT_EVIDENCE
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 0, "malformed": 0, "scene_transitions": 0, "trial_events": 0}`

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | FAIL |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Missing evidence | F2-01 | INSUFFICIENT_EVIDENCE |
| F2-02 | Screenshot freshness at decision time | Not applicable | F2-02 | NOT_APPLICABLE |
| F2-03 | Repeated or frozen screenshots | Unimplemented | — | — |
| F2-04 | Black, blank or loading-screen persistence | Unimplemented | — | — |
| F2-05 | Visual feature validity and numerical bounds | Unimplemented | — | — |
| F2-06 | Scene-change detection consistency | Unimplemented | — | — |
| F2-07 | Visual detection confidence and coverage | Unimplemented | — | — |
| F2-08 | Visual processing latency and missed observations | Unimplemented | — | — |
| F3-01 | Episode and scene isolation of world state | Unimplemented | — | — |
| F3-02 | Observation provenance of stored facts | Unimplemented | — | — |
| F3-03 | Stale world-state information | Unimplemented | — | — |
| F3-04 | Contradictory structured knowledge | Unimplemented | — | — |
| F3-05 | Confidence updates and supporting evidence | Unimplemented | — | — |
| F3-06 | Temporal consistency of tracked entities and state | Unimplemented | — | — |
| F3-07 | Relevant memory retrieval and context duplication | Unimplemented | — | — |
| F4-01 | Action-effect attribution to actual executed inputs | Unimplemented | — | — |
| F4-02 | Input-to-effect temporal consistency | Unimplemented | — | — |
| F4-03 | Repeated mechanics experiments without new evidence | Unimplemented | — | — |
| F4-04 | Mechanics claims with supporting observations | Unimplemented | — | — |
| F4-05 | Contradictory mechanics hypotheses | Unimplemented | — | — |
| F4-06 | Predicted versus observed action effects | Unimplemented | — | — |
| F4-07 | Utilization of previously confirmed mechanics | Unimplemented | — | — |
| F5-01 | Strategic request trigger validity | Unimplemented | — | — |
| F5-02 | Event deduplication and cooldown effectiveness | Unimplemented | — | — |
| F5-03 | Strategic proposal freshness | Not applicable | F5-03 | NOT_APPLICABLE |
| F5-04 | Strategic proposal applicability | Unimplemented | — | — |
| F5-05 | Strategy lifetime and premature replacement | Unimplemented | — | — |
| F5-06 | Objective and strategy churn | Unimplemented | — | — |
| F5-07 | Guidance references valid action candidates | Unimplemented | — | — |
| F5-08 | Expected outcomes are subsequently assessed | Unimplemented | — | — |
| F5-09 | Actual influence of strategic guidance | Unimplemented | — | — |
| F5-10 | Strategy continuation, replacement and recovery effectiveness | Unimplemented | — | — |
| F6-01 | Macro response contract validity | Unimplemented | — | — |
| F6-02 | Macro compilation correctness | Unimplemented | — | — |
| F6-03 | Macro timing and execution horizon | Not applicable | F6-03 | NOT_APPLICABLE |
| F6-04 | Macro activation and rejection reasons | Missing evidence | F6-04 | INSUFFICIENT_EVIDENCE |
| F6-05 | Macro completion and interruption consistency | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| F7-09 | Key and mouse release correctness | Missing evidence | R-08 | INSUFFICIENT_EVIDENCE |
| F7-10 | Action duration and repeat timing | Unimplemented | — | — |
| F7-11 | Fallback execution after failures | Unimplemented | — | — |
| F7-12 | Episode termination and runtime resource cleanup | Unimplemented | — | — |
| F8-01 | Assessment availability and coverage | Unimplemented | — | — |
| F8-02 | Reward validity and numerical bounds | Unimplemented | — | — |
| F8-03 | Reward attribution to executed actions | Unimplemented | — | — |
| F8-04 | Reward correlation with evaluator-side progress | Unimplemented | — | — |
| F8-05 | Positive rewards during objective regression | Unimplemented | — | — |
| F8-06 | Negative rewards during objective improvement | Unimplemented | — | — |
| F8-07 | Potentially false stagnation assessments | Unimplemented | — | — |
| F8-08 | Strategy success and failure evidence | Unimplemented | — | — |
| F8-09 | Assessment horizon adequacy | Unimplemented | — | — |
| F8-10 | Consistency between expected and observed outcomes | Unimplemented | — | — |
| F9-01 | Learning updates supported by actual execution | Unimplemented | — | — |
| F9-02 | Repeated ineffective actions | Unimplemented | — | — |
| F9-03 | Repeated unsuccessful strategies | Unimplemented | — | — |
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| M-02 | Response contract and schema validity | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Missing evidence | R-06 | INSUFFICIENT_EVIDENCE |
| M-05 | Inference latency and latency outliers | Missing evidence | M-05 | INSUFFICIENT_EVIDENCE |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Missing evidence | R-07 | INSUFFICIENT_EVIDENCE |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


