# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.40", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 95.216981950216, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `778e0ec8fa2f40dba1b03f7f9ea9219b` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `314292fa8ca9450391d3754b478ac8ec` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d4384c6094ae4f588d0fc678fdc87d0f` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1cab583406404313803e8d644a47bedf` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6ada3df90ff542deacb7e848a5605f37` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `df4aedcb75564cd0b17700d7fbdb00e8` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0102bd4451a4c3aab33b01a8d74f308` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa456e334b124e48a027e547c2f6b511` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d30a08c697b54d619ab0e662bce2e2ea` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cac9e07e8508469981884037aef2c0f0` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f77d7eada36443ee901fc7a701730385` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2e961979ab89469fa7facb55bf6d4edb` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 51, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 137, "motion_identity_observations": 130, "physical_input_events": 272, "semantic_identity_observations": 136, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7e582fbbe0e645499ebb4b88c7f34c50` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0bd8ffccaca84ba783ec6c29f02449dc` at `27.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4e969fc786354ea798e8b1681c1dab45` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f16c4d7b80db4b0584fb65e02a70973c` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b4dddeb39a544eba8dc774278f6a673d` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `38e72bfad0174935a78e462a5b05baaa` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f45e27435b324cb8ab58484109843ec5` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2db3f029dbec4db6bc500101f3a93402` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75298ee9356841e6a0e4c9be646df34f` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b09c5772ed43405bbc873a3a6b76138d` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d45161e28eb549a4850e34503eb390d9` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e2f7042f50da46edb671493f41ed5da9` at `29.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0550_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.39"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5706, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [9.220154755981639, 23.71131001599133, 5.9825254359748214]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1564, "prompt_tokens": 75365, "total_tokens": 76929}}, "bytes_written": 20887627, "dropped": 0, "dropped_essential": 0, "events": 5644, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001369781093671918, "instrumentation_overhead_s": 1.275022683199495, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 9, "saturation": 0, "serialization_s": 0.21467158780433238, "total_instrumentation_overhead_s": 1.275022683199495, "trace_bytes": 20887627, "trace_writer": {"bytes_written": 20887627, "dropped": 0, "dropped_essential": 0, "events": 5644, "flush_complete": true, "flush_duration_s": 0.0001369781093671918, "instrumentation_overhead_s": 1.275022683199495, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 9, "saturation": 0, "serialization_s": 0.21467158780433238, "total_instrumentation_overhead_s": 1.275022683199495, "trace_bytes": 20887627, "write_errors": 0, "writer_busy_s": 1.2202037766110152, "writer_terminated": true, "written": 5644}, "write_errors": 0, "writer_busy_s": 1.2202037766110152, "writer_terminated": true, "written": 5644}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075133, "p95_s": 0.0854, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.014751216423253985, "p95_s": 0.01786904304753989, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110121, "p95_s": 0.1227, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 3, "failed_requests": 1, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9ad275340d4b4c2f98557dd0d6e652b9` at `80.05090872896835s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3114900019718334 s; successful requests 296/296; stage samples 1181.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.28587389553924103, "p95": 0.3114900019718334}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.28587389553924103, "p95": 0.3114900019718334}, "inference_s": {"count": 296, "mean": 0.07735152936279396, "p95": 0.11560379003640264}, "preprocessing_s": {"count": 296, "mean": 0.02221421948736345, "p95": 0.056735606980510056}, "queue_s": {"count": 296, "mean": 0.026584785504383035, "p95": 0.06486416899133474}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 1, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: PASS
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Recorded lifecycle reconciles; requests at the completed episode boundary are reported as expected pending cancellations.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 0, "samples": []}, "proposals": 0, "requests": 4, "responses": 4, "unmatched": 0}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 272, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 272, "effective_actions": 273, "physical_inputs": 272, "selected_action_decisions": 273, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 9.220155, "p95_s": 23.71131}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 9.762773811002262}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.29966329966329974, "lifecycle_s": 59.39999999999999, "observed_s": 17.8}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 15, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 9.762773811002262}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0550_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 9.489808590034954, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013253216980956495, "provisional_before_first_decision": true, "request_id": "cfe1f4e932734f199b3d280ce06482c7", "stage_timings_s": {"commit_s": 0.2547744249459356, "eligible_wait_s": 0.0008439640514552593, "inference_s": 9.220155, "request_preparation_s": 0.0002465329598635435, "route_to_request_created_s": 0.0006555899744853377, "scheduling_s": 0.011590856011025608, "validation_s": 0.0003662679810076952}, "validated_objective_delay_s": 9.48797182191629}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 77, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0550_r01_01_blarglike_blarglike", "guidance_event_id": "f34cff536e6845b99743e0c37b3471c4", "guidance_request_id": "cfe1f4e932734f199b3d280ce06482c7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0550_r01_01_blarglike_blarglike", "guidance_event_id": "745a786d5e274d7fbf027ca3650bc8df", "guidance_request_id": "cfe1f4e932734f199b3d280ce06482c7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0550_r01_01_blarglike_blarglike", "guidance_event_id": "81c9d9cc81534be08f40212871ea7fe0", "guidance_request_id": "cfe1f4e932734f199b3d280ce06482c7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0550_r01_01_blarglike_blarglike", "guidance_event_id": "8975ecf9dd8340f489c8bd10ad4ca940", "guidance_request_id": "cfe1f4e932734f199b3d280ce06482c7", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0550_r01_01_blarglike_blarglike", "guidance_event_id": "f88af417977644ca86124ac321dbee4f", "guidance_request_id": "cfe1f4e932734f199b3d280ce06482c7", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f34cff536e6845b99743e0c37b3471c4` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `745a786d5e274d7fbf027ca3650bc8df` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `81c9d9cc81534be08f40212871ea7fe0` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8975ecf9dd8340f489c8bd10ad4ca940` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f88af417977644ca86124ac321dbee4f` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4afa5327670f4d4593e19f9ea41d81c1` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b99e6ef9639c408cb63802491acf25ba` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `03cce9a6bef7438289f11269d811837a` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37b5daa287764440bf45b685aac1c675` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9588d1c2ab6547f1a8c15fe9b8973201` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b3cb12b94784b0ba002a2f708517da3` at `9.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b4f5b4ff886941f78ec50734dd010091` at `9.8s`.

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
Value: `{"context_reuses": 0, "events": 331, "malformed": 0, "scene_transitions": 0, "trial_events": 331}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 223.357 | 0.00921393611433997 / 0.011901449994184077 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.2338785039011033 / 0.25492498802486807 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 221.858 | 0.10061191822043494 / 0.16502594202756882 | 296 / 0 | 1 / 292 | 23 | 0 | 1 / 1 | 2 | 0.22995620704023167 / 0.23195695702452213 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Strategic LLM | 4 | 2.998 | 12.97133 / 23.71131 | 3 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.00921393611433997 / 0.011901449994184077 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.10061191822043494 / 0.16502594202756882 | 296 / 0 | 1 / 292 | 1 / 1 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Strategic LLM | 4 | 12.97133 / 23.71131 | 3 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (270); recommendation rejected without an execution outcome (23) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 140 | 140 | 0.0 | 0 |
| 60.0–80.05113485502079 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `1c333b6311c240d7bbf816818a89a840` |
| 1.2 | 0 | 0 | 0.0 | 0 | `1610ad845a6949f99e2054354a905bbb` |
| 2.2 | 1 | 1 | 0.0 | 1 | `c843158e208349e49c6b2290dc864d4b` |
| 3.2 | 1 | 1 | 0.0 | 0 | `e357934498a840d9b91b2df8a2d82ad1` |
| 4.2 | 1 | 1 | 0.0 | 0 | `62321a35f4a1410a9ae5dcbce3a2eaae` |
| 5.2 | 1 | 1 | 0.0 | 0 | `2b699f60473049d09cc80b3e99fdf56e` |
| 6.2 | 1 | 1 | 0.0 | 0 | `aa9994f3a7594b9c9b7844c905e35f1e` |
| 7.2 | 1 | 1 | 0.0 | 0 | `29d4f9569cdb4f919a6011b9d6aa932a` |
| 8.2 | 1 | 1 | 0.0 | 0 | `13c0ecc39e3a49dd806badd4babfa7db` |
| 9.2 | 1 | 1 | 0.0 | 0 | `ee6b8a77a4364086b24a0786dcadafc2` |
| 10.2 | 1 | 1 | 0.0 | 0 | `59f1908cc6e64584a02077ad11be25ee` |
| 11.2 | 1 | 1 | 0.0 | 0 | `2e673d8995fa4e548c18d791fae5fdfa` |
| 12.2 | 1 | 1 | 0.0 | 0 | `baacc7148cd64e42a074b4119dedc310` |
| 13.2 | 1 | 1 | 0.0 | 0 | `5d71bd2561a94c7ba8c6eded8ac8b6f9` |
| 14.2 | 0 | 1 | 0.0 | -1 | `7655b1a4966e412ca34d4efd4874755e` |
| 15.2 | 1 | 1 | 0.0 | 1 | `342452ace3ec4153a20e5c7760756c3e` |
| 16.2 | 1 | 1 | 0.0 | 0 | `6a2444f0a77445039af5ab64bb2c52b9` |
| 17.2 | 1 | 1 | 0.0 | 0 | `bd24d6b8e1414bc190f0d3aade9077a3` |
| 18.2 | 1 | 1 | 0.0 | 0 | `b509208f254b4b27acf784a1b1b54abb` |
| 19.2 | 1 | 1 | 0.0 | 0 | `e7ec110c2aa941bc8ae38445e7621a63` |
| 20.2 | 1 | 1 | 0.0 | 0 | `01538071181d465fa62f0672e6b505ff` |
| 21.2 | 1 | 1 | 0.0 | 0 | `625e09af630645a0a09ebcd309c8e960` |
| 22.2 | 1 | 1 | 0.0 | 0 | `45181cdb46ac4d808be53d2425b240cd` |
| 23.2 | 1 | 1 | 0.0 | 0 | `131db0052fdd4ea18690db97f3973b4c` |
| 24.2 | 1 | 1 | 0.0 | 0 | `c360ee5b33594e5591502777ccd09fe1` |
| 25.2 | 1 | 1 | 0.0 | 0 | `292921705f104199958b1abd5b3e98dd` |
| 26.2 | 0 | 1 | 0.0 | -1 | `30f9e02477c546448536524ef13e67d2` |
| 27.2 | 0 | 1 | 0.0 | 0 | `0d071a2d6ca94d39995d863fda0b9355` |
| 28.2 | 1 | 1 | 0.0 | 1 | `ce5ed3a7a1114d4e83c5dedc5b06d4fe` |
| 29.2 | 1 | 1 | 0.0 | 0 | `9445b1d8b32c4c5298ef7a1c1b5a3a21` |
| 30.2 | 1 | 1 | 0.0 | 0 | `433295c727ce4da38f3f687a7156e008` |
| 31.2 | 1 | 1 | 0.0 | 0 | `a7cc31bf738f46c993851849b1ef8faf` |
| 32.2 | 1 | 1 | 0.0 | 0 | `e15c8da1c2fe4fdeb6b7228d2a9eeffc` |
| 33.2 | 1 | 1 | 0.0 | 0 | `53ed0983035c4c46ab724e12110166aa` |
| 34.2 | 1 | 1 | 0.0 | 0 | `f8beb2afb37e45a5b042f85c51887ea2` |
| 35.2 | 1 | 1 | 0.0 | 0 | `520f292a81674410b4558b206669f3f5` |
| 36.2 | 1 | 1 | 0.0 | 0 | `c18961a2eab8479c9f9aedf37ec9a2f4` |
| 37.2 | 1 | 1 | 0.0 | 0 | `51bd8f89560a4da69fe58597fb77bd46` |
| 38.2 | 0 | 1 | 0.0 | -1 | `42e673683d494ee48776eea22f038937` |
| 39.2 | 0 | 1 | 0.0 | 0 | `d604b5f43bbb405c85ac0b428fefe4f6` |
| 40.2 | 1 | 1 | 0.0 | 1 | `e13f458096534b6d87ff1526a7f56b58` |
| 41.2 | 1 | 1 | 0.0 | 0 | `6da24506931c4b0c8ed2ceb869481b5b` |
| 42.2 | 1 | 1 | 0.0 | 0 | `ee3fab9bfd714e50992f75c74c72bbe1` |
| 43.2 | 1 | 1 | 0.0 | 0 | `5bc6427275f24111a38dd271bfb68263` |
| 44.2 | 1 | 1 | 0.0 | 0 | `9bbd0c492803458198971b8f5901bd22` |
| 45.2 | 1 | 1 | 0.0 | 0 | `08c3babf1bab41bcbb223021f3bb4df0` |
| 46.2 | 1 | 1 | 0.0 | 0 | `6eb33e329ae14989ad1766047be35499` |
| 47.2 | 1 | 1 | 0.0 | 0 | `4924162f0d454404816194a2cc377ebe` |
| 48.2 | 1 | 1 | 0.0 | 0 | `1a3f258e474348b3a9bfd1eefb4679e3` |
| 49.2 | 1 | 1 | 0.0 | 0 | `30813903e9a542e3b405af7b6e2d4502` |
| 50.2 | 1 | 1 | 0.0 | 0 | `b241cd623f2444b4a31c429a6dbfcd85` |
| 51.2 | 0 | 1 | 0.0 | -1 | `112896d017f64d6599c4c1af10bcc955` |
| 52.2 | 1 | 1 | 0.0 | 1 | `e77417ebded745349e940633dc524c85` |
| 53.2 | 1 | 1 | 0.0 | 0 | `bccd4caf2c3342108e8c8dfa29e12408` |
| 54.2 | 1 | 1 | 0.0 | 0 | `5e8fac7280ec4f26b0bd09c077703ab0` |
| 55.2 | 1 | 1 | 0.0 | 0 | `5e2c1751cc36470ab8b530b461ffca3f` |
| 56.2 | 1 | 1 | 0.0 | 0 | `e10c145a9b93406aa62939f1a7f7674e` |
| 57.2 | 1 | 1 | 0.0 | 0 | `3277a33bfcb44dfdad41374e688da3ef` |
| 58.2 | 1 | 1 | 0.0 | 0 | `0988739c61cf47198d0dc5e666bc6d90` |
| 59.2 | 1 | 1 | 0.0 | 0 | `1eb79da28a5b491a93d4cd355282b9c2` |
| 60.0 | 1 | 1 | 0.0 | 0 | `39aecb7b4135487f867fa076c3a1717f` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 634579e1d5c5471f8cb2a414ecd3e872, bdb557af666e4369ab511ff3f7dcf475, 20c2dca0eb85491c874fce88be736032, 4b08bb5511874d27ae921872a730ba28, e37bc03cdf02455ab9d6d9a490bd224f / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383, action:88dec47c43791522 | 2dd076ee16474350b0ed131e555bb4a6, a99d85254ecb4056a23cc97229f160c5, 12d6b6a460fc4fc89ff4d1af04d93542, 26a5e50d6d96404097338a65a4df843f, 3d47b9aee1b14bce9324e743c0e61b13, 20994564956e4f0fae2ff03ed37cfb7a, 790533af2a464791b35248493c52cb59, 258e18fa64a14de8a5d79303248dc6fa, 92199c9d939d4caa9192b4e857ade300 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d490e7065c444f95a0ca141b54acd9ea` / `gga-1:blarglike:76` | c520bf58a233405eacdd7ac763c2ecc4, 2c9221c711694e3b90c9515a27e544a6 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5e12c1cb531a4ab2a49e9daf142fd32b` / `gga-1:blarglike:516` | a87eb6c4d20c40f39a7470a1760a1e45, b9be7ad290504af5a15681a43849a141 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `49a71ff5b53e4e69813965c7767e5ffd` / `gga-1:blarglike:520` | 9f310fb7af2748cb9342eb12de5c206f, 55cebd991bfd46fea479a1a3e9db1e24 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3ee7689b53704cd78310bea9a353a0ba` / `gga-1:blarglike:1056` | e3c03ac9e6614651becef0a49177a47f, 2e788c9c18ca48d990d105dd81350ea3 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `de7c406daf684edd94d4b8e516a75948` / `gga-1:blarglike:1060` | 187d2edbce40473a95e7d13bb4f8209f, 769e6403acad48d3be97fede9bf2abdc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f12148ce7e694c81b18ef807a679c98a` / `gga-1:blarglike:1076` | 071784ddc0854c74b8efd337dc977311, 120691a7683b49469c787754e55cf7ee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `50e4b1a4ffd3473ba29e2d621b9ae2e1` / `gga-1:blarglike:1084` | 8036478d974f453abb96c0ba1f214769, c930861f5cda4bbe94e94735e84a242d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7b2db2323db14324917e599d1400169f` / `gga-1:blarglike:1088` | 35c378033b4442ceb8f00e28fd77bb71, 362077f6d4ba4330af8ed7c7ce8dad34 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `70529ece37b74242a545a4c50a20adc0` / `gga-1:blarglike:1092` | 6fa4a6c3b20b4570be5b9d67f534ee7a, d2b60f87af504ac3a3912a80e06bd1a8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e823220d6e4c4787b84831f54c04cc1c` / `gga-1:blarglike:1096` | ae7f8fad58e44ff38088665325785399, 6946da62531548c79e97a4185d8c36d8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c98975ba91194e6d9a444e611803bd87` / `gga-1:blarglike:1100` | ae1635f554bb4b14a72401c0bef73253, e0e7427d80e8460d91c2f172445088dc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8a5aa2d013fd4c648f9713b19e791e12` / `gga-1:blarglike:1104` | 2ff92d18068b4682a04edfb8885ccc59, 044cd46f20474c3a91367bfcbaa921aa |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 9ad275340d4b4c2f98557dd0d6e652b9 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=293
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 4 | 4 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | none recorded | f2e0d1b339eb420db343b6f4fdf11095, f213715d7a9b4daea9437632330f9702, bd98ea7e4e6b43f8ac81746d4e2245dd, b79b70184a9e4c8b9b0e2d71a2cfeb9a, c1b83a13f2d64aa2b1ba398e4cf55220, 702d8e85423b44b2bf532dee0edd8149 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 179 | 6 | 89 | available (124) | no_positive_active_gameplay_evidence=119, two_frame_activity_or_title_transition_confirmation_not_reached=119, no_confirmed_post_dispatch_gameplay_input_interval=115, feature_frame_not_fresh_valid_or_same_episode_scene=94, current_terminal_loading_or_overlay_evidence_blocks_active=15 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 46 | 14 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; assessment_returned_unclear=2; not_sampled_within_assessment_budget=31.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0550_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 56e64d2c824a405fbc39f8700dd4925b
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: c0347c8a98c347c79c559f747f228f1b, 60059381c27f49f7b8af31c06bb32a8e, 1e2e0edd1e7c424d9d97e62858718fc7, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 331ce3bce17d4ae098daa295cc13e33e
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 33.6s; refs: f2e0d1b339eb420db343b6f4fdf11095, bd98ea7e4e6b43f8ac81746d4e2245dd, c1b83a13f2d64aa2b1ba398e4cf55220, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 3c1b083bb8ef4253bb005c93cd4874a0
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 778e0ec8fa2f40dba1b03f7f9ea9219b
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f22d6e55a9f74ed1b412b12e872fdacb
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: a3b5100fdec442a9ba05b20c7b4301e9
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 96420f6e89694e6aba58692403b5e4b5, 8fdc6b106d8b4f11b0a66a013f4ab23d, 744195b2439247bdae8e5d1d8911b9b0, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: ec3e44e9323249839df821d557f4f4a9, ca8996cd400449b7af7b01c1a6395eb2, ed44d4b5f88d40d3ad0c65bc291cc804, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 314292fa8ca9450391d3754b478ac8ec
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d4384c6094ae4f588d0fc678fdc87d0f
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: f4e23556af574bffbecee73554c5af83
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: b9058c86017e4aa4a59cb637f4920ea7
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 1cab583406404313803e8d644a47bedf
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: b1242ba50ca140cfbb6dcccce896ff56
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 0ec2b5a4723248cb8d91a4ba5c2a1082
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 6ada3df90ff542deacb7e848a5605f37
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 27a0ce88dcb44c26be54a926093c85d9
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: ee173ade92c04f658b67a29368f548e3
- **1.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: df4aedcb75564cd0b17700d7fbdb00e8
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: ac1e41a74031437cad0e41068ee904a2
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 638c77f60f5d4ef2ae816ef3d916807f, 4f638884335147f084d6f83845cc2f07
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 820a5b10c27948f9b8dfd3177ea54c98
- **1.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: a0102bd4451a4c3aab33b01a8d74f308
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7b358edad6494469b11a811c2ac19e3f
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 643f3e61809448d7b0d6dbdbdd312299
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 2ffe317f7e0142c4b0b032075aa23f5b
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: fa456e334b124e48a027e547c2f6b511
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 831f1b57fc3e4e42a223d2c8a99b7a18, bf97094fc86748498f7c634f5e07209d
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 12d6b6a460fc4fc89ff4d1af04d93542
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: cf7b648d5b2646acbbb70d3824d1ee54, ab7820f6cf5c4485af58e3d7d0e3d16a, c47630221fed42ebb5d2548cfec1eed1, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: cbaf3b1db73340698af35a5e43a89ab0, ac71669fb7834e7ba8509c5c3ee86725
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: adc8cce9bec24a2384fd022dd47bca22
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: d30a08c697b54d619ab0e662bce2e2ea
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 4a4e15f4d74845d49012cf96e52795a6
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: eb8746a6292c4f749def2f28faa35468
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.16, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.16; entities=[]; refs: cac9e07e8508469981884037aef2c0f0
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 692bc4175f8a48a3af64d48bbf6e1795, 5e582dd482b94978835a2420055d20cf
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 61e89672b44140c4940eed6a43f17d2f
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 3f4f98f69b884238ae039c1b0fde1b78, 57ae6e6de72c4bf3a751a084db215e57
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 1938bfa0c431436797de239fb7be9c41
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.39, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.39; entities=[]; refs: f77d7eada36443ee901fc7a701730385
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: eee80f2a995c400f8968c46223a29c02
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 888c8d347c53414cbb418b4868933f99
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.36, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.36; entities=[]; refs: 2e961979ab89469fa7facb55bf6d4edb
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: b52cff1681a7487184201e687959aab0, ac447407cbdb42d1bd3035c3e3729025
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 3d47b9aee1b14bce9324e743c0e61b13
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: c09a0d4573184af7963ea20eb0ac8017
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.4s; refs: 68fa14216a5d462b834c532490109fb9, 161e6ba44b154b6e83884bad89b20999, b991763171854db5b6687a855b2fe76e, +1 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: bdf60043ddaa42368a1236f8c46a96e6
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.36; entities=[]; refs: 9b20eb1d56fb4e4f9dff53ddb60b97d2
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 83a6f622a80541c98712e4478c29c793
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: 1a69827ec12a4634a7bebd37a36d03fa, 30e8e22ef7344d99864b0be5d8120628, 1316a48b4c8f4bc3bffc29a3919d1908, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 18e6e2900b0c4bae8ce8cef69b9ff0a9
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: e46692fb0bc443c388a4587b11613430
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.4s; refs: 4134920df0c64886a50b1904a1eec46f, e7e6d115f29e4f2ba26799b8ebe052af
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.6s; refs: 7d3d37a753924ff591ebe1507d81215d, 9d21b87a249f4694b424507ee887127b
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: afc0b95580754acab81c8b99c5bc9500
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.66, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.66; entities=[]; refs: 7e582fbbe0e645499ebb4b88c7f34c50
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 00f6c935a1494d31aebdc7d444730e0d
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: cf4e04edc34047c19eab79099297dcc5
- **3.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:72; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: dd8cc3e180f04f5599168762db2561ab
- **3.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:72; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 7.8s; refs: 31f801acb1b249ca8c93b137520e4aff, 4853c6f3952c43b7b1b2765f6917e127, 0d31ea3ef85041de8f51e8c874763c5a, +19 trace refs
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 39154b55d6b949dd85af5104f479e058
- **3.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a3ae7f91800e4f8090253df2fa7514fc
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 57125994890e4e0c8a171a5cc0c1f399
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: a76db0e03a814a9e81b2f1919f29a10b
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: 1731e26a23584db0a17566684c33c896
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 20 times through 7.8s; refs: cf3ef8dae2924475aaec1237e3022922, ca69fbd335fd4e99a9933e2f33bc678f, a3bb5698f3c64a58ae7dabe9d73b4070, +17 trace refs
- **4.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:80; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 7.2s; refs: de9e29dcdbcc47968b985880b37db914, 477337a10cff456b9a0b10f7041eef35, aa613cf70a1549829392b6d7c96a2676, +6 trace refs
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 29a0372dfcdc474db914d61428698bae
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: 66ecb789741d4692a645a0b01f88ff41
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 153faed4b8674acdaa619e3acf687756
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: 525121c8ee1a49d2bf4fd947d549d4b5
- **4.38s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:72; changed_cpu_decision=true; visual=unclear; refs: c41ca52d7e16422ab72d73e91335f388
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: e3889f84134944408818ebefd48ccd5d
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: 9daa26c005c644f4a4e5fd81e1bccf25
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 48b330c17ae9480d9690f700f4948a12
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: dd7f198537ad450884d160c5d3253fa7
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 4a81f2bcfb19403dae98cc3ed7dcdb97
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.52; entities=[]; refs: 013bbc9e895e4d8dba22efc6df58d656
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 2dcd37dd725e4be78b6285c13c348f8e
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 8d731c7d238a49f6a8473014d4219930
- **5.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98e8cb4a910a4c71a83dd53786f02089
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 86e00e65d9c54a22a42141e0ec5397c6
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 42948a3f342e4db89a81019010b27879
- **5.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6c1c3e5824754cb4b971c3289e8e312c
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 67c45220209b4d469a2c947184344eea
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: f80dbcbba8524e0599f7b29eb107ed17
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 6ac2f4dfa8d447a2a1751ef39a3818a6
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 884f19c449e84fbfa107aad5f46dd0c6
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: e885926f1d1c47a0aba9e11308dcfa7c
- **6.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 29bed904bb1d4b5f8eebbe2cea3375f3
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 3129f6d372074746b48cc0441623c69b
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 04dc3ad6aad9493b811b9fdf0d96b9d2
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 9f7e3c84b1b74d7e9f616fe383d518b0
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 1d5facaf20244fe986c28e788cfd9e16
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b05d7a30e636476b9b154a240b70e6e4
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 69d4169d31794e2588b2dd6ed90956c4
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: badcbf42dbc74d4e913c10d8ffe7ddb9
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: d22ea11f16964eb1a2fe8c958a5bcf97
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5436d631ec284c1682fef85fe52800bd
- **7.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:152; expected_effect="produce the documented effect of ArrowDown"; refs: 923cc4dda25945afaed1509f42e7a7b0
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 4e5c495a8f79409699a0e98c4a44ce00
- **7.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d99e1e090bc4f6e8ca2ae5b5b6e6c26
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: 62368a9fcacb487eb4286693740990e3, b697abc078524573b36651356ad1ed58
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: b53ebbe247194f55bc9c1931f374a10e
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f7e7cd8c96ef4085b94af67fbf257a45
- **8.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 13.2s; refs: 1a74a8dc9f9c441ba38997ad8421fbe3, a4e93b36825e438a9bf739b831581dd6, bfedfb96ea3348e89da870299be70eae, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowDown"; refs: 89ab1803955b49aebecbdf93273790fd
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.2s; refs: de7cddf173b24146a607379f7151e804, 01c59e56945d42a3ad91bc0263a63cab, 00025a6b192a4ea0bb8cf6adee5ea6b2, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: cf283c7507bc431ea4f026752962673b
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be96cb8463d04e29ba7d91214ad2d02d
- **8.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0adb715344654cbeb125bb1975a5ac56
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 286988ff50b64f9d9953bb4fad280135
- **8.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 13.2s; refs: c09caa0b74f84c3795b1349845afc53b, 894810854e804aa5999560f668a5dcc3, 37561b5f843848889b0a666a777a9f89, +10 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 6046b0fd57964627a32ec397d86dce10
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea3cf5b74b194b71afa693daa60fde6a
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 8a1ff0eb7ed745f28b199f87f59fd36c
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5f5c588304fd497b9177da6f9471ee54
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: d9e7f47653e74b2d87943cc0ea50b59f
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cdcabaf81500475688332e3c190f4c2e
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: c6f214c0adbd490689e9be9a3e82c4b5
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 73f7266527a541c293d4250c16b6d6d7
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 8c8ef66490e845d39c2336384f0ed141
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 12f5c940cc7e486d872ace0eb1a357c7
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 329a6145b7c54268beea28399cc75989
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: e90b7edd8a894a968032f172cb8089fa
- **9.76s | G1/G3** Objective refined: {'primary': {'text': 'Maximize score by gathering nutrients from flowers and batteries, then descend floors before the battery runs out; score is floor number multiplied by nutrien; obs=gga-1:blarglike:8; reason="The documented run objective is clear; the screenshot is still the start prompt, so beginning is the immediate prerequi; refs: 9edb985a7abc46309a7dc68ad1b69d93
- **9.76s | G1** Objective validated: Maximize score by gathering nutrients from flowers and batteries, then descend floors before the battery runs out; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: 3d3958f1d184440cbbf3d0b05fe67c67
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: f7204d38c5b64a36a9532913a6ccca50
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 60c64e16b7b44bfb8e64638ecb2f4d92
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 7ae555807a964666a3b90084f0dbda74
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7165558ed8349a98bdb7158a5889b79
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: dafa8b04d51f4dccb28c7837c3c91e06
- **10.30s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 79.15176057699136s; refs: bd6f1c83046f482abb4deffb310bf3a6, 17b7482158864ebb8d013aab26338fa4, 3ba029080dca48cf8b69323ea329614e, +257 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: ebb7cb284272461497b79605b0216693
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 14a6b6571e8043a59d0be1d0df102154
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b992c8d133884bcf99d42a70a2bfec1d
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 37247a56b21f4a429ceff1b7583371a4
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b34e0e66593445e979767bdb4040376
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: f84bad52ab65445dbe4bbb129c15b420
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b55ae4c5f60b48a582691245c573ae2a
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: ae7af45bd25d4fe8aaf974b32a8fd8fc
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 0fbb857094344e1e87649724ebd6ab23
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e59da2129794f5e8d4245319220f06a
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 7c2731bd522d495c82a5f24e65ef06bc
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: b933b05c5c6b46ec9da4873421000c31
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0dcdca65e4b44be69bb1a4b1dcd1fdea
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: ab80beb5347d4893803f4ac17564d0a8
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 49c3106b552340db9f93ac3101406809
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 4718bc7e53264f91ba70d0027731a421
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 8de7c4a33e344e1981bff304010676f7
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 2f7ac827dc2545b588574dc5d10a1816
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b898ba48ffce41f2acdad1c739e2e502
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: a492a66fc1c04ab48ce1b9b556dc212e
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 33ea75e9b82d44e291f5ce9c158d1455
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 9a5648e088a24237b4f038e9837065fd
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 06fd15b97c954c1e863104124a9b472e
- **13.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 14.4s; refs: b67b987ed9de484cb49250e98342c7c0, 5a8b2e0e984840398398f9853002dd50, 35a278a94d9844e7898d945540d7275e, +3 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowUp"; refs: 7cba62ed36a241358270a97f7e4a5634
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 2a9500f1d46a4e608d24e7d7e1b5066c
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 276db1dea7c94d32b0f268a6e5f1206d
- **13.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0b4cb816c526451493ed25677eaf8b32
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: 459cab08f54a48de9ab7a53032ed23fc
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a20614fe581f46c49864caf7cff59dcd
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: d3b17b38ef874613ba89b4540927db2f
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b34432470b1248a190919ef87124fd3a
- **13.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowRight"; refs: c87b860b02dc469d9d033be80dd9b4ad
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: 565ae4a798f341c582edaf9eac719a7a
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 1e2c85ff6ba24542b25f9e815c08999b, 8b77b8e7a5e24cd88fdfda20482dabaa, e781cea2cc024f61901942255a069163, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 3f1db9be4b39494d854de31d6318994b
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 6eebb688dc894534b27bd49aed89ae51
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: e554a17bdaa24e33bcb1afbe0d088da7
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; repeated 3 times through 14.6s; refs: 743427707e4d43928201a9948b816d5b, 1a041f38e52d4a72b5c76bfff5ca68f8, d9ca68802ac54649858417319b758a2b
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 879673c6818d4c368b99acd9ecf563da
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 36a341d294c842faadf04c0bb8abe19d
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: c1dbf743b3604dca8a79c05c15476907
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 40c245d3b9644f6e902d671f4f10cec1
- **14.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:292; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 19 times through 18.2s; refs: c82e37c980834f3ea94152ea1d185678, 5a0f8589939d4b9d80ac25d215bace10, 0304df593ac8430e8419911acf3718b6, +16 trace refs
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowRight"; refs: 67e5d615436b4098b089ca1a769189f8
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 4b00735a1c2e423fbaaa0d226fed5039
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d21294746474acd825f21efa48f8651
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: c05c7d1a4560410b82b24babc507c1e7
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 18.2s; refs: d611f26e558e425cbd734a091a90634c, bd905eec51d145f6b240972c946fe903, c3feb72f321a48f0948d2987b3319501, +15 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 7877ec3660604dfaa7ee9799a2c597d3
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d4d70a1e11af4e0695f7897848ef6bd8
- **15.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d7a1fb0938694e17b7e59c550e1d4361
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 9db2190fa38a4db28638a26f4976ebc9
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: b8c456157f714fa89970e3cb98e0b7ac
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 512ca6314a714f84a971f74e5a3e01ce
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 18.0s; refs: 790533af2a464791b35248493c52cb59, 92199c9d939d4caa9192b4e857ade300, d201dc8a48e242b4aa41c72cc0f0d78c, +5 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 153a5a5ff1b94f41885eafe13f3bbd6f
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 4a10c35d29974f93bea50403e3dd966c
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6d85cbd5d1be4287a471560d19e02116
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: a316c5b6d290427f9111d79f98484fd1
- **15.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:308; refs: cdc373de155747d08861f8747e190f32
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 44c504460ecf4bf298a36c2a2fcbcfce
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: bd4249d704494eb6a0f421a31344281a
- **15.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:312; refs: a6e1533c27bd44829cced27544ad9179
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: cf93408a1d284d1a869e54671554f35f
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 349a4a35718c4ca0957e758bca4ad644
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 30fc950b742c4dcfb0167b56554aa2b8
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6ee42ebd77824324a999b2b3040ad73b
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 11 times through 18.0s; refs: 81ed3522636a4598953b66123c8586f7, d9a89678f0e2418abc4c3d07a10de6dd, fde8a522bcbf49ddaab039927ebc0e00, +8 trace refs
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: 8566e8c020454b089d32e6cdd04a3272
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f6d619ceeca043c68e8d8bddb5d182ad
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 95ddbe99e8a14c0893a6360d00b4357e
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 782025e8de79491c8886be262d530d76
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: d60d63dde43649bf8d0faf68264f5c8c
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d2b7e20b031481e83c39059afb212a8
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: f3176c1fe72443e597145edb55703b32
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: 8e986d8ee5ab4a18a57339c286412ffb
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: ee8bfa8c85534c3b83a2866dc37a5f44
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: d861e3f5b5b24a30bd2fd433171e400e
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 7063de30ee1746f494d33b727ee66d33
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: 4df0812866054e0fa8208635c0ea1969
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 70b601dd1a674bb5968de1145d46eeac
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: 9c16d0301d99437a90c0963ee09b172a
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: e54f0640f8f845f0beee1e6606149204
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: 086b7836593f4a7a9209d96f263537b2
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 4a68a8ab87ea477d8ba66b619f8afe1f
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: ff0464ecd82b4e6ab5e47d7790c7f622
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 9bc29699f58348bd8dc332b68c6c5f6a
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: e5fe852a1db042709118676b1e0645e4
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: a3fa9bea986e44f1bb912c77ceae3a9e
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: 89266f141b0e4b4da76cb4b4d5886dff
- **18.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:364; repeated 2 times through 20.0s; refs: 534aa6ff582c4d249fd3a9e1100da14c, 47e65f28013045528a72a495a805496f
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: f3181a0fe07849fbb4e906f8ec67c3ef
- **18.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 36 times through 25.4s; refs: 3543e54ab6b345619b82e746c83ad112, c7c95317a329426ebcb2379e9ea1054d, 0f92d1d187f44f3787f144d559b6a318, +33 trace refs
- **18.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:368; expected_effect="produce the documented effect of ArrowLeft"; refs: cadc475c93ec4295b3cc8d9a57c8938a
- **18.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:368; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 36 times through 25.4s; refs: 75febd1f33ca4cd5b073f494dc3eff04, b5d18ad9374b4ee59606baad1b454f7d, 4f6cde855e394bd6b6b856c508358f9d, +33 trace refs
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 930cf7a313934b2aa63622e42bbe8fa0
- **18.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ef2fe5f03878425286c7ac97ae6ae03d
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 75766b1c31a149bd80919ad92081d5af
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4436, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4436"; player_identity_confidence=0.55; entities=[]; refs: 20bbedef91a04595908c654667b515b6
- **18.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:376; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 22.8s; refs: 601c5f8c4b3b40a8b4c9cfa63b5d4f5e, b069e06dfcd24d7bbc97bc92169f25d0, 0833aa8cac78408e879f35426c32fc07, +8 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 299d7f31428f4d88b00de6201944cbb6
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 0144326f4a0d47cc91b73549e03eb1b3
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f2083f2d09841509273653d9585dc01
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 60f41c4861a04395890fff7759766e5a
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 93cdbb3a684042cd8819593aa2fae475
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 86a1c30ac44f45cc814f778ab1a74292
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 963ad7827f0c4228bb1dcd582dd2dbf0
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: da902d1f0cf148ddbb91ef5c0381dab0
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 07746384b24d46568340b83e2839851d
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 077f5b1a0822436183e1d14d8fdbaf36
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f89e537ee1b84347a74209b346251546
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: bb4d9527f6c34bf3985f806f13ac654a
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c0010d3a9b7241d281215fc381ec7acc
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: ddf9ed8543c0458b888a77171c100145
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a47b988fa677400998ba0aaa078465c5
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 57cea24a7cff4263b15e45d7a03f754b
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 17c3149a8ca54848925523c0d206adab
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: e0d3220433bb4c1da447909da08c7e67
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ad2fd125a1dc4a498ea597d24c41da8d
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: e27bbeb1515546c8a101792a9ff28f88
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bd9feee73547426bb90a62cbe11e3f67
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 6b35c429100a4e0e952eb592aca0310a
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 3b60089a21ec40f5a3f6d6f6b85973d3
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 767221f4616f439388125b959f6fdf8d
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 87fbeb8238924f68b0b6d39c265177c7
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 362c2b61254c486b93bda8b5ae918482
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 53839f68783e4588829b7821c960ce8f
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: dada45bf1dc04fdab5930e9b65f48963
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b2da4d5bd089494f80524afdc3490e07
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: 051680b7036840d4b1e86f46d8b0a14d
- **23.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:460; refs: 2c89bcabb4ba46f09aaa482eff94d08a
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6b8525d9b1ea4bf18f7cffa6f9bcf7b7
- **23.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:464; refs: 8e7e6badef2f4a8a91f2d17cce7f4963
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f6148998f9944347a5d0067d4c19926c
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; refs: e35ccda3a3d54f488fdfd360830d713b
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: 7cb1789954a84fedb4be1e51b322d7ce
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec9f92fc5b7748c8bbec5071d19dff26
- **23.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:472; repeated 2 times through 25.4s; refs: 99193714b210429f91c7487c30cc50f8, e1cf2278c94f44298b90e14cb2bbe241
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: a4e06b6ed87f4518b4ee259aad3e9a3b
- **23.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:476; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 25.6s; refs: 25799d615b334391b9b9df0a69cd1c94, b77d3a2600f84e4d9778b60fe8887c6b, 1c5af7f63af54a95a5a4c2b549221af9, +7 trace refs
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: bc3ef19d1c9c4d3abfb880ebab812352
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dce5a90bc1b44e86ae77600a98f8772a
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: 3757740f33d74ee5a0e16ec18f8e1495
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c2bf79ac192f4220a563537b75c5e6ab
- **24.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:484; refs: 64e2a25d4720457aa0d81c842a15252a
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 477dfe125617484c9a958e606a79da82
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: 40e767b67f1a407ea078b71073cf9bfe
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0cb5a6519e1843eea7ba76ce7852531c
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 51c5a15e268345f3ab2c8b8677cbe824
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 89af75e89ff44bc7a9d0dba51f6842b9
- **24.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:496; refs: 1fba91022e10425b92dda19fd554bed3
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04525a15dad4432184139bbbb23bddfb
- **25.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:500; refs: 3722d9c90f5e47d4a40d11fb3e49f06a
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fd216ae20a1a4f53b3df5acd0df2674f
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: 598b25515ac04046ad7f2f8d7fa8c657
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 54b37c58547e47abbffa17687a08f8dd
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: cb2bda77a85f47a4a4485c6924d224e4
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 19b19aa4149c4de89bcdcc33f1f4154a
- **25.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8ceeb40221884a4d8138155405a66d2e
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 618d365e88cf4e9e9457d57e7e5bcd24
- **25.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:512; refs: d9cac9b05e9e406ca1f1d78ac771090a
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 28b045768f7f4a8f86e8b5a62b6580fc
- **25.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cbca00d5520a4081a6d7fa4133611d73
- **25.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:516; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 26.0s; refs: 74dc5e385cd943fbbb9e8c8ffeb35dc5, d47a2c8812fe480594e681236769019d
- **25.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:516; expected_effect="produce the documented effect of ArrowUp"; repeated 34 times through 32.4s; refs: 4a852ed8dd9f4b129bd43d0802b5fa0b, 318cf094b44b4483b265360a0c570021, c67652fcdc694638a179b52e40655253, +31 trace refs
- **25.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:516; state="success"; refs: f6e9e7e6bae743e78e7fc3fb7c633d3b
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: dca4e89746c146c4bed5ae277b469330
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: 26f29a31b6fe4b20bbe4b8bfc793077b
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4dbe307158f04cadbceb44feabc379ec
- **26.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 22d7b55fb2934051910a7492a39af0d2
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: 24c4776453964398b8efdaa8a941df4e
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.8s; refs: 4412d1e3716c47e383016958ea051c9b, 63aee124bab947429ccb7e4572181557, 000cc560736e4a11a148a4b77218c03b, +2 trace refs
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 77aec8e577094433972f5881920830d9
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2f4860ac6de549f68d22556fd3a01462
- **26.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 27.2s; refs: 617d1462c8b04714bf801b0e7f15b455, aa7d83253b1046ccbea2ea84b4011003, 3692655908d14694ad9383d490586b66, +3 trace refs
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 40ecb223894f48c8869a752c8ca034a6
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: c4965cbe20cf4b6e8bb8786902698714
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 28f3b32ffa4b4251a5c151fd8bd5156e
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 298441ed40654c6cbe9ccbeea8c5f63e
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: dd9db1af4dfe44cfa88fc749e8a7fde7
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef61c8c45de34e5b855d3c39289e22ef
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; repeated 2 times through 26.8s; refs: 2a83437ff51c4bf3afc08cb80118932d, fcdaa3356a654c4d87f49d5163d7770d
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 513266cc2dba4774b4f83f5bf7221831
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 63bae67692554012adc7b45c8a3df2ef
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: ddbbe18fbbb14fdaac0599aa3c07849d
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d3adfdf1b11f47b08a8176cfe9ac18ae
- **27.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: fa6b71d429274f0f944bfc83dfffd167
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 32.2s; refs: ed6af93c8a8a4e32be70eab3a856ca5b, 31dc3c21f2a044d6889af65e3b4592a6, 102c1026d76547a884fe53ae3f4a7f95, +24 trace refs
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: af51824248934435acf0e2ca8b22959d
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3666bf1ad23d4893a6506feffa873a0a
- **27.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 303d20f2623f48718b6590426719e89a
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 69a48c6256674fcb9161bfb39b8b0cf6
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 868b1bc8a3904a61ad03681866fcf1c5
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3e10cda7a9144299c4752a7d8d1ef5a
- **27.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 27.6s; refs: fd16dec5331f4adea1643078bc85956b, bf230917fe0d418dba972846fa268c9f
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: b4e00587437a425ba3cd8395da21c728
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 135e64ba02ae42c0a49910f723985385
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 983d2b49c492470b8eaa8a4abbd026bd
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 2a20a781ebee487cab84c3da678dbbb4
- **27.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:552; refs: 83fce07eb4e548e981cb5f63be4a847a
- **27.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:552; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 0bd8ffccaca84ba783ec6c29f02449dc
- **27.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:556; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 0c2425a945c74ddcac6102659116c3f8
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 070e35fe96d24799a18eaf6c4bd693be
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: d2c6f5c059a3496d9c2afb27af6761b5
- **27.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 4e969fc786354ea798e8b1681c1dab45
- **28.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:560; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: e6d22e93429244c4a6de0772af1f270c
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: e3bd4224bed649f9b5c255cf0ef9a092
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: ac879ea8082e4ad587bd9a0b7d4dde71
- **28.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: f16c4d7b80db4b0584fb65e02a70973c
- **28.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:564; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 21 times through 32.2s; refs: 9e35859b87fd4361a586e6dc2aca2ced, d2979e21cc8043968c33c81ab237dd6e, 125427d184864f43a96d4b1951edf903, +18 trace refs
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; repeated 10 times through 30.0s; refs: 6e3dcffd00074e8c924bef5fad126961, ae8b2faa8e6d41669c9aba99041f938f, 69ce43728b5b41529cb17dc28d6b2aef, +7 trace refs
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 60d88e390ecd4e57b853bcc0cfb71c93
- **28.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: b4dddeb39a544eba8dc774278f6a673d
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: be5cf0fc925642ba96d4b6c3224eb49d
- **28.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 38e72bfad0174935a78e462a5b05baaa
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: a361943ffde348b08c0da978fb8e18b2
- **28.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: f45e27435b324cb8ab58484109843ec5
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 90511a2b2c494ae0ae9e170702538fbc
- **28.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 2db3f029dbec4db6bc500101f3a93402
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 66390ae4a8f24918a1c6faf1aa80aa46
- **29.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 75298ee9356841e6a0e4c9be646df34f
- **29.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:584; refs: b355f87c64ff4fdb97034ed018cee5f8
- **29.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: b09c5772ed43405bbc873a3a6b76138d
- **29.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:588; refs: a1608453b4b043efbfdbd6409e284dee
- **29.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: d45161e28eb549a4850e34503eb390d9
- **29.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:592; refs: 69f7030258854974b4dbf981f49f0b40
- **29.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.93; entities=[]; refs: e2f7042f50da46edb671493f41ed5da9
- **29.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:596; refs: e87fd1d32eb7405cb17f23b7950ebdf6
- **29.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.93; entities=[]; refs: 5956de37e71342d8b0f39464e89badfb
- **30.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:600; refs: 994f5d2eed5943aa9710b6d8fa8b15dc
- **30.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: c301f1e2c215463c82d9b6cc54a0549b
- **30.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:604; state="active"; refs: 92d734a8e735428aa792d314abc44754
- **30.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:604; refs: 94851e1e75894f0d80c3c6d97a3597ca
- **30.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 9f5e90e83a544f63821ed1d9418d5211
- **30.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:608; refs: f6fa7c067b5041d092f48de5023e0885
- **30.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: dc5fb0c9473a46f6b2ab390ee6bee3f9
- **30.54s | G6** Learning update: action_sequence; obs=gga-1:blarglike:464; outcome="repeated_stagnation"; refs: 2dd076ee16474350b0ed131e555bb4a6
- **30.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:612; refs: ef3bd7fd854f44fe80bd6dac92112f63
- **30.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: ae835ad3ea904810851d6561449cd89a
- **30.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:616; refs: 3db24966c4a64bb08b1f4119c9acc7ec
- **30.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: ac953f46d9884091bcabd5fa3b7d7d27
- **31.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:620; refs: b4b43e04c61e49949aa1a4117b124878
- **31.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: f6ebb12d960945f4b8d438580e2e1fce
- **31.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:624; refs: f0479d8d7ecd40d69086acc6c936ed47
- **31.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:628; refs: b07643ad9df144fa833266f4d4b30660
- **31.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: ee9299778b0e4f93bc80a0827d31c0a7
- **31.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:632; refs: 8e9092264c6042268d9a396cf91863ee
- **31.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 4a0be39df13048719f867da63133ea39
- **31.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:636; refs: 3846d19aa3ba47ad929cdec9a90334b0
- **32.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:640; repeated 2 times through 33.8s; refs: be8cedbb0b484386afec2e8f7b402da4, 223c6d322d804d17a6e9fe018b0b0495
- **32.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:640; refs: 25e73865402442b99041fd82f5fde2c2
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: 94f2edf8e50446e59eb6472935ab8e05
- **32.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 8dca2418cae140bc80dce422561ad9d3
- **32.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 35 times through 39.2s; refs: e8f6b1c0a97e4a9a84b9f77522539683, 348b522f532147bf99978c734dfa48bb, 917c6046faf44503be03604020112ffc, +32 trace refs
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 37.6s; refs: ce28a8b7e32644a3a3f0c9e0f18d5b57, 184a54b923024e16891cdc0afd9716a2, 43fc967d671a443c8da390e987ae3a07, +24 trace refs
- **32.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:648; refs: 2a656a0abdbf4753b3f71ed69596f079
- **32.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 95e4308b704c48c5b651c6ce88fa7a10
- **32.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 565d87d1a4474463a5a1dc05681c3ba8
- **32.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:652; refs: 351624b36190445d8451eb88004ba4e5
- **32.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 56e1af5451614d0b9dcf952f6175416e
- **32.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="produce the documented effect of ArrowDown"; repeated 14 times through 38.0s; refs: f5e6db674c4142e8b30a1af774c656ef, 68179b36f1714de184b5588f367bca25, 3a3f3efa3079454c8d9b6ee06f23c8b1, +11 trace refs
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: 42157582a1bd4d2ca958b6c0ee930ea9
- **32.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 0ce980f2134e4b0fae446fd806630747
- **33.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:660; refs: 0f272bf68bff42869502f1ff96b644ab
- **33.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 175d90d8cdab4653b91ef02e3d7073ae
- **33.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:664; refs: c1f89d3ee3b94a2286fa1dbd1bccb773
- **33.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 62db3337889f4a66992db6390a99c2d4
- **33.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:668; refs: 50f6107ff7044659ad76e5f8d07217b0
- **33.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:672; refs: 335a30fb697e4be08f6c86585b7db250
- **33.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:676; refs: aaa23c7d7c794e21a5c2abbb94546fe6
- **33.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 8ef0be8949074112b28534d45656c322
- **34.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:680; refs: c0267c8050dc4108828d165dc1c9145b
- **34.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 7b53517776ac4e03bfa0a26fb51f5f6e
- **34.02s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:516; repeated 24 times through 76.15966512600426s; refs: 4d28393d309b49c686088e9405767127, a366a987fe764d099ca0d27ed2d85a9a, bdef1e9a2b3242ac8cf2e7423cee8cce, +21 trace refs
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: c380961bed1d4314a25331cb4da3db0c
- **34.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 2f4aea113cec476ca5a0b404e92e9201
- **34.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:688; refs: 6673cb0512cb43938aab909682bbf141
- **34.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 9e5a87e757bf41a99f914bad658ca71e
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: 8697ea9e5c704c188bad581ccc4cfb8e
- **34.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 52e7d917ef3346ccaca4ced6865f6b13
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 8dcbf457f5cb467bb8c4017f4e49297b
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: 4fec7b4a061c45f7b3cc81c62afb2782
- **35.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e55d30f4f1804f27a5cb61bbc31db2e3
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: cac9eaceee2a44aba15c8e1cce5151eb
- **35.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 5f217bfeb1534ad6b6ce37f63f5f8efc
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: 4c69e14d10554a2185c10d12ab3ef77a
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: 9d009a3364cd468a9f50c56f732df6ea
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: eb8672fae0f3470a8327ef3fd46b8769
- **36.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:720; refs: 4e05f1251deb45a5b7c183aa3ab740e4
- **36.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6081ccc7e4cb4091810dffe898c64466
- **36.12s | G2** Entity state changed: player appeared; state="appeared"; refs: c8c7066591084082952bede23bf567da
- **36.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:724; refs: b427dcaa1c1d4fd8b267b03a7883b5c6
- **36.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 0fca4996a5144d268ffa54ef7ae1d051
- **36.32s | G2** Entity state changed: player missing; state="missing"; refs: 0c2dde72df2e4b8ea6beb47c6d9b7725
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: 118a9fed88404147a4c519200dac1e38
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: 8f154d5f888d4103af82fda701ba9c7d
- **36.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 99e4487097494353b1e6afd7b75314c2
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: d33044059fbd4ad883a9391d626b0c62
- **36.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 8b31695f6366437ea2dc125472934fbb
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: 00d323c49e1a48c1bfa70d14c28f6755
- **37.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:744; refs: 873ed47cc3c444d2b4375b87f7668313
- **37.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4f94b25392fb4b8ea301a066e48d5520
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: 62890c546b454430ae215276891a5a89
- **37.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 06b5670ce6b742d690aed5e7d133c0a4
- **37.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:752; refs: 5d249050eee441368dcabbd4c1d94f1f
- **37.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d3373569fed846d9891a072a9ed88362
- **37.80s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 5ba15607a1af441cb15c509ee4b5e9e0
- **37.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:756; state="success"; refs: 0dfb8a8ce8214c93919167480ce387f6
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b4b3b3b3ee59400e8d2dacc210b44ba5
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: 5dc6fcf9437c479caf405e32aa35c5fa
- **38.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 719796e2fde842fdad6a0dd20e0faffe
- **38.00s | G2** Lifecycle success; obs=gga-1:blarglike:760; state="success"; refs: 30e0b7d3241e4f01a0830f02fbcb8845
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 38.8s; refs: d9cdb0c098084d15a2ddbcd0d20c7b70, d1617ddd762941c9a0ed7f9a61d23d9a, d2c4b94638104670a668075c9cb20bb6, +2 trace refs
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: fadb1d657db241b49be88f7dbcc80603
- **38.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 8ef5f7888c5a40959ada583b85fa9886
- **38.07s | G2** Entity state changed: player moved; state="moved"; refs: 8373be28bdf14714a6ffed762703cbd1
- **38.20s | G2** Lifecycle success; obs=gga-1:blarglike:764; state="success"; refs: 5aa7ba4e6f7c45c2980878fb3c793f58
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 0a228433c9f94da691b6a0eb0a010805
- **38.31s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 38.585048421053216s; refs: 49b939b2304b48509a9ce00e5e8eb8cf, 99726ba6430a431a8710995757947692
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 71e43fa6a3ef4c5c92282bba9475d185
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: 9c2110125f1846a48bc73c399ed12804
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a50441eec58f40d9909975d3518aeb33
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; repeated 2 times through 38.8s; refs: bd9c0b20d4f34f159ee236a714690369, 4700e466895e48adb267f79b33df564b
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: 277394ed3a7e46b6b252efa861b95a3a
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 85f6bd8a58854b189bc565c36be07bbf
- **38.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowDown"; refs: 103c6c77af1b4604abec9389b1820e10
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 154e8793152644798c86e1ca960d9537
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c3a1247dab04c2291a32075a2db1360
- **39.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:780; state="uncertain"; refs: 45af820eada6423f8d8d8a98ab797dcc
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 42.6s; refs: f7b925e0f8e94f389f99a2f6e3a3524a, 41634184145640e9b6e1d83bb56ec64c, 65c30fda25eb4256be5df680f4bbc75f, +16 trace refs
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: d9ac9916188547aa99176e361a57c340
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6cff0d4b387641cda12f56a1435ecee0
- **39.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 39aa50a96ada437e88642f041cf58a06
- **39.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:784; state="uncertain"; refs: bccb1545b6f046989d0c2a1ca7250c8e
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 758650978dc1461891dea3d495c057d2
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 16b23e823dcf42b199fcb16090af3d96
- **39.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 39.6s; refs: 1cfa9277debb4008bbb02cb2fc2b61e8, 819f17b500684a1dbd7462189ce34848
- **39.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 42.6s; refs: 4d8bd91804d84e9ba186722af30bf988, dbd79af5643348d59ef72f7c6ed45fbf, 5a86e898c6d14343bd06ccf97c639ae2, +6 trace refs
- **39.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: 7604869353fb4496b83b0d587ad5ede5
- **39.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:788; refs: 0a75ed4cfafd4f43b6cea48a10f07493
- **39.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:788; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b75035dc55084043b247c2f315516bff
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: e4f1d47b56da495ab4367f909bc4fd25
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: cd510e8333ee4b0fbb802a821ae7d49c
- **39.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:792; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: feb95d8544764fcca7a704ed926a6666
- **39.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:796; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 15 times through 42.6s; refs: 2e95aa366be446729d85cd1ae0e650a1, 306e46c372704cb386c68b9e52e15899, d892bbb150eb429dbeaca8cf15a8b297, +12 trace refs
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 1c0a256eea674f29a20e1e6a1e9be5dd
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 0cbcb9f672b042eda50ca87dd7ed5ed2
- **39.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: acb05cec193745878fafb7f5fb2a6f8b
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: aa498087ed7e4a1b8aa1b0a894c56967
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: 63aed84b89da412ca0788b8bbf5e64d6
- **40.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 7d791945500b41ef83f9dfed8ac8a46e
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; repeated 12 times through 42.4s; refs: d0aa7b5824d14adcaa45d6253550f874, 83ac92486a364dea9a88f5ad952aee2d, 1ba97b3735bb438d82891913e3834f27, +9 trace refs
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 49b9b4d23b204c2cb8379ff4a698665c
- **40.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 03ec12091bfd463897c242d091b7eda0
- **40.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:808; refs: 22cde28694644a69a6ad838e3c3ffc3f
- **40.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: de1ec6c013334eaca96bd14dec445029
- **40.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:812; refs: cb0310840eed453baec8db51a1fe9a03
- **40.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 085fd1713ad04752a600980b361ec143
- **40.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:816; refs: 35856e072a1f4637be30c7aa9fb11bae
- **40.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:816; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 021682bfaf734b93a2bd76979e9c1865
- **41.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:820; refs: df1b0e9ec4514239968697e7f6311892
- **41.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:824; refs: 762809716ef94e4485174e85b06f1283
- **41.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:824; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 8470090e74234d9a8d71daf392e8fec3
- **41.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:828; refs: e64949eecedb4f92899802e0d1f6a9b7
- **41.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2892c165a4bf4117808f8cb54680e956
- **41.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:832; refs: 5d9fa360bd85478989a16063fb1f4780
- **41.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: bff0ea49b6b3481ab3cc2d63a1ffacba
- **41.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:836; refs: 2f365c748e8f440eac0f74cb550f897e
- **41.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2b6865c8d52141b9a8ed9773a9fe9f43
- **42.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:840; refs: 06fcf8fcfd8a4d5e916ab40e7e0c3be9
- **42.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 8f07c393c2ed4c709c381fae51d5a08c
- **42.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:844; refs: 7f5d1fe86ca8434a9957b56b49c0e964
- **42.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 1a087df1ee7b42d288394c9f05f50ad3
- **42.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:848; refs: ccb4e652f7ac46b68ea03f443faea08b
- **42.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 9fee1241715e45c9973b43b9f804f16f
- **42.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:852; state="active"; refs: 1cedd8b6d3874065a9eb28ebb961bb8c
- **42.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:852; repeated 2 times through 44.4s; refs: 39cdd754437449b597fcc166dcdae2d9, 346ade9581bc4559923de8127c58e365
- **42.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:852; refs: 367bcaa636d64ec3ae16a3c31ff95805
- **42.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:856; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 48.0s; refs: e24e79d7bb5a426999ba764f72356563, ab644bc874544a509afc45a33fc82c16, 24008540104f4e93b28df647d4e7e28c, +24 trace refs
- **42.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:856; expected_effect="produce the documented effect of ArrowDown"; refs: 4fbc48f004094b3eba2c059be80d4848
- **42.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:856; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 48.0s; refs: 347b07601e1e4e16a387944c404bcc9b, 60c7c7ac1efd4772851ef3ee4fc4bc5a, 5153d8cb3a1d4826bf54d1112a628bdd, +24 trace refs
- **42.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:856; refs: 364d76080bac4fe0b879c18045f3604e
- **42.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e732b7a35a13413189b6f1bc52dfece6
- **43.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: f7d99cd094d84f3e9d6ecae2a0f339c8
- **43.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:860; refs: 5eb1bc2054574c53935ccc46c152a968
- **43.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: df2c60d87b5047cbaab2d4ea95fd4337
- **43.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:864; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 48.0s; refs: b77a5359bd4c460c80ff7d95e1d2a8f5, f1196177790647c29d481aeb4898e5a4, e4a8248eab6748c1b283bafbd40c3786, +10 trace refs
- **43.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:864; refs: af72772d67894ca3b86788eaa9da2e8a
- **43.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 2f5519481f794e89a099a3951a0bcae4
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: 924df30c1e2a4cd68521bd401c1f892b
- **43.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 31737783d8a349578f831206361028dc
- **43.53s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 43.81254448206164s; refs: 026802cd22494da2a9b06569e51f2561, 1944102980b34c8180eca925a6f266c1
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: e4a40d5f2adc446699ca544258cc9e6b
- **43.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:876; refs: eb210d427d674075b04b8b55fd7ffcbd
- **43.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 0b0ceb8f36284536a3249c255be04cfb
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 227ccc4c15da4a68872e8ed450ab3376
- **44.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: bb62649b2d034d5b840efd25e359e9b0
- **44.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:884; refs: a0c393cda19042e3b4ad61efdf1650bb
- **44.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 3ce067e9a7e04fb8bca6e53fe206bdb5
- **44.38s | G2** Entity state changed: player moved; state="moved"; refs: 3a24af934d9a4f71ba2a978355c4bcfc
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: abeddcddaec94739a79e63def2aad53b
- **44.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d004ec1b1e544f54a1a79004fdbf5a05
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: 6b939e5618e04eedb764c1204fa71a82
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: d336bac2cb8f45c38a30ccd345d26898
- **44.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e1ae697e7afa4941a2ae89db6c83533f
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: 0e9e79e6f2534b09bd587123a3379d32
- **45.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 96003b54137a4037952acc428b2274b3
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: cba454a13aef450ab7d7c85e9a23d7b2
- **45.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 46a51dd8e1694b5fb64b0564a2f555af
- **45.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:908; refs: 63ad345555c4406f92f0424a23f27f1b
- **45.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:912; refs: 9214c38888cb4946a12279bb15e4c1d3
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10c650069168492f8f4139f9978e5b65
- **45.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:916; refs: 2e9e83ea398a49ad8339a583639a455d
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f89149c0a71f42ad8978e8aff28738ad
- **46.00s | G2** Entity state changed: player moved; state="moved"; refs: 613bb6f9a1604264828cd8f7a388faed
- **46.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:920; refs: 70f718a4669d47569aacb26a90af2c04
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b195287d587645ea95eebb88a5369b54
- **46.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:924; refs: 5cfea67bffb24a39a0fe9b314f47cb66
- **46.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:928; refs: 4738e6412b58447985333e6511181ee7
- **46.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: dbcc29adb66d40f6ad6240df2339632f
- **46.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:932; refs: fc8e5e5d2ab942aeb68279a1db5cd4bc
- **46.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: cf419ddddb3844dba75c459190193cc7
- **46.80s | G2** Entity state changed: player moved; state="moved"; refs: 9df798df4a6a43cda330057e032981fd
- **46.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:936; refs: 0bd14dc848dc4d309474aaf52b6689c1
- **47.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:940; refs: 3d9d1d64b8c14105981c089ecf368533
- **47.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 14a1d960c68e4f4a83d165f00f929650
- **47.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:944; refs: b8bcdebe826b420d9fa6694989e05960
- **47.35s | G2** Entity state changed: player moved; state="moved"; refs: 1484c4e61dab49a88656000ba572d9dc
- **47.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:948; refs: 382980e12a4b423aa692fc076b21681b
- **47.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 492e81f60c9d404693251fd532317769
- **47.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:952; refs: f450a489f9c04bae9313f1fd558004cf
- **47.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: aead2d377c894377a4d02a1d665cd6e0
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: f42734bb197347a2875d4ca2fe082c49
- **48.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:960; repeated 2 times through 49.8s; refs: 72085d42d45548a88125fa03ffb65b03, 7a6f9b6eba114d51a040c1f4016b887b
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: 0aeb6d1517094785895ec258963c5dac
- **48.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 1772027ed85a4b46813c87ecc977a55d
- **48.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 18 times through 51.6s; refs: 211203d7d35f45dbadb378643495aa4c, bd14e2a6605542229a7e66a3fe0cbe80, 1ef27427449144eb80e1fb464356c451, +15 trace refs
- **48.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowLeft"; refs: 6bf41ef1ccd44bcf959646e1bcd14053
- **48.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:964; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 50.0s; refs: 2a18e0d0840243f4822ea5a992cbc439, ca570e7541ed4289826e5296c4b0d5a4, 2d321651110d4e57a5ad5b660d548124, +7 trace refs
- **48.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:964; refs: f8b1f5d4744344be84f80cc68f84d46a
- **48.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 0640cc6a109444e4b76d5f0d8b525cd7
- **48.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 61075a1c4e284b06b358f15106dc53d0
- **48.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:968; refs: 0d25a44f45384d1b8985dc00195448f4
- **48.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 38204afcab5a4d268ac9cc3adf6eaf53
- **48.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:972; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 50.2s; refs: 66ffe67fce0b41498be2e6e193689453, d05fb7d5b4b247fdb4fdc5c54138ee22, b9ac6e8350c1495fbedba098e5555fb4, +2 trace refs
- **48.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:972; refs: ab7ed59eaea543499438f04e7171c1ca
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6000b8e3d5594944a18b27e19ebd00e6
- **48.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:976; refs: 0a15e36c959e491da60116396b3a17ea
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e20d65e4d57a4242ba4221193107cc15
- **49.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:980; refs: 4ac4595695804a1c80dc37870199c9ed
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 78e75e7179cf4c67809a3213b54402bb
- **49.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:984; refs: b867b04c363c4d669da51358c0a76e56
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a146ce3c97bd456883d9dd8a3d2240f8
- **49.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:988; refs: 7f814a0785e04c4dac277bea3f38c4b6
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 803e2fd6ebb84ccf9b5580ed83a129b9
- **49.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:992; refs: dc21b5ee25b444608a600bf5df60160a
- **49.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:996; refs: 06d7af332ad44fbfa677e2a12e4b641c
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d94fb7f5f2e24d4298a20b23d34273ba
- **50.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1000; refs: 14023e7243e941748ff817fd9120b352
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 097d4b44ad784f05a4ed25f0f26d07c9
- **50.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1004; state="success"; refs: 6e278b58a09d4bba93e7d14932f3ee7d
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: fb1053d42f624b85b8b1c8592e0c2e00
- **50.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1004; refs: 9b5f6b9dd5274b268924c8244109af2f
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b9dc730906c442bab28d5a4bebbf101
- **50.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 400016f7e3304cc197851c6f43164ae9
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; refs: 3bc3f8ebd4f14287b798452695aceea4
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 51.2s; refs: 75b15af6804f4a03be1ea63caa53b8d3, 6bf8de1a1d794e50aa1b4a5057da1df5, 608df1b67ed4470f8363e732eef78aa7, +2 trace refs
- **50.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1008; refs: a94b28f941d74a6fa09aa398879f3145
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dcc970e7ebff49188b12f82b34782285
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: a310e9e9bbba42568f05f55b321833a9
- **50.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1012; refs: c1eba05bd35d478d8f1c8f88f319d151
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: da4cd9aef0fd4955aa60a76a5c5c765e
- **50.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1016; refs: 19c24bf0ed884d27b9811a1eaf709a5c
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cf6e3fec163c4d17857e89d218d1c432
- **51.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowRight"; refs: 8c9837af940b4aa78d6836f649a09a2a
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; repeated 2 times through 51.2s; refs: 2bac8332e78d4c8c9e61178783385bbb, fd548e28175641d3b94000fd1060feb0
- **51.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1020; refs: b46a526209764bbdbfe1c63bb0b7395a
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 750e907638714b05971fea6929cb2689
- **51.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1024; refs: 3c618e0f8fdf4a1584fca2b7ed18b9e7
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e49cab2b64d241feaa714dc73f66ff65
- **51.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1028; state="uncertain"; refs: faaed7879b8b40e2a038e65432a47963
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 56.4s; refs: 41a0fa0383864383a0ab479ae699ae22, 4350d5b420104635abfc349bbe5cedda, 5a0b038e0689468f969b477b3430b8ba, +23 trace refs
- **51.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1028; refs: ce037cbf1dae40ba9ff7641ef72247ff
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af2e80e9ba364571b33a49be79ad0587
- **51.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 74c1e51ae20449429ebee20baa24a61d
- **51.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: 51304b1eb8d44fbf96cae0d77e17c938
- **51.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1032; refs: 792c538be1704e99a043728d22a351b9
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9095a41ce01f4d5c9b2a0dfaa77df818
- **51.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 52.0s; refs: e117d78b36364606994acc54bc279c04, 6e3bee64deb745cfbea0637ae21315dc
- **51.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1036; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 56.2s; refs: e36c926ca5584b70ad96d91df13656e4, 3e6a456a62904d70be88dac1d66118ea, f1ef967dd20048df8da684911a11cbbf, +9 trace refs
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: ace8459d30d74e0d958e8dad2cfcde2f
- **51.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1036; refs: bbfc5aeac4464545b2aca4cb257d4363
- **51.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=52 (+3 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b87775cc7b434fcdb2f94daa6b4f8574
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; refs: 6440b3cb6b2244e199c35b6287654bf1
- **52.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1040; refs: c2af3a7b5ffa434ab6039c8e4ed930fc
- **52.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 9e24e0e7af8b4768933a7c7be599f0ea
- **52.04s | G2** Entity state changed: player missing; state="missing"; refs: 43abee78b01c446385e7682034a9de55
- **52.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1044; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 52.8s; refs: 3b9fedb82de4427886f0a17b455f5420, e387396469114d5fa8f87b174931136b, 20d88e83e1fc41908dd47184fe2c039c, +1 trace refs
- **52.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1044; state="uncertain"; refs: 245eccb3ec61459aa283cad96f0e3b70
- **52.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1044; refs: 4981997352e54674af82c9404efa8acb
- **52.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1044; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: b749ad5862fd4f1fad03dc04b4411fdb
- **52.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: e4729cf5139c4106a75e59478b3e21c1
- **52.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1048; refs: 045be8b311cb4a51a130de60c13ff3d0
- **52.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 42b9f150fce7400eadbc7d24e0f0ebd0
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; repeated 10 times through 54.4s; refs: b70cf3b938904250b4dbca3b59e2b776, f2f009cc4d604f4d930a8a0ffb1d9dd0, 7fa674ff64294cb7a79d22bd3f5ee1dc, +7 trace refs
- **52.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1052; refs: 57a4d138633e42cf91646026349e0288
- **52.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 92ca4bc05ef9427c82fd9b83aa33abba
- **52.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1056; refs: 05f71d3bea1c4559af3f02a116c5d36c
- **52.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1056; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f6cd3b929a6540cead98ad177cde6620
- **52.95s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 031673f9e08e45e88a97424133fd7550
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.2s; refs: 20e09c0169d64d8bb8a1721eb3027517, d116c41c8216420db36eb25432710958
- **53.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1060; refs: e3ef8413157049b7b1ed6aa774c9a57a
- **53.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e22a7c1790eb4ef098ac413b978f495c
- **53.19s | G2** Entity state changed: player moved; state="moved"; refs: e47ea7d21f874762b322cd5eac178cd4
- **53.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1064; refs: 8d8d1a49f3b340529123b4b74df6c65f
- **53.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1064; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6a70344087614a19ba8e1538b95d84b4
- **53.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1068; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.6s; refs: 167791c73bc8436da243e32bde0a1046, 6de30babf9104d6b9c7b41e114edec30
- **53.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1068; refs: 7b78d264991e4a72b5c336a8e763c0b8
- **53.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1072; refs: 48b7c0ee5cca45f6a6e0003b79f02541
- **53.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 01ace9d9a54c4bdb8c7514ba5727d0c6
- **53.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1076; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 4 times through 54.4s; refs: 3c921439d31e44478460121a7496e13b, fa7bdba8b7454b35a833dfc493b8e223, 8bc46162520047c5aa4a065e2b091169, +1 trace refs
- **53.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1076; refs: 01bd577c172c40b3bbd2f2c27b3386ba
- **53.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f7be4df238cc44c883996b21be7f5825
- **54.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1080; refs: 39ca5b067669405981170086f2a514fe
- **54.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 4ce345e583004bc194730e5ecbceb522
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: 543d7978fb75416ca8b6a3bf292c1936
- **54.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1084; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 28b87e999f804e11bed316875ca677ce
- **54.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1088; refs: 9ebffc3473914be8a504acd6f9705e61
- **54.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 281c803bd4874a90845f5fbffc406010
- **54.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1092; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 54.8s; refs: cb01215378f44908a243991f22c648e7, 2ba7a292c07b4763a995db4d90acf1f5
- **54.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1092; state="active"; refs: b78ffb39c2b640f482ecb4c70e40c0a9
- **54.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1092; refs: 85a789689ab84b41b4de6d6bb8004747
- **54.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: c7af1096703d4ebaab8b4d58dd3d28e1
- **54.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1096; refs: 0675a89093b144c6add11f344156cd29
- **55.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 56.4s; refs: b9bf7c8f5e47494dabaad445cbad5c20, 2024b0c057da462a91d2026b4110b400, 4067e153d4234892a79860d319b0889e, +5 trace refs
- **55.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1100; refs: f14ad0f0e59449cda6be6bfd85da58a6
- **55.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 3a2ac64bd3f946d0b56ff8f9e296d221
- **55.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1104; refs: 7f1e1b2e1bbf42fca4f10ae4cab92c0b
- **55.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: fec1fcac108b4d5ab1b95d69ad6fedb9
- **55.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1108; refs: b4e7d09592124142865d1ec14f43637e
- **55.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 3cdc8db4ae694f7da6a8014643d9a4c5
- **55.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1112; refs: 0c4406d6b74f4911ae2174ea7be8c6e5
- **55.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d554fce82458476ba3d5a669f683df6c
- **55.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1116; refs: 0e32c575b0f44d48931a61cea84c233b
- **55.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 32426b5bf517423f90cf54e8093a370a
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: e433afef41914c4097f09bd4b32eacb2
- **56.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1124; refs: bae631d9144b498781433255a2353b99
- **56.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1128; repeated 2 times through 58.2s; refs: 5f643924ce7741af8fcb3a7424d0c571, 29ab4e80839d4b87a0a78db648a61156
- **56.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1128; refs: 11287e8ce828412e9374159212c902aa
- **56.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1132; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 57.6s; refs: 6e4034b0f3e641b59575edaeead7299c, 6dde489f7d0c4920be8ede6b81909443, 40dd7c6b40fb457388df677b99fa0051, +3 trace refs
- **56.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1132; expected_effect="produce the documented effect of ArrowRight"; refs: 75711babd7794d4c8718dfb69ba0999e
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 59.8s; refs: f86cb97f1e2d4493b50a0ae778a27b75, b4169282a0744faca626b0bc29bc3fb6, c036c3a9e34f4a229b9187f22ca4e228, +14 trace refs
- **56.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1132; refs: 26dde7e5f01042bc837191beb2c7c769
- **56.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e71ebdfa7f5746c6857f5729d2a25b04
- **56.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 876c282f92a64c90b392b856c3307e44
- **56.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1136; refs: 083e5f7d40cf4fefa3e82c10ebe8c4f7
- **56.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: eab21a552c08484c9f001a5150d95016
- **57.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1140; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 59.8s; refs: 63665194df7f43b4b80280ce024fd4d4, c16007f4584a4acda7e5f99ebd456b5b, 1ad4686806834870921a098cdc169b5b, +5 trace refs
- **57.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1140; refs: f760063d2432474dac31050c3f6a6264
- **57.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: f82d77e5b3f24489ab451f3c717b929f
- **57.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1144; refs: 442360e32ec341be8280449835032afd
- **57.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 13bb3b70e0a14d5f97ea4cce14eb4e54
- **57.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1148; refs: cabcea8e0849425db6747a761586b089
- **57.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 9598181da7744bcda8addd9384ab8251
- **57.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1152; refs: 537b3e1ae2dc49f8b8cf7719ae67fc36
- **57.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: c5d57f8910d64d5b899aa3c74dc4414f
- **57.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 11 times through 59.8s; refs: de73596b108d409e957aa8bc2532856e, 4cb35986919c4c9c918611cbdbd8608c, 9fdf589bfd524dfe93ffc6b6d9ec5b3e, +8 trace refs
- **57.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1156; refs: 3a44bfae0e974f4dadabe0188df38997
- **57.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 41e1efb0c51a4cc6bc8ca67d1f989d8d
- **58.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1160; refs: 07ab64aff4f34e23a229d5812eef6252
- **58.06s | G2** Entity state changed: player appeared; state="appeared"; refs: 084ae2a160064a9b818ee530668f8d2e
- **58.06s | G2** Entity state changed: player missing; state="missing"; refs: e2167defa1ee4a528bf308b52bea05fb
- **58.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1164; refs: d66952e32d2340f8820b11dc9a1292aa
- **58.20s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 9d86240e02a34103a46743c35c55b0ea
- **58.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1168; refs: 0aa11a2ec4ac44eeb281b40798f970d1
- **58.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: e8b321ae1cf24e7493352e8ab56d6e14
- **58.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1172; refs: c6699326d01c40b3ba1bc3860b19f99f
- **58.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 49a102b6909241ccb8626a0001e027c2
- **58.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1176; refs: 284781135a064e8e8553426ae8daabcd
- **58.80s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: d4e1ec42bedf4b9bb2b05a39224d3cd6
- **59.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1180; refs: 30877745091f40d6b220136befa15065
- **59.00s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: a829ffebc644493da3717e475c60ed5c
- **59.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1184; refs: 0a1d77bed7064223ac052f82246fbbf9
- **59.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1188; refs: 0c827bccf8804afb91cc6d8a6ab177d3
- **59.40s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 65ca7c04d35541e18d059c7ade3dcff7
- **59.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1192; refs: 07e602be02ba44be9e25f156be821f54
- **59.60s | G2** Spatial snapshot changed: player=entity:843b0342c5:yellow_robot:1, identity=0.99, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:843b0342c5:yellow_robot:1"; player_identity_confidence=0.99; entities=[]; refs: 6d18bb56a7c243abb5daf92d47c27900
- **59.68s | G2** Entity state changed: player appeared; state="appeared"; refs: 2378e1fa59f44daeb86482a8826decb8
- **59.68s | G2** Entity state changed: player missing; state="missing"; refs: 86ad174534e7443cafa5781560f3c897
- **59.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1196; refs: 42ab1ba63afd476fa34c1fad83033226
- **60.50s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 2a204d3361c0450387e3a76442b3b712
- **60.50s | G2** Entity state changed: player missing; state="missing"; refs: 52cd5f2b58134aeb9c8c9a312fed24d5
- **65.64s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d8d2d579c144459ab5e18a04cc18e882
- **65.64s | G2** Entity state changed: player missing; state="missing"; refs: 73d7853650624034b8003b9e08645539
- **68.27s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 194d59d363ca4fa28e523b874e6954e6
- **68.27s | G2** Entity state changed: player missing; state="missing"; refs: cda1cc0e1e434ed08f46149908706353
- **68.50s | G2** Entity state changed: player missing; state="missing"; refs: 43b75cede5114dbb83106840e95c3b09
- **69.39s | G2** Entity state changed: player appeared; state="appeared"; refs: fcd9c3be35f040a2a92fe866f379aa9a
- **69.66s | G2** Entity state changed: player moved; state="moved"; refs: 16a487fc306f4c5c9c847ad612ff5f5d
- **69.94s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 70.20393162802793s; refs: 06e6b6ff3dd24962ad65ee4708e76606, 736d3dca0c514433840f7710cf607896
- **70.46s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 3c0284006d8a49cd90d7cd58167d318a
- **70.47s | G2** Entity state changed: player missing; state="missing"; refs: 1bf321c1116a42db9682cc5ae904742e
- **70.73s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 23b98f103aca42359700ffd48f1be70d
- **70.73s | G2** Entity state changed: player missing; state="missing"; refs: 40a16d08cb404ee3a353d1b3cc0cbab1
- **71.00s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 781ccf0c5827441aa8ffb91ebe07118f
- **71.00s | G2** Entity state changed: player missing; state="missing"; refs: bb40d3f9b1eb4378b81c069bda848f0d
- **71.26s | G2** Entity state changed: player reacquired; state="reacquired"; refs: bb9caa511dfe4d9fabc92e360b52f34a
- **71.26s | G2** Entity state changed: player missing; state="missing"; refs: 2efd488b66774bb7b8ab4866b8e09ba0
- **72.37s | G2** Entity state changed: player reacquired; state="reacquired"; refs: bc50beb868774b649da3023ae16de196
- **72.37s | G2** Entity state changed: player missing; state="missing"; refs: 16764911258f4f7995b4eb70d3c1b8a0
- **73.98s | G2** Entity state changed: player reacquired; state="reacquired"; refs: cca1588a3670418ebfe76f0139928c6e
- **73.98s | G2** Entity state changed: player missing; state="missing"; refs: 16fa6ee3aabc49c7b363a2041f1f14b7
- **76.17s | G2** Entity state changed: player moved; state="moved"; refs: 84397a7d62dc4d3aa7c4afddaa5acd45
- **80.05s | G4** Inputs released during interruption; refs: 4e7a14a7504e402aa1c5c5fc4ff160a7

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 5 | 0 | 3 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.83 | associated | `0b8399560c45475aaf819361c042d098` / `gga-1:blarglike:1056` | At observation 1056 the robot is left of its position in frame 1060, consistent with movement right. In later retained frames 1060–1100 it remains at the right-side boundary while ArrowRight is selected again; the action is no longer advancing toward the visible central passage. | 0b8399560c45475aaf819361c042d098, f3b38b1a256e4cb39122aa9a4c4caf4b, bd48ebda565447eba904b0d130b28957, gga-1:blarglike:1056, gga-1:blarglike:1060, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001056.jpg, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001060.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.9 | associated | `3c921439d31e44478460121a7496e13b` / `gga-1:blarglike:1076` | The yellow player sprite remains at essentially the same right-edge position across the frames, with open traversable space to the left and downward. Repeating right does not respond to the visible wall contact. | 3c921439d31e44478460121a7496e13b, 8a3c0841a971401eb5f179c7cb97e055, b0db3be88f954e2aa0848f14076a0024, gga-1:blarglike:1076, gga-1:blarglike:1080, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001080.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.9 | associated | `8bc46162520047c5aa4a065e2b091169` / `gga-1:blarglike:1084` | The player remains at the right boundary with no visible change; continuing to press right has no visible path toward the nutrient clusters or open lower passage. | 8bc46162520047c5aa4a065e2b091169, 54d8f43c4674412f9031a2884c466373, 89a889d599204480a7eddf1caff7e095, gga-1:blarglike:1084, gga-1:blarglike:1088, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001084.jpg, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001088.jpg |
| blarglike | cpu | unclear | inconclusive | 0.67 | unresolved | `6e4034b0f3e641b59575edaeead7299c` / `gga-1:blarglike:1132` | The player position appears nearly unchanged across a brief 50 ms action interval, and the trace does not establish dispatch linkage for this exact selected observation/action pair. | 6e4034b0f3e641b59575edaeead7299c, 75711babd7794d4c8718dfb69ba0999e, 281406c445cb4c0789c8e529c7649b47, gga-1:blarglike:1132, gga-1:blarglike:1136, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001132.jpg, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001136.jpg, episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001132.jpg, episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000001136.jpg |
| blarglike | cpu | unclear | inconclusive | 0.62 | unresolved | `c0347c8a98c347c79c559f747f228f1b` / `gga-1:blarglike:8` | The pre-action screenshot is blank/black apart from a loading transition; no traversable state or target is visible. Arbitration changed the selected ArrowDown action to ArrowRight before dispatch. | c0347c8a98c347c79c559f747f228f1b, 3c1b083bb8ef4253bb005c93cd4874a0, f22d6e55a9f74ed1b412b12e872fdacb, gga-1:blarglike:8, gga-1:blarglike:12, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, data/experiments/V10.2.40/20261209_0550/episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000012.jpg, episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, episodes/20261209_0550_r01_01_blarglike_blarglike/screenshots/frame-000000012.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 2, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 2, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `94.154s`; investigation duration this resume: `408.474s`; cumulative investigation duration: `408.474s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1294.87s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V886-01 | incomplete | incomplete | 97.541 | 200.0 |  |
| V886-03 | failed | failed | 107.363 | 200.0 | ValueError: updated_classification.target_version 'V10.2.41' is absent from the authoritative roadmap and current benchmark version |
| V887-01 | complete | complete | 109.989 | 200.0 |  |
| V889-04 | failed | failed | 93.581 | 200.0 | ValueError: updated_classification.target_version 'V10.2.41' is absent from the authoritative roadmap and current benchmark version |

Codex reported 4 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


