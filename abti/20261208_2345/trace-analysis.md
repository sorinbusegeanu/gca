# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.38", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 101.58295906148851, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65e57a11e9784acbb2db4e6cf80dbdb2` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3fef78bd80d9481bb6c05f77cf5e5f4f` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2b453bcfe14f40c7be164e2a25c1dffd` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a5b484c9d8bc4ba09f25aeb9c5f9c5df` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `053f8553a37e4acc94f6af7df4acb3a7` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e13709c19064174861515843bf7ba8a` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be81a22ea76b43458a2a1e0d0e60cf0d` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `14f874037eb847a4be649486a0a48ea5` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `30022f5958314f259596b3490b12fc39` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dab5a8f276ba4f29984586fbdbbb268b` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `26e1d6e13a3c4ff3a32a0a5ab594b37a` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a68416d04ddd4c7fb1e2ead78504e4fe` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 33, "motion_identity_observations": 33, "physical_input_events": 272, "semantic_identity_observations": 0, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0a77d3fe978e4afaa4d512fb383a142d` at `17.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca7d3d807ea447388498cad5cedb928d` at `17.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `530c39128f48420984c6621ddba0f7fd` at `17.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4420e202f14e488fbd818e80a2521084` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e0572a74b97440e38f41422b447463d5` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5ad6f212b05b4fb5badadaf1f40f6721` at `18.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1cb1c5ded86f4dd38c1ce41855c2f92d` at `18.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a8a92808ff6a485ea6be7914d6f947f9` at `18.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `69f901e8f1f94bce980442fd651296c6` at `19.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4467b9c3b780471ab31e417e472bf43b` at `19.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da63c5eec156453195c6d22ca5aeb150` at `19.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `92a00a9817024bb79ca009a1900e32ea` at `19.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2345_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.37"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6118, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [7.243270062026568, 8.308783235959709, 30.478513035923243, 5.819776509073563]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2305, "prompt_tokens": 75255, "total_tokens": 77560}}, "bytes_written": 21726802, "dropped": 0, "dropped_essential": 0, "events": 6056, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001438900362700224, "instrumentation_overhead_s": 1.2408428011694923, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.20430665963795036, "total_instrumentation_overhead_s": 1.2408428011694923, "trace_bytes": 21726802, "trace_writer": {"bytes_written": 21726802, "dropped": 0, "dropped_essential": 0, "events": 6056, "flush_complete": true, "flush_duration_s": 0.0001438900362700224, "instrumentation_overhead_s": 1.2408428011694923, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 17, "saturation": 0, "serialization_s": 0.20430665963795036, "total_instrumentation_overhead_s": 1.2408428011694923, "trace_bytes": 21726802, "write_errors": 0, "writer_busy_s": 1.1639208398992196, "writer_terminated": true, "written": 6056}, "write_errors": 0, "writer_busy_s": 1.1639208398992196, "writer_terminated": true, "written": 6056}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075539, "p95_s": 0.0853, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.014810871805967575, "p95_s": 0.01716087304521352, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.111237, "p95_s": 0.1238, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `368132cb777a41b696d8867e2087f7e9` at `79.48065088898875s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3104220910463482 s; successful requests 298/298; stage samples 1188.
Value: `{"recommendation_age_s": {"count": 294, "mean": 0.28536891542631676, "p95": 0.3104220910463482}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 294, "mean": 0.28536891542631676, "p95": 0.3104220910463482}, "inference_s": {"count": 298, "mean": 0.07016142059841049, "p95": 0.09980204794555902}, "preprocessing_s": {"count": 298, "mean": 0.023425048345703033, "p95": 0.06959737802390009}, "queue_s": {"count": 298, "mean": 0.02738376808213695, "p95": 0.07436984591186047}}, "submitted": 298, "successful": 298}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 294, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 7.7760265, "p95_s": 30.478513}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.605765737011097}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.29966329966329963, "lifecycle_s": 59.39999999999999, "observed_s": 17.799999999999997}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 15, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 7.605765737011097}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2345_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 7.34638395300135, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.014009730075486004, "provisional_before_first_decision": true, "request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "stage_timings_s": {"commit_s": 0.08725851005874574, "eligible_wait_s": 0.0009789500618353486, "inference_s": 7.24327, "request_preparation_s": 0.00028058700263500214, "route_to_request_created_s": 0.0006641289219260216, "scheduling_s": 0.01209198497235775, "validation_s": 0.0004747119965031743}, "validated_objective_delay_s": 7.344284355989657}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 86, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2345_r01_01_blarglike_blarglike", "guidance_event_id": "d5f2759a47ae475fb5603571c72aa9f4", "guidance_request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2345_r01_01_blarglike_blarglike", "guidance_event_id": "61cc0363f1c44d0fa10495b886f637fe", "guidance_request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2345_r01_01_blarglike_blarglike", "guidance_event_id": "407038c93dfb443cba965b3e7321cdb3", "guidance_request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2345_r01_01_blarglike_blarglike", "guidance_event_id": "34b533174cd54e5baa38c92f33b43612", "guidance_request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2345_r01_01_blarglike_blarglike", "guidance_event_id": "a3fab924aff74944866abcdce842b5ef", "guidance_request_id": "cf15dbf0ee9c430fbfe9c7b585210bac", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d5f2759a47ae475fb5603571c72aa9f4` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61cc0363f1c44d0fa10495b886f637fe` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `407038c93dfb443cba965b3e7321cdb3` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `34b533174cd54e5baa38c92f33b43612` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a3fab924aff74944866abcdce842b5ef` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e352876e9056429d951b2a2cfeb9c567` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2913db05216475fb2c2d34fbad7778c` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3166e52aed04fa9ae8b72cfea99bd77` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b6ba2f10093449aaafa772aaa53662a8` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6717babaddfb4c5588ca495ac23db9a0` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f16718816b094f79837e144c4d445131` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `61b7c0f133c74c918176764de7eb439e` at `8.2s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 173}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 58}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 58, "invalid": 0}`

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

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 232}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 58, "pairs": 0, "reward_events": 0, "score_samples": 61, "uncertain_measurements": 58}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 429, "malformed": 0, "scene_transitions": 0, "trial_events": 429}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 224.96 | 0.0093843691897166 / 0.011919819051399827 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.2321722575186012 / 0.25405224598944187 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 298 | 224.96 | 0.09463199718320905 / 0.1517172820167616 | 298 / 0 | 0 / 294 | 83 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 294 (100.0%) |
| Strategic LLM | 5 | 3.774 | 12.96258575 / 30.478513 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.0093843691897166 / 0.011919819051399827 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 298 | 0.09463199718320905 / 0.1517172820167616 | 298 / 0 | 0 / 294 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 294 (100.0%) |
| Strategic LLM | 5 | 12.96258575 / 30.478513 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/294 | 0.0% | no attributable action-effect or objective-progress evidence (211); recommendation rejected without an execution outcome (83) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 148 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 140 | 140 | 0.0 | 0 |
| 60.0–79.48084754892625 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `ac8733fb438a45f890addc9e39291ae8` |
| 1.2 | 0 | 0 | 0.0 | 0 | `a35c9943ddb2493cbc921c68a4422764` |
| 2.2 | 1 | 1 | 0.0 | 1 | `08fc9d5a2d69404bbddcd8d2e492f5f6` |
| 3.2 | 1 | 1 | 0.0 | 0 | `6a32168fdb294efda312f528d25b3a82` |
| 4.2 | 1 | 1 | 0.0 | 0 | `5f545cac5956456884e3484004228748` |
| 5.2 | 1 | 1 | 0.0 | 0 | `aa8f0933387345889b4eb23930b95680` |
| 6.2 | 1 | 1 | 0.0 | 0 | `1e1a7dbe9907446194be55274b3fe76e` |
| 7.2 | 1 | 1 | 0.0 | 0 | `f5350612e3d047d5925af036dd3a75d3` |
| 8.2 | 1 | 1 | 0.0 | 0 | `45c465d617fa4925a21e127ac67589a6` |
| 9.2 | 1 | 1 | 0.0 | 0 | `2c985aa85aed49ff8a8d0e1c2ff1fb3b` |
| 10.2 | 1 | 1 | 0.0 | 0 | `bfdbd077a4a84ff5b48a97080f4c267b` |
| 11.2 | 1 | 1 | 0.0 | 0 | `6f8a045ea2c5472cade58c157b41e61d` |
| 12.2 | 1 | 1 | 0.0 | 0 | `7c1dbd5bcde74ec0be28ba400b8a6932` |
| 13.2 | 1 | 1 | 0.0 | 0 | `68345c22db2c44f594bf5cb30f081e92` |
| 14.2 | 0 | 1 | 0.0 | -1 | `f6b802cc0b584c8993eb746d470fd8dd` |
| 15.2 | 1 | 1 | 0.0 | 1 | `6200a1ce00474b97a18ef5d034cc409d` |
| 16.2 | 1 | 1 | 0.0 | 0 | `c2f7610dd6f04fceb7eda0a2ac06e044` |
| 17.2 | 1 | 1 | 0.0 | 0 | `b98e0f17f8f54914925afdcd7be0e52d` |
| 18.2 | 1 | 1 | 0.0 | 0 | `0189437e8c0f492c81bfa7d656bb62d6` |
| 19.2 | 1 | 1 | 0.0 | 0 | `abc875c1932444ada1ca4c3fc294e635` |
| 20.2 | 1 | 1 | 0.0 | 0 | `4022be961eb042849a6fdfb24820e84b` |
| 21.2 | 1 | 1 | 0.0 | 0 | `d54abacc15ac4e98b69d3b6f2a5dc685` |
| 22.2 | 1 | 1 | 0.0 | 0 | `f46ea4593c9744dd917f0f0c6117ad79` |
| 23.2 | 1 | 1 | 0.0 | 0 | `2e410e50494f4d548ae70a16358dce05` |
| 24.2 | 1 | 1 | 0.0 | 0 | `3271cc000aba4d65bbd78c6dfdfc2c2d` |
| 25.2 | 1 | 1 | 0.0 | 0 | `5199cc849a3c45e99816adaf951075d8` |
| 26.2 | 0 | 1 | 0.0 | -1 | `5d2c9d1c79694251ba624389e50d2c1c` |
| 27.2 | 0 | 1 | 0.0 | 0 | `44d24175c7044c478e8ec418b86ddb8d` |
| 28.2 | 1 | 1 | 0.0 | 1 | `9479441eefe34c7b9cf1f3ec2d58b3b7` |
| 29.2 | 1 | 1 | 0.0 | 0 | `4ee35c65172e477f8817c06651f49634` |
| 30.2 | 1 | 1 | 0.0 | 0 | `d0157215c4364cad83d28df4856080a9` |
| 31.2 | 1 | 1 | 0.0 | 0 | `55786e6168764360a5b4e1991ba40109` |
| 32.2 | 1 | 1 | 0.0 | 0 | `5268f2233ee64a1db5af71cb0430c8ba` |
| 33.2 | 1 | 1 | 0.0 | 0 | `eb65d3b8614742d292cf0894994f2c0c` |
| 34.2 | 1 | 1 | 0.0 | 0 | `96dcaa0845514468a78abf58c0bdcfa5` |
| 35.2 | 1 | 1 | 0.0 | 0 | `01fc02910f50497a8eed6b4ffb1951b0` |
| 36.2 | 1 | 1 | 0.0 | 0 | `f0708a4d60c0469a91510dd8cdccf5cd` |
| 37.2 | 1 | 1 | 0.0 | 0 | `9fc97bc80e1c4fdeb0d8924fcc27f12e` |
| 38.2 | 1 | 1 | 0.0 | 0 | `dc90b1757a3d43f1bba6b2e32a16d43d` |
| 39.2 | 0 | 1 | 0.0 | -1 | `1f69652309a64375873a4057bb1f6874` |
| 40.2 | 1 | 1 | 0.0 | 1 | `3af8a521e0074a68b04dc229041f3429` |
| 41.2 | 1 | 1 | 0.0 | 0 | `a72a0c3b70154ee585faf71de099c4b3` |
| 42.2 | 1 | 1 | 0.0 | 0 | `2601cee613a74f76a4ae438f934065b2` |
| 43.2 | 1 | 1 | 0.0 | 0 | `f5fe769973554c67b058e26fa51bdfc7` |
| 44.2 | 1 | 1 | 0.0 | 0 | `01f2e3790fdc493bbbcc6792475d9934` |
| 45.2 | 1 | 1 | 0.0 | 0 | `3fd7615fa34348c5aa59f66a9a66291d` |
| 46.2 | 1 | 1 | 0.0 | 0 | `db188fca81e047c1b9ff102ebd36f22d` |
| 47.2 | 1 | 1 | 0.0 | 0 | `bad9b07592ff4b4aad520273909693eb` |
| 48.2 | 1 | 1 | 0.0 | 0 | `e3dc6d58d2194878aa0b586d9fbdcb4a` |
| 49.2 | 1 | 1 | 0.0 | 0 | `3b13273fefde43549d7fdb2e3d712945` |
| 50.2 | 1 | 1 | 0.0 | 0 | `443c0e0b1196441db6ba33992f87674f` |
| 51.2 | 1 | 1 | 0.0 | 0 | `01100a57f81640fda4f194db0e8ceca5` |
| 52.2 | 0 | 1 | 0.0 | -1 | `b5d192101e8146cda162571732899c36` |
| 53.2 | 1 | 1 | 0.0 | 1 | `e6519aec676542a982fcad6709d65f0c` |
| 54.2 | 1 | 1 | 0.0 | 0 | `aeb7117b70f240c58c8ee95e11e4bc33` |
| 55.2 | 1 | 1 | 0.0 | 0 | `39b5712b0acb4013b94287aebdf49fee` |
| 56.2 | 1 | 1 | 0.0 | 0 | `701cfa408fa84e80ab116c74296488d1` |
| 57.2 | 1 | 1 | 0.0 | 0 | `cf8c20773ed842db8c7ace23db406fce` |
| 58.2 | 1 | 1 | 0.0 | 0 | `abded5e1b8ae4c3e8d0fc1e3cfbe866d` |
| 59.2 | 1 | 1 | 0.0 | 0 | `b5c6fc951db14e738ddaf568f20a74cd` |
| 60.0 | 1 | 1 | 0.0 | 0 | `ddb986aef27b4ca18cf59b23444dcb73` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | e73ce89cb71e4191ab9f39e4c9dd5a4e, c10a0bf307684cea99dd4e22704089c5, 5773c6750eaf4f1bbad4aef7ffb304e9, 2987afe93c414849b7c53c4854d0a370, 12c692432e1541ef9246f4695fc61a28 / action:2ddac5e22c8f2383, action:88dec47c43791522 | e44ca3d725df40039f4a42da8875cb57, 38609f2e28154317b6119647ead36f55, 35253817b0054ac59d36ba0c7e951ba7, 21cd830d222a47658ab6549336e05a54, 7f4679893c064571add22111eb30d3f3, a3c553323d2241ca99baa8f46dc14679, adbb3a901212452999a2738fb5677e09, 98a5f9306c6d46229db3d72078ce5036, 141ea389f0f246449ac6f9931e67fdd6 |
| repeated_stagnation | ineffective | 0.9 | c10a0bf307684cea99dd4e22704089c5, 5773c6750eaf4f1bbad4aef7ffb304e9, 2987afe93c414849b7c53c4854d0a370, 12c692432e1541ef9246f4695fc61a28, 57232d8824854091afe6af4790db3a05 / action:88dec47c43791522 | e8015b9d76674f03a723870d49c42f8c, 21cd830d222a47658ab6549336e05a54, 7f4679893c064571add22111eb30d3f3, a3c553323d2241ca99baa8f46dc14679, adbb3a901212452999a2738fb5677e09, 98a5f9306c6d46229db3d72078ce5036, 141ea389f0f246449ac6f9931e67fdd6, 5e0dc56ac20245a1af9ecd361ab2f892, 993f34a2c9024fb891cc6d44c2e89594 |
| repeated_stagnation | ineffective | 0.9 | 12c692432e1541ef9246f4695fc61a28, 57232d8824854091afe6af4790db3a05, 2ca92e0e89d843ff8f0b2399acea6d24, ddeec6d929f54a65ac1a48857a8174fd, 0db584e283af4812a75b4182557f62a5 / action:88dec47c43791522 | f4f70535addb4ba8bf0193a4a801ab40, 5e0dc56ac20245a1af9ecd361ab2f892, 993f34a2c9024fb891cc6d44c2e89594, 9b57e60248e04af0b87ab242086aee98, 72adb1edea93408e97640cc8b053d82d, 922f457ec14c4b5aba77205d85732039, 00221371fce9402496e5e0e6d3ab8c41, 70966d4509cd4618bb86ce620d2ee7c0, e7dea020f1e44bb59951fd305f770d48 |
| repeated_stagnation | ineffective | 0.9 | 12c692432e1541ef9246f4695fc61a28, 57232d8824854091afe6af4790db3a05, 2ca92e0e89d843ff8f0b2399acea6d24, ddeec6d929f54a65ac1a48857a8174fd, 0db584e283af4812a75b4182557f62a5 / action:88dec47c43791522 | d3e8dc35cf604fa580ec98addd762a32, 5e0dc56ac20245a1af9ecd361ab2f892, 993f34a2c9024fb891cc6d44c2e89594, 9b57e60248e04af0b87ab242086aee98, 72adb1edea93408e97640cc8b053d82d, 922f457ec14c4b5aba77205d85732039, 00221371fce9402496e5e0e6d3ab8c41, 70966d4509cd4618bb86ce620d2ee7c0, e7dea020f1e44bb59951fd305f770d48 |
| repeated_stagnation | ineffective | 0.9 | ddeec6d929f54a65ac1a48857a8174fd, 0db584e283af4812a75b4182557f62a5, eb9122c14eea4be281a7079526b3bab9, 0e0a2a0eff874d6fa523173fc6586ed7, 1389534fec2545cb9a1ea3e3002de00b / action:88dec47c43791522, action:0d44223ff9a2d01f | b27017e9cf14450b84c3b712d0bac21c, 70966d4509cd4618bb86ce620d2ee7c0, e7dea020f1e44bb59951fd305f770d48, eb5ef66c76e04a7cbcd135b74da9d721, 93682bdca7854a83b4d0f3ec1b875b94, 523596373c404f4eac6e512252919d53, 7b17c5186cc14943a2670d2d3a95360d, f69502b14cab4c8199bf49ae97edd277, e0b3e4f2a1434912ab674b3b9e7d9721 |
| repeated_stagnation | ineffective | 0.9 | bb11d0874a2a4b17a45855706fcba342, ab2a3929799e4f04bde5e6bf9d891da3, bae259e205c04f69bb619195270f0e57, f9aadb40a4b24f3bb4351e5884168ca3, 0c84783efa844540a99e1ee4febe6e85 / action:2ddac5e22c8f2383 | 7248ff2a98a24b48b90fe93137e0c7d3, ea8d10ed1d904b9b9beb5f971c0c87da, 0b8f8bfa5f56438db902c268858dbec6, 208bf46ceedd40379ad0eed717456cbe, 67bb537e87aa4742af6d2c6e5d0052d3, 2a7d9037b3864e188ab3d43fbd1ad081, 7c6d99f4aaa94d0b98f1439a8b05a54c, c57f58d078704c56aa4e1b36cf4a998c, 2d3678f6f427426090c152de5119dabd |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ffcd202a82ee412492a5b9749412619a` / `gga-1:blarglike:76` | 3b6d918b3bbe48679279135c312290ce, 41d7cc9540744283a4edff93561afcba |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `36616330dc8e4ad1bf1e54ff7bbb72db` / `gga-1:blarglike:340` | f3fbeb9cef3347df891df390a5d85ee1, e83af8b7f82b405a9825ebaf5a67926b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3de9587678ed4da2ad1ecd688e4be9f1` / `gga-1:blarglike:344` | 2d2226a7f5704b38867508ca2771fc36, a28f1cd9b8e04d4cbffc943593c5ead9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `526ee82d92bb473aa0dd4f8d5b54d3c6` / `gga-1:blarglike:348` | c29a868ba696405b9aabfc58e960607d, aa19b415da154443aefde2972776debe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6085090cb36e4d999c0fbc4b303a7612` / `gga-1:blarglike:352` | 6c1ba427f14a4dda85c245aaafe725d0, 1c5ebe0de5374cc2bffff0f79d9636ed |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4c1f1c41bf634344aad29f448cd40971` / `gga-1:blarglike:356` | b7f715c3a952413ba14713eb2868f3a4, cc3d4913928941c68edec896bf24f8fe |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `00d999a9aadf4dbebfbad4dad322c2a7` / `gga-1:blarglike:360` | efc28f69f28a4a0aa11e62ba7bc53752, 2218391b3a8646b89a04ab82b7ec187f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e259a6443904496c9e3f191407651b15` / `gga-1:blarglike:364` | b8e0d399646145098b16f63847b9fcee, dd9d97e12e674c0188ab8e07478e6ea0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5f3ea067447045ecbb33c4a567e6ffec` / `gga-1:blarglike:368` | 49491fa3a3f249c6bf7b85364f333bad, 86a8a4264b5d4e018c0ed6f35cf56471 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `627edfae9e874f32a9832ae331e1b974` / `gga-1:blarglike:372` | 1c33152096f04f1d8af22729313577dd, 8b35135ad5c0434193a986c0fd5e04c2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cb6f5fb2ff64437eacc8f359ff4e51dd` / `gga-1:blarglike:376` | f88fc52618b04bd7a2b35782d6d63c75, e609237b0d6f4521ab3a3e2493f8a271 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9cd2edfa124a4865b900db6c68e42529` / `gga-1:blarglike:380` | 51d3b959f6c44e52a01f498d96457b2b, 40e23ef829be4b4aa9aa0427c0cbfb9b |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 58 | trace_explicit_signal | d517c34b4065475788543329c766ae76, 2d78624d6deb4889964a5c586f47235a, c5b7515a070044a2bb0823dcb614f6c0, a8774163d75e44c38083aa57dd1abc1e, 21e780c8f92148ef8d10011e5f1cff96, dc854d252b294fcda7d117698c547b4b, c7bcfb9a8bbd41849f7145be490bbd34, f10ae20c2c3d4fb393cef30f4bd45501 |
| stale_guidance | 1 | trace_explicit_signal | 368132cb777a41b696d8867e2087f7e9 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=294
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=2, discovery_retry_cooldown=1 | 115 / 173 | 111 | 0 / 0 | 2 | 20 | 0 / 58 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:success=39, alternative_visual_anchor_missing=74, lifecycle_state_not_applicable:uncertain=144, extraction unavailable or outside expected range=116, no_compatible_confirmed_baseline=4, unchanged_within_tolerance=111, lifecycle_epoch_or_applicability_changed=6, lifecycle_epoch_changed=2, reward_has_no_action_execution_or_trial_link=1 | b3de3a5d106947669bf15538cc6cca20, 6cd7dfee40b54f20b6e62c9a7a9af810, 7a962174be2d4a0cb581352c5354f42f, 413ce037e8c74910a00d1d72cbb1ee11, 32ade399fab84b15baafb9e3282e034d, bae1b021bd5b4f5ca42e276b64949831, db94f9b101a44d449b6219f8d4cd1a25, 2573fae030f44678b4f245e2b364dcea |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 179 | 6 | 89 | available (124) | no_positive_active_gameplay_evidence=119, two_frame_activity_or_title_transition_confirmation_not_reached=119, no_confirmed_post_dispatch_gameplay_input_interval=116, feature_frame_not_fresh_valid_or_same_episode_scene=91, current_terminal_loading_or_overlay_evidence_blocks_active=17 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 3 / 62 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=9; assessment_returned_unclear=1; not_sampled_within_assessment_budget=49.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2345_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 49a6c724af3447b6a0d7e551e71dacf8
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 1fded7d8e9aa48fd8f09ec9f351fcd95, 1eec7734b3384712a256056fdc85010c, c2f2997ef11d474dbe79e4bd145561db, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 9f47caa0e6b2401a9750d5b90618732a
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 46.8s; refs: b3de3a5d106947669bf15538cc6cca20, 7a962174be2d4a0cb581352c5354f42f, 32ade399fab84b15baafb9e3282e034d, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: c9299db8b0134d17b0d1efe599ccfb43
- **0.40s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: a68bc7d90064446aa2784c59cbfc23f2
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 65e57a11e9784acbb2db4e6cf80dbdb2
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: a091bf4815be4aa9b805dac736b2d254, bbd05eda891d4a2e9fc984426b446b8b
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 9b3a949445ef4805b65fd93dec6ffc22
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: f915d141fdc240a494951f9f49100a36, b7f50e5d23f74ba7b12698ebe3f9ae42, c7eb15e7fd584845ab1145ebeca6ce2b, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: ae4b38e36730473bbd51656d277777dd, 0264538398704b7eb13c2809fc94e5e5, bf15aaaa173b4a49ac5ac0e75b50c2d5, +2 trace refs
- **0.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:12; refs: 7c0df2bcbd034a37927730017e272bae
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3fef78bd80d9481bb6c05f77cf5e5f4f
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: 68fb63540fd146a0855101f45c6b82a1
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2b453bcfe14f40c7be164e2a25c1dffd
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 667f784286fd4e73bc9fca473031dc9d
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a5b484c9d8bc4ba09f25aeb9c5f9c5df
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 6f42b7f1ab1f4335b4d0ec36f3c5a673
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 46fa9a4966db4a7781754fa121034474
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 053f8553a37e4acc94f6af7df4acb3a7
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: bf0bd0840a1b4f50846a7be47e46f3c7
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: d0ccfbb9e0074889980d98f883d087a1
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0e13709c19064174861515843bf7ba8a
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 1750a1c5b6b34903ad64eb69560263cb
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: ca3a7f942fb84d158be7de322e02819b, 4122b13966f04949ac9ca4a4f2a0e6af
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: da5189e574574a32abcac9ff6da41a69
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be81a22ea76b43458a2a1e0d0e60cf0d
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: a651ed70d041432b8f899ab685347199
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 8fe4e0a4c8064e2bbf5db432f88dc609
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14f874037eb847a4be649486a0a48ea5
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b21670e073c941ccaa3510be4bfa4c64, ed27c6073cfb48d1972c82a42e9ffbaa
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 3111880ce1754a878ba5613fdba16d5d
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: af1d071e043a4e119293fab2a77ddf3d, 981c680f5a6a4003a992d1463ed2c9c7, fa513499107e4c2db8da02b44ab00b8c, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 0a61125ffea84063bdb3ea17589b6cb0, 2ba273bde31645a297ae21ccf3aad1e6
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: d3bd2c242aed4b94ad3c35993d9f2bf2
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 30022f5958314f259596b3490b12fc39
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 843baa38c6d748ecb2de1ce7e86d6dc1
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 9737939ad78241cb88b28d89d0461c81
- **2.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: dab5a8f276ba4f29984586fbdbbb268b
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 6410267263c74e568340d5028d5a2793, b11dc1e8fb9d4a7fb4b3754261af921b
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: a3f56011670545a192a903ff8a2d4c2f
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 51be8e2ac0474de38e60d0a094d9bf44, 0a196fb8d7ff4a9593b297650e270b45
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 8b1393073746418e845db7a374081e04
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.44; entities=[]; refs: 26e1d6e13a3c4ff3a32a0a5ab594b37a
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2225e60ba6914efdb2d0cb58b50322ec
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 0634e7e90642496993ad56da39b9cd85
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.44; entities=[]; refs: a68416d04ddd4c7fb1e2ead78504e4fe
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 8475cbefb06249699fd4ada0746344f7, d7d225e3906b45a78ab12149a310b0c0
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 35253817b0054ac59d36ba0c7e951ba7
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 2f79c2fe3bc649b68eb68de01432dacb
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: f4bafac907e04a1f80a78041877467da, 465668e00b1848158de47c0538e1ac42, ab4cad36245947b8bce5518971a0eba6, +23 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: e98ff89d8053427e9597657c3a5f01b4
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.44; entities=[]; refs: fc870bec18a741d4bbd0ea365044f4b4
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 48da35a855884ff1865c114b3f5d5f5d
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: 369f3c183394474ea92564efe268f2b9, f60d9561ff1748b3b086bcd6cb3170a7, af0ddd0679ac4f979f80d5420fbc2a65, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 6c00f70e1655424cb1eaa9fd3549c246
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.44; entities=[]; refs: 822499f0d03e45668de875e79988252b
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 24 times through 7.8s; refs: 6a3fe04fcc9d4077bdfee66b81723fab, 15163b2beb5c4bce97875cb0cf56ffbf, 83218262f6934233b35cea346321c911, +21 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 5.6s; refs: 2012bd3931ea4b05a5b192fd930d884a, 5ffaedc972ce4af9867bf84851f0086a, 077d451ab65149569739f66e53f2aee5, +4 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 824ca58073124b6294a1cb72d9009585
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.42; entities=[]; refs: 15ef174847064d08bdada6157cb0fa51
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: da5dcc0d3359440598053a3923cdc9de
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:463, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:463"; player_identity_confidence=0.4; entities=[]; refs: dab7956e224842a4be50df4f3522a473
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 46c558649e1149c4bd17e3dded0b3542
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 6e7fb2986d8e443d8c88cbec83900251
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 75bf947606014d5cb84aa8fb21ffc735
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: c719428892454fc0b0e4ef8a9094b969
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 8687eb03fef5473eaac35997dfcff281
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 78c56c4254204331b5c485b659a7ce6d
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 1f292f0cb3794efeada0d95bec79d3f5
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 2dedd20821bf42208589502f80599c83
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 4ce1c1d2a105421981f22e0bd0e00a02
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 1c075933eef24caab3c18f67b1c5adce
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 3a7495ca03724b32b235b8b2bcd56e38
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: ce1d85ae23a64af4b4ce4560de42a760
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 738b5ae6d6aa40749ec48ea776eb89ab
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: d617b2a4a869492690eb35141f9318c3
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: 8628ae13e9f046b0a1f78ba41a781e47
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: b1cee80823e542acad49cb3acfc7fcac
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 353c152ab1334ff692de24a46dadd639
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 58954e23ca344315aef9ed9d6b03501e
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:779, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:779"; player_identity_confidence=0.48; entities=[]; refs: f5b55447445d4922b70db878e4283676
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 4c8f58a41e09470b9bb01d9c472af190
- **6.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:120; expected_effect="produce the documented effect of ArrowUp"; refs: c9292820f06544b6b095e667209a0199
- **6.00s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:120; reason="verified_lifecycle_transition_completed_entry_objective"; refs: 2640d456b2b74b83960690d49092577b
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 19fc2579a1204325a78a50fde1de6d73
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: d48a6d0f5f8f4a7b9816f24a6e6496d1
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 59df382e04b74f25848dccdd79f43d80
- **6.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:124; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 7.8s; refs: 6a89ae9ffa3d43bda9ee1a09ca6b51a3, c10d9ae58850490a8ec70fbd2273144f, b4769f4584d5428e80138fa559aa95ad, +6 trace refs
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: fea89ba0cc98419bb2651836f365c37e
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: eb299a782722412da6dfb09fbabe1f7b
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: aa1581875ac84165b35407a02deb5ff4
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 0a3521d547db4184ad59cc368bf8459e
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: ab09d7572be249ab9c56155963b9bbef
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c7d7c53d2f74bde90ade03e9eef380e
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 4c5f79ab921e4df1a4fbdc21ce1dd13b
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56a92ff8c4214f1c85be6939f623f660
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: e293e93936004653afed8a9b30bbf9d3
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 476520f824fb454eabde44a01aab327f
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 8818b33ccf7f404da7ae613bb8f4c7f6
- **7.61s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number; obs=gga-1:blarglike:8; reason="The documented long-term goal is unchanged; the visible title screen makes starting the run the immediate objective."; refs: 3ee4b67da2f24e058a10090c3bd57a1e
- **7.61s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied by nutrien; obs=gga-1:blarglike:8; refs: 4eebfc927bb54ae4a3c5c4e7309dd7ab
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: 445f9e0007e84452804c261929086c5c, 1c1ee45479e2443ba8e55e11bdebd60b
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 44e52a7e788942c6a4ba86168c402bc1
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: edd4c7eae9d143e38f09d3c681d21720
- **8.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; repeated 27 times through 13.2s; refs: 84348a345ede493cbbce175ba9004c03, 0f476e40c603455ab17b013322aff978, d8c2517028da4976828e504329158331, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowUp"; refs: 50b6dc95bda54d22a4a1076e42d9357e
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=appropriate; repeated 27 times through 13.2s; refs: 2b89d9946aef47deae77fc6ae7c466ab, a0e3ca6d3dfd4eb18952bd1ed4400057, 713225da5c7f45bd874f78eefeb00625, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 7ccb44932bc141a78a442a745980ea9f
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1902c867e1824f029d167a511c6f6bb2
- **8.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: e308d06859b548f9b15942bd20dc93d8
- **8.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:164; expected_effect="produce the documented effect of ArrowDown"; repeated 26 times through 13.2s; refs: a39bc48fa2eb4042ae0e73ff68dc16c3, 56aecced64304765b254af2213a23f06, fc8acccda0e744149229c67e7e216924, +23 trace refs
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: fb193afbd6a24127a3a6d86390e46e7b
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3baa6ca316bf44b58ae2f5ce331ca42f
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 8bcdd2c821ea457e9377d933eafd02ae
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c986d1a2a2ac45b0bbd1f2033076ebfc
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: c84c4c3a8a484da19f06b5579741ed37
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1008ffb529c24f509a7d80d6d77c1a55
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: fc6f385169c04f279e79e3c920ca093c
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d10637c51c95496896084f85d3c90a51
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 8b3a8c4afe9940cf8e1746845b7f5702
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0162e23ce15149d88d9e9402650eadbc
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 5d832fbc7f13418a846220ee756c4b40
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5056c1eb89b14966a9b54d082b2d74e8
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 4cead234b6ae432a982d14039fa34816
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 320449d91a5e4bc2b11df616b7938e04
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: bb16fd926df4494080d923517597a1a6
- **9.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5073c26d5782436b86ae6e6e4f6917e7
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 3bec84b769c840f88e6ae04805516629
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 266b841f6310429e94ddba62bae8aa9f
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: abf104dd176d4bac99a21d3ddc888577
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 1e92772d17f24d34be4205188f8d3ea9
- **10.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5bbdb65946b3428a92c2f97749358c2a
- **10.28s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 78.78506165300496s; refs: 2fc0c7b4e8d144f09c870f1d1342da95, c8886235e9e64c1084f4f0ab21ce017b, 97a4c6d4ee59434e9dc77b0bf40cb878, +257 trace refs
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 4825520e865e4a3f92ca6efc4d80160d
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 4ff804ccfeeb4244a51d6790c69eb2ce
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8280351f80824b51a3a39e9aa925a792
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: b82ab67c553a446fad08ccc4381fd9b1
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 54b852d85e164e0aa06e7cdf9ce7dc09
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: a0bc2e9918d6421e99508acd0dbe869a
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 1c6ac415c4f049089468dfac12426d6b
- **11.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25ce5a32ca234ede811960fb4e3a6451
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: c49e2aa5f0a646db8b96d0b9be4ba75f
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c797a08fbe1483ca95f3348d8da6722
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: c0c801401ccf4fa7a3f720ecc8d5c414
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 95241c98787a411ebb787520103b0804
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 0a263c5a0fc449e3be59f57c6363f536
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 48036bee5a644bf0a66cc176decda084
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 1137e99fb2ca4b82b209336fece5bb5f
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 38a2bace00f84b4a89939b2db486d3ff
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 726dc2cc47614835a30bdfcfd620f3c7
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: e2b9738517494c5e910497f586aacc5b
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 7ded3a3baf0e44158e845ee5567636c3
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 82208403579643feacbf445ce88872bb
- **13.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 12 times through 15.6s; refs: fc17d5757221446c8f85c18f75610a2f, 1673c5a3881c4eeeb4d7712df44d28ad, 71d467d47c5b4297be5c007424131e9f, +9 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowDown"; refs: a16f5bfab4ff4ebfb70d867b3aa3fc57
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 0694b6b2f2a14d62b44a0d97cf973db2
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 094bb1d257664de0b2ee1fdd187cabde
- **13.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5572ddefe52040ae8072f0a14fe8b297
- **13.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:272; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 15.8s; refs: 13487c88efec442ca66116aa159240b4, 59c90c0f22954ac5801c48bef88fa9e2, a32a230fa469401a9796390fffbb93f6, +9 trace refs
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: 36c4f6e9911b4335a3ca76f2f7f43d98
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: aac015e1a03940b2be42dfa0e387650f
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 32023803512e49dda72416bb0970b83b
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e2accc842e334772a0e665412cc2a100
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: ebf3f6a932f24d56ac7211f58ddece70
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: a68977c691a14629a2be677ecce8e43f, 734a5e0834f9422caf95e0e9f66b087f, cb4e4cf51c6c4279a8c9872cd9af1c69, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 14c14475be3445bd9f0803818b7c26b6
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: bd7fb1b3355c4dc8b7f9f798e4555b6f
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: d92a2a51384c49508b7e132b4856b70e
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: d18672324d3544f78f9d5b2d7740ee6d
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 00edef46547b43ff9d5f46f54eb769ed
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ef55157b66e4969b57e9b2948c732f0
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; repeated 2 times through 14.6s; refs: 7fba5c681def4eb4b4402e8b12a9a9b2, 9f6001e3cad7487d85925f984ba97be3
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: c5de363d47d2424e8a54c5d93828188b
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3749d8b6adac4c81ac14717ab52ebd4f
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 9d9a84aa70b540288ff48e5471c97e28
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8b204bd4027a489f9c487abd80a5c815
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: b8c3d791e5854673aea2fdd75a58f338
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 15.6s; refs: 733f3365715543fc8a6cbd3345331613, 51eaa3fd392648abb2e6563e84ee3838, c1a5f4bf5ac741b6bfd735ac909e3d51, +2 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: f76b4f844e6548ee913cbad9eb99b708
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cab7e54aba2e4301ba02c8cbac9f8681
- **15.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: febc41151dca44d59de7dd1520491dcc
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 2e5df5cf12214aee9be21dd276b403db
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: d8a9dd19f0184a2985a62d5f0e33122e
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: e77d0a77cd06457fbf91a34972b4ad4d
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 58901d075e0a4b24841d141c1838c7c4
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: ea133f8bc6954953aed53c0892037d84
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: 0fb4662ad1f44f9095890dd2220ea38e
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 2dab2a4dbdbf4a19908cd5b6895bd34b
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 64683c57dbee4b2480e25fb1d227a678
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: 4a18b036b63c47b8aca82ee6cc24d407
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: b2343de39004493b9a29a51d90d459e2
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: e85fe9a21ac64f35b343e84c1ad7066d
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: b2b876541c76496ab55c5dfcda63dde9
- **15.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:316; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=appropriate; refs: d6f03beefe11419d8879e36a79dd881e
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: bcd121fbd3494320ad3c0e4782ad0d4e
- **15.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:316; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=appropriate; repeated 30 times through 21.6s; refs: 63e9e24660d5403bba1fef6a89b1432b, 9f8f731d95ce48d0883a136abc165156, 71b641269d444be6b3495207ac2abcae, +27 trace refs
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 892e1bf58c7441f9b8e8af86a753f1b2
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: adc0db0de6994ff6a92d4d49a87c2442
- **16.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b5513cdfe8d443139550de5ec480182f
- **16.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:320; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 5 times through 16.8s; refs: dd8b59739e2f46e6ae08661deb77fa5d, 2ee58fdbca3d488eb183be961ad24eaf, a1f838d3442a4d72a6127185c38c70f3, +2 trace refs
- **16.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:320; expected_effect="produce the documented effect of ArrowRight"; repeated 29 times through 21.6s; refs: 1230de1422da4acea6af266d8c4a2438, 64ba3a6fd8a4424398d64e1e2f036303, 9bafd5114e2b4c74871cf2f425cf12fc, +26 trace refs
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 10 times through 17.8s; refs: 69df42f57ba24d1e9491402442bdd637, ee3ff2fe3ba247e187793d4b712f0559, 37a5606e73254fdea51e280161d34697, +7 trace refs
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: ccc23640aa214fe7ae00dae101a9d684
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: a0395906c9224ac59f551d98039ce56a
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 3deeefb202f94b6897713c0af9859087
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: 4b1c54b209aa4677b954789cd86687c2
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 1e43b89f4a5e494e8e34dc2dedcec8a9
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: e3a2a109612d4b89b9989a327e7e1f5a
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 7fb1add6ef1846ed83be19d4728e2a66
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.55; entities=[]; refs: a6a471e5a6704d2090426b316678f98a
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: f514271d05d945f7b4273c7fc946f01a
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.5; entities=[]; refs: 54125d7967a248f59ac3c9e904859ac1
- **17.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:340; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 17.4s; refs: f9a3dd6fec0b4a0f9406a9dc7bab3f36, 38fc9b5250044697b26c59239687a2af, f7d3eefd902647579064fd31c8ce77c6
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 9f1784617fcb4d32a5ce04d9d5f89ab7
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.5; entities=[]; refs: c83c101eae3044648b46858d5bdb75b9
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 71fd8f520ea74c6b86b6d654a82ed55b
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4113, identity=0.50, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4113"; player_identity_confidence=0.5; entities=[]; refs: 1642f6c90d6845b1b11fee6d6dbfbabd
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 2f5f61fb0d0f4e338c2887b50063c390
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 0a77d3fe978e4afaa4d512fb383a142d
- **17.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:352; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: e7a6262fefbd4d6d9677b1299d92d13f
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 812596521e124a10b52df9b7f9b7c405
- **17.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:356; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 18.4s; refs: 424889bd281844aa99fcc8a40bf3723b, a33d9e6d9198448c944151190283a6d2, b50fa1e0f6b949aca894292f44ccd169, +1 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: d2fa4dea6ee345cba910367b7162de44
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: 12dd35769a51429999520e6df7c4a8a6
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: d6c9a1ebeb2c4a25a53267a000de57bf
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: d28fd01b1ddc446c92cee6f7a4dd894d
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 206f0f6468a24b40b5dc5e198d03fa82
- **18.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:372; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: fa28980a1a304ab0b266506325788430
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 3491de2a16b64569b8889d03077f6323
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 1cb1c5ded86f4dd38c1ce41855c2f92d
- **18.65s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number; obs=gga-1:blarglike:160; reason="The established primary objective is supported by public instructions; the screenshot shows an active dungeon with Batt; previous={"constraints": [], "current_id": "", "failure_conditions": [], "intermediate": [{"claim": {"confidence": 0.99, "evidenc; refs: e9a7ed0557cd49d18ecfa64f68d5337b
- **18.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:376; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 19.4s; refs: d996bddc97f34fbfaede27293990cf0e, d446454b56ce4dff8485652c21ab0b52, 380c8f53f2a54b9caa7afaa58518799c, +1 trace refs
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: f1119e5cce684075b5ced90dab970ef9
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: a21f4c57663c45b9a70606aec756caf2
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 25f037f9054a48f38d62d962163d931e
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 249279815acb435983279fdb3fee6eda
- **19.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:392; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 5704c683cae1478ab75ac2f5e877f117
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 4c7ba31e9682417fa219fb3170d1dbf7
- **19.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:396; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 20.4s; refs: 8c45e13e789340548f03c58bca874769, 5a6251d98973454b89ea50e15b0cad12, 01120d3ff5b1427c9ab640a33f93d67e, +1 trace refs
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 239ef66c4b70470ba826669d2abde6f4
- **19.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 470786e741f445ae879eac417fbb032b
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 9dbff6decb4746ac97c99b7a08fb42c9
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: cfc6c9d887ff4813bf53d1705eb366b9
- **20.23s | G6** Learning update: action_sequence; obs=gga-1:blarglike:312; outcome="repeated_stagnation"; repeated 6 times through 70.8639724199893s; refs: e44ca3d725df40039f4a42da8875cb57, e8015b9d76674f03a723870d49c42f8c, f4f70535addb4ba8bf0193a4a801ab40, +3 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: fc469c3f1ed94224b1962cfe2f5b7538
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9106d3dc07b4600b074f1bf842be6f5
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 4c728c200e404341b3f1ab416ce46e5c
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: e4db6d6197af4811887aa153afeeb8e0
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: be7fb4cf0eac49a3af5e4da1e6bd8bda
- **20.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:416; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 21.4s; refs: df336b798b374a56a5bcfbd9f125723a, 9525c41aa3e143e6b79fd074a0315283, f7762c8200284b30a5674ff18515391f, +1 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 0a5a0e38f9c542bdb6d56b389df89007
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 83c4c36663b94255881df0f990a4d6d4
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 78624781b5a64e38bd32900ed747a05f
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: c32dec1aa2be46518f4c3a7683887e54
- **21.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:432; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6c3390b962d34c0286f7670c1f5bf771
- **21.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:432; repeated 2 times through 23.6s; refs: e6e2fa1393f648318a3f0036d6118aca, 4970d2df3f104a5fb9f67260503d79d0
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 1f322e2cf9bb4a32b396e33ffd7eb0fe
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b15869ead74448dfb6e3c293c9190098
- **21.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:436; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 22.4s; refs: 0de42562198448d3b8dfdb7d920069f9, 3180ef50b056466d8770943e8b75db7e, 49bd6677415e4fb6af956a4f852e332f, +1 trace refs
- **21.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:436; expected_effect="produce the documented effect of ArrowRight"; refs: dbefd3df060d4479b4481bb626686f7b
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:436; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 25.8s; refs: 478cfdbe99544e2e9bab71da9b7aa037, 355154c77e5b434a81570c9711043631, d949033b21404066b3adfd9a11c07a40, +18 trace refs
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: f179d08fce84461d8405369c9dfdf97c
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a9ed5fed377743b3bc1c1ca5b6b6b62c
- **22.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fc3790d4a2d949df89778f8966a24a33
- **22.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:440; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 23.0s; refs: 0f775a8b3f5a414297d8a75ccb9cee5a, 48cc2aa962a44c9f9260abd335d36dc9, a0e1bda33c59425398e5aaaa28a42190, +3 trace refs
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 3a8bd20dd7d74112b36f725a1bd990e8
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 68a5912fcc624cc3ab80910d00bd036d
- **22.07s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:340; repeated 86 times through 76.61578048195224s; refs: 2c033ae823eb4eb08857e88206e636e7, 604412e7be274f3d8a1f0286384301dc, 8da3ea5d0cfc4ab2920b4e2bdff8e882, +83 trace refs
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 39e5cc3ddff4459fb6144793de369b4b
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 620c6df2d7504f47ac33d8f13108b51b
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 4e7c4189758849eeafeb1bcb76a49103
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a80d4dd6cf8248f2a7504939a00cf1ac
- **22.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:452; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 2794de1bdbfd48b1afb09d4e28a5be7e
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 41cb45eb8d5e4b02907ff161d6bd4d83
- **22.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:456; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 6896a2cee06d4be8b38f0e3cbb2ec70e
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 912dc0a789c5469fa24275c4f764cf54
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc6362e4d8b14da7acefbdb171715c8c
- **23.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 48 times through 32.4s; refs: 90c0ba63cc86406aa23faa0821bcc155, ff30d85b23874834b3fda2b7379199b9, 7e45dfcf56894439acdd253c44e31d9e, +45 trace refs
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: e010c44df4884f5fa61d557b64e13d9d
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fdb093342e874314ae40418fc6c4fbd9
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: 65a57c0b9caa40a39086a10e1b15a5fa
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 584497837dc0408eb572b49b9432b45f
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 241c7ef75b064c97ac99b8d0e9065f9b
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 75dd3936f0b3430d8a24e1a25e536a2e
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a00082a8aff54efd96e8f835ed1c7570
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 26.0s; refs: 3d1226dd8c0f4e8189d70116d80fd356, 5dc34805621c4a1db01306c91153a589, f8054e7286394746b1a3a503236215b7, +4 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 0e46f69d953b4b1cacdd882f8539544d
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: 3344b4ec36f340b5970805626dc72424
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e683fe87cdf54fb5b61bdb03dce3c71c
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: fd82d19caf984f46b9c2d568225ac58c
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c5c06238d0f49f1a335966ad82dc11e
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: 5babe11dcd244494bc5bfe2f2f50f44d
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: a2c59107769640fc96f6b69527daf46c
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 57c44484daf54a278a4c47a4d2c4d39e
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: d45441b16390473d9f60c7811c0f23be
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 05a01bf6ffbb48119f38da28fd95425e
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: fb68e64e2827444892523a5be8489c7a
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: e5fd460af44c490c81aaea332d164bee
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d06a59b3d9854de9a5855caaf43e597c
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 9c623056a02e44709e67d30096bad293
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 538b8dc49f364a60bf55e6efc7b64432
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: a7f09b21c2094a85a915f6ccb4cbe759
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2bf5447be7b44829aed3a899cb976459
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: 84dc85c60aa843f4b0df05b7aa95a717
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 20a18ee780764adc98ee5d37d471f65f
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: e8df7e72170a4d6c8f9d91b0f16f4585
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 111bdc1f5bce4633a3f0d95c3a18ce87
- **26.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:520; state="success"; refs: 2feea32032b6485c9efc729134c02a20
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a28694523b8847eeabf798d309aff2f8
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: f2404790c6854d3cbba6e7911c9e52ec
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f73a126d29348478551c9403caa68d6
- **26.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cb958d80c8214acf971315f3c3acf918
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 874db830a9f14086a8e00aa8be598b9c
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.0s; refs: ee22fa58b9fe4a30ba04b34d15626582, c8ef5a54865c40e79827d49110573f3a, 5dbd1a1429f04687b6349f60c848a57b, +2 trace refs
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 0001c6cc43714d6082789ab786476420
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98b6ba0b8f6147808dde5f3cd906a29e
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 4d763cb5cbb54d0b91642a94dc85ee6d
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: aec942210bfb481dba57293348834df9
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: ddd4bb9046bf4a558effa6f946a9c268
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 6bf4cbd97c6847bea8fa901844e18993
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fcf6337a2e6481885f3abdac6dd356e
- **26.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:536; expected_effect="produce the documented effect of ArrowLeft"; refs: 43855c6e062f4f97ab94ce193c7be75c
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; repeated 2 times through 27.0s; refs: e60c0ba7eded4709a713b753d65736f1, 2c0e1a6a997841c998eef24056d37cb5
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 630be57a4602491e907d6c3455f0d1d1
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1001339d5cf742ae9d16e15a8defe43a
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: 9a82757167414770aff4da7fed1ca564
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b6489ed199c4457ab1e3fea996a5985e
- **27.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 353368bd21e74ed0b2882e8f65942dd8
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 32.4s; refs: 8a30a9b57bdf4975b46ead473bf13fdd, 69b8da08a022465c88b443edbe92aa07, 98db4ea3b6d049c0b3d39d85987b6b65, +24 trace refs
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: 9e4cbd45fa18470682bc5da0aaff62ac
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe30501d68ff4075b487dc83296c5f75
- **27.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: fddd799596904ad8b34f4a00b468c5c0
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: bd49113f947c4c96bfbcd1c76bf6417e
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: 65f9be7923db4012b583cc0244658781
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 728f9ba411c34673854b969436a866cd
- **27.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 30.4s; refs: 00221371fce9402496e5e0e6d3ab8c41, e7dea020f1e44bb59951fd305f770d48, 93682bdca7854a83b4d0f3ec1b875b94, +5 trace refs
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 3f40f0672a2e47209eb22451762073ec
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: 1a6a3269f7f8490ea35054cb93f0cdc9
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9bdcd16ea6c04af9a1324cfb61821715
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 0e6d37e427c74045b05c0e8b530e6629
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 94500bfae9f24c85a41bf4129a07eea1
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: c801456153774ac5bf3b93f2299394db
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 73ede5963616461eb3d42afab2fe6f65
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 9ec31ded828440b4b9e1c49976a68fc1
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7760, identity=0.54, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7760"; player_identity_confidence=0.54; entities=[]; refs: e1cec24e11d94b7796110bc7c36c3a79
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 30aadc178e7041f39c2b0d159557cb6c
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: 0d580cbf32744055a9f0c05f5cbc08a4
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7760, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7760"; player_identity_confidence=0.54; entities=[]; refs: e02fd384b321481f982e155aaec51994
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; repeated 11 times through 30.4s; refs: 96a46bec46f7474da919a82d9b48b07a, 9f71ee0fa540414188cc1dc68a5a8238, e2e957d65c4946c987b59410b0cc5b81, +8 trace refs
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: dcc0620af49146ff95bb7d72f0644976
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7760, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7760"; player_identity_confidence=0.54; entities=[]; refs: 9be113bb94ca40ae9b72b8fded1890aa
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: 780bf087cfb64388ad2ae2a687f15c2a
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: f6f920d4f0fe4330bb4b6f654f9c2c40
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: 31d5bf7911e14553933af53141ae5503
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 59060eadeb044ed7a12f01b66006545b
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 6226717622c04e40913a1657c5a541d0
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 571f777690854e089207ca204d019c1a
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: a08a909a241743ff9cde26673c8b6797
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 88124080cac2433bb407c94fcbe92f8f
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: ba1f42fa591b43bb88d6edcda73d1e61
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 1f87f27abe114eb594a55496525347ab
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: a0679a3fc7cd479a95dae20144f7d72c
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 7c93cdf51463430abe80cb8d41837534
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: b13ff76248cc4b12ae2cd15a337de34f
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 15ab2e7dfa1d49eb8c6449128ae1ca19
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 3691e17b322243389842dd5fcfa34998
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 4b8ac01914664faebe41bd62a0531b95
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: c295540674894594b5d0955112ee3450
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4337, identity=0.63, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:4337"; player_identity_confidence=0.63; entities=[]; refs: 8b76214bc13948f3a69ec8fc1dc05130
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: a13f908cff964deda39f20db2be0e9df
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 41c0b24318ed4071b81a1a2eaf7be3d0
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: 4b82c5c338d6496b932e1a80a530f643
- **30.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:612; repeated 3 times through 34.4s; refs: 3ff3c2073d014576a645c03404fbabae, ca9a2a9f46434c7aab7f9f2e33c251d5, 56a88fb7db69465db67a43a29e70752e
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: 3ad96a9fc7e748358ca7f9d96a626907
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 447dca1234c94698869415ced7ff9056
- **30.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:616; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 32.6s; refs: 0ad8abfa8597422c8b516ac677b59e7f, 1f4ebebcd59c4a539575f10f0e3c9b04, beb25708e122424aabd87ee538fd8837, +7 trace refs
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 2e47b0abd91740dbb1d8940d62b54fa0
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: 71ee86fa98b24ea3ab3c97244e2a1a3a
- **31.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:624; refs: 0b88bfe7ea044257ab5866d8d65239ea
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 816a8d218a4d463c8f9f98ed13e15ece
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: b940da8f0ef84493b827ce2747ce3846
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6f0934cc97454fc4a1c046b35805200f
- **31.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:632; refs: b8e7e468bb984488a8b671f56b7462ce
- **31.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:636; refs: 4f7fddb11f464f4c8a67e420be08f55f
- **32.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:640; refs: d3f81ac3107349048e75ff9aa3b2c0c9
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: 7950c7d239734f4e98e961d2cd61f74b
- **32.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:648; refs: 6671ca8a93f749ce8be0b8ea4ea4b96e
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 29 times through 38.2s; refs: 039469e3bcea4bfca1acd48792b1dc48, a6bd76bca54448cba64f731b2273348f, 64eed2ba5c5e4239adf0a43b305792bf, +26 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 38.2s; refs: af4ae063f9244b458886df1e6bd7a84e, 0c88bc3f31424709b91c6e6f6e56fb24, d6cad75d3f974a43b113031dbb227748, +26 trace refs
- **32.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:652; refs: 0e3a0b57fca24b98879821588eee7ccb
- **32.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 19aab891d97f4fd99c28941643f376dd
- **32.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:656; refs: 8d667729b6ff475e9185099a6cb18c20
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b46c71d04433457aa272a41e3a7be075
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 38.2s; refs: e48c88f161074444a49f248c80540498, 06bca9c628614ebfbf31bc6ba3c7c49e, f834a16108164916b65d465fc0f8249e, +11 trace refs
- **33.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:660; refs: 6988683b642444908d937da0402ae33e
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c60480ed19cc49ecbc97fd6a29a3508c
- **33.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:664; refs: 3bcd72b5d5684c8282ee1bdb37b427df
- **33.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:668; refs: d1e1243b81284fc7a445e0d64e6e5da8
- **33.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:672; refs: 4d4203eff0dd49a892bb0506a5dc5ca3
- **33.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:676; refs: 3a40917ffa254bdf90f33860bff3dd34
- **34.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:680; refs: 4553d4b0106e4ca4b7fada812157e45f
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: a8579a4ccec24a52b6994f600ec98c94
- **34.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:688; refs: da9b7a03967b49d3aeb5b5512fe8b8d0
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d9196e2e52df476dba0673a87053b3d5
- **34.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:692; refs: 0506c009b5b448cbbd5c8895d279c67c
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 06ade16dd35448f8aeeb1f5899925f64
- **34.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:696; refs: 92a10beef35d4df792942212deca6c28
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f93ed2fc634e4fb59c2ae1a6e2d95e06
- **35.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:700; refs: c6091e2bcbd04e61aacea2ea1a4774b7
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 07ae9a1619b24e28bd0c4687166c881c
- **35.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:704; refs: 70f7a2471f624c148b858deb60344d51
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 75fb55a03ac1476a8b73f942186c75dd
- **35.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:708; refs: 145d6730ae064094ad1b037da546d0dc
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f24c8791704c4943b72a644313fbdf2d
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: 140a930ea43548f0b65c25810ed46847
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4136adb5a37349759e5eeecd25105374
- **35.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:716; refs: e72b3332891b4c44b4612f91f64203d1
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e2c107f6e2524582b185fb8acbe7c21b
- **36.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:720; refs: 63fd1f0f8f7a47dd9681d3604d96c397
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 282e99a6b7f94bde9a776893ba0ee7f4
- **36.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:724; refs: 3a44d2c3304f4cc6a233cdb1c69ab1d9
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 86c10b834780423f90af3b0db44dcc89
- **36.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:728; refs: 0720341a293e4e948c45a133d81ba57b
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5b3355ba79984120bc1eeb46263e7d2e
- **36.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:732; refs: 9a9057cc45114740981a918139d4c85c
- **36.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:736; refs: 7752e64de95a4647a7c1e17e7930ba42
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58620f427b45452b905c7866038923a8
- **37.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:740; refs: 66c83e8cab4d4c0780c0276f55e9c057
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 49ac7f50d7ed41dfb7d7936c1ed16c98
- **37.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:744; refs: 449ca29d6abe4a59a88d3d2d6ce85b99
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 92b71f573ec44551973f69d67d0c8e69
- **37.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:748; refs: f40dc9726eb149dfb92e86b27f90a126
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 068986664af84615ba8af6745e542368
- **37.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:752; refs: f53110b46cd34d81be6b454b2d19dd99
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 631980847783417c91ace079ac1fb3a7
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: 1e581147de24423ab268458fc3d8c752
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cedd80fc798842d194b86139238bb70d
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: 82da8c0511194fbfbed8ed23c0bf7f98
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cd1f7a9754cf4e03a0ed1386f023a090
- **38.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:764; refs: 5818fb95831d4956975f2244ee3b3364
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: fe1e54124fac4a2f8577e314ae39ba44
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 975ec30045cd4fdf9dddc11374b5ba1e
- **38.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:768; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 9 times through 40.0s; refs: 57fe21d87e5a4680af122333de256d7a, 1216dd21bda74ef88956401618176362, 2ce9a16ab26444149bf85036e39a5577, +6 trace refs
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowUp"; refs: a4e9be673a054bb2892919e9adb510d3
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 911dbea51643476980183e91a04763b7
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: f34e69c9430e412fb0512235ce6c4fe5
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d381c7258e1640bd9dace3a7bce36bc4
- **38.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 2054457fb51e4e71a8c9802316073a2d
- **38.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:772; state="success"; refs: 0974f8eaad1f472ea48cff6159e05467
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: a09d7aa8b5944854b5c2eb77561caa99
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: 34b5e4549bbe423cb880c1766507a737
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f504a30d6bf644d6bd973aea475cf9ae
- **38.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d2aa2ce9f71445e091c574782f228587
- **38.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowDown"; refs: 1388fa93d3f74b08a0e6445b452ef856
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: a641e12acfbd4bdd9ed747a2e0de9e55
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.6s; refs: 8a12a591020f453ca1307fbdafde86fb, 7125b91f346e4075b828b8e734ed738f, 1afc576e0f154e4d84d0a6a5cf74285e, +2 trace refs
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 4ac38c3dcbb0400a91de686ce4f35390
- **39.00s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:780; reason="lifecycle_state_not_applicable:success"; refs: 2573fae030f44678b4f245e2b364dcea
- **39.00s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:780; reason="lifecycle_state_not_applicable:success"; refs: 5efbd63e99824ee8ae366bf0026f6f43
- **39.00s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:780; reason="lifecycle_state_not_applicable:success"; refs: 978d56e3f27b436da6fdae281d7d6b7f
- **39.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:780; reason="alternative_visual_anchor_missing"; refs: 00098c76dfb148dab662600c560722f1
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: b38ba315ec13489d8da715e5a5873982
- **39.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:780; refs: 90dc23f49fec4f3fba5e1ce9fe75e596
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; refs: 76a263f09d89465d8acbfd9ca3a22a54
- **39.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:784; refs: 825d0e5ca1fa40fa85c1a6b0ac0af876
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef9f1c77310f4ce4958a870f21924967
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; repeated 2 times through 39.6s; refs: 3bf19e9ddcb4439dad8f74c4baaa6090, 1d459bd74d364015893f3942c68ec47d
- **39.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:788; refs: 52ba54682bb2498ab3cb45b119a7cbae
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 94fff2f4a6fc43d9b3db718b7dec4257
- **39.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:792; expected_effect="produce the documented effect of ArrowDown"; refs: 9866dd6e6a1440a9b498a76718a719cb
- **39.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:792; refs: 69eba92482a54d26bf92cdb10206d678
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 228bb7cca2154a66995994ce33edce08
- **39.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: ea78e274e3804cd080f6d19276d5860b
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 45.2s; refs: 7673ef6bcad7409a95f13015c9eb4cf6, 8f2b8fac3d7e496bb334283c5190e52c, 37b7a9b609de47d28d3d56d0024cda88, +25 trace refs
- **39.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:796; refs: 1d9daef09a6740a6ab9a91b0e564e1d7
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 93fe834989df457cae6c5e6f4ffcbc42
- **40.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 554624342be44550bf5c501859c09986
- **40.00s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:uncertain"; refs: 86227382ab95415aabd75e8f0bfccb12
- **40.00s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:uncertain"; refs: f21e4ec0d8c2447cb7ec1b22e72de3e8
- **40.00s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:uncertain"; refs: 7de4e3c814684765806bbc35f1f0cb13
- **40.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:800; reason="lifecycle_state_not_applicable:uncertain"; refs: 2ff25447576d48b7ae72e02820ed9377
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 9c47d26db64a40ddb9c8a9ade31e10a6
- **40.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:800; refs: c2dd1d994c6a4c41b44f58df56016b3e
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: de94a06f759a4c72bf6e63ec9f25099a
- **40.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:804; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 40.4s; refs: dbf487bbc2aa4598a10c526ceb7c8029, 8c3306b7f15646c08086610ff05ed51d
- **40.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:804; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 43.4s; refs: 7b17c5186cc14943a2670d2d3a95360d, e0b3e4f2a1434912ab674b3b9e7d9721, 2fef1d58ec664a2e915fbf3695f91fed, +6 trace refs
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 8125aa636fc04625906e7b29bbfbe411
- **40.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:804; refs: 51e594bab8184006a938447d8481ee99
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 15296a6a328647858f4aec917de6be84
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: 963f12ffcfd2444c8e0f7accef7ba7f9
- **40.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:808; refs: 6e980e98a48345258ba9f7d41304e3a7
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 25c813d2b7d042ab97a58204e8afb645
- **40.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 24 times through 45.2s; refs: a8785abe1b10498c99547331feb1cf69, 7747d06ea0e8496e98d20ee717164126, c12934b2aacd470bb2067bc9f20166d8, +21 trace refs
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; refs: d6d33540ffbb4b84b25299e25aef1fe2
- **40.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:812; refs: ba75473702004bb1939397e1f7e1ee7c
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 8d46907e14864984a047e156b9913c8d
- **40.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: eecaad0b465a4ad5820a61c50bea147e
- **40.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:816; refs: 1193b03dd35d4d95b9259f421bfff64f
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 106c9a397bf749ce8713ef206a7b84cd
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; repeated 12 times through 43.2s; refs: 47d1eb09e74048a2ba327ae861244cd7, 807364a67a904cfda8a45ef05641c1a2, 690ad4d207e44b10953d329110967219, +9 trace refs
- **41.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:820; refs: cc9b33d04e1d4fb185553e7010589d3f
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4174a7823ea544408255f1e828625d49
- **41.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:824; refs: 195e6cb5f16d48d381e3177e5256725f
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 55d36ad02cdb4af1bc576b39748a9cc9
- **41.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:828; refs: 161b55f5686b4f3eb47bdeecfe78622f
- **41.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: fa0ff9d8483b481e9e640e98ba99a73c
- **41.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:832; refs: 8f4c1c452e334f8ca9617766296174ab
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 2753226222cf43c3ac8795780834b850
- **41.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:836; refs: fb69efa2f69541b9a4583086ec3288c6
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: b6c8f1cc6afe42638541c45c4a953f1d
- **42.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:840; refs: 35e851006677447cb22ac6ebc81d769b
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 17da71d0270642ab95b3765f93090cc2
- **42.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:844; refs: dfe70b35c3ff4a959a764870befda323
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 51ccbe6548764ac6ac18940c5e89d550
- **42.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:848; refs: d9f82ff5e3a64fd499c0efd2ae81110f
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 4051eea45cdc4512adc7843b92f2cee5
- **42.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:852; refs: 5d7c01a86e7448408d887b2ebc2f3d1f
- **42.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:856; refs: a89e1f91390e44678559bb79a40e501a
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 87410dae67614c60ab7d116f4f552afa
- **43.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:860; refs: e81be055a4484d779d10d4371b034252
- **43.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:864; refs: 724c77690f854f1cbe15ec37fbcc9d01
- **43.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:868; state="active"; refs: b2c7d69b26444294837a3f8fd3138ba4
- **43.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:868; repeated 3 times through 47.0s; refs: ce362bf46bb9467eb35819bfe2ccb9cd, 95d17a84e43646569aaa87329521d90f, c7c05428025c4bc9b2fe5aaec25f0bf4
- **43.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:868; refs: 3b596a7367754e939a24c318ea3270f2
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 0a8754565db14526b3cd5c6d7f193b8b
- **43.60s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:872; reason="alternative_visual_anchor_missing"; refs: 49e402b7a9a84eed87bf77e21225c999
- **43.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 45.4s; refs: 627b20ad267143faa5bae0c58a3eb193, 01ac8f20ff5940c7a93601b4c43fc0ad, 1012b3880024409ca8cf87b27bc895dc, +7 trace refs
- **43.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:872; refs: fdf46b7efd6b42009248336fe2cfe8b3
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11482, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:11482"; player_identity_confidence=0.6; entities=[]; refs: 40e60c59913d4438a397bb7edf2d01a7
- **43.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:872; reason="extraction unavailable or outside expected range"; valid=false; refs: fb635ebe5ad147b4b18fa6ffbec0fd8f
- **43.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 681298da4af14c3eb35c052ea3964335
- **43.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 5b306b01060b4e0d94aa3bd260d0849f
- **43.80s | G5** reward.objective_event: battery_remaining; obs=gga-1:blarglike:872; reward=0.0; repeated 58 times through 59.8s; refs: d517c34b4065475788543329c766ae76, 2d78624d6deb4889964a5c586f47235a, c5b7515a070044a2bb0823dcb614f6c0, +55 trace refs
- **43.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:876; refs: a16ef819fa574855abd73f73f7d03915
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e7fe97ccd54243d0af6e551f4d1d0a2b
- **44.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:876; reason="extraction unavailable or outside expected range"; valid=false; refs: abc70a714b3a4057b46de6a5b39ea0a5
- **44.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 5ad5bd882b704112b43ce874b125f00c
- **44.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 00648c4118f04d4d9c9b3caefb4a4390
- **44.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:880; refs: 1cf8c4de893646b6b2b6881fe810575f
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4333459bd0194ccf9b68679b0e51e608
- **44.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:880; reason="extraction unavailable or outside expected range"; valid=false; refs: 212e69cced2447afa0deaf44343327f9
- **44.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: de503c2e87ec4ffea37900ec20ec6134
- **44.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: e5bef45f01064d39bb9367fd7c215a48
- **44.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:884; refs: 2e8988922e2941ad886f3210a26c929a
- **44.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:884; reason="extraction unavailable or outside expected range"; valid=false; refs: c3430a9fd1c5488ba40739afeb749afc
- **44.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 5506e3c0c4354ab6aff5de91a56bda98
- **44.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 929fcde6d673455ebf5da81288b593e8
- **44.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:888; refs: 3e1a7fce3f334a0e8fe3fc4c5536cc67
- **44.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:888; reason="extraction unavailable or outside expected range"; valid=false; refs: 7327155c88a2439ba13a7c4e2cdb586a
- **44.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 10752d13025e49b59ede1f9efdbc8390
- **44.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: c842cea356f24664932c926f9553912b
- **44.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:892; refs: 925febc81cf748ef8e0f67747a90371d
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25cffa055e584cf0849ea031244c6455
- **44.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:892; reason="extraction unavailable or outside expected range"; valid=false; refs: 8ba522a910174ec58a09964320d3baf2
- **44.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: ed8d8fb9b43e49f7bbc63156d7aeb787
- **44.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 4cdd854cf04140a3b3126908fe5d85d2
- **44.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:896; refs: 4c6cf52245794ecf85a08939e9d97086
- **45.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: e4de156410d24dd7a1b4b0add257eb73
- **45.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 42829da6e82542fb95a3613a42f06dd8
- **45.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 186a0f446f4e4e389d82bfce810c416d
- **45.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:900; refs: 630021a1ced24eccbd1c1f2f8a63b023
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b1751c6455c4c42a4418433371f97c3
- **45.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:900; reason="extraction unavailable or outside expected range"; valid=false; refs: 53400156a8a44e69a5dc158b08a4ff69
- **45.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 07847ea232ad4a7ab8b3103436e51f98
- **45.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: fdb9e01f421b45baa19d744720127247
- **45.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:904; refs: ed2333f56f1b4469b287f7be5f23e804
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6af0f8f8e2e349b88593d9301bb31ce6
- **45.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: 4893341b87144f938f99be9be297925f
- **45.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 5dc84e58309845338cba9afec774af07
- **45.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 5af35ad30aff4355a08454b6dedde1f6
- **45.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 46.4s; refs: 68f0119d6d4f4bff921972c0ee61d417, 30a1e90b14ca4b36ab3c2d80af86471b, 7a967fb16ad0406d9bea2c5ea5819094, +3 trace refs
- **45.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:908; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 46.4s; refs: 2ce7d1f4d3784a5fb51525970c1e3070, de864a67f3664a1596c02077f955a620, 63a04ca2e70d43f3b2299d8079c08ff4, +3 trace refs
- **45.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:908; refs: 73c4ef9faaee4165848979ed1e2010e9
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a066ea7fde0c42c5a1731c83a978fdc5
- **45.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 075bdab429894b44be293739a9250ba0
- **45.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 61fa90ccc0e04d98a2d0ffeb04248702
- **45.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 3deee02f68bf4dfab72fecbca67281ee
- **45.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: bb5ecba3c74e4aabad06f5ebdd375683
- **45.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:912; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 46.6s; refs: 5c72bfa2fe7a4ab5a34f2f12cad47d65, 0602baeccdb547e58fbded79a8747808, 93ae8f46d0f747d2ba9f8739d8392d28, +3 trace refs
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: bb67a53c2f3f49f78273181b0f2f5d95
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a95c924330314745913e95199cf89dae
- **45.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: bd26302213c84854acf1e21a48787a91
- **45.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 78eee45daf5440a48ad12f8370e9058c
- **45.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: a94e278a9c94403b930b1b61cb69679e
- **45.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:916; refs: 52f944efe5644d2a8cda8dcbb4b95dd8
- **46.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 34633e326bf1430bb565ccbb8b66d1fe
- **46.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: a30e1077750e4a2fb236c336add3eddb
- **46.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 49d605aec7034099a878c1f2da30cae0
- **46.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:920; refs: 207a73d9eb814b42954cc0f4168e7383
- **46.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 3665d99e1bcd489fa9d278689a1c91cd
- **46.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 15cd7a95c733445296c8f456011b0a70
- **46.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 2c6bdc26715c48bf9d529c676a80961d
- **46.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:924; refs: 4b4ed29e23ad444896f3fd767d843edd
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 993c66468490470597847c9b9ab8c835
- **46.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: b0f076c2f95348759bdf7e3670563419
- **46.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: c5096b3d024c474381cd79dc4e824a79
- **46.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 5594bfcef7a748cfa4c4354feb32f7f6
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: 8a7c6e362a144426bd63a9c527580a42
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dbb82d157799453e8fd30034a899599c
- **46.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: f83c760d03c4480bb2175adbf018e399
- **46.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: dc8a7be2129d4888bd53432fcd68db47
- **46.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 152b5f0cae0e49b1858d35f0d540ecc4
- **46.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:932; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 47.6s; refs: 9dbc215a0fb845d8a063b8b79a95e49a, f4ed025a802f47b3a80ca4ada8f840fb, 5d17a0ef598a479580bdabf388e774ae, +3 trace refs
- **46.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:932; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 51.2s; refs: 96928c8c87e449b58a3da565d86e462d, 33084b96177d492ca9806e707c0019a8, 3305ec3b6b4348e0ba9f5f720ec8b6d0, +21 trace refs
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: e47857211d0842a4b5ec8479ec5c5ddd
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: edc96c14d7c84481b2f4feab7b485a1f
- **46.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 9e61dd72f4514b6fb54b3fb1108273be
- **46.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 8a12615c887b4a6d9476ff8d4498b697
- **46.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 5dd65fe4015047e89f6b47b19fe60466
- **46.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: 43825cea1840477694039ff84c2b84ac
- **46.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:936; refs: 0a48eda4b71c4e3aaabe21cbb4dbf611
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4e1fd1e685c46c8b1a0231942a6480d
- **47.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e0c411071ee4f92ad99530677e6f90c
- **47.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 9d5ff571c5cf4ddfb3263ec9d153a294
- **47.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:940; expected_effect="produce the documented effect of ArrowRight"; repeated 11 times through 51.0s; refs: b5a32b5f20064dad909cdf8a2c8c8314, 1d48f09702df4c629c777bbd42b3faed, cfdbd4e369584bcfbebbc0db381639e9, +8 trace refs
- **47.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:940; refs: b21d49adec974efb9f6c5b35ce549e0b
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ad3086402d74156afdc3e60397adbb5
- **47.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: b3701711968e4cfd9e4e67d32743dc7b
- **47.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: a950d7dbef674364bf7fbe79ce9e01de
- **47.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 99d0edd610914e7d8dc5296e39a337c8
- **47.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:944; refs: 9e0f006420a340f091d2f655e2daa6fb
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea22c46d3a054c1fa4a5781dfe4118b5
- **47.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: b102b9526fb244a591972843d776d4e0
- **47.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 447301ef0a124e1abe4f886d4bf1aa3f
- **47.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: ffaab9bb1dd04c6390e23f0d05fb18be
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: 004aefd4742a414486b757860d6ffc59
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a735c5844a15474cafa1408611fce87f
- **47.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: cb7de4f94d5f4bf7bb622983135d16a8
- **47.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 34a77283b56e4e76a6a1428cee0a4ca2
- **47.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 6d6de82b060e43e4a5fcfa3c7ffdf9b0
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: c7680d93388e4049af4290499af25103
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b944c277cb14492f9d2e0c2e959b20ca
- **47.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: ec328029bb1544d7b9755b8702a13524
- **47.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 00db6f4df6b94a128a0dd8a4a41b7dae
- **47.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 06114808d89b4be084ed39b3b4c42d43
- **47.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 49.2s; refs: fb81bc4fd30f45ebbf092415ad7f97a6, cd2dbb348a344de9b76d3e339df9519a, fab287e0ee524797933130225e778662, +5 trace refs
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: 91ee5fa51df24706a953dd396b7509e7
- **48.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 44b5b249b18f40349b1b66020461cb9d
- **48.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 4180ae60040845d9b6010f700530c66d
- **48.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: de4e2bbcbc2842eebbdd253c84b090f6
- **48.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:960; refs: dd29bd51ab234cc6bbcf1e1d03d0abbb
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b87caaae69324c94aa881f37d86b7074
- **48.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: a3d70fd3fd2546bea7950e05186d7702
- **48.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: acdc7b037ef846df9871052e8bed29b8
- **48.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: e40834fe855b47278a852fbd77bd5e29
- **48.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:964; refs: ab1773eb07574c7dbaa90e6b99fe6d73
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c030d2b21fb64da5ab5a77dcae990aa7
- **48.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: 540b24e4ed1849309bb05048c4aa3a06
- **48.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 59ee1fb23cc44bb7bede912766a92878
- **48.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: a987446bede94ce4a35d66ff8676a7b1
- **48.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:968; refs: 975e847bf24b4d42b5fadc46779d3cc9
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 819454338ca94661bd13ef93d64c70bc
- **48.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: f106b75048374d3f95273a9d236ad0ce
- **48.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 11eeac695a6c4da8a6d40345f8cc25d4
- **48.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 9c64ed53089044b1bccf52a4053d13cb
- **48.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:972; refs: 8af61a9f987a42c383dbd74e30320980
- **48.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: a309c754517c4a50a059b09c9ebe11bb
- **48.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 3a74ac71cc8c4d63b37fa567aaa9e4f1
- **48.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: c4eb3d10f7aa494391d35620d7b063de
- **48.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:976; refs: e17186a7bd72463a83698a1424cb5797
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9726b52f1b9746f1a6f8dba56f78a0f6
- **49.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 6ce31d80075544ea9f838d0bede07904
- **49.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: dd5a0157faf148659704a9c235fb1754
- **49.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: ebde7e35f6e845cfb43f4ea36fa53d89
- **49.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:980; refs: 90a52da9fc5e4a91b17ae704635df7cf
- **49.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:980; refs: 7fd16a075cc14878a0be6c0d20483f23
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1fcae23aa26a4fd388ff5aed56e6c9fa
- **49.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 730508b4d4fe4962b7685efc722eff5c
- **49.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 37f7e0bf5b5f4b1883f5c98128113378
- **49.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 34feb05ee4ab4399812db71683cc5b64
- **49.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:984; refs: 1ff7aae6caab4e4080b5dcf8f45f5961
- **49.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: b569ded1cc7f4df1aeeef838937fdb6d
- **49.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: b643b268e3574d1c95ae41c02f2486dd
- **49.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: a27aea7c032d4ba8bfe6b564a2a01643
- **49.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:988; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 49.6s; refs: deb9584921cd4197ae77d116e6d74e42, 03f3c837774f4ca4a1e263a92973c87c
- **49.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:988; refs: f0403974797d43a9bcf50fed94d25741
- **49.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 23f1ed8f2b2b40bab95aac516069b2ec
- **49.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: b2ce94ff6cc64f2bb719f72f7303907d
- **49.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 989bee67b5a14caebfc5c84589b0fd8b
- **49.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:992; refs: ff3df86899a84449ac5aac9b928f8347
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d66975f824d4017a3ceebe7d523dc8d
- **49.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: dccc044ba1084ae09a68fbe016938685
- **49.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 10edc92e10a04b51bffca484ece28730
- **49.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: c4a8bc77ce2f4bdb9b9c493c4ff59404
- **49.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 51.2s; refs: 5105771e4e4943428cf9865cb2815fcf, 45b2f487b34a416da8f11fc1117f8a7e, b21754ecbe264f60ae5ad4eeea84e96d, +5 trace refs
- **49.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:996; refs: c2a968bccf844fd989adad912afa0bc5
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa4cc56ab4204ef98f9e86c6b67f0d9d
- **50.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 98caf3487f1945ac95c1e52e580f62c8
- **50.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: fe2009cd7cba4215a969ddf0d4e53fe0
- **50.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: 7898251283b94472a7b34800e6223e84
- **50.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1000; refs: 00d03737c01e4b4fa45ccaa3d0383516
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 930addc0b2ea4c9987e49b015f01ac59
- **50.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e659a8c9f3345088938c8e2ece3ce59
- **50.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 60f11cb0ecae4ee7a926fb88c53202fc
- **50.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 796d6abe7d1245b1b76a84080a995f02
- **50.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1004; refs: f0b807fae76c467fbb5965524d417878
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ac87f79f67e468593053ef479b17283
- **50.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 1402f9bfe33a4c8aaba957dd0b8803b3
- **50.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 4a52fe0f3a00431a80454371b04504b4
- **50.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 3f706b2cdf324e55ad669ac9b2b7d13f
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: 26fb6101cd314c028bf0ab1cd2060fb0
- **50.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 4a56b05bf9414dda8983cd0155c0df9b
- **50.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 2435cb18476f483a82e0a45a4d9fb60b
- **50.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 3905834376ea4a3ab48df0644bdb3898
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: ca708f4ca03f45c39d3c303a73ba73c8
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 940ffb9c13b44d6097912f14f466440f
- **50.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: c951bbc6468548a081988cfb6fb958b5
- **50.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 0ade08b227004466a0d87d4065223388
- **50.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: e80d703378714c5583a79e89b312f4d3
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: 836f5cf239e74e059cfd069f2032c63f
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef2e0f06aaca4e8db91b15c2f1321773
- **51.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 6814c404424248d7859214aa75014cc6
- **51.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: c23e0fd2e6d54245b95cabd99835bca7
- **51.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: 6ecb82d168944aa1a282bf52117a9265
- **51.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1020; repeated 2 times through 57.6s; refs: a807e62d4e2e4c92afc86278ea8d7239, cc296e9ffaf24307b0a13d66cf4b3734
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: bf3a7c7a109b4defb0ab2c4a302ba5ed
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d33f38c6cf2c40c1a17ad049ff4da10c
- **51.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 39d7d7c59d5d4db8a4fc4e25595d0103
- **51.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: e14cdbef0d8d4e9990caff20af05de65
- **51.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 1d47ac38591d4c3cb634ed5fccb4a75a
- **51.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1024; expected_effect="produce the documented effect of ArrowRight"; repeated 31 times through 57.2s; refs: e2e2446f2f204ed0967170a4d40a6ad6, 8d680e19440a4b649a6a626ad7454228, c73db77bcd6d4a189313b481a1bfb2f4, +28 trace refs
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: c52ee8442c1e481990e54ff4b84c6fe3
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 40ceac704fb54b249b5bdb02b58f2693
- **51.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: fd8ea5965a404b8d8351710331bb88be
- **51.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 60a8d61ae9c7452a9bc86362b8e08cbe
- **51.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 9d9f3f621b72409b8d79b87b95a50cb6
- **51.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1028; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 5f011f44593346579112fec30801bf5b
- **51.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1028; state="success"; refs: de59340ef27842279e9122b5c7894d62
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: ee43cb68e9014b53871c59a11794550b
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: e60e6c45fa4e4cde8867a8650879cc94
- **51.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: da4b99c6ed50496da7f01241feec8fe7
- **51.60s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1032; reason="lifecycle_epoch_or_applicability_changed"; refs: 56726fc3e0614a208b205e4bed7bc4c7
- **51.60s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1032; reason="lifecycle_epoch_or_applicability_changed"; refs: fbd515fa169341cd80231574d8d4f2b3
- **51.60s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1032; reason="lifecycle_epoch_or_applicability_changed"; refs: 4de37ff2ead74213baa1f112c27e841f
- **51.60s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:success"; refs: 021bba8068484424888b6e7948a25327
- **51.60s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:success"; refs: 92e7fdc89d5144f69b3cdf84a82e9bf9
- **51.60s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1032; reason="lifecycle_state_not_applicable:success"; refs: ffd86473d877418b9631ab2783219f2d
- **51.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 52.2s; refs: 986663366f974fd195f6e70304115856, 50f6d90159894dd8a035bb3f6bec528a, 130d009d287549bcbfcf10be6290db14, +1 trace refs
- **51.60s | G2** Lifecycle success; obs=gga-1:blarglike:1032; state="success"; refs: b0ca4541637f4ff091a7050e4d1b8edc
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 52.4s; refs: cb432b124e4e439f94226d881e96e9df, ea73cb0df0f64d838be3d82ee88c7354, 8eb008c741de4106a1cb6aafe7589c0a, +2 trace refs
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: c85b61a4d2c14beb879bef13e9d6e988
- **51.80s | G2** Lifecycle success; obs=gga-1:blarglike:1036; state="success"; refs: 2848c53fd6f34cbe9ef95748cf290a07
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: 8e904ada6d44432d8691b472fb1bb0c4
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 80823c136779449fbd680ec2fa956600
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 79a3e2190a8249e0883ff1548bca241c
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: a04ccbced1d34b00aee8d6ed2cef9cfd
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d506dafa8a140ec8eee8f1680ad6345
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: c7da2f3de4fc40f0bde1e4a0995037c3
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: cbd7f25fa0934286b7fca553d308dc5b
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 87930ee90741468290fb2a4027293170
- **52.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1048; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 67b14c0e02f0423a98c465805822de03
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 68b1921c3bc64319a67397000eafec95
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: 38a296d8ddc247ad889e390261517165
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 301c66bd88244235a220c40810f4f591
- **52.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1052; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 52.8s; refs: 75218ebd9e374c17b97f27bf3f61c1da, 11f15bd19911434eb15a0f3b50d79953
- **52.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1052; state="uncertain"; refs: 02235a4de8c54b6392d7cff8c154a7b3
- **52.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1052; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 23 times through 57.0s; refs: 44c01273debf441f88b57a2575765020, 1f75617850db4bc4966783d62a9ea4bf, c0efecc0c3ed447d96c2fe3500c6c43c, +20 trace refs
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: 7be2b0787e42482482d66d6917f7e169
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb5f6bfebd9a492e9de2a0f46e987c5b
- **52.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 1299ec46285941a1aa62f586b5aaf06e
- **52.80s | G5** reward.measurement_skipped: battery_remaining; obs=gga-1:blarglike:1056; reason="lifecycle_state_not_applicable:uncertain"; refs: 10ef011ae33c49cfb100369dd8d8ccd3
- **52.80s | G5** reward.measurement_skipped: nutrients_gathered; obs=gga-1:blarglike:1056; reason="lifecycle_state_not_applicable:uncertain"; refs: 1301ab131fd545c08c6367f20523c42a
- **52.80s | G5** reward.measurement_skipped: floor_number; obs=gga-1:blarglike:1056; reason="lifecycle_state_not_applicable:uncertain"; refs: 1f0a9ef043a046cabee27d29da138659
- **52.80s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1056; reason="lifecycle_state_not_applicable:uncertain"; refs: 2ed17b9bf7db48f180f1141ae31e680e
- **52.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1056; state="uncertain"; refs: 146ffeda3a554b3e8ea7eafce7166898
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: a84b636129134005a5909ae0dca94c4a
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 831cf70e7ca64e56b3b3f8d70c8997ba
- **53.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.2s; refs: bc8001cfd6f542bab17a85519a5d996d, b3f9fd96a1474ff5a437fde211489389
- **53.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1060; state="uncertain"; refs: df6229c2fed84ceaa298e5e5aef9f5e7
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: ce88c2d295804a868b7bd7ec2f565d90
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+3 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 31422d587d4e44d2976f0b193d570776
- **53.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: 766ca6d1846a4530a27856274b7c9252
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: 81e65f94235b44b69afdd5196935bea0
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: c57da39e36704539b0977c5b3591e84e
- **53.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1068; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 5c81279067aa477fa5ff0ff52c46a22f
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: d703aa11e0f74f6295756d4401e58053
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 26502111b4ff4953a1e65cadcfedb358
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 45bd9cff5f7540ea8b62957ee1e1a9bf
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6d4839fa6f854aeca3452b1e9efb4e0b
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; refs: 1679312dcd134f04a75ef9c6a9a507a6
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: 060ff0e306514daf937ef2a402aa87ac
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9941dbb41c7044b899b4caa974d0edc4
- **53.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1076; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 49ba0182a98d433aa6062350c7f95d0e
- **53.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1076; state="uncertain"; refs: 0fff038fef0e471f8ddb9c11a0d6560e
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 13f68f16808a42bb93c504579ff6123c
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4bb5b8aa2344404a81293bce3b17ee6c
- **54.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 54.4s; refs: 9f65d8c694114da8b0a5e74260eeca71, ddde7c96205f48908448b4053fbc5fef, 5074472ac9d24a5dbae68cb14316a5c2
- **54.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1080; state="uncertain"; repeated 9 times through 55.6s; refs: 70ec5754773744c4ae25de67d59365fa, 7ea4f3555f9b46d4ac7d2a7a377d489c, 1d5743ad3bb8459ca4cf4fd1af6acbfe, +6 trace refs
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: 1a70807a1bd349c485f407198b5cf657
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d324884b09bc481f8f5f34eff6ccb050
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 4461e4720c794513bd48dc5582a2d188
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fd844f479adc45978c666a0a9323294e
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 4cc8f81362ef4fbfb06e90ba6d60d845
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d46c0ee95a3f44f89a58adddc16e430e
- **54.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1092; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d70a9732b98f4b259be12a5e6f563449
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 9b7775e9a6924ed1a529b3547847bf7b
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f28b659878c940e38a1599de24584736
- **54.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1096; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 55.4s; refs: b60780b2d69a4ad09ff7f894ed160548, 09a21c20695c453481ab8009e28c7274, f25433fb70644374b3a26aace6ebcdb7, +1 trace refs
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: 8b004a1f0fb441b881f436565ca5bd29
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 95f428a04e8448dba49c1889ed3aa121
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 07649ff682f04959bbc6aa474b2d2950
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: a2916ba4fbaf4adea9f1b523924e21ac
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 197187efce214ca9afdd5c545855e44b
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: f9c3caf304ff4e028f6548a9c018d026
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e885ac16544a4c9fb1648eb8fe349a5c
- **55.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d8733907f59a43b09ce4a9b2df98dde7
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: d7c17755db3a4199911246a55d429a2f
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 056c445472ba4044b39db3097d01d5e8
- **55.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 56.4s; refs: 85196ff6cef24292afa6d54813275403, 56aef12f368f4d3492c0ff653f0dd745, c52daaab82a94553b39ab640996d7a1f, +1 trace refs
- **55.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1116; state="active"; refs: 4578e74ceb0b429bab98cc2da2970605
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 250c4c59a230437cb776288441077ef9
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fb084ad01a74999b72e2954dc94dfe2
- **56.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1120; reason="alternative_visual_anchor_missing"; refs: 9caedd3602f24462b59b2c35c24bf332
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 2bfb4f1e82f34f21bed712efa549311b
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e53e8c2081574095a64b77325f7feb79
- **56.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: 96bb7bf16ccb4463ab211ed3ff5e9f86
- **56.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 98c7db5dda4c41229917a998395ce879
- **56.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: a1ed9a06b56944cca80d776a5b0e7ff5
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: 3652188126f84cfba26b19a32ed11a96
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d5ecdf46f0e84089b4bbecfbf5ce85bc
- **56.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 108e54574d9c4fe9a7a6fc5ba13d5ebd
- **56.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 32330037eeb84656956fbd4fab8fbc76
- **56.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: c61af2a8a49349cf8f9705b5e697d284
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: 485e34280da144d2a7eb76913b13b6d1
- **56.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: d047a60ad89d4d2e8a0c48ea072a341b
- **56.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: bcad74be63a94e95ada5442c13781aea
- **56.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 0c6d02e5b91b4c3eb4c7f53e3c84fcbe
- **56.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1132; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 96711c8d495244e8a93613face81cfe6
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 499ca0f4934743e8a96fac83f8b83c2a
- **56.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 6513d327e0b14720b2d27cfdcf5dfd85
- **56.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 27ec9e61116f4e7c9ddc128887e4dc91
- **56.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 04c7b81fcbcd436db5989cb048389997
- **56.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 57.0s; refs: dcd77061e7d7435d8c41cdc21cc95374, c992e4874b9c4b6e92d52777918900ac
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: 533dd855007746db919bf9756847fa6d
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: de312773d6d64c3faab5caa47fd896b5
- **57.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: aabdd04cc6124db1bf0e24882529cf3d
- **57.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: 211e67a47f1846af81f31e48cda37e80
- **57.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: ef5e629069804a81be5f3716cd19d9c0
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: cf1ffd65d0e945129cab15aeb66e890f
- **57.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: a84b555e853046b6a8ea4697f790a36f
- **57.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 39454d5720a44b238f7e6914f6800bd6
- **57.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 749d0a98238b40bfa641e204b6687491
- **57.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1144; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=appropriate; repeated 2 times through 57.4s; refs: dd5210f3d8ad417195b2dd6ebfe13b15, 135ddc1de66b4f9c98edebb9e7febbd6
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1144; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; repeated 14 times through 59.8s; refs: 833977973b0f4c8ebd13070e0a813257, 10ef0f031e964b4f85e26c7174ae4ef5, ce9a9e2131424d3b9432ee22062a8910, +11 trace refs
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: f3625cdfec394df89b8908eefd981ec3
- **57.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 28f1bb9fba634bc89477ff784f855d07
- **57.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: aaf9a0a2628948ca92fd2e5b3348eef9
- **57.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 710e1d59d74949f0aeac942880f3c676
- **57.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 924184550fe448768a1d6f69b4f1b3dc
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: 3b4c9f6fa1d94e2285a5b2b8e5b584df
- **57.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: fa6471370be549e4a5da21b719e88974
- **57.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 4afcee1c323640e59df0b05b6fac5d28
- **57.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 29226115bfd845fdbbfedb4d6b982182
- **57.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1152; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 57.8s; refs: d6d9b35fa1a74da197f068c1bdf96389, c2dae0878878449f936cb712d00f40e1
- **57.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1152; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 59.6s; refs: a415f90e58f74413851d7b72d6105fd9, c06e8f8dbf164afea09fb59fa5a59b14, 644ff58d5a6e41af9023259e421764e8, +3 trace refs
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: d3a363e459fc4bbaa582f9116be8ee28
- **57.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: b1e79d990ff14371889e20f4cd86667f
- **57.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: a3de36a7eea0462e863204e9d23f8318
- **57.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: d9f191a78b0c4760ab593e642a520eb7
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: 2f4466d4ad77408586e179af26fc0e9f
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25a9339d049349f98e5cd26d42ea49f3
- **58.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 6a89965a308f4ccf82006d9cab01515a
- **58.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: fe0f173dca5c42d6bd953227fb2e185b
- **58.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 84f04168abd14ed9b5422079a9b27670
- **58.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.2s; refs: 992f2e1415114afcb63d5e826d76779e, 123db3c1b463462b82dbe179cdf6118e
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: c7ced61824ea4f89b3e4d60c015fd25d
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f60539233384b0789a1b5a74fc90c4d
- **58.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 3286a5c9e83541e6a4abd76d631c303b
- **58.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: ba424d6e524e4c9da2dc0bbe12f65511
- **58.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 277dc6c208244a81b7338594da46523d
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: ebae4e6882fd467bb6ba1a806bf33728
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5e8aea4c1e804b10afab0b07875ad5d9
- **58.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: f11a7fc9d11b46fb98fe6787b2740b2d
- **58.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 354e6742c6a74b4c909c4b73e4ebd5b4
- **58.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: c2d8797343fa499781c517a9d5f3da9f
- **58.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 8 times through 59.8s; refs: d23a2a0c1085491e92bc3b8560708313, d3c3f03588c742f7ab02354acddf9c49, bd695b70200048b59ee80d18e78b6592, +5 trace refs
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: 13e8ec0a727c4a12bd50662f3d728f2c
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 99269b4377a14e83a88d1914a4265d3d
- **58.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: dce2676da07b4b86897e28670face3b5
- **58.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 6111620cf2d542679630710280daf94e
- **58.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: ff0fedc66170471abdc236a3a909e4ef
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: fd8159958d514e56bf2383f9938d4070
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f7d03e7c08364bfc8c767a70f6b76f31
- **58.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 2c336eb102544b7098fb080a2a7b8f98
- **58.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: a850f1bb5a0b471b815c288ddf987a0d
- **58.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 69c331c80c5c4e5592d06c9d271e6e8a
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: ac773607c8144331bbbda417b5f95d65
- **59.00s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 8ff54da34b7b4d2a84295481be8d57f1
- **59.00s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 813ea724603549cab594927bad6cbacb
- **59.00s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: a2de4804c55647f8b8c27c264056f57c
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 7de225725d744f8daeb6479be3bf7fd2
- **59.20s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: e610eca55d454d76a1ba7034a14a210e
- **59.20s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 834875986e22422fb70b6f1bcf104c13
- **59.20s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: e46440d37a484db4a5122901772aaf03
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: bc8da6d0a0084117b194ede3d442bdbd
- **59.40s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d5f7499e9564c82b2ff0c2a78afa2ed
- **59.40s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 4cf2e648ae1c4c5293b92212479597bc
- **59.40s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 8bfba9f8b2d6443bbf12b47d1c1ef245
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: b5ea137cdd484f2e865c5567388e97fd
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee804297fe4040f992645f5795fa67f5
- **59.60s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: e69c153267c14a7f90adcb9a03cf2b08
- **59.60s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 4b7547e52a7448269b2c4a7f2faab0a0
- **59.60s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 1f6708d3e5d9438ab8eef4c5c325ca65
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 2a5388b8307441f2bfffcf102f357b16
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e6c6eb4c3429421191b4da320f0d754c
- **59.80s | G5** reward.indicator_measurement: battery_remaining; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: b71a097f8b93453288789d4aa5f8f649
- **59.80s | G5** reward.indicator_measurement: nutrients_gathered; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: dd12731d193a47ad89f76d32f19a0ee2
- **59.80s | G5** reward.indicator_measurement: floor_number; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 8752325f740b40519baf7a0fe76874f8
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: bebbbaf6b33d462884440c294740a5e3
- **79.48s | G4** Inputs released during interruption; refs: b113dbdf6be24f6b9663ce15fee7d7c5

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 4 | 0 | 2 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | ineffective | 0.66 | associated | `dd5210f3d8ad417195b2dd6ebfe13b15` / `gga-1:blarglike:1144` | The player is near the right edge of an open area; moving left points toward traversable space and away from the wall. The visible sprite position does not change over the supplied pair. | dd5210f3d8ad417195b2dd6ebfe13b15, 728bd2fd89ba489cb313aa1a23642f22, gga-1:blarglike:1144, gga-1:blarglike:1148, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000001144.jpg, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000001148.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000001144.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000001148.jpg |
| blarglike | cpu | appropriate | ineffective | 0.61 | associated | `84348a345ede493cbbce175ba9004c03` / `gga-1:blarglike:160` | The player is in the upper portion of the visible traversable region, and the stair-like objective marker is lower in the map. The player sprite appears stationary across the pair. | 84348a345ede493cbbce175ba9004c03, ac3dfcb1f5a74621a02075ea94f3ccea, gga-1:blarglike:160, gga-1:blarglike:164, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | unclear | inconclusive | 0.9 | unresolved | `fc17d5757221446c8f85c18f75610a2f` / `gga-1:blarglike:268` | The pre-action image is terminal and does not provide an active state in which to judge directional appropriateness. | fc17d5757221446c8f85c18f75610a2f, 5e114de01edb4835b250eb511beceffc, gga-1:blarglike:268, gga-1:blarglike:272, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.63 | unresolved | `d6f03beefe11419d8879e36a79dd881e` / `gga-1:blarglike:316` | The visible player is near a dark, unexplored section; moving right toward that area is a plausible exploration choice. The pair shows map reveal but no clear player displacement. | d6f03beefe11419d8879e36a79dd881e, 207ea6ab4b0042cfaffd08ab6d0e193a, gga-1:blarglike:316, gga-1:blarglike:320, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg, data/experiments/V10.2.38/20261208_2345/episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000320.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000316.jpg, episodes/20261208_2345_r01_01_blarglike_blarglike/screenshots/frame-000000320.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 1, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 1, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `73.144s`; investigation duration this resume: `389.549s`; cumulative investigation duration: `389.549s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1255.422s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-PLAYER-IDENTITY-UNRESOLVED | complete | complete | 170.412 | 200.0 |  |
| V887-01 | incomplete | incomplete | 72.833 | 200.0 |  |
| V10.2.38-INFERENCE-FAILURE | failed | failed | 64.194 | 200.0 | ValueError: updated_classification.roadmap_milestone 'V10.2' is unresolved or invalid |
| V10-STRATEGIC-GUIDANCE-PROGRESS | incomplete | incomplete | 82.11 | 200.0 |  |

Codex reported 4 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


