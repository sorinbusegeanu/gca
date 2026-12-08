# Trace Analysis

## Deterministic checks

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.9", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": ["blarglike"], "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 15.59879002161324, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c2ce2311b96544889464afeba3fbbda9` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8150012f94744f0099b369751a5c5908` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb860989c2fc46e6a7590d845992e18d` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1afcae8b35f74069831457e75d5bd0ae` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d9d9ddac7a7347b9a6b1142d52a33506` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3cca6884d8334fcca810be55a2859dc2` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e33b44c9cc1e4ae7b5a95fe2f9b59963` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1b872386fa8f4c20bf1473bf64baa277` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d668f37f1a224a4f92fb317154ca3db2` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `623e6d9dc9ae439a9a102a82f302a7d9` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a6c28cee7dd4661abe82f4c072f64ed` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d61542741526405eb6dfa54683871cf3` at `2.6s`.

### S-02 — Input-grounded player identity evidence: INSUFFICIENT_EVIDENCE
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 0, "spatial_updates": 297}`

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": ["blarglike"], "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": [{"covered": 1, "expected": 1, "missing": [], "run_id": "blarg_v1029_complete_tactical_controls_60s_r01"}]}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": [], "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `[{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.8"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 2002, "malformed_lines": []}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": [{"agent_metrics": {"action_effect_samples": 0, "capability_request_routes": [], "context_assembly_s": [], "context_budget_chars": [], "context_image_counts": [], "context_text_chars": [], "controller_active_input_s": 0.0, "controller_decision_latency_s": [], "controller_decisions": 0, "controller_directives_rejected": 0, "controller_events": [], "controller_generation_latency_s": [], "controller_handoff_reasons": {}, "controller_lifetime_s": [], "controller_ownership_s": 0.0, "controller_sources": [], "controller_waiting_s": 0.0, "controllers_activated": 0, "controllers_generated": 0, "controllers_rejected": 0, "controllers_terminated": 0, "controllers_validated": 0, "inference_errors": [], "inference_events": [], "inference_latency_s": [], "inference_requests_cancelled": 0, "inference_requests_completed": 0, "inference_requests_started": 0, "inference_requests_timed_out": 0, "lifecycle": {"recovery_failures": 0, "recovery_latency_s": [], "restart_attempts": 0, "start_attempts": 0, "states": {}, "successful_transitions": 0, "transitions": 0}, "lifecycle_evidence_chain": [], "macro_acceptance_attempts": 0, "macro_acceptance_successes": 0, "macro_compilation_attempts": 0, "macro_compilation_failure_reasons": {}, "macro_compilation_successes": 0, "macro_duration_samples_s": [], "macro_events": [], "macro_execution_attempts": 0, "macro_execution_failures": 0, "macro_execution_successes": 0, "macro_failure_reasons": {}, "macro_generation_attempts": 0, "macro_horizon_completions": 0, "macro_ids": [], "macro_normalizations": [], "macro_parse_failures": 0, "macro_recent_failures": [], "macro_scene_invalidations": 0, "macro_seconds": 0.0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_failure_reasons": {}, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 0, "objective_reward_config": {"evaluator_data_available_to_agent": false, "mode": "coach", "weights": {"controllability": 0.25, "exploration": 0.4, "objective": 0.35}}, "objective_reward_events": [], "objective_reward_execution_feedback": [], "objective_reward_learning_updates": [], "objective_reward_measurements": [], "rejection_cue_events": [], "rejection_penalty_events": [], "rejection_reasons": {}, "rejection_selection_changes": 0, "response_executed_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_mode_events": [], "response_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_requested_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "response_selected_modes": {"controller": 0, "cpu": 0, "macro": 0, "native-qwen": 0, "strategic": 0}, "spatial_player_identity": [{"confidence": 0.0, "observation_id": "gga-1:blarglike:8", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:12", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:16", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:20", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:24", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:28", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:32", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:36", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:40", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:44", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:48", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:52", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:56", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:60", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:64", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:68", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:72", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:76", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:80", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:84", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:88", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:92", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:96", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:100", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:104", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:108", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:112", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:116", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:120", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:124", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:128", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:132", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:136", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:140", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:144", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:148", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:152", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:156", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:160", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:164", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:168", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:172", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:176", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:180", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:184", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:188", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:192", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:196", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:200", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:204", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:208", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:212", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:216", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:220", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:224", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:228", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:232", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:236", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:240", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:244", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:248", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:252", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:256", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:260", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:264", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:268", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:272", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:276", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:280", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:284", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:288", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:292", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:296", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:300", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:304", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:308", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:312", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:316", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:320", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:324", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:328", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:332", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:336", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:340", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:344", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:348", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:352", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:356", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:360", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:364", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:368", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:372", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:376", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:380", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:384", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:388", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:392", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:396", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:400", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:404", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:408", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:412", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:416", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:420", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:424", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:428", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:432", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:436", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:440", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:444", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:448", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:452", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:456", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:460", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:464", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:468", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:472", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:476", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:480", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:484", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:488", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:492", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:496", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:500", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:504", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:508", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:512", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:516", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:520", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:524", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:528", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:532", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:536", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:540", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:544", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:548", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:552", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:556", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:560", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:564", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:568", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:572", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:576", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:580", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:584", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:588", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:592", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:596", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:600", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:604", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:608", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:612", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:616", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:620", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:624", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:628", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:632", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:636", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:640", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:644", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:648", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:652", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:656", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:660", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:664", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:668", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:672", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:676", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:680", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:684", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:688", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:692", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:696", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:700", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:704", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:708", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:712", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:716", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:720", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:724", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:728", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:732", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:736", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:740", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:744", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:748", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:752", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:756", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:760", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:764", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:768", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:772", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:776", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:780", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:784", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:788", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:792", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:796", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:800", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:804", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:808", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:812", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:816", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:820", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:824", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:828", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:832", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:836", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:840", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:844", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:848", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:852", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:856", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:860", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:864", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:868", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:872", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:876", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:880", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:884", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:888", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:892", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:896", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:900", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:904", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:908", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:912", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:916", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:920", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:924", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:928", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:932", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:936", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:940", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:944", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:948", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:952", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:956", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:960", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:964", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:968", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:972", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:976", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:980", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:984", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:988", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:992", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:996", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1000", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1004", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1008", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1012", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1016", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1020", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1024", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1028", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1032", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1036", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1040", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1044", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1048", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1052", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1056", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1060", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1064", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1068", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1072", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1076", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1080", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1084", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1088", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1092", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1096", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1100", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1104", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1108", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1112", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1116", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1120", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1124", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1128", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1132", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1136", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1140", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1144", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1148", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1152", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1156", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1160", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1164", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1168", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1172", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1176", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1180", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1184", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1188", "provenance": "insufficient_input_motion_evidence", "track_id": null}, {"confidence": 0.0, "observation_id": "gga-1:blarglike:1192", "provenance": "insufficient_input_motion_evidence", "track_id": null}], "spatial_updates_ms": [15.619842917658389, 10.722817038185894, 11.008593952283263, 12.234749970957637, 12.693341937847435, 10.870876023545861, 10.008394019678235, 11.852241004817188, 11.64557202719152, 12.457118020392954, 16.301374998874962, 10.433905059471726, 10.281427996233106, 11.520887957885861, 11.533993063494563, 11.783160967752337, 10.615024948492646, 11.541606043465436, 11.219581007026136, 10.712638031691313, 10.64340805169195, 10.073106037452817, 11.768192984163761, 10.173895978368819, 12.091028969734907, 13.085789978504181, 9.94794094003737, 12.651131954044104, 9.286446962505579, 11.590748908929527, 12.718038051389158, 16.751009039580822, 11.724781012162566, 11.360536911524832, 12.199193006381392, 11.994938016869128, 12.389259994961321, 11.41483907122165, 10.856157983653247, 13.30742600839585, 8.933063014410436, 10.552858002483845, 9.881114936433733, 11.6468439809978, 12.902604998089373, 10.682531050406396, 10.12312003877014, 9.291357011534274, 11.517380946315825, 11.099184979684651, 10.045644012279809, 10.52469399292022, 12.685545952990651, 12.789292028173804, 11.744727962650359, 11.177412001416087, 11.233836994506419, 15.067093074321747, 17.325898981653154, 15.335538075305521, 12.60746002662927, 11.79270795546472, 12.447388959117234, 11.728378012776375, 10.338313993997872, 11.094916029833257, 9.538309997878969, 12.578536057844758, 11.582422070205212, 14.334024977870286, 12.32583005912602, 11.63581304717809, 11.533261043950915, 16.98523899540305, 10.405661072582006, 13.642695033922791, 13.706765952520072, 11.70946191996336, 10.510577936656773, 16.059448942542076, 11.224860092625022, 11.45334995817393, 11.332632973790169, 10.920228087343276, 13.236330938525498, 11.592732043936849, 10.150431073270738, 11.478076106868684, 12.715641991235316, 10.728958994150162, 11.642165016382933, 11.477775988169014, 13.439123053103685, 13.849052949808538, 9.939144016243517, 10.140001075342298, 10.664898087270558, 10.088253999128938, 8.955053053796291, 10.882036061957479, 11.541324900463223, 10.304540046490729, 11.911261011846364, 12.108371942304075, 13.411000021733344, 12.151062022894621, 11.060360935516655, 12.042848044075072, 17.073925002478063, 9.526918060146272, 12.681387946940958, 10.606518015265465, 12.444884050637484, 10.352670913562179, 10.47322794329375, 12.3806829797104, 11.86418195720762, 11.180457076989114, 15.468948986381292, 9.953020024113357, 10.871345992200077, 9.618601063266397, 10.106598027050495, 17.119069932959974, 15.623669023625553, 10.336771025322378, 10.72055206168443, 10.70183701813221, 12.69230805337429, 12.541285017505288, 12.737593962810934, 10.731042013503611, 10.725772008299828, 12.312334962189198, 11.153735918924212, 10.705915046855807, 10.470723034814, 11.395380948670208, 13.706094003282487, 11.541955987922847, 15.906860935501754, 11.815399979241192, 11.862949002534151, 10.718357982113957, 11.106187012046576, 14.138767030090094, 11.196966981515288, 13.095716945827007, 12.29532202705741, 12.687459005974233, 12.024673982523382, 10.943050030618906, 10.8242470305413, 9.402916068211198, 11.94774906616658, 11.507010087370872, 11.677099973894656, 12.867146986536682, 11.475490988232195, 11.828985065221786, 12.876154039986432, 11.629090062342584, 10.66371495835483, 9.939584066160023, 10.909226955845952, 11.716122971847653, 9.650029009208083, 10.011799982748926, 11.884500039741397, 10.843202006071806, 12.677891994826496, 14.253622968681157, 14.448710018768907, 12.467956054024398, 11.25174097251147, 10.514703928492963, 11.45609503146261, 12.046484043821692, 10.358812054619193, 11.278180056251585, 11.316642980091274, 11.192869977094233, 10.199081036262214, 11.795642087236047, 11.8201490258798, 12.405118090100586, 12.12394901085645, 9.038018994033337, 14.76638694293797, 12.390139978379011, 14.316019951365888, 10.92894293833524, 9.741091053001583, 12.395949917845428, 11.38189504854381, 11.13293704111129, 10.550873004831374, 12.552094995044172, 11.933572008274496, 9.597770986147225, 11.455943924374878, 11.916910065338016, 12.50972505658865, 10.059979045763612, 11.107629048638046, 11.077441973611712, 11.490167933516204, 11.355374939739704, 11.229108087718487, 13.417260022833943, 16.07817190233618, 11.584255029447377, 14.519282034598291, 9.331441018730402, 12.332751997746527, 9.413824998773634, 14.525893959216774, 10.70002291817218, 10.474549024365842, 9.543768945150077, 11.46804599557072, 11.455191997811198, 11.571530951187015, 10.829195962287486, 12.585847987793386, 10.799078969284892, 10.62465098220855, 11.671388987451792, 12.954710982739925, 9.671117994002998, 11.47723407484591, 10.560050024650991, 11.315951007418334, 10.748844011686742, 16.686746035702527, 10.195294045843184, 12.758321012370288, 12.172090006060898, 10.004505049437284, 10.723405983299017, 10.647654067724943, 11.281816055998206, 8.893817896023393, 10.715120937675238, 13.764181989245117, 10.804848978295922, 10.8658840181306, 11.756569030694664, 11.626653955318034, 11.566941975615919, 11.061311000958085, 10.187670006416738, 10.67670900374651, 11.198739986866713, 13.116734917275608, 16.831528046168387, 12.307853903621435, 11.48939598351717, 10.222694952972233, 11.043868027627468, 11.967424070462584, 12.049598968587816, 10.092250071465969, 11.703527998179197, 14.732932904735208, 11.964709032326937, 12.757720076479018, 13.072781963273883, 17.429461935535073, 12.583773001097143, 11.475168983452022, 10.910227079875767, 11.339063057675958, 11.338572017848492, 13.477894011884928, 12.354672071523964, 11.716142063960433, 12.334685074165463, 10.924212983809412, 12.074635946191847, 11.27658598124981, 9.826569934375584, 11.310620000585914, 15.59879002161324, 12.196786003187299, 11.339413933455944, 11.010485934093595, 11.171699035912752, 12.216733070090413, 15.085294959135354, 11.373248067684472, 11.484637041576207, 10.921078035607934, 8.949683047831059, 10.902662994340062, 13.41825199779123, 9.077441995032132], "tactical": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "event_sink_errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "last_event_sink_error": null, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tactical_worker": {"abstained": 0, "accepted": 0, "cpu_agreement": 0, "dispatch_event_count": 0, "dispatched": 0, "errors": 0, "event_sink_errors": 0, "events": [], "expired": 0, "health_checks": 0, "image_tokens": 0, "image_tokens_available": false, "invalid": 0, "last_event_sink_error": null, "latency_s": [], "output_tokens": 0, "recommendation_age_s": [], "recommendation_event_count": 0, "recoveries": 0, "reported_input_tokens": 0, "requests": 0, "selected": 0, "selection_event_count": 0, "skipped": 0, "submitted": 0, "superseded": 0, "text_input_tokens": 0, "valid": 0}, "tokens": {}, "visual_signatures_learned": 0, "visual_signatures_recognized": 0, "visual_workers": {"assessment": {"dropped_frames": 0, "last_latency_s": 0.0012032210361212492, "processed_frames": 298, "queue_occupancy": 0, "throughput_hz": 3.8440894919939925}, "entity": {"dropped_frames": 0, "last_latency_s": 0.0603496260009706, "processed_frames": 298, "queue_occupancy": 0, "throughput_hz": 3.8438920746034806}}}, "bytes_written": 10187489, "dropped": 0, "dropped_essential": 0, "events": 1940, "finalized": true, "flush_complete": true, "flush_duration_s": 8.147303014993668e-05, "instrumentation_overhead_s": 0.4946193902287632, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.07070843572728336, "total_instrumentation_overhead_s": 0.4946193902287632, "trace_bytes": 10187489, "trace_writer": {"bytes_written": 10187489, "dropped": 0, "dropped_essential": 0, "events": 1940, "flush_complete": true, "flush_duration_s": 8.147303014993668e-05, "instrumentation_overhead_s": 0.4946193902287632, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 6, "saturation": 0, "serialization_s": 0.07070843572728336, "total_instrumentation_overhead_s": 0.4946193902287632, "trace_bytes": 10187489, "write_errors": 0, "writer_busy_s": 0.2547009789850563, "writer_terminated": true, "written": 1940}, "write_errors": 0, "writer_busy_s": 0.2547009789850563, "writer_terminated": true, "written": 1940}]}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": [], "missing": []}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.077516, "p95_s": 0.0873, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.028264, "p95_s": 0.0311, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.10578, "p95_s": 0.1155, "threshold_s": 2.0}`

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

### R-09 — Action starvation: INSUFFICIENT_EVIDENCE
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-10 — Lifecycle ownership: INSUFFICIENT_EVIDENCE
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `[]`

### R-11 — Lifecycle telemetry completeness: INSUFFICIENT_EVIDENCE
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 0, "lifecycle_samples": 0, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": [], "blarglike": {"completed_actions": null, "completed_programs": null, "completed_without_physical_dispatch": null, "cpu_opportunities": 0, "cpu_suppressed_by_lifecycle": null, "dispatched_actions": null, "effective_actions": 0, "physical_inputs": null, "selected_action_decisions": null, "selected_decisions": 0}}`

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

### F1-01 — Primary objective initialization: INSUFFICIENT_EVIDENCE
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 0, "first_recorded_s_by_episode": {}}`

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
Value: `{"episodes": {"blarg_v1029_complete_tactical_controls_60s_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": null, "first_observation_id": "gga-1:blarglike:8", "objective_request_delay_s": null, "provisional_before_first_decision": false, "validated_objective_delay_s": null}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/blarg_v1029_complete_tactical_controls_60s_r01_01_blarglike_blarglike/trace.jsonl` event `261f44b7f7854be084da8bee158e1e94` at `Nones`.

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
Value: `{"aligned": [], "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 0, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 149, "malformed": 0, "scene_transitions": 0, "trial_events": 149}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 227.518 | 0.007195942223012672 / 0.009289863985031843 | 298 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |
| Strategic LLM | 0 | 0.0 | None / None | 0 / 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (None%) / 0 (None%) / 0 (None%) / 0 (None%) |

Physical execution owners (from confirmed action feedback): {}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.007195942223012672 / 0.009289863985031843 | 298 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |
| Strategic LLM | 0 | None / None | 0 / 0 | 0 / 0 | 0 / 0 | 0 | 0 (None%) | 0 (None%) | 0 (None%) | 0 (None%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/0 | N/A | none |
| Strategic LLM | 0/0 | N/A | none |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 30.0–60.0 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |
| 60.0–78.58717457007151 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ae12d4f49a8540839c11328f3c5b4226` |
| 1.2 | 0 | 0 | 0.0 | 0 | `edfc8545bbbf4e18a00bc9673ef4356f` |
| 2.2 | 0 | 0 | 0.0 | 0 | `f6bcfda920ba423d89638111d950c023` |
| 3.2 | 0 | 0 | 0.0 | 0 | `7f21f3704b3f407cb40ca965035211f5` |
| 4.2 | 0 | 0 | 0.0 | 0 | `e6cc86a3818f48598d7f4a3cfc22d2ad` |
| 5.2 | 0 | 0 | 0.0 | 0 | `6d0361758f0e48918e4f75c9dfb5090c` |
| 6.2 | 0 | 0 | 0.0 | 0 | `80c6b38c2ff14549b2bb55aa458b0f53` |
| 7.2 | 0 | 0 | 0.0 | 0 | `87ed35184fd142019d95ef626dd344ab` |
| 8.2 | 0 | 0 | 0.0 | 0 | `c945da2082c44335801ac922fdd1138c` |
| 9.2 | 0 | 0 | 0.0 | 0 | `21f06400be3241fca1b57a6ac6e906e2` |
| 10.2 | 0 | 0 | 0.0 | 0 | `d4289eadb9b04e29a4476bfd7461149d` |
| 11.2 | 0 | 0 | 0.0 | 0 | `fb6f65953c7e46bd9adb43e50ac4f0ea` |
| 12.2 | 0 | 0 | 0.0 | 0 | `41a150e75aa04bfc89c9e2277c3c6ed6` |
| 13.2 | 0 | 0 | 0.0 | 0 | `b78a8253304a40c7aac111dc9e53fe39` |
| 14.2 | 0 | 0 | 0.0 | 0 | `fc74ff497a2f41d18c2ea41039a826c5` |
| 15.2 | 0 | 0 | 0.0 | 0 | `b83d8fc773994dae9d61fb3c66cf2f3e` |
| 16.2 | 0 | 0 | 0.0 | 0 | `7708c88724bd4ac096a65e4624a274aa` |
| 17.2 | 0 | 0 | 0.0 | 0 | `69fcab3b381e4358bbec0bb71ec7c464` |
| 18.2 | 0 | 0 | 0.0 | 0 | `3cbce8b0990f48569f9c764f29f78b99` |
| 19.2 | 0 | 0 | 0.0 | 0 | `a1b87baf2878423fbbc683be8f3a2529` |
| 20.2 | 0 | 0 | 0.0 | 0 | `aa4b5febc6d146d789cb7f631758be63` |
| 21.2 | 0 | 0 | 0.0 | 0 | `57486bf9f5d54c6a96c933667341942c` |
| 22.2 | 0 | 0 | 0.0 | 0 | `440a63e67b154aada7383e4dc8183618` |
| 23.2 | 0 | 0 | 0.0 | 0 | `e1dcf0a7c70848fda5d74ac926ae2958` |
| 24.2 | 0 | 0 | 0.0 | 0 | `519cfd9214904884bbe529cf63d1aee1` |
| 25.2 | 0 | 0 | 0.0 | 0 | `f3366a58c81a4940801d250486c0e626` |
| 26.2 | 0 | 0 | 0.0 | 0 | `fa66510a87d245a08d39aea52c3cacba` |
| 27.2 | 0 | 0 | 0.0 | 0 | `255c55d4b0fc4211bae6d32a99fe0f78` |
| 28.2 | 0 | 0 | 0.0 | 0 | `22fdf6f26125483d9f17486e14e14969` |
| 29.2 | 0 | 0 | 0.0 | 0 | `a22960867b7e44edb7253a05bfac37e4` |
| 30.2 | 0 | 0 | 0.0 | 0 | `2faa0d1cbf6747e28135b963ab9d8fd4` |
| 31.2 | 0 | 0 | 0.0 | 0 | `5be07e6097e24d3eb17358167c845769` |
| 32.2 | 0 | 0 | 0.0 | 0 | `220ad1cb45db4f5a8d3c67c51499ff78` |
| 33.2 | 0 | 0 | 0.0 | 0 | `f92f27e7d442424991be4d7dc0bd12e6` |
| 34.2 | 0 | 0 | 0.0 | 0 | `e80ca985090942f78d57a3ce1a8bd14c` |
| 35.2 | 0 | 0 | 0.0 | 0 | `83d4f6de9ea244a388678a1dc364230b` |
| 36.2 | 0 | 0 | 0.0 | 0 | `95c296e3403e485184561ed4413a1bd1` |
| 37.2 | 0 | 0 | 0.0 | 0 | `2478e49f3251459294d22d2e551eb20a` |
| 38.2 | 0 | 0 | 0.0 | 0 | `0d83c9003e6d446a95d08b65db918d47` |
| 39.2 | 0 | 0 | 0.0 | 0 | `8257510e23484d9db90bccecd24f4062` |
| 40.2 | 0 | 0 | 0.0 | 0 | `52836817d9144e36ad0738ae7fe1b3dd` |
| 41.2 | 0 | 0 | 0.0 | 0 | `49c624331f2d42358326720ca9b08b29` |
| 42.2 | 0 | 0 | 0.0 | 0 | `af9609579c3b4d8a8b2b352be467ae8d` |
| 43.2 | 0 | 0 | 0.0 | 0 | `e7e36bb800b64a69942d135df6dc3d72` |
| 44.2 | 0 | 0 | 0.0 | 0 | `9367e9f912004336a7ba51cc3699cb68` |
| 45.2 | 0 | 0 | 0.0 | 0 | `2d09fc776f534399af01d2a393e869a2` |
| 46.2 | 0 | 0 | 0.0 | 0 | `2616a8eac8ab4694a6994f5f53e9d9d4` |
| 47.2 | 0 | 0 | 0.0 | 0 | `4be8c6f5a1c14b21ae0576ef378711c5` |
| 48.2 | 0 | 0 | 0.0 | 0 | `0a641a6ae4624f81b730a911c3def935` |
| 49.2 | 0 | 0 | 0.0 | 0 | `d4d612351d124caba1f47d6cacbc5d8a` |
| 50.2 | 0 | 0 | 0.0 | 0 | `5166b8f992f846c794568640a95cc8d0` |
| 51.2 | 0 | 0 | 0.0 | 0 | `443f05f306aa4cbebbb81fa59bb32fec` |
| 52.2 | 0 | 0 | 0.0 | 0 | `9602eb2f88f443bbbbf505b9b340cb6b` |
| 53.2 | 0 | 0 | 0.0 | 0 | `db32d21d5c78474ea119de11ae3a465c` |
| 54.2 | 0 | 0 | 0.0 | 0 | `a7633e6bcf7a479d99bc2d589af4156c` |
| 55.2 | 0 | 0 | 0.0 | 0 | `e3f48d9440b14dffa9838cec95023e9c` |
| 56.2 | 0 | 0 | 0.0 | 0 | `77e70970d2f04da68e360669c338a743` |
| 57.2 | 0 | 0 | 0.0 | 0 | `f7d89eea0a7349e7810a67147693f86a` |
| 58.2 | 0 | 0 | 0.0 | 0 | `bda2260b24054bc6b38a82299debf996` |
| 59.2 | 0 | 0 | 0.0 | 0 | `944b50ae90394db78a12b3e55eccdb0a` |
| 60.0 | 0 | 0 | 0.0 | 0 | `6184eb98c5804694bec25da3704ceb91` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

No action-sequence lifecycle events were recorded.

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

No explicit recurring failure signal was recorded.

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** no explicit component failure classification
- **Strategic LLM:** no explicit component failure classification

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|---|
| blarglike | 0 / 0 | 0 | 0 | 0 | none recorded | 0 / 0 | 0 | 0 / 0 | 0 | not_exercised_or_not_instrumented | none recorded | none |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 0 | 0 | 0 | missing_runtime_gate_diagnostics (0) | no exact rejection gate recorded | no unresolved transition evidence sampled |

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Missing evidence | F1-01 | INSUFFICIENT_EVIDENCE |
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
