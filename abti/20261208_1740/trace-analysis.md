# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.28", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 94.92716705426574, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cce0979614124caea3b564b04fc6f2d6` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e72a50a227534d7f8ae28d804e4eebd1` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2aab02ff960a418eab5ad52f2a29578d` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3d2c4339162c476eb6f196429dea5594` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `70c70dbf8d754e5b83b92d64e3bc3357` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0609e67d11cf4868823a0f5f25e52502` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `86ced815e9d84008b5495ca02673426d` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `38cd8d928b7046b39b40352fd740d172` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c92a3e4fde348e29ff75edca37f993d` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f18f49d90c8845d28387d274fcd4e987` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bde15d3cbd5c42a9aa91a32a289ccfbe` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e5602f06a3be44e580f59ce6a43edd80` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 21, "physical_input_events": 266, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9da78f48e47547adbf98f908ce5533c0` at `20.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a1b1a35b99b4dd6a529e1da6b65b006` at `20.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `76b7b0818c8c4d8b84f1e365458f9398` at `20.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6efe66bfc2ad427da3bba4828b4994f8` at `21.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c86a91759994421283ca93ae2735e91e` at `21.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dfdaa8ed78624bceaca7f8c196015ed6` at `21.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4884e51229e3424889f0ec719167d316` at `21.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c7f713ad88cb48939abad676b0b5791f` at `21.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `60a7f2ed65a04f8db4f7d174e8991a95` at `22.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c32340ba32f14bd9b87813306dcb37d7` at `22.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b5449955d8a2494f9d53bbd620229b56` at `22.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7fd8ea35fb494e2884e607d7f1cf56bd` at `22.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1740_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.003329633740288568, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.003329633740288568, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.27"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 5851, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [18.970501580042765, 11.36855332297273, 36.35821106797084]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3217, "prompt_tokens": 67453, "total_tokens": 70670}}, "bytes_written": 19141953, "dropped": 0, "dropped_essential": 0, "events": 5789, "finalized": true, "flush_complete": true, "flush_duration_s": 9.22429608181119e-05, "instrumentation_overhead_s": 1.133753770380281, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.1920300843194127, "total_instrumentation_overhead_s": 1.133753770380281, "trace_bytes": 19141953, "trace_writer": {"bytes_written": 19141953, "dropped": 0, "dropped_essential": 0, "events": 5789, "flush_complete": true, "flush_duration_s": 9.22429608181119e-05, "instrumentation_overhead_s": 1.133753770380281, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.1920300843194127, "total_instrumentation_overhead_s": 1.133753770380281, "trace_bytes": 19141953, "write_errors": 0, "writer_busy_s": 1.03557907033246, "writer_terminated": true, "written": 5789}, "write_errors": 0, "writer_busy_s": 1.03557907033246, "writer_terminated": true, "written": 5789}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.075646, "p95_s": 0.0856, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.014059936189914267, "p95_s": 0.016654103063046932, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.109991, "p95_s": 0.1264, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7e98266eb55c43269c089fb871837834` at `79.99085547507275s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31643266801256686 s; successful requests 295/295; stage samples 1177.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.286897830834153, "p95": 0.31643266801256686}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.286897830834153, "p95": 0.31643266801256686}, "inference_s": {"count": 295, "mean": 0.06986375923300067, "p95": 0.09445047494955361}, "preprocessing_s": {"count": 295, "mean": 0.01891808935709424, "p95": 0.04818544303998351}, "queue_s": {"count": 295, "mean": 0.023090548061970938, "p95": 0.05672562099061906}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 15, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 266, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 36, "dispatched_actions": 266, "effective_actions": 267, "physical_inputs": 266, "selected_action_decisions": 267, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 18.970502, "p95_s": 36.358211}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 19.402567796059884}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.23232323232323224, "lifecycle_s": 59.39999999999999, "observed_s": 13.799999999999994}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 14, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 19.402567796059884}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1740_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 19.14990001299884, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.014219488017261028, "provisional_before_first_decision": true, "request_id": "57c3e96418034a64a8f275646ec45c57", "stage_timings_s": {"commit_s": 0.1622374369762838, "eligible_wait_s": 0.0017160209827125072, "inference_s": 18.970502, "request_preparation_s": 0.0004095009062439203, "route_to_request_created_s": 0.0007918209303170443, "scheduling_s": 0.012132178992033005, "validation_s": 0.0009537149453535676}, "validated_objective_delay_s": 19.147532515926287}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1740_r01_01_blarglike_blarglike/trace.jsonl` event `6437147b513f40c18476580df7dff261` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 41, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1740_r01_01_blarglike_blarglike", "guidance_event_id": "53aa1a5935024bdfbe1a0d0f4d2cd7b4", "guidance_request_id": "57c3e96418034a64a8f275646ec45c57", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1740_r01_01_blarglike_blarglike", "guidance_event_id": "526ffb61b82e4ff8be72b3ce3f37e9a4", "guidance_request_id": "57c3e96418034a64a8f275646ec45c57", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1740_r01_01_blarglike_blarglike", "guidance_event_id": "34df6125b6b8455bab02c89e79dc076e", "guidance_request_id": "57c3e96418034a64a8f275646ec45c57", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1740_r01_01_blarglike_blarglike", "guidance_event_id": "484dfa075e284fa5a70b4f955b470b3f", "guidance_request_id": "57c3e96418034a64a8f275646ec45c57", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1740_r01_01_blarglike_blarglike", "guidance_event_id": "fa47127272d84b86907967f81e1efb21", "guidance_request_id": "57c3e96418034a64a8f275646ec45c57", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `53aa1a5935024bdfbe1a0d0f4d2cd7b4` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `526ffb61b82e4ff8be72b3ce3f37e9a4` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `34df6125b6b8455bab02c89e79dc076e` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `484dfa075e284fa5a70b4f955b470b3f` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa47127272d84b86907967f81e1efb21` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f579775e471646b69d65121f59313950` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `90cb6d27881943ea9c40ee4050c96b84` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `14d22c7397ad4ee581a5d60c41b206d8` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27fba1adfad24125b579540c9ede0df9` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8d0eec8dbb444630be3d61cc18020bf9` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65e163f5d73a4a699ad2dd293df42b48` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3b64204e647d4d91a1a20a04855c16a8` at `17.0s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 130}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 92}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 92, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 13, "unmatched": 0}`

### V82-06 — Objective reward learning influence: INSUFFICIENT_EVIDENCE
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 0}`

### V82-07 — Objective reward duplicate prevention: INSUFFICIENT_EVIDENCE
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 0}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 223}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 92, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 64}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 303, "malformed": 0, "scene_transitions": 0, "trial_events": 303}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 222.775 | 0.008809151107160004 / 0.011304391082376242 | 297 / 0 | 261 / 36 | 0 | 0 | 261 / 0 | 266 | 0.23519815049568346 / 0.25915943703148514 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 295 | 221.275 | 0.08961633287401775 / 0.13604085601400584 | 295 / 0 | 0 / 292 | 55 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 292 (100.0%) |
| Strategic LLM | 4 | 3.0 | 22.232422 / 36.358211 | 2 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (25.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 266}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.008809151107160004 / 0.011304391082376242 | 297 / 0 | 261 / 36 | 261 / 0 | 266 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 295 | 0.08961633287401775 / 0.13604085601400584 | 295 / 0 | 0 / 292 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 292 (100.0%) |
| Strategic LLM | 4 | 22.232422 / 36.358211 | 2 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (25.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/292 | 0.0% | no attributable action-effect or objective-progress evidence (237); recommendation rejected without an execution outcome (55) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 135 | 135 | 0.0 | 0 |
| 60.0–79.99106655200012 | 0 | 0 / 1 | 0 | 0 | 1.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `a19e19514fcf4bfe9c344220abbf2bef` |
| 1.2 | 0 | 0 | 0.0 | 0 | `e88084d8102d4b39a5561af736adff04` |
| 2.2 | 1 | 1 | 0.0 | 1 | `fc064746974f47af8f64f9f08f61349a` |
| 3.2 | 1 | 1 | 0.0 | 0 | `5bb744bfc3194edcacdafcfd9f783668` |
| 4.2 | 1 | 1 | 0.0 | 0 | `392d5ab25d894e91ba7bd5ed4bcc25e9` |
| 5.2 | 1 | 1 | 0.0 | 0 | `b273b9f1ef6e49bdad176c8eb5b6743e` |
| 6.2 | 1 | 1 | 0.0 | 0 | `46c1af3deb7c411fbd78af8773c64088` |
| 7.2 | 1 | 1 | 0.0 | 0 | `82e6103eb39a4cd0b060205f701f0ec2` |
| 8.2 | 1 | 1 | 0.0 | 0 | `94381d73c8d94bb0b8f09b0552d4af98` |
| 9.2 | 2 | 2 | 0.0011098779134295228 | 1 | `360f60441a794c948a485763b5d84166` |
| 10.2 | 2 | 2 | 0.0011098779134295228 | 0 | `d349478ecde245f3b2580a611a5987bd` |
| 11.2 | 2 | 2 | 0.0011098779134295228 | 0 | `c50e0d9ddf6f4b6f885de6c5a87820a9` |
| 12.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f77e5cebcb0c4616830664f9ad005651` |
| 13.2 | 2 | 2 | 0.0011098779134295228 | 0 | `4f9164e19eab494593dac2aae2dfba2c` |
| 14.2 | 2 | 2 | 0.0011098779134295228 | 0 | `2f21af320bbf4295903b2eae313adb00` |
| 15.2 | 2 | 2 | 0.0011098779134295228 | 0 | `45f8e1b7057648309560eae2ac7ad493` |
| 16.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7195d055222d4b65ad30d71de56536bc` |
| 17.2 | 0 | 2 | 0.0011098779134295228 | -2 | `0d75953f16614b5aa44bfe650b075a4f` |
| 18.2 | 0 | 2 | 0.0011098779134295228 | 0 | `13e8c739837e4a85a8911f206850dd2b` |
| 19.2 | 1 | 2 | 0.0011098779134295228 | 1 | `0ad67b8bf68f43aaa10f0c7c753eba55` |
| 20.2 | 1 | 2 | 0.0011098779134295228 | 0 | `55fec61e7c3f441d8718e052836395d8` |
| 21.2 | 1 | 2 | 0.0011098779134295228 | 0 | `89657d8929a142a6b46c0dd3b11fe675` |
| 22.2 | 1 | 2 | 0.0011098779134295228 | 0 | `1be8492486e742a48d4e7359960116f8` |
| 23.2 | 1 | 2 | 0.0011098779134295228 | 0 | `5eb6c3d47e374a1ba3b9f22e5a1789b2` |
| 24.4 | 1 | 2 | 0.0011098779134295228 | 0 | `81ca6b4ddc27488ba35afbc2fd7561fc` |
| 25.4 | 1 | 2 | 0.0011098779134295228 | 0 | `66199c1391ed4781b06a91dd170344cd` |
| 26.4 | 1 | 2 | 0.0011098779134295228 | 0 | `1503e4e52cbf46e1a0d22a38230e3052` |
| 27.4 | 1 | 2 | 0.0011098779134295228 | 0 | `784ec6dcf2e549f58a099cbe176ae173` |
| 28.4 | 1 | 2 | 0.0011098779134295228 | 0 | `4103a5f061394d76ac196d1955aef26d` |
| 29.4 | 1 | 2 | 0.0011098779134295228 | 0 | `cb506ef31db449e7acd4a02c10831c3b` |
| 30.4 | 0 | 2 | 0.0011098779134295228 | -1 | `60244e5ce9f64d4b9c9583282ae9ec36` |
| 31.4 | 1 | 2 | 0.0011098779134295228 | 1 | `d8428bb8ae33423c853fdef875e13688` |
| 32.4 | 1 | 2 | 0.0011098779134295228 | 0 | `a18bb776d17b40d6a3fd717a08a629b1` |
| 33.4 | 1 | 2 | 0.0011098779134295228 | 0 | `f3b7eadee4e74aa8b9999c29d0b9c7df` |
| 34.4 | 1 | 2 | 0.0011098779134295228 | 0 | `7775fad3354f481e99920875aa507e5d` |
| 35.4 | 1 | 2 | 0.0011098779134295228 | 0 | `247393c653c944d28b60f3df692f908b` |
| 36.4 | 1 | 2 | 0.0011098779134295228 | 0 | `0a09097d41b74bb796d67c67f135f5a5` |
| 37.4 | 1 | 2 | 0.0011098779134295228 | 0 | `647df2b562a3410183507a7273f49b28` |
| 38.4 | 1 | 2 | 0.0011098779134295228 | 0 | `12380100fdf14d9487b7993a4fc3f8bf` |
| 39.4 | 2 | 2 | 0.0011098779134295228 | 1 | `e0f4d518656242a8b995fd9cb20e3e61` |
| 40.4 | 2 | 2 | 0.0011098779134295228 | 0 | `79ec1a5f76974e7795a9dbd2adef5d4a` |
| 41.4 | 2 | 2 | 0.0011098779134295228 | 0 | `73879c276dae4659be997f4031b1e19d` |
| 42.4 | 4 | 4 | 0.003329633740288568 | 2 | `639675e3766845818731afb0bc264146` |
| 43.4 | 4 | 4 | 0.003329633740288568 | 0 | `1b30a997c357422c9bfe4be016a45251` |
| 44.4 | 4 | 4 | 0.003329633740288568 | 0 | `6ec3a552d9ae4a52add64395fc48fd4c` |
| 45.4 | 4 | 4 | 0.003329633740288568 | 0 | `f4d9516c8fc24eb4a9aa09bc41c78f3c` |
| 46.4 | 0 | 4 | 0.003329633740288568 | -4 | `86ab1cb4032c443a8757d40922899ef1` |
| 47.4 | 1 | 4 | 0.003329633740288568 | 1 | `611998a0e90b4656ba31f018234192e8` |
| 48.4 | 1 | 4 | 0.003329633740288568 | 0 | `ffe48488c97a4cbc9ecbd5f8d8f8deab` |
| 49.4 | 1 | 4 | 0.003329633740288568 | 0 | `c9469f1e33c544be99e9f9d3498f0750` |
| 50.4 | 1 | 4 | 0.003329633740288568 | 0 | `3f229f1a1ec2425d97a78b0d53492bcb` |
| 51.4 | 1 | 4 | 0.003329633740288568 | 0 | `db7319f9460741cbaeeb72c08d1f29fc` |
| 52.4 | 1 | 4 | 0.003329633740288568 | 0 | `9286259aab854bbaae48b6ad53bf5529` |
| 53.4 | 1 | 4 | 0.003329633740288568 | 0 | `4ff9caae779c4b479ff240740d032e31` |
| 54.4 | 1 | 4 | 0.003329633740288568 | 0 | `d04510bcbbea4dc89e0542fa3058d8d2` |
| 55.4 | 1 | 4 | 0.003329633740288568 | 0 | `75bcce971eea42268b82df38408d343a` |
| 56.4 | 1 | 4 | 0.003329633740288568 | 0 | `6979cf0ec64246bf8592ebc0678f26a8` |
| 57.4 | 1 | 4 | 0.003329633740288568 | 0 | `908f664bab2744368a6cd56fa8f117f3` |
| 58.4 | 0 | 4 | 0.003329633740288568 | -1 | `55c71ed670544618959d18f2017c2792` |
| 59.4 | 0 | 4 | 0.003329633740288568 | 0 | `c8247a92cbf441b5aac1d560c655cda9` |
| 60.0 | 1 | 4 | 0.003329633740288568 | 1 | `bc19d8eb05e849dcbe29b8f1af9adc40` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | e34b0a8f92ec4709b5e6d63298516a79, 0f20b843ccc14c3487a650bc1f45f2d8, ffb0b02dd6b4434a8d247bdb6b360a3b, f7c49b63f1744571957bf3b268a9e0ce, 446133b900a344e2abd5c94eea6a9849 / action:2ddac5e22c8f2383, action:88dec47c43791522 | d421c63e78e24634bab93771dbe2cfda, 7244848bbf3b4d5cae2f8a9392a9a40f, d6e8284fc5294907bff9dd778feb6bce, 19350e73d461410a91ef6e3f66cb5ad6, b175e1fccb62458eb8381b924003c225, 46f851f82f7b49f48e95607871cabc30, 7faf081a65b64b10bfcfd81865615bc1, 3aae0f6803ea44f4bf89a2a465f71092, b00f49664a7d4e6782700215901e195f |
| repeated_stagnation | ineffective | 0.9 | f7c49b63f1744571957bf3b268a9e0ce, 446133b900a344e2abd5c94eea6a9849, 025f7f9d663d4ad38c40d21d154d4267, ce501e83f3f545e98cafe67a55e30e6f, 3ba6c30b87f743e4bba720a7f9001270 / action:88dec47c43791522 | 9a86f4fa5e284775ada0d26979ed1a2f, 3aae0f6803ea44f4bf89a2a465f71092, b00f49664a7d4e6782700215901e195f, fa811148261f40839664b800003d7905, 34d26b61b1c74db5a6abc35990f8be18, 95022abd719144ccab7d6f7349d3b176, 37f0875f73b049ab835c5cd7c6101f1c, 4be27c61fa2448beb413458f5680695b, 27a014f8012045af9dc93d235c06afd2 |
| repeated_stagnation | ineffective | 0.9 | f7c49b63f1744571957bf3b268a9e0ce, 446133b900a344e2abd5c94eea6a9849, 025f7f9d663d4ad38c40d21d154d4267, ce501e83f3f545e98cafe67a55e30e6f, 3ba6c30b87f743e4bba720a7f9001270 / action:88dec47c43791522 | 48117d6dc6634ff997f345a1cba17b5c, 3aae0f6803ea44f4bf89a2a465f71092, b00f49664a7d4e6782700215901e195f, fa811148261f40839664b800003d7905, 34d26b61b1c74db5a6abc35990f8be18, 95022abd719144ccab7d6f7349d3b176, 37f0875f73b049ab835c5cd7c6101f1c, 4be27c61fa2448beb413458f5680695b, 27a014f8012045af9dc93d235c06afd2 |
| repeated_stagnation | ineffective | 0.9 | ce501e83f3f545e98cafe67a55e30e6f, 3ba6c30b87f743e4bba720a7f9001270, 12d5797ccb8e4d0e857efcd1a2c5ebeb, 21127a47c8c849d79a5cb5539b1d1717, 344e6b8abb504064b66f0fee8be4f272 / action:88dec47c43791522, action:0d44223ff9a2d01f | 12b042b86ee142d5a284c2ec0c4ead3e, 4be27c61fa2448beb413458f5680695b, 27a014f8012045af9dc93d235c06afd2, 0cdfa72cb00346688b76148a8ded17ae, 877d2b92d3c6411ebf63f2f81b7ec92c, 9885aeaa414b4ab48148df13de2bfc6e, f8d90b33cc2e4b00be891f6bef805000, 0f854c9be469466fbc069a8892723fb4, 4e0e0868f76a4c1997a0fa7b6dfa5b28 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `153f489905004e6db375f7cad7b19c0f` / `gga-1:blarglike:76` | 4dc04b36765b47ec81713fd3f1c6001b, 259a000216af4ce08dd62a22b8686eb0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `90462eea225c4370bf10624c76154951` / `gga-1:blarglike:404` | 1cbf178ffb2d4b788d2e51e58d2e5b38, 9c97366963cc443f8d5fee4792d9c727 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a85b8b2ce00b43f7a04a32dbb01c92df` / `gga-1:blarglike:408` | ff08005c6d574b828980851512221481, 6e76f9597fc04d2797cda9f70abaa9a1 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `81e7d2d04b184dceb491ce75e7dab462` / `gga-1:blarglike:412` | e80ab4bb7e32498d848b8acab72a2b10, 5a9098b3e78642a5b1abaac899d85fbd |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9b66d8701a7942a38881b20c67db9005` / `gga-1:blarglike:416` | 531ea071c1164124873dd3318feb9651, cf5c045c26f64745b9c0d268b45cab81 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b97a34295c44495f8ecfd8b72e95f880` / `gga-1:blarglike:420` | 40ce6a73f589434b980b43573eab0222, 177ed8751b6341edab4f0cf4c6eeaa0f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e9bfad1f2b1a4f8288bd6781d7e041b8` / `gga-1:blarglike:424` | c5b4d81c4f724028a3da6670a7e239c3, e900eedbdc6d40dea131b931e47173bf |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e6e1b00a119247baaa03870939264a64` / `gga-1:blarglike:428` | 4b1631ede04248579738f1a29eba92b4, 208f71793f974452a44c82aee91d4fd2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2dff2df849cd41c1ae867d489599da49` / `gga-1:blarglike:432` | ee94b92c4eac4051a71c6de45b1341c8, 92f65753b97f473091a746b63e05641b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `952136237a1043f98bd8346679f97262` / `gga-1:blarglike:436` | f489bcdaa1b34650986e687e03144f51, 4bd194cb247f4251b206997ab4f0351d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `41246ee1f3084d388cb73b2cd24657d6` / `gga-1:blarglike:440` | b114bc005d8e4bcab694bcdf29d59c93, 8ff88ee9e94b41269a462de3ce4adc32 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `54ad67e2e33b4bdd820c754971068c73` / `gga-1:blarglike:444` | 377b5c26aa4343e1b74f764fac52a22c, 058bc15ff61e408d9528fa97e1d0815f |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 7181fe73e2ad442f8f9a81f89e3dc86b |
| learning_failures | 92 | trace_explicit_signal | c85acbd640c04cc18e6642c2db5677ba, b7d572e02a684e9789380ab857152d71, 07121a906ca746d4bec910ce66d7ca65, 5d2f15c501b74a018b673b36e9e80df8, f99543e0a0a14513953dee0cba937573, 4d1362977ad447628b84be4d95f2c341, 36d5e55ce529438490ab014b381942ce, 6e82c70ccf224f1ea83977e5183431ee |
| objective_misalignment | 1 | trace_explicit_signal | 7181fe73e2ad442f8f9a81f89e3dc86b |
| stale_guidance | 1 | trace_explicit_signal | 7e98266eb55c43269c089fb871837834 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=292
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 5 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 66 / 130 | 36 | 28 / 0 | 2 | 12 | 13 / 92 | 0 | learning_eligibility_or_application | no_compatible_confirmed_baseline=2, extraction unavailable or outside expected range=128, change_met_confidence_or_repeat_threshold=28, unchanged_within_tolerance=36, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=2, lifecycle_state_not_applicable:uncertain=16, attributed_reward_not_applied_to_learning=1 | 2e254ac6267e4e2a994cd3903f57cc8f, c63de88c86c5488abd478761cbddd634, 76d23c18c1954dcbaac832d67d043eb2, 7a8a48420c7c4a8da6def0f6ae49f9d9, c729c91a98674868994ca1e8ce16f0bb, 7c5bc2097a3749aa9dfac29e1df39a79, 5e0084a9d14f40d9b3192d7e04859c5f, ef84ce0df1534ac0b88944d625bc558c |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 191 | 6 | 70 | available (110) | no_positive_active_gameplay_evidence=106, two_frame_activity_or_title_transition_confirmation_not_reached=106, no_confirmed_post_dispatch_gameplay_input_interval=100, feature_frame_not_fresh_valid_or_same_episode_scene=82, current_terminal_loading_or_overlay_evidence_blocks_active=20 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1740_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 82a157a96e7a4ea39c211389d19253b1
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 9dcbe298063d419082f4ab64d4fe8b48, db04510b8eed4d0da5165e99f1fe89fb, 38c18460844c43a3924c84d25c408e00, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: d4c289a7150b4c75809f1f3e5ae6c4a6
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 51.4s; refs: 2e254ac6267e4e2a994cd3903f57cc8f, 76d23c18c1954dcbaac832d67d043eb2, 7a8a48420c7c4a8da6def0f6ae49f9d9, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 5bd62a5b85e545888f79e9982143cd4d
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: cce0979614124caea3b564b04fc6f2d6
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0d2b5d4f457e4436948694a9b8e08bdf
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 758965d0e10e44bb956889cb1afd9432
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 6db0244a5fde4ecc82413d20126b3259, 8e07c169e6274c9f80d049dabf1ea34b, 258320bc6bf74493bc0952f31742a0b3
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 3c7aecf0954f47ee8c9e412d4ca59566, 3cd8738e99e84e4bbce3c808ced0ded6, c36e7501fb634ff38fb5ed44349b0d9a, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e72a50a227534d7f8ae28d804e4eebd1
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: fa7ca22e3caf486c9f5a98fecf33b64c
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 7580c8cdad2446aa91f0fd64add1bb7a
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 1cc82e672c964a25b05a71f4d7d82f49
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: 5248c1a769574b1aaf6552a644f25ff6
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 7587146b181a4503aab12fbb17747944
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: fe5da929d3f24e0483918ee8f503525d
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: c53569d05e20411795d5cc5f68279905
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: b7e9676fb9e7448f9c1bc9e831cf6e71
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 994cb16428444ed2a138c91f99cc4bc2, 1c1d4f3faba34d4b876666a6f629e379
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: fbd60621e2b3422b9002ac910b4f9c3b
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: abb118ca0f2b4f9b84791e0d83aeb127
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: d705e5659766434db65ae2b8dd72321e
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: f6db684da64448a98d7f6ce84ce00a10
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.40, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.4; entities=[]; refs: 38cd8d928b7046b39b40352fd740d172
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: d920861f635d4a629447618e7f65a97b, c8a30d9c5f354cb39f965a224848be4e
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: ac08d8348baf43ba86884380f9573eb0
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 15edf83370d847f9818552873eb6ed5d, e18780e6fba44c1cb62aef86ff44ee14, 653fd192274d49e8b457ec9e069bfc0a, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: e1631dfac4cf4a19bb9819e344d5de30, 0b99a434b8484a88ab9da9da2af64963
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: c2a226fadeaf4c8099deab49e6229949
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 7c92a3e4fde348e29ff75edca37f993d
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2b47d773d93a4f53b2add1321ee9e1e7
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 7eb95a6607a84dcdbd32faa548d8d3fb
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: f18f49d90c8845d28387d274fcd4e987
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 9ddcd5932c9742de8cd3289c50f059a0, b310caf544fc44469f561aa0d8223e16
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: d394286ba5c84db0ada6be806536e716
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 82ed6b2670d94adda672370066723749, 88af2058f634469298371124fce333fe
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 530b1c4685ba451da7ac29443a1cb7c1
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: bde15d3cbd5c42a9aa91a32a289ccfbe
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4dd3518c1b79429bad6a678c36736f08
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: e36e04f6de24440c864dd4ed5282d6cf
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: e5602f06a3be44e580f59ce6a43edd80
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 5e68c7a7d2554453896daf469468926f, 996d722c290d429e8a29c17ce81ec55d
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: d6e8284fc5294907bff9dd778feb6bce
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 5ff0082197954120b6340deb2d97bc29
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 8.4s; refs: f4d3f12e9f1042e092aab3576e4270ae, 6d55ebb399dd466f97da24828cab7bbc, ce5af147c59346e386a137da145646ed, +26 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: dc94879693514f198dc01ec59c6a1fe9
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: a4aca31ee6f4460cb1558080f43ebb6a
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 0091e3c0a73d4c5e91de434c67c1086f, caf4b0b68451460da8fc6afbb0de8230, 6971a1edb36f4215a89f0a76a200b2de, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 76f78d8825f74a8bb83604b73e511d67
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 8.4s; refs: d9a84055491b447fa20ae8122746c099, ec9120f5e7244691a6ce6ad31b237dbf, 6d9a1703f8894ba1ae9eefe62ddb6f53, +24 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 8.4s; refs: 7fdbc175576144919d6d08c02da3e9ec, 5a7260e6413b404fb7312777de813fb7, e03cd7d634ae4d569aed1055bb055258, +11 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 7adc197267e14f668e1204c12cf9ea74
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.42; entities=[]; refs: 048e0e70e40742c39aed67097f19a8aa
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: fdf93f728fba40df87050d0a91ab1a02
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.31; entities=[]; refs: bcd60ef2d51a4e438e4083bdd3e3f759
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 6cedf76312b8421fa2dda455ef9cd911
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.44; entities=[]; refs: 4b064b57d41f405f9968fb087d6a3bc4
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 7618e8f0318c4ff5a7db1e1a847cd81e
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 81bfee63404b4616852416f0504b53d1
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 4c7c525d5447494eba8e6e479b7478a0
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 7be8de49bbc64e0789631e8d0f665022
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 9320fcbf476240959396afc26ea44110
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 775c3ecfe1a8466383f6289917c67245
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: dd897823577844d38338e279124be96d
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: beca2268689a4a229dafcadc1cd1b46d
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: cb54953dbd9a431fb8b286415c26bca6
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 6bff071c122847bf83f29cbea6be25f7
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: ea3b3291f88343e89b75c70a42771a01
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: d64dc68a43e54ec7a20d974e9009d169
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: b88522b09878462daa51c8d4430949c2
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a393356f8d0c4f9b8c2897e2429e550c
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 2d1fe69b9afc4d23a3b9da6439be0fbf
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 9b5bf78bf2784121b2cab08cdfa57777
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 1e1522d452384a0fb482311be0bbbc92
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 3589969ceb8d4b1c8340a65d879e681a
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 28a5bc51f5834d30946f9e33db23a69f
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 26baf1be4d8c4da2a82ebfc7f5d11d11
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: f91cec14b1954ac69b146ef3d597ff81
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: bdcd9dcd35144efe9ec50c82df297769
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 7ecf69a0a3b64947af7f7a21d36e9086
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: c895828168614a528e6697beb7acb2f9
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 4279baaa1d43424d807aecab15a3f551
- **8.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:168; repeated 2 times through 10.4s; refs: 2087e84722cd46b7a00e64572299f4fd, 0b543fdbf07441989caffc062cd01b9e
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 6235f5987fa945a488f4d4bb49629fbd
- **8.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 28 times through 14.0s; refs: 026899930e77400988d610fa198e4b18, f84b6071d7644466b4de871769f69bd5, 8884370e692b44a1bfcd3385ee820e60, +25 trace refs
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowUp"; refs: d9e8eed13f904bb191bfc6d48ac66ede
- **8.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:172; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 14.0s; refs: b2800bca7b644c9abbe9e22a32925fa9, 7b1621c1b6784aff9efe5508df40586d, 177afb52681f40889cff5a06ff352c77, +25 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 8efa4162186f4b9b81203b77ac870f49
- **8.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 90a4eda6ca414fafb1fd0f6c87a44bb2
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 7fd8b7bc508b43d4a2dc4afb87db0ad3
- **9.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:180; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.8s; refs: 9a86b5ab07764030b81c8d16beeee003, ced58f9cfbbb4ad59849366534865a21, 382e4345fde44f1fbfa471cc66e15e6a, +10 trace refs
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 5c7e15e5dc3e4a55a862cb8742d29a0b
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d2891281bc964451894550440fb3286c
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 691cb88291224647848eb1f87203d0a6
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 236a60ea0bc8482f890b44e56bd1d68e
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: ee4801bc51794b00899c7a4985c0eea0
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: fe3e27c1907042b6bebccad089bd0956
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: d02689ef1f0540b881ab85c1c96d2558
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: f318d93a51f141f5aa54e0b4c31b1f90
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: a598298f31054b1b99fa23e119f3c698
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 201942c551c44e6589cad3cb3f000528
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 2bf5f0f4ad394550ad4936331ad26690
- **11.09s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:172; repeated 256 times through 79.12446577497758s; refs: c9be555350004cc7b7257edd33ced5fe, cb4ca7d5d70c4637a30e9437a615732f, 76098e122565450c8edeb45e2648f16b, +253 trace refs
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 67ca417169e84b588b5e832b25bf6b70
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: b36fdd39a1aa4fd5a60e1e7f86704a59
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 425e004327634a82b85abe33bd8f4af9
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 267adbd9f032498fadfb2e173299ec92
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: b78f1413be534278bd0f8a52c17330ac
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: e478d514786947579179c8f44266999e
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: e3c145e70dd24b9283c18d94f4afe08a
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 8196f489059a4551bb1f87b52c929b6f
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e4d0bc278dc84eb0bbe116f204fbf4f8
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: e6a40baef9ad477e82b5d0252d0c8eea
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 4b97a65ca38d4d6d9f0d2ac7e5a75131
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 4c49f46c7bfe4d729217fbfaca13e144
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: db05af8f1fce4c819b394a1acbfd35e1
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: be435b3a4eeb4d76bee874e0bc3129e0
- **14.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:280; repeated 2 times through 15.8s; refs: 39594480ca094b43b17fe648cfd9819c, 1094451434fa4d4e8b1b0548cdec4677
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 1691e55c4e374ae68a9b721097af75b1
- **14.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:284; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 3 times through 14.6s; refs: 078b3bc921a843e2b5df4e9c45e7e418, 04f2abb081e6415aaccb9d2bba302d4f, 05d71bb5729841edb9cfcba23f565e75
- **14.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowDown"; refs: 587b55ad0a7c4e368af61aee4707315a
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 16.0s; refs: 85741bd78e6d4b84bdce4fb93b9b6f09, f5de48c9716c4659a8477f59a054b765, 0cf4fc326e9d40e383d23e08c02a67cf, +7 trace refs
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 926afdcd5e0a4f33af5954a14b9d7b33
- **14.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: c7ae10ce0b9b4b088a44c931d864fbb0
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: dbf0cfc9e4074d268a6396a768ce01d0
- **14.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowLeft"; refs: 2e29f34e0df842bf908e3c6e6c4fae5d
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 14cd8b22208a423688073c56fd102942
- **14.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:296; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 12 times through 17.0s; refs: 9650c34ea4ab4f83b9c1836e098df6b8, caf47dda3b0c41c39919a20e62f93cad, 642ebc8e95ac40149360c742416ab5b3, +9 trace refs
- **14.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:296; expected_effect="produce the documented effect of ArrowLeft"; refs: f25dbab9442e4c30b69b6693be1e3f00
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: aabb44cd778b49d18591ed50b2071dfc
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 77ed953372fe4107afd011562e2ee956
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 16.4s; refs: bf99c6317e6c40769a6b299479491f69, 7871cae80e7c4b0d89e28d6922c8e525, 9d6a25b14b404792a70ae5bb9515c856, +1 trace refs
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: a01cf53c57644c4aa216100436c706a1
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 9c7568dac1e940bc82183bac82494b27
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 9e572b971e864efd8df9f1496d5359ae
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 8239f773d3ee46b5963a7d6a3945642e
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: f33e19a4828f458a9d03caa1accfe4ee
- **16.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:324; state="success"; refs: da5af1ebd9034a2d9d89f77388e9e96b
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2907fb6c11144d6eb6586c5d75b565e3
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 085c187eabf0469db8f8947a66e1ebcf
- **16.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; repeated 2 times through 17.6s; refs: 7c9e2964c7f34186bd1af8c22651c51f, 7713f2ba43534f2ea6ed7d8a573114f4
- **16.40s | G2** Lifecycle success; obs=gga-1:blarglike:328; state="success"; refs: acb017c762024cdca6498992f4edd606
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 17.2s; refs: 15f7c7963263494aab3622f74805900a, d5ae362fa3c44b3386be936d5fbe50b4, e15e053e37224651846b7acfc4bb674b, +2 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: ff0ed508fa5d43b4a350ffaa9d4a34a9
- **16.60s | G2** Lifecycle success; obs=gga-1:blarglike:332; state="success"; refs: 8dc9ad7968044f5c8fc1bf965749562c
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 05b7757179b948b5a9f38dcc70c5084b
- **16.80s | G2** Lifecycle success; obs=gga-1:blarglike:336; state="success"; refs: 0334ed71cf4f414e813a5c968378adca
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: d2402e6b4e2c46eba14387a7f8057d26
- **17.00s | G2** Lifecycle success; obs=gga-1:blarglike:340; state="success"; refs: 9486067805c9440a877411715da2c290
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 8e7242b010bb461e9d007f4f3d281114
- **17.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:344; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 18.0s; refs: 0e5068a732664b73b59f5f0b93a0d75c, 54dbd00b71724f3382a88ad8e894ff40, e0bac904e4fe44beaae29a006d653897, +2 trace refs
- **17.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:344; expected_effect="produce the documented effect of ArrowLeft"; refs: 434c827ad6c54782bee8eca96c55cc48
- **17.20s | G2** Lifecycle success; obs=gga-1:blarglike:344; state="success"; refs: fd4c43bc5acc4f1498a7a467db465fb2
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 1e006769de424bbd985727fcb8565dc9
- **17.40s | G2** Lifecycle success; obs=gga-1:blarglike:348; state="success"; refs: a18edd47f8f54fa2ab002f09965d0429
- **17.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:348; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a271f4ed4829427abb802f9a887b1b84
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 25138607a7ef4ec49c4950d7ea9df6a7
- **17.60s | G2** Lifecycle success; obs=gga-1:blarglike:352; state="success"; refs: dd0351a920d7493983c4aa0125a13d0f
- **17.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:352; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 18.4s; refs: f6a0fd82c8344f23b2b181cf334837ad, 94be004a0e2f4119875a2bd36a6fe544, 8e99f8e723154eec9f2e4ffb83879cf7, +2 trace refs
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: c969e507b27c4bf7babf962766479923
- **17.80s | G2** Lifecycle success; obs=gga-1:blarglike:356; state="success"; repeated 4 times through 18.4s; refs: 7f41bf378c3942a1b141c05b2d9fadce, b2e82ca456e542fd8d226d19df2b2940, 41b180291caf484b817c60c949ad1b63, +1 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: ac2b78d208bc4cd3a1d94dea8d6c3485
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+18 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d24e87806abb4d808076b5259b889746
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 13bd53183b664de897d0c27b6f175a42
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=18 (+18 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=18; refs: 3922db1cf6b64178a1e5e5a8a66d4378
- **18.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:364; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 18.8s; refs: aa09f22211a74462ad3eec0b8daf33e1, a0a78e56323048ca877f774327e3afcc, cdfcd71527a94a4aa254758694446842, +1 trace refs
- **18.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:364; expected_effect="produce the documented effect of ArrowRight"; refs: 7805f3be455f4b45b609bd50e869acba
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: fed3bcf707ec4e2e86a2b1283caca0b3
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: d2aef8bc4e7442398cf315782c3899f0
- **18.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:372; state="uncertain"; refs: 78ce77186cf3413a9aaa1be61588c9ee
- **18.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:372; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 18.8s; refs: a25e2f7a9f5b4a6b9d62367fc727a088, 4703163910bb4e5db36e68a608371ca5
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 6f3a153b156947d09bf685a77ee9bc3a
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=18 (+20 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=18; refs: 530e11349bcf497aa435ebde259c247a
- **18.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a3f9f4aeb9af4bfab902f327eb3f3707
- **18.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:376; state="uncertain"; repeated 3 times through 19.2s; refs: e81f5bc6800d4c9c922c93bae8a33e44, 9ed1b297ca2c4d70b1d2c28a11c5160a, e6cddeea16b047d79b7cd31ab1173492
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: e221f601cd27456fb8c681a7becdd9b6
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=20 (+20 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=20; refs: 2752548952f44049b03a0705688cf529
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 20.0s; refs: 6b82ff6803f148518fd788c390fdf0e0, 0b78f4c26cd34b449fb17c65ba7b355d, 8badfcc39d034e8a91e3fb9501bc4c9c, +3 trace refs
- **19.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:380; expected_effect="produce the documented effect of ArrowLeft"; refs: 1ab6b77de5424ce6ba80dbb57ebe533c
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:380; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 24.0s; refs: d5c05ee106ac4429b591f1460ac443bb, cd6a1410d10245659c682a300197d97d, 504c1abd84274560a46f341da3e9fc9a, +22 trace refs
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: cb21d71481274c14959989ed582c40a1
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=20 (+3 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=20; refs: f878e216efad42d9ad75fa00d6212639
- **19.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 07386465875b4ff4bfa86dd5211a81fe
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 6b9701de41a14ff896e28a851633349f
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+38 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 0289033b60fb49b9b6aec8ebc0192d78
- **19.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:388; expected_effect="produce the documented effect of ArrowRight"; repeated 9 times through 22.6s; refs: b175e1fccb62458eb8381b924003c225, 7faf081a65b64b10bfcfd81865615bc1, 9bf62143224e4544888dcb5f86752555, +6 trace refs
- **19.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:388; state="uncertain"; refs: 416ce7ca75444d1fbbcc14997aeaa587
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 78e8664f9bd24cac9567f5af0643147f
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=38 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=38; refs: 5d29b8fe053d41079b1e5aeb26e28fc0
- **19.40s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then reach the stairs down before battery power runs out; score is floor number × nutrients gathered.', 'source':; obs=gga-1:blarglike:8; reason="The current observation is a title screen, so the immediate task is to begin and assess the dungeon layout."; refs: b585f9021ca843dca6eb8fdee860733f
- **19.40s | G1** Objective validated: Gather nutrients from flowers and batteries, then reach the stairs down before battery power runs out; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: 6437147b513f40c18476580df7dff261
- **19.41s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:296; repeated 83 times through 79.12827138707507s; refs: c1e6c88a8cf94129876ab7cdbaec1f26, 85f7a8f6c2a34ff48b2f83170c712838, eac9033051434021bba6dc6cd89f1030, +80 trace refs
- **19.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:392; state="uncertain"; refs: 4117271d0bde4590b8a79c87ad09dc76
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 91245f8572214f12aae975fd893a66fd
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 429dfa0839a74fea81955f9c6d16dcfa
- **19.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:396; state="uncertain"; repeated 12 times through 22.0s; refs: f2b044e524d345d0a6c9646390abad07, 5db47b95989241fe9d2ea4cc35e38e5e, da43da21529e45f1a2d8d23c73d206d1, +9 trace refs
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 3c0b8ceee7ee4d24a385a3161ff846d1
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 25cf7e4d4e78451383c44dbd356eb42d
- **20.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:404; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 21.6s; refs: dcb204dc1e47492db74e8987b1af7425, a1d80b93665140629136f54855e37a60, 56d4a30142104e76aa8c654b9053afcb, +5 trace refs
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 126e69cceafb40b591a184741ac467aa
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5094, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:5094"; player_identity_confidence=0.53; entities=[]; refs: dcb70e83f68046fda3a1b201bf9bb73d
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 719afbf54c8047dfbebac2168b8f5027
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5381, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:5381"; player_identity_confidence=0.61; entities=[]; refs: 9da78f48e47547adbf98f908ce5533c0
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 8448c27fae80440397ca9ca5122e1d45
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: b697855de24f40988b63b619c0048567
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: ca97c773a4a04e6bb14bf63899670fa9
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: f2b1bb64af054c089bcb282f78367fbd
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 2c3b77a691e244b880d4bce4d40fbb02
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: ef56ea457352453bb806b92a16acc03f
- **21.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:436; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 22.0s; refs: ff695eff45ae46ceb21dd6603fd3e951, deaf33b5aefb4755a534433bbd48b695
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 02dd0553e4244ff8bd91df4f309348b0
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: eb979fa3006949e0b441cfae8f0c8f4c
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 22.8s; refs: 38aa99bd25d1409e8f4cf51b633efe85, 9b6cc9600deb419d97bbaf95f29f32d6, c42b39b4606f4434829b2f8247c4e0e7, +1 trace refs
- **22.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:444; state="active"; refs: 75083be2ee354f9e876296e5093bd5bc
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: bfdcc3fed3314f39949a25b9e2373882
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: abe791706de04887a8b0cacbe131f5ab
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 5b8bb36a566b44f9995058bdfcd0f1fe
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 7c91b826bedd415d8880ec9d0f1d44e8
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6b4183d771494d1b940ad715663b41a1
- **23.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.2s; refs: 2731f0aa0e564d6aaeae4d171f29ff0c, becaa473eb3246528ebace77eb63724b
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: 8fa356c6558c4b80ad61cd2bd1cb12ab
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: dffa6317a41f4c0fbff450d58f36d955
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 77c9628c9c06469c92d3cb023c518715
- **23.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:468; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.6s; refs: b38f0bad45564fbc97683da5d9d02f39, 9ed4f985299840b9b8ebf6bd65c3f02e
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 24.0s; refs: 43a7bf6a77d54b03ad577a5d20de01df, d578c5649ede481b8489db1cd4153d0a
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 1cb1255bb4ca44aeaffb8108f3910c7f
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: f4578f2d96924e81b01369fa462f91f3
- **24.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:480; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0412233973394237a7a551639e9a8b61
- **24.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:480; repeated 2 times through 25.8s; refs: f51d941d4d9f44d8933cd946a8be973e, 6dda75f5c3664a1bb1632ac2bcdd3c05
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 014e11cadb6d4dbd9040b56f9823a63d
- **24.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:484; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 24.8s; refs: f623aa6de10e43b9a7eeeab0d7659058, a32fc57dcbc94759bc5befaa98f4dcf6, a193b7d7a29b42549b096acd64752d89, +1 trace refs
- **24.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:484; expected_effect="produce the documented effect of ArrowRight"; refs: 589990e1a3474c53b882b104e45d7ae1
- **24.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:484; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 29.6s; refs: 577fc3fa83eb495498557d295e5a9740, 1869bb15e2bb4170b26f89ef3d767159, c5e47b9b3dbb478bab3e1fdf1adb0bea, +25 trace refs
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: be24dc85f1584e2cbae74c46ff16153a
- **24.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 79830f78cb9e4a5dbb9302011aeeb602
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: eca023d888a2416cbe94031b4f02fbf2
- **24.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:492; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 29.4s; refs: 2f70ce1588a748ad94168a1656b1aebb, 6572424901bc49658e937028b9b2be04, c0179fecd27546cfab004aba141621ab, +10 trace refs
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: 4c2e72722b434d458bd95a595f1efa70
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 2d161c8f6de542c9b392e3168088f8da
- **25.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:500; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 25.2s; refs: 3325067b11fd4a37a35bee7304ac8530, 6a5c1505ef604950bf404d8e0e8d1710
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 7dcdee5010ba46779c38c44707f5a08e
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 7c5623841950481ca77c30fc7f019a08
- **25.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:508; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 39 times through 33.0s; refs: 42f9156b3b1e403f962afd0a083d2a30, 3597b5b2e7ba4bc6ae6bbda8a0a9450e, ba585bb532ae47eabc4e214f0628e9c9, +36 trace refs
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: 73ba0e39b8da4e14be775f19423883ba
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 0b11289d09284920af007e5720f416c1
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 9b800d3e663e4a3a9e05935e2c6146c0
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 0a72743334f84203b0a716857fc8fd1f
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 0e0fee88eae64fb39bc068b73267785e
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: 594b1ff5691746d1a3aee87ce4e7ec8b
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 7d27003e8bf04686bf6bbcac89a914c1
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: d798fdfa039445f1afa391b3b0aca09a
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: 1d9142ef7c1c4a1fbe7e5f391839a170
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 8d24bff575ed4e319be54946eff10091
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: ea5781965bdd452384c551ad168739be
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: 10b6b0fa505b414cb16afc4cc33ff5ca
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: af106df449794f3d9e861625f9d2a5ff
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 1b8aa9af533f4aed9225f6d0e8be7640
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 252e80e875a7423a850b77025507be6c
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: b774ac59a0914d4883f79e5fe84e9556
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: c9cac01526d646b5a2bbed3a4b6459bb
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 494fbd57a1c64e30be69e4f787ccf1ca
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 65fe918a8f664a0d8830439e7a45d7b2
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: c06c4eb12e634bb0a464128c0b5a082a
- **29.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:588; refs: 7fbe6077ea44438bb2d98a94298af9f8
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: 1cfce2948adf42b8a5bae3a49dbc291a
- **29.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:592; expected_effect="produce the documented effect of ArrowLeft"; repeated 19 times through 33.2s; refs: 3f0e5b7862d443ada472516807e67754, 5b01aea1b9794719865430acd3e92984, 676efe1848864ed4ba2d0fc35e08383f, +16 trace refs
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 299141da47b94d269ab16110c1af0c75
- **29.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:596; state="success"; refs: afcb9f82321d4dc0a6f618c7121a2510
- **29.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:596; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 8964bf6460584c08b77286482d5250dd
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: b1169724e9334332a2c6c598c7df8e11
- **30.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e4f79eb93d4a48ebbd7239217b9557fe
- **30.00s | G2** Lifecycle success; obs=gga-1:blarglike:600; state="success"; refs: a0a44143303744cead69473cc067d522
- **30.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:600; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 30.8s; refs: b2b77aa13eee4111b8f5e39c02f1bc70, cd948c0e238b40f4b5fef65b6f761246, cbf38bc3f9584194a13272d105deb9c5, +2 trace refs
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 8bcfa7967c024119984ea2c47ac369ca
- **30.20s | G2** Lifecycle success; obs=gga-1:blarglike:604; state="success"; refs: 79a360d68b3243c3ae917ddcfb7489eb
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 799ad6e542b24323b1cf42b9b5ed76d6
- **30.40s | G2** Lifecycle success; obs=gga-1:blarglike:608; state="success"; refs: a82582d512b24e9995014bc19a3115ce
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: e42e30fef8a34d5c8723c2a08cd8038f
- **30.60s | G2** Lifecycle success; obs=gga-1:blarglike:612; state="success"; repeated 2 times through 30.8s; refs: 0bad1d41afc44d8ea10c86be74e90fa4, 3d2b8ccb2eb6423cb61f0f8344c32a0e
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: c8c1ba75ad4f49bd96537272b675dcfa
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 3360b3704f184d8593d3b894c04b7140
- **31.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:620; state="uncertain"; refs: 9c7441cf3305450cb6a342a86b18d31e
- **31.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:620; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 11 times through 33.0s; refs: 0e79beeec5834e159bc8f412bd397aa8, f957aa56edf444cd9415927e68d79dea, 29de9db828064e6b927bdf36fbb18bcc, +8 trace refs
- **31.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:620; refs: 13c46c6a632e4504bc0eb2760243a583
- **31.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 491ef13c74af49639488b46d1e63de26
- **31.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:624; state="uncertain"; refs: 88f279fb3cb64021bca86fef34ba741b
- **31.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:624; refs: 0cbaffd8098c4ec0bf386d7d9c1101c4
- **31.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:628; state="uncertain"; refs: 0a039e8cb8bf43f3a085226d165ef9db
- **31.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:628; refs: ea0cfdaaea5d4753969f6451f6c23fcb
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c39a72bf1d0f4425beb9c74f73a348da
- **31.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:632; state="uncertain"; refs: 9f158e63d9e242d7ac254a3d5d6e29e3
- **31.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:632; refs: 899ebc5abeae41b183c463416a3ddaa9
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 2d3a420e95b6446fac27a124b056cfc9
- **31.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:636; state="uncertain"; refs: 4ef09112587041d79d9a3dc2a96dcb53
- **31.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:636; refs: f5360499cca64b2a92b1525fd7b5b451
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8601, identity=0.56, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:8601"; player_identity_confidence=0.56; entities=[]; refs: f3c361736a904abbaa085d7256a916d3
- **32.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:640; state="uncertain"; refs: a486dd8368624cacb4b444e03dd887b2
- **32.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:640; refs: 9ad500f8c330492c9c0d989b5662fbe1
- **32.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8601, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="cpu-provisional:gga-1:blarglike:8601"; player_identity_confidence=0.56; entities=[]; refs: d3875768ab824a9b952c57fede5b29bb
- **32.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:644; state="uncertain"; repeated 10 times through 34.0s; refs: bcab4bb88d724cd6a48792fd8bd021a3, b913f019ed2e4310b158d442cb7b192e, aa9e06e40fc245ddb7d65d2833e6ab93, +7 trace refs
- **32.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:644; refs: 04fdf0628e8e4854b7f58059e47bc7de
- **32.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:648; refs: db8a6f74be124a44895727edbaf06758
- **32.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5381, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="cpu-provisional:gga-1:blarglike:5381"; player_identity_confidence=0.61; entities=[]; refs: 96f6fbecfe9b4503a621e087f81970df
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: 81c765688a394a21995d58fff3e8223a
- **32.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:656; refs: fa09f4c102814cbaad99c912da3aa574
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: 23acf95eb6b6428bb46fa617fc1257a2
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 27 times through 38.4s; refs: 5dae9eb6ecc04b068be445ae3c1f76d4, 0c306f7a77564104892423d2d430118c, 092ff0d709114ed3895a56bd83488578, +24 trace refs
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 38.4s; refs: 0dc90356c354405d97f8e1826fe9d627, 4081b289a52446fc8cdf61c8e515dfbd, 42c26941a81946feb2e4962ef813bd4c, +24 trace refs
- **33.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:664; refs: 97e26b52be26451fa63874c549db6f22
- **33.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: acd429b67de94ea2ace10e5f976c004b
- **33.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:668; refs: 1e905238172f4f94a7b6fd44b0e76fba
- **33.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="produce the documented effect of ArrowUp"; repeated 11 times through 37.6s; refs: d8f124ee91354e98b8500c2dbd8958a4, a6b9d74878284c639239ea4fb500b159, c9ceb11dfa214c5ea796b051ab40f910, +8 trace refs
- **33.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:672; refs: 167c8eb9bf8c450baa91c39ae4e77243
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: 3edff526798f4c9f95df3dfab187c3c5
- **34.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:680; refs: 68592eee3e6f4465bba7d8da1643e025
- **34.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:684; state="active"; refs: 3878b367718344e6ae496b621c4d0c25
- **34.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:684; refs: c40d85cc13934ee3a150c91af4018ebe
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d414133a001f4d1b98d68f8b2a7868cb
- **34.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:688; refs: 536e9fc1562f40c28d58e6b76c3885c1
- **34.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:692; refs: 0ecb243940184deabce9be5a1fef6827
- **34.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:696; refs: 5380083058ea42dc8339e4936f2f1e6a
- **35.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:700; refs: fab9e00687ce48aba1dc243286e20665
- **35.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:704; refs: 81f580a7aae24169bcd1b07877e23516
- **35.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:708; refs: 1efddc5bd3664ab4be85f2c1f167c947
- **35.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:712; refs: aa5d579fbcea4c918d85a09ca628ea6c
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: 4057bfc92a714c6fa8ae7fbbda92d9ca
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: 11a04695a85048f781f083275c74565a
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: 4bda4280a7a94e65a63fac3425134eb2
- **36.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:728; refs: 2e6a928a7220423d9b49e1a02e334cd3
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: 428aff7dfaac4495a5adec8d2cb8cd93
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: e0e2cc244ab646639d631a14906f99f5
- **37.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:740; refs: f5f2c2ea66884044b8eddf077f1c6747
- **37.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:744; refs: 84c22b6f5fa44318900536628a3261eb
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: 96c0f517c6334c5b884832eb749949b8
- **37.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:752; refs: ce4138a43f3c41eaa268ebd754b61466
- **37.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:756; repeated 2 times through 39.6s; refs: 64ea790879ac45f997caa61c913c02eb, 799cdf647165401089f51514d5433fdb
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: 78e56f7d5ebd421f8e7c91cf1ae59fb7
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 38.6s; refs: 946298c8a78b4adba6951f918dfecc70, b802952494094ff3b3008da65cf65944, 498c6b6c59f14f5888f0450d652af1b5, +1 trace refs
- **38.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:760; refs: f95b5909a4d04e79a3949318b3a5adfe
- **38.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:764; refs: e7792e25f71343a185b05034b5eb7a62
- **38.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:768; refs: 05448350fc8a4162b6d3c719483dcdc3
- **38.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:772; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 42 times through 46.8s; refs: 756dcd85d7e84e75902cf243784a45d8, aee91e4fa63343d98d397dce7cf907f0, 5484870f44fb4431a1591cba29ee8258, +39 trace refs
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 34 times through 45.2s; refs: e44cdef91ee0466f945336f333937f73, e89e96fcc083431a80f0c36943df71b1, 7e7a93c657aa41b5822c537604fc69b6, +31 trace refs
- **38.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:772; refs: f4807d41aace4d0f9700cfb7e18e4ae9
- **38.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 56d80d2903314883aea848f310e5bcf3
- **38.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:776; refs: bacf1fe161c34846912b32cc4e5a2e51
- **39.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:780; expected_effect="produce the documented effect of ArrowDown"; repeated 17 times through 45.4s; refs: c73f64acc63540b893c0121b92eccb96, 023ae6d8f7304bf58c2a65692239cb14, 80ee78578b99406db0b64d19605ebed5, +14 trace refs
- **39.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:780; refs: 808d2bfa385f4f88a87cd25e7a89d42d
- **39.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:784; refs: 9db62363429d438f83304b020b2ec3f7
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: c69ce8b94ce34c82a3db5f95234998f6
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: 2487d63252044b05b59e3c7df7bdef2a
- **39.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:796; refs: f421c54f5f6b4e99b45cb28a057fcb10
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: fc90b3afdef44417b787a1ebf5f2c6ed
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: 1039a4ce157149b6bc3dd99babbe84f9
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 6f164266fa024f8e970ac8cf83bcfe5e
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: 7127cc2b832a4383a52c7e313460ab8c
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: 8758f78c7cb54c9494eac47e93bac039
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: e0fc710dd5db4452a2c50caff1383113
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: 286d03c2a55a4cfdb3049dee966bd942
- **41.40s | G6** Learning update: action_sequence; obs=gga-1:blarglike:628; outcome="repeated_stagnation"; repeated 4 times through 71.91067671205383s; refs: d421c63e78e24634bab93771dbe2cfda, 9a86f4fa5e284775ada0d26979ed1a2f, 48117d6dc6634ff997f345a1cba17b5c, +1 trace refs
- **41.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:828; refs: 9002c275f87742fa8c60a62d5e9bdc69
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: e2e21ebfc3494ac1bc0380e8241e46b3
- **41.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:836; refs: 11f91d120e894522b3f55ae2c21605be
- **42.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:840; refs: d2b280465fdd47c0bc61eb1fdb0719fc
- **42.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:844; refs: 91fead16e65d4d5cb288b9227819cd2a
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: ba4587fa43c94725ab7adc1d93c2bad2
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 9647c1ebd6964a8382cb383ac41f69c2
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: f122a9ba645540fa8f33c819d6fb7d2b
- **43.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:860; refs: 127873bb3bd44e5ea237d53c7c3b48e5
- **43.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:864; refs: f8ed494b892143e8a5387119346c20b0
- **43.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:868; refs: 3efe3fa02a304f50a7ece26979f701c5
- **43.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:872; refs: 3328001f77c4487fbe5c1af0a17345ee
- **43.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:876; refs: 0d494623ffaa41a49af9fee0b77da1c8
- **44.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:880; refs: 6ccd81b71ade4f17aec41be263c7fd65
- **44.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:884; refs: b62a37cd1306441ea10ccf10a5329154
- **44.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:888; refs: fd5dc40027374712b2c795e1ee0128b4
- **44.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:892; refs: 88eb28fceef14eb9938d768e7a293b69
- **44.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:896; refs: 30b7b037c79e47979a3b03a8b276156c
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: 55bcb5e7af5e44848b7353b2ad0301fe
- **45.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:904; refs: a0fe0e5be5c74e95aa214484d55083ed
- **45.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:908; state="success"; refs: 72864a2e39fd42ed8873163bc9f43a58
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:908; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 792287e0192649dabbaccf525554f2fb
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: a5a73619290a4f1aacd3265f680f5ea0
- **45.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 08d31432e1d542709c30e99ab3126a8a
- **45.60s | G2** Lifecycle success; obs=gga-1:blarglike:912; state="success"; refs: 305072e7fdf349f483a28ab8c5edfc2e
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:912; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 46.4s; refs: 69dbb34bc533451eaa1c0f4d0061e6b8, 8eb7aac18b63441da3a95599a3029308, 2a0939bdc2cc42219f2b7ae180163928, +2 trace refs
- **45.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:912; refs: f9010c50bc6c4b7aa80d8bad8b444155
- **45.80s | G2** Lifecycle success; obs=gga-1:blarglike:916; state="success"; refs: 9020aa3ca7ed449fb7f2672647a75371
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: fbf54310d7ea4e26825f92c6b14a5ff8
- **46.00s | G2** Lifecycle success; obs=gga-1:blarglike:920; state="success"; refs: d7326e8b97504933980d41a75ffb8e61
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: a910af714a074229a08b512c2bb4732b
- **46.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:924; expected_effect="produce the documented effect of ArrowDown"; refs: b35c249470bc4838bc7a00b89327b85f
- **46.20s | G2** Lifecycle success; obs=gga-1:blarglike:924; state="success"; repeated 2 times through 46.4s; refs: 59cc3c1a2658453aac9259a5bdc14c12, bcc0ae1c5cb64715b6283a960dc77197
- **46.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:924; refs: a9f1c5bf1eb3485aaca5010e10c468e4
- **46.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:928; refs: 18db6cd57e1e4afeb1f5b8e8fbea81b8
- **46.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:932; state="uncertain"; refs: 50a1369050224accb630a8a884e792ff
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:932; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 50.0s; refs: e6a6e3b893304c4a95966686bfc69438, 93243dbc99d1451e877842e9ca35fdfc, 19abb9a308804dd9bb7b781d09b4d0e8, +15 trace refs
- **46.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:932; refs: a15e57886020474ca1861ef89347b691
- **46.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fcc612decfa345efad9faedceb9fa47e
- **46.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:936; state="uncertain"; refs: 6927ccf23a61498cb0c4521f38f3ad1d
- **46.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:936; refs: b5cfa300f40b405fa613cd01727e187c
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+61 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7bf56d36f51b45a6844a13ec22b9931c
- **47.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:940; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 47.6s; refs: bd47b3da0ab64ab787f08ac0f4ae776c, 7792e0d80e654535ba9c7c9fdbda26af, 5b8744d47bfc41eab1c5ac54f2d5ff21, +1 trace refs
- **47.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 49.8s; refs: f8d90b33cc2e4b00be891f6bef805000, 4e0e0868f76a4c1997a0fa7b6dfa5b28, 4f10442e89a14abdbfda4fd65ab85b01, +5 trace refs
- **47.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:940; state="uncertain"; refs: 90226e499caa43aba7187265054cf178
- **47.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:940; refs: 541c14ebd15347eca5a4c9c42edbcacb
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=61 (+3 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=61; refs: 5ef8132320ec415ca70445059866ddbc
- **47.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:944; state="uncertain"; refs: 9ed0b76b846d4727856785578b7eb60e
- **47.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:944; refs: 937cc68f3d494812b31ef493a1b5eb9f
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: c21283585f594b208cdecdbdb53174fd
- **47.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:948; state="uncertain"; refs: 143e73ae866141d5af22a273c27b6da3
- **47.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:948; refs: 570592efd55a4a6c9be7b7c297a2f64d
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 466c4f276e0d417a9523f92c48605482
- **47.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:952; state="uncertain"; refs: 225253c0ffdb43898c37749500f4d122
- **47.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:952; refs: fd60de169f4d40498dd7eb9955b35108
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e55344e352ea4cf3a4f9595202942ab3
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 12 times through 50.0s; refs: 43d9779daf82437580b54a377cef723e, 3fbf681b3ab44a96a18c4cb514913284, d8875d7dda2842a5bf362b1bc84f2ad6, +9 trace refs
- **47.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:956; state="uncertain"; repeated 11 times through 49.8s; refs: 306b7fa72e3149369c95e1c263a5742a, bac57f0ebf3e44cd9117c5e4747f59dd, 46ef5372ccd24fdba3cdd2acc63ae729, +8 trace refs
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: c43a11eba700461faca1997ddb36eca4
- **47.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13160, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_track_id="cpu-provisional:gga-1:blarglike:13160"; player_identity_confidence=0.52; entities=[]; refs: 4cc3303001cf4d1f9aaf1418bb703165
- **48.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:960; refs: e40527fa1abd4d8cb1069c03f5f9a79a
- **48.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13219, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="cpu-provisional:gga-1:blarglike:13219"; player_identity_confidence=0.52; entities=[]; refs: 29e9c609645d49e9ae9bb1a377740814
- **48.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:964; refs: 1c3b1299b31344f181d43d24fbae7267
- **48.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13285, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="cpu-provisional:gga-1:blarglike:13285"; player_identity_confidence=0.56; entities=[]; refs: b5830b9e07ec4332a2b8af8c316f0461
- **48.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:968; refs: a158166b691042b985bb1c287bab1bbf
- **48.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13285, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="cpu-provisional:gga-1:blarglike:13285"; player_identity_confidence=0.54; entities=[]; refs: e8b742b2af864c10ac9f8122857a3b99
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: ad0b4738e8044ed49162ccc22bc7a2df
- **48.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:976; refs: e7d1cdf18fa1497f9f3c274a179767ef
- **49.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:980; refs: b0632d59e39b4d9b94f98d01c12d1d18
- **49.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:984; refs: cd6493492a724bafb0fe305f7401d3eb
- **49.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:988; refs: 93670d02cbfb46d19887003482ec761a
- **49.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:992; refs: 7ec668105b064cec9fc0f4a32f1038b9
- **49.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:996; refs: 78eac99c2a344eb990519768b2cd2881
- **50.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1000; state="active"; refs: 3d3862f45837403bb6d310ba7723f4be
- **50.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1000; repeated 2 times through 52.0s; refs: 0a8d0d0bc28a43b7ab237969a329e8d1, a8bc43bb9fbf4bef858550507b139747
- **50.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1000; refs: a3d547a198714fd9b81fa28f01b87936
- **50.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1004; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 51.2s; refs: 2fb7952ea96a4e04980f4a57842dd1b1, 0a2b4e204ec94430b23f20d9d873aea6, 30aef9be472e4fd980c0ce9d29f1ee87, +3 trace refs
- **50.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowDown"; refs: faf9fb20e2a8448b83edd44c6e7b3070
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 55.8s; refs: 9ee40b8bab714c259f59e22dcbc692d2, 61ab5b06255442e4b2c33d8d3e5541a9, 7fb61c04de0f4dc6959ab9bd199b9ce0, +26 trace refs
- **50.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1004; refs: 2c397f221ef44c50857b88ffd4ab87a8
- **50.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 11f87093ee6242a186aab7ac2da7b04b
- **50.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1008; refs: 54b481c899f4407ea8f530244a6f50a3
- **50.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1012; expected_effect="produce the documented effect of ArrowRight"; repeated 14 times through 55.8s; refs: 7c3edfda0a424fe8b61ec8f5f394a67c, ffe7be271a324f35b26ffe4fc64ca3ec, 44d3f10639484e8c87c03780934c82de, +11 trace refs
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 64acb373d5bc42a6a94ec9213b8300e2
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a842b93b69864ef2abfa2ea07dd71fd0
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: fe1775b1ac1045e4ad87a4eddd2af491
- **51.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1020; refs: 161311adeb0d48bba9d28ebf6502892b
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: 36b5466fa9724812a3cfa7cc5cb8ea14
- **51.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1028; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 52.8s; refs: 9e0c165b894b44a0a1c4f51f27f1fac8, 1e4d38f6cb7c44388a3cc3a9f4230ce2, cb11a85819df48139ea803d031c9b8af, +5 trace refs
- **51.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1028; refs: 4914e11c347847cabe225023fc972826
- **51.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1028; valid=true; value=28.0; refs: 71ebf9d71e1c44e7979beffdb4d0bcef
- **51.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: a24e26d9064f4e50b938edf2b02a2244
- **51.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1032; refs: 469184d2451e4d1184109b35d0f30430
- **51.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d46bf5cbba5483eba5b0774439114ab
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 793543c85d31404dae04e043fd111803
- **51.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1032; valid=true; value=27.0; refs: b0b1fe9f557845cc8ff527af7902eff5
- **51.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 94af22f491574c1d967338a8147af3bd
- **51.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1028; reward=0.0; refs: c85acbd640c04cc18e6642c2db5677ba
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: b7d572e02a684e9789380ab857152d71
- **51.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1032; reward=0.0; refs: 07121a906ca746d4bec910ce66d7ca65
- **51.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1036; refs: 35b2e7f651de437391fdda9ce1198345
- **52.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1036; valid=true; value=26.0; refs: 7a64f180aa80491482922f02965739ad
- **52.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: 28e6344277854ff1977af73889bb5b83
- **52.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: e6d240d1494649a6b8599836ee26a651
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 0fe8aa0b24d1473dbf11fdfdcd8bfeba
- **52.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1036; reward=0.0; refs: 5d2f15c501b74a018b673b36e9e80df8
- **52.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1036; reward=0.0; refs: f99543e0a0a14513953dee0cba937573
- **52.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1036; reward=0.0; refs: 4d1362977ad447628b84be4d95f2c341
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: 45a5b0b8f4e9438480318fc6961a6062
- **52.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1040; valid=true; value=25.0; refs: a3e5f756dfc5421b8e41f2468e3c3a47
- **52.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: b6cda310a4b24cd1ac11e16569f9935e
- **52.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 2f6e9c5951fc4488b08576f3123fc12d
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 858cf6857c1d4ed997d042e80caedffe
- **52.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1040; reward=0.0; refs: 36d5e55ce529438490ab014b381942ce
- **52.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1040; reward=0.0; refs: 6e82c70ccf224f1ea83977e5183431ee
- **52.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1040; reward=0.0; refs: 00f1def54f9146e78b8ace55a046e1a4
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: eb4871eea66f46249e1d56d00e7d5ed6
- **52.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1044; valid=true; value=24.0; refs: 3f438398b30940d4b02c9e2f26320c9c
- **52.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 0409083a0bbb46f98029ca04f17b8db5
- **52.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: ceb28e44ead14e2982830c3db75eb247
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 18f918f0e3df432290b9e2fc3b411193
- **52.40s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1044; reward=0.0; refs: d89d3ae2b4094d84aee1987660822df1
- **52.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1044; reward=0.0; refs: 70cd7b5c5fe34a4f9739af5a59b6446d
- **52.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1044; reward=0.0; refs: 7785ebe6019241508dbb778f97295e44
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: feb60d561cbb48779c9f2ce69cfd35e5
- **52.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1048; valid=true; value=23.0; refs: f2e442ec01804348a703e29075239b85
- **52.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: 1abafe0414904103bf89c00526070e84
- **52.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 76dd270180be47c79ffc3ff02a7e81da
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 304ef2c7d71c4f1a9ad49901a70817ed
- **52.60s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1048; reward=0.0; refs: 4d00b3c333954d01a2db8b87e6029bd6
- **52.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1048; reward=0.0; refs: 374843af8b4f4cfaae014d8307c1bc66
- **52.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1048; reward=0.0; refs: 807601f0c3074f21991da7b09d9aa34d
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: 2e5f176c89a348ecac6371c6a1e4e767
- **52.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1052; valid=true; value=22.0; refs: 623c5a38523d46beba3d3833bb580428
- **52.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: f747e55fcfdd4c43b1792785534c7d33
- **52.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e5eea549f2c463cbeb894db2780b964
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 2827e4cfb5af4feab662ce1c899c06d7
- **52.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1052; reward=0.0; refs: 427eb7340ec645269ae7ca32eae65244
- **52.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1052; reward=0.0; refs: 132713891d144335916f25d4c4d09b7a
- **52.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1052; reward=0.0; refs: 0236b779f57d4ff1aa781da5e8de324a
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 09694b5f1e404de8b91166e4e6fbcae5
- **53.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1056; valid=true; value=21.0; refs: 115209e0dba64276a0daed1c7be96c94
- **53.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: 22343a4a32ad4f9ebe8ba0de12d40092
- **53.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 3728ad4efa6b4322bea702503227b731
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 34f4b4a490514691ade1e90352a91eff
- **53.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1056; reward=0.0; refs: 9fc3ae1bb9594095abd55136b4f45872
- **53.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1056; reward=0.0; refs: 17b7fde2812d4451ba142ba174c029a5
- **53.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1056; reward=0.0; refs: d430450c7ffc436ab7269eae0847f168
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.2s; refs: b65d4b113bba4213a585b9e445fc6fa8, 9055b43b922a4843a7f805d53c318b39
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: 122c5f86178d4734bc6676e486d95d87
- **53.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1060; valid=true; value=20.0; refs: f1870535fd334a66b5f53389c140f801
- **53.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 678123d1e48745ca8dcb9059d3d65a58
- **53.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: c8c85d0463b1435c8ce8e0f2c8e2b891
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: 3d117ae7698349bd9c8313955d7b366d
- **53.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1060; reward=0.0; refs: c79bfa087d0f4796b23ef5942f85ae5f
- **53.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1060; reward=0.0; refs: 4a07ddc2ae364f34a4db08f3ab2bf6d0
- **53.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1060; reward=0.0; refs: 9b996141da5849a9bfa7acde3fd75bb7
- **53.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1064; refs: 2b0ee288ec0f4945990108843677481c
- **53.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1064; valid=true; value=19.0; refs: 949c2cb646ec4cf28f69cf79ee32645f
- **53.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: f9ccb31c756646a89827bac2baf069fb
- **53.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 4c0c33f6e6374413b5f4022bb75d9605
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 0a65db330d2c40e0866ff906e961cdec
- **53.40s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1064; reward=0.0; refs: bc9cb88113b74017883b5292bbdb16ad
- **53.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1064; reward=0.0; refs: 4f1d33f915924b2a9af6d5bc2d0ba325
- **53.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1064; reward=0.0; refs: 079ff08ee0da4300bf513c146a4e9aff
- **53.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1068; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 54.8s; refs: a3686c08cd28485e81faa93f5fa4cd0e, a80680ff5d7a4251b852169c8d880067, d3c3342c94a848dfafa566cec4c99f4d, +5 trace refs
- **53.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1068; refs: 1da55545b38b4c1fb979d57b724a11d4
- **53.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1068; valid=true; value=18.0; refs: 674fbd1b7052465d9cb5d842f19042e6
- **53.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 714646971ab54ccea74b54a5a255b12d
- **53.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: ad7adc4b98b64cb6acb160ea8ff15021
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: 14fec4b3196c411387e8bde27fa7ecea
- **53.60s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1068; reward=0.0; refs: 27ab89624a9a43fbb0c7c231aa268d55
- **53.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1068; reward=0.0; refs: e7926798b10b4fd2ae908a38a85a7d11
- **53.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1068; reward=0.0; refs: 7f94de96d3f847b1ab82c9050e32502a
- **53.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1072; refs: 02c18c9b39414377ae54c622db42773a
- **53.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1072; valid=true; value=17.0; refs: d583195f0add4deeb1e086b5841c5b9b
- **53.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 8e7fe81cedb043e9a1cfacf47fab90c1
- **53.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 00d63aee0fca49889b2f85a49e90b392
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: ea790947b186477c808d048b179bf0af
- **53.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1072; reward=0.0; refs: 42e8a7691cd4407abec2de73089ebcdf
- **53.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1072; reward=0.0; refs: b6e2ccfe6707425c9019a34c854bb03d
- **53.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1072; reward=0.0; refs: b3f8547206e3424ba8d5b5351df5eeca
- **53.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:1076; refs: 6bc0a799f6334beea1289d18c77d7d27
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 6404d20792b845b6ba3736569c808f15
- **54.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1076; valid=true; value=16.0; refs: a1d24291e3784e46867e51b9ad9a5e06
- **54.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 28d761f97d3045388901758a74a6ae54
- **54.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 06c9098b99c14956830f1f1b6dfdfdd5
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 7571d070737e4cabae2921f41685ee21
- **54.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1076; reward=0.0; refs: dd39e1131477448b916a08e4e5e37a9d
- **54.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1076; reward=0.0; refs: 7617cc22104d4eecb60a9365fb7b8074
- **54.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1076; reward=0.0; refs: 39bf7df501944af9bbfca4830150aba9
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 94b537b6d6154045a4131f239e79c161
- **54.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1080; valid=true; value=15.0; refs: afdfae9c840a458a99a0ec249b01ef75
- **54.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 7affcdeafd6b4df1bf351bef564c38eb
- **54.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: 6fe5a62f5f9947bfaebf59df88e8bba6
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: 0cbe42bef0ef47789027f7896f10e33e
- **54.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1080; reward=0.0; refs: 37ac89fa63bc4937aa01c7b3e616eac8
- **54.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1080; reward=0.0; refs: 8537aa1bc20c4c7e95a571aa114dcbbf
- **54.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1080; reward=0.0; refs: 88d5dd07aa1144eab5f483fba2ca4a16
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: 256700bfc96e402ba8d2e2cb9f61b87b
- **54.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1084; valid=true; value=14.0; refs: a5931b8a1a02432685eba0322fbc6649
- **54.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: b86ee8ec419b43f9b8ed88b46b18d666
- **54.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: 62371674577049f085b474e7214403f7
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: d1c1a2f01c724a2390b553aab39da9cf
- **54.40s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1084; reward=0.0; refs: 105e0e67e236486bb3760f96c26ea052
- **54.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1084; reward=0.0; refs: 8707dd636f334d3697e4854fa0d34678
- **54.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1084; reward=0.0; refs: ef6f7d558c3c4148b26a95517f4785fd
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: 6bfa817844c849daaf873820fd6d0135
- **54.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1088; valid=true; value=13.0; refs: 5e90cd7ab415466a9d405548691df45e
- **54.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: 1badcc99286a455f897d3a88ab755ec3
- **54.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: ec5e6ccd076f48d29c713196520354ea
- **54.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: 798b28c8ca5945f1a01056c4eff31992
- **54.60s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1088; reward=0.0; refs: 90a5a779d4f448b0a4d1543f596b4c1f
- **54.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1088; reward=0.0; refs: ba5615a3d4ab419da791229f77873dbf
- **54.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1088; reward=0.0; refs: a64168a3628241fbb7a7c44665b29d2f
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 186bb3ad5bd64299a59d0f7ef15a4ca9
- **54.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1092; valid=true; value=12.0; refs: 70d849c9c21e47d9b192f66f619ede03
- **54.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 6be46017e32b4465a45accf98441e4bc
- **54.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: ee297f58a89a4e159c790c302cf361ce
- **54.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: c0ba7d45c0c048ee8f0b1c0483087ddb
- **54.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1092; reward=0.0; refs: 71c079da9ff94d249f2985095aca5c43
- **54.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1092; reward=0.0; refs: 6bc076e29c2a4d84a6313054ea2e70dd
- **54.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1092; reward=0.0; refs: d9abdefe1c2a4d619f5e9f2fe8e7daea
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 41bd87176b3c4023b4275e3eabfce1ed
- **55.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1096; valid=true; value=11.0; refs: 59c31bec4705435b9f82953c8e480f8b
- **55.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 831c06d5143649d288b94ab193ab815a
- **55.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: 5b672bd6c3cf42b0828ddd2a5042e1fb
- **55.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: 3ed5fa43cf014e9ca33fb6172d02082f
- **55.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1096; reward=0.0; refs: d11cd50a10e0435a88a009f3b6a6265a
- **55.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1096; reward=0.0; refs: e6503331db164d089fe638bea2b35b7f
- **55.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1096; reward=0.0; refs: 42cf6dd5c82349b58d8e6ca6fc14c279
- **55.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 55.2s; refs: d5d6fe5d64e64b0abc4053dce63d2d9d, 22b27b644de34e739a4703855ecf1c2e
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 6fe47c3d355742c59dfc601307f37bac
- **55.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1100; valid=true; value=10.0; refs: 9508dac5fc994fff8ffbe71393845c5e
- **55.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: c0d9ec7f820841fe94b60dfa97a43a12
- **55.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: ea3d3ef38e994b4cb6296ce1e5df1632
- **55.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: 43c3160a60d943829e9c3fd4ab590031
- **55.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1100; reward=0.0; refs: 2f8573ba6a1543b7bf78d1f6397ec6e2
- **55.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1100; reward=0.0; refs: cb12450267a24750bc4eabfb789793b9
- **55.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1100; reward=0.0; refs: bbb6ad3834cd4dc7ab9c57ca9717d6c7
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: a7fbc95198404e78a15459b9fa5f7993
- **55.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1104; valid=true; value=9.0; refs: 99da015b9aa444c9b94ed4e3ed318fc4
- **55.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: daa2ebaa9496484ba56fc8a63fda7b80
- **55.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: f7226b2a339446cba45b97a63f7af830
- **55.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: 83ad2a0146d142c49de8de4df183e788
- **55.40s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1104; reward=0.0; refs: 71c0d4254f5e443ea824757c60663d4f
- **55.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1104; reward=0.0; refs: db08b932144b4fd5b44fd93c562b3541
- **55.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1104; reward=0.0; refs: c7a034afa2404488b16ea42418b145b6
- **55.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 55.8s; refs: 4385d4b3a7b44276a5f61caa51b91d8c, 8dfe18142c804c0783455456fa646674, df42aa757192417da1ab3a7d717354cd
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: 940e21d5f71444f28acd8f1bf57b2d3d
- **55.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1108; valid=true; value=8.0; refs: 8014243ee0fe4efbad597b19643a9df1
- **55.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 308bdc6cb5b34107b13f18a1b76f3fba
- **55.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: e6e40d495ec0437186d24ade45688f21
- **55.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: d742fb8e6a7e4b6087497554cdf3dd7e
- **55.60s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1108; reward=0.0; refs: 95bf66075898431fa351d28ee52d1c90
- **55.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1108; reward=0.0; refs: 3d98960c4d274d2ebdc5dbd8a2634e82
- **55.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1108; reward=0.0; refs: e8f24f623d934353b06f12695b21a41e
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: cdd01a951e2d4921bf8c067f960eda2a
- **55.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1112; valid=true; value=7.0; refs: 3d2968ecc04a4f18a63302aa1a493e52
- **55.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: e75d05c632f044d8b2a13c579d1aff85
- **55.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: 08ff6508a70d4ce285a8662286af9646
- **55.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d058c1bac6e48c18d7678b389fd2391
- **55.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1112; reward=0.0; refs: d41e7d99a02a43788a2e828c037bb798
- **55.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1112; reward=0.0; refs: 3e2a279860b344959c348b9185c0ec3f
- **55.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1112; reward=0.0; refs: e95bae620d84413dafd7ad79e9c13684
- **55.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1116; repeated 2 times through 57.6s; refs: b7e82eb0647449fe97045810da6228ba, f5ccd06cf81a446585244a1601920902
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 7c914bf14eab46819eb7297dc3579471
- **56.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1116; valid=true; value=6.0; refs: 1d85cc1d56ca454a88e52dad2964fa6a
- **56.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1116; valid=true; value=1.0; refs: fdcc2253624f464d8e460a89d9512d6a
- **56.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1116; reason="extraction unavailable or outside expected range"; valid=false; refs: a2f691957f3843b5a2da2c2f587916a0
- **56.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1116; reason="extraction unavailable or outside expected range"; valid=false; refs: a8e7310f34a9443b867758aec8a19237
- **56.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1116; reward=0.0; refs: 65f3293419cf4cdfa7b198ff3290a3f2
- **56.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1116; reward=0.0; refs: fa6a6800a0ad424f87f83baa83d86d24
- **56.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1116; reward=0.0; refs: 18d3349c115142749646a297a1c166f4
- **56.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1120; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 56.2s; refs: a3293eb22d634a29b4fb964bb5dd15a8, f03647481b4240ef82dc6b7e2af5716e
- **56.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1120; expected_effect="produce the documented effect of ArrowRight"; refs: 38b182911b6942409c0097c9e26b0b91
- **56.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1120; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 57.8s; refs: becbace498274f228a193867150736cd, 9b5537d9587045df9f0b79a1e6bdc2b8, 30ffa780ab844437b70e44ed1810b5e3, +7 trace refs
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 92f53c342e594c92b54333887218e481
- **56.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b7b233c48eb24564a24cf3b0394a6c70
- **56.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1120; valid=true; value=5.0; refs: 496a566981de4f4faf5d4e1e04c963a7
- **56.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 537fa0a7c6974edeba5cecf9e151ce68
- **56.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: 51cb52dd2099431ab0d08042159fa1af
- **56.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: 28e2a82e33144393bee5c43fdcc84e82
- **56.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1120; reward=0.0; refs: 635f2fb653b94f47adc8a7d8756140dd
- **56.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1120; reward=0.0; refs: b55c10f63efd40b8845452ceb33df34e
- **56.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1120; reward=0.0; refs: af7e07ac8f414e019d637a14e14f181f
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 17dc8d5e7db849c6ab466b6802d41994
- **56.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1124; valid=true; value=4.0; refs: 6cb71b61fc344528a58f55c7190fa466
- **56.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 127fcb2e22a64f18ba11bc83deca7bc9
- **56.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: a61817fbb22d4bfc8e89efb07d3281d6
- **56.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 94d53c327e4c4586ba842244b2e645f2
- **56.40s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1124; reward=0.0; refs: 4dc9255b3ae64904a309fb5331fa8e3c
- **56.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1124; reward=0.0; refs: 3215f0aa167644ad90cdeda49be4a371
- **56.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1124; reward=0.0; refs: 6cdc012a361c44fea05944b5dc204cfb
- **56.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1128; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 57.0s; refs: 63efd52fcbf04f8488193005e587d6b6, 1fd74ad7890440f1ab15b628c8a51b99, d7c45ad10d9c42ac9aed753456b2f42d, +1 trace refs
- **56.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1128; expected_effect="produce the documented effect of ArrowLeft"; repeated 5 times through 58.0s; refs: 7586c3741c8e4882be4b5fe2c4e05d51, 7db7c542450542af8d78331362ab3396, c56fba3024af4d57963c31fd376786cd, +2 trace refs
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 63a98cd2cd0b4678bb6158662b415505
- **56.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1128; valid=true; value=3.0; refs: 7120001d540245f7a241fb3f819a8de2
- **56.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 22a39685dc984739b9053b09090e2650
- **56.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: d01734a0b9604d18a4a6e4e7cf684864
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: 2ccec7d7b88b4037850c4e38cee914df
- **56.60s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1128; reward=0.0; refs: cf85bbd307694382b958d88afcede4fb
- **56.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1128; reward=0.0; refs: 9ac2547259844263a42b1fe3cf7f2b53
- **56.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1128; reward=0.0; refs: 5c226c9e928e40bc8dfce421c5883625
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 10f694125cd0480b967aae67e2630b23
- **56.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1132; valid=true; value=2.0; refs: 6c7a38a853824db7a7216798f32a9aee
- **56.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: c51c36c4a0d0449baac7a11ea18a40ba
- **56.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 5829018b99284c5fa8ffc62b09d6db91
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: d5c3814c764d499db4b7b29564ac2bb1
- **56.80s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1132; reward=0.0; refs: 649ad0c1816c42a2989ef0d2c93249a7
- **56.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1132; reward=0.0; refs: 989e24c43f9e4f2a8bc0831c4af64728
- **56.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1132; reward=0.0; refs: 9711837c04494830b02158dc8ea59b21
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 3ec25164b1b449c0935212fe510503b1
- **57.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 52cba4fd83f344f08908a56135bc33e2
- **57.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 25ca504910cb42d68c09177b8383986d
- **57.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 011400af80b845108ac9818f4bbba673
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: f8db157f4dcc4bea8e663c4e75ab4d10
- **57.00s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1136; reward=0.0; refs: 2ef35b362ee540e58750e02129978d16
- **57.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1136; reward=0.0; refs: 430bdcc9354a4c56ad2ee45dd519696f
- **57.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1136; reward=0.0; refs: 551c95a8163e4b81bc3846cc73d66d94
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 870722342bdb4b9bb6dd2771549c205c
- **57.20s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1140; valid=true; value=0.0; refs: c6b509115827410e94a8b47a405ecf5d
- **57.20s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 8c5c6ec71bd34a5daae20c5940e106e5
- **57.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b0cfbf1eddc4dde8b9725c16a5c0abc
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: ece4728d29d04225b1a99e4f01d431c9
- **57.20s | G5** reward.objective_event: battery_level; obs=gga-1:blarglike:1140; reward=-1.0; refs: 5c9957cafa84471c9dcf03065ff4c640
- **57.20s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1140; reward=0.0; refs: f983cb640fac45e5be2becc1c385e17b
- **57.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1140; reward=0.0; refs: 151ae11f4411492fb9d3384d41f4aca8
- **57.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1144; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 14 times through 59.8s; refs: 221836b97dc24b3495526153f7383562, 392830119c8f475d998af3d517dbec3e, 0d937dc8c6544338a09c72d1c285d70d, +11 trace refs
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: fc625ef921524612b617e0a0477d6b1e
- **57.40s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1144; valid=true; value=0.0; refs: 39b4b92fb30a485bb740e1a29edd84db
- **57.40s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: ad0137b57f764c6cb7d658da09f48091
- **57.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 3d814bebca17413bb2224ea580f501ac
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 7d8febe366294969b18b6f245979c74d
- **57.40s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1144; reward=0.0; refs: 2b00e388c96e4410b78039cc8b276871
- **57.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1144; reward=0.0; refs: 7f340ceb90fa4097926ab4587b873981
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: 0591316a88554a25b7caf19c61e7aa72
- **57.60s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1148; valid=true; value=0.0; refs: 3f4f247978db4ae4a49419988630c99e
- **57.60s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 61f3f2059a5c4bf1a90fe7b591c98339
- **57.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: d87fd8cf74254f48bef5d53551b36c9f
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 3fd74558b9ad45479f90a86018e1a18c
- **57.60s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1148; reward=0.0; refs: 5a0e73a9c8bc44ffaf20dc0980adcc04
- **57.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1148; reward=0.0; refs: 7fac801bf8b94294a2f1807f6b5ea0cd
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 3cf453b3fc48438c8629bbf17b6975e8
- **57.80s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1152; valid=true; value=0.0; refs: bf7ebee4f2f246fea003aa29000ae9be
- **57.80s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: 88b53fb2ed2b4d28b2ec663ffb5ec2eb
- **57.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 208d0b5d13cf4c14a5300ff2a28f051b
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 4baa596173c44a26bfd887794b4938b2
- **57.80s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1152; reward=0.0; refs: 3b02adcf67794aa793a769318636dc18
- **57.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1152; reward=0.0; refs: 2d181bd2757442628f5969f57c7c6a70
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 634c0eb4069e483e9bba9414ecfed8ae
- **58.00s | G5** reward.indicator_measurement: battery_level; obs=gga-1:blarglike:1156; valid=true; value=0.0; refs: 7e2268c3c16e43ff874df1c2c8261dc8
- **58.00s | G5** reward.indicator_measurement: nutrient_count; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 9da067d2bc5f4bd2bdf6d379125bb824
- **58.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 53642b010ac64aff8241e27ef6718230
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: ec7d2939e21c4da39b0bd4de3919671a
- **58.00s | G5** reward.objective_event: floor_number; obs=gga-1:blarglike:1156; reward=0.0; refs: 992920d45cb84dd7a3a1ca3c2f9afb5f
- **58.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1156; reward=0.0; refs: 0ecb50e8c6fe4473b3c832717767513b
- **58.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1160; state="success"; refs: 32f9d0b1102242e99c86ec2cbfe906f8
- **58.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1160; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a32ee22de8ab478da88520759e512ffb
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: 0d21793964484ad5a1bbb83053d84f06
- **58.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e5579cdd9ad9489db7c82fcb38497b51
- **58.20s | G5** reward.measurement_skipped: battery_level; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 21e1773827774fa58f0c861539362aa4
- **58.20s | G5** reward.measurement_skipped: nutrient_count; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 53d0f8ca83134c91a377ea55a5e228b9
- **58.20s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 23729157c0904de0b954e39a15b5ab56
- **58.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1164; reason="lifecycle_epoch_or_applicability_changed"; refs: 50cae8dd6ea144e58fcd261f2894b97f
- **58.20s | G5** reward.measurement_skipped: battery_level; obs=gga-1:blarglike:1164; reason="lifecycle_state_not_applicable:success"; refs: 8e6807ef31d141fd8f5e3db53e56c151
- **58.20s | G5** reward.measurement_skipped: nutrient_count; obs=gga-1:blarglike:1164; reason="lifecycle_state_not_applicable:success"; refs: 4426227674594c64ad91793bdb25c2c0
- **58.20s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1164; reason="lifecycle_state_not_applicable:success"; refs: 6ebc8074bdc64ce5b7ead2d1f15e9eaf
- **58.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1164; reason="lifecycle_state_not_applicable:success"; refs: 959c0293fccb4370adc16af0c72a58a9
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: d34b5b2e2b684728bb4e33806e6a10b4
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 59.0s; refs: dd1532c571164645801cf77cea9a156a, 64d10f53f50a4513b83657d7f43facd3, d139264c86fe48628f400f3d9b566d93, +2 trace refs
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 4cff48ace1084e04b53bd948a971fad7
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: c73ef776545e49a6b8f7c035ac1b4da3
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 5c06aeba03a24bef88143ce3727eebe7
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 0fac7e8a25884200ab9944c831c8d4ec
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 7b12105181854ff7abca7b960e2815c3
- **58.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1176; expected_effect="produce the documented effect of ArrowLeft"; refs: e48e756250ba41fba7757b4611b4593f
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: f7fceae38bc84db096ebb6ba4746c785
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: a158dd2239604d2bb8c916b0663209e2
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: 7b8cef82011b4453a25d9e63b0c9d8ea
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 2a942024bd7446c6a4fb4e30f93af72b
- **59.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: 3854e4d87dd24148b279eefd443ff9a6
- **59.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1184; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 59.8s; refs: cc49c2fa7a9f4683bc064eb230447ce1, a9ce434301d640e1bdffd06393402b73, 635805159abf44d4acf93f03dde3296c, +1 trace refs
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: aa297dd119324714a18993476c2957fa
- **59.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 81f7c8989f5f41b5b9e40e25605683c4
- **59.40s | G5** reward.measurement_skipped: battery_level; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: 5afa5b740c954b62bc0c18625a26066b
- **59.40s | G5** reward.measurement_skipped: nutrient_count; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: eb035c3f27294854b78f019fdb88bf31
- **59.40s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: 912c871a00bb437baf31494d7758e789
- **59.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1188; reason="lifecycle_state_not_applicable:uncertain"; refs: f13a5dbce0b4484c9814f6dec70f7501
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; refs: deb748e2c0e744c38ae4cc24e71cc4e7
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: f39142e96d354717bb1a17d382a10ad1
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+55 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d52a83e7170548c998c38fee91dd746c
- **59.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1192; expected_effect="produce the documented effect of ArrowLeft"; refs: f8433f22f2434bf0a8ca83adb31cceb4
- **59.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1192; state="uncertain"; refs: 85ab5bb605834b36b3f48e65ea904ef4
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: c2844c03ee6d440dba3338310b2ce0ab
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=55 (+3 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=55; refs: ba489b9b33f54e61ac758ce1359722f9
- **59.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1196; state="uncertain"; refs: c680bc08fdf04322a980ec25a94d6c77
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: 83b038e44c874ccda3e83d63f7d13ddb
- **79.99s | G4** Inputs released during interruption; refs: 5e733d1e039d40f6a7643e6b3cbdc23f

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 1, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `43.916s`; investigation duration this resume: `238.584s`; cumulative investigation duration: `238.585s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1387.639s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | incomplete | incomplete | 66.15 | 200.0 |  |
| V887-01 | incomplete | incomplete | 67.593 | 200.0 |  |
| V887-04 | incomplete | incomplete | 52.421 | 200.0 |  |
| V10-02 | incomplete | incomplete | 52.421 | 200.0 |  |
| V887-03 | deferred | None | N/A | N/A |  |

Codex reported 5 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


