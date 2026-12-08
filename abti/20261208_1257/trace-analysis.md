# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.22", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 30.69729800336063, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `35d398b0080841728053134ad7896ff6` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `02faf7199b5b46afaa719340f6ffd4ff` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e985bf21d3ef44939a53823afd2ff368` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c76c518d69b547f788e8ca2ab960561f` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `480ba97f074b4e67a7a5ad8d90648c03` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `279d0836e23f4c90adc7c1b52a16c272` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `66e1fa0661474fa9b067dcd6da40a16e` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `51214cd6650d4f9b9481714cce688da5` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a8542bab4c1a4b438ac17fd344a9fda7` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4c92dbbc27e74411a28eca0d7e77a63d` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cbbadbfc77f744019043074c7dd17025` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `50beb87bfddf49e387f71a06dccfc268` at `2.6s`.

### S-02 — Input-grounded player identity evidence: WARNING
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: No repeated input-grounded player identity reached the confidence threshold; visual role guesses remain unverified.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 0, "physical_input_events": 274, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97bd62546f5e4738ad743e15808e7789` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b221ea4af56045a5963e0b700abb476f` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b01a1ff582e41b2bbfe4ddb3e534a71` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `50cf6e5091ff46f3aabb035887a0104c` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7265631b1dff4b1ca710bff10a5b96e4` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e42df77b8954b878fcc596e99cf6c5f` at `2.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8569f9e4094b468f9bdfc0c0fb78734b` at `2.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d5f0e9b90634529a6e9e587ac605f89` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ff77520362a945cb8788890fa9ec1bdf` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `16493a4c3e3740c9ab1652e34357a1cc` at `3.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4defa0dace5c4f3dae1c91091b68c7c7` at `3.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `594bb13060f94d25b59c3f5f045c0c49` at `3.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1257_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.21"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4904, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [18.962060802965425, 5.141531192930415, 14.009654917055741, 5.400028228992596]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1791, "prompt_tokens": 96270, "total_tokens": 98061}}, "bytes_written": 15677442, "dropped": 0, "dropped_essential": 0, "events": 4842, "finalized": true, "flush_complete": true, "flush_duration_s": 9.541900362819433e-05, "instrumentation_overhead_s": 0.6697998390300199, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 10, "saturation": 0, "serialization_s": 0.13964916963595897, "total_instrumentation_overhead_s": 0.6697998390300199, "trace_bytes": 15677442, "trace_writer": {"bytes_written": 15677442, "dropped": 0, "dropped_essential": 0, "events": 4842, "flush_complete": true, "flush_duration_s": 9.541900362819433e-05, "instrumentation_overhead_s": 0.6697998390300199, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 10, "saturation": 0, "serialization_s": 0.13964916963595897, "total_instrumentation_overhead_s": 0.6697998390300199, "trace_bytes": 15677442, "write_errors": 0, "writer_busy_s": 0.4475916636874899, "writer_terminated": true, "written": 4842}, "write_errors": 0, "writer_busy_s": 0.4475916636874899, "writer_terminated": true, "written": 4842}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.078121, "p95_s": 0.087, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013560147865381617, "p95_s": 0.016753448056988418, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.112288, "p95_s": 0.1249, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: WARNING
Expected: Model inference and response parsing complete successfully.
Observed: Inference failure or response parsing failure occurred during gameplay.
Value: `{"completed_requests": 4, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `273798c154694da38a1d4ba502ff72af` at `81.08382357400842s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 1.6486061909236014 s; successful requests 4/31; stage samples 70.
Value: `{"recommendation_age_s": {"count": 4, "mean": 1.5098172922153026, "p95": 1.6486061909236014}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 4, "mean": 1.5098172922153026, "p95": 1.6486061909236014}, "inference_s": {"count": 4, "mean": 1.2534299732360523, "p95": 1.260395887074992}, "preprocessing_s": {"count": 31, "mean": 0.019424934169247506, "p95": 0.03479703899938613}, "queue_s": {"count": 31, "mean": 0.04243487883509407, "p95": 0.19888390298001468}}, "submitted": 31, "successful": 4}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 4, "selected": 2, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 5, "responses": 5, "unmatched": 0}`

### R-08 — Input ownership and cleanup: PASS
Expected: Input is owned by one executor and all held inputs are released at episode end.
Observed: Ownership and cleanup evidence is internally consistent.
Value: `{"held_at_end": {}, "legacy_cleanup_unverified": 0, "official_executor_teardown": {"count": 0, "samples": []}, "owner_conflicts": 0, "release_failures": 0}`

### R-09 — Action starvation: PASS
Expected: Valid gameplay opportunities do not go unserved for prolonged intervals.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-10 — Lifecycle ownership: PASS
Expected: Unresolved lifecycle ownership yields to gameplay within the configured limit.
Observed: No qualifying gaps in available decision evidence.
Value: `{"count": 0, "samples": []}`

### R-11 — Lifecycle telemetry completeness: PASS
Expected: Lifecycle decisions record state and ownership consistently.
Observed: Lifecycle state coverage across recorded decisions.
Value: `{"blarglike": {"decision_count": 298, "lifecycle_samples": 298, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 274, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 25, "dispatched_actions": 274, "effective_actions": 279, "physical_inputs": 274, "selected_action_decisions": 279, "selected_decisions": 298}}`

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

### M-05 — Inference latency outliers: PASS
Expected: Responses stay within their request deadline and any configured latency limit.
Observed: Latency distributions exclude cancellations. Outliers exceed a recorded deadline or configured latency limit.
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 9.7048415, "p95_s": 18.962061}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 19.342203486012295}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.4040404040404043, "lifecycle_s": 59.4, "observed_s": 24.000000000000014}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 8, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 19.342203486012295}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1257_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 19.08928152092267, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.01383131998591125, "provisional_before_first_decision": true, "request_id": "992305d9fc1d403c8096bdbb4f8865f6", "stage_timings_s": {"commit_s": 0.11120907391887158, "eligible_wait_s": 0.0014309380203485489, "inference_s": 18.962061, "request_preparation_s": 0.0002661600010469556, "route_to_request_created_s": 0.0007671810453757644, "scheduling_s": 0.012641033972613513, "validation_s": 0.0006316560320556164}, "validated_objective_delay_s": 19.087889185990207}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1257_r01_01_blarglike_blarglike/trace.jsonl` event `65c51c4a1acf48a093833150c07f3a6b` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 42, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1257_r01_01_blarglike_blarglike", "guidance_event_id": "e9d3d5d074f24776a6d475c9cceccee2", "guidance_request_id": "992305d9fc1d403c8096bdbb4f8865f6", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1257_r01_01_blarglike_blarglike", "guidance_event_id": "9101a4a772c3458aa21b50cf102fc572", "guidance_request_id": "992305d9fc1d403c8096bdbb4f8865f6", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1257_r01_01_blarglike_blarglike", "guidance_event_id": "a4095b6d4d9f4bc6b79c225364c16800", "guidance_request_id": "992305d9fc1d403c8096bdbb4f8865f6", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1257_r01_01_blarglike_blarglike", "guidance_event_id": "fa4301c40fc24f7da133610cc6a5a9d2", "guidance_request_id": "992305d9fc1d403c8096bdbb4f8865f6", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1257_r01_01_blarglike_blarglike", "guidance_event_id": "e56fce6b3d6342efba9ef8107b21b787", "guidance_request_id": "992305d9fc1d403c8096bdbb4f8865f6", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e9d3d5d074f24776a6d475c9cceccee2` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9101a4a772c3458aa21b50cf102fc572` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a4095b6d4d9f4bc6b79c225364c16800` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa4301c40fc24f7da133610cc6a5a9d2` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e56fce6b3d6342efba9ef8107b21b787` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe5cbe538dea4a2787cde086bae369ee` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6f196efb11e44138139afa48a390134` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a479c96db336434f827c7c5bda3dc0d5` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `03069fac7dfc4018a0f5e58373574af2` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84f3956db91a480ab2f1b5b3c93059eb` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7133068ff10f4905955f68af0a2cb475` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `afc9e621dbbf4ea5b35264b10e174f1f` at `16.8s`.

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
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 0, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 327, "malformed": 0, "scene_transitions": 0, "trial_events": 327}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 220.512 | 0.008691276474418306 / 0.011594869079999626 | 298 / 0 | 273 / 25 | 0 | 0 | 273 / 0 | 274 | 0.238387619670783 / 0.2550322579918429 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 32 | 23.679 | 2.2371883013345784 / 2.5033799859229475 | 4 / 27 | 2 / 2 | 2 | 0 | 0 / 0 | 2 | 0.2386609009699896 / 0.240225474932231 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |
| Strategic LLM | 5 | 3.7 | 10.87831875 / 18.962061 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 274}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008691276474418306 / 0.011594869079999626 | 298 / 0 | 273 / 25 | 273 / 0 | 274 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 32 | 2.2371883013345784 / 2.5033799859229475 | 4 / 27 | 2 / 2 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |
| Strategic LLM | 5 | 10.87831875 / 18.962061 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/4 | 0.0% | no attributable action-effect or objective-progress evidence (2); recommendation rejected without an execution outcome (2) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 17 / 2 | 129 | 129 | 2.0 | 0 |
| 30.0–60.0 | 150 | 15 / 2 | 145 | 145 | 0.0 | 0 |
| 60.0–81.08407261094544 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `5c9a2de514814dfdbca7d0609eec1d45` |
| 1.2 | 0 | 0 | 0.0 | 0 | `6e290c06799341e9bb5371275dedccf3` |
| 2.2 | 1 | 1 | 0.0 | 1 | `6b652c714c254487821112f57002c1c6` |
| 3.2 | 1 | 1 | 0.0 | 0 | `f29e3f8d943744b3b937389717c4e549` |
| 4.2 | 1 | 1 | 0.0 | 0 | `e97a09fc7c014d6cbff1707c9444d82a` |
| 5.2 | 1 | 1 | 0.0 | 0 | `79283eb0ee0247cabbe87be407ba79d7` |
| 6.2 | 1 | 1 | 0.0 | 0 | `e1d1cc94aecd4bfd8fc405e4c90a79a6` |
| 7.2 | 1 | 1 | 0.0 | 0 | `26dcbd48a49246f28362d55be662e2ef` |
| 8.2 | 1 | 1 | 0.0 | 0 | `70cabeb5293a4b0d80938b60d4d277b8` |
| 9.2 | 1 | 1 | 0.0 | 0 | `e0025fc20bf744d6adeaf3d81e7c1957` |
| 10.2 | 1 | 1 | 0.0 | 0 | `f309287165694cae9a9411efefe98f97` |
| 11.2 | 1 | 1 | 0.0 | 0 | `65700225e19a43cc83eb9e49711ca3a3` |
| 12.2 | 1 | 1 | 0.0 | 0 | `269653e38bf145adb1a27f3e925f5bd7` |
| 13.2 | 1 | 1 | 0.0 | 0 | `e8e8e0e1acc4458190abb10308715558` |
| 14.2 | 0 | 1 | 0.0 | -1 | `10c6df2101f74cee85b720746b5bcd67` |
| 15.2 | 1 | 1 | 0.0 | 1 | `36202acc4d83467da1eafc6e27d8e68e` |
| 16.2 | 1 | 1 | 0.0 | 0 | `e22a4f0deecf419bbb1fa2ed39462d1b` |
| 17.2 | 1 | 1 | 0.0 | 0 | `cf471b88e478488cbc7de977db7b4fd0` |
| 18.2 | 1 | 1 | 0.0 | 0 | `34453f82536a4e429f1b4975240ade54` |
| 19.2 | 1 | 1 | 0.0 | 0 | `16f14ed1ccc54fbe9f2b108f24fede00` |
| 20.2 | 1 | 1 | 0.0 | 0 | `347171cd14c14f18a3eef9da3953cc33` |
| 21.2 | 2 | 2 | 0.0011098779134295228 | 1 | `bd403ce5652f45168e29dd76b4e371b7` |
| 22.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f96def7bab7c44d79565041b84147854` |
| 23.2 | 2 | 2 | 0.0011098779134295228 | 0 | `8ac2020109384e30b855133b457cf217` |
| 24.2 | 2 | 2 | 0.0011098779134295228 | 0 | `739f7d4843de4a52b512f309dd126e3f` |
| 25.2 | 2 | 2 | 0.0011098779134295228 | 0 | `822b4a911eb5441999c94da03bd1ff98` |
| 26.2 | 2 | 2 | 0.0011098779134295228 | 0 | `907a6b8e4f36424bb4a7b918305403cb` |
| 27.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3c387307a518451196ec314a3746690c` |
| 28.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1db2a167cb9e4a5da7cb16fcdd887cee` |
| 29.2 | 2 | 2 | 0.0011098779134295228 | 0 | `a79b7876744042148966bba0ffa1a8bd` |
| 30.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fe7b4def0b42452cbea8b67a3cf8e923` |
| 31.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ee8efa60ec9a416799231b1a0f8d28e3` |
| 32.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3b69f4d7bbfa4c68a4653fad5d2f4093` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c467c54ecc4a4ce78a03bb65386cd8cd` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `45963ee2d9fa46409690e4c748bb0384` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `79e6ef8dc17c4119a0736417cd15fab0` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fea5c5d1f5b34bd0b450597d566ec3eb` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `51fd304b5b874bc78181e85d9444f843` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `330fe7e08d8b4d8db71b5011d781a9d1` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `6ea0be473072409cb98804c90d0a78a3` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `21a7ccd21884464fbb731abd5f7dad4a` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9b2b2e92478b432e83a295de8abcc72e` |
| 42.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c819802c8df5444ba0e05ea6c74deb32` |
| 43.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f97fa319be954a9e89f372320a5d54a9` |
| 44.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ae50700818744d00a4fc0088b6edf374` |
| 45.2 | 2 | 2 | 0.0011098779134295228 | 0 | `db189b8c2c9a427785bf22db2e80980f` |
| 46.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c49670af50ff4d6ba1da954be8876b95` |
| 47.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3323012df1b74b08babe6924045f94ce` |
| 48.2 | 2 | 2 | 0.0011098779134295228 | 0 | `37550d67cf9f443292c5951e66eb92af` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 0 | `65d53eab44784ff79eec200479fd977c` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `383280631fe04bd1b2e3aefe6bce6a28` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7f11f48ae5eb4609908cbaf88b455bc8` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f574a463e3d44fde945d7095e82fe717` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `af3f6c4cd9ea43a6b80dd09c120b4d11` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `085a8a76e25e4650a6e504717d7eea83` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4fdf88c7712546029eecd6b879c7ec66` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9db09ca6d0ee4cce9d0d2892bd0a56cf` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d1e1dce0cd7249c5baa2d50deec79345` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `cf6d00b976284b4199843831347267f7` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ad9fe59076284491b1b1ad9de6075738` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `a12415530a1b449aaa9307c764b040b7` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | 8626dad319ac426ebada271bbea3fd2e, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | 30572cfd90c04f5796edbafcd8462f79, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | 482ac6135eb5472790777efd3a81f5f3, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | b8ed17a1c93b434f883753a741036579, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | 779d44302d5b4cc093be5831d180b221, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |
| repeated_stagnation | ineffective | 0.9 | c24d88f6186247458755f7106aa2a04e, ede597b522a84f88bce944d1f6e83dcc, d01e22d135f04a128cc284c8f4bd0b81, de8d54320ded4381b96c55c27d66637a / action:0d44223ff9a2d01f, action:88dec47c43791522 | 7ee1a72762ce44618fb4747770292d5e, ae9e92f123c84662b16fe13153ab72b4, 99eb4b0cc76e49ba92835a10251f23d6, fd47e6d14bff40ceb667886a552ef476, 020daaf2faee42d7ad854cd572a519fe, 0de54af8c73342ee8c8d16fbeb165940, 7068016a33594aabb775cac0a8d077d2, 46f767f44666474585c4bae455ce7ba2, a2ce98da3cec4ae7a9a09406d111dde3 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `853702ffc427430f8999f89680a80e92` / `gga-1:blarglike:520` | 2791bb18ac8c4f8caeba4cc409ee3d52, 252186cbc2cf48fea3bc83699b3efb01 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6b66803e5639402fa880924b5dcfe208` / `gga-1:blarglike:536` | e7a0687a4b97491ba209800258ed4897, 8b929d9b9ba8456a891cb667f075b1e7 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 273798c154694da38a1d4ba502ff72af |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=4
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=3 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | bc13953dbb0349158b1350f8400c14e6, e372b9c202c34de9908aa4fc018698b4, 24c8aa0e53694d50bcf9f83ded4050f4, b8b61ff585b84f299ccfb23a7ae87171, 7e50f36fece440a0b2f2768c58eeb361, 432506872f0c477fae8736d5a4b58a55 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 88 | 6 | 120 | available (212) | no_positive_active_gameplay_evidence=210, two_frame_activity_or_title_transition_confirmation_not_reached=210, no_confirmed_post_dispatch_gameplay_input_interval=207, feature_frame_not_fresh_valid_or_same_episode_scene=202, current_terminal_loading_or_overlay_evidence_blocks_active=81 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1257_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 8d05f8a2d53c4967adc8adba9100ec1b
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: f1aa1c0bdce540338aa78821bb539771, d5b3ba2a99254271ac026d95b2378bcf, dc6304b50e414ae1a51689627632f4b2, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: a4f2630f7c1a4f579907b22c9bc2245f
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 40.4s; refs: bc13953dbb0349158b1350f8400c14e6, 24c8aa0e53694d50bcf9f83ded4050f4, b8b61ff585b84f299ccfb23a7ae87171, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d76b1d82dee94a878315cec7f26cd09a
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 35d398b0080841728053134ad7896ff6
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 97bd62546f5e4738ad743e15808e7789
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: ffe0682f684e41e58f485db756834120
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 5 times through 1.4s; refs: a2450e53891847f58adc8125fab64f38, da2879bc9e734c4ca532480a8f17daaa, a551455aaf2d470991c27db7d31844c6, +2 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 1013179c2e684c8a9c7262f22ebf8436, 311e02acbcf94d13b23ee665896ab008, 5324b3cc619e4f54a4ad38fb5656c9d9, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02faf7199b5b46afaa719340f6ffd4ff
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:32, identity=0.33, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:32"; player_identity_confidence=0.33; entities=[]; refs: c76c518d69b547f788e8ca2ab960561f
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 27a85418fa0d46a8b255ddfaca717a94
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: e40a35de1db7416182ca84b060af200b
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: f3828c10de4f4838aa35ea8825ee0f56, d5dda7d0f04b4747b4473326ffd267c0
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: b221ea4af56045a5963e0b700abb476f
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: adb9d0a7891c4bbb95c98d8383c62e02
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:32, identity=0.17, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:32"; player_identity_confidence=0.17; entities=[]; refs: 51214cd6650d4f9b9481714cce688da5
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b02837d4d57344dfa0752af06831766b, 7caef088444f40709e3636cf43b14785
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 99eb4b0cc76e49ba92835a10251f23d6
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 18 times through 5.4s; refs: aaa62e8938bd4911b036c6eff2f2eda0, a3efe26ce67a4eb59a0a24b62e428aa4, a2396105825f401f9848cb1eb6154f1e, +15 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: b54eb4420bfe4ad5b6fa30dea093f2e4, 33fb04548d844c81aec88e9f956b1272
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:32, identity=0.17, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:32"; player_identity_confidence=0.17; entities=[]; refs: a8542bab4c1a4b438ac17fd344a9fda7
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 50cf6e5091ff46f3aabb035887a0104c
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:32, identity=0.17, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:32"; player_identity_confidence=0.17; entities=[]; refs: 4c92dbbc27e74411a28eca0d7e77a63d
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 06c93cfdb57b4ad2ba9ad49e95806354, dc89a689be824aaf8b3cb352d3b20443
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: c82ba390d9244e4786f503f97f7837a7
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: b07670f190344fabad33578d2bf358bf, e7b3c3ffc55a4ebc849a33b3b93f5288
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:32, identity=0.17, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:32"; player_identity_confidence=0.17; entities=[]; refs: cbbadbfc77f744019043074c7dd17025
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8e42df77b8954b878fcc596e99cf6c5f
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.35; entities=[]; refs: 50beb87bfddf49e387f71a06dccfc268
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 8c50e848d6e54c2bbd4e16d1e71bad1a, f2a3c7717f864fb9ac5442607e3ce5e7
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: f09bf86289444aa1a0ad07626c55d497
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 7.2s; refs: 088d0a1a29f9403992ce6f01e36896d0, 3fba0870761a4b8385b0fb518e05e5b6, d400d4d5f8724c14897e3319e282ff09, +20 trace refs
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4d5f0e9b90634529a6e9e587ac605f89
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 21 times through 7.2s; refs: 204c379c215f48f08bbb8f8b770dcfcf, 461270260a2748c9bf548ac496190a17, 2c4d8e7d59654542add73279b62808be, +18 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 7.2s; refs: 7b2d4d1fe3b14f759fee2f9601abf7bc, 8efef1045d95400cab72342c6ec398aa, bdbf4dbbe5b04648b649d7ea7953762d, +8 trace refs
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.6; entities=[]; refs: 34dd9773c34f47079eeb2fd5373aaa8f
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: 31e363a378964ac996aa8b3b72f47087
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4f6e17f2e0934dbcbbbdc665b8d24df4
- **5.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:112; state="active"; refs: 4777b1c926b5470eb5339f797e7a6584
- **7.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:144; repeated 2 times through 8.8s; refs: 71541c0e882a4304b6ddd9cec736c274, c2bc7ad4254f43a78d15760c37826efd
- **7.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 24 times through 12.0s; refs: 94afe80b9ab14299b7211dfdc01149ff, 9927fed255aa469692bf6564384ff5e3, fa289e090a6d4ce1be030cc486beb7e5, +21 trace refs
- **7.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:148; expected_effect="produce the documented effect of ArrowUp"; refs: bb5ab51136444354a318c8bf6aed5486
- **7.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:148; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 12.0s; refs: e64b5eeba08b471badd6ba192da9aa0f, baebddd9396644d08451154198ae1df8, 175c619c7637419983cdfccf467c412c, +21 trace refs
- **7.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 13a333078d694d83866f6731f107dd2f
- **7.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:156; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 11.8s; refs: ff90f05806964a9ea575a1434239254c, 95052825db4d4e54bf48f4748f68091a, 12e2d8e245784986a4772a5aa9cdafd5, +8 trace refs
- **9.67s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:148; repeated 204 times through 64.20269010600168s; refs: 193251cc5a8345d88af7763da0c8c9af, a9e94d4f2c804dffa8396bf77a578dc4, eb2264216b7f4fcc8466623ff07c527a, +201 trace refs
- **10.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:208; refs: 5853e43364b74c47a3726fac3c3f6484
- **12.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:240; refs: 2e7387eb819d4c9d96094c14768b27e2
- **12.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:244; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 12 times through 14.4s; refs: 6d779b1a261546988eaddbb4cd100cd8, 3c7090b6a6894587bc23611ffd1621e5, e77b395682b0484796c7396b76c88e54, +9 trace refs
- **12.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:244; expected_effect="produce the documented effect of ArrowRight"; refs: 36f86dea6ecd4f05af23bfb114a557bf
- **12.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:244; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 13.4s; refs: 5000562d68c84dfbac97e542f4992d35, 66661089020f458791a4b990dc3a2648, 809333d8883c4dd88160840658305b14, +4 trace refs
- **12.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a519365ac8c0477b9aaec7e1a28f841a
- **12.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:252; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 13.8s; refs: 9ee78a3700d64bfdbeeb68c30e5f7262, 8b7f2cbe0ca34ad78b9e8a1a29873c8f, eeeaaaff92c04d079229b2c678ba86c9, +1 trace refs
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: 4c742a45150b46f6bfa86496017fd357
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 88df05464be743c987477f6c4798d311
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 4370c484410b4b319342a83316d92896
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: ca3ce66713864b019fbb53973bde4e26
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 1e982d22cdd3437381ea30e032e7050b, 221c836f5c2940319afbeaef1bdf0e7b, 3d140fa41ae140b497dc3e998d31d439, +2 trace refs
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 1aeec11dafde41939f1395da43b4833b
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; repeated 2 times through 14.4s; refs: f0104193b3104f6dbf647f1511bdb833, d06c8c18e44245e2bbb03f0077565044
- **14.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:292; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 25 times through 19.4s; refs: e2a4899873624c5892aadab8c649993f, 3c291a6766b24fb5bd72278340f14de2, 6c7f834f02ad4ac58393cd140ec4687d, +22 trace refs
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowLeft"; refs: 8121604d926b4b1298aa96a6dcb994eb
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: bacd10210c5d4e25aad8c04147a68b95
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 4a7a645e8f3b4666ad36a5e62f99c35b
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 19.4s; refs: c85d01625c7f460f91157370a1239103, 5c28a575e39b431a82f209e6d918d699, b096f977137a4f2cae4c71325da05557, +21 trace refs
- **15.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4f2abc80a2414a31b4b1e337a208a691
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 0f6be5304c134cb7bfc46cfbf443bf8e
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 573aafdf5f8840fea1faa88de75d17ef
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; repeated 11 times through 19.2s; refs: 020daaf2faee42d7ad854cd572a519fe, 7068016a33594aabb775cac0a8d077d2, a2ce98da3cec4ae7a9a09406d111dde3, +8 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: d9ff32ab14fb417f922d59d841a02976
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: 2022854cbecc455d98d132791e44846e
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 09273eb945534fa99b56b092048ef3e1
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 02a6f9a9762c488b98c4f913d0525b61
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 98a6744ebd1d4b4dbc15fe07af4efe66
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 6a183ec084304b1c91d246c0f27ab9b1
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 7f5b66d97a174e3cb376cccc5c51f025
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ece461ca023142cabdb41c49076e133b
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 9 times through 17.6s; refs: bddd5341e1f04f9d90c0a175c8ac0b9d, 500bb2e78c374bfa989e530d39b1dc10, fd9e6a48565c485c9d176ac2e407d91b, +6 trace refs
- **17.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:356; state="active"; refs: 984ea2e1f875457a832a509d298600fe
- **19.34s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collect nutrients from flowers and batteries, then descend stairs before battery depletion.', 'source': 'documented', 'eviden; obs=gga-1:blarglike:8; reason="The screenshot is the title screen, so begin play before planning a route or identifying measurable HUD indicators."; refs: d60aa125c3d345dbbb5a30e2be48b92b
- **19.34s | G1** Objective validated: Traverse the turn-based dungeon, collect nutrients from flowers and batteries, then descend stairs before battery depletion.; obs=gga-1:blarglike:8; refs: 65c51c4a1acf48a093833150c07f3a6b
- **19.35s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:292; repeated 44 times through 35.60958310996648s; refs: 7b7c97127f604eca84fedfc4ae3e487c, 4df945c3c9134426a4f892d859388778, 8775766a13114ec89ce1d297ac92a8ed, +41 trace refs
- **19.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:388; repeated 2 times through 21.0s; refs: b67aafc4224a4f519c109225f4067531, e2ae4f1f1bb148b9beaeaea0462d7d19
- **19.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:392; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 17 times through 22.8s; refs: bbe69e981a714bdca58a2fb3809504a8, 4d394afa818947e98748b0f99e1ab888, b949a0e4fd4a499ebb25a4114c997260, +14 trace refs
- **19.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:392; expected_effect="produce the documented effect of ArrowLeft"; refs: ff8e628f1a2f4d559fb22ea0ce664823
- **19.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:392; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 32 times through 25.8s; refs: e1b1272c88ea423880ce81264d795117, 37da11021bff483e8b2731a14b267bb2, 506adaf7eedd4fcaa9fb787b4e09fc6b, +29 trace refs
- **19.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 503c8ab178f1425a8d75eba3403b6bf4
- **20.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:400; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 22.8s; refs: c4bc035ef7434926a4598bf74b71a388, fc307aa299d04cfd91046d64562340a0, 548b63e1bcda43b6bb4d7c85b9795c50, +5 trace refs
- **20.69s | G6** Learning update: action_sequence; obs=gga-1:blarglike:316; outcome="repeated_stagnation"; repeated 6 times through 71.43942082999274s; refs: 8626dad319ac426ebada271bbea3fd2e, 30572cfd90c04f5796edbafcd8462f79, 482ac6135eb5472790777efd3a81f5f3, +3 trace refs
- **21.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4431, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="cpu-provisional:gga-1:blarglike:4431"; player_identity_confidence=0.39; entities=[]; refs: bf99fc09ec1c4645b3ecc641479a3aec
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5796, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:5796"; player_identity_confidence=0.43; entities=[]; refs: 3559163325c943f3b82595721bd1a182
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5796, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:5796"; player_identity_confidence=0.47; entities=[]; refs: 1e083ada096149859e3c0b05610d5711
- **23.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 5 times through 23.8s; refs: f0c7246db8b640699da2e593d7ef75ce, 10d0cc82dedd4658bc3529151ec1fce5, b0dc043e01854ae78c0506e20c9a0dac, +2 trace refs
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowDown"; refs: 56640b94c9194ea98d355b8f622c3274
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4431, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:4431"; player_identity_confidence=0.39; entities=[]; refs: 52f6e05742ee492e8e9c98e1973c71d3
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5796, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:5796"; player_identity_confidence=0.47; entities=[]; refs: d319ff3167e44943aa4264cecbd71ac9
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 24.2s; refs: 8ee30966ea524e5e8f78c8af29d71345, d35a74fdad85434abc5f11f04f31b0ee, 458d42f1c6a04e859356f5f01b2cace9
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5796, identity=0.38, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:5796"; player_identity_confidence=0.38; entities=[]; refs: d0b33f0c865e46cc9f36cd542b5c2c02
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4431, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:4431"; player_identity_confidence=0.39; entities=[]; refs: d6b20029ef5647c4bc662652b0745aa3
- **23.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:460; refs: 26c9d09d73e243fa8949002dab31eeee
- **24.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:480; behavior="move"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; target_id="0"; visual=unclear; refs: a23cdc4ac0074d7eaeb8314a4aae0a2c
- **24.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:484; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 24.8s; refs: fd8d1b8a92de443391e9f0b5f36e56c7, 44b4ceb22a584b759d64fd2a8ffaf53b, 54636e8f72d149e3800bf809553c0216, +1 trace refs
- **24.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:484; repeated 2 times through 25.8s; refs: 40a206790b5f4a3f88af729b9490fc1d, 0641155480b44bf9bd4a9a406a703559
- **24.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:488; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 26.0s; refs: b4e0b64b475d4243ad62bc5b1aea4571, 484edc1e4dde47978dcc94126f8603f7, 7dfdce9e1e92430eb8124aeaa52e272c, +6 trace refs
- **24.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:476; refs: 6fff629a519e4b088b86ffe921bf8af7
- **25.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:500; behavior="move"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; target_id="0"; visual=unclear; refs: 4aef2bcb7852428eafa594fc3d211656
- **25.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 25.8s; refs: 5864504bd8dc482199e503dd82eaa3f5, ecf1c67ee1ac463caa020f6c9365eca8, c4106429799e43e2b03dc25d9c2a9aa9, +1 trace refs
- **25.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:496; refs: 5cc2374117344ad986f64ecfa2c8dd20
- **26.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:520; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 308a7191b6b64f1ab1d4e78e2a7a3258
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 27.2s; refs: c26b4e7f0f7544a2ae0becbcd7c79d70, 320616c53b0b4fff8f205575db4c05ca, 52587ad1d11b448798e0164c927f6d09, +4 trace refs
- **26.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; repeated 3 times through 30.0s; refs: ea656b82754f4758993c476762a337b7, d9cb8e30145e486b99fe5b2617ae1f84, 4d6c873a73314004857f8b3c43f0a6ba
- **26.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 26.6s; refs: e0afa7ac1fd64c7e8a756a47d690036d, 81db8438c46b49989a75b71b4bb4dfeb, 9e0697976b68416b830eceec8c63e644
- **26.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:524; expected_effect="produce the documented effect of ArrowRight"; repeated 27 times through 31.4s; refs: c2c50e9beda5491392c45e7e4efeeb22, 116d9f43de954bef9b0299a1531fb983, 1f38632a4257444ca6fbab0282732667, +24 trace refs
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4007a375a8354c64812ab180bf1631d4
- **26.60s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:516; refs: 776372db774f478cb9e990f4fced58a0
- **26.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:536; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: a7c06ce17e0b49a3816b8fb0154b56f7
- **27.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:540; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 22 times through 31.2s; refs: efa8525556f946adbb25f44b9d94cb5c, f6828bee8022409a96be7aec7d8710c4, 649453f425a443e4b9c4bcf1173a5e89, +19 trace refs
- **27.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:548; state="success"; refs: b6dc4a76efe648319db4da0c44373e86
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 3787aae0ee614cfa84a83996fb56c02d
- **27.60s | G2** Lifecycle success; obs=gga-1:blarglike:552; state="success"; refs: dedb65420acc4986b045eb11ddb05a17
- **27.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:552; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 28.0s; refs: 640d3d489546461db76d2e5f850cfa79, 67a14b63139543d89326f58e330a7957, 9f34e7a231c741878069835609c9bcf5
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: ef4b736378574053a6524f1c29bb9a4f
- **28.00s | G2** Lifecycle success; obs=gga-1:blarglike:560; state="success"; refs: c9889b5dd1f743c9b44fec8947847e88
- **28.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 8322a959b5e24538ad675ddb734cb228
- **28.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:564; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 28.8s; refs: e7c83d4c11a24ea0bfd41548aad9b33e, 9b3bf08415d141bdaabf0de8bc53f4e3, 9842acecb28049c08a2be724a536ad8f, +1 trace refs
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; repeated 3 times through 28.8s; refs: 36bb5fdde2a24017ba1d413e46ff7244, 6afe482ee89c42d7be30bebe0bda98d0, 02e0281c5bf448efad62bdbaefb02bfd
- **29.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:580; state="success"; refs: cc4ae5cf8a0c49a2afff55761b285d62
- **29.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:580; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: a7ed321f239e4fcd9749334217a796dc
- **29.20s | G2** Lifecycle success; obs=gga-1:blarglike:584; state="success"; refs: 9891ef15236848d0b0d1903933058aa0
- **29.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:584; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 29.6s; refs: 4d02869c8bf0404fb7fb4a03e79a0400, 26f2591668df4ba3a906c224349794b2, 318e0d6a0835436888bd342656fe26d7
- **29.40s | G2** Lifecycle success; obs=gga-1:blarglike:588; state="success"; refs: ea5ff6713158443fa3da7ec9c9bf3ab0
- **29.60s | G2** Lifecycle success; obs=gga-1:blarglike:592; state="success"; refs: b9631779e73a4934b06cc9c16ecbee50
- **29.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 02e56aaeec4941fa85def7421e71b582
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 30.4s; refs: 96a9b89555094c4e84f67ce184e9ac3d, 20a5755a17a041ff8df40e61b4d8723b, 24b6265ba382474e8cf3a4f0e179c14e, +1 trace refs
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; repeated 3 times through 30.4s; refs: 9bad6a60e2b44ec384e81317f22d43f2, 0c888abd8d0f4ea7bf604eaa3433ed14, 902df0ee8c744f2d9a01a3eed855f027
- **30.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:612; state="success"; refs: 18e60bd1c3584d438b7b620944798c91
- **30.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:612; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 733cde911d48439f9f508f213a5755f8
- **30.80s | G2** Lifecycle success; obs=gga-1:blarglike:616; state="success"; refs: d195abe5e34e48f89bd1b1e94f8007a0
- **30.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:616; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 3 times through 31.2s; refs: aa49a74160bb4299a2c06a55cb852b34, 93d02b4385ca4e55823d33e32ef50cc3, 3fb56c18a9f84ca0ab17d14bd38b15f8
- **31.00s | G2** Lifecycle success; obs=gga-1:blarglike:620; state="success"; refs: f511a76940004caab627bffabf4eed7b
- **31.20s | G2** Lifecycle success; obs=gga-1:blarglike:624; state="success"; refs: a06d10dd47274db4968e4c35e3d7abdf
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 143 times through 59.8s; refs: fd67d0eb54c442ffaaf1a9c6d37c8f16, 43341d488b0844459469002039874d9e, 7dad6a163cbe48b18f2050144fdd269b, +140 trace refs
- **31.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:628; state="uncertain"; refs: 0f4b8e4c9c9841bb8aab190590b8750c
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 32.0s; refs: c715d3e76a694ebd9b93550ea4c420a1, e663294b076e4bcdb5d91f2cbd2876b6, 9dd83623552749249453600a8166e47e, +1 trace refs
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 391937aebe864b8d9a1e0e74cfa1e3e1
- **31.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:632; state="uncertain"; repeated 3 times through 32.0s; refs: 0dd50e23384f4750b96efad6e4e49ae2, 2b69282023ba421887f11f2634c94367, ca1d5e8fbfbc4ebc93190950550e2544
- **31.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="produce the documented effect of ArrowUp"; repeated 70 times through 59.6s; refs: 835bf262a79d47a58519c54a3ef4c014, a094ebd812484f9498992132b9f62e8b, 87fca35b1b49493eaf509099a1203ab2, +67 trace refs
- **31.83s | G3** Tactical recommendation selected; obs=gga-1:blarglike:480; behavior="move"; target_id="0"; expected_effect="Start game with permitted arrow-key press"; visual=unclear; repeated 2 times through 33.18018640298396s; refs: e8a16484b08e49318310b1125b2ee506, 5dbe677a9ebe47349af5329816a33e97
- **32.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:644; state="success"; refs: 7e0c465c0e8e4a7791cf18af5c54f35b
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: 265ceebcf4954f33a02f8e5bfc160ac8
- **32.40s | G2** Lifecycle success; obs=gga-1:blarglike:648; state="success"; refs: 74ce59168fe8431cbd9b2aeff21a24c2
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 138 times through 59.8s; refs: 20e5210015504c31a14e73a966c6f808, 1748facc171f46db92001c5d0c77e0af, 153f7a04c5b1442fb713cf1b844ac4fa, +135 trace refs
- **32.60s | G2** Lifecycle success; obs=gga-1:blarglike:652; state="success"; refs: 69ed568dc4864d51a487886fcf57620d
- **32.80s | G2** Lifecycle success; obs=gga-1:blarglike:656; state="success"; refs: 6fcec7cebc8d4234a7e31221c9cc41b0
- **33.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:660; state="uncertain"; refs: 489c1c18a7394d568322f54ba21e512c
- **33.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:664; state="uncertain"; repeated 3 times through 33.6s; refs: 34d3cce0a38b45efb8955ece1c6c18e4, d420e2ab8066459c9b4acb072ac4628a, f097eedf27ff442390b5688c2c8119d3
- **33.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:676; state="success"; refs: f6277950885742aa9ffe6ff87c0b3e45
- **34.00s | G2** Lifecycle success; obs=gga-1:blarglike:680; state="success"; refs: 5e3b0e5abaf540a7be7832449f219f20
- **34.20s | G2** Lifecycle success; obs=gga-1:blarglike:684; state="success"; refs: 6e2c273b9d194149bf43a025b09f2565
- **34.40s | G2** Lifecycle success; obs=gga-1:blarglike:688; state="success"; refs: 4604f12ff4cf42fda37d817759ad66dd
- **34.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:692; state="uncertain"; refs: 4b2610d2380245218bc363e7b9d6ca7c
- **34.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:696; state="uncertain"; repeated 3 times through 35.2s; refs: 252275d4078e4fec9cbbb5ef23d9c23a, 597bed4bffab40d5bc6aa9dcf11df3d1, 9e69ce08ead7461db322b4f711b64943
- **35.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:708; state="success"; refs: fa9723ab8433423a9415fad2638e22bd
- **35.60s | G2** Lifecycle success; obs=gga-1:blarglike:712; state="success"; refs: 21bbc714c8b54fd7a8b8c2967a212ad9
- **35.80s | G2** Lifecycle success; obs=gga-1:blarglike:716; state="success"; refs: 641a9c42fdc64708bdfccbb853332cc4
- **36.00s | G2** Lifecycle success; obs=gga-1:blarglike:720; state="success"; refs: b0657a073c334390804f0bb3807cacd0
- **36.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:724; state="uncertain"; refs: 7f3cb042a7b149fb95b5c105b84e2b78
- **36.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:728; state="uncertain"; repeated 3 times through 36.8s; refs: 0a78feecfbac4067998cf0bf35aa73d0, b41ebbe40b6f4f56a09cfb13010d4d1e, 0118199e2e6a4b88911e8284c0dc8c16
- **37.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:740; state="success"; refs: 749dfa9cc1534ef99bc6acd2e7757d84
- **37.20s | G2** Lifecycle success; obs=gga-1:blarglike:744; state="success"; refs: cf00f153ead24532944dcda2e5bb5690
- **37.40s | G2** Lifecycle success; obs=gga-1:blarglike:748; state="success"; refs: 93bb558c7ce14ab2918d14c3aecefdd7
- **37.60s | G2** Lifecycle success; obs=gga-1:blarglike:752; state="success"; refs: 86e57e1adc8f45afbbd6f37ea48a4dbf
- **37.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:756; state="uncertain"; refs: 716e7bcb596543588f45be2d97b7c108
- **38.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:760; state="uncertain"; repeated 3 times through 38.4s; refs: ec1093bf0e124754b10d95f4d25061c3, 10eb639635c04b1bb300b1225ae37c84, e3453effde274d88b013d6853ee1f589
- **38.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:772; state="success"; refs: cd3f3e2584de4d5c9574a638aaf5a887
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 960dab726a6045cfbd4e3fe77b4918f3
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: bda77b0bc720475cb496a1503cce989a
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: ef28e02bef044aaeb67bd06fedd0ffa7
- **39.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: cb2f2bd465744901add3dffa74349b4b
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; repeated 3 times through 40.0s; refs: b74689b7fba4440f97f1e60ee013a264, 0bccee0cddd147bf9059d8e2d5a4c95d, 9f4a109054484c7ab1a133d96be4b240
- **40.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:804; state="success"; refs: 6af6df0a03e54e46a8c1abc398abdb71
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 5d3ed2c1d3f6425880756715a3e7b32c
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; refs: 9f05bfa0a7d841c1a525f4af2bd22f6b
- **40.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: 9e3bb7f1c09643578f1faaa38bd881ac
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; repeated 4 times through 41.6s; refs: 3b4ed3f8b04b4c5faabf562c2222728f, 437afb611d4a45d6a3c13541de11a202, fbd5d92ff5454742a5cec952e3c221f9, +1 trace refs
- **41.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:836; state="success"; refs: 4b415769d4f8497aa911f4a427251913
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 40d85b87935846478c03d94002255f9b
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: cd0f459165174898b33f6fe854d45b5b
- **42.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:848; state="uncertain"; refs: b672ace148ad46c6869b3988f3d5bb80
- **42.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:852; state="uncertain"; repeated 4 times through 43.2s; refs: 2fe6066af81a4b84b3551cb386d9c987, 50e8ba6ddb63403fbc534022e6ecc40e, 769588753d424f6cb79a005f9f758efb, +1 trace refs
- **43.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:868; state="success"; refs: 7af2b95752324201bbb42eaa5596150d
- **43.60s | G2** Lifecycle success; obs=gga-1:blarglike:872; state="success"; refs: 35dcf5c6db004a7390cc7f671966533c
- **43.80s | G2** Lifecycle success; obs=gga-1:blarglike:876; state="success"; refs: c658324d4b2749f4bfcae90e3203908d
- **44.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: e0614cb4d0cb484eb95555c1ce47dfb6
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; repeated 4 times through 44.8s; refs: 689fd5fd0c3143da8335a7e2fbb68747, e93e0fd3992b48968bed36202d82f4e6, d95faafd37bd4102bbc043bddf861a47, +1 trace refs
- **45.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:900; state="success"; refs: 8da087f582a949e4834daaef7d101735
- **45.20s | G2** Lifecycle success; obs=gga-1:blarglike:904; state="success"; refs: de6670272e1148e7be026607e2fe9835
- **45.40s | G2** Lifecycle success; obs=gga-1:blarglike:908; state="success"; refs: 33f02bb12fd242ea8653e65c119c2527
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 70e0502aaeda42dda38ab7dbef952aeb
- **45.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:916; state="uncertain"; refs: f8de27a11756489b8ee6a091ed50544a
- **46.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:920; state="uncertain"; repeated 3 times through 46.4s; refs: 2f64b2150c024d72b0f3adb2ba2dffad, be15f68ad86444aca1722fdc56a4bb3e, f2ccb48986874fba9a0ceb453d3c9024
- **46.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:932; state="success"; refs: e4a396c1de324db5a853f22b88871264
- **46.80s | G2** Lifecycle success; obs=gga-1:blarglike:936; state="success"; refs: b3798df7628040629604e56a4035659b
- **47.00s | G2** Lifecycle success; obs=gga-1:blarglike:940; state="success"; refs: fe66fdd548b049d895fed4feca798e72
- **47.20s | G2** Lifecycle success; obs=gga-1:blarglike:944; state="success"; refs: babe6a89efc84bcc86573bfab75966bb
- **47.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:948; state="uncertain"; refs: 7a105ea5d3c84c99bebdbab8a5aaadc5
- **47.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:952; state="uncertain"; repeated 3 times through 48.0s; refs: 8bf48cc9727549218aec57ef688f0187, 7ff56240bf584a9e846e1065673b8f47, 6a2fded382a34a4bbd04d2d968201c7b
- **48.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:964; state="success"; refs: d815b27cb73e48eaa09449b87a05a15f
- **48.40s | G2** Lifecycle success; obs=gga-1:blarglike:968; state="success"; refs: 6c8cee0dcd394a66855ae2c8306b96a3
- **48.60s | G2** Lifecycle success; obs=gga-1:blarglike:972; state="success"; refs: b6d36363d70943b78b9d2d94248dbe43
- **48.80s | G2** Lifecycle success; obs=gga-1:blarglike:976; state="success"; refs: 63bbab2abb9a4c9ab3417b4a17f34146
- **49.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:980; state="uncertain"; refs: 96ce5fa8182544acb0bef3a79234df2d
- **49.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:984; state="uncertain"; repeated 3 times through 49.6s; refs: 18896652d14746a3a221fd932dfb2ffc, 6d8538c69c734c6ba0b94a52a57e1b88, e5561793b07b472b8a9d53770d6e34c5
- **49.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:996; state="success"; refs: 9453ddf15431417b98a6e9cdc3d5d7d1
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: 159d6d8056d14bce913db95a4c367b5f
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 73fd10b9509f43a9a6cd05ab18762599
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: fd57830f5ae2401b87bacd5ce749780f
- **50.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1012; state="uncertain"; refs: 1c6cc57f65f44403bafc7c84fddd449d
- **50.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1016; state="uncertain"; repeated 3 times through 51.2s; refs: ca4ebced3dee48e3bfafe08f51a0af77, 2422832a1bd944b18262d45baded4648, a503f8f20cb145398267b5973838d572
- **51.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1028; state="success"; refs: d4cc46d0ee00461d827e3107772643ae
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: 97ee959ca9cf410f8291059036be3cb7
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: fcd9bebbd9374472a104d666a43805a6
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 0f6c5dcc972f4b708e9fe8db126d845b
- **52.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1044; state="uncertain"; refs: d0e8152cdab148b4a64fe7926b614cc5
- **52.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1048; state="uncertain"; repeated 3 times through 52.8s; refs: c22e7acfbdc34b86b7d8273e4bd20c11, 539ffaa6c6e64229a4bb7ca501404b1c, dacfbcd6b6cc4b6986eeacbc7552e9d7
- **53.00s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1060; state="success"; refs: 7ded5a7a73914c7d9e278f1aaf618641
- **53.20s | G2** Lifecycle success; obs=gga-1:blarglike:1064; state="success"; refs: 01c511d481a2493a832d75c1d5bc1d31
- **53.40s | G2** Lifecycle success; obs=gga-1:blarglike:1068; state="success"; refs: 5ed298a2f83343f4a7e5cbed0d4bca0b
- **53.60s | G2** Lifecycle success; obs=gga-1:blarglike:1072; state="success"; refs: 9fa26bc9752246d78fa6b9dbc69634a0
- **53.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1076; state="uncertain"; refs: ca6db62e4f334044b294f48e017d384b
- **54.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1080; state="uncertain"; repeated 3 times through 54.4s; refs: 964b6952aab44847a02485a1d28d848c, f706b2666c6847029d38a5bae567152e, 77af8151d42d45c7b8d2bd54c18b3e31
- **54.60s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1092; state="success"; refs: 6f9461b8e3b04516af98e147906c6cfb
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 5874b41ef6a04946b42fb771d29edcdc
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 2787470c5f99415cb80422f1bd039161
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: 44f3629b924f4627a294a445a39d67c4
- **55.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1108; state="uncertain"; refs: 6c2ed5f52daf48cc97de8cadb947a5cc
- **55.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1112; state="uncertain"; repeated 3 times through 56.0s; refs: 83d1a7b45bc446cbbc7d75fc935a80df, 392c9a8253044c24a0f4650b883ee86f, d957c67ddf01464392046b121f1f5268
- **56.20s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1124; state="success"; refs: 78525447d25c48009685007b750620d6
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: ebb7b3afe9bb4d5c8b51f1bcff60752c
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 9dfe8fa3ecdb430b887c19c87ed42ff5
- **56.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1136; state="uncertain"; refs: d55dd9174ee64034a04fd87c95d3557c
- **57.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1140; state="uncertain"; repeated 4 times through 57.6s; refs: f22ebd64f46a4344b82f53f90d17fe77, 519bce906df3486bb1dbcd82955bc4cd, c2500a08f91348739b9e70e16293b9ab, +1 trace refs
- **57.80s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1156; state="success"; refs: 87af94f98b4746c78ed048ff5eef8069
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: 2b447f046a9d41288aa9219dd935d0dc
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: c94854f4ec5843a890aa7c9deeee595a
- **58.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1168; state="uncertain"; refs: e3e1f7f66f0441be82ab46dbfafcce60
- **58.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1172; state="uncertain"; repeated 4 times through 59.2s; refs: bd9eafd8ee574e669818593a037e4434, d54b3ee57c634909974d9326f392b325, cdf145d38b954e27995c2117b1fdd94e, +1 trace refs
- **59.40s | G2** Lifecycle uncertain->success; obs=gga-1:blarglike:1188; state="success"; refs: 051d92717a8a4f09897e832a98a08f24
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: e5089fcbb87e4d69b131dac9f3221bbf
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 30d2dc4173d4493fbe9b0f24a6723047
- **81.08s | G4** Inputs released during interruption; refs: 9c310117ced14ef9a8a0c4813156ac38

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | tactical_llm | 2 | 0 | 0 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | tactical_llm | unclear | inconclusive | 0.99 | unresolved | `2bbf42183e864bb3bfc7cf93a1a3fde1` / `gga-1:blarglike:520` | Both retained images show Battery 0/50, Nutrients 1, Floor 2, Score 2, and MISSION SUCCESS. The scene is visually unchanged aside from small sprite animation; without the tactical recommendation content and a linked executed tactical action, these images cannot establish whether its advice fit the state. | 2bbf42183e864bb3bfc7cf93a1a3fde1, 69a3128f16da4881b2c48ae6ebc0af27, c061adbff7894b74a51e08a94f346e1c, 6c772602dc37402384aab0515e69824d, data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000520.jpg, data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000524.jpg, episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000520.jpg, episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000524.jpg |
| blarglike | tactical_llm | unclear | inconclusive | 0.99 | unresolved | `fd54ca4522f3473d85a4ca27ae5fd385` / `gga-1:blarglike:536` | Both retained images show Battery 0/50, Nutrients 1, Floor 2, Score 2, and MISSION SUCCESS. No meaningful visible state change is apparent; the tactical recommendation itself is absent from the supplied evidence. | fd54ca4522f3473d85a4ca27ae5fd385, 8e5a4ec7579c41cf8e69264df2888945, 9ddd2e0cdd114ef9be083dd6bfeaa544, 3b5e61d570214a91bbfb8bc9adc07543, data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000536.jpg, data/experiments/V10.2.22/20261208_1257/episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000540.jpg, episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000536.jpg, episodes/20261208_1257_r01_01_blarglike_blarglike/screenshots/frame-000000540.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `171.175s`; investigation duration this resume: `379.712s`; cumulative investigation duration: `379.713s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1223.429s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 91.881 | 200.0 |  |
| V887-04 | incomplete | incomplete | 78.542 | 200.0 |  |
| V10-02 | incomplete | incomplete | 104.645 | 200.0 |  |
| V10-03 | incomplete | incomplete | 104.645 | 200.0 |  |
| V887-03 | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


