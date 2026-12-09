# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.45", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 97.28890599217266, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5973e27ccb249dd8799b8e397849a2a` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61f776d19e024e2f9cae2c3a6564969f` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `97f275731df64c60b96501e9acfcbf92` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `35788bda35ca41598e999d98370f1e51` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `52e69b219a364d6eafd9dc94e77d4d1e` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `923bd4b219a34ebeac0117ca1ff38bd4` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b23f91ddd8174fcf9cae13a2e7c16ec5` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4942971691a143ad8f5d06282b694a27` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76c385627fa94abfb9f8a45055fdc5bb` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8523e776f4e4ad5a5a3688a2d2d7338` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `495bed87cf6a474c82986923930c18a1` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aa307204ccaa48f6a924c8a574994b1f` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 36, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 40, "motion_identity_observations": 33, "physical_input_events": 272, "semantic_identity_observations": 38, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `92e3036d9b304375b84b10208ea030dd` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a798bf9e5da843c8ad21e45a753c7086` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `25ff74828c48423eaab6a74bba76cec3` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75dc923eddcd4230a7d3931f13426332` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2cc94cf7eb643a1839885912bae1c02` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9f8ad202f7dd4c98922dd40b4b2ee6e5` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3bd4c09a6ce04bbab9e19129af741276` at `33.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `303a2a443341474396a599b8e95396ea` at `34.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3031eb2b997e41b0a34d0d336d241554` at `34.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7ad1b3287e99487ca8759a7b8d50015e` at `35.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b8d6f9426fb74324ab9c6d4c76608371` at `37.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `801c614999134253bfd944806da4f3ff` at `37.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0701_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.44"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6190, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [6.92395840305835, 28.587237888015807, 34.7813962289365]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3345, "prompt_tokens": 64808, "total_tokens": 68153}}, "bytes_written": 21922981, "dropped": 0, "dropped_essential": 0, "events": 6128, "finalized": true, "flush_complete": true, "flush_duration_s": 4.341092426329851e-05, "instrumentation_overhead_s": 1.3961899717105553, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 23, "saturation": 0, "serialization_s": 0.21669463766738772, "total_instrumentation_overhead_s": 1.3961899717105553, "trace_bytes": 21922981, "trace_writer": {"bytes_written": 21922981, "dropped": 0, "dropped_essential": 0, "events": 6128, "flush_complete": true, "flush_duration_s": 4.341092426329851e-05, "instrumentation_overhead_s": 1.3961899717105553, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 23, "saturation": 0, "serialization_s": 0.21669463766738772, "total_instrumentation_overhead_s": 1.3961899717105553, "trace_bytes": 21922981, "write_errors": 0, "writer_busy_s": 1.3212396457092836, "writer_terminated": true, "written": 6128}, "write_errors": 0, "writer_busy_s": 1.3212396457092836, "writer_terminated": true, "written": 6128}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.075151, "p95_s": 0.0853, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.015004197332336997, "p95_s": 0.01785381289664656, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.110705, "p95_s": 0.1276, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1b2c5db215da4de798a5a5241143add5` at `79.97363929601852s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3163717919960618 s; successful requests 295/295; stage samples 1177.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.2878289783528164, "p95": 0.3163717919960618}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.2878289783528164, "p95": 0.3163717919960618}, "inference_s": {"count": 295, "mean": 0.08023164470845802, "p95": 0.12762445397675037}, "preprocessing_s": {"count": 295, "mean": 0.026769150421812625, "p95": 0.07070105499587953}, "queue_s": {"count": 295, "mean": 0.031038134324096016, "p95": 0.07701746001839638}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 9, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 266, "completed_programs": 5, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 267, "effective_actions": 268, "physical_inputs": 272, "selected_action_decisions": 268, "selected_decisions": 297}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 5, "started": 5}, "terminal_executions": 5}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 28.587238, "p95_s": 34.781396}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.3327465710463}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.26936026936026936, "lifecycle_s": 59.4, "observed_s": 16.0}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 17, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 7.3327465710463}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0701_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 7.074986075051129, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.011805539950728416, "provisional_before_first_decision": true, "request_id": "fe897b1639e749fd980e78f5d7970986", "stage_timings_s": {"commit_s": 0.13758765801321715, "eligible_wait_s": 0.000807478092610836, "inference_s": 6.923958, "request_preparation_s": 0.00022809894289821386, "route_to_request_created_s": 0.0006082240724936128, "scheduling_s": 0.010459218989126384, "validation_s": 0.0003993710270151496}, "validated_objective_delay_s": 7.073468742077239}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 87, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0701_r01_01_blarglike_blarglike", "guidance_event_id": "3115395fc62947b4b1008b6e9c0a4e6f", "guidance_request_id": "fe897b1639e749fd980e78f5d7970986", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0701_r01_01_blarglike_blarglike", "guidance_event_id": "609e4f97ce6e49c5ad850468477a21c7", "guidance_request_id": "fe897b1639e749fd980e78f5d7970986", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0701_r01_01_blarglike_blarglike", "guidance_event_id": "478c56ae89dd446badf9c6204ccb4700", "guidance_request_id": "fe897b1639e749fd980e78f5d7970986", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0701_r01_01_blarglike_blarglike", "guidance_event_id": "22193f9289b1409a96cf6b7418f9bef2", "guidance_request_id": "fe897b1639e749fd980e78f5d7970986", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0701_r01_01_blarglike_blarglike", "guidance_event_id": "6cf6aaee953146ed885867d51713204b", "guidance_request_id": "fe897b1639e749fd980e78f5d7970986", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3115395fc62947b4b1008b6e9c0a4e6f` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `609e4f97ce6e49c5ad850468477a21c7` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `478c56ae89dd446badf9c6204ccb4700` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `22193f9289b1409a96cf6b7418f9bef2` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6cf6aaee953146ed885867d51713204b` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fd0b1acf6d0e4c469e4f2dc7e170a4d6` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0c0d0306e5ff49dca63d07fe233b9023` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c15102dcc12e42c0a93d0a2502b24481` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ee1689ab28d44499a2124477f41313de` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `57bf366c7e6c424e85eaaf88e93207c1` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0ee72d1d5c1d4d36887b77c7ee78eeee` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `995e5def2b2843e3bc183582e853aa4e` at `8.0s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 85}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 32}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 32, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 13, "unmatched": 0}`

### V82-06 — Objective reward learning influence: PASS
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 13}`

### V82-07 — Objective reward duplicate prevention: PASS
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 13}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 131}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 19, "pairs": 0, "reward_events": 2, "score_samples": 61, "uncertain_measurements": 17}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 2, "events": 385, "malformed": 0, "scene_transitions": 0, "trial_events": 383}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 222.823 | 0.009528770604208488 / 0.01241784798912704 | 297 / 0 | 267 / 30 | 0 | 0 | 267 / 0 | 263 | 0.23447609902181812 / 0.2566807511029765 | 0 | 0 (0.0%) / 90 (30.3%) / 0 (0.0%) / 207 (69.7%) |
| Tactical LLM | 295 | 221.322 | 0.10833931014975691 / 0.18987138895317912 | 295 / 0 | 1 / 291 | 56 | 0 | 0 / 0 | 1 | 0.2400112560717389 / 0.2400112560717389 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 4 | 3.001 | 23.430864 / 34.781396 | 2 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 1 (25.0%) / 1 (25.0%) / 2 (50.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 262, "hybrid-cpu-explorer-async-vlm-v3": 1}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.009528770604208488 / 0.01241784798912704 | 297 / 0 | 267 / 30 | 267 / 0 | 263 | 0 (0.0%) | 90 (30.3%) | 0 (0.0%) | 207 (69.7%) |
| Tactical LLM | 295 | 0.10833931014975691 / 0.18987138895317912 | 295 / 0 | 1 / 291 | 0 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 4 | 23.430864 / 34.781396 | 2 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 1 (25.0%) | 1 (25.0%) | 2 (50.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 90/297 | 30.3% | no attributable action-effect or objective-progress evidence (207) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (236); recommendation rejected without an execution outcome (56) |
| Strategic LLM | 2/4 | 50.0% | no accepted, applicable guidance influence record (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 140 | 130 | 0.0 | 0 |
| 60.0–79.97391298110597 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `2e94b705ba6848b988ddf0017f096c2b` |
| 1.2 | 0 | 0 | 0.0 | 0 | `35ab27bb6a4b47a2b8b1247c4487f711` |
| 2.2 | 1 | 1 | 0.0 | 1 | `2cab7bf81a184d6a8f86f1cbb626cd01` |
| 3.2 | 1 | 1 | 0.0 | 0 | `b969a65083574b2abd2ef18dfe5a57db` |
| 4.2 | 1 | 1 | 0.0 | 0 | `7c5cc3d63012488a9d9a24ea0a1f720a` |
| 5.2 | 1 | 1 | 0.0 | 0 | `1459c6f8f7d44f0182af2ec2d4a0255d` |
| 6.2 | 1 | 1 | 0.0 | 0 | `253b4c7e5b21441cbf7cb8d62374cb46` |
| 7.2 | 1 | 1 | 0.0 | 0 | `8dd5fbe42b3542cabf261f29c2e0aa96` |
| 8.2 | 1 | 1 | 0.0 | 0 | `bd5ad28392184222af694a1c3af3f05b` |
| 9.2 | 1 | 1 | 0.0 | 0 | `adaa7121f34b4663b9f462740ce843ba` |
| 10.2 | 1 | 1 | 0.0 | 0 | `17e1c29781f64141bba52c5887558ff6` |
| 11.2 | 1 | 1 | 0.0 | 0 | `f5a70e3f3b334d24bed87421ffcdad9c` |
| 12.2 | 1 | 1 | 0.0 | 0 | `78bfae4e06e74832a90294766811b96e` |
| 13.2 | 1 | 1 | 0.0 | 0 | `f41e3916129e4a1caff4f78d847aeaaa` |
| 14.2 | 0 | 1 | 0.0 | -1 | `007aeedc58914b56b062ab4f1aabbd61` |
| 15.2 | 0 | 1 | 0.0 | 0 | `fd40134d977b4125b397da6616696618` |
| 16.2 | 1 | 1 | 0.0 | 1 | `3d9568dfe3f940f6bce24668ae24c346` |
| 17.2 | 1 | 1 | 0.0 | 0 | `60b851c4b26d4d2f86b1c4902018a724` |
| 18.2 | 1 | 1 | 0.0 | 0 | `acef9d5b99664da9845fee1230512e14` |
| 19.2 | 1 | 1 | 0.0 | 0 | `49fea232ab23454594c43d5fdd5954cf` |
| 20.2 | 1 | 1 | 0.0 | 0 | `baf14ec234f943b2ba834c3fe388bb6b` |
| 21.2 | 1 | 1 | 0.0 | 0 | `4ce8ca6f7c5f421db652042974938da8` |
| 22.2 | 1 | 1 | 0.0 | 0 | `c129481c619a410fb8c1737a3425e20b` |
| 23.2 | 1 | 1 | 0.0 | 0 | `495e0817f4514e3bbf1bcf886894c101` |
| 24.2 | 1 | 1 | 0.0 | 0 | `5ecc91a45f374d59b254b48ca5791988` |
| 25.2 | 1 | 1 | 0.0 | 0 | `b04b7c62376042cb94586c2343e75ff4` |
| 26.2 | 0 | 1 | 0.0 | -1 | `9d146d5c13ad4ad787d3f97ae2ba91ec` |
| 27.2 | 0 | 1 | 0.0 | 0 | `087ec0ab61f349e3b1fcc20fce011b13` |
| 28.2 | 1 | 1 | 0.0 | 1 | `6d2de8d266cb4ba08917a6abebb12b34` |
| 29.2 | 1 | 1 | 0.0 | 0 | `3ed0a0ad6faf4cbcaa44c9e3dec1db8a` |
| 30.2 | 1 | 1 | 0.0 | 0 | `7c8efb1423004487a6d178acda8c6719` |
| 31.2 | 1 | 1 | 0.0 | 0 | `4e0a856644b14deea801bf7423d90f84` |
| 32.2 | 1 | 1 | 0.0 | 0 | `3cbb79017fc5443eb33febe2fec9b225` |
| 33.2 | 1 | 1 | 0.0 | 0 | `f0b88437ae9a4d46864ccbdb1a219f73` |
| 34.2 | 1 | 1 | 0.0 | 0 | `132d7f255335470c8a9903d142689f4a` |
| 35.2 | 1 | 1 | 0.0 | 0 | `cc47a441d8c449da9c56ef8f95932fcb` |
| 36.2 | 1 | 1 | 0.0 | 0 | `2640d610ce874004ba1a09124faa6603` |
| 37.2 | 1 | 1 | 0.0 | 0 | `0d2b7807570b433cb70376544e149668` |
| 38.2 | 1 | 1 | 0.0 | 0 | `6db1f27742ac492dbbcfcd175c580123` |
| 39.2 | 0 | 1 | 0.0 | -1 | `f7782abf53f3451d86511ba0e23f295d` |
| 40.2 | 1 | 1 | 0.0 | 1 | `373297a32ba24a4994f8255fb8b3959c` |
| 41.2 | 1 | 1 | 0.0 | 0 | `6295b7b816bf492b83fcfbfae8ed4cd7` |
| 42.2 | 1 | 1 | 0.0 | 0 | `bb1b7c8c88384c40a95170511ac7127f` |
| 43.2 | 1 | 1 | 0.0 | 0 | `a477bd170bc54089b71ebc7ffcf49bac` |
| 44.2 | 1 | 1 | 0.0 | 0 | `9073e7aa4378438cb544687c2d390d58` |
| 45.2 | 1 | 1 | 0.0 | 0 | `661bdc11f8834d4e82413453e38c731b` |
| 46.2 | 1 | 1 | 0.0 | 0 | `ea1c8accf3af4b1eba3e7bef91708736` |
| 47.2 | 1 | 1 | 0.0 | 0 | `7a42d9700b954784ae0c9dfe1d7ee7dc` |
| 48.2 | 1 | 1 | 0.0 | 0 | `ee8241cb5740428e9e113c547134ab62` |
| 49.2 | 1 | 1 | 0.0 | 0 | `26f60139f4de467c82e0278d5f7620d9` |
| 50.2 | 1 | 1 | 0.0 | 0 | `cce7f8d87235470dac860589934d560c` |
| 51.2 | 0 | 1 | 0.0 | -1 | `9edc2951906440f4ad19c4066a0bbfdd` |
| 52.2 | 1 | 1 | 0.0 | 1 | `fbfbc07647c1448ab56b1f0f60e105c4` |
| 53.2 | 1 | 1 | 0.0 | 0 | `1fed1c01fa33494a92ed150b2438b6d9` |
| 54.2 | 1 | 1 | 0.0 | 0 | `b345b09348d64bd994520bffe10d52f8` |
| 55.2 | 1 | 1 | 0.0 | 0 | `547cd50c99794b5f9b0bc795c2e09e8e` |
| 56.2 | 1 | 1 | 0.0 | 0 | `7443016db2154afcb2a0b88634260185` |
| 57.4 | 1 | 1 | 0.0 | 0 | `c4788cf6ce5e4a7280e6190210f5244e` |
| 58.4 | 1 | 1 | 0.0 | 0 | `7be166f44aa145dba0c329c9e5f99f6f` |
| 59.4 | 1 | 1 | 0.0 | 0 | `d1173eda28d346b79d6f0418be455657` |
| 60.0 | 1 | 1 | 0.0 | 0 | `29058a7563dc4447a0699bf66f6fdd2b` |

### Representative erroneous and ineffective decisions

| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |
|---|---|---:|---|---|---|---|
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:48` / `bfb1cb9845064c3d95690ab1f97adc7a` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:52` / `8994d63a6b3f45b1b9c572ae40b30cbd` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:276` / `1de09dd10f8148f1aa19e847833b8e9c` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:304` / `6d1c7d80bb3d4ccdbf8010c7e0c7e2a6` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:308` / `99b92bffef42459cb192d1383146b117` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:312` / `7b2701aec3ff4f9b94da5a16cae896d2` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:316` / `67e54abf4fa9432781ca7d79f746389b` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:320` / `8dd02d073cee4276b789bc29cd96b42c` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:324` / `af54e9391049423f810c91bb3c0291c7` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:328` / `2c3c1e8aa98b4da5adca74d05b0b55cf` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:444` / `e1a13d7e19a74feb99adbe8cecc02e57` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:448` / `f267b6c364664af49203346d4106a95c` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:ea57aa12465a48aca3ec7e6a2c3fa2d9, learning.objective_reward:6aff3db5b62d4c5f82b12744e78a65ae, learning.objective_reward:3c7f7564194840c4a6d8a38f0455f65b, learning.objective_reward:2e51a6edba604fb49b31b17663f799d9, learning.objective_reward:c5f3446d4acd43a7abcfffc0380a1e74, learning.objective_reward:3b0321f9c5b04a1eb5e874a58e460573, learning.objective_reward:7ce109d43447447c940970bd5d02c9b3, learning.objective_reward:80c5b149628a44c3abbfcd06896bf462, learning.objective_reward:8d0510d843bf497486b59f1fbcf46948, learning.objective_reward:e320c921c7af4dad8a87c0f1fb4e01c0, learning.objective_reward:e2fce1ef760a40b380ad3b3ca67819d5, learning.objective_reward:03c75e31039948c49627074c97e78d73, learning.objective_reward:e059954d431944f3ae7ddb3a872b842a, action.effect_observed:3a0b349ac9734f8c911e2332d5794b29:action-effect:0, action.effect_observed:99b92bffef42459cb192d1383146b117:action-effect:0, action.effect_observed:7b2701aec3ff4f9b94da5a16cae896d2:action-effect:0, action.effect_observed:67e54abf4fa9432781ca7d79f746389b:action-effect:0, action.effect_observed:8dd02d073cee4276b789bc29cd96b42c:action-effect:0, action.effect_observed:c439b1d0b4c843f5b884d1b9bca9b6d7:action-effect:0, action.effect_observed:4bae53633a714be79cf74ffe4bc54e08:action-effect:0, action.effect_observed:c8479e48ac3f487db1704b2285a03efd:action-effect:0, action.effect_observed:2885911633b34174979a924e3488e148:action-effect:0, action.effect_observed:75d89dacdf054227b83bf8b4a4e8fb72:action-effect:0 |

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | d48cb1e6b2db44bd8d98460b805e036f, a4d04b07fef54619a4f1f1eba2ad5db7, 44ed0d7e7fd94de2b21fae09e375d49b, f7dc55494fe7496992faaedcf39add38, ddeca5217cf941daabca0c65f6c33c94 / action:2ddac5e22c8f2383 | e2ed2b2d5601418c9902b10f0acea668, b2b8f766769b4bbc948457ce8fa450e9, a809beb5d7034745a4399ae9ed0570d8, 676d162250454fadb8780f688918f13d, 3b25ae8568304c4a8a9f5e5fdc1602b5, 120d51d0c9fd40faa92ed8f4467007f0, f49defd5049f42469b1de1a03da78f08, 0440713c6c2946f2bba04d237df775ae, 4a5f6f244fcd4edeb52fdb2d4d6c4213 |
| repeated_stagnation | ineffective | 0.9 | f7dc55494fe7496992faaedcf39add38, ddeca5217cf941daabca0c65f6c33c94, 9648a818b028484e8da2ad58d2df5077, cc20c737213e4ff79fd7e0b1a5f1878a, 6ef2baee60c54756a6c0ccc424f81775 / action:2ddac5e22c8f2383 | 8072abd03e31424b818c4ea49ccd4d31, 0440713c6c2946f2bba04d237df775ae, 4a5f6f244fcd4edeb52fdb2d4d6c4213, 2f9d0ecec1ec47d1a062208466dfcae1, 15b4e3120b8a4b80b3e604db0ba5808e, eb62ef8d149c4f9481a37aec9aa75f08, c21a100ce5f04f23a7564aa6db8b58fa, aeb0ba644bd94844822518c0413643db, 0896adb722724eb39c6572af10e8e36c |
| repeated_stagnation | ineffective | 0.9 | f7dc55494fe7496992faaedcf39add38, ddeca5217cf941daabca0c65f6c33c94, 9648a818b028484e8da2ad58d2df5077, cc20c737213e4ff79fd7e0b1a5f1878a, 6ef2baee60c54756a6c0ccc424f81775 / action:2ddac5e22c8f2383 | 8105ff95ff4b4d3886b97e87901df863, 0440713c6c2946f2bba04d237df775ae, 4a5f6f244fcd4edeb52fdb2d4d6c4213, 2f9d0ecec1ec47d1a062208466dfcae1, 15b4e3120b8a4b80b3e604db0ba5808e, eb62ef8d149c4f9481a37aec9aa75f08, c21a100ce5f04f23a7564aa6db8b58fa, aeb0ba644bd94844822518c0413643db, 0896adb722724eb39c6572af10e8e36c |
| repeated_stagnation | ineffective | 0.9 | a4e268bf20074193a548c33b06f1e3da, 375c8213bcad4bdbbf08dc836449a899, f950f3b56ef04faf9e77b77ed07b25f1, ef3f084fbced46cab0825751fb9a74bd, 0e192687f7954a489fdcb89bd67a10b4 / action:88dec47c43791522, action:0d44223ff9a2d01f | 4387650de33f406f8e6cb8ae4a69dc8a, 7c982b59d0244022b0e0d1fc1e2d668c, 56ac733ce4a842bb99e9e9540210dc27, ad224515e4ee4f7f95b558ea924e199b, 4a7a76c34076431cabcaf69b3645661a, 5b73ba171a2b4055b6a2d662eef80848, da0b11d31cd7463298cc1bca0c2892a4, 565a2876fa6347d5b0195bf850c4c129, ca3994736b724baeaefd8c37f98a5159 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `746fd14fad904bedb5d45ef0a3350ca4` / `gga-1:blarglike:76` | f4f8172da914443ab10e6e0d6ca7751d, bca0b6ae955e4f248fc6b1881eb83ebe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `48cdffe2fd59448f92110dcbdf6e84a4` / `gga-1:blarglike:336` | ac17551528e04b1b801ac8ced4318c6f, 78e7cd8461ed430f8691e20b2b2b83b2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6516527504044157b75149b8837b2359` / `gga-1:blarglike:468` | a5bd7bfc56804c7a81a7468eaaf6a2ba, ff811ad183a34224ae683496e63e0afd |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f909e701e67b41c1bf4bdd9343b0f5db` / `gga-1:blarglike:472` | c5d17dce54214509a36f9ae9b7c132ee, 8f5ae791ecd14c02b9865893fac35771 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `14c02c11ff2344c7bc7e52b2964439d1` / `gga-1:blarglike:476` | 4dc1567e6ea3401ea6ee7799c3b31148, 5c5ac2cbeb3a4c60b293564fe9da1494 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0febb0b239de46df8622a3f92ed7515e` / `gga-1:blarglike:480` | 2f23cc47854c40aa91ab460c59549b87, 38e251581b024cfebce0653ba562ee07 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c4c5da890e0c4e8d86aa1e8ead44c21f` / `gga-1:blarglike:484` | a6677550c2c2416ab4eaf2521ebe1049, ad14ef127e704d35a137324a7d77c64d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `98c1e5d7033a463ebd3910129097d032` / `gga-1:blarglike:488` | e6e82986712b4dd39f1f67415ff40331, 7c1fe5cc69a44d739027f2ad9700c1ce |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6ce2655b62e642f5b484b0e517d945e2` / `gga-1:blarglike:492` | 3669c98a15f043aa9a48fbc02606f571, 5004dc7dbf864a31bf20709c12708ef2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1bed6f586b4443d29812cdaf7b5a9cea` / `gga-1:blarglike:496` | 3227ae40cbfe4cf5b2a9f35985829e22, 5658f8bff25d49d6b355699411996d4d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ff6e4749e05e4b8aa5cab552a3c5df98` / `gga-1:blarglike:500` | b33c734ca65e4cfbbba4d6ff3ffeeccc, c028858cc3774cea9e89e33d47a0d735 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `038f0601f2e44a00b17b3a371843a6dd` / `gga-1:blarglike:504` | 6a89dd26693042e8aa066ee11d94a807, acec3855788a48838c3454fd42f82778 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 4 | trace_explicit_signal | d41b4846c26f44eb9c04ac3a976170dd, 1170e39a55d441ee8578822115ade4e2, 8eab4f8f978c4ac79171ffc0411dd140, ebfbe33ac1f747cca0bc3e47d1d0dc12 |
| learning_failures | 19 | trace_explicit_signal | af5a6a84865246e19b23b77ccc463b37, 7bb28d63c3c141d088cde7f3ab5c89f5, 64692d5b18db48df9a811553e0c9f120, 0832826cb20a4acd9355946ee5b62611, d4bbd05727224cb1a8ed66347926ec6c, 287e60e528c844658aecc288639b7e0b, 3d611f6a7b3d4b179021e42d5e9ea780, 1e9ff9200ad54a9b9b3c2d1c9ab7ea92 |
| objective_misalignment | 4 | trace_explicit_signal | d41b4846c26f44eb9c04ac3a976170dd, 1170e39a55d441ee8578822115ade4e2, 8eab4f8f978c4ac79171ffc0411dd140, ebfbe33ac1f747cca0bc3e47d1d0dc12 |
| stale_guidance | 1 | trace_explicit_signal | 1b2c5db215da4de798a5a5241143add5 |

### Component failure categories

- **CPU:** ineffective_decision=90, insufficient_outcome_evidence=207
- **Tactical LLM:** insufficient_outcome_evidence=292
- **Strategic LLM:** ineffective_decision=1, insufficient_outcome_evidence=2, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 9 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 68 / 85 | 49 | 15 / 0 | 0 | 0 | 13 / 32 | 13 | complete | extraction unavailable or outside expected range=34, no_compatible_confirmed_baseline=4, unchanged_within_tolerance=49, change_met_confidence_or_repeat_threshold=15 | a7775380a41b4959969241f658a10fbd, b4d74ba4495f47a3b05214dfc39731d9, ee9c14a207c344d68825b78da6e834d1, 757eb9ab62c943e7aabbd98fd469d06d, f1e671764efa42579f0aa197fb2685fc, f03dac76992e4d8bb05ff044321c94e1, 5a763d031f5e4ba0a45d7f8b88ed5d17, 48fb5618190f4d69a8d9266bea6cb69e |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 187 | 6 | 80 | available (115) | no_positive_active_gameplay_evidence=110, two_frame_activity_or_title_transition_confirmation_not_reached=110, no_confirmed_post_dispatch_gameplay_input_interval=107, feature_frame_not_fresh_valid_or_same_episode_scene=84, current_terminal_loading_or_overlay_evidence_blocks_active=17 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 25 | 6 | 6 | 14 | 0 | 6 / 80 | 23 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=7; assessment_returned_unclear=10; not_sampled_within_assessment_budget=57.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0701_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: f3aa8f1813ca4fcbb76b459ee703c22e
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 8f33af4185994ad6b83205e2ac5d09ab, 71c96fe03e464969b42c1d397d43f22d, 5d2445fdc2a741a3b073851ce78bfedd, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 62de5e04f64845cab252787e4494b295
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 56.2s; refs: a7775380a41b4959969241f658a10fbd, ee9c14a207c344d68825b78da6e834d1, f1e671764efa42579f0aa197fb2685fc, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 30847bf537e24c909376d2777d98ec19
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: f5973e27ccb249dd8799b8e397849a2a
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: c1f512880a7a43268f6d8d8cf7f028b7, f9338475e3554db8b71471d7e156dafa
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 79fc030eba354b579c68ac4028e76f43
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 962dd91b544f472f9ecc4d517faad682, 1c1cdbb254b64bd497a21b491426ee8a, d460b76636a34106a1ace9e63336a99e, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 72e187a661b140afbcbc38390ba69b30, 6b5dd5053e9640ec90dac4b46434fc1a, a098804de8a746618c89455d830ce3c2, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 61f776d19e024e2f9cae2c3a6564969f
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 97f275731df64c60b96501e9acfcbf92
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 4380cfb8354f4efea157b4140b385227
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: ebdccc53502b41ad9e602340e55e2f74
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 35788bda35ca41598e999d98370f1e51
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 1938855d87094639a7fd2103c09bd3eb
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 980afafe0898472c95a70e774e2be506
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 52e69b219a364d6eafd9dc94e77d4d1e
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: b90eeb8d40ca428bb4a6379ea24adab6
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 03b92d6a44c441b5b363917f0bc4ee31
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 923bd4b219a34ebeac0117ca1ff38bd4
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: fa84686343d6480cb0dd7e493694033e
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: de1867b902e94ad1a2237c19de5fb1e7, 0922b3cf21124137b66446d9a9cce45a
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 4f0baecdaea041c2998fd207f1f48cb5
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b23f91ddd8174fcf9cae13a2e7c16ec5
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 0b73bb60ed474853958d7dfaefd61780
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: b57c198f1da846cfb272068fc7878441
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4942971691a143ad8f5d06282b694a27
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 242574afafe54237b7afc5df1ac9e203, c45fc6427b0045a6821312dc408cdcc4
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: bfd4a40edd4941df8c619792fc828e7f
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 13717e4bf308423a8df0d2117583441f, 6d187edeb4ce4aaa8825c56372071db5, 47beeee3162d4656aea3158d07dd450c, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: d30cb2f6f36c4fd3bd4943bb6bd29954, 99241e7614774f779d1e2c5545ef605d
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 1817bd2ac5d1459cbac766c230f176f9
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 76c385627fa94abfb9f8a45055fdc5bb
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: af2c5cf529d54de78cdaaacbcb8609e1
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 90cf80ca2aca4827a49ad1500b1821f7
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:241, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:241"; player_identity_confidence=0.12; entities=[]; refs: b8523e776f4e4ad5a5a3688a2d2d7338
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 2bad9905aeee4a89b4524a1d38fa59a2, d1471bd12bc04b43aa1bf609736fa310
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: d6fbfa06362b4bc7a2647429722e77a9
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: bfb1cb9845064c3d95690ab1f97adc7a, 8994d63a6b3f45b1b9c572ae40b30cbd
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 1aae9665089949c9bf3edc501d0659c8
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 495bed87cf6a474c82986923930c18a1
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1b6b8bbb91814915a7dcce1340a10dc0
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: d43b45cb5dd9409caa1ddf5b2f89c31b
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: aa307204ccaa48f6a924c8a574994b1f
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 86b055e13c6e4676ba0eecc9446002a4, 29d58d08532d463abfb8aece6a26aefa
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: a809beb5d7034745a4399ae9ed0570d8
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: a2d0a983c6f040ec80d14b90d3ab5744
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 3a0b349ac9734f8c911e2332d5794b29, 13ab3e6a68a34e7ea4cd15c32aca170b, 2faab5037e5e4fdfbb9402ac0681bc60, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 55de45255289464f984a95d850f59ea7
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.0; entities=[]; refs: faec50098d7148a48b0421166965a768
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 27fd13ec7dc04fa9ae0562088daecbe7
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 3b88dfd99837407f880cc18d11321f1c, e271919837174720944cd3b3d16dc539, 5a8bd253910343208fbe0324b0401443, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 7cdfe6de412f4d41a48c39f6988935db
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.0; entities=[]; refs: cf060b81bb784f5e99e32ace9b46dd42
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: a83710fbf3f6446cb5ac1c5d360e9d3e, deb252a4f5c74130a11701956fe94d9b, 8054d00ec4a946509c0cff012ef55c24, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 5.6s; refs: 46aeb1b6c54f4c35bac60c4a8dcf7799, 159eed5af2534d24a6d3ca015e9e9e86, ec95e0a849f14f20b68a63bcdc1762fd, +4 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 5fd73d0fc8dd4a02bb618fd88613361a
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.33, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.33; entities=[]; refs: 059621e87016422c80215485bbb7d93b
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 95d5bf7caa7d41619eb3acc7d06bfa75
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.33, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.33; entities=[]; refs: 7d1952741e65495ea7f1fa07fa06d47c
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 297e5c66777d446d9484a0b0678c3e7b
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 476352b6e1764305b457cf48c4215fc6
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 992e2877fa054848af27d40cd3503c15
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 94a2d3b1537f422e88bef05aed964e07
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: c1899b14f0d44bb7a8927f2f334b9cf6
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: ba498c3f2c1848d8a33e449cabda493c
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 1b70c104a64e45118768af2183676484
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 67eaa6369da146428c09d9e6154068b0
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: cf08e7d2d01846da960ebf398a080b10
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: c5f1f426094b402ba17fe99508aff60f
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 122f282e8f7e49b6ad65f76ed04d0d0c
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 02acf39126104103929fbc86b4a3e73f
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 48c448e508714e09ae8459d67f4198a7
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 2623479377e540d8a0e982e4a5fb9817
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 13eece284e8a497db9c176652faa76d7
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: b694674817144c2f8f2e78eb453e4ea1
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: c492e96beb0a4d478d29c53ab15caaae
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 8150c4aaa38e4d8e92269853d2309721
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 09a15305c9934ac88544a5cfd370506f
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: d7f7917f37b7425b9b333a3deb40c9db
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 1ddfda6697c64cd69c3e53e110bb0ed5
- **5.80s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:116; reason="verified_lifecycle_transition_completed_entry_objective"; refs: ab4c664c0f5344d084663bca4bbcc63f
- **5.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:116; expected_effect="produce the documented effect of ArrowUp"; refs: a96349503f0f47ec8339172777885ef8
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: eea20d2acdaf4885805a35cbb8364c1d
- **6.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:120; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 8.2s; refs: a469b406f60246e5bbfe967f0386731f, 33ce812db2034af6b528d05e4cd8324a, 495dca4afb134cf6835573b53104354d, +9 trace refs
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: f0cd552920ef4a7391e220d35b73d678
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 4600867f2ea3451cbe70efb3ada96565
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: b260f4b6ac514e159ebc4993844ae8ab
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 6ae7464c86df4c44be6b37fa848eed25
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 4dbe54ed99ff435ab4d0b57ff80357f7
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: ba7d11543c89405a96581f5bfaf9e86d
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 34ef52a0c4bf48bf827d3c620a4cb579
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: e994bbfb61594bc0b2c3d1286cc6d815
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 5cafc508d42d4e6fbeb61ebefd02823d
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: e1172cbedbbb4e5c8662071dd9a3f607
- **7.33s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; score is floor number multiplied by nutrients gathered.',; obs=gga-1:blarglike:8; reason="The screenshot is the title screen, so the immediate objective is to begin; the primary objective remains the documente; refs: a54eb2b488144b6c9e7e3a3831a5c02b
- **7.33s | G1** Objective validated: Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: dfbb9a0728254e66948503a927ddad73
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 039cfb318c48490a8fecc07c0d60c717
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 2dbe3d24e6244c94953abe5c0680feb0
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: ec9cc26de59e439b8e9c68138b8b1868
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 6727ae6fe917458aa572d412b80445fc
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: a47bc6ddfc454596ac1ac7d2f41ff2a6
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 94ec400e58f64878a4b5b3ca5042a0c0
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: a16592d118444ed3b3274b8acea63120
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: de52c25780d94b3f8380d0e34c8a05b7, bcd676322d194c8897bf711a8c410e77
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 1a5ab31f5df54a4fb99f8b120ecf7262
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 385422e5b843457d9b35ff1909dce676
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 13.6s; refs: dc37aef48bef410f8c1670236e563e03, 83e15c92606e4cb3baf416d92da1ae3c, d1cc0447d21c48fc88f833caace6c95a, +24 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 6f8c90bafd484f0a91092a048d5e3b6a
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.6s; refs: 797b7e4096b14ccc818b1583a8363bfd, 9d534b64f5ef4a799275bc3e2af7547f, 789a8e2f13f34699ab03e43f35f96d9e, +24 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: c9ade26beca34bf295503d6f5a577a63
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: b371f83dc5dd4b4a8b9dad791fa2a4c9
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e1ad8338aa084e2bbf563b6daad339b3
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 26 times through 13.6s; refs: 80d3855d0d8f4713bf72d22b508c8f99, 308fb24225b34ac59fe425973d2a7686, 83272a0e5e9a45c893e17b204cf1016d, +23 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: def24765f852484d9d6f9109eb1adf33
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: cec4c77722814892838e15a1ab2dcea0
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: a6c269173a7d4e9dad27edda12a9490e
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: be6d5684bb994096b3f3f11776ce2286
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: e45f9e4895f34e4ea713964447ebc7e0
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 547b2ed208d1459395f0d1da4d39dfef
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 5783a8d595e64a4c8280608c9401e214
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 9b2c40227718418b92e70bb09567d8ba
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 6c11fa871e9242df83f5369d630e3824
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 0c6b3a1dbc664dd486c5c6843d1f1408
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 939594dcc13643199d20da96d71eec9c
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 1d4d1a5e963f4bc3b2d280201edd27d7
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 3f59560419564b96a09c86a8c6c4e875
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: c60708d322e349239ce745d3e3f49a4f
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 7186f9d6d9534c459ebceee0aaea4baa
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 22068a330af141ca93fae2352ccf1d26
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 6d1f7fa6b9db42209d504eebe7a15e8c
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 39e164b9b720487a82c3d3f52f78396d
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 77176b277e724183a4bab8f9cb416e55
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 3344abc258424923b242fdaa0de8517c
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 4bd7c03353394b8aabd6d672bf5f9c62
- **10.82s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 257 times through 79.36995349801145s; refs: 9868217a2527429ba0386cdc8eea5df9, 65eaa107946f4fd19b0255d718947291, db153d96d6804530a9cf59e22a981b20, +254 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 9a032ed8ae8a4278ab77092094ae2dc7
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 0013304360de46cf85dee1027b5c9185
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 9f865b8c7d874498a1175d8bbb1e26e4
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 85156ec1c0cc47d9a683262480a41878
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: ed88f3ba4536437a82643db6d68a1bc4
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: cbfdafc571934be7ac208f23b45defe8
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: a73dd1a27e714297904403f3e1ad123b
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: d6a5c2895fd34af197c69c8f5d81f982
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: b4b32f4372874e7a8d2fa66cca9c9f17
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: b684ee62f74642199e57cd236c77e509
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 320b53397abb4f7289a78f6e06f5af51
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: caf39075a01a4fc9a0b4b1738ea4fb2b
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 305c660c0a9846f3b37e3598baef1428
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: bcf0936b64784bfb8122bbc47a891b12
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: b54714a941d340318aafb64d64d639e2
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e5f70864e62f4276a54c1bd7365dffa6
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: fefe51c26c2f42af8183df8fbf1646be
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: f5142442aee049e6bbd8d1e7cc1ce599
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 7f66880a1fd44619aabe7301aa091f97
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: dcf084219faf419198f643f4762a9e79
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 2d0303b2a5ad4f688ad96089f3167b0d
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 93698a78b0b6446ca386b6f7643e9294
- **13.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:272; refs: d157c319da80440ba56db2ae871d1ca9
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 36e3a286da7c49a19a094276d9c59495
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 95c8dc0078e74896a07ced019a50ba59
- **13.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:276; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 16.4s; refs: 86509736749e432aa7cea63a141236b2, 90d83661b07a4dea900d87c8a298378b, b5bacdcd5f6d43ef8fc7624693565ca6, +11 trace refs
- **13.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowLeft"; refs: 60cb9e0a207e453eabe4bfce21ef17c5
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 1de09dd10f8148f1aa19e847833b8e9c
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 681da43a142a4f7eb0a22a8f14edbf0d
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: db41c5243d2f4ebb985d8414116bd51f
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowRight"; repeated 14 times through 16.6s; refs: 9dc1c071622e4b43999bd973b70151fa, 1837ae3192d148d4a59ff3a4abf77892, 304319193ab14974901e2206b883f6a3, +11 trace refs
- **14.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:280; state="success"; refs: 0b2341f3e8594132a4a78418ffb1c0d3
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 277efacd17db4b189e14e739793e94a3
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 3233708e2ca547f9b5490d67eb260c90
- **14.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 5eca9272238243e9943555436fee7744
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: d5b6d13f49a74642a3ae0da6468ed4b5
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.0s; refs: 8afbf8cdd3ab4ea2a30163db9721d8af, 4b5a8893184e445aa3b0c20129e19b9e, c1c93aa300bd43a1883173facfa0195b, +2 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 2bff1f6f4b584b16b51dae047d27d9c9
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3889, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:3889"; player_identity_confidence=0.37; entities=[]; refs: 1ed06cacd3074c07967091af661a89c0
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: ffb23e40c76444ce8c4fa2798169d2ed
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: b49031db373645fdaeea91af2e9e3fd2
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3947, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:3947"; player_identity_confidence=0.37; entities=[]; refs: 4eef3f276a4e40fd9cdee1669ed9cce3
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 3e49eef65c6048e29f2771bd6a1d56d5
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: a13a8a63dc56461ba01e7b38659ab13d
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4014, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:4014"; player_identity_confidence=0.37; entities=[]; refs: a92e46e651994597ba2857b236bb0fee
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 13e3c45d59054ebb943d7b62e6614ed0
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: fe46622c82bb438a886c480db08a7f62
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4098, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:4098"; player_identity_confidence=0.37; entities=[]; refs: 6965afe511914718a370fccbcf894dc9
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: dea11b755011484c9a6b17b973edea86
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 66619d327c3c45d98a5907131c386769
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4098, identity=0.37, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4098"; player_identity_confidence=0.37; entities=[]; refs: b39444c2785643c79703064889a6da6a
- **15.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 797738c19b1c43f88fd878b37f2458c0
- **15.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:304; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 16.4s; refs: 6d1c7d80bb3d4ccdbf8010c7e0c7e2a6, 99b92bffef42459cb192d1383146b117, 7b2701aec3ff4f9b94da5a16cae896d2, +4 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 5d802d2c4aaa4521a58b0ba53ef3ffcf
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: aaca050528954ae6aa0fc623c5a37891
- **15.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2d4b2e00bcc2472ea55fc791984859b5
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: b16ac55758ce4d2186c048893b8ece09
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 6072e54bc15e4f489af3cf668667bfee
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.17, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.17; entities=[]; refs: 3864a0b8061c4ef5bb2d4cba394b796d
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: ccfe48644db5450c8804048db1e0a00b
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: a8c90e58ec23458db35ef4862df29703
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.0; entities=[]; refs: 1ac5333a8a2b4920a44f98235abf3aa0
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 90755432c2154d54a159add310ced0af
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: e013968173e64a70a08510dfbc740dd7
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.0; entities=[]; refs: e66b542da10c47d8aa611f8e668c3d1e
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 44f1437935574b95b1b064ebccbe8328
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 745499b62f054c13841eb26d25304f38
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.0; entities=[]; refs: 9d7d4f3175234ac88fe13191121159b3
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; repeated 11 times through 18.2s; refs: 3d77b39cc8db4eb1b9cffc1738ad7cda, 8b53b563e0134abaa9757afe739c1723, 0e4d6d93b52443739af977de8f7b00eb, +8 trace refs
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 3721b32e1c0e42dfafdb4144f50311e0
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4368, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4368"; player_identity_confidence=0.44; entities=[]; refs: 6a115b1056d24352a05d027a6c4c66f3
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: a0a037dd66ed498d9c55b9ad481e76ad
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4208, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4208"; player_identity_confidence=0.34; entities=[]; refs: b57ea41ae826466ba6e792d803437f76
- **16.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:332; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: aceb422efecf438bb562d010b7625203
- **16.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:332; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 22.0s; refs: 2c50255014b74375a28e3f5e3d1c9a5d, dc9779ab83904ca8807966bbc3b421c4, 84e0e41b04404ed5991050ebf38aa815, +25 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 4485f042fe2143aca756808170fa7d25
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4208, identity=0.34, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4208"; player_identity_confidence=0.34; entities=[]; refs: b576312307be4e2ba383d2b9ce533013
- **16.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9ab217bc70fb4e0fbfed66ef81e79bca
- **16.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:336; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: c7538d57a2a04c55a27f49db635211bb
- **16.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:336; expected_effect="produce the documented effect of ArrowDown"; repeated 27 times through 22.0s; refs: c310a94da8524a53957a92fb1d7eac57, ea484ffee65c4011bdebc92ead38f4c0, e2d9eeeb2b404f2389f1a453e72bcc55, +24 trace refs
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 6b68d1ee78bc4b349b6251df23d89113
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4493, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4493"; player_identity_confidence=0.58; entities=[]; refs: 11c28f8b93e444e083dbfcf8f43981c7
- **17.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:340; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 26 times through 22.0s; refs: 560d96a49d9e45458cd3214513edc09c, a594af2b31924478979c43a968bfbb67, 18c784ffd37543f799d4bf7dfdc67dc1, +23 trace refs
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: ebd0ced2415a4286a715522b212cdb58
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4493, identity=0.58, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4493"; player_identity_confidence=0.58; entities=[]; refs: dd8f79af671d4f6887c9b58add5ecb1c
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: ccbe6792e9744097856c53e585b4e592
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4621, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4621"; player_identity_confidence=0.26; entities=[]; refs: ab6dc8225a244dbbab8f5b2de83ab91e
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 83b0096df2ad4375ae02d268843f7793
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.26, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.26; entities=[]; refs: ba5b17e7d6fc47e2b467351d6e839bc4
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: b3e6c726bfc84f34bbdc52e076899ae1
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.26, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.26; entities=[]; refs: 88beaa62604b485cb1ab7407f4e1044c
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 156e585cf60342019e29d36298cb8148
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: b5337dcecfe440ba8328236d0c7f8853
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: d0db04b71290403db7414eae8ce9687c
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: d73e6f027052424ab3b0fdd813d40222
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 878fc67475224b66be8e85e36c2a017b
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: e8778b27d1244e04a73e8a31be046552
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 91e47409be9e4bf19bdc459eb0eb06f4
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 89650d8bff184061852acf7ac25b2007
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 35c51a81af974198b028d765993a5203
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: f3041adf464140689a6297843f7fffea
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: a68c97960be847bda0955529d67f305e
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: cdc6df0a74674671b07d58d2188c1f90
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: afc658e2707e4c3791096b93417a32fd
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: 1c6d9e5e0abf4dfb96c19ead2ede1a8a
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: a8f66b1e788849e48aca75b3a648f67d
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4677, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4677"; player_identity_confidence=0.0; entities=[]; refs: 375d6ef5bcd1471ab344e8197d669f49
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: da9b6b64eee946e2afe5585a66bb1ad5
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 9378abe1062f47d0adb28c85e0d26ee6
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8df82169078e47fea92c2b80b7c2937a
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 82f042b674f2450a9fdd519e297ffece
- **20.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:404; repeated 6 times through 58.8s; refs: 6cfd533c36e54199b893619f9ecfed04, d63d62a2f4514d579b76b673a13642d9, cd64c3cc78e248e7baddf1b70dfd33f7, +3 trace refs
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 2620759e97044345b434f823a7ca678a
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 3156b7d698d84cd39bc8aba47376aaf8
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 2760fd8b1d8b482cb39035ef548f2ecb
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: d2951306d9da41bc9d7425f7dce83bc7
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5cf647efe0494d3babd3425eb541179d
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: caa88e082c9f42f8a12c82165bcdc410
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 728d9f8fff0d44d09a320754d2d3f9b1
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 575dfe4ff87e410180204bbb7b2f8bfd
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d3e4abb10404542b470779788fd5391
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: a248001ebbb849b08ebe8bedd6739f75
- **21.58s | G3** Tactical recommendation selected; obs=gga-1:blarglike:332; changed_cpu_decision=false; visual=unclear; refs: cb37b5df74884dd6987230c9aba994f0
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 4d4e89d364d643348376778c341a1391
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 767886f2c9a4497b9218822d4ebc788f
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d222b3dca2c84ae9a62a537138794cb0
- **21.86s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:336; repeated 53 times through 79.37335292005446s; refs: cac1851d83254aa1a1babd3bc1e30eb6, b8035657c3d54285a7020c0e833b17b0, d2bffce50f234afb91deafc3e6b2a5d7, +50 trace refs
- **22.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:440; repeated 2 times through 23.8s; refs: a0d53cbf99f64d55ae80dc136a5715db, 6ea3fd2c89c5439d9a031d10744e9a88
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 53a8209130bf48f39479f328db26cc9a
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6ece9b8739f3483a965ed82a80533f8e
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 7 times through 23.4s; refs: 6657c5e3e17d4aea8d01c22cafaec001, 257182befb194693b835fdc17c6f0e3b, 06f3b5018c534ae79f2fe10ae42ba17b, +4 trace refs
- **22.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:444; expected_effect="produce the documented effect of ArrowDown"; refs: b76cbbd393954de4a8245fd993400b2f
- **22.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:444; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 25.8s; refs: e1a13d7e19a74feb99adbe8cecc02e57, f267b6c364664af49203346d4106a95c, a7943fa6476746f981567b78f2c8f27e, +16 trace refs
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 5073cfd64e1f4cb7befa67f39eff368f
- **22.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 11f1cab2fd654ec9969de67ee1b32975
- **22.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:448; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 23.0s; refs: f848369011754647be278c4d094d5c9c, a4a33b66842040049c8d5446d2e14b5a, 5b23738676cf422aaa73b40a46a11433, +1 trace refs
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 8ab798bd9cb04cb49fd0293e42f76835
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: a8abb4a86afa4f8da3bf84884590a80b
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: c8a8f0d04275495ab280d1aeeed28c02
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aefc4c905c194582b524585ac0323167
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 896ff4d6dabd447c9319ff44522fe481
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d4df434da98446eb1fede5bda33e5e5
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: c6fffe0f79ea4b9d951feb733dc8a545
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 45be1ad280a849688940d31d477e1168
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e38b6efb9d248f691ae2086b08947b8
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: af57e1bd5edd4071bd578d33a5da709d
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d4363d226c2461c8e528278d00774ff
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.8s; refs: 69a17363cad44b00932437fe3c6de001, 81094c4489344d7690c01ce10575c1ae
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 7 times through 26.0s; refs: 57eee5b96ae34390bf37e310f0311e0d, 8ee39b1563334f0580acd19c795db9b4, 5f074eb9f2164b899d88d002b6b32364, +4 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 5c562c0861bf44ceb1fefec2a78fab8e
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9fc9bf41a12d43ccb318ac12e6afeaef
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: f196f38a8257480389f30afa188e95b9
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c179b23c2c041989f4227298c22e478
- **24.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:480; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 25.4s; refs: fccbb9a216504ebda1fef80d3d395028, e8107f8b5fcc4734ab771aa06f3ac2c6, 0b22e5b419e34fd08f6bb0cd9da24b62, +5 trace refs
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: c0e05ebc7d2f46009252a0c7b4e8e743
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 11cd4ce946d74c8faaac42d6345319ba
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 608c4da42ad5400fb6d2a80b619b9009
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 07039f0b7690427f9636ce4701a0fea8
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: b99109dd69e0497ebbd7c32c372541ca
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e93384cb87b140808c837cbc1a8efb9c
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 1cda7bee55834e0c97d1bd57139a5f6b
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 9ba2bd6bd7244b70a88095f814b1493b
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e12659533c0442bf85ee2252504c6e6a
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 58fabd28a44f41a48dce47062c170788
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 13c3ae9cd62d4ac593e824802ffed0d3
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: c1cb3385616742a0beb6157239e26084
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b75eee58c2384a29ae78c2c0c55950e3
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: e9b475ef81b14574a2e53311cbdfb562
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c44f8f030bcd432cb4e8b65a14582baf
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 25.8s; refs: eb7ceaf0249149b685eecfce6015557c, 98b44df990844538b8a7e4d3d2c7ac78
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: da908511acd342d29525b4b6d64fd2cb
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb98ff5c12d34ba28bc8e1ca85a1a7a5
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 789715d54349455b8725c67ecc044538
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 48edbc39422849fcbb3f74a48d177e1e
- **26.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:520; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 26.6s; refs: ff5ef6cda4df4fbe8d198753d29a19a2, 45c5497cb0294f4abc0eda100dddffd1, 2070c0eab32e4e9ba90f3cd2b73fe59f, +1 trace refs
- **26.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:520; state="success"; refs: e94e060268534808973e56c52c61b021
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 20372162340a422e8ef1b79f94924fe2
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 95dd3dacc83e4f4290fea8f979ef0a04
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff17d96d6446481a96b6fcf1e4155ba2
- **26.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 590a463a1c654b88aa61bc89744a8a77
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 278ceae8f2e54db0906b35efd5ac62e2
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.0s; refs: 541c7c07a1ac403fa646c943b24bf7ff, a66db9c9682d4da195ce50ac5b896dad, a4b5340800b643529829b6375e611888, +2 trace refs
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: f231249925614a938dc6663a4c8259e6
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ab1d3be6ae14f57b28ae26731e8c4e1
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: c1d690566fac45838b0c8b52254a89e9
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 808546d8797b4b25a26bb6f22e0a9961
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3b1cde028b554896a3e5e4ab8b7d7961
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: d61ea0b3e5f646de831aea368f0f724f
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 374eaae557054c998752593d94d8bf26
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b7e7aa406c64c4796077a25465eb79c
- **26.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:536; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 27.8s; refs: 6c7de22637da4ad995af00b522966d6f, 378bf5e0a0b84d24a7f1c4cb9722ebe8, 034b88de1ce345209f1f0bea2d4b2b0b, +3 trace refs
- **26.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:536; expected_effect="produce the documented effect of ArrowRight"; refs: df52b27277ad4e77b08e49a674e67e59
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; repeated 2 times through 27.0s; refs: 2eb2885f76c34dddbd63c77fc858ef2f, 6bbcfdd688ee4de8b79c113fce071434
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 4e8631815adc4ff689ea1e11196e3409
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 943f9915b7fa454e9a3035901590e84c
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: b5df63a417844a46be5e11503e8826b4
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4279, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:4279"; player_identity_confidence=0.0; entities=[]; refs: a127e7fc73df400e8bba82afc7f96be8
- **27.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: b8e9ae678ee94ba5a5d23c0564c403e7
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 31.0s; refs: 4fa414449f9c403dac16f0df2d5b6360, c439b1d0b4c843f5b884d1b9bca9b6d7, 4bae53633a714be79cf74ffe4bc54e08, +17 trace refs
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: d5291c1d0f7249ec8f20f33aa56436a8
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4279, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:4279"; player_identity_confidence=0.0; entities=[]; refs: 0132afdb0ab141279fdaa356ce4a566c
- **27.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d79d3af0f18e4416a8a712b2308100c8
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: a58d80a2b865415c8fa71027d9b27f5a
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 5988e238a59e430e99b0b8f6a6855f67
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.21, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.21; entities=[]; refs: 71bbe7b3a36b445e9acaefb88b5cd16c
- **27.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 31.2s; refs: c21a100ce5f04f23a7564aa6db8b58fa, 0896adb722724eb39c6572af10e8e36c, b5cb872b34784ee2a4c644d25b455fc1, +7 trace refs
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 85af7888b5074f13b257a1d5d42a54b6
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: a9cd1e74f6804928a40c2cfc3c41952e
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.21, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.21; entities=[]; refs: 6c7ba492b4464b8e898a338f5b01a8ef
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 4389bfa0870d42f984403616cd455281
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 5d460d4e9c794152a41ad644fe2e1e2a
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.0; entities=[]; refs: 2a934c82383b44f49bfebde4d4e38822
- **28.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:560; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 28.2s; refs: 3699e18125f54247ad9b33b0ec86bff6, a517d425c87746c0a0257e772552fde8
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 406f87ad23634c54bc57ae6d020f3bad
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: eaa023c8b02548c0a40082729a263500
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4387, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:4387"; player_identity_confidence=0.0; entities=[]; refs: e43ac1ba1ad44d01b1f88d7afa425f7a
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: ef9a69a9b9d1430588c14232bf31421a
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 4a2636d196d149a1b85e7d09c730e605
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7754, identity=0.34, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7754"; player_identity_confidence=0.34; entities=[]; refs: 9f5c0fd6354c45c8aeb5290deb633f49
- **28.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 28.6s; refs: b307f7c8f6974402b8ae8249d7a2a863, 04baf699157740adaaec2a6ba60638c4
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; repeated 10 times through 30.2s; refs: cbbef30024ef43039a2b524e8c62613d, 3d498ecdb1b14943be3b0324317ad4a3, 70be071034904e249b213678e2c0b909, +7 trace refs
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 74298563c82f4904b357a2c8c9e7e77c
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7803, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7803"; player_identity_confidence=0.0; entities=[]; refs: 68a754b2830a40f488e5e70e07f82f36
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 076264eb87c945a980e8de09e640f57c
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7839, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7839"; player_identity_confidence=0.57; entities=[]; refs: 837f985ee2774f8a8f76b0339b937da6
- **28.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:576; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 29.4s; refs: 787431983e6d4e9498a1719aac390bcb, 6f41cea536544d62a250115b54dc4e4e, d4c2d098bb2647238612f555e797294f, +1 trace refs
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 26c879c03c99438182e2509bf33d187a
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.68, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.68; entities=[]; refs: 92e3036d9b304375b84b10208ea030dd
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 871e8fbc2a4d454cb6b798f8010e6fdb
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.68, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.68; entities=[]; refs: a798bf9e5da843c8ad21e45a753c7086
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 2d415c65563e49aa9705c1f4890b501d
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: 84cd341c4c75478c984b065a7ca1f1b4
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: eee87f34289d4fdc92425e2afca46b26
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: 057e8f2e6c3141529ffa7022f57642d3
- **29.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:592; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 29.8s; refs: 0744b2da18954626a614fd518239c682, 3317f6c51ad04024b5fab9da2450dd29
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 5d67b2ab314b474eaa58fee4012405f2
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: ceaaf659d02c458b957adf5e59eac8a8
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: b7ef8cffe9e24c1d9395fd55a5f0fdfc
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: cba9f6bdbfc44cd9b7d3c75488223fef
- **30.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:600; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 30.6s; refs: f8e297cceb3a43d4a0d1b934ed77f672, 03a49e36d90942b9b71bff97fbb439dc, 9628c5d07976438f83dddc1ddfe31960, +1 trace refs
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 49d20563ccee4b13842a1171f4779dc5
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: 165a4442d9a9496b8f8b7f0469c110ba
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: ddd21a2507534dd28845f58709af9fcc
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7884, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:7884"; player_identity_confidence=0.0; entities=[]; refs: 48cc614ebb6d47888fa61bafc6e6d274
- **30.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:608; state="active"; refs: c3c7c81f7d91449eb8e17e70b72a0c2a
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 22eb91a188004dc2b9979acb7e427e7e
- **30.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:612; refs: 4f37cd6e8cf64731add9265dd4634af6
- **30.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.84; entities=[]; refs: 25ff74828c48423eaab6a74bba76cec3
- **30.69s | G6** Learning update: action_sequence; obs=gga-1:blarglike:468; outcome="repeated_stagnation"; repeated 4 times through 71.46995529707056s; refs: e2ed2b2d5601418c9902b10f0acea668, 8072abd03e31424b818c4ea49ccd4d31, 8105ff95ff4b4d3886b97e87901df863, +1 trace refs
- **30.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:616; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.0s; refs: dc2447ca1c6a413ebc1cfe95f6ba9e09, 590d1d0656c24efb99895fcaa56c8682
- **30.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:616; refs: 51228b46fcfb4290ba94d9008011d58b
- **30.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.88; entities=[]; refs: 75dc923eddcd4230a7d3931f13426332
- **31.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:620; refs: af17bcdc09034c26a85c205000e69da2
- **31.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.88; entities=[]; refs: a2cc94cf7eb643a1839885912bae1c02
- **31.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:624; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="advance the active objective"; visual=inappropriate; refs: f5e4d9123ea04f1cb004d6045712b1af
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; refs: 807c137a97bd4082b0219b557ad1ffa3
- **31.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:624; refs: 9c379d684a57403792457a811dc8a111
- **31.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.9; entities=[]; refs: 9f8ad202f7dd4c98922dd40b4b2ee6e5
- **31.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 523d0c80bd9a40bc9e2cec2d07598927
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 786da6d7207a4ecdaa2ada70dd5aa191
- **31.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 32.0s; refs: 29e7895cf4a34b8db5affdee0dc05832, 64763633a709452c968d85c6fc973c91, 0d66c8fc5c5646eca47ba7f7971d0ce5, +1 trace refs
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="follow path:region:primary:general"; refs: 6a5e072557d4464890460fdc1cecc678
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 571034de18f94d36b8e4d3f9104ed800
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: cf31ecd1dbd9417cb98fce03f5f80a06
- **31.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 48c3f060ccfa4164b03c21d23361c145
- **31.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4189a56634d64a3e864f7dcdf9580f74
- **31.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 88a3ceed39dd456391fcc363fdaa25c1
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:632; action={"params": {}, "tool": "skip"}; visual=unclear; refs: beb111e3fa1e4c33a85685a71c9773f1
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: 4b44c520f2b14707be36282f5de87d83
- **31.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: fecd899a092a497a9d617f380b85299c
- **31.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 17921ba060674218a75bf5d0a9b8734a
- **31.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 32.2s; refs: dfe8a55453ea4b10b3f01e0de6d47fc7, 2f963258865e42ed8a123a2bbff2e37f
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 32.6s; refs: ef8c6f24b750486786eec3155803045b, 2936d8fdf33c47c596ec5ffc304a88b1, 7033dcc2e2c14381a75d6ae29ee7137a, +2 trace refs
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: 6e1a0e92d2f44ae59a82161dc45d2bb7
- **31.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: be43aba7131b43e88a32e6fa30573a3f
- **32.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 3f75060f86614d70b89ef0cf3c1e0702
- **32.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:640; refs: af60128c973146cdac5e048b2c14bd06
- **32.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 64cd8650bb4a4c018f93e499c34de64c
- **32.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 139325bf355d48098971c91a0451e74a
- **32.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:644; refs: cab7993b808a4fdaa7bd672e3396c9fe
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: 993c98963a4945538bc1ac6ca8d7f8c1
- **32.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 77b62fda158f46d389bdc70c21f886db
- **32.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 8ebbc39dc58349d787593975d4b2a26d
- **32.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:648; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 32.8s; refs: f9a9771c0c7846d09894fb2924a7bc25, 62c45eb8420f46cdbc052687ec437d23, be4edc9651bc403cb4e75adc80735b99
- **32.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:648; refs: d9bfbf51879f440da1dc0a552090b42b
- **32.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 7322f5617299424dac4f8570c81763fc
- **32.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 9bfda7f07d8b4c60a78b2bd742e85954
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: 2f5f338d1f9e49188245c91f590f22c0
- **32.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: f5824ab869624a2aa212a2ea242623d2
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 33.4s; refs: f7eab068496846e08b1fc8fd623efd27, 670be3d434ca4111ae68ba8868508602, c31c1d65ac82491ba7dc02a8c0dec7f8, +1 trace refs
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 9 times through 34.4s; refs: 2d6df7349eee4175a45087537c74590a, 81c1635d731143ae94bf191624558679, fb118ed818cc4386bc502f733094883d, +6 trace refs
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: 2ca62e4fdf8a4999a2c25682e341a59b
- **32.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: de6d3a65ab644b5f9e60bbfdf4570812
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 669ac7c78bbc4fe39a90f3c3b28b87be
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: 13948cbf3d414305b5fb5b51fc28ca8a
- **33.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: da6a35949ad74aa8b5b57154614487a4
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 33.6s; refs: a9e2b11498064b0cb6cb45e323160924, 40b394e5f3814d8f911ef64f1c962a14
- **33.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:664; refs: d210b050aa0b445b96e81948f3fc11bb
- **33.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 04de938057a34ce18a462bf059ff36b5
- **33.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.90, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.9; entities=[]; refs: 3bd4c09a6ce04bbab9e19129af741276
- **33.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:672; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 0757ace2978f4c34beb364ddc21dd3e5
- **33.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:668; refs: bd61b73e0032476bbb20fbae64397503
- **33.60s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:672; refs: 403d8e8bb4b24e67ad441188bf3b5482
- **33.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:672; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 1664d5089f4c4cf9be32b5280b61241c
- **33.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:676; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 34.0s; refs: 9c6391c902a445eaae0aeb37dd48cc34, 7e8f77f40fac4e42ad4141893177b1eb
- **33.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:676; expected_effect="produce the documented effect of ArrowUp"; refs: 92621eb249654e0c8459c550c56f1a38
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: f221aea27555498c9f67a12d39bcd964
- **33.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: bcdc05fa82194afb8f96b3f6efbf5458
- **34.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:680; refs: 80443e2100db468c8125006deca3f210
- **34.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.91, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:680; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.91; entities=[]; refs: 303a2a443341474396a599b8e95396ea
- **34.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:684; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ebfc544cfe71443aa2dc8d06e6fcff97
- **34.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:684; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 34.6s; refs: 86f2ea2c8c6b4a8993a0e98f67a8a636, 8e1bb39aebfc461f88eb409a14e893a7
- **34.20s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:684; refs: 7eb8116a53b14ed1ae5b32be6f0b61da
- **34.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: ae032019cd694ad384a57bfcd758fb92
- **34.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:688; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5c662ff8ad404fe9a7ee6687a9aa80f9
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: 16e0f10f09734ca893d3863d2866f5f6
- **34.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:692; behavior="follow target:battery:primary:entity:82a1b96888:battery:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:82a1b96888:battery:1"; visual=appropriate; refs: 8a9d53d547d64d78b2e13f26c4fd3e96
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=appropriate; refs: 8b8168c3437a4fc49733127ea5dd91a5
- **34.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:692; refs: 98c57822606a467186a9d10fdf623ce1
- **34.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.92; entities=[]; refs: 3031eb2b997e41b0a34d0d336d241554
- **34.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: c4912f29af424de4a5e292559032f9a7
- **34.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: c35a54cb0101458cb00c0a840c047a86
- **34.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:696; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 1ed803ef0bf44bd5a6cd64f478eba67b
- **34.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:696; expected_effect="follow target:battery:primary:entity:82a1b96888:battery:1"; refs: 56333f9e6f99423583c404371cdfb959
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 35.0s; refs: 377da1cf4d8e4aea8c505f12d2dac184, f54a1938b9cd484b92d67b5588300291
- **34.80s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:696; refs: e4780e145ed74d6d91163740ce0b03bc
- **34.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 9ca8a0e2a9474e849a7adfe44e6935a0
- **35.00s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 46891f1cc2e94276bb2ff3adaa65ce84
- **35.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c4dd31ec6c9c4f6a824554b93383ec83
- **35.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:700; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 10 times through 36.8s; refs: a035c91663d74da4b9e93c7efcaf8c8f, b123f058d0104035a5de25a65cd2c9e3, 26799ccfb34d4058aa3798fb6c003ee4, +7 trace refs
- **35.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="produce the documented effect of ArrowUp"; refs: 2efc002421f946c093cc724a3c822a2b
- **35.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:700; refs: 753e23232c4a4a2ba9040e57edc9e58a
- **35.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 6868e8533fa64997a33f3935f6b00b78
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 74b8bdc940684221ba09462021ae37b5
- **35.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:704; refs: 4681fdb3e92c48449428cd70361c732d
- **35.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:704; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.95; entities=[]; refs: 7ad1b3287e99487ca8759a7b8d50015e
- **35.40s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fd6af0e9ea547e5b95ca85a93773b86
- **35.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:708; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 37.0s; refs: 152c1298ed6e452c92d2f4ab5b34d9a3, b1c44bf349844da9a41ea40b44e7fcae, fedb34eee4d8498999475d89a535f202, +2 trace refs
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:708; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 36.8s; refs: 105aded678594e85975f938db5397205, 8689f1aff6d74589bd6abfff62a18321, 20a783e238634f97b3bbbb13f9ad5b33, +5 trace refs
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: 9077a10b8eaa4525b7b57ca9c2621ae4
- **35.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 41d04eb20f684f1cabbc81bd1ed29314
- **35.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 851e8c1fbab34aaa9b72a0faf205fb8b
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: d7c0a78992864d96a0148bef7e3125b3
- **35.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:712; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 192735a643d7491d9a1286a7ac577d0d
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: 26d669ca8a424ed08991f849ad0de904
- **35.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:716; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 189abb3e726a463f819286e091ba16d3
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: d6fe6407e391452f8ef7c68b0ae145d6
- **36.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: f4712d15a4004603972b1e2b6e66657d
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: 765e6e70d2bc40e7854b96387cf8cc3d
- **36.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 82b33663af1a4d6091472ede66eb910e
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: c19ea877d94b432aa3a1d3cfd98c7ee6
- **36.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 5d3cad1f17c043d8bd72abe9f7347a3c
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: e3b19370a0094650b1095673d24a5bc9
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: d1d5e2d900b842db9f352b3214576b75
- **36.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 6b5e30f828214a86bf047dc9094352d6
- **37.00s | G3** CPU selected press_keys; obs=gga-1:blarglike:740; behavior="follow target:battery:primary:entity:82a1b96888:battery:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:82a1b96888:battery:2"; visual=appropriate; refs: 6e88dc5ea8344fd088af3e6a1acd307b
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=appropriate; refs: d33cb3cb5f1748edb37f6258ad4ee509
- **37.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:740; refs: b47ebdecfd0c4349b5787165e34b4a75
- **37.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.95; entities=[]; refs: b8d6f9426fb74324ab9c6d4c76608371
- **37.20s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: db77eeff85e647d4a3dea2e0e1ab585c
- **37.20s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 425c99df7f384d1e96fb384c358b33d8
- **37.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:744; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: bca4f1f6d6c4490791bb12192967d3aa
- **37.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:744; expected_effect="follow target:battery:primary:entity:82a1b96888:battery:2"; refs: 30007e65157441df88f9c4bd33053cdb
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 4e7e813262c24dd29b23fc24b7c4643b
- **37.20s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:744; refs: cdb64e882cac4140b4b5d191ab57385c
- **37.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 502fb088645e4f47be945c8a0d1503c5
- **37.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ded543bb145f4eae81fbd81ef9883335
- **37.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: c416f59c51d84080aa4fe1e1d8d20adf
- **37.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:748; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 346622f8e19e44a29c672ca4deaa9f9c
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 9aff775ecab547938a048d2e68a5861c
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: 75719dd685474b04bcd8ad4616c82fa0
- **37.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 6635ded8082d4c6fbde40398987f9253
- **37.60s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 2e97500915ff40ef9347af73bb379ef3
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 39.0s; refs: 356b17a3b5c342e88bd41c7d9ca884a4, b628102ecb6a4cbaba2ba300fb03b06f, a26fee29c9524475a15ed3f6e353b45c, +5 trace refs
- **37.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 38.4s; refs: d1173ebe014446bda8aaf881a6cc6819, ec21e4f1a451431ab52a724bc9083c03, 2866e861d5124a4299af562e0dbba6d2
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 38.0s; refs: 82c22927d054465e98d1a851ef73583c, 5167bb99ae0c4e56b4012a5c882f24b7, 724c53d699c04b92b81fb06b69427651
- **37.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:752; refs: b07822b669934c6fb28faff12d161e2e
- **37.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:752; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.96; entities=[]; refs: 801c614999134253bfd944806da4f3ff
- **37.80s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5e323db9db2c49c08cc9196a0da7a931
- **37.80s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:756; refs: 71547eb4ad1a43c3819edf4400ea4ce4
- **37.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: b26f92ad23454e69adbad4abe3194c4a
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: 80c8e71ba8964af4a1a97a23f38edc88
- **38.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 5c22e10f13fa4668aab4fbe50f6f096d
- **38.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:764; state="success"; refs: 775ea4c190eb470c93537324e636841e
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 7b3a8cf989f94574a8ba3ea136044e2b
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: 997da91dfc3e421e8cc8ae638fb67f2c
- **38.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b384d4b17b524ff2ba8ca6dd47e7ea6f
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: da2cc198c8a5479cac752fbaf951d2e5
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.2s; refs: 51b91eac611045fa81f133114a8114fe, ac5ca3829a3445a98ce6dca4aa2c1039, e69314feb9654616a1f93c3da7bf3147, +2 trace refs
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: e42c88abe0194cada19ffd515980c311
- **38.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 92598fef287d49b399a1d5e4f8d89087
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: a517330f3ac84060a3980e6165244a06
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: 7d4990b6ee7c4c54a12af4ae1900ab35
- **38.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 08d94e36a9f849a7a66c38be1306677b
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 8586930ba2b140debe3356bf3c1997a8
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: a647d0aa9f5144219416f3c309915179
- **38.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 173c6aabed7849a58edd016f16e9fa33
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; repeated 2 times through 39.2s; refs: 1f1e0b19669546aa80b13eb18e9fe2aa, a73ea414aa874b9f88d456e2325a7e5c
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: 214107e27c8c4f4ebb0e239c1d956f63
- **39.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.0; entities=[]; refs: 2d0d4be4a15749e7aa242fadcc9a214b
- **39.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:784; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 44.4s; refs: 2743be079e324345992a953f6121c780, 4ca64745cc1b498598cdabfb411316e9, 4dc636aa130f4b37b12d9ff8fc9d7f85, +24 trace refs
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowUp"; refs: ba57ff9d915e47b3ad3733a5c045e548
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: 96eb7557a6f54b3da508a905877b2cfe
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7669, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:7669"; player_identity_confidence=0.0; entities=[]; refs: 3166d7077fcd4252a0e00d69526a17c9
- **39.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: 9d5b94d83da14ceea0339a180673222f
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 44.4s; refs: d7f8ae0357f94ad6a1025426e75b7d76, 48274ad17c4949a68102349814b716e6, 6251c92ee47746f2b498ab4315d8e328, +23 trace refs
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: be16b2bf188a491e92cb369a2f283db1
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7711, identity=0.06, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:7711"; player_identity_confidence=0.06; entities=[]; refs: fb9e49cf598745b29078e84e56cfd672
- **39.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: bd519924e32b4d189909dcc478b6719e
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: a15761354a88479aa52c30e7b3720eba
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: 07baf674540440b3b289e444557151af
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7711, identity=0.06, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:7711"; player_identity_confidence=0.06; entities=[]; refs: 3fd625ab090c49cc9a1fae3713263397
- **39.72s | G2** Entity state changed: player appeared; state="appeared"; refs: 8d4fcb62726649fa9ca8db2b63883940
- **39.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:796; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 44.2s; refs: 56ac733ce4a842bb99e9e9540210dc27, 4a7a76c34076431cabcaf69b3645661a, 0a028f95926743549aa1aa317a1ad1d2, +9 trace refs
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 51064aabc30d4eb283ff6dc7eaf424fa
- **39.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:796; refs: 9ac901eefdec4dd5a2d503c2ce649ba3
- **39.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.96, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:796; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.96; entities=[]; refs: 1528379820f8430ea64b65571378f579
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 27a54892b30845a9896da1a78c69ff12
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: fc3c8361a3d743f0a70ed72040f6019a
- **40.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:1, identity=0.96, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:800; player_track_id="entity:755350bae8:robot:1"; player_identity_confidence=0.96; entities=[]; refs: 74c48feac6214a6fb148209d5cacbe99
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 1ad3c7559eb04d9cb6608959e879bdee
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: 1dc4e62e13ad4452b505acaa94da4507
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.26, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.26; entities=[]; refs: 76cb25f131df47a3b2bbfc6fa81c35d2
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; repeated 11 times through 42.4s; refs: 1e80ca73f39248d195cffce92119a7e6, 77a66f6b73324145b163684e96dc06f5, 67b1de52ff2143f09b28e21cca959e15, +8 trace refs
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: d511b0bf839949bd83edfe600d0cbfb5
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.26, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.26; entities=[]; refs: ab28e8e90cc149669c91f16a283feded
- **40.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: a130e980d89342399305f039cba3cab1
- **40.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: a4ae1fc996414a6bb34b9be803417d01
- **40.54s | G2** Entity state changed: resource appeared; state="appeared"; refs: 12c39caa034d4da1b7e7a2b638db5677
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: eecd759e415e4caeabac2eb3026f5f83
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.0; entities=[]; refs: ec2c2581ba1b47acb526b91056ef815e
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 84d51f0555b54348910cb7583a783dba
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.0; entities=[]; refs: e46ed54f3bf44d6c880d21e78cea2bbf
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: 07e75a855cfd410fbc83cf1fc027c70b
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.0; entities=[]; refs: 6d66462c4a0a4f4bb38a43de40ff4537
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: 3159b5fac24a4a7f9f6adf3eeb3b3a70
- **41.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.0; entities=[]; refs: 10babca550294491b98579c03a03c724
- **41.36s | G2** Entity state changed: resource moved; state="moved"; refs: 9941eb195e514173b22e0f7cb4134d07
- **41.36s | G2** Entity state changed: resource moved; state="moved"; refs: 60e0e3746c4f4a6b8a2d7f9ca7f1c00d
- **41.36s | G2** Entity state changed: resource moved; state="moved"; refs: 552e92c2a0274a2287f1ab2932ccc625
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: b13debb0692c4b97bdb51a41693dd3cb
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11178, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:11178"; player_identity_confidence=0.0; entities=[]; refs: 726e703eaf724c7ca2276f1151fcd62f
- **41.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:832; refs: 6c557ad4195d4e9aac87be5fc935edb6
- **41.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.8; entities=[]; refs: ee0a677ad78d4030ba1d30ad7aa5c3e0
- **41.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:836; refs: 32c0491518504d82a0dd925f0a41e93b
- **41.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.84; entities=[]; refs: b92e1fc340f74ae2874c1227da1583a9
- **41.90s | G2** Entity state changed: resource appeared; state="appeared"; refs: 31f15601893141f68253eceaec578939
- **41.90s | G2** Entity state changed: resource missing; state="missing"; refs: fcdde44634974fd0adb6345d3f86fcde
- **42.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:840; refs: 9f1c063a7f744200af3ae0b5d80342cf
- **42.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.86; entities=[]; refs: 5a86724d747941c3bd66f9ebc4cdb602
- **42.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:844; refs: 757e51ea9cef4e5c98a040f18fa6c72f
- **42.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: d627d5f0934f45d5bfb73ebde769c465
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 7a0226d31ee7445fa0fbf7a11aca7308
- **42.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: 097fac3298fd47279100ce1ec67ad67c
- **42.45s | G2** Entity state changed: player moved; state="moved"; refs: 983545b395b74dd3be3bd274f245251d
- **42.45s | G2** Entity state changed: resource appeared; state="appeared"; refs: ad66f1ddd38740c9be7e85da40c15b79
- **42.45s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3ccd2ab2a5e2470ea418277a8b0fd14e
- **42.45s | G2** Entity state changed: resource appeared; state="appeared"; refs: 99f57464bc0c45818edad7f0e21c2755
- **42.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:852; state="active"; refs: b9c3c2e95b224c7d95ce54407fd20a0b
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: af2fba26d6d64ad29b9ecea3e9a57377
- **42.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 99be425496c245d0ac8e92049113eb51
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 3b5924de63024f6d8b50187e58db88a7
- **42.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: a227713ff63242ba8ed91faeb998f22b
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: 9a2bb3c34c7247c49992a93be8c6865d
- **43.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: f9aaad91062141bfb0efd668100c2d6f
- **43.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:864; refs: 9dfdf2bb0e1249f484ed24ea76763791
- **43.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: eff5471871164677b5694b24106df214
- **43.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:868; refs: 803c21ecd42c47988a01a1600333e110
- **43.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: 4ce9425121084b919aa862493ff8b5b5
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: 4665c7893a0848a997e5dcab79f949b3
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: 8e0902fc64f14a909316539f106df244
- **43.52s | G2** Entity state changed: resource moved; state="moved"; refs: c8a55d68cea241938cdd2491cc1422c7
- **43.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:872; refs: bbcb47bffcf943849d72f100e3e180ae
- **43.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 0d59aa4775f1408eaa0365986f70a395
- **43.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:876; refs: 29ed22327c0b4000adbcccc1bf7b3ed1
- **43.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: f75f7a77b6b34c53898453a7f8bce54e
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 034ea61090f44301a5fc7e65a6220437
- **44.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: b8abcc0e64844ac2bd9a45e8478809d2
- **44.07s | G2** Entity state changed: resource moved; state="moved"; refs: 972f7b15192943a8ba83270dd1fa466f
- **44.07s | G2** Entity state changed: resource moved; state="moved"; refs: 4d2d12ee4aba44faa44173e5eed3c49b
- **44.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:884; refs: 0b92eed7bac04b84aba1a00a1fa379df
- **44.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:888; repeated 2 times through 46.4s; refs: f18e214d9f3b4bcfbeae5576cbe9cb18, 0341da3338d34e4abab37db1513955f0
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: e023620060e04f2fa9cb250590fccb67
- **44.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:892; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 44.8s; refs: 55e7a1eac66b4ffbb8234cc8ee47d667, d06047f1bea644009b70d27dfe88c93d
- **44.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:892; expected_effect="produce the documented effect of ArrowLeft"; refs: f070b15a60c24da5844ffa3f74524de5
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:892; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 44.8s; refs: 9f00ae27bb614b898d91b1a604e970e2, 917af99eb8564659a4fd1ebe89787903
- **44.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:892; refs: d26f499dd6c842c8b3ffe02c09383b8b
- **44.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 1ab1ecb6eb404d1ba26b24c65d59e65d
- **44.62s | G2** Entity state changed: player moved; state="moved"; refs: aa0cd7fad0704d7cacca7fc48ac4755a
- **44.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 16f27ffdf4594275aab656b6849d929a
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: ac224f110f724e38855ecb42255ed757
- **44.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 1775498d47834f718872973e67b54123
- **44.87s | G2** Entity state changed: resource moved; state="moved"; refs: 7cae51e120b747f2bfea6b3cd0c3cdf0
- **44.87s | G2** Entity state changed: resource moved; state="moved"; refs: 447b8429754546be8b065a3d0f9c3a08
- **45.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:900; behavior="follow target:flower:primary:entity:32055dccfe:flower:9"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:32055dccfe:flower:9"; visual=appropriate; refs: 370c651d83c44dadbcb70c937b262907
- **45.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="produce the documented effect of ArrowUp"; refs: 6483586e8a32472fa3a3c009dcd735f4
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=appropriate; refs: 7a16356f8fae4ce5a80b46af11cc5709
- **45.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:900; refs: 3d6e24f09d4040cc88a5275cba7bd3de
- **45.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: 8201bda0dc7b4842982290d3f7ace940
- **45.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:904; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 14e3d323557643ccbd840db615477fe0
- **45.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="follow target:flower:primary:entity:32055dccfe:flower:9"; refs: 6ce569af7bf3498e8bf9f190f28b8cf5
- **45.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:904; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: c4f61d36f6c345d1af03b942cab00e88
- **45.20s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:904; refs: d0a437c3d975464c94b781bf3176f590
- **45.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 53476caff6974e37a51fde9f02918347
- **45.40s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: 39525e39756c4bfa9449fdb74719ae26
- **45.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 46.8s; refs: 865c34e926554aa89db3e4ccae5b84a9, f2c54bd9044d4908911e98815d475d78, a82336c776b54ad68842535be892c9cf, +5 trace refs
- **45.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:908; expected_effect="produce the documented effect of ArrowDown"; refs: 45e540236aeb4fa287b91616a5682363
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:908; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 49.6s; refs: 9c99406cbac74682bff1e463b37eb838, 2b41430e85834271804f75b042abcca9, d0e2ca273e864ef0a51c149d43f612e8, +19 trace refs
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: bdaac53740844672810978d7eb64be55
- **45.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: a619ea1658c34a8c9971d4eeb8666478
- **45.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: fc68f3a997814e3489ea647357f95ff8
- **45.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:912; refs: d91219c1dfcf4a3f9a19ae9b6ddf8c8a
- **45.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: c2e0664e3795409a9a3509a34cc9e349
- **45.69s | G2** Entity state changed: player missing; state="missing"; refs: d0275c5815d74730b6135b5f31cbfc53
- **45.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:916; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 49.8s; refs: caa93f3fa4c3438bacb3053ff11a11c4, 1b4f1b4b9f1043fabecfd1f62dc8768d, e8501bfffe9447ffbe5a4856415eb243, +8 trace refs
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: f2fe3391b06c4cc8bfd095927118ba27
- **45.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 1f3985a4a02e4875919b8c774b83ad73
- **45.97s | G2** Entity state changed: resource moved; state="moved"; refs: 5861860c7a82407a8efadd43b2c0ae6f
- **45.97s | G2** Entity state changed: resource moved; state="moved"; refs: 359024bf3e2f48749cf99eef1011c376
- **45.97s | G2** Entity state changed: resource moved; state="moved"; refs: 520a09185b574e32a250be0d20861913
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: 2163885706d340f29d0378ca45804ac1
- **46.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:924; refs: cd0db3346ecd4875a9962f51456b814f
- **46.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: 0576058c57414954b0f15a17a01fe489
- **46.23s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d9fd8f24aff74a31aeec5184f8a2c811
- **46.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:928; refs: 838c3a2ee58d4fcc82fd9019508f10ce
- **46.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: ea36ed9dd29d4c568a11b3db6c38f329
- **46.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:932; refs: 44181d40bd5b4803be15b15d80ac8b8c
- **46.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 73b20518f4c0484fa17750996952a173
- **46.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:936; refs: a8fc05d63aa74331a0eaab64b59d9844
- **46.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:936; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.88; entities=[]; refs: 2163f5e26dbf4cc8b88114562ae17bd7
- **47.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:940; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9799528dca1d4a84b58aa9ac451b8250
- **47.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:940; refs: 55788e2b91474d5b9c796dadbf75f941
- **47.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: e5983e9c55414073b130785c2d15e8a0
- **47.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:944; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 2885a887d52e4f08b2931ecaff0ce346
- **47.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:944; refs: cc53032321204ab0859634b7583d2ac6
- **47.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 0aab57d1717240cf8d29eca204db2c60
- **47.30s | G2** Entity state changed: player moved; state="moved"; refs: c99b2324cc1a4c5eac0598a0d2858fe6
- **47.30s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2096e91cf30d4238a7e5f760d120cab5
- **47.30s | G2** Entity state changed: resource moved; state="moved"; refs: 22e7a1a2d3e44f13b6d20dad88acb923
- **47.30s | G2** Entity state changed: resource missing; state="missing"; refs: c9ae174edad34eb392bb7802177ab261
- **47.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 12 times through 49.6s; refs: 1aca199c2af5460397cb433394f2f247, 4f8420533ad6403583d693171a489d13, 9250d9366f9c488ca715c13c99471ff9, +9 trace refs
- **47.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:948; refs: 32d0ba393c334df78e9a0ba0f183f4fd
- **47.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 41c494ae9a944422822505139285851a
- **47.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:952; refs: 87649849e1d54df092e3683351fd5f99
- **47.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 07d773de7888431b8317be75d995f4b0
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: dab6b94935d048eabc3f8af234840020
- **47.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: c58f73e9c84a4379bef65226c0c868b7
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: 01ef45a9f2ff4fbe8c9ca0fed298bf7a
- **48.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 0d9a8ad94e8f471f9342a613426348c4
- **48.10s | G2** Entity state changed: player missing; state="missing"; refs: 1d012cc979744fbc9bcf21e6e8c9a788
- **48.10s | G2** Entity state changed: resource moved; state="moved"; refs: 6287519271964c4db9cc445981b9cb38
- **48.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:964; refs: 5ae4b82122804086a9fa6555e4042aed
- **48.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.9; entities=[]; refs: 8cb227dfcaf844518ae45efbd68830aa
- **48.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:968; refs: a5d0ed23c5e145a78db409f510be1261
- **48.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: f7add39a4f7f46ac95d1e966542ed387
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: 94dccd590810410ea9080b97448d75f6
- **48.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 9f2a26aeee3d4069bae587359c6495a5
- **48.64s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0327547ad11649d487221c7f116590a0
- **48.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:976; refs: b4a42d6a25fd424f86792be633f51e51
- **49.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:980; refs: e0ae020adddc4ab0af19f1454d23b5fa
- **49.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 43be6aa3a1e2464198c66dd6a7ccded1
- **49.18s | G2** Entity state changed: resource moved; state="moved"; refs: 1436b4ad690a4e139d7422c5e2faaea4
- **49.18s | G2** Entity state changed: resource moved; state="moved"; refs: 16c0f0fbc8304e87ac12c674c465e684
- **49.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:984; refs: 1ab2defe80cd47189dcea68a76f35c78
- **49.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 1da26064b7c24e70933edea1ee119e7c
- **49.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:988; refs: ea88afeb9d8d402e9f540115e17ee035
- **49.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 1fbf298a62af4629b7b9c9aed94ba01d
- **49.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:992; refs: dab99bb41c1e4fe7947c23d4ad6bb094
- **49.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: e6238d138f224359b29edcea51ad8fa3
- **49.73s | G2** Entity state changed: resource appeared; state="appeared"; refs: fc37be06392c4906b761810ae17f579b
- **49.73s | G2** Entity state changed: resource moved; state="moved"; refs: 7c4c1e28891041808d1a7d054745a52d
- **49.73s | G2** Entity state changed: resource moved; state="moved"; refs: 7be8c3aa7b0c4bf1aa64c4b45c0ddf5e
- **49.73s | G2** Entity state changed: resource missing; state="missing"; refs: c09df14c176a41df97ac0efe4a2f1c45
- **49.80s | G3** CPU selected press_keys; obs=gga-1:blarglike:996; behavior="follow target:flower:primary:entity:32055dccfe:flower:10"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:32055dccfe:flower:10"; visual=inappropriate; refs: b53570beff094255858723745941ac68
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowRight", "ArrowDown"]}, {"buttons": [], "duratio; visual=inappropriate; refs: 43becda6e5384a8ea3e11d0bd879152b
- **49.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:996; refs: f993e23ef1fa44c9b98ad896650d35e8
- **49.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.90, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.9; entities=[]; refs: b5bc3c017a344456b4a56ed1e0af7b71
- **50.00s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 6d6fceba83cc4aba95d2c64ca646ee8d
- **50.00s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 4bf9c444aefb465e863d1e56139a607c
- **50.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1000; behavior="navigate down"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: b69ae49f3a6e44cb908b9c1a7903c85a
- **50.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="follow target:flower:primary:entity:32055dccfe:flower:10"; refs: 27bc190d7e634b308c1babe50f7d40e5
- **50.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1000; refs: 2a18914ffce14c5baf6e571d5a749a5f
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1000; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 50.2s; refs: b00ce0079e36413f9a6be7a7517eeffb, 3f0dfb1f8851402a99e3540e8d78ad67
- **50.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:1000; refs: 5ef7347c38ca4a878f74e36dd62269b5
- **50.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1000; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 0662c4e09d9f4929a46c28f72ced5115
- **50.20s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowDown"}; refs: 4d5306cb02ac438681f2ba290db57253
- **50.20s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9b64659448564e489ea048be9748e367
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 25 times through 55.0s; refs: 96db6567b3274fc391f90e93bc579a73, ee5b7a3cbf084c1d876ed7478389e1f4, f01ada43fe5444b78e9ef8c0a0ca06ca, +22 trace refs
- **50.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowDown"; refs: 8af42fa8b27643f2ace7cf4815d3f397
- **50.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1004; refs: fd13aaf5a40840cf9c86e06defe4aa95
- **50.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 5dcf98b3732e44a9972cec8df1406f33
- **50.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1008; state="success"; refs: 99501cb05d324e34a01d4f21c1b3177f
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 9be7017bcc014ad5a220459ea5c19b34
- **50.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1008; refs: d8ba687e677f444b9442eb96b32bd331
- **50.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 61b15a82ac954b149f24eeef0e0bc95a
- **50.52s | G2** Entity state changed: player moved; state="moved"; refs: 60afde1cbdfb48cfb486875f27a3a9c8
- **50.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7cf4bf1d19dd47ffbd21facfe0bec1fd
- **50.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="produce the documented effect of ArrowDown"; refs: 69d5c856eb974f11a05e7cf3fa054d73
- **50.60s | G2** Lifecycle success; obs=gga-1:blarglike:1012; state="success"; refs: 664b5b2e0be24faaa52266baa84608d5
- **50.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1012; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 51.4s; refs: c37ad66f8b7e4fd8b00762b714fee874, 80421a8afa954b7bbf91b1f5a09aaa48, a5c920f9e17142bd97a89f5ac748380b, +2 trace refs
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: d581eb5322ca4299ba2380c7f96b5c3d
- **50.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: d6def6c3f4934befb921c5adc2f7100a
- **50.80s | G2** Lifecycle success; obs=gga-1:blarglike:1016; state="success"; refs: a6b5ba6d33b24f4a8f263ea12a9cf9b5
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: c7a8506c6ffc475aa5bd45f3a5d963cc
- **50.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 57f928c48b4f4b0ab2b2c71e4572b120
- **51.00s | G2** Lifecycle success; obs=gga-1:blarglike:1020; state="success"; refs: ecd187e76e7646c082789f17e4379a6e
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: 391705b6459b464b9c829c0bfe4fc6ce
- **51.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:2, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:755350bae8:robot:2"; player_identity_confidence=0.0; entities=[]; refs: 788edfbaf3b04a5abc996590417b10fb
- **51.20s | G2** Lifecycle success; obs=gga-1:blarglike:1024; state="success"; repeated 2 times through 51.4s; refs: b04d7df2d2804fc3907fe96974bef191, 4909ddcfc3f44980a86789975f2804f6
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: c341e34169c64829a371b5c58e4dcc58
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14424, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:14424"; player_identity_confidence=0.0; entities=[]; refs: 083cb72cd36a4a9aa1fb20a8237cc5d9
- **51.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1028; expected_effect="produce the documented effect of ArrowDown"; refs: efa8a7ab2a9e49ba9a4f5d35e1451ba0
- **51.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1028; refs: e34b59e660064cef9f90fd9f5bc41d4b
- **51.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14424, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="cpu-provisional:gga-1:blarglike:14424"; player_identity_confidence=0.0; entities=[]; refs: be2394bc8677425fb7742463ad6a6719
- **51.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: 3bf436dc64c64f1ebb77d832a086c13a
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 55.0s; refs: b87bf963b6de45bc85cdc241a42f631e, f8474e2ab19c4d9fbd4488defc395e2b, caecd198511041898fddc9085b953786, +15 trace refs
- **51.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1032; refs: 105684619aa44ed6b3585c47ed44c5b8
- **51.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: 1391d4c9674741a0902e98a267a16db8
- **51.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5b30f407fcc346bc81efe7000bd0fe50
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: e9bba635861f4b0e807fc56a16ecfd3c
- **51.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1036; refs: 8e800e30e6984f61a66285a7503b43d3
- **51.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: d376d991dc81450a84be9997049aee84
- **52.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1040; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 54.8s; refs: da0b11d31cd7463298cc1bca0c2892a4, ca3994736b724baeaefd8c37f98a5159, 56fe943550264fa08b44f002d75daf1a, +5 trace refs
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; refs: 17025c608738431b9ff2630230acf743
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: e0f3abe24a4042208b8a82a0e8a37347
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: dfaee0e57a8e491994797ad399217771
- **52.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1044; state="uncertain"; refs: 770bba183c4a4dd6b8c7e897bba80179
- **52.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1044; refs: 99e4843971ff499484659a86dd59ecc7
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: d219f0c0a29b4b1b9104d43bc8a96b25
- **52.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1048; state="uncertain"; refs: b34bf79fee8746ceb0d6876e2c0ec0cb
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: c9a9eae23efd46c5b59e8c9d46ac9481
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: feb802a185ac4bec9649ddb8499bce5f
- **52.55s | G2** Entity state changed: player missing; state="missing"; refs: 6e44a9b4a8d84b958b7e3aaa174070a3
- **52.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1052; state="uncertain"; refs: 8332461208fc4bc8bae1fd12c00b0a61
- **52.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1052; refs: 1e5fd7f933e5487a8d10697863038c8a
- **52.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: 7521be2e7758466eb716375b20ce8f6b
- **52.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1056; state="uncertain"; refs: 430f8870cee9457ab8b90540ce5bf440
- **52.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1056; refs: 1dd6fc8e8efa4f59a95e8a30b33e707a
- **52.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11181, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_track_id="cpu-provisional:gga-1:blarglike:11181"; player_identity_confidence=0.0; entities=[]; refs: 81ad2c8999dc4614ae01779bc79c2e70
- **53.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1060; state="uncertain"; repeated 10 times through 54.8s; refs: 60cb98e1b7b544b7bc7f4ae8d97f64d9, ed758975afd74c788b1fed3f83c3b417, d445d738c65b4924a05c141154967d4d, +7 trace refs
- **53.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1060; refs: a5fed3943a96447b95a224d012502c5e
- **53.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.8; entities=[]; refs: 72580d3179e1496d911454984be75c25
- **53.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1064; refs: 8f5a12e6f0fa4b58ae3540936ea32c96
- **53.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1064; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.8; entities=[]; refs: 24cef79618f846dca476ce8023959a0d
- **53.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1068; refs: fdc20762eb4447bdb768fd6887447698
- **53.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.8; entities=[]; refs: 3898f5c324934834b1d3925f5142313d
- **53.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1072; refs: a921e8ca989a43a5ace06edb63e2af98
- **53.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.8; entities=[]; refs: 9d3122afe82946328b5206e938dc93cd
- **53.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1076; refs: a4b5086f6750487f8424be43b4d8831c
- **53.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.84; entities=[]; refs: 80dfcf0511fb41dd82ccc90e3512249b
- **54.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1080; refs: e8eb4540ade24e0b8b4767c3645100d4
- **54.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.88; entities=[]; refs: f385d32fa1f449d9bd1b6ce96eafc839
- **54.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1084; refs: c7709f675aa3494c8d2289a88979be12
- **54.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.90, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1084; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.9; entities=[]; refs: 4e7101926c344f758f60a9553aa91ef0
- **54.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1088; refs: c1f479b408ae4f1f8d064eacb2e6c163
- **54.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.92; entities=[]; refs: d7a6415735a844a3913b0c760eb3be44
- **54.52s | G2** Entity state changed: player appeared; state="appeared"; refs: 8a0a70ef0d724d878d65ebffcb34fe7b
- **54.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1092; refs: c1f2f36d101c4641bdfe9afe9b5dff89
- **54.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.92; entities=[]; refs: 2f109077f1a148b58d63da0e4b7bd753
- **54.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1096; refs: 6e63e6c4cc64428b8987c9ba87c5d822
- **55.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1100; state="active"; refs: 59959113ae1e4038a38858a6ae6b246a
- **55.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1100; repeated 2 times through 57.0s; refs: 8dbd87fb58c54bde93e6f48b4e5afe02, 9b7ee32de85c4a9ea33c41fa0153a52b
- **55.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1100; refs: 1bb5ce397caf4e12b62a4953c9ed552e
- **55.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 55.4s; refs: 062d8d4c0ebc4c3ba9331324a4692530, 5138b07cd2ab477583525ce9b133fc1b
- **55.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1104; expected_effect="produce the documented effect of ArrowDown"; refs: 7ce524986a264c03b5598a974f866c92
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1104; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 55.4s; refs: 32d5d71e042c4150bb021d30647e9105, 0864919953a048669a99fd367d275944
- **55.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1104; refs: b01229ad15b94bbea5022cfe42629b9d
- **55.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.92; entities=[]; refs: 67a3c5cd630d4ec299dbc0870493e4b3
- **55.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 7c947f09bb9d44a0abb0bfe7be2a1587
- **55.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1108; refs: 044e68e6bfea4e288d72fbfb113b4fe9
- **55.40s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.92, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.92; entities=[]; refs: dc157277116d4c40b8fb76229943cf05
- **55.58s | G2** Entity state changed: player missing; state="missing"; refs: bdbe8c5a196c49aca0bce3bf5320d74f
- **55.60s | G3** CPU selected press_keys; obs=gga-1:blarglike:1112; behavior="follow target:flower:primary:entity:32055dccfe:flower:12"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:32055dccfe:flower:12"; visual=inappropriate; refs: 5f6dd26f08fc49fe802a2e64030f437f
- **55.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1112; expected_effect="produce the documented effect of ArrowRight"; refs: 0a5515f03882404bb92d151e76fe5463
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1112; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=inappropriate; refs: 1af5102691ad48a690b76b9d2a024e86
- **55.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1112; refs: ffd87921f4094a2d82c742b35f669cf3
- **55.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.92, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.92; entities=[]; refs: 2ac577104dd04ef7a9615dcb86f9d135
- **55.80s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: deeacaf3b4ee4abc87cb2deccd36ee76
- **55.80s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 7737c4a8f2a14a8caa29553a71635b34
- **55.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6b32bc815aa04b4ebad0b4659539ba37
- **55.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1116; expected_effect="follow target:flower:primary:entity:32055dccfe:flower:12"; refs: 4b2ab0f9f5074d00b11f438d03724617
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1116; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 4623b286967a48f88d50f6b2f6966579
- **55.80s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:1116; refs: 1a953a54f7f7497c9573cdd126371340
- **55.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: 029e974391af408abfd2dbe52dd179f6
- **56.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: aceb30c98d9e4f96bf7a7b64f5ecc7bb
- **56.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 611dfc177e064b9aa74d63e7595d80da
- **56.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1120; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6abe81eb2f5b45cf868528e3d118f876
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {}, "tool": "skip"}; visual=unclear; refs: ae32d3db14aa497ebe075723388664b3
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: a1c81799746a4bdba52eb40631f423f1
- **56.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: 25fb04e551344020bf9bc523a4f6095c
- **56.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1fda3f391a004977910ad0c13eb5f8b5
- **56.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1124; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 56.6s; refs: 36ade903ce334552b1e0519744bf76c5, e0d2c8bcd4744d228084f8611a26c5cd
- **56.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1124; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 57.6s; refs: 54e333c94a494e3a99a4fa49033e56de, 8260cbbae7bd4a498937597278f1a2f2, 3fa08d83345e481190adc4becb250641, +1 trace refs
- **56.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1124; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 59.8s; refs: 5f972bbbcad040a4ba4d67f02b4e2e95, 19b319881f6b4d46b5d0bb2211e05324, 1c71d69cb7ad40f7b58573bd565b6ecd, +15 trace refs
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: ac1beeb8b551444da3aac6e8e9a1c02b
- **56.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: 0c75e0dfde104419b208c9e3f4377f6a
- **56.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 55942e50980b4299b34d5cf1f5cd5202
- **56.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1124; valid=true; value=5.6; refs: c7098c7de273403e9e0d347301e664a1
- **56.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 1aa3dc4e6ca74a658ae324fe9c6ac085
- **56.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 785008dc2beb498fa70000db1ccf0f8e
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 06f675274e404b2fa4e0753ac0f90cd4
- **56.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1124; valid=true; value="mission_success"; refs: cfbd91985ef44bcbba8e8f4b14166879
- **56.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1124; reward=0.0; repeated 2 times through 56.8s; refs: af5a6a84865246e19b23b77ccc463b37, 7bb28d63c3c141d088cde7f3ab5c89f5
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 1d3642bcd6e44d37884a6643ab8392bc
- **56.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1132; valid=true; value=5.6; refs: b69305d1a1d64059b9b72463ea0d8675
- **56.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: f30863f57fe240a19dd78e5d2ace42ea
- **56.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 432d9307cfa641ecabd49040c8b1859a
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: e6d44b38c4654ec39e885ab78bf2211d
- **56.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1132; valid=true; value="mission_success"; refs: d998d62eb072465fa98d8be505cb7f59
- **56.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 57.0s; refs: d7035ba296794d6bbb2b5424208d84d9, 36ab585ff26c4d8fa811ea79ecd5453a
- **56.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1136; refs: b6e9477f529e43cbb80fd5734e7c4fd8
- **56.80s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: 8ee15474c2d64cd7904c44490079a153
- **56.95s | G2** Entity state changed: player reacquired; state="reacquired"; refs: bd0957bf4ebf4a7aa8194628c41e25b1
- **56.95s | G2** Entity state changed: resource appeared; state="appeared"; refs: 61f58113d5d84b90877bf731866476a3
- **56.95s | G2** Entity state changed: resource moved; state="moved"; refs: 2fb4e6559f864fe7a074c21d4ec11b2b
- **56.95s | G2** Entity state changed: resource appeared; state="appeared"; refs: df990d7fe2d04e6d839e641088ec5878
- **56.95s | G2** Entity state changed: resource missing; state="missing"; refs: b807e995832f4a12a10781960a63ec8a
- **56.95s | G2** Entity state changed: resource missing; state="missing"; refs: 033903fc87e3492b9aabd4c65daef2f0
- **57.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1136; valid=true; value=5.4; refs: 5b7b28b418834084b4d1a0e7a3fb8e26
- **57.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 57244641d6c144fd9a8684bd292023a5
- **57.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: b9e9e7be701f42cfb69f8940a93ff42a
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: e4d023eff77a42889fae114ef6177f82
- **57.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1136; valid=true; value="mission_success"; refs: 3b5834e094cf4fb5b65378223b98273e
- **57.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1136; reward=-0.0040540540540541115; refs: 64692d5b18db48df9a811553e0c9f120
- **57.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1136; reward=0.0; refs: 0832826cb20a4acd9355946ee5b62611
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 02d53a1a883b41678c36e65ffbb3b437
- **57.00s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: 65b4c29559e84c908f48af4e80048d51
- **57.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1140; valid=true; value=5.2; refs: a5901083001a44bfb008c2a7490f070f
- **57.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: ea8eb8e4c5774533a384a16b1c36acbd
- **57.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: edc5ca6ab216445c80de4ce661cd2645
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: abd8ea9282eb4dbd845f84120fbb7178
- **57.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1140; valid=true; value="mission_success"; refs: 3c276dc74a5a4b9f8f11a7cff0501f59
- **57.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1140; reward=-0.004035874439461798; refs: d4bbd05727224cb1a8ed66347926ec6c
- **57.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1140; reward=0.0; repeated 14 times through 59.8s; refs: 287e60e528c844658aecc288639b7e0b, 3d611f6a7b3d4b179021e42d5e9ea780, 1e9ff9200ad54a9b9b3c2d1c9ab7ea92, +11 trace refs
- **57.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1144; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 57.4s; refs: 29a6b23e6aef4b12868eda6c6e0ba178, 2b80da758fd5430a8d6799f2887bd227
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 641a1bbc50fc496ba57a75195b66e9af
- **57.20s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: c603d97f80a243c4a2715539d3f96bcb
- **57.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1144; valid=true; value=5.0; refs: fa854d72b92b4dae961e81de98412688
- **57.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 50d99c3263514105bef69ef58e45550d
- **57.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: b66a05a255d241f383139f1f0c1357e2
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 779c16b6609d4dc8be4707bd16f84af8
- **57.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1144; valid=true; value="mission_success"; refs: 104b1a6cb7684138a1ccc09866b33430
- **57.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1144; reward=-0.004017857142857201; refs: ea57aa12465a48aca3ec7e6a2c3fa2d9
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: f90e1de5b37b48d799e9fbec08cc1d12
- **57.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1148; valid=true; value=4.8; refs: a9d428702bf14f21bd09306ae0dc880d
- **57.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 58708517e67e485ba8f191cff9551fab
- **57.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: f0c2065347dc469fa802a47049d44212
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 5755be8ee3bd47cf81f61fa42ed6b566
- **57.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1148; valid=true; value="mission_success"; refs: 4d1444ce164e428d8d93ae1e6f3490e5
- **57.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1148; reward=-0.004000000000000057; refs: 6aff3db5b62d4c5f82b12744e78a65ae
- **57.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1152; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 57.8s; refs: 5a0544c630e44ddda64a37c489ebaa22, 9ebb04113fba434d99e3acb0d3af00a6
- **57.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1152; repeated 2 times through 58.4s; refs: e4ae092d4a4a40f3b2ab8c76fa72280c, efc028cbabdf49e8bbf754d2809f07b6
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: a5fb2f21724841ebb9d58463d588a873
- **57.60s | G2** Spatial snapshot changed: player=entity:755350bae8:robot:3, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:755350bae8:robot:3"; player_identity_confidence=0.0; entities=[]; refs: f5ff45c01f9d4ca2b3123dfa4e3b6d1f
- **57.77s | G2** Entity state changed: resource moved; state="moved"; refs: 31d1614f59ac4080858c5396614a371c
- **57.77s | G2** Entity state changed: resource moved; state="moved"; refs: 837ef977a6fe490aa09b813d3049c7dd
- **57.77s | G2** Entity state changed: resource moved; state="moved"; refs: c5e4c1ed9b0e4c7f81c0c1f2495bdaf6
- **57.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1152; valid=true; value=4.6; refs: 4b2d19aae85247c0af94d6efe4955e33
- **57.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 8be3934b4c6a4fcdb1923592db081a52
- **57.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: cb0d4c82117640e7a0bcfd243b619354
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: c25a6e29317048398ca3d8542a20092b
- **57.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1152; valid=true; value="mission_success"; refs: 6aaf9d5d47d04768ad1d7517a8ceeb5e
- **57.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1152; reward=-0.003982300884955667; refs: 3c7f7564194840c4a6d8a38f0455f65b
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: ac245b4bac344599be4ed39925f68fe7
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 282769713c03413782af0f1cf9e5fef4
- **58.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1156; valid=true; value=4.4; refs: 77c50dce9f9340a0abc8a9a987a93301
- **58.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: a9d3e8be436c42dfa69fae31b6f63ce4
- **58.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 57904c172cac4e34bcd85347400a6dc7
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: ab015d02398e42daa1e8fe1c4c104dac
- **58.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1156; valid=true; value="mission_success"; refs: 952e71cab96a4879b388b2897efe68fe
- **58.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1156; reward=-0.003964757709251158; refs: 2e51a6edba604fb49b31b17663f799d9
- **58.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 58.2s; refs: fb3c980f434d4ad1b4c102dbedc04516, 4ad354e511ee4928be49303cc36ff760
- **58.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1160; expected_effect="produce the documented effect of ArrowRight"; refs: 2be89bafd79242c6972d295e8b76dc3b
- **58.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1160; refs: d032093e19f34baf9a97087b64969489
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: e1c51eecd0a9428d8f55c97326c6b848
- **58.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1160; valid=true; value=4.2; refs: 963f382545f14b92a961466becaa6d1d
- **58.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 3fdce0fe7b9b490498136c96bfaccd76
- **58.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: c8fcdb7313ca4e42a09edd26696bae6e
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 707fc2d8a64440b79e1e7751be588524
- **58.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1160; valid=true; value="mission_success"; refs: 6b89eae8df0c402d842f2781d0dc7889
- **58.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1160; reward=-0.003947368421052548; refs: c5f3446d4acd43a7abcfffc0380a1e74
- **58.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1164; refs: 4132a74629fc487291c9aff39a05f59a
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: a4d2f509cbcd438481e632f85fa3a01a
- **58.32s | G2** Entity state changed: player missing; state="missing"; refs: 2791e45b379248f9aecd0b708a8d6141
- **58.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1164; valid=true; value=4.0; refs: 9880a9dffe1348f5aee745d1a2e84570
- **58.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 9f100a1286b541bda75c83affed6fdad
- **58.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: b3cda2b5b6234627859480564934eba5
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: a8570156b32f4c5590bd4adbb3f5116b
- **58.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1164; valid=true; value="mission_success"; refs: 73b9d1b1d3a2418a8859d17ef665fe27
- **58.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1164; reward=-0.003930131004366869; refs: 3b0321f9c5b04a1eb5e874a58e460573
- **58.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 58.6s; refs: a1a7bff6f67746b5acada43dad9485d9, 4eca647564b142dea8428f70e695bff9
- **58.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1168; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 58.8s; refs: 9da0ba7cd695451782296cd4c43e6047, bcf97d16c55a492088dea59fb71616b9
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: ede52699d35840ec86eb0d7bc1f1e9dd
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1d205b63e6646b8a5d0256d92fce9ed
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; valid=true; value=3.8; refs: 1051b91948b84abdb9550a3aff4b6da6
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: b6b0a8f00ce94713bbb02655a9454b54
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 31633890edfe400d923e4e4fd9a47e6f
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 8fb6afefcb624935bfa389d58ae479d6
- **58.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1168; valid=true; value="mission_success"; refs: 2429dd22e3f3426aaa9787fbd0b3df72
- **58.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1168; reward=-0.003913043478260925; refs: 7ce109d43447447c940970bd5d02c9b3
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 27c7914143ca486f90717f56be9d8ff0
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c4b167d690c04caeb7c97894cbf7d65a
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; valid=true; value=3.6; refs: eb87526eeae64f47855e9f5d9d954002
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 695a248ab36e47f5991667af03c530bf
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 15b2074c77814efaac0f65eb434c4eae
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 9720eefbb3a7424292117d9b3e214adf
- **58.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1172; valid=true; value="mission_success"; refs: 84a4b882bed842f9b50fdae3ac826a61
- **58.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1172; reward=-0.003896103896103813; refs: 80c5b149628a44c3abbfcd06896bf462
- **58.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1176; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 59.0s; refs: 445ce57c54ff404b969ae483ffa358fa, b549b4e91c0f4b23a2f964d0ba55b937
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 0b30ebed79a14da98e827cb5f3852e26
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 08e1351dc60f41f5a2f3fac853080b1a
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; valid=true; value=3.4; refs: 3106e249cac0421eb84c092a077389e7
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: e2235e827baa450388b69c097d3ffd54
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 4f1be296865b4f99bb32155f9aa2c82a
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 6e0f937fc4854f29abbae553f83aba2c
- **59.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1176; valid=true; value="mission_success"; refs: e3740ab54e634f639b880a18b1a5ccff
- **59.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1176; reward=-0.0038793103448276417; refs: 8d0510d843bf497486b59f1fbcf46948
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 7d20e76d1de44980be3225eabbe928b6
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fdc92e9a32254d3f9dacc7fcae9426e0
- **59.14s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 1cf4fcd8c0cb41cebc8f727eeaf59962
- **59.14s | G2** Entity state changed: resource appeared; state="appeared"; refs: dd49a844c41a4f1cba3f0396b56e9a33
- **59.14s | G2** Entity state changed: resource moved; state="moved"; repeated 3 times through 60.99550264701247s; refs: 5caa773f92344290bc4e0611583c863b, 19d310b4220643f48bcb8cd4c544a554, aa332847b2904ffd8d543f33caba8a6e
- **59.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b2c3f6256a984710a4f68c88439f638d
- **59.14s | G2** Entity state changed: resource missing; state="missing"; refs: 90ab7dc93a9845eab750a21d06efcd46
- **59.14s | G2** Entity state changed: resource missing; state="missing"; refs: 9c84aa4306a348a7bdacff3d647174ab
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=3.2; refs: bd72e887431c44818cb66f6c0b17db6a
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 1b7559a1e9b94825963b797ecaad0ab3
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 2d9691e4cfe04eeea3749450d9ca1df9
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: f4270faffbea43ba87c1b925ff147bd5
- **59.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1180; valid=true; value="mission_success"; refs: dc64cf6ebc0043548b1923abd886ad38
- **59.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1180; reward=-0.003862660944205926; refs: e320c921c7af4dad8a87c0f1fb4e01c0
- **59.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1184; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 59.4s; refs: 3fd085115e284e89ad9b1701a256751f, e236678995184ce3a3f72deecf8f6e6f
- **59.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1184; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 59.6s; refs: 2167a88b2a7b45009c6ed50c0dd4e552, 31d9712d99e844d2b284615cae1a30f0
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: efb73a5acbee46008ef1acdb8af55ea9
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1d5beb7b455642b684cdc319249d95e3
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=3.0; refs: 860a4e227e664b0fa996e91cd06e9b9d
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 26586b556a354cb4b789215f5c933338
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 052357e3fbb24ee7bd67343f2a6c1b69
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: bd2ec8b9c78444bf8a9751d1a47bc60b
- **59.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1184; valid=true; value="mission_success"; refs: e8657458d03e4f94afb8be9efa43b61a
- **59.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1184; reward=-0.0038461538461539014; refs: e2fce1ef760a40b380ad3b3ca67819d5
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: 0e087727fb494e0f8de572e2f0386c52
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d92c3a5638254193894a4938775717f6
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=2.8; refs: fd34d1deedb14230979dc751b533e730
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 323679ddcfc6452ea2811c1583f33b01
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: eeb50e79dbcc4c168ef94ab339671568
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: b69b43f47d6b423b807650287a541c01
- **59.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1188; valid=true; value="mission_success"; refs: 675bec4ae9e941a993d99d234619790a
- **59.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1188; reward=-0.003829787234042608; refs: 03c75e31039948c49627074c97e78d73
- **59.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 59.8s; refs: e8f8767130e844dbb5bb76b11cc37b1c, ef0c529d9c284dafa02b5647e399f041
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: d7e000737d424985a0135a36a4e582f9
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7c4202d9b03442c689939ef76cbd6540
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=2.6; refs: a94b6da71b014a0f890677340f3c3344
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 0cb5f759e5b34d428a858bccd8ca2843
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 2834299fd76f475d80e6053e0d1554b5
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 475b91736bee4411a643e4504c421875
- **59.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1192; valid=true; value="mission_success"; refs: 906326c348bf4e7cb697344c94faab48
- **59.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1192; reward=-0.0038135593220338174; refs: e059954d431944f3ae7ddb3a872b842a
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: 19f1ffdfb0f549f3a397d721f7cc9a99
- **59.94s | G2** Entity state changed: player missing; state="missing"; refs: 70cb34a9c3c24869a55bf2b565484a26
- **59.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 65159848f18f4dd3afc12a727f7a9d4d
- **59.94s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 730ed6a4b2f24231a57e26831ae8872c
- **59.94s | G2** Entity state changed: resource missing; state="missing"; refs: d58b48df1a844ead858ec9f1b18ba18e
- **59.94s | G2** Entity state changed: resource missing; state="missing"; refs: 1da459f63793498fb421d788c58559ab
- **60.74s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 04ea95e691d74a05a52ddf8e7d2386ac
- **61.00s | G2** Entity state changed: resource moved; state="moved"; refs: 0780e2144d7f449793a8f649e17c602a
- **61.00s | G2** Entity state changed: resource moved; state="moved"; refs: 34ee954fe8bd47fcbde3b738ec05d950
- **61.54s | G2** Entity state changed: player moved; state="moved"; refs: 978f031cfc784cd0933870a9b77b1015
- **61.81s | G2** Entity state changed: resource moved; state="moved"; refs: c9bfb5da477949ca87139165e3ea854c
- **61.81s | G2** Entity state changed: resource moved; state="moved"; refs: 5b18b4c2b75f4e59b94795e802c020a6
- **61.81s | G2** Entity state changed: resource moved; state="moved"; refs: 4880110214384b4fae47446a77a8314a
- **62.10s | G2** Entity state changed: player missing; state="missing"; refs: 78e32198aedb45048e11d4bbc085b74c
- **62.36s | G2** Entity state changed: resource moved; state="moved"; refs: 00f410fa081848588a09c7c8f448e357
- **62.36s | G2** Entity state changed: resource moved; state="moved"; refs: 510157e0b36c42288ee9318cf6f40b66
- **62.36s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 00817dc9b46d46af98f352290a614915
- **62.36s | G2** Entity state changed: resource missing; state="missing"; refs: fb8211e101c741448a79cc8fa1bae5a4
- **62.90s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 42c517ce0fe6420bbeaead18494bd43d
- **63.17s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 63.98170978401322s; refs: 771c441b758e46ea9536602f2a95d807, cdcf965b40354160b1452d4833ca0698
- **63.17s | G2** Entity state changed: resource missing; state="missing"; refs: d8e4205e2e4c42a3af3e498f505ccee6
- **63.98s | G2** Entity state changed: player missing; state="missing"; refs: 398d6013836b4983be3d1ffb5353d1da
- **63.98s | G2** Entity state changed: resource moved; state="moved"; refs: c1bf6566157f44ee8b8b7e34a60de5e6
- **63.98s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a5f6ad9cbfea48a68738887ced57797e
- **65.05s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 7b96dccb8ee94633bfaded1c2e48677d
- **65.31s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 88a6f09f269345e6b4d5376b17b0c282
- **65.31s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5dac5ed8c38c4875ac209c6d8426f19d
- **65.31s | G2** Entity state changed: resource moved; state="moved"; refs: 27bae933baf94bfa976c5bb273c44578
- **65.31s | G2** Entity state changed: resource missing; state="missing"; refs: a9e33cc8a1dd4afa804c6f64c150b317
- **65.31s | G2** Entity state changed: resource missing; state="missing"; refs: b6aa6ed7456e457faafe386c151ddcff
- **66.15s | G2** Entity state changed: resource moved; state="moved"; refs: e651492d5c8a4473bae5b150f4d308c9
- **66.15s | G2** Entity state changed: resource moved; state="moved"; refs: a9b0218db31b498596961d3e74e3dc9c
- **66.15s | G2** Entity state changed: resource moved; state="moved"; refs: 346f44e6ac714c04a37a2c795624d07d
- **68.49s | G2** Entity state changed: player missing; state="missing"; refs: fa60adec77244682bbd425807a89f5e7
- **69.57s | G2** Entity state changed: player appeared; state="appeared"; refs: 789f4db1be2f4b78b0707ff781c4b946
- **69.84s | G2** Entity state changed: player moved; state="moved"; refs: b8309ea40dc546ff8fc150ec2d18b349
- **73.12s | G2** Entity state changed: resource appeared; state="appeared"; refs: be978b5af15d4ab1a895bfc62f4d67fd
- **73.12s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d44a7da81a0c4bb085ff994cd29ef9e8
- **73.12s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5d4827fdd26b4bbdaad3a0c508246138
- **73.12s | G2** Entity state changed: resource missing; state="missing"; refs: 1a281a5c586f4e7a94ba0b8f0c0b553a
- **73.12s | G2** Entity state changed: resource missing; state="missing"; refs: 785fcad030554c96af721b293962fb40
- **73.12s | G2** Entity state changed: resource missing; state="missing"; refs: 287bb14f596448d28061b748e70a0adf
- **74.20s | G2** Entity state changed: player missing; state="missing"; refs: 9e0de6e0823741e89d8b9837df28e79d
- **74.75s | G2** Entity state changed: resource moved; state="moved"; refs: ae5b556c2e734be4b469c2f9e69b71ca
- **74.75s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cd8aaf6f32644340be7cdfd904c9d51e
- **74.76s | G2** Entity state changed: resource moved; state="moved"; refs: 99229e205aa74d83a50d5469cd3498f7
- **74.76s | G2** Entity state changed: resource missing; state="missing"; refs: e62950afdb264112b1832691ce0ffdf2
- **75.36s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0c33d3f1a62c41d08d84a5fb8a16ef99
- **76.24s | G2** Entity state changed: player moved; state="moved"; refs: 192dfab1bc7f4fd48ecf29c14c7a9131
- **76.24s | G2** Entity state changed: resource moved; state="moved"; refs: 46f110878aa543f28da58afdd40b642d
- **76.24s | G2** Entity state changed: resource moved; state="moved"; refs: 33d681dd3f034f3f870d37e7b798791a
- **76.24s | G2** Entity state changed: resource moved; state="moved"; refs: 017da564cb244c25bd9ae2ec5242d3ac
- **76.52s | G2** Entity state changed: resource moved; state="moved"; refs: 7c504e93b0b14846bce8eebebc32846c
- **76.52s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9c3c8a8190ff4848ad4419665f97b3ef
- **76.52s | G2** Entity state changed: resource moved; state="moved"; refs: c14fbb2e6d7b46a2af02c8533cc2c313
- **76.52s | G2** Entity state changed: resource missing; state="missing"; refs: 8012a4460dbf41aeaad45f4c364d0911
- **77.39s | G2** Entity state changed: resource moved; state="moved"; refs: 9c7156f676dc48f9a0ce28f8eda35adc
- **77.39s | G2** Entity state changed: resource moved; state="moved"; refs: dcdc9243c191402e8171b661d7524998
- **79.97s | G4** Inputs released during interruption; refs: d10d023421aa426ca5d81975e0fccc62

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 16 | 1 | 9 | 1 | 5 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.61 | associated | `5f6dd26f08fc49fe802a2e64030f437f` / `gga-1:blarglike:1112` | Pre/post frames show apparent rightward player displacement after a left-and-up action toward a flower visually left and above the player; no objective counter change is visible. | cpu.dynamic_candidate_evaluation:185fef5cc3814fc89ee273e486d2f55d, cpu.action_selection:5f6dd26f08fc49fe802a2e64030f437f, behavior.lifecycle:084e8cd6fe444aa7930ced684161e817, execution_id:922e385bc09b40b2bf6d75646c53b244, gga-1:blarglike:1112, gga-1:blarglike:1116, episodes/gga-1:blarglike/screenshots/frame-000001112.jpg, episodes/gga-1:blarglike/screenshots/frame-000001116.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001112.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001116.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.94 | associated | `f5e4d9123ea04f1cb004d6045712b1af` / `gga-1:blarglike:624` | The supplied pre/post frames display the wall-collision text and the player remains beside the wall after the selected diagonal movement. | f5e4d9123ea04f1cb004d6045712b1af, e3a9d23dc8624ff8a0463dfd53d9a620, observation gga-1:blarglike:624, observation gga-1:blarglike:628, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.79 | unresolved | `8a9d53d547d64d78b2e13f26c4fd3e96` / `gga-1:blarglike:692` | The selected diagonal direction is consistent with the visible upper-left battery area, though target identity and progress are not confirmed. | 8a9d53d547d64d78b2e13f26c4fd3e96, observation gga-1:blarglike:692, observation gga-1:blarglike:696, execution 292736152d4f4cea87042ce454e147cf, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000692.jpg, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000696.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000692.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000696.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.77 | unresolved | `6e88dc5ea8344fd088af3e6a1acd307b` / `gga-1:blarglike:740` | The chosen down-left direction is plausible relative to the visible player and lower-left area; the selected battery is not individually identifiable from the screenshots. | 6e88dc5ea8344fd088af3e6a1acd307b, observation gga-1:blarglike:740, observation gga-1:blarglike:744, execution ab2ac2f3d06c47548c18ace0316a1fc7, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg |
| blarglike | cpu | appropriate | effective | 0.55 | associated | `370c651d83c44dadbcb70c937b262907` / `gga-1:blarglike:900` | The player shifts upward between frames, matching the selected action and moving toward a flower visible above; the HUD shows no nutrient increase. | cpu.dynamic_candidate_evaluation:2549b134a40b4caead305a8bb5810f77, cpu.action_selection:370c651d83c44dadbcb70c937b262907, execution_id:ccd6c2e91f074524806e3045aabce18b, gga-1:blarglike:900, gga-1:blarglike:904, episodes/gga-1:blarglike/screenshots/frame-000000900.jpg, episodes/gga-1:blarglike/screenshots/frame-000000904.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000900.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000904.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.98 | associated | `b53570beff094255858723745941ac68` / `gga-1:blarglike:996` | The pre-action screenshot explicitly shows Battery 0 and the mission-success banner; the paired post-action screenshot retains the terminal banner. | b53570beff094255858723745941ac68, observation gga-1:blarglike:996, observation gga-1:blarglike:1000, execution ef93d5ee7808409190687cda31274898, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000996.jpg, data/experiments/V10.2.45/20261209_0701/episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001000.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000996.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001000.jpg |
| blarglike | cpu | unclear | inconclusive | 0.82 | associated | `b69ae49f3a6e44cb908b9c1a7903c85a` / `gga-1:blarglike:1000` | Only a post-action image is supplied for this behavior window; success overlay and execution linkage do not establish decision appropriateness or causation. | cpu.action_selection:b69ae49f3a6e44cb908b9c1a7903c85a, input execution_id:90f8b408443a4f3096789e3adf0edcd0, gga-1:blarglike:1000, gga-1:blarglike:1004, episodes/gga-1:blarglike/screenshots/frame-000001004.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001000.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000001004.jpg |
| blarglike | cpu | unclear | ineffective | 0.67 | associated | `dc37aef48bef410f8c1670236e563e03` / `gga-1:blarglike:168` | The paired frames show no clear player displacement, but do not expose enough local geometry to judge whether left was the right control direction. | cpu.action_selection:dc37aef48bef410f8c1670236e563e03, input execution_id:4ec2f0bb7d6241cc9b87b4051e6090e9, learning.action_trial:6f8c90bafd484f0a91092a048d5e3b6a, gga-1:blarglike:168, gga-1:blarglike:172, episodes/gga-1:blarglike/screenshots/frame-000000168.jpg, episodes/gga-1:blarglike/screenshots/frame-000000172.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | unclear | ineffective | 0.61 | associated | `c7538d57a2a04c55a27f49db635211bb` / `gga-1:blarglike:336` | The frames show no obvious player movement and substantial terrain changes, preventing a reliable judgment of whether down was appropriate. | cpu.action_selection:c7538d57a2a04c55a27f49db635211bb, input execution_id:7e27068791ec4ef9a42acc02b4d7acd2, learning.action_trial:c310a94da8524a53957a92fb1d7eac57, gga-1:blarglike:336, gga-1:blarglike:340, episodes/gga-1:blarglike/screenshots/frame-000000336.jpg, episodes/gga-1:blarglike/screenshots/frame-000000340.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000336.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000340.jpg |
| blarglike | cpu | unclear | inconclusive | 0.51 | associated | `242574afafe54237b7afc5df1ac9e203` / `gga-1:blarglike:40` | The pre/post images are present, but the provided physical execution and completion events reference different execution IDs, so the images cannot establish this selected action's outcome. | cpu.action_selection:242574afafe54237bafc5df1ac9e203, action.execution_feedback:08aa266e78a0454993e8cbc8ab651b03, execution_id:cb6aa5c726184107b7909d493d1dc0fd, gga-1:blarglike:40, gga-1:blarglike:44, episodes/gga-1:blarglike/screenshots/frame-000000040.jpg, episodes/gga-1:blarglike/screenshots/frame-000000044.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |
| blarglike | cpu | unclear | ineffective | 0.6 | associated | `86b055e13c6e4676ba0eecc9446002a4` / `gga-1:blarglike:56` | The player appears nearly stationary, but no clear geometric or target evidence establishes whether up was appropriate. | cpu.action_selection:86b055e13c6e4676ba0eecc9446002a4, input execution_id:935a82476ca44171bf5fdf5e5f39de4b, learning.action_trial:4ef5edda2db744f4ae30c53ad8523f1b, gga-1:blarglike:56, gga-1:blarglike:60, episodes/gga-1:blarglike/screenshots/frame-000000056.jpg, episodes/gga-1:blarglike/screenshots/frame-000000060.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000056.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000060.jpg |
| blarglike | cpu | unclear | ineffective | 0.57 | associated | `f7eab068496846e08b1fc8fd623efd27` / `gga-1:blarglike:656` | No clear player displacement is visible, but the pair does not establish whether the upward direction was locally appropriate. | cpu.action_selection:f7eab068496846e08b1fc8fd623efd27, input execution_id:5afc2103820d4cf0b3b98a2aae598a70, learning.action_trial:abe912e38a5e440aa0bb39221be8d705, gga-1:blarglike:656, gga-1:blarglike:660, episodes/gga-1:blarglike/screenshots/frame-000000656.jpg, episodes/gga-1:blarglike/screenshots/frame-000000660.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000656.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000660.jpg |
| blarglike | cpu | unclear | ineffective | 0.54 | associated | `0757ace2978f4c34beb364ddc21dd3e5` / `gga-1:blarglike:672` | The player appears nearly stationary, but target and corridor evidence is insufficient to judge the up direction. | cpu.action_selection:0757ace2978f4c34beb364ddc21dd3e5, input execution_id:537723148d8044eea24b954465ac6519, learning.action_trial:40b394e5f3814d8f911ef64f1c962a14, gga-1:blarglike:672, gga-1:blarglike:676, episodes/gga-1:blarglike/screenshots/frame-000000672.jpg, episodes/gga-1:blarglike/screenshots/frame-000000676.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000672.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000676.jpg |
| blarglike | cpu | unclear | ineffective | 0.53 | associated | `1ed803ef0bf44bd5a6cd64f478eba67b` / `gga-1:blarglike:696` | No clear player displacement is visible, and the target/route geometry is insufficient to determine whether up was appropriate. | cpu.action_selection:1ed803ef0bf44bd5a6cd64f478eba67b, input execution_id:6e997518db3c43a8bff2171d08d71945, gga-1:blarglike:696, gga-1:blarglike:700, episodes/gga-1:blarglike/screenshots/frame-000000696.jpg, episodes/gga-1:blarglike/screenshots/frame-000000700.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000696.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000700.jpg |
| blarglike | cpu | unclear | ineffective | 0.53 | associated | `bca4f1f6d6c4490791bb12192967d3aa` / `gga-1:blarglike:744` | The player appears unchanged across the frames, but there is insufficient local route evidence to judge whether up was the appropriate action. | cpu.action_selection:bca4f1f6d6c4490791bb12192967d3aa, input execution_id:a76c69f6544d4dcfb50d00ceebe1e7b4, gga-1:blarglike:744, gga-1:blarglike:748, episodes/gga-1:blarglike/screenshots/frame-000000744.jpg, episodes/gga-1:blarglike/screenshots/frame-000000748.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg |
| blarglike | cpu | unclear | inconclusive | 0.49 | unresolved | `2743be079e324345992a953f6121c780` / `gga-1:blarglike:784` | The supplied pre-action screenshot is from observation 788 rather than the selected decision's observation 784, so it cannot support a judgment for that decision. | cpu.action_selection:2743be079e324345992a953f6121c780, input execution_id:2c1d3edf29ee48b6addedefb937edf76, observation:g​ga-1:blarglike:784, gga-1:blarglike:788, gga-1:blarglike:792, episodes/gga-1:blarglike/screenshots/frame-000000768.jpg, episodes/gga-1:blarglike/screenshots/frame-000000788.jpg, episodes/gga-1:blarglike/screenshots/frame-000000792.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000788.jpg, episodes/20261209_0701_r01_01_blarglike_blarglike/screenshots/frame-000000792.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 2, "failed": 1, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 1, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `218.8s`; investigation duration this resume: `388.188s`; cumulative investigation duration: `388.188s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1117.667s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10245-01 | failed | failed | 162.127 | 200.0 | ValueError: updated_classification.target_version 'V10.2.46' is absent from the authoritative roadmap and current benchmark version |
| V10245-02 | incomplete | incomplete | 60.272 | 200.0 |  |
| V10245-03 | complete | complete | 96.928 | 200.0 |  |
| V10245-04 | incomplete | incomplete | 68.861 | 200.0 |  |
| V10245-05 | deferred | None | N/A | N/A |  |
| V10245-06 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


