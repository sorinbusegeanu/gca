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
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 98.57926005497575, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `63c0f8e98a0f4bb1aa4124c5eadf5a37` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `abc481cedd714a0a9b534bc2331c1c9a` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `249b3889feba462d9e182213c769792c` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6896760748c94d06a5e36b3e92de5e2b` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1c7af7b110204869b4336aeea0afb6e2` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed44cab192c0412ba0b69ad7a06fa1c2` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5f6d9c2d0be04bafabda3a617fe7bc13` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7bc8bc83019345e7a22bf4f84a4a095e` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd36cb972cf2492b8f5389cbeed838e4` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1ac197c3adc94b18b515b6049f19ebc8` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8ddaee96897643349b906b5da9bdc932` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dc32a7029b434a98b92a9b335dcdfdc1` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 6, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 34, "motion_identity_observations": 18, "physical_input_events": 271, "semantic_identity_observations": 16, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea86d510a37249a0b1eae713cf9c85bf` at `42.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2aaddbf5aaea49f1b7ed04efa51569f4` at `42.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `95af7fd4a416444caaff0935bc1676e4` at `42.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8fbefe40f1e545fea6984ea91ec14a46` at `42.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a0a4922e94d4edb9c61345bb9d055ce` at `43.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a95d2c64d90340539d5313e36d7c8ac2` at `43.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `777cbae469ca49dab34a950b841e4db6` at `43.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd37e863a54e460bb08c6cafc1e238ed` at `43.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `beaf025ce24f46e785eda37188a17712` at `43.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fafa0856f7c748e1944e51cfdebb7c78` at `44.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `29d89ac019684740b38c7d1241d80394` at `44.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `337a3a78e2c346c6859c566888c9f450` at `44.4s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_2354_r01"}]}}`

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
Value: `{"event_count": 6516, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [8.27215180802159, 17.818160481983796, 30.52114295703359, 14.020223803934641]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3325, "prompt_tokens": 90836, "total_tokens": 94161}}, "bytes_written": 22330435, "dropped": 0, "dropped_essential": 0, "events": 6454, "finalized": true, "flush_complete": true, "flush_duration_s": 5.285895895212889e-05, "instrumentation_overhead_s": 1.2719349196413532, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.21681486314628273, "total_instrumentation_overhead_s": 1.2719349196413532, "trace_bytes": 22330435, "trace_writer": {"bytes_written": 22330435, "dropped": 0, "dropped_essential": 0, "events": 6454, "flush_complete": true, "flush_duration_s": 5.285895895212889e-05, "instrumentation_overhead_s": 1.2719349196413532, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 22, "saturation": 0, "serialization_s": 0.21681486314628273, "total_instrumentation_overhead_s": 1.2719349196413532, "trace_bytes": 22330435, "write_errors": 0, "writer_busy_s": 1.26557661825791, "writer_terminated": true, "written": 6454}, "write_errors": 0, "writer_busy_s": 1.26557661825791, "writer_terminated": true, "written": 6454}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.075768, "p95_s": 0.087, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.015104855245734981, "p95_s": 0.01743958401493728, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.1115, "p95_s": 0.1309, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6cc93bfbd7f943428be639417227b826` at `80.99716857401654s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3204293430317193 s; successful requests 297/297; stage samples 1186.
Value: `{"recommendation_age_s": {"count": 295, "mean": 0.2898036076868805, "p95": 0.3204293430317193}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 295, "mean": 0.2898036076868805, "p95": 0.3204293430317193}, "inference_s": {"count": 297, "mean": 0.08057945650948921, "p95": 0.13398993597365916}, "preprocessing_s": {"count": 297, "mean": 0.03277726214526453, "p95": 0.08204561902675778}, "queue_s": {"count": 297, "mean": 0.03710620835900106, "p95": 0.0864378719124943}}, "submitted": 297, "successful": 297}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 1, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 295, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 297, "lifecycle_samples": 297, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 271, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 297, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 271, "effective_actions": 272, "physical_inputs": 271, "selected_action_decisions": 272, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 15.919191999999999, "p95_s": 30.521143}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 8.585517850937322}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.32323232323232337, "lifecycle_s": 59.39999999999999, "observed_s": 19.200000000000006}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 16, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 8.585517850937322}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_2354_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 8.326696126023307, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.012882490991614759, "provisional_before_first_decision": true, "request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "stage_timings_s": {"commit_s": 0.03984881890937686, "eligible_wait_s": 0.000766881974413991, "inference_s": 8.272152, "request_preparation_s": 0.00021762901451438665, "route_to_request_created_s": 0.0006632560398429632, "scheduling_s": 0.01154901401605457, "validation_s": 0.0004219129914417863}, "validated_objective_delay_s": 8.32508717093151}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 82, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_2354_r01_01_blarglike_blarglike", "guidance_event_id": "79c9dcb3a1f24a939a9abbc7cce42d28", "guidance_request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2354_r01_01_blarglike_blarglike", "guidance_event_id": "eb4208d402ad41fd8e47e2d49dcaa653", "guidance_request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2354_r01_01_blarglike_blarglike", "guidance_event_id": "0ee121e7a7ec4e2fbb979a9763ab2373", "guidance_request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2354_r01_01_blarglike_blarglike", "guidance_event_id": "da981e219dec44c6a297d5501277d148", "guidance_request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_2354_r01_01_blarglike_blarglike", "guidance_event_id": "3437fe5d369c4b8eae942fa7f407dafc", "guidance_request_id": "1bc5a43068c943b1a2f8a89ebacf1e3b", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `79c9dcb3a1f24a939a9abbc7cce42d28` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eb4208d402ad41fd8e47e2d49dcaa653` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0ee121e7a7ec4e2fbb979a9763ab2373` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da981e219dec44c6a297d5501277d148` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3437fe5d369c4b8eae942fa7f407dafc` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b1b3083f1c774c5eb5e39aeb3af3e766` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3218636ad47f4ea8940a44fd33cc352b` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eb4c4c696c8541acbea55db41bd114b1` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `21ffae9e93164fe88ccb45189a2a6142` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fe0422e0ffa24e308591b125f7c9b3cc` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fdb79f08faa7407597517399ac4a6d38` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3555bd1950ba4078a7fd22e0ac56c7d6` at `9.0s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 202}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 186}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 186, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 1, "unmatched": 0}`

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
Value: `{"leaks": 0, "reward_records": 389}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 186, "pairs": 0, "reward_events": 1, "score_samples": 61, "uncertain_measurements": 139}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 349, "malformed": 0, "scene_transitions": 0, "trial_events": 349}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 220.007 | 0.009294623659174224 / 0.011516222963109612 | 297 / 0 | 267 / 30 | 0 | 0 | 267 / 0 | 271 | 0.23695066868846487 / 0.26531955297105014 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 297 | 220.007 | 0.11459140548982692 / 0.20702968898694962 | 297 / 0 | 1 / 294 | 19 | 0 | 1 / 1 | 2 | 0.230621651513502 / 0.23679893603548408 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 295 (100.0%) |
| Strategic LLM | 5 | 3.704 | 17.657919749999998 / 30.521143 | 4 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 271}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.009294623659174224 / 0.011516222963109612 | 297 / 0 | 267 / 30 | 267 / 0 | 271 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 297 | 0.11459140548982692 / 0.20702968898694962 | 297 / 0 | 1 / 294 | 1 / 1 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 295 (100.0%) |
| Strategic LLM | 5 | 17.657919749999998 / 30.521143 | 4 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/295 | 0.0% | no attributable action-effect or objective-progress evidence (276); recommendation rejected without an execution outcome (19) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (4); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 148 / 2 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 149 | 149 / 1 | 139 | 139 | 0.0 | 0 |
| 60.0–80.99739713291638 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `469f151084184652ba309470fa639037` |
| 1.2 | 0 | 0 | 0.0 | 0 | `f18cbea002974a92830a0f98129e0133` |
| 2.2 | 1 | 1 | 0.0 | 1 | `5ad545e822764417a97a712a8e480893` |
| 3.2 | 1 | 1 | 0.0 | 0 | `d2951fd974f24b5cb1b45adcff3aa878` |
| 4.2 | 1 | 1 | 0.0 | 0 | `546beb8e00964b16a61c35ed52e50e37` |
| 5.2 | 1 | 1 | 0.0 | 0 | `f515fefbe85f47ce84c0b4c47be8f5fa` |
| 6.2 | 1 | 1 | 0.0 | 0 | `34be50fcd08a47ed981805a0aab078cd` |
| 7.2 | 1 | 1 | 0.0 | 0 | `725e708e4a8948b2bdc40f323838c23f` |
| 8.2 | 1 | 1 | 0.0 | 0 | `2d562fd99c4b4c8da0978fed7444ca3b` |
| 9.2 | 1 | 1 | 0.0 | 0 | `7c62403a628f47778e36f523a9f5eed3` |
| 10.2 | 1 | 1 | 0.0 | 0 | `69f171b6eb1845b283864f35db307c49` |
| 11.2 | 1 | 1 | 0.0 | 0 | `441245cb08ac419482e39730efed95b8` |
| 12.2 | 1 | 1 | 0.0 | 0 | `14fa02195ece494e8c47adbeb6f0ca79` |
| 13.2 | 1 | 1 | 0.0 | 0 | `e89f65dfc3414baea82fcfd0630a9253` |
| 14.2 | 0 | 1 | 0.0 | -1 | `9f3ce8601b5248329b721278bcb24ef0` |
| 15.2 | 1 | 1 | 0.0 | 1 | `1021924503f5459c8093f3b14da95c94` |
| 16.2 | 1 | 1 | 0.0 | 0 | `911639252c514df29bb5fa4c6c2d771d` |
| 17.2 | 1 | 1 | 0.0 | 0 | `55b14187f987450e8e2908aecb623867` |
| 18.2 | 1 | 1 | 0.0 | 0 | `b0ce1d5afe2d4df9ada213df4b6d1299` |
| 19.2 | 1 | 1 | 0.0 | 0 | `5cd39a1837df4c50a3ca75c3c13a1e25` |
| 20.2 | 1 | 1 | 0.0 | 0 | `c0b685f0b84c4967aa8b8b32d6662a76` |
| 21.2 | 1 | 1 | 0.0 | 0 | `5f67a106625e4f6da87305b31b636d01` |
| 22.2 | 1 | 1 | 0.0 | 0 | `1055938575b24e558183ea48973f298f` |
| 23.2 | 1 | 1 | 0.0 | 0 | `fa1bf56e84b442e3bbadd4c83c9a1894` |
| 24.2 | 1 | 1 | 0.0 | 0 | `51e1a91dec484032afe0a2c81c3429fe` |
| 25.2 | 1 | 1 | 0.0 | 0 | `2d8b03f5bc90451387f04a75434a6d7d` |
| 26.2 | 1 | 1 | 0.0 | 0 | `5cd53ba8c81041db9f9aadea0140c3ad` |
| 27.2 | 1 | 1 | 0.0 | 0 | `3265c9ddf19248ddb00add388ece7527` |
| 28.2 | 0 | 1 | 0.0 | -1 | `cb9711f30c1246158597cba671858145` |
| 29.2 | 1 | 1 | 0.0 | 1 | `259e9b4a55b24f1a90e9deca84c28d7b` |
| 30.2 | 1 | 1 | 0.0 | 0 | `6888614996f647cc88fe3317a63f9a33` |
| 31.2 | 1 | 1 | 0.0 | 0 | `c5a4fe2dda9d425e8f6770d7223cbbb5` |
| 32.2 | 1 | 1 | 0.0 | 0 | `0fe8b875b2074e6499f98a83178d7573` |
| 33.2 | 1 | 1 | 0.0 | 0 | `d3a848bf7fa241629e3f47925fa8476b` |
| 34.2 | 1 | 1 | 0.0 | 0 | `5258fdd07bd94dbeb537d46fb9a12766` |
| 35.2 | 1 | 1 | 0.0 | 0 | `4ccd027916bd4a2bbd4352eecc85abe6` |
| 36.2 | 1 | 1 | 0.0 | 0 | `c4456a2652c447da8a7f201de709c85c` |
| 37.2 | 1 | 1 | 0.0 | 0 | `7d25167a306441aeb65d72ff6bd6af65` |
| 38.2 | 1 | 1 | 0.0 | 0 | `ce4d795dd7e54f0d91f7aa05684ae971` |
| 39.2 | 1 | 1 | 0.0 | 0 | `e85c813b84a441ecba9d99e9e23b13c8` |
| 40.2 | 0 | 1 | 0.0 | -1 | `9fbf1340b9e04d55aa887334c8046d7a` |
| 41.2 | 1 | 1 | 0.0 | 1 | `fb5fbbcef3ad404aa82d7e0d74ed2bac` |
| 42.2 | 1 | 1 | 0.0 | 0 | `7462116b4620442ab4e3d337191867c9` |
| 43.2 | 1 | 1 | 0.0 | 0 | `638ce42ce2ac4f409782f5960ebf45eb` |
| 44.2 | 1 | 1 | 0.0 | 0 | `87f6a26cad9146aca591ab92786ca193` |
| 45.4 | 1 | 1 | 0.0 | 0 | `b24c4b95ec2045f9a4a837abfbaa8920` |
| 46.4 | 1 | 1 | 0.0 | 0 | `dad9f95f46bc4e7d8b01410c6bbd2638` |
| 47.4 | 1 | 1 | 0.0 | 0 | `adb4fb25847b466f8d8462835ace59a3` |
| 48.4 | 1 | 1 | 0.0 | 0 | `9baabbe20a5642468d29bbb495e95a56` |
| 49.4 | 1 | 1 | 0.0 | 0 | `e92afa729d8442c288c21cdf28b5b484` |
| 50.4 | 1 | 1 | 0.0 | 0 | `4160725cb89142e7b7a84b88de010b30` |
| 51.4 | 1 | 1 | 0.0 | 0 | `2c540ccaac4c4f12ad3469571305f8f9` |
| 52.4 | 0 | 1 | 0.0 | -1 | `3b41f5289bbe406381d9455d8f9a243f` |
| 53.4 | 1 | 1 | 0.0 | 1 | `92fa117a85924d5599d4a9026571080d` |
| 54.4 | 1 | 1 | 0.0 | 0 | `e3562a0eed154d9da9086c835ffa6d09` |
| 55.4 | 1 | 1 | 0.0 | 0 | `0170a89a722b4c0eb0e95d271b747ef5` |
| 56.4 | 1 | 1 | 0.0 | 0 | `09546fa80c134e14b982a56ea4b23835` |
| 57.4 | 1 | 1 | 0.0 | 0 | `7c8eee4f85444c8fb2f10e6814291513` |
| 58.4 | 1 | 1 | 0.0 | 0 | `de90be0caae14554961e7f5bf9422621` |
| 59.4 | 1 | 1 | 0.0 | 0 | `349e65cfc2e447d9959bd08c7372c966` |
| 60.0 | 1 | 1 | 0.0 | 0 | `db2bdca56f1a404bafa7267fc09dd97b` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 94ae30e69a2444feb0afab61d36dc756, bea581da69ac4c98b1131a8704eba9d4, ebb55a288f0a4b949b5daafa9432f7a4, 465d524a1e1545228ad0a4d6e6b86c53, 29e1d607b0694e1b947df194f037f950 / action:79f5e0b637a7b713 | ce2dc8ad16f549afba065fa71433a2a8, 383fbcc7b96a4b289c137d265450edaa, 5e6261f053b14f218d259b15ce9c0c78, 01b4c307ed4b4fb6aeba25fbf373065c, 9a76daf3a0ce4955b8dba5c8efedd838, 8649df9b893e4e66a772984daf9e1f1c, d862af26fe994f548b7453ab2e79335d, dfcf2bb846e847bea6377c0de425605d, 8e16760eff78417d80ef17d2591e4077 |
| repeated_stagnation | ineffective | 0.9 | 94ae30e69a2444feb0afab61d36dc756, bea581da69ac4c98b1131a8704eba9d4, ebb55a288f0a4b949b5daafa9432f7a4, 465d524a1e1545228ad0a4d6e6b86c53, 29e1d607b0694e1b947df194f037f950 / action:79f5e0b637a7b713 | be34fc65859c4709ac4344d399cff1dd, 383fbcc7b96a4b289c137d265450edaa, 5e6261f053b14f218d259b15ce9c0c78, 01b4c307ed4b4fb6aeba25fbf373065c, 9a76daf3a0ce4955b8dba5c8efedd838, 8649df9b893e4e66a772984daf9e1f1c, d862af26fe994f548b7453ab2e79335d, dfcf2bb846e847bea6377c0de425605d, 8e16760eff78417d80ef17d2591e4077 |
| repeated_stagnation | ineffective | 0.9 | 9e2327ec470d4c2ab992ee0ba10e7662, ee3ca25bfd394326a9483e704c4e3c7a, 6b4cdd58f96b4d6084cda59195d6b696, c1bad374fc2047ccbcf5403ed8b12f8d, fcb226dd65ed4d638aca9bb536e4c3df / action:0d44223ff9a2d01f | 1910ab1af529435183a93d6ea846d48c, 7d53302dc64a4be08e5148b1bccef345, aae69be180584676a6f23a2b5ef5fc86, d1df3a49774b47b9b407d62b370e8d1a, 4732f589c9af4d80bc34700db291ab69, 1068c0fcf0dc4c51aeb58fa79497fdb8, e62fc2c95f374189bb60dc6067b32149, afa488d2cdcb40a38e599ae0934f1ce6, 0b969f70522441e7a0d8a6fe5e5e5794 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `75255cec69dc4cbc8f5d91625a68efef` / `gga-1:blarglike:80` | 635c1ad4268c4692a7b6a9ed4191b0b0, 7d08a629db1e439aac3837796b67742c |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `576e13659f9347f4a21279e37ebaac59` / `gga-1:blarglike:468` | e25144c22a0a409da216c3e7e28c3f70, 2563b1dea5434964a52f38d0ec3cff03 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9ebe122007ed4e1fa2b2f109a493b0c9` / `gga-1:blarglike:472` | d31265222e9b49639fccc3fee1db7e4d, 6c34e328baf24a458b3cd409dcf651bb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ce61bde21f5149cd84657e6afbc6ec90` / `gga-1:blarglike:488` | 3df9203d525248168c0999dcc2b434f2, eaf597c4360f494e897eb1c93ffea5e3 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8a4d555adf0345308b4f897abb0f7d48` / `gga-1:blarglike:500` | 6bd33b8f09c943699b80c937e1dadc8f, b9bf265ac5dd4458b5169cf791b4c8a8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4ecfa175c9ac477daae919521cfc8707` / `gga-1:blarglike:508` | a8995af23e6342369356d0ae55daf4dc, 1cc002017b0f4fdebb09b0ef4e7a66e0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7b44c92a469f46c8a455aebd25f29f96` / `gga-1:blarglike:516` | d8812690483943a39b334d30a807a495, 10bf5828a4154042ad1f3fb7df14c059 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5d457c295a8c4ef7956fa56face9e3f4` / `gga-1:blarglike:520` | 53c0b4e96d0648ecb59ec58d9f358673, e7855e046a3c460899bcd1e7740cacf7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c2c1bb0bc50540b3a3287233623f4b11` / `gga-1:blarglike:524` | 55691554918e4cd69bd903c820f0e2fc, 9bb2d806ed394bfab6d3245b392923ee |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2c746a6761ea421b92a9b4745b381780` / `gga-1:blarglike:528` | ce70ce8d46d64934a06a9a3150fe137b, 4b88089ae55f4d9982e4d506aacbc92f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6d48be99a3be4df2a5614ac5ccb6eb0f` / `gga-1:blarglike:532` | f7f884569baf44db8b1d084cb67bfb69, f3bc896f042647f996d254a87e6bd961 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `80aba831b8064f1d902df4c7257b1ef7` / `gga-1:blarglike:536` | 29c733f2b36c45c79856e37032e7c0af, 36786693299c4abd9eac7af7fc06e9a5 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 186 | trace_explicit_signal | e899a8edf2ca4423b39563bbf6440226, fc2c8d59b43f4bb49dc7fc0a313e8b00, c5938f8de1074e1fa168b2d185598425, 624a7388ae144aeab13dc929eaf08fbf, 31d28c51968a4daaa6425ff44bd586e9, 9985a5fcdcd24951a73e0a481c5833ba, 4a01dbaec37943938589857f4ef1a98d, 0e9e0ac0693c4da58474d22e427db9ab |
| stale_guidance | 1 | trace_explicit_signal | 6cc93bfbd7f943428be639417227b826 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=295
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=2, discovery_retry_cooldown=1 | 63 / 202 | 13 | 47 / 0 | 2 | 12 | 1 / 186 | 0 | learning_eligibility_or_application | extraction unavailable or outside expected range=278, no_compatible_confirmed_baseline=3, change_met_confidence_or_repeat_threshold=47, unchanged_within_tolerance=13, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=2, lifecycle_state_not_applicable:uncertain=68, attributed_reward_not_applied_to_learning=1 | fe635a36aeab4d8cbc2e55a0132e5d76, fbfce29b48a54cc5989f7d762faed5c4, 40c1a74a5de74acbaef1f8f18aff8a97, 31b97ff150bf4437846233e65c1f6f97, 7a0bfd12b4ac4e45aac7528068c16024, 1ca5cbcb7cf84027a085012438bbd1b0, d97f7a8efe96421888c1f89347149b5f, 0ab751949ffc4a13a0df38d2395999e9 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 171 | 6 | 96 | available (131) | no_positive_active_gameplay_evidence=126, two_frame_activity_or_title_transition_confirmation_not_reached=126, no_confirmed_post_dispatch_gameplay_input_interval=122, feature_frame_not_fresh_valid_or_same_episode_scene=100, current_terminal_loading_or_overlay_evidence_blocks_active=17 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 4 / 44 | 14 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=8; assessment_returned_unclear=2; not_sampled_within_assessment_budget=30.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_2354_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 53389658850147938f820e1c1709ec02
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 12271922c35e4546979670e3e358c2ff, 96ac7f9cd8444d15812555b36b8ae9b4, 90f65c1f90d140ca9b7e2ada7e69647e, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 858d9922423d4217b3ff7eb68dca2893
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 55.2s; refs: fe635a36aeab4d8cbc2e55a0132e5d76, 40c1a74a5de74acbaef1f8f18aff8a97, 31b97ff150bf4437846233e65c1f6f97, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 9a1160579f824d9fb50df3a056d6daca
- **0.40s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 5f6ca4b0e4894526a79f783f4d729c1f
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 63c0f8e98a0f4bb1aa4124c5eadf5a37
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: 8dc6e5e2c1b1472ea37eaebaf73791a7, b30889eec3ea43aaad161a5e557eb6fd
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 95ba5979561944218c92b4fc73d857e0
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 347618acf937412ea4b88d96ac46bb81, bc9db6b997354d45b2b319d445f5499e, 08457e956100409387b1cedb18638844, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: dd67bacbe3cf4a9c8a1b73d54efc2574, ad413fd6041f4de18cd1409ff330fece, cde9ffbc33494de5920dc170195081d0, +2 trace refs
- **0.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:12; refs: f40b42ccc2744d64ae4b68ee7b0dca23
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: abc481cedd714a0a9b534bc2331c1c9a
- **0.80s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:16; refs: 12ad32b30bfe4ac7a78cf8aa5aa04dee
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 249b3889feba462d9e182213c769792c
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 53127d138de54972be7009b9bf025fc6
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6896760748c94d06a5e36b3e92de5e2b
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: f2226f37c8494f908b14b918aaf7e4df
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: a85a2fb698004caaa941ed89bc7a7a08
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1c7af7b110204869b4336aeea0afb6e2
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: d83f81b9ad1b4b16a99b64cd398c5f96
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 2708e8cf42684120993896c682e34804
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ed44cab192c0412ba0b69ad7a06fa1c2
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 1f665cf2ada54d748cedbe24321bb5fd
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 8b259d954c404ac792deec196166b6cf, 7479d3fd26f64415bd52d38a76c4e428
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 2314a2f62f454662996ec0b197e0b0b0
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: a7b87aaef2dc4c0faa77c572e3423383
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: ac95e048e6ce479a90642e74442ccb02
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7bc8bc83019345e7a22bf4f84a4a095e
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b40e37d3cc0147569e0ba8d090771d38, 78a929ba136e4a9191ea4c0ed1f9c898
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: e1031c7d6e944a89b0635204a5588ee6
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 9ac2b8803e054161afe122abebde9c6d, 92b13697c5dc4c41a25a5b49bb9e7a73, e77f57e0f6d5420399a4df4e0d490e36, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 47a9aba172ce4021b733bb3ae1dc9101, 416b28c56d1b4a158ba174d370136f5f
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 0567672e64a14403ae177729c989629f
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: dd36cb972cf2492b8f5389cbeed838e4
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 953f99e45d5a4974b6918f4e368cd25f
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 73549d4dffb64c75871474827b3391c7
- **2.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 1ac197c3adc94b18b515b6049f19ebc8
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 2.8s; refs: ed6436c5bd9c4f90a7af644426af05bf, 4166ea4820e94bc79cbddf6ca352c11b, cea69c7621234dd0b2d23d218cf87102
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 74540f48d19048b997bcf15cfc4bbaa4
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 2.8s; refs: 151c20ee65454282913b355c4845e19f, 752c73cb43fc47a8887e14de07e80732, 0d27b75a0b1b4385b96a1d05e8ae9f83
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: d42dbc41c29c43648518c761d17525f8
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 8ddaee96897643349b906b5da9bdc932
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3c34c4f1e05c4fd2987943b82eeb55d6
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 7e4eb4531dbc456e9c9b4a8e1a97b019
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: dc32a7029b434a98b92a9b335dcdfdc1
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 1384ff3a5df14338934fa8db7e5b9034
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 902f34971bec4091958242fc5c652a72
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: bcdf2cde34ae4dbe916215dc06bf6265
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: 3bb2e7619461405581286a56cf4a760d, efe828a1de114bfc8670f623a0d4c7aa
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: 991ca7b4a2b4417690034f9ff2a67053
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: 4412078cc0c54e9282cc78b2c351db54, bb7c774e50bc4c188c8b13fccf1aba92, 3e351ef5be514449a3fd9259fec6360f, +12 trace refs
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 3.6s; refs: 44d138c2dfb142e7ad49ca5a9dd0cb83, a07e537ef302406db90e87f60c7ec5ba, 88d48b9a9dfa46e9b548dcfd63ad1191, +1 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 1148d6acbb374fd59d111a98765f41da
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.39; entities=[]; refs: f5b3e0fa8b9841c9b8a3e416b69c8995
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: dffc551c1dce4ae38793b7e66f9e01d4
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 2021720c27994e9d968ccc55afdd25fe
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: 6d642285cd6f4f49b6b062ed01cc228c
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.6s; refs: 0895fa6a75f24340bfd53e8227f74654, fd8be046d9a04d0392f5e3a889f34a7f
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 3.8s; refs: 365e3a57c5134e29be990f26fdd03f23, 94be46f6a7194f7bb15b5ce0be51c955
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 44667a936fa740cf99334318f91ddc57
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.43; entities=[]; refs: f8999a97ddcd490187c47a4274e62acf
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 4f44635521ca4523b0f3787f710a03de
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 9b3d82eb104344f989031a00154c3701
- **3.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:76; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: a6e21e841e9743d7b222e88dd9eed23f
- **3.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:76; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 7.8s; refs: 49af92d8e84d4a7b9a03c93bd437dd98, cbb45c456d904fe2ab3bec9ad3392f40, e2d2cd2845f24763a00fca2c6ffbc69c, +18 trace refs
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: e717de0321934a67bd1c58d94fa6f646
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 0f3eb4f6d26c42a58dfca70137768e7c
- **4.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: a74f0b1e741f4cb7bdfaec482f00ae43
- **4.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:80; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 0f760d393e334c9499815c1712290014
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: a8dfc1fe31f24089a838d29dba7f9771
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 4ae8d216f1e74c93a38e514ba92d97bf
- **4.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:84; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 19 times through 7.8s; refs: 7a0b96c5dca14f1a9c7cf268462a2cdf, a57b1093550b4d419dffcdf208da3bd5, 418ebe64557146fe823684926b16e047, +16 trace refs
- **4.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:84; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 6.6s; refs: a6c893697fa347808ad6ca86850bbd55, 82c196dd78cd4de0921ac066f1e2e4ac, 0a07d61b0e5c4038ac864bb2a35b91ff, +4 trace refs
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: a734461da0194d078a6377577436ff3d
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 192ade545cda4194bcf0ccc209177700
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 225ace9319e2445c96694eed10220c26
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 95949d243f8d4dab866fb8b99a129f4a
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 8ca4194c0f5e4efc8b7c4f1aa96e4a25
- **4.60s | G3** Tactical recommendation changed the selected behaviour; obs=gga-1:blarglike:76; changed_cpu_decision=true; visual=unclear; refs: d2fb813ae29d4c18bd86503d3f38f77f
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: a4cddbd01b2a4c43b67f29103edb3e8c
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 2961a72513b94483833c9ecbbff04863
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: baebb0811bc2466cb35b785b61bd2a26
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 1524e29e64424eafb8731532713f5836
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: bb70d80263bb4c19aed167ff34b94d72
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 781fe17b32d04673b67d94a80f0537cd
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 22d90cc87c9d4b748bdd93de014dfb52
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.55, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.55; entities=[]; refs: 7c8be0ed9ab54bb5973980e837c96144
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 47e2e907a1e84d7cb28b9aa9574cc3aa
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 75b4431bb8294b5cbec42bd3d66b0b19
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 83ad62898c194c5fa1718045b6a30597
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: cbbf458dc8e4453eae2ff900bc7b0a1b
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 470f2d0e1cfa408ab2511ea9679347df
- **6.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9d11ace2cac41dfb9613c0638f03128
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: a87ae4bf780c451c835dd69ec95e3b1e
- **6.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ca1030b8f7840f3aea221dfd7160dd8
- **6.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:136; expected_effect="produce the documented effect of ArrowDown"; refs: da3df9bef2104755bdead65e995dc153
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 592066155ff843c5af070e8fe100640f
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: edea08a382294171bff43d0be9fb7d64
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 9423bb25f2d0467ebaf58d33bfd87751
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 00c1f8b00f624cacbe7c83bad7654b1b
- **7.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:144; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 7.6s; refs: f1b9be6ed4cd42d4b1f2e5fa7d6e3a88, 18e08d592fa741dfb084cffd25993f2e
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 15ca3af74da74146ba364f24b3c38c42
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7cec4835c49b4b2cbb72a18f5afabffa
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 25241634c9284ad687f499cec8da73a1
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f8cc91925bc24b0e8d77ec204ef4ba88
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 38568a56d61441e181c0dbd34c40a81d
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: fd4cc0fe08b34bce8de55edea5e57e0d, 027dc364a20643099b60f7b0fd5222dd
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 3ac047c2dc4c4b66afacba2aa04b3fef
- **8.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=inappropriate; repeated 27 times through 13.2s; refs: a223e590d17745d9aecbc032e4e03bb5, d46e0c0e82654c3ba26bab11642a7fd4, 5037611077db4219bd5ffd93048ea81a, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowDown"; refs: c1af473044a74bd38ee3472ab8d948dc
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; repeated 27 times through 13.2s; refs: 6d8e659c4f4e4e9d9538033ec8841ed7, cfcb36185cf441548947084af3739f5c, 4e2ac96285274b0eb3df3a6272b2f8e5, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 7233b6141c8546e9856e0ea389cb2d31
- **8.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5d38f5d8fb0641f884d2c76f26356107
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 37edb324e03a4b86adfbc80d000db2a3
- **8.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 13.2s; refs: a004c0dae6234680bc1225c5cce48eac, fa7241c650464dc6befd7c2feb0fe1a7, 19c1287069434e4aab326bb8d9c5f39d, +10 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 1f6f53be8e3c40b0858ee745bcf90b2c
- **8.59s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and descend the stairs before the battery runs out; score is floor number multi; obs=gga-1:blarglike:8; reason="The screenshot shows the title screen rather than active gameplay, so the immediate objective is to begin; the document; refs: cb979afb6c7d4f2db1e598bb753d1e2f
- **8.59s | G1** Objective validated: Traverse the turn-based dungeon, collect nutrients from flowers and batteries, and descend the stairs before the battery runs out; score is floor number multiplied by nutrients gat; obs=gga-1:blarglike:8; refs: c4686d662f314cfe94074c55b23df25e
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: c9140d612a404521ba2f2d6eadf33e91
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4d8e47ec41ca4b25ab565b2d8dc733d1
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 5664e0c4803a4047b2a8585e62726278
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 34116dae8e4543afa04bf89521fc56ba
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: dfb86dbe3dd049beac508e692c40da09
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 8c208ceb9d2a4a0d8242793dc4a93cdf
- **9.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f85f5887a73246e4aaa217d251ad03fd
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 5eef1f3ea5dc42d8939983d06783bc80
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: ccedaa74b8da471aa92a8476fa483a56
- **9.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e761bfb8281c4df09446ade294c16b0d
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 04eb14127358473eb6734a85dc13f85e
- **10.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44a13f1039bb47109e015a930d2957d1
- **10.19s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 259 times through 79.96751330897678s; refs: 144e6d8de35749f78fb4f3f8ce208b9f, ec98b05312494bc78e90a9c7ab5b3845, d37f2053fe654a4d8504114f25e52d3f, +256 trace refs
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 5b131e4046604fd89218b20508586965
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 92b6c533b039419bade1e8f6350311ec
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 9dff54a7ff6c470ebb71d0c366a8ace3
- **10.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 73d4e25e9bdf41db96f548ba13d33966
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: f3740f868c8744fb996335477262a807
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b437d60fd5d0413097dbaaf8fab0b9f8
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: c96f1beffe74427281cea3f369fd5c19
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 7a6668768f1545b1bcb1b2052b9e464e
- **11.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:228; repeated 2 times through 46.0s; refs: 67c922eff52f4f1aa16ff7b2a20582ba, 466dfa6220c942408de322f1f9751b8f
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 76416fa3c8c74be383944ec2c11eab28
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 4412cfa92cbf4d84b08262ab632b25dc
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b7b2808fc7e4b9484dabf0bdb5b416d
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 725050a6bd2246d7b3b84ec9c97069ea
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1025f0d339e84ab197d0f70dc19cf18f
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: ce8f3985602544efb09670a00e51af83
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 824676987cfa4cb9b0a46a10a823aa9e
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: f2256748f1cc475b8e4b8099482ac3d1
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 73df70dcaef94920a5ec5d3aaf8a6395
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff4943894033460f846dc32fdc5b33fc
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 1d42736421c841c19e290f1dd9798e0b
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5e548bb049714fc8b699eee67381cef1
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: e6f3d558cd3744e7a6ef1dbb29e469c1
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: bba99f83270842959a97b9c85ba161f0
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 0e13ebbcd7ee4db88c062f95b4f938ba
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: a3f458974d8f4529a62744ec339a4b67
- **13.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 6 times through 14.4s; refs: 793a77e806f94cf9b284b14376cda1ce, ac8dc01818a04b3db072733de93bc19f, e09912cbba4e43648d5cb987ab7e90d6, +3 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowUp"; refs: b22fec02bed7456ea4d5d559fbdc5c3e
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 7f35d22811a84fa78e54df50dee95225
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: dee661ca8bc64906b87db32f488fcd3f
- **13.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 383ab0a9f72840f2883388ab26e4a739
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: f8953255281e43c08decf2add178c16b
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 99123911c5f44ef6890accf9a7ef5dae
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: ebc473c10d084fa9acf00e2f842b4f22
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6200cebfad2649d4b70425abe72eb1b6
- **13.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:276; expected_effect="produce the documented effect of ArrowRight"; refs: a712cbf5e06e4ff3bd86909d6b78bafe
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: cf830166fe71400a88797b7d1b7cae19
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: 1cf5f1d8848548709ec0b49691e884e9, 14a9e5148b13470bbead18e82a7e4d02, 87f56511fcc7463fb98cd1685be7a051, +2 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 81106367bc354299a51ab3d919b6807b
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 0db05b0ded894aa58d49ea7448a34f8a
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: d5796a56f36a4984904edebf986851fd
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: bda13d3119504b109f9ccd81c1ebdbf3
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 0a347449aa3b46568546a5557e70d106
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 6c58fb3349014819a36048abab8e8946
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: a83e989e863b485abe84659f0fd9db1b
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5fe02eeb9638418db62d0140989e0292
- **14.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:292; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 26 times through 19.6s; refs: f5c52dfbb7fd433abf11484db1d23770, 6e0a7cea95164d50bbc65784ebf388a7, c605e1052954416b822c6b6a782a07f8, +23 trace refs
- **14.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowRight"; refs: 47eab84071674deba02e56d1dafc4824
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 4c972c9dd947433283c35db7a3ae854e
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: c5f82f78213e4fce88a5a50a3126c11a
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e45c0d4171394f228d48e111ebeee213
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 3a008092c8094bf49d932f2fa397bd22
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 19.6s; refs: b4d9ddc8ff4645afb73e22b3c6678a09, 3e0c357029574bc98bd1ef311ee859ad, 52a592d4f2bd4d728e6e582ee1d7d8ec, +22 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: cab6bf3985c74e6285142686dd4784c9
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e687ed400400461b9626515f4ea56297
- **15.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d146582c11374c46962b3b813faebe27
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 38ef765c91e348f3b9debab2d7c5ff84
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: c4df1307534b46548bffae2448bb106a
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ad3711d4d2f049fdb4d925510dc650fe
- **15.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 19.6s; refs: e31df2254d4a403a94f0b7437ed47c97, 910d38b2821a41dabcab812ca14cd247, 33f4154f4df5440ab59e773fc2085099, +9 trace refs
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 9fb242db195d438ab5721f7fe7759d81
- **15.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:304; refs: 99b06fa0baf24602806d2be54d416efd
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 887f2c05f5604776b45d2a2ced65423a
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 96198e373d11449d9f6fd9b627efd186
- **15.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:308; refs: b138b32366cf4d28b90c4aa59475b429
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: d298d72b96294403adb76eded95528dd
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 2e0318cb4b0940e58db3e9032df705ca
- **15.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:312; refs: 92194ddf8b4d46248b5c361d5824b2a7
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 1c93059ad2da42a88328670896a01e8b
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; repeated 19 times through 19.4s; refs: a9cc2ab762db432c90b65e9c654cd9ef, 21e02b00a45d4e85a3e469fe069ed7bc, 8f3e1e4023744d05859cb95f8104a0ac, +16 trace refs
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 012d56e76d5f47aeb8a3876da8f60fce
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72132b9c61084befbe4cc8235a8ae261
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: 62ba7b1d89a840e7a38d8a2c595c4efe
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4aef990224054765b281398755a46d41
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 2e1564f3e2de4e59b5d625a271dde627
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d586eda05266495b8faf7a42cbd91465
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 99f101c7e3354d2dbf6bb8a62548fa1e
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cd29646535984df7b4bd73dd4566f06e
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 6a0fc8c7562a4c85815781f33ae34589
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4826f466ef3847edaef1d9f96d0c9136
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: afd560e23931491d94811e7e1970c7b7
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 87f411510ad545539999dea69129974e
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9272ad071254534947f5582f7d096ee
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 3cf25453360643a4bd2e90b82370f850
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6e2bd9bf757f402282a62374fa1a36b9
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: d4859e5defa9429db0d7951826faeaab
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3dd5ba50a9c4bdebd0428a1aa2476cf
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 9307675d315c4be79c7d46e2480f9286
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 858b9b5f12174473a0edfe37d765c036
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: a2af7897be244e9997a7a536da865263
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3433d00283744e1c8c4af43e61c447be
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: f8451f1d7cd54ff592cf120537154101
- **18.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4f132ce1b3246e5bf3c10bd8de5248a
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 3c87e7ce39c8477b8bbf9dd30b352f87
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: a43762124fe04d779b59b4b72dc04bf3
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b8fa53f68b024cc88704e43f337b9c84
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: ff5d0e10326f483ba786f5d573edeb39
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: e698a32034c942a5a9f524c3c44dd599
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dfb66969abab4df19cb531e026675882
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: a06cbae87dec4953a59c81ed61d584ce
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 12fda8610e35486cbd91b9f99d26cb95
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: a1f0e1a7b23c45c4947e9457b39fd333
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 820b110a44324890ac3b410e1f53694c
- **19.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:392; state="active"; refs: ba7ef6891a2346e3b90684a77c70b4d1
- **19.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:392; repeated 2 times through 21.4s; refs: ce0f83593ce146b4b6869ca699e7f879, c20ac3b29a524487a5e8fb5dfae4546f
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: a69d766517934315a6aa57818fad4319
- **19.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:396; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; repeated 19 times through 23.4s; refs: 5ab38296b6224a56bf2beba07234f03b, 3cf55c0d2ff942e8a4d5a42c8ddd3bf8, 464c50fd630a48c2abc3e2668c4ebd17, +16 trace refs
- **19.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:396; expected_effect="produce the documented effect of ArrowLeft"; refs: 7f7d5c752b9e4dfe857927563b05cea5
- **19.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:396; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; repeated 36 times through 26.8s; refs: 7fbbf75268d74201b57b56b99cb535f9, fa6b0db8cac74995b6980b8772274325, 086f938a6de2469ab8485260116544d6, +33 trace refs
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 6973b3bd7e99474aa4b24225d6a0dd5a
- **20.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4286f2738cc9446e8cdc1195244d3123
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: abba35cc474946ac9cbc704b9bc4170b
- **20.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:404; expected_effect="produce the documented effect of ArrowRight"; repeated 8 times through 23.0s; refs: 7c2e43ce96354898815926134d1ef027, f5b482f555ec4356aedb39cd97f1db9a, 0a25acc0cdd84ec0b116f44ba95d86e5, +5 trace refs
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: cc5a2d366ce749cabb1f26bc359787b0
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: e26229502280488cb0775945ee8135a3
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 82b1385f32ee42a5b71373049299ea92
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: f1630f001b19438082d34711a1fabfaf
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4e71b51a78046388a2c5aca10f99701
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 0484fc9c8ba946e2aa7a213e8833c7f9
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 313d22d59ddf4b25a041bbae249acd99
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: bb486516b557426a97863be5437c6034
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 54b0a75f3a994d269196647a59c7fc07
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 1277e7bb787c4a5bb69880f94c3c584c
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 3d8996f5398d403e88e4b66d5427e75e
- **22.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:440; refs: e0aaee34fe434fb6a9954867e95e7a58
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6d31c8f67cc74107b8d3e3f6085ed956
- **22.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:444; refs: 347792a7a51e4eeb9c0046322658e5aa
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: b388a5ffdf7448bd901b8b02fb5dd396
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a3cd0154acc14c96a6da09a4fc5b1326
- **22.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:452; refs: 8b6912a2172a41b89534fb3e96fa9207
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bc9fee2644ef43f6adcba393717fafd5
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 3fb9c215f7bb471dbbcdad0e4842376c
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 84a49ddf1ed3463eb681c8053e7ea076
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 36023f19866d40578259a4348b323a9a
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e2cf8069a39b44cfa6e00eb96660c480
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: cb99da0c5b5c45998574a4fc94a9f46e
- **23.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:464; refs: 12df4498ae504904a851876b5aef5988
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3f47df3476814e94b713b5abeabf09e4
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: c5336cb5133d4b4fa1519d3b8c061155
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9605fc6666164a3ab82206e40c953e90
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.8s; refs: a35444a786a5468c9dd10f1b8441e6e6, 641eef09c670483d9b193ec447539be2
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 24.8s; refs: 943bde08ef364795ba1053e608b27fb8, deb65e01543943bfb307e65762c559d9, 12542499503e49e6af7c5bd2b05b8c2a, +1 trace refs
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: e2962751b1e343dd9533148fa1dfb22b
- **23.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:476; refs: a05ee45bb77e4fada9eb252a418ce7f1
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ebd8dd9b4adc4b3fa54a293d16dbc185
- **24.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:480; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 24.2s; refs: 11fd1289a10a43c9aab62c6b39ef4e84, caecdafb21504acfb1e4ec0779363957
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: d04a7add8e2745f386efea80224c22f2
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 973deba350754b338e708d44fb6bdf63
- **24.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:484; refs: 8d5e80203e124c9696d12b2699fc5df6
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4cd652392c7442319d1122c7b66cdc18
- **24.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:488; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 24.6s; refs: 2a6c50d1ed3b4c54bcb476cf4bf5e4a8, 818935d667e24ad4b3b017d053045b96
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: 81450b39e8354380824ef4a759eb1ea1
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98b984a8a57048e9999effa2cbd8bdce
- **24.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:492; refs: be6e342d1e1449e3a2509514379b67d3
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d003cb87c51044c383ca941131b78564
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 25.2s; refs: 8b839f558fd54a229cba4ca819b82286, 1a98c21eb5964729ae0793ad89d30a0c, a39bea1e9868432eb4621a3104796b8f
- **24.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:496; refs: 3fa78e064551498495705cb45044dd7f
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d4077c2af6ba40a9a8daf90463c685bf
- **25.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:500; repeated 2 times through 26.8s; refs: 7fe8a039b441477ca7059a6ba40d1dd3, e4e3b27c096f4afbae6d3e2469f46de4
- **25.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:500; refs: 1effc9d9e34749d4a35564965f02e55b
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2dc66b6afa1d4c5ba75c7cd2041546cb
- **25.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:504; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 27.0s; refs: d873d8c82faa4a70befcda0fe2fd74a6, 1eeb3fe233cd4263b554c0291e4e2e22, 5715fa2008894a82acdd082875b7a0f4, +7 trace refs
- **25.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:504; refs: ff59fafea3104212837fccf3592bcdef
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 062a3bba9545491eb608da6417188473
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: b669dc2df4ce4f2baf10f42d9833ae6c
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: b444a44ea860459eb3788d3039a08d57
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b0bcb0d143ac400da8cca23b3f4ca464
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 80f844444e7a41e396189e0372094e94
- **25.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:512; refs: 6c012cffe26c421b98bd97f97ef8f10d
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: fdc8bbf9b44e48e2b2bf2ca3c5217d8c
- **25.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:516; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 26.0s; refs: f76c7d31fd864a0a8e02009e77b34474, 0553931acbc645ff83de80ef7135f4e4
- **25.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:516; refs: 47cae1ca937949979f3b8851e2a3e34a
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e3d6c84329414777a6e4cf3a54996723
- **26.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:520; refs: 71b278c3d3a74c54aab46995cc00bcb7
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bc64fe000754499cabf7b35ef37758c8
- **26.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: a66b04dbbb644398b787101cbf46f8de
- **26.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:524; refs: fe318c92ff9f4ee49f30cfd0caee0a17
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c044b4d65d3c41b3b0d2580428209a32
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 26.8s; refs: f93642a2647743b58c38e2a10e7ae386, 1da9c07d254f4db79eec4c0edbf1abe5, 5e18127354f145fba93a881e62ccabc3
- **26.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:528; refs: 6c62ea78bf8e46d280179bc14ac9feb3
- **26.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:532; refs: 90b03927075b4e19b44056b9fec15cc4
- **26.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:536; refs: 5f4dadc474854004a18596ae2fb36a97
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 91288ff8df23436880c0b1b902797a70
- **27.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:540; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ae357001e439451283c4696453d016c0
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 86274c9e7e7245df86fa0ca7b5d40cc5
- **27.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:540; refs: 8fa657fcc3d04f43b7113205b61780b0
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e6824e897f9a428c9bf0508834668bb4
- **27.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: b4bb4adbe334460b995e633fe34d23b6
- **27.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:544; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: b66202ab3cbe4c84a8a3cdb845b84624
- **27.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:544; expected_effect="produce the documented effect of ArrowUp"; repeated 27 times through 32.4s; refs: 38299dcdb73948c5b2dd9524bd15ea2f, 4f581147edf24ae7addbd794d3654873, 561a2dc1ca2140308dd79f5687d44b6e, +24 trace refs
- **27.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:544; state="success"; refs: 0049a56abbbc4461b1a61ad2136c30db
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3d865f2232c34ce98a382f8c607fc7f3
- **27.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:544; refs: d5991d84056f4d368bb46a931ffd2d7a
- **27.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 13aabed61d964e388c7caea81bfa1ef7
- **27.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 2f9dada28c40481dae55cd9460019ae5
- **27.40s | G2** Lifecycle success; obs=gga-1:blarglike:548; state="success"; refs: cc1052c19f57492aaacdfbae3e8d69e1
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 28.2s; refs: 0e13ecbf66f3404c8882fd28675b6cb6, 8c1a93def4c04b1899717682e93dfe10, e130824697814e7380f7220a9b0d1faa, +2 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 18d6f1e76fc843bb88a835edaa1ff3ea
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c417fc5f5e7647c9889fa9fe152fe95b
- **27.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:552; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 28.0s; refs: 990b4221bfe84a42a054e20f204ae264, 41a5b16a51e6426986e0352231556444, c6eb0379baba40f7a35cc58c5d54baa5
- **27.60s | G2** Lifecycle success; obs=gga-1:blarglike:552; state="success"; refs: 5d95b8cc761e4858954b235814f3ce2c
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: 715e93ddee3f42c7a20532e28f80d0e4
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58f029e5350f49ed83e0510109f7d3ee
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: 974f8498141942f3a9fb338a74bcce52
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: a30695d81de94c59bc68c63ebfff40f9
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 057447d0949f4f6b9c71e28de219f461
- **28.00s | G2** Lifecycle success; obs=gga-1:blarglike:560; state="success"; repeated 2 times through 28.2s; refs: 28c70763e4df4378913f60faf8b8c1f4, c04828c0839743c29b246c748670d385
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 434fc19cee7e4855b0ba6845d43a6ec1
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c407faee82f44a73b5f510836830c51f
- **28.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:564; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: a0e302d6451647f48460d166fd165fa9
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: f97443feaf3c4d44b4f47f97e38ac289
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7150322e4cf54df9a30a250ab5d6059a
- **28.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 20 times through 32.2s; refs: ff7ed55e6b30456298b507a86f724d11, 33153ebea7fd45eeab41569c7c948139, 056174f0008f45edafe33f586b07bbf5, +17 trace refs
- **28.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: c776235d151e4ba88462a664c6a6a322
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 32.2s; refs: bca03c8176dd471685d1741f7a1c1bff, e18c1c4c8862415782b758cf401b67cb, 902af9075c394dcca784c2014890d56d, +17 trace refs
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 5851978c4b614fd8a62bda0e8cf6f16e
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d4d779cab04a4283b57083aeb2befcdd
- **28.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: f27eb6e3ec434b3b9bff3640b1e499df
- **28.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: c900b7e5acc44878add350effbfbde77
- **28.50s | G2** Entity state changed: resource appeared; state="appeared"; refs: 27a082c7333444229762f0e1cfc2e758
- **28.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4851490aad0e47b0b68da1224e5b9611
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: 40d24a62445a40efa9a351b72a914b7d
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 4dfea3d11ef543ae9128e4c8372e7350
- **28.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b460ce8baa3e452897ee590e02c109fa
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: 1dc64fee74c24685b86e7bf6a567c546
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: ab7ae0fcad0e49e5af50f1478609e6fb
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe8d59336f064171904b6974ea6261da
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: c79e742d98264251b558c885cc3f11eb
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: d812bfcdf75a4bb8bf0dcee54a818f2e
- **29.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:580; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: f572f887ee344121b2a48c624023efec
- **29.05s | G2** Entity state changed: objective appeared; state="appeared"; refs: b407f3f2b9f345ebb860becc96efaa0d
- **29.05s | G2** Entity state changed: objective appeared; state="appeared"; refs: bbe4d610cbd14b5b88f66277908a0cb5
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 99bcaa93e8084955bd5e67c92915535a
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: 7cbbe54913964b7a84f2d521391bb5b4
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 11a3cdf554b2422b91d5b9d102cf8ac0
- **29.33s | G2** Entity state changed: resource moved; state="moved"; refs: d7971d5b8e3f45279140c05135433494
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; refs: 7aaa7237be5e426b901423c41969aeed
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 9b2a58cc7c734a8f81b9f1cd5caaf047
- **29.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9449a1c1401141029f69925a3164f931
- **29.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:592; state="uncertain"; repeated 10 times through 31.4s; refs: 13dd3f44d5a144e9885b24fac86144ff, 4cd52ce4fd414caea68e8772cda7f8e1, a725bba59adb4a059cee6861ca9eec26, +7 trace refs
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: 7a0d1160ee584299a9bcfca5194b0615
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: d5d88c9221f14b679c2cf6f420323779
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: c830b393cc424487bee193d71bbf8416
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 06eae855ae854a8198b9165983f94e93
- **29.86s | G2** Entity state changed: objective moved; state="moved"; refs: 8ca0ae704a6f4e15bcc9b84e9eff723f
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: bef5e019263f46a0b056741ff89415bf
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: e3136df4fbdd4302adcc38590023d778
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: 6ce73f87fcf444eda67495665553266b
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: e60701798f20461b8b6f196f0b94bc8d
- **30.13s | G2** Entity state changed: resource moved; state="moved"; refs: 06d0aa04506a448192250e1c7d0fc64a
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: e258a16e1a604b278721b9d708ae144b
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 81d48f5d654f4c80a2c5a2bb768530de
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 710b1d9b30bb44ed9af248adca37bda5
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 907757845488400a9a7b9b25f2d895ab
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: e14bedc859994b56a2e92274c6b5a7af
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 59b9940e65594769af8ec46d3aca5003
- **30.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:616; refs: a35d222e31e24f22b07bb5adcf8d54b8
- **30.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: e29a3cd65bd541388fb541d37813fce4
- **30.93s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:472; repeated 17 times through 76.83624322898686s; refs: 5004e2f376bb49a88f2da629473e388d, 857db17092d24ec38ab87430dc7602c5, 641e6d00da3d4641a83fe97d5608bb5f, +14 trace refs
- **30.93s | G2** Entity state changed: resource moved; state="moved"; refs: a31defcf729f473398e96f2cbc295422
- **30.93s | G2** Entity state changed: resource moved; state="moved"; refs: 869e9a95314c4a689e073900ed7c655c
- **30.93s | G2** Entity state changed: resource moved; state="moved"; refs: 622dc9b7f7f0416bb149b1109ecf767c
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: c0ca895e8bc045809b24d2d165445ca0
- **31.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: a7b5ce4f822848c9b1a9ac155715e7ad
- **31.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:624; refs: 8acddeb7ac6d4c4eaa42d2f852425f1d
- **31.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 5c1def6314aa477e9d42882c27011305
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: d01c9829bd284743a6ee4e8ad88c64c2
- **31.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 1dc1163fa3174903846941561d55d0ee
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: 59a89954939c4053af8fbf5b982457be
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: 0b5bd03bc98c43119e20c79c94a628c8
- **31.50s | G2** Entity state changed: resource moved; state="moved"; refs: fd02d1b336a54319ba972198d625fd21
- **31.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:632; state="active"; refs: 2c282215e1f4415db54627ab905c23b8
- **31.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:632; refs: a274179b84a74d55b5f355026a62089c
- **31.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:636; refs: 6f5e454d65ba4c0cab5cac5d2d4642ef
- **31.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8197, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="cpu-provisional:gga-1:blarglike:8197"; player_identity_confidence=0.53; entities=[]; refs: 0f3b56a1b4a34382a738a811d6d25e32
- **32.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:640; refs: c48d57665ee846a2a9b0189b41d78835
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2edf04bb60e34a2293073af61c4d9663
- **32.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:644; refs: 0a2f7f6161f2471cab7c88c8d0201ef0
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: aa3203e7980a483bb2f208f2011f0d07
- **32.32s | G2** Entity state changed: resource moved; state="moved"; refs: 4ec793fc07b34213a98bb4f2c45666ba
- **32.32s | G2** Entity state changed: resource moved; state="moved"; refs: 749455cefc954368af13ec2f120c691a
- **32.32s | G2** Entity state changed: resource moved; state="moved"; refs: 1f9446912e33474ead8d5f8f879cfd5a
- **32.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 58 times through 43.8s; refs: 897e7fcc1ab8424ea2c35d71f6822fb3, db9457a7a0174ff49f879a4c274e93c9, 64349bb8ab2042bc9ddba2ef4d74a07a, +55 trace refs
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 35 times through 39.2s; refs: 4622e13e96854dc4b415c89872cd077f, a7834ff581e243dd96c53a255663db35, 257b0d38800d4f58b6728414cebfb52d, +32 trace refs
- **32.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:648; refs: 133fe0b29656491f88baab8cb763a97e
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c62e0bd8d37d42c6b88824269b15cb94
- **32.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 58c12d347707477596b697d34ee3b7d0
- **32.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:652; refs: 6f4f1de5ffd14c44ac491331af5c7e55
- **32.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="produce the documented effect of ArrowDown"; repeated 16 times through 38.8s; refs: ee877c7194e146ceb38ace9930e9f016, 7196941bf45949419aaced3845042d24, 1bf00455d6ca4e3d9838d06ecee60722, +13 trace refs
- **32.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:656; refs: 7a13f3d7bea446fa835da9959a6afe62
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bc79ca43b4404aa5866047895cdfcd75
- **33.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:660; refs: 18a098d79bb747cfb17216cfc46eb500
- **33.13s | G2** Entity state changed: resource moved; state="moved"; refs: 338bd243b2714dc68fe7cb35e0226163
- **33.13s | G2** Entity state changed: resource moved; state="moved"; refs: 2695f44f50174d15a58f5e11e3bbfd89
- **33.13s | G2** Entity state changed: resource moved; state="moved"; refs: adb1cee5563f42328913665b53ab3e40
- **33.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:664; refs: 44349c78ef5b4263b3a237902c10f67b
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e4d9d5d6d8ab4b5fb0e89b26e2b098ee
- **33.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:668; refs: 60ad97fe7c9b4ae8af66f8049d48ae5b
- **33.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:668; refs: bf6ae5f82cd344c5b6412d54bfec63c0
- **33.41s | G2** Entity state changed: resource moved; state="moved"; refs: 3344ee47cc144d8194b4df3260ec9c03
- **33.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:672; refs: ea270290de434d88ab47e9466471f1b8
- **33.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:676; refs: b187514a6fe64e9c910888d9ff87f3b1
- **34.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: 48932c388668488aa0989ba303986e84
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 13f895b74db24397ba73eebc6bc42f77
- **34.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:684; refs: a889a4b1f75548b2a874efbb926b0224
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b7fc92445d7c40a5abfcacfcbc6f4014
- **34.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:688; refs: 0c52ee84e91e443aab026cb7b3852c34
- **34.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:692; refs: e1b761ea0c174266936db6761a4b584f
- **34.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:696; refs: c85253ec2cba43928b2f9afb8447b3ef
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 083be820f2174345a3a80a8171477c90
- **35.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:700; refs: d3ded2723d50420b9fc008e8bb3ab966
- **35.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:704; refs: 3d0719f03df649b09d9f6722ca88be80
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ce03c727cce4f30aa03ebe07e85514f
- **35.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:708; refs: c19d3d4bd2f84555ba29a565e051d917
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 98169fa07c33425ca8e57d7bf0bd4ca1
- **35.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:712; refs: 7227edc7da6b48b6a013777a0fe3002c
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 12b56b071cdf427497a75e8fa2a997b1
- **35.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:716; refs: 841c0e72bdde4a109b15f916911d6c29
- **36.00s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:720; refs: cd2850aad08e4a94916995dc410e2d6d
- **36.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:724; refs: e444324652f9406bb1486dab3ab15b32
- **36.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:728; refs: 0ee9481045ed445ebe9356ba0288e441
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d179f768b9342baae02ded2cd8a4af4
- **36.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:732; refs: 1692de1070eb4d85b7d78620e8a5e7c1
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 545f35c8deba477b9d91c4f300da2edd
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: e747793fecd7438c96301eaa1d9162a6
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: f3f61db803ab405abc690f07a19f5adb
- **37.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:740; refs: fa1ac56aaa0a4e0f8cb8c0bac35c91b4
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4ecf61200d85442abfbd7d34742c9aa5
- **37.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:744; refs: 93430223b1484830aa4ed10605a71f9c
- **37.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:748; refs: b47873e7cda44bbfbc47f923a47d2dfa
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 0721d649c6684e6986cd7a4759a1da8c
- **37.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:752; refs: 0dfb837092d94dcda1530b23d3491ece
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f2da7670b78d472ea2aedc867299e9da
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: 2a889fd6ecbc404483068239e959b82a
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c19a6dd1ea0498aadd95dcd61645bf7
- **38.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:760; refs: f0cc854959664250ae62e496f3603353
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3a48c1918ef742cc89f442f68f63b79c
- **38.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:764; refs: 7c6c28ebd76448a38fa4be33793a0cf4
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cbe23a73ab2447dc8be16ed74f1f464d
- **38.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:768; refs: 09658f426aac428b94abae31aa2fbf30
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: aedffd80793440abbd20a460b4326f37
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: 67681f26bdb24cc7b784808a63364aa8
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: e6ad99d3184e4f87951375b8dee0d705
- **38.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:776; refs: 433830e919164c5dac51db916cc14683
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3eb4e23bbec64fa6a715a804a503d6be
- **39.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:780; repeated 2 times through 44.2s; refs: 0eb2c26df25144d988b494f3691a9ca7, 38daf40750e94fabb7f08b8cdaa16183
- **39.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:780; refs: 9981fafd99ba4176b9ae5bd10923c849
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d746d1b95c82417b89071cca99a0e133
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowDown"; repeated 25 times through 44.0s; refs: f19884d6f2d04d07962e1bb12e8986e1, 1cc65783d7a04f54bf0eb759eed4be1f, b283eda5f0054bd29f12be004808b266, +22 trace refs
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 171baa13ed4d4feb95a43cbccf323041
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 02db2783a9d94e7fa35d73ec4ce8ce50
- **39.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:788; state="success"; refs: e7c9069c1a4a4812886d1a099fd61729
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b67bbf75885c4df2868118454e2fd676
- **39.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:788; refs: bab84cb412414e2ba2a4c1c6e3d4885b
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 03d05d269a53483b8a6cbd2787bdaa14
- **39.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 77290d1a578d4c3cbae95a7b70a113aa
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: 833a06fa7e61473fa0cfbc4d4e0c23d4
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 40.4s; refs: 9999562e20dd4cb388413408eb5b72f4, bad997e2c8c24dd69c1f8d45e0aacc65, 30ed36ecb5b540b6b32a99424528a549, +2 trace refs
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 5e439d074b834b3cbc5b5718af33ed69
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ac0e6287b018427aa5bb54781f46afba
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: efcd22f24e394412abe13c9f7c355f08
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 34ff1498995045a486859566db660776
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c7b6d5b49d154040aa7349d8b4365d4a
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 9bbf30bbd30447fe8d89770c74297ab7
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: e217085e734a41c9bfdbfaec4e6712cd
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 170adea00e694dc9baaf4b3fb0aeb57b
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; repeated 2 times through 40.4s; refs: 82d3e88b6c0a40ce9294ae0c2daddb34, a9b798ca13b44621bec3c45b26239145
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: cab413a68eb54460a2edd52cdba9aca2
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 20b65abd3c86437e8261fa0b5b7d5293
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 364c2ca2b7f046e9836b92522b3516f3
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea346ba0bc2c4779b580fe2691f6e44b
- **40.42s | G6** Learning update: action_sequence; obs=gga-1:blarglike:616; outcome="repeated_stagnation"; repeated 3 times through 60.847085329005495s; refs: ce2dc8ad16f549afba065fa71433a2a8, be34fc65859c4709ac4344d399cff1dd, 1910ab1af529435183a93d6ea846d48c
- **40.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:812; state="uncertain"; refs: 5ca9f3800e334f92ab8f26a2a8538977
- **40.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:812; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 43.8s; refs: bc065b1081a548c99d48d863e10286f0, 96311138e79149b695c2e03df404c8cd, 1068cdb8a9ef44699a58920b67fe9d2a, +14 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 736f01696ee44424852df7621282319f
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f52d76f2ba76451693150d25a75beb7e
- **40.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 46df7b025ea54a55b2746ff5ae8ad2c6
- **40.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:816; state="uncertain"; refs: e02cb4431c464c56828796512aa71c0a
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 02cd2025070f49cb9357a5ba9ad5eb44
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5879f6b4aaa142438bd51001c2e348fa
- **41.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:820; state="uncertain"; refs: f6b4a8977d9c4d3f89f74046a973f188
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 14ea3aea8dce4a29a6f2f1075cb1391b
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a032d35c73814c7c84de708fb2def2f7
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; refs: 3554a039d0ce4054baef8d5133cf9a03
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 8df3b00afaef4892a25ec439067e104f
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 2bd2114d98d64b758c08e6e89a769074
- **41.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 87460af87ca94b5fa60618902265d09f
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 8756141249c94458909da34c1914fb88
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 4a9a83ddcd824a7ab573277b8013a71c
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: bee45d3cc2a94a12b513e6577ca4bb17
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: af5761232a6b450991d0d1a2b96dc04c
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 84d225fc89a341b8bfb0fdaeaf2c17dd
- **41.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 446494bb1f944f5ea7e3e437dade0f39
- **41.76s | G2** Entity state changed: resource moved; state="moved"; refs: f9e624c55f2f4351b0563ff796337b4b
- **41.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0f6ca1b1e3834407b8399d24fa37bbf8
- **41.76s | G2** Entity state changed: resource missing; state="missing"; refs: e08e7c6c5bd14215bc77b1707c512f30
- **41.76s | G2** Entity state changed: resource missing; state="missing"; refs: 57485a72fa18447795be9b57437d4430
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 376c09d9e3924e1384a63c5e3fd6ca58
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: f279fbcc98d84209a46fca6182220fc1
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11695, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:11695"; player_identity_confidence=0.53; entities=[]; refs: 44ca0ba92c574bfeb0fd0f51a4289b95
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; repeated 11 times through 44.0s; refs: 767e2b09f26947ff9bcbe767a223d0cb, ae946d42a6724fcd9bd7494c280a4e7f, 4f95441520fe40d296a02b2e0038bd80, +8 trace refs
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: fdf29eba5297400eba6e24076d438513
- **42.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.59; entities=[]; refs: 207625045ed14eea8ea44975095c15c7
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: fb87ff728d5c4108b5db32f8bf59306f
- **42.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: ea86d510a37249a0b1eae713cf9c85bf
- **42.30s | G2** Entity state changed: objective appeared; state="appeared"; refs: 066872ca4c0a418ba94599954fbbfa0d
- **42.30s | G2** Entity state changed: objective missing; state="missing"; refs: 51c9c2f41b4b4bdba32933f46eafa618
- **42.31s | G2** Entity state changed: resource moved; state="moved"; refs: 50848caa742642e2bea050093fdd9e2f
- **42.31s | G2** Entity state changed: resource moved; state="moved"; refs: d2580128ffe24e688383ed4df455b303
- **42.31s | G2** Entity state changed: resource moved; state="moved"; refs: 6f7a325d33cd403692f0aef7e5b0f1df
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: db3be3510e9148d59a3a3e51122961f4
- **42.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: 2aaddbf5aaea49f1b7ed04efa51569f4
- **42.60s | G2** Entity state changed: resource moved; state="moved"; refs: cd502e7634694a0db39aea35bcc78164
- **42.60s | G2** Entity state changed: resource moved; state="moved"; refs: 635d3837dc614eb9a248dda578e1010c
- **42.60s | G2** Entity state changed: resource moved; state="moved"; refs: e8eb6744368b4e0389162abcda7009d1
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 86ee81ef79d840d3b6bb6dd589a9ab67
- **42.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: 95af7fd4a416444caaff0935bc1676e4
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: 44d51c5824bc4e3087e1ccfbe29b78fd
- **42.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: 8fbefe40f1e545fea6984ea91ec14a46
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: b1b14735e1dc4f95b2cfd062c337dfd6
- **43.17s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 43.43702426494565s; refs: e1158fef8aab45739e76796c39956a51, 39757bb7b74540f385e592fe33dd1a25
- **43.17s | G2** Entity state changed: resource appeared; state="appeared"; refs: b72cb385c8aa468da468f67b41f0d7d5
- **43.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b1f9907043bf4cdbbc6fbeba588c00e3
- **43.17s | G2** Entity state changed: resource missing; state="missing"; refs: 1375f7b915fe450f947a59c453f3dcff
- **43.17s | G2** Entity state changed: resource missing; state="missing"; refs: b89878c00d8e47499046e724e0faf35c
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 4644cc2473574ef0a699dda49d7ff09c
- **43.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: a95d2c64d90340539d5313e36d7c8ac2
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: 1de501adfea046209965d30a340fde4d
- **43.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: 777cbae469ca49dab34a950b841e4db6
- **43.44s | G2** Entity state changed: resource moved; state="moved"; refs: 1ce69661ad9c4dee8e4e190f730cdfe7
- **43.44s | G2** Entity state changed: resource moved; state="moved"; refs: b9019a0756474ffaaf9686b637be42aa
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: 487e202237ca49d188c6cb6e60eccc35
- **43.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: dd37e863a54e460bb08c6cafc1e238ed
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 007cdefd441e4010b360538d6f94e709
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: beaf025ce24f46e785eda37188a17712
- **43.99s | G2** Entity state changed: objective moved; state="moved"; refs: 0fc3021b4dad435da7d04ec615f019ca
- **44.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:880; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 28 times through 49.6s; refs: da213b9688544fd9b4d00b811bafec0e, 89a90103da9646c98a83f706f4096004, 89118045970143458b84d34a465d8546, +25 trace refs
- **44.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:880; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 49.6s; refs: 8d721f9aca3d404189843c102eae184c, d079c61958cb49728d9e6cc972d5a2fe, 301d7dbe343d402eb4b9eba85b66e5f5, +25 trace refs
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: cbe71314860545cca922903820da0bfe
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11736, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:11736"; player_identity_confidence=0.67; entities=[]; refs: fafa0856f7c748e1944e51cfdebb7c78
- **44.00s | G2** Entity state changed: resource moved; state="moved"; refs: f1d797cfb4744c9eb045067f83c9f512
- **44.00s | G2** Entity state changed: resource moved; state="moved"; refs: c28eafe5dab14c888e000322fd8d8a29
- **44.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0fe7432dcf7040589d8e0a08caffea62
- **44.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:884; state="active"; refs: c7185507c3fa494fb466c4094edb598c
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: 4c1eca4d5e114bda8b0c599d142debbb
- **44.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:888; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 49.4s; refs: d52e8696189541cf840e58ab91a62c32, 441044c0cf2a44468df2d1b4332d08bb, 4d0ad87e5c2d4965864ec3dcea1c6857, +10 trace refs
- **44.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:888; refs: c85029f8fb00432a933267ab40de76a6
- **44.56s | G2** Entity state changed: objective moved; state="moved"; refs: 00695446527d4081b0d044a5302828d3
- **44.57s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 46e08b700952489e8118183ab1d36e27
- **44.57s | G2** Entity state changed: resource missing; state="missing"; refs: 574e7cb2b8c243deb70d73088bac9471
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: 7d436009e0c3416694ddcb777ac46d2a
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 04b98081d9d64f4db67fbe29e7ef3a9a
- **44.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:896; refs: d15003528b784b96b778a9788b2ff210
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6ea603600a194863869a7f97ca30fe10
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: d84442b65c0640e6907bb599f50c18c5
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: 9f9defefe25d4430816c2b92a785e1af
- **44.85s | G2** Entity state changed: resource moved; state="moved"; refs: d2258f907411427baa889d77978ab641
- **45.11s | G2** Entity state changed: resource moved; state="moved"; refs: e500d02d4aaa450c8f2194c8fb4b52d0
- **45.11s | G2** Entity state changed: resource moved; state="moved"; refs: 9e4c21beff2045c0b7013bb502f00ace
- **45.11s | G2** Entity state changed: resource moved; state="moved"; refs: f3d2e414e144489395c8275b949d645c
- **45.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:896; valid=true; value=31.0; refs: 846e2cb1d75e428b8bc048e9e584530e
- **45.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: 7f315c9459de483d80b081f9ffcf1277
- **45.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: 504047cb21044092a1996a26518886b6
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: 02d9f88db7024f05a7f31b9be68a953e
- **45.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:896; reward=0.0; refs: e899a8edf2ca4423b39563bbf6440226
- **45.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:896; reward=0.0; refs: fc2c8d59b43f4bb49dc7fc0a313e8b00
- **45.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:896; reward=0.0; refs: c5938f8de1074e1fa168b2d185598425
- **45.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:904; refs: 2a9444bf90f349bc8066b85ad87cfe6a
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e756cf148e954751845e20c6f52f283a
- **45.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:904; valid=true; value=30.0; refs: b49dca622eed474caf695c92aacab13d
- **45.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: a8cb3db8c86f4263b83810ddcbbe8b37
- **45.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: a804eb93bc2b4cbdbd9be3780c99f28c
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: 04755905ec704917a3d8ec1e6bbb4656
- **45.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:904; reward=0.0; refs: 624a7388ae144aeab13dc929eaf08fbf
- **45.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:904; reward=0.0; refs: 31d28c51968a4daaa6425ff44bd586e9
- **45.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:904; reward=0.0; refs: 9985a5fcdcd24951a73e0a481c5833ba
- **45.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:904; reward=0.0; refs: 4a01dbaec37943938589857f4ef1a98d
- **45.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:908; refs: 2585480b00d9426f8afc401ce603c387
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 639ddb85cfd24c53be5bbe678aea91da
- **45.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:908; valid=true; value=29.0; refs: e738608abe3f46dca44e53231f2ba1ee
- **45.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 0de72b67b5ee493ebb285cb44493a374
- **45.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b3c8ee988f44c3a814f2c8ba4321624
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 5982991121994d739030c4c751e6a888
- **45.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:908; reward=0.0; refs: 0e9e0ac0693c4da58474d22e427db9ab
- **45.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:908; reward=0.0; refs: 5d1546bb55f240348bdb9fe95d211136
- **45.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:908; reward=0.0; refs: 4fb429ff48b448fda8aa5335388bee48
- **45.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:908; reward=0.0; refs: 70f85d689f5a49cba7b9fc8f18d885f5
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: 80817d84623a42f3b5e3c41b4653948d
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9d05606fcb3a49f5b338f6dc0f7b6bfb
- **45.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:912; valid=true; value=26.0; refs: ae04f52f54c34771b788bd6f0be4701a
- **45.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: ac3cb722d93342f18c36cb69ce2e5312
- **45.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: ffcfc2f4277c41dfacbaf6c5d50e3895
- **45.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: 96b5bfb79e644931920dcc8f21e9a024
- **45.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:912; reward=0.0; refs: 0899b5be0e5d49a19d91ce9c1ca488e2
- **45.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:912; reward=0.0; refs: 1da092713a6f414e9d48d36d71df1b5f
- **45.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:912; reward=0.0; refs: 8d1153dc5fed451b99a60bd38add072f
- **45.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:912; reward=0.0; refs: 98167409cbde472e8497bd1042b245e7
- **45.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:916; refs: 24ea6d98280145d2bdb8ff32f84042eb
- **45.93s | G2** Entity state changed: resource moved; state="moved"; refs: ea2e811df73341faa1f6d4a38e1fad01
- **45.93s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3dab3f0558294f77a47f94cbd60ae278
- **45.93s | G2** Entity state changed: resource moved; state="moved"; refs: 88d21670e5b1473391083c59a91872c2
- **45.93s | G2** Entity state changed: resource missing; state="missing"; refs: 258a935e2a404434a0d1e031a9daccf2
- **46.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:916; valid=true; value=27.0; refs: 6d4295960f6346beb3cd472226767045
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 6e235604b7354e44a7e3d12488d87e46
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 9781f9805f1c4e8099ece53844835dd7
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: dcdc4e1bd9924dca92a84878f104c7b2
- **46.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:916; reward=0.0; refs: 8d54d417a3864447b1eddd23901b4dce
- **46.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:916; reward=0.0; refs: 3adc2808bcb04789b9c0b8ae4860c8ab
- **46.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:916; reward=0.0; refs: 25ddf71c9adf4ec1a38caa88e7b9732f
- **46.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:916; reward=0.0; refs: dbb76dd5ae2c43f9a8d93027cdb2e953
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: 5d9d4410f2544b788fbbe8978dec363c
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1cab5d273dd64ecebdf94f2af36b091f
- **46.20s | G2** Entity state changed: objective moved; state="moved"; refs: f1f6f44106984a3cafebac94bdab0612
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=26.0; refs: da96028f939a44e4874ba6d126396ca6
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: f78ba849b1804098923d6bef157545f4
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 55c026cf01c541bc8d6b973ee4f9f5d1
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: f07adc910fb742bb8282d7ea0aa9f29f
- **46.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:920; reward=0.0; refs: 34e430b21aa24e5b95ee84edded2b8e1
- **46.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:920; reward=0.0; refs: cf8ed06d4c2a4ca9b6620c40995ac3a7
- **46.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:920; reward=0.0; refs: 2aaa0c11101c4d3da2a59e997c9e1c3d
- **46.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:920; reward=0.0; refs: f20a8e5747384fe1ba15dc80cbbb3dfb
- **46.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:924; refs: 70a5fb41cf6f4021a99575fe9bdb8802
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7394c701c78249a88dc6d34901cb02c6
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=25.0; refs: 3ca9b731cbd64cd595f6c44126ccd502
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: 7e97e4151bcd430184614a0fcd92cb1f
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: 16aab1a8f0284be2b1230987b4866263
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: 26fd79c230d645abb0d94d21fc542fb3
- **46.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:924; reward=0.0; refs: f59de55f920b42ebb86428c505caea52
- **46.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:924; reward=0.0; refs: a2b913c3a9414a099d7bc8c175a91906
- **46.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:924; reward=0.0; refs: 1c6e1d91eb734d71b6c956572e779d1f
- **46.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:924; reward=0.0; refs: 69798bea0fee4f32bbfc661dee1fef61
- **46.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:928; refs: 44843b4d56d2464f85d196a937d8082a
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3fce3f8529b441d58348a1858d72e6b0
- **46.46s | G2** Entity state changed: resource moved; state="moved"; refs: 66c4b9d8a083410ca7c0f3ede34e8499
- **46.46s | G2** Entity state changed: resource moved; state="moved"; refs: 1e576462fa8346d5ab89dd0c417f36ac
- **46.46s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 96b9b7f6fb254459a300cded020d21dc
- **46.46s | G2** Entity state changed: resource missing; state="missing"; refs: d277f7bd2df64fbf8af128ebe33679f8
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=24.0; refs: 2aaab06195324198aab5bf88f6e10598
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: b8ab447e344e4de9bc794fcfa032d24e
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 209bbfa4193449ffb7c6b1429e7bad77
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 50c6cdeac0654fbe9b038bb5a9674c07
- **46.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:928; reward=0.0; refs: efdb5318d2e245109c308823d24c8671
- **46.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:928; reward=0.0; refs: 775f2dedd4f44647aa8635f665879bed
- **46.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:928; reward=0.0; refs: dd6676c419b1436db4f906d787c9eae3
- **46.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:928; reward=0.0; refs: 02a83f94b8d54b45aebc02843a04a4e6
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: bc2f6628b80c493c8a89a644f0b1cd18
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cdfe69e187ae47b580d1694a49dd87ca
- **46.73s | G2** Entity state changed: resource moved; state="moved"; refs: a3555ee4e8c749a588aa0e6ac4dc3277
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=23.0; refs: 5c2d1f583c2b4bf49525d50175da3c16
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: c773bd4781d2471da1038b8163e36462
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 826f019d5a5a43c395057218c884fdcb
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: f02816b40d1a4b369a7728d8edfff68e
- **46.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:932; reward=0.0; refs: b1bb33112438421bb532d30ec123a9f2
- **46.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:932; reward=0.0; refs: 67269858bbe9466198a64ac122294030
- **46.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:932; reward=0.0; refs: 513f05e4126e485ab745a5bfce03fa8f
- **46.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:932; reward=0.0; refs: 7c2f4be3dae14ceda14fdd1497b6afb5
- **46.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:936; refs: 366ec5cc08654ceb940a25243ca52b55
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 45896c63d3564c669140caf7fd352a5a
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=22.0; refs: 35d12f96ffec4f9785a7346b4f85a5b5
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 35238423240143498355c3883937d917
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 1fc8200d95c74fdaa5954e61a8c2d3a7
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ffff211037a42c5945560a80eb0f267
- **47.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:936; reward=0.0; refs: 932963fd09674c6c912993fff7608f8a
- **47.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:936; reward=0.0; refs: 823a9a7278c343769df0f5c0f6418820
- **47.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:936; reward=0.0; refs: 9971f0d00c6640918a2ea31ffb293f5f
- **47.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:936; reward=0.0; refs: f6942e26d75d481ba3f7127f6a911f74
- **47.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:940; refs: be1df88aaf2c4f01a57c9f90a69b5c99
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9ee6595fbc9342f99c1f34930f49da50
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=21.0; refs: 1f9a9b43e5af40f4b6036b56cd145768
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: ad303671183d47d790ce78f36cadc74e
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: 17e6e523ffab42a5bd29215666e213bb
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: f5129e0a5c1f4fd78ad19d1f1247be1d
- **47.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:940; reward=0.0; refs: f8fd48fd4315419fa9edb245e2d0ace8
- **47.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:940; reward=0.0; refs: ebfeb9275324432e96e33663f3b21a8e
- **47.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:940; reward=0.0; refs: cc550a4a5f9d413ca661aea18c045f03
- **47.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:940; reward=0.0; refs: cee5a77991d14c9cb02389138150adaf
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: a308bc9fe9ea45ef927020661fce14c0
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b83e21f374224df68187e9820add654a
- **47.27s | G2** Entity state changed: resource moved; state="moved"; refs: 7e149ad4ad70498c966e8d1bb3fb1667
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=20.0; refs: 0b8504f60c1f46c0b825a7ef4757be14
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: c54ff2d17eaa400f8f137109d9d69522
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 5109c42bd0a84223a9069b9a82744c1f
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 53d6eece37fb474dbd5406671fe0e081
- **47.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:944; reward=0.0; refs: f06eb216b4b445daa762b15b95eda902
- **47.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:944; reward=0.0; refs: d41ba3a8a292437bbd5f16590b1d8571
- **47.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:944; reward=0.0; refs: ca74b9ed94e5457ba89fafa2f7368d58
- **47.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:944; reward=0.0; refs: 908c3af6e5b14b15b7707d1bc061592f
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: 901edcc2a4c6407899ce8efb5b942591
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b41d636e55244827ba06699a5f75ea18
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=19.0; refs: 50ba21ea107743f4a1ec713946f42daf
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 828fa40b13fc48aea9e0eff7f3ef46bb
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 3999cab5f11e4edd86f0209f017f26fc
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: e12ec0f6a9474a33887b9a171d61a479
- **47.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:948; reward=0.0; refs: 94dd65110f4e4bb4b7af6f41b5b1f89b
- **47.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:948; reward=0.0; refs: 670feb54e822420da17f5c5334b6aa2a
- **47.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:948; reward=0.0; refs: 1948c3e8f81f40b7ac353dab4d69f680
- **47.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:948; reward=0.0; refs: 0603bef436d041e4888234e96c6a7fdd
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: 7b16a20fe9f244029834186ec722050b
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bb5dc25e92bf4c84af0aafa9b5cf467d
- **47.79s | G2** Entity state changed: objective moved; state="moved"; refs: e15a499e7d1b4284b246d797c6846e9c
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=16.0; refs: 020709befcf44c99822c9441b7788e59
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 7859540487c0493aba72817f4d9a1536
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: f89f9523db9e40b2b95ff6e9b6ee7239
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: d4203e0751074298a4ddab3774125929
- **47.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:952; reward=0.0; refs: f6bbdcf7c1a04efdb79833f56a294f03
- **47.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:952; reward=0.0; refs: 6550e8f157cf43b6aa8d132f1379f9fd
- **47.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:952; reward=0.0; refs: de21416e0e1b438c8d9cb2fc2e64e52e
- **47.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:952; reward=0.0; refs: da259a497d8e4fde9ea916b19adc7719
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: 370e5b12d73b44adadff7958510e02e9
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6f83903414a6453d915edc64f9cfc79e
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=17.0; refs: 358468d837814a4c8fe9db39cf96beee
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 6d88bdf55b4a446c811f10421ba68f17
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 490d4f54e3c54cf589c7ea0fac1d24cc
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: dd8d8b8060a64965b071c2ec1d60568b
- **48.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:956; reward=0.0; refs: 8e554a0f58c64e7199c231622fd8d649
- **48.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:956; reward=0.0; refs: 650c381b23d44a5aa8c435f7f1f942ae
- **48.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:956; reward=0.0; refs: 0efc8f0ff48f471fa84e3198bbb96985
- **48.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:956; reward=0.0; refs: e936466072f1454ba2bb1b437aeb5648
- **48.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:960; refs: 6e9578b0a47d4ee7ad8dd16a324d709b
- **48.07s | G2** Entity state changed: resource moved; state="moved"; refs: 1d117193bfc44db7a0a48932b86ddeb1
- **48.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:960; valid=true; value=16.0; refs: 5e2c8094f5dc45a39537260e1c0245cf
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 1ceb1b1d19b54b4d9129617967c1d263
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 31de6acc037840cd83c50107e1503684
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: 2fc46c4c514c41afb0a4560250981cdb
- **48.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:960; reward=0.0; refs: 5ea86e1b2a5845a6a9fa17ef27b09cce
- **48.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:960; reward=0.0; refs: faf718e5afd44af69d038bde9277ee3a
- **48.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:960; reward=0.0; refs: 43858b576c124b99bfdcb3eb8806396b
- **48.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:960; reward=0.0; refs: 48ff6e332b4b4665aa8a1cdd3ff42d07
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: 7f6abb9eda764fe8a6af1e386a3906c3
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: dec59bc9705c434b86d2890df4defb6a
- **48.34s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 48.628763517015614s; refs: bc15eff2fac94197a51ad877fdf63c24, 1f85404ba8084c26aebf0e00e0b9a06e
- **48.34s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9e8e9adabb6248e6afca0f6a4fbec3ac
- **48.34s | G2** Entity state changed: resource missing; state="missing"; refs: 811fbcdcad55417ca272bf047913ce87
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=15.0; refs: 696377c4f5a841cb863ab7402cc0a68d
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: d489ad0ca62743e6a06b22a8e525de32
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: e91f3410a9f24ef7b1077e72de3f49fe
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: 0c3e232c3ceb40118ba3e17e59acfdd4
- **48.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:964; reward=0.0; refs: b790dabb083c42b9b4c67a2804aa0e5d
- **48.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:964; reward=0.0; refs: 1dbda3962f5e47348f96d6cb0f210538
- **48.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:964; reward=0.0; refs: 3ee70a29c69b45398d33599171526261
- **48.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:964; reward=0.0; refs: cf920556ee6e4b6ba7f369931e77270d
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: 40c94e60352949c58f09502ecef54e7c
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: af82d6861b2a44b59ce8fd73018e05f8
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=14.0; refs: bbfe8dc666f545ebb62f8e3e98ba0651
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: 7cfc7c61854f4bca832f9aeedcc79584
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: e922fcbaa2d04de1a5e2f531093dcea2
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: c11c2cfffa114eba8165273fcc777792
- **48.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:968; reward=0.0; refs: d70ff87035a24dd784e499ca99b3ff7d
- **48.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:968; reward=0.0; refs: 6fcb0f0b57fe4f95bd757844d834a364
- **48.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:968; reward=0.0; refs: 23d09b19375c4747a3026a8d92a067ce
- **48.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:968; reward=0.0; refs: 40acbb9ce7a6445bb7811c95fbcefb66
- **48.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:972; refs: 6ab9eda8a6de411a880fc01d019bae29
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bf75d447bffa4df99af46562a7b36e20
- **48.63s | G2** Entity state changed: resource moved; state="moved"; refs: 457114c349264e2cb44f233b383a357a
- **48.63s | G2** Entity state changed: resource moved; state="moved"; refs: 751cb0a21fa84fed80fb99a0a8df363e
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=13.0; refs: 18d799b289ee48f18d7671861a235e8f
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 235d2f5736224734a720b21a545a9572
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 43c56572925a4d858408806b45810cd3
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: 1c2c434d7b174a20b2eaaa0367356db2
- **48.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:972; reward=0.0; refs: b0449f6cb71646b8a384305a5642d4a0
- **48.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:972; reward=0.0; refs: 8b8b9079066248dcb3306eb7139e1af9
- **48.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:972; reward=0.0; refs: c555e192aebf4aada598a9e84a3c23b9
- **48.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:972; reward=0.0; refs: cad7fe2c0d534262b50bf024df29e713
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: 5fae45b3362a4704ad218af542c6714d
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dad94d6b1b09432f8e9326dc1a61aff1
- **48.91s | G2** Entity state changed: resource moved; state="moved"; refs: 094b713baf284c1893ff3f72d609bfb8
- **48.91s | G2** Entity state changed: resource moved; state="moved"; refs: 75154dffe4aa45eb80bd79d732e05d18
- **48.91s | G2** Entity state changed: resource moved; state="moved"; refs: a58b3d73c91642cca1124a508765c50c
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=12.0; refs: 7ad2101683cd44929e304b423117479d
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 8cb148695097415c8ecd3bbaf2f7e2f5
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 9dfac14df47047a89ba8efcad9b43966
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: 12a6be9326ae4091974ab7becfa11227
- **49.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:976; reward=0.0; refs: 2ce0b4151b9a40668d025b9b70a02eab
- **49.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:976; reward=0.0; refs: f9cc84295ffd47e391d9ae0141b5dd94
- **49.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:976; reward=0.0; refs: 7d0160afa1d9459188f09b495c9fc0e4
- **49.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:976; reward=0.0; refs: 10ea0518be664f33a9c866e66b74ee4c
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: aaf8bab980f34a13a0986400bdccc691
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3a7173f663a9449091def3e7837dac32
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=11.0; refs: 1c22568190d8400f82a7a99feb44a4c5
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 63c101cf534b40b783166416789b6289
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: eed1356d8bd9453983733566a95f92f4
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: 948ab5017ceb4b19b4b0aea2fc5bb572
- **49.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:980; reward=0.0; refs: 56fc1514f45e4767b7f74c90cf9a9579
- **49.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:980; reward=0.0; refs: 37640b367d3a4e51b64695924ac04df4
- **49.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:980; reward=0.0; refs: b534921c9ccc4631b5b3859d17753d29
- **49.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:980; reward=0.0; refs: 29d57468aeeb4ca28ea5bba177ee11b0
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: 2bd415ee0bb549baadc631466183dafb
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 22e7b984ff174ad28b8d73255ab1907d
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=10.0; refs: d5b578d8ad4b45eba335ac6ded581eca
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: 0706354286c44b4c8b9acf40186b52f8
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: 54b404f86b254a63b447b17ce4551f9b
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: 20e8984269754d58a49f933a560e9905
- **49.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:984; reward=0.0; refs: 60407619288a49ec975e8bb9c4743a02
- **49.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:984; reward=0.0; refs: cb1b7dede1fd42529aeb4ca0c18279b0
- **49.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:984; reward=0.0; refs: 56b5c8cd01b441e19ce396bdab041bf6
- **49.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:984; reward=0.0; refs: ee48594b731746f7951b0e79da8f1195
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: 82a09f76c86248fd88f439bf2248bf29
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f931349826eb40ed9d2b003840a65c38
- **49.44s | G2** Entity state changed: resource moved; state="moved"; refs: 76ae49ee214149b88b0ffb69f9822b8f
- **49.44s | G2** Entity state changed: resource moved; state="moved"; refs: ecd3599058fd40d3a462bf6d7553285e
- **49.44s | G2** Entity state changed: resource moved; state="moved"; refs: 878814feee28468e9b3bb349b46726ad
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=9.0; refs: 327be74805034c539dc8ed53890514ec
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 30fbfaedb02a4322b34005b995894e28
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: c93cfd549f85466a95b8c4dd7fa0b910
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: 61293c6e82cd472691553fc4819b9c92
- **49.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:988; reward=0.0; refs: 935477f4916d4de5b05a8ebac41d4cb0
- **49.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:988; reward=0.0; refs: 3e367d91622141f793c265dd6e021a1d
- **49.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:988; reward=0.0; refs: 0627ab5aee08491b8421cc1fc312ca49
- **49.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:992; repeated 2 times through 51.4s; refs: ed2a7966f57545b0a8830ac79ac67048, 79120689320e40af93eee92147da5132
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 159e2cb3123543bcb92e66d143d80e7a
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 4e773669d3f6475a947d52f4447006d8
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=8.0; refs: 4fe4602850d74f1a85e9f149d606077f
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: 533f95df2c9247548fc179dafe01226b
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: eebd7640794c4bfcaee6454b027145c6
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: ee681b663bf34e0ebc33a38d0bc83ec2
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=0.0; refs: 58b24625753f4f5aa10f59f9c53b5ec6
- **49.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:992; reward=0.0; refs: 18bf2d00d7c64a258b3551b2663c665b
- **49.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:992; reward=0.0; refs: fed8e471c0aa416cae1dfe64358affb0
- **49.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 38 times through 57.2s; refs: d2f10256f6e345168c7812edf2abb544, 54b6fac8e20f476d883ec39c837f09e0, 065f4e6b99fe4265a4170e98e94590aa, +35 trace refs
- **49.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:996; expected_effect="produce the documented effect of ArrowLeft"; refs: 760f7d260f0a45dc9da91a7a10b2ff83
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 51.6s; refs: 1b7f2c6231d94d519d5ec217fe72e3b0, a9d61f7b0d424c84b50d0cb36a62e53d, 0ab442ed3baa498ab82242810d1c1f80, +7 trace refs
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: 7aa71539f2eb485a9222b1618971f2a7
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: b073e7a14e1d4a578f4c9b7fa8dcd221
- **50.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 922c0291f77a4e64a8d2cead9378e003
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=7.0; refs: 476faeca24514ac0b8b61589dbe0ce9c
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: ce44c61b6ead4a52a25806407a134f0a
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: c8c4f4f7743b4be5b094ad16463d07fa
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 809cd1a566984e4598a5c51e9d38a9f5
- **50.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:996; reward=0.0; refs: 3b47b2e782414eddb9b7c1f821f5e7b5
- **50.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:996; reward=0.0; refs: 0e84d011aa0e43b2a2a47ff1c19542b4
- **50.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:996; reward=0.0; refs: 96561a2fd1934d679341226ba7284260
- **50.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1000; refs: 14a2f0484d5e43a394fbf2b7b8b62075
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 245f634f54084074bebbb77d3e9ccee8
- **50.03s | G2** Entity state changed: resource moved; state="moved"; refs: 4a50961b01ee4f35a10d3dc62b3d440b
- **50.03s | G2** Entity state changed: resource moved; state="moved"; refs: 205796801edf479f9799046b8b0bab0e
- **50.03s | G2** Entity state changed: resource moved; state="moved"; refs: f6ba297abd344d72b8e803ceb64bfc0e
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=6.0; refs: 7aa274a219024db492aac70a1ed6745a
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: 1e3440b7bf924ee798f06f983c745815
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: f8f3f610a1f6458ea9b538c63b4e9eab
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: a793dc7bf33a4d8abb735b496ba6b09a
- **50.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1000; reward=0.0; refs: a67d8979a7cb46f789abc1ae30bfd1ee
- **50.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1000; reward=0.0; refs: 960ec34902f54f1f8c2dcdff406e1811
- **50.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1000; reward=0.0; refs: 913fc84969174cbc911f7a1396af66e3
- **50.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 51.8s; refs: 8b10af263ef54a51aab55a677ab8c7bf, 3546e5d8fe0841f793a9a726b5a056a9, b3b4fc7687ad47f4a3b3ac1222f4a2bc, +2 trace refs
- **50.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1004; refs: 97fbdac1c5f34e079d010aa88d3ae79e
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1520b93149ab4309b39903cdcce4ed7a
- **50.31s | G2** Entity state changed: resource moved; state="moved"; refs: 504a4f33fc5847eaae95a6253d98d475
- **50.31s | G2** Entity state changed: resource moved; state="moved"; refs: 388501939999454994f3af811abc21fc
- **50.31s | G2** Entity state changed: resource moved; state="moved"; refs: ca1c0001428e4beba3fdf7c0e342501b
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=5.0; refs: c09948f382d040a7b841f2ea7ce04ccc
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: d6559eeea3574919ad0b3266a8073f7a
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 8165fdd2951e44e39e44adf28f52ac95
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 248986b508a447f29b685dc2afc8cb0d
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=0.0; refs: 64d87ac0344e46948d9d5ca1ec540afb
- **50.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1004; reward=0.0; refs: 15bf646ae4fd4926b0b2ba99cf4e71a6
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1004; reward=0.0; refs: a31296b129a1421d93d230a2fe839144
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: a2a6836ce8f84d4cbee363d1483a4f56
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=4.0; refs: 1ce6bbfa7b0e4348b92575b1974bee61
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 412aaa3f32dd4d53b81d82932e507100
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 1e8e9f5748f1446a90915c57c7817b12
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 62318b886ca0482885891b5ea1711ae8
- **50.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1008; reward=0.0; refs: 36fbd4b677f8425f9cbc66b32ed98d99
- **50.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1008; reward=0.0; refs: ef6f5438a4e94b92ad090fde0e14a2c4
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: a766c8939a7746608ecd3432676f1140
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: b449d29ec8f14130b7d550fa3d153065
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2720b20e3a484b1892fa3933fabbfe71
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=3.0; refs: 75addea0185a453e9bbf27c1dfb5ec32
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 40d3e18b28a14964a3eb062bc263edd0
- **50.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1012; reward=0.0; refs: 9e0d2c4cf8e34620abf2358fce45e2d0
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: 8233c4540ad74d6099b75ca195c10cda
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e4d5dbfbc2ea4dcbaf7e16e9fcc49f67
- **50.87s | G2** Entity state changed: resource moved; state="moved"; refs: 437851b190144c5198192c4c305c8a2a
- **50.87s | G2** Entity state changed: resource moved; state="moved"; refs: 63afb72dc18b4e4bb133d48042f00704
- **50.87s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c747b677b7ac4b918303e7305ac8bf9f
- **50.87s | G2** Entity state changed: resource missing; state="missing"; refs: d16e8eef04c74ee499ee2a1c253f9e38
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: c37349e5dfb042a39421ccd6cd9d1526
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: e621b1171a4b478baf6586f890303b2d
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=2.0; refs: ac4b349e11c644de9954eeb9f2aba98b
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: baa6a1e88b814af29757b3624ddc841b
- **51.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1012; reward=0.0; refs: db515b7d3a39430d837463f06b577104
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: 25624bb57cb74b01ad186b9f41b8f3d9
- **51.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1016; reward=0.0; repeated 2 times through 51.2s; refs: 8b99529a328e4b049ab8f09ec993ed04, a9beecd674be432d84af2249f6101d48
- **51.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1020; refs: 07b7dc0fbf1743beb265762686e5fefc
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc55bcaca28f4a27a03a0bf15e79ccd0
- **51.16s | G2** Entity state changed: resource moved; state="moved"; refs: 5df5080c8aac45e6ae0438716eacc049
- **51.16s | G2** Entity state changed: resource moved; state="moved"; refs: 0c0193fe1d4c4415aeeec40cb7cc1e4f
- **51.16s | G2** Entity state changed: resource moved; state="moved"; refs: 606930dfff2643cbb7c9ccafa6c4395a
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 33d4882314ae4650b39bc8c487cf23c2
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 1d2b60d59cde425288da7274bb09c431
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 70dfaafd11a0456991f9ab2e045c32de
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 60c38cddf17448389bf2a030c503509e
- **51.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1020; reward=0.0; refs: b53f025f792b478fa301f20141f18feb
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: 1c3e710e64854f62a2d61adfb45d675a
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: dbb0a33878ee480cb920c9d5208e603a
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f791118ed8ee451f91c520967e1493eb
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=0.0; refs: ff14aaad2abd459f9b1ad944faee414d
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: f11474626e6c4f2ba4a1c18ba4fc8c61
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: f189577aff004f1598246e6528ba59cd
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 63155edd15814b81b1d09bb4c85641ed
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=-0.9; refs: 9c163880e548488ba0be020d00c33930
- **51.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1024; reward=0.0; refs: 6b4164a342a04d349c0878edb659f8c8
- **51.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1024; reward=0.0; refs: 808d459d35aa4782aabb4ae84698c06b
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: 115bd6beb3dd4ff6a90193847ab04432
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5e3e1c26971d41a082c47a5d757f2a16
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=0.0; refs: 9520845cbbb04d62a21eccc3d71972cd
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: e5a424d92a6442eabde662515c18f6a2
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: e559d98d412c47e283fd122d2067ff9b
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 8384b0e2793945d99d37dab82604cc4d
- **51.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1028; reward=0.0; refs: 0f4112c5d380457e9a59b44126a3adae
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: 15f200d61ed24709adcb2d8eaf4d95b2
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 92bce00a413c41d7867d66536a3c9be2
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f0ea7d112009449099514339b0157817
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=0.0; refs: b8ec3fe75b3f47ef93f8bc0648f511f0
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: 59fa60406d514b9ab67a92018d4de228
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: f8447a7551f54d37a22cd2a46439eb16
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: bbafae1e909a4056b5ca0c25c18c2de6
- **51.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1032; reward=0.0; refs: 665f2a1c461d4d94afc6b8bc826e75dc
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1032; reward=0.0; refs: 72c904827c99411782fda8a4fe451e41
- **51.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1036; state="success"; refs: 9f07df2fb04e4d6ab5b3f1e9a54e4f5e
- **51.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1036; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1716e407e1a14b9fbb6febace84dee34
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: f8a70bcb54bc420da460173bc0f9d06c
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: abe46c1202b8495ca6431ebf441accc5
- **51.97s | G2** Entity state changed: resource moved; state="moved"; refs: 227745ad62214e7ba4ac511bf8e2eaa9
- **51.97s | G2** Entity state changed: resource moved; state="moved"; refs: f2f8c75db6b44017b77a18c1c0d73c22
- **51.97s | G2** Entity state changed: resource moved; state="moved"; refs: be4777b95b684baa8807a54ffe2eb1e1
- **52.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bb72500a33d141568ee9546458ce1c10
- **52.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: 86933fa34a6f46acb68d6d915d141537
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: eb015ec508794a31b889b28a252e0e5f
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: bc37d0fea9304a7e8c796bd4c8a5eb4e
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_epoch_or_applicability_changed"; refs: aaca526877764401a74fc5e04ed1d8b7
- **52.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: 2558b7a2e6af41a6a1275c28f770d54f
- **52.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: 58d3249d87424160a69ff4ce4faec330
- **52.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: e73569430ea04a3ca640db8fb3b67a14
- **52.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1040; reason="lifecycle_state_not_applicable:success"; refs: d2458362d50946a4a0c4bac613178693
- **52.00s | G2** Lifecycle success; obs=gga-1:blarglike:1040; state="success"; refs: 958def945ef5485faea8932672576434
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 52.8s; refs: c9b1c2b984014e759b3b01e444bf1d8d, f095ace4eb6a4fa88b3571a04480d671, 972e1737f92546fe8032f02dbaaaa5d5, +2 trace refs
- **52.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1040; refs: 45a57d520f394c78b5ad67621451d50d
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7147e5e1723b48f9b0ce3721617569b0
- **52.20s | G2** Lifecycle success; obs=gga-1:blarglike:1044; state="success"; refs: 9d185602f7b641449ddeeabe26afc504
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 06cdbe2c5d1840cc8da40a3f414c29ec
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b64d096057e84868a8fe94c34af100fb
- **52.40s | G2** Lifecycle success; obs=gga-1:blarglike:1048; state="success"; refs: 11855e0d12a34e49a3529894b3c56571
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: f0b3acb3271d41199427df11034f3f3f
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c3ae88442c3c448f824f46829a693ca3
- **52.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1052; expected_effect="produce the documented effect of ArrowRight"; refs: cd201f56df3b424fa126c6638894dd03
- **52.60s | G2** Lifecycle success; obs=gga-1:blarglike:1052; state="success"; refs: 91fbb6fc02c64d3b871b9ec8f7e1e8e6
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: ec8565b2a0df40b18bc4aaf2903f2f31
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ca6ba2f774a49aeb8c964f6737cc381
- **52.80s | G2** Lifecycle success; obs=gga-1:blarglike:1056; state="success"; refs: 6aacd9f88cb54485ac5d4dbd27c303d0
- **52.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1056; refs: 77757e82aa554d039b31375806afb0fc
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1eea602bc0154a119be52fb9ec404a14
- **53.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1060; state="uncertain"; refs: b6767631d4794305b3ed6b1b179c41c9
- **53.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1060; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 58.0s; refs: cf9792f33e074402a10efc8a66a928a7, c35a7605b0a54ec586e5d878316947bb, ceacdfa7ae2c4d169376605f4bdc16eb, +23 trace refs
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: 7fca09c5c4054f5583b9780f7393532e
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8116969f97d94c99b7be4bc6a72422fb
- **53.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d853f009c1be4ee6bcbdc4e0910273d1
- **53.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:uncertain"; refs: a5b616ced0b64d0282aa7d7134cd0d8f
- **53.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:uncertain"; refs: 5ff9e07baf114c28bc48f3e3ffae2a64
- **53.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:uncertain"; refs: aa25c8a767b545ca97c0eea0fa50498e
- **53.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1064; reason="lifecycle_state_not_applicable:uncertain"; refs: ff6eee5f017f43d28ac1264e6982c7b6
- **53.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1064; state="uncertain"; refs: 1a9577d2ad8d4e7183acf5dafe24c0a8
- **53.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1064; refs: c8e38c3a7a9f416d82e57c2fb54bff27
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+47 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e77a31fe90ee47329fd80da46d6db969
- **53.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1068; expected_effect="produce the documented effect of ArrowRight"; repeated 12 times through 57.8s; refs: 825523413cb847d79c29b595f9559ec1, 5f95f5b7d98e4be28a2aafaad538dd26, 54956e654970456287664b3a916288ac, +9 trace refs
- **53.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1068; state="uncertain"; refs: d3fb9cf41b5a44d99b10a3ac0a195c05
- **53.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1068; refs: 03d6bc400b4d43b2a1efffdee31d929d
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=47 (+3 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=47; refs: d55de31cec2948b186f240d1466dd23d
- **53.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1072; state="uncertain"; refs: 8e407cf59329489db8d464f670b28715
- **53.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1072; refs: 0936cef5e93b4a4fb5d961995b309761
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 3de0956f39074467beba79e89429622c
- **53.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1076; state="uncertain"; refs: 2ac3c2068e834a9aa11e04402016fe3f
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 23e90e1fc169415d8ddf08a68f1b4306
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 15f6fcd6996f4cf09a40d45a05e21ee8
- **54.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1080; state="uncertain"; repeated 11 times through 56.0s; refs: 55306bb4bdba40c3818bd29a671b1456, c8b7b65941f8422586686cd403c267bb, 3fd924f28ebf44c0babf47e3ee959c36, +8 trace refs
- **54.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1080; refs: a99c5e5ace834e1b9baa724c6992ba9f
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 446c314546794b0a81711ec5baf63158
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 35664315f9594c58bdb73623a7b29c1f
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa1225e28b174874a7514e47094bffb2
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: 33ec382cddef4817861e6d235c357bef
- **54.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.61; entities=[]; refs: d92800cfce7c4668aab27341bf1b0e4b
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: 7fdb688e0f4e446a883bc13b08a5a2be
- **54.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.68, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.68; entities=[]; refs: e03da2d58f954174804ebbd1f50e36da
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 88e0c312c21445cea46a318270a9a36a
- **54.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.68, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.68; entities=[]; refs: ac856a9fa18c469589d15378d05c05f8
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 9456e6e5cc244ad79bcb7dc44e9b54e1
- **55.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.68, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.68; entities=[]; refs: 67ed916f7ec44072a1f4196544efb068
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: 538ee8da97b14d8b9e8c40557863ee08
- **55.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.68, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.68; entities=[]; refs: e84c4ce63b1d42cb91b2cf5bc9ecbec3
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: 4dc75a5ba5134c1fa3bbfb44a63c8331
- **55.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15181, identity=0.68, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_track_id="cpu-provisional:gga-1:blarglike:15181"; player_identity_confidence=0.68; entities=[]; refs: 4cf82421d71f442198c1c821abca8bd4
- **55.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1112; refs: 988a098476854c6eb33ac22ed9391267
- **55.60s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.79; entities=[]; refs: 5d9633723b314e3ab228dcfdc1525329
- **55.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1116; refs: a44deaceea6540268da9fdec3725f894
- **55.80s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.82, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1116; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.82; entities=[]; refs: 5a438e04b19e43ef981fee2496a83f0c
- **56.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1120; refs: 5592d81dee334af9b23a57aa50b7ebe5
- **56.00s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.84; entities=[]; refs: e2e80af2b21c46b09324cfaf5c485d7f
- **56.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1124; state="active"; refs: da15843151fe4783a37e5e68a1f7dc9b
- **56.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1124; refs: cc3772e7b53f4096ab58a19d63c5c4c8
- **56.20s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: c94b76c786444d7da0da9427c728d7d5
- **56.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1128; refs: 8e9295c431414c6cb58e6cb2e6c50961
- **56.40s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 7505bdc7f7804508b5eec20d3658cab5
- **56.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1128; valid=true; value=35.0; refs: 653da0b90b634781b385e65800bf71f7
- **56.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: bb1aed670e004391a76c78b7ced86bdf
- **56.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: f658bf6309324134aad5dfa3312a90cb
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: e088bd5de6d343468d0ad8342ec751b2
- **56.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1128; reward=0.0; refs: 0a810b01857941cebe794cb5a9f7fb61
- **56.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1128; reward=0.0; refs: b5eb537bf97142e9b0abdcb734cba54c
- **56.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1128; reward=0.0; refs: 3e766421fe4a42b1a1b4eb2c3b9c3459
- **56.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1132; refs: 3e9933e1010d4d7cba8e746e317ea182
- **56.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1132; valid=true; value=34.0; refs: d0e517cb4f2149368a1c4c9e8ede31ec
- **56.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 7ae2070cc57644ad8ac90212179c80d3
- **56.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 23868847185043d3888de3e5a3e25963
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: 9df3b11beca943e7b8f43385d30099da
- **56.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1132; reward=0.0; refs: 829991dc5ef443f09c6bc06070bedb65
- **56.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1132; reward=0.0; refs: 0e9bad77c9e0496e8235ce1cc68517fd
- **56.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1132; reward=0.0; refs: 38b10671825444089dc600760a08adbd
- **56.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1132; reward=0.0; refs: 92e22ad7d2d348c3b31dda6acfa61fe8
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: a1b14b2399bd4c10b3848e666a1efb48
- **56.80s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 193850db639a4363ba5e1d3174a3ef7f
- **57.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1136; valid=true; value=33.0; refs: 770d2f401ee144c08dae859ba5dfc840
- **57.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 228092ba8b5c44a697481814a62930e5
- **57.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 9d3ac03ffaaf4aed89e86096cef9c884
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 76fde461576d4ea8ad05c45a89c8ac29
- **57.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1136; reward=0.0; refs: 9c6a06c06e6048b8befd769d5a594ec1
- **57.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1136; reward=0.0; refs: 9ebf8849fc534b9baeff96b30570b16b
- **57.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1136; reward=0.0; refs: a7ec39852b0b4b72bd78646d66485b16
- **57.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1136; reward=0.0; refs: 966bcd4de4394dcbbc77a6fdf6b16212
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: a60c6aeab34a4953be582cbfd2b7741e
- **57.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1140; valid=true; value=32.0; refs: 260a2370d7174159989bed4caadb4e2a
- **57.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: 797f66e36d9348018901753221d8f118
- **57.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: a0f29c7dcf9849c5952f9df24e7ad3fe
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: eaf7cb3b059a4dc1a268a1b20157c238
- **57.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1140; reward=0.0; refs: 2f6a7d8388104db68b50ca0375d8145b
- **57.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1140; reward=0.0; refs: cc68a976aafc47cf85ee046c9c3d3c2d
- **57.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1140; reward=0.0; refs: 967978bf56774705911224131ce04847
- **57.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1140; reward=0.0; refs: de46350401dc4a179772b39b9bebd635
- **57.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1144; refs: 010fb2d55cbd46edb81542b3fee0b225
- **57.20s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 08eb80d698104a12beeb9b1a7e4b348e
- **57.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1144; valid=true; value=31.0; refs: fe9cb59ffafc497c8ca9bc6ecce5fd8d
- **57.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 8f555a681bb64637bc5096968254072d
- **57.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 25bca64ba39d4f2294278767def95f91
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: 18c5536926724d7694fa7cf5f37648cb
- **57.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1144; reward=0.0; refs: 8eb1ccf1eb224d69b12b9ec455411160
- **57.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1144; reward=0.0; refs: 26426e5c9c7f4b37a53349832e72c54d
- **57.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1144; reward=0.0; refs: 5f62db8e3e7049b88c25ecb9a1f73b16
- **57.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1144; reward=0.0; refs: 310d2555f3b548629fe73be14a771072
- **57.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 57.6s; refs: 09c5063bfa43473ca12099eb5de34c45, d5aa077cdfc14acfb07bf5d1a612a871
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: c05ad7148e5a4c6bbe7889e54c8edd38
- **57.40s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 8acefb65b4ac49c0854c2141678778ca
- **57.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1148; valid=true; value=30.0; refs: 324132fd5567460e8114562a671aecbb
- **57.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 333f9161f26848f3801eeef06b3a7dac
- **57.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: ffda982202374939bc86d76e32da3341
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: dd73e5af15384ba690b22d7f491717b3
- **57.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1148; reward=0.0; refs: b00cf7169a104fcba58bdc36a7079aca
- **57.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1148; reward=0.0; refs: 7032ee1f920a4161b201d8ac436e7a60
- **57.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1148; reward=0.0; refs: f945e18bcb9e4caf8aadf7de3bdd80f0
- **57.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1148; reward=0.0; refs: b8271e3c088d44c98a0ffebb2225920a
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 08a5b10680ed46cbbf7067e3bc8daea0
- **57.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1152; valid=true; value=29.0; refs: c25b52526de7454c831e6ab29044606b
- **57.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 01209bf6db554520a95a616dfd28eded
- **57.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: eb4a661df671425b8ceb27ec73fed571
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 0f19ce41b64b4eda836e12856534b31c
- **57.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1152; reward=0.0; refs: 32d7e96351594ceb80508c20ef1e8249
- **57.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1152; reward=0.0; refs: 3872e4f4de0c4807b8985f441a64d305
- **57.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1152; reward=0.0; refs: b03b85f02fe641f690587d12b14799c1
- **57.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1152; reward=0.0; refs: 5c68bdb6a1844b679da911479d3f8faa
- **57.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 58.0s; refs: 14561e84bf6d4843bd665c1b24ac5080, 0512bde1e6494b1994f6e12e0100a02f
- **57.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1156; refs: f92507152f5a42e59e61f4dfd2523814
- **57.80s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 2821537bdfdc420588ee715ca12616eb
- **58.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1156; valid=true; value=26.0; refs: 92060701c7574b719b5cdaec92b435b7
- **58.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b59dc122f614f6e8995597c0d351f5e
- **58.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: 538d205d0d6e4aff9a5acb550e82fbf0
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: c6cab858636f4ca89c75ade65d79ff37
- **58.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1156; reward=0.0; refs: c85ad5571890483488c330f014f67355
- **58.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1156; reward=0.0; refs: 62d8848a92f54e3cb297e6a8f3fc787f
- **58.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1156; reward=0.0; refs: a06438f2e6d340349af39a67782ca0d0
- **58.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1156; reward=0.0; refs: afa9af2c328d40e48575c2a3ec0258f4
- **58.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1160; repeated 2 times through 59.8s; refs: f746f363649b4939b53ccda9dc8798a2, c84b1874ccbf4db0a0755971cccfd439
- **58.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1160; refs: d584c536252a4cad9fcbf2bb11b9160f
- **58.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1160; valid=true; value=27.0; refs: cb5b2ebe254c4cf58676567b61beb111
- **58.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 37ac831393ba45fcae479c5e39abf229
- **58.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: 7f02ae19c18941e4917472c1359aba9a
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: ab04380a31ad48728e4a55097cb3a9a9
- **58.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1160; reward=0.0; refs: 2afa3e24622448fb8e29153de4ac16ee
- **58.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1160; reward=0.0; refs: 2c8a58b98c7342cb860ef0ebc8f5efb3
- **58.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1160; reward=0.0; refs: a02ce34d7bec4430a46a734e110391e8
- **58.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1160; reward=0.0; refs: fbe54a7a12894012894da6ee9392b455
- **58.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=inappropriate; repeated 9 times through 59.8s; refs: 5a9112b36dc84fafaee3ceb6c3e9dbef, 65308348f49d4ac28b809a057bce2abf, 66745bc50a404e1bb4a34d2b7442e7bf, +6 trace refs
- **58.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowRight"; refs: 2c131754a4824c37b3e2342a9a2a782e
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; repeated 9 times through 59.8s; refs: 36dfcc1c9ab546d8ae3b7ebfc636f242, 113299f135ed4dbe92820a2131cd2143, 9974183dfb834409ba7194db84a4e197, +6 trace refs
- **58.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1164; refs: 6a18c9ec3989411eabe82d60373ccd32
- **58.20s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: d9ac4553f3de47ccb76cdf225e146136
- **58.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0b6f5a08af5c44828eb5834dfc7a23a1
- **58.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1164; valid=true; value=26.0; refs: 0bfbf8b8a33642afbb016478c1f33b14
- **58.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 4d74373b21d04f7f86194879d4beea71
- **58.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 464b8034e2444126b41d23c774ac3034
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: c50075c4f5fc4a59a3b53512295c55c7
- **58.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1164; reward=0.0; refs: 34c927f6f8a24e1490664732e695dc87
- **58.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1164; reward=0.0; refs: a235aeac3e6443bc8699d238eabd3dda
- **58.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1164; reward=0.0; refs: 83f5d7e21d744f06be567cd45103e261
- **58.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1164; reward=0.0; refs: c31cb9d3f2b4432a9fa7c413a528abb6
- **58.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1168; refs: 256f81a4a2664f5c93a94e98d4f8822b
- **58.40s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 49bfd0356174444da3dcbbc3fbc3de4a
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; valid=true; value=25.0; refs: 97528f4e35a94338ad44fa9172f3fec5
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: e9e7b966cf2d4640931d1cb1b28e71bd
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 2bd82916edba4d28a0b9539bbed79516
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: b7bab544ebfc4ead92e4794f78b7994a
- **58.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1168; reward=0.0; refs: e53e2764c6834e46b22437caf183d431
- **58.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1168; reward=0.0; refs: a62a2e770c7b4c81b56fee52494a7e2a
- **58.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1168; reward=0.0; refs: 6aa7ed6c010b46eba7fa68c78c585b26
- **58.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1168; reward=0.0; refs: eecfdb2152af469491851260e8fca956
- **58.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1172; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 59.8s; refs: 3a6091d5ea20408e955636483393af0e, 463931ec5d964c0c9804e7ec37d7f139, 2566a434e224431ba41b7cd39f67325a, +1 trace refs
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 19213ba32c2b4a11945e9acbadad26c7
- **58.60s | G2** Spatial snapshot changed: player=entity:1ff6dd9894:yellow_robot:1, identity=0.87, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:1ff6dd9894:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: adc3affc1d3442ab887f3566163afb22
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; valid=true; value=24.0; refs: 07f54d3d5a574c309b3bff6b6872ee5f
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: cc00004dae8c483dbabcf4635ceba112
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: c11401f086b043ba8b498fd4121a56ab
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 24b5357aa974438e983469450b3e00cf
- **58.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1172; reward=0.0; refs: 36456a0923c849489c97b8bd990a4a44
- **58.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1172; reward=0.0; refs: 8f0667b6b2cc460e9d85a3a2d4f7ddbc
- **58.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1172; reward=0.0; refs: 660e235b24f34ff88f2d56c0cd1e2cca
- **58.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1172; reward=0.0; refs: 5e162e237e20474f9fdca1cc95fedd69
- **58.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1176; refs: c20c5fe6ec04419dac1dc45f429e6df9
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 0a6bacbf6e044d9fac4e7230e2a800f9
- **58.87s | G2** Entity state changed: resource appeared; state="appeared"; refs: 95daf5802bce4d5084841147e434948a
- **58.87s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2de5bbd771b54f6894f496af3aa0fd96
- **58.87s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1cd072fb3433424b92ecf8207cfc403d
- **58.87s | G2** Entity state changed: resource missing; state="missing"; refs: 8f9f6ae09cda421683932a17095e6a64
- **58.87s | G2** Entity state changed: resource missing; state="missing"; refs: 6d75cc92f3164ac88ab48bd7f52defdf
- **58.87s | G2** Entity state changed: resource missing; state="missing"; refs: 64e1673fcf8f442487daf46c05f03032
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; valid=true; value=23.0; refs: 52e8ff5aa6884e61876f981d7e3d5cb6
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: c46030bbca2148ab8086c6afe3a21364
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: 3bef5a6924c2400684ef2d66b0f7ae1d
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: c8b23935bc1c4c0fbebb4235b69e6f9e
- **59.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1176; reward=0.0; refs: 1ae5275b06b4488e951398942772afac
- **59.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1176; reward=0.0; refs: bbadfd21e39c4fc0a211bf58f222017d
- **59.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1176; reward=0.0; refs: fd4668accadd4619b142e17c83ae8be9
- **59.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1176; reward=0.0; refs: 3dc2d43a8084478284ce367c60c08469
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: beaea7dcdd224c2982fe403518ae0d8f
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e21fbc31d7ff4bcca1d591775d37205e
- **59.14s | G2** Entity state changed: objective moved; state="moved"; refs: dd776b0323534ff3b2e4b9641e55ae80
- **59.14s | G2** Entity state changed: resource moved; state="moved"; refs: 1f0c19605eb54c4cb97704c02b9c06a3
- **59.14s | G2** Entity state changed: resource moved; state="moved"; refs: 5abf76f46578408babb47ccf71a88ff8
- **59.14s | G2** Entity state changed: resource moved; state="moved"; refs: 01dfbdfc328744b79b9d6bebf16d9252
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=22.0; refs: 7a872342c05f4e8ea2493990470c7bd5
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 71e115c6912b4a19af443fb9b9890ea0
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 5be8803b97c444c0aa4f1ad1d5bf9904
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: 577ac90d064a4efab92a9b59668eefb3
- **59.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1180; reward=0.0; refs: dd08f3e660eb4a308ab5db23b95340b4
- **59.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1180; reward=0.0; refs: 7d4f23e0eefa43febe7aad4bd7b7579c
- **59.20s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1180; reward=0.0; refs: 863c16fb811e456bb9ead00efd69c705
- **59.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1180; reward=0.0; refs: 3486c0bbe4cb40708889ac587718f5d9
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: 8675cbe55b21402999409d1ad2545aa3
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 19056b57bd254a2884f6d1a0084044f4
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=21.0; refs: 2ca08fbcac644ca8b2a1ff1fda53078d
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: d46352836de04dd39eb085a3181b39aa
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 0d81411eafdc494094b0cb91908d08dd
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: 1a888b2660644d1797a19ebc9849e498
- **59.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1184; reward=0.0; refs: ec22bd69670e464e868ad4e5de3ee13a
- **59.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1184; reward=0.0; refs: a1082b7d3ad545b7b4dde6df6783a413
- **59.40s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1184; reward=0.0; refs: 36eb74173aef4f9ea6cb727ac3dfdcd8
- **59.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1184; reward=0.0; refs: fe4aa3e986ce404581864229595e2acd
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: 089116ee77124b688d2de0e14a22b99d
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ad639fc3c88449208abe0d93d6e18fa0
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=20.0; refs: 3bde94b11f5843a7b1151d840685fd9f
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 06bd602cf64743b9b829a93832f477e0
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 49648037c4644072b17cb3d6af9bc890
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e2c53fc85234b51b1b99f198d25b2c6
- **59.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1188; reward=0.0; refs: ee804058df3c4414a6f170cb894fadeb
- **59.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1188; reward=0.0; refs: 09e30bf5e3d2424fb7a111aee6229499
- **59.60s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1188; reward=0.0; refs: 0138d163d4004b54b2e7df1949ae0108
- **59.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1188; reward=0.0; refs: 997b97a58a724c9eb40934b3d78cb5ac
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 8ee67198f25d42c295aa66ceeae08f54
- **59.71s | G2** Entity state changed: resource moved; state="moved"; refs: d23914da6adb4cf293fb808c691cc438
- **59.71s | G2** Entity state changed: resource moved; state="moved"; refs: a785cf2660d748a99463fd11270dee95
- **59.71s | G2** Entity state changed: resource moved; state="moved"; refs: 08b711ba50384c65a05ef5b4fbc5cc91
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=19.0; refs: 1bef57df99c2464b8f683241ae73a513
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d2cfaabfb2e47fb9ce26c932f63a7ff
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: c752c1407063497da84f06ada1bf092a
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; reason="extraction unavailable or outside expected range"; valid=false; refs: 185cea665c4649348fe7b1aa92aa0601
- **59.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1192; reward=0.0; refs: 5567f0f6b3784f5bac5cdb7844346d24
- **59.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1192; reward=0.0; refs: 16b247129b52445d9acd1a9ed78136fa
- **59.80s | G5** reward.objective_event: floor; obs=gga-1:blarglike:1192; reward=0.0; refs: 91305b42e5db459585af435a1ee59220
- **59.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1192; reward=0.0; refs: 4548126acf124f448bb1e603227612ce
- **59.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1196; refs: f2cfbb038a604bb6b3279a798c7f3b43
- **60.30s | G2** Entity state changed: resource moved; state="moved"; refs: 3411d938e237442c86974f6a684302ba
- **60.30s | G2** Entity state changed: resource moved; state="moved"; refs: 3c43e75009d840f494734190cc49e515
- **60.30s | G2** Entity state changed: resource moved; state="moved"; refs: d9fc80513576431c99afc7a3d8612e3e
- **61.13s | G2** Entity state changed: resource moved; state="moved"; refs: af7f649b0e464ad1b32f70b473c36418
- **61.13s | G2** Entity state changed: resource moved; state="moved"; refs: 0bd59026c64b475bb3b4f97c7093ce3e
- **61.13s | G2** Entity state changed: resource moved; state="moved"; refs: 7115e33cd2dc4387954d66fdeb77d15f
- **61.72s | G2** Entity state changed: resource moved; state="moved"; refs: 629df3e1bfac44859df6d3a451ba4667
- **61.72s | G2** Entity state changed: resource moved; state="moved"; refs: 89d01214d2a54a0fb57a8f2654c6ddd3
- **62.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2dff64e5727c43b2b3969efae48a596d
- **62.29s | G2** Entity state changed: resource moved; state="moved"; refs: f4e61302e2cb45988d91669a2312d31b
- **62.29s | G2** Entity state changed: resource moved; state="moved"; refs: 0e9cb1c977f7415f8e579b96b203e97d
- **62.86s | G2** Entity state changed: objective appeared; state="appeared"; refs: 3f6638bb8b5b41c89160d03cb0f1e0d1
- **62.86s | G2** Entity state changed: objective missing; state="missing"; refs: 7874677fd1e243e5a6d9ef926ea4fa76
- **63.41s | G2** Entity state changed: resource moved; state="moved"; refs: d2b4fa611e8c419f9fb184b8662a473f
- **63.41s | G2** Entity state changed: resource moved; state="moved"; refs: 3401cbb73cd146b49a2eaba783898101
- **63.71s | G2** Entity state changed: resource moved; state="moved"; refs: db1cf15b523b41ca822c47b1c28b2282
- **63.71s | G2** Entity state changed: resource moved; state="moved"; refs: d23e91814d7a46bd87ea684d482a3c6a
- **63.71s | G2** Entity state changed: resource appeared; state="appeared"; refs: ae63b2e7cf5f4d62835d2b945ca98614
- **63.71s | G2** Entity state changed: resource moved; state="moved"; refs: e25d00940c324b0fb142c72cb12d05c6
- **63.97s | G2** Entity state changed: resource moved; state="moved"; refs: 609ddc02379f450f8a4360591eb13d6e
- **63.97s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7c4a8266f6964897b7124b8edf569e8b
- **63.97s | G2** Entity state changed: resource moved; state="moved"; refs: ae7193292f7046f8920ccb89148bfc5a
- **63.97s | G2** Entity state changed: resource moved; state="moved"; refs: d8b3eb3de65f40438799e6b4fc877338
- **63.97s | G2** Entity state changed: resource missing; state="missing"; refs: 4b73b59ce64047bca4ef908d2b1647bd
- **64.58s | G2** Entity state changed: resource moved; state="moved"; refs: 50ae29f24ac645ada17d89bb4eb07a8f
- **64.58s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e03a1fabe1b34d2e8c448c48f7955f44
- **64.58s | G2** Entity state changed: resource moved; state="moved"; refs: fde6fc4836494451a3dfaddbfdaa68a4
- **64.58s | G2** Entity state changed: resource missing; state="missing"; refs: 91f6e8e84b554e3d8c86bb20ff866569
- **64.58s | G2** Entity state changed: resource missing; state="missing"; refs: a1faa524aaf8482ebc26099ffd132a09
- **65.14s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 65.4371430069441s; refs: fa91a15abe6e4c619f0c0f152d6c6a74, b7098be9d73741f8913a6f805774833c
- **65.14s | G2** Entity state changed: resource moved; state="moved"; refs: 45998dfaddb8403bba6b82486624d8df
- **65.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8cc77f001129489bbec22cb793eacce1
- **65.14s | G2** Entity state changed: resource missing; state="missing"; refs: 8d3045b85f0642689861e3e5b035a6c5
- **65.44s | G2** Entity state changed: resource moved; state="moved"; refs: b8c714a3fcb0435fa172c13071e710ae
- **65.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 89f506536d774455b982669a0d06dc69
- **65.44s | G2** Entity state changed: resource missing; state="missing"; refs: e09211c58c2c4b69917fe6be7d570899
- **65.72s | G2** Entity state changed: resource moved; state="moved"; refs: 87e6ad6f9ad249d0ad9ca6f9f75b022d
- **65.72s | G2** Entity state changed: resource moved; state="moved"; refs: b9a3388bf8424767ae3f6f929669ca36
- **65.72s | G2** Entity state changed: resource appeared; state="appeared"; refs: d9153ea97bf3471c9417acbb2b5a171b
- **65.72s | G2** Entity state changed: resource moved; state="moved"; refs: ccd951d5cf9e4f1a997beb5b606b6055
- **66.29s | G2** Entity state changed: resource moved; state="moved"; refs: c63568d84d574bbca0419cd2431558ea
- **66.29s | G2** Entity state changed: resource moved; state="moved"; refs: c78d4f6290264b65b274aef4b7a3ad6a
- **66.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2257fbd413b44ee390e876851272ff1e
- **66.29s | G2** Entity state changed: resource missing; state="missing"; refs: 007a5231fd064c9ab672a5b009ba0104
- **66.88s | G2** Entity state changed: resource moved; state="moved"; refs: 9f631831bb12499798d5fa820a6fbd67
- **66.88s | G2** Entity state changed: resource moved; state="moved"; refs: 8c3b2273ea314c70bfbcbce039314bef
- **67.71s | G2** Entity state changed: resource moved; state="moved"; refs: 993623d3eb5e4165888ff63e3ccc800d
- **67.71s | G2** Entity state changed: resource moved; state="moved"; refs: bac01b4a51b847bf9cd875b5a4b4fc41
- **68.27s | G2** Entity state changed: objective appeared; state="appeared"; refs: 480d04ead1b54692ae8d6538e25ba287
- **68.27s | G2** Entity state changed: objective missing; state="missing"; refs: f3d27f679b5c497a9b382b1be293b3b4
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: 481c918511d84c9b892031e0c0a9d29a
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: f4b1e4ab412f4408b6553b93a4666966
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: bbb3a1bf7aaa4617a8fb6be6a09942cd
- **68.84s | G2** Entity state changed: resource moved; state="moved"; refs: d6249d6c0b8b4539a9d6b13a892ad1ab
- **68.84s | G2** Entity state changed: resource moved; state="moved"; refs: 174aedaf0d2043afbd7c1353966c437e
- **73.71s | G2** Entity state changed: player appeared; state="appeared"; refs: 7ae74cdab7f4427f9af57d091898660f
- **75.97s | G2** Entity state changed: resource moved; state="moved"; refs: f05413eb0d3e4a2f91b76f9c464f7a74
- **75.97s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3951dc1ff7934295aa33f82b997806a6
- **75.97s | G2** Entity state changed: resource appeared; state="appeared"; refs: aa87347191374902975495362b190bb2
- **75.97s | G2** Entity state changed: resource missing; state="missing"; refs: 2008049e77064dcab7496b420705a019
- **75.97s | G2** Entity state changed: resource missing; state="missing"; refs: 7157cdb7e63b426297f60b60663754d2
- **76.84s | G2** Entity state changed: resource moved; state="moved"; refs: beb74642537c41379a7cba996b032eb2
- **76.84s | G2** Entity state changed: resource moved; state="moved"; refs: 508455abf799483e998ff7b6939a90bc
- **76.84s | G2** Entity state changed: resource moved; state="moved"; refs: 657350c210264685922eaf5e74cf1738
- **77.09s | G2** Entity state changed: resource moved; state="moved"; refs: 4f641905dde3431691753b4e3ed366bd
- **77.39s | G2** Entity state changed: resource moved; state="moved"; refs: df16da7abd2c4d70ab7e94446b22ef9f
- **77.39s | G2** Entity state changed: resource moved; state="moved"; refs: b977965ed0bf4af08fe5a4c8bfa742bf
- **77.39s | G2** Entity state changed: resource moved; state="moved"; refs: ac135ae7f4c44d50a5fa3f85f8229ec8
- **77.67s | G2** Entity state changed: resource moved; state="moved"; refs: c0e260f8d2e041d8a3488c19b6c25341
- **77.67s | G2** Entity state changed: resource moved; state="moved"; refs: 0757d103cd524cf2bbb33bdd83fe3e4d
- **77.67s | G2** Entity state changed: resource moved; state="moved"; refs: 7b3dd86f98514a90aa166e1af707c5e5
- **78.27s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6f099b7d80c4440c8d892657d1928bd0
- **78.27s | G2** Entity state changed: resource moved; state="moved"; refs: 74fd6c6be560457f8481dea6a3ac9bd1
- **78.27s | G2** Entity state changed: resource missing; state="missing"; refs: c2ebca83bdc84b839923d5c1e8a927d7
- **78.85s | G2** Entity state changed: objective appeared; state="appeared"; refs: 0a9a4e917de4461789dc5b3c0a3d9666
- **78.85s | G2** Entity state changed: objective missing; state="missing"; refs: db6f435c06e14567908a536c7d295345
- **78.85s | G2** Entity state changed: resource moved; state="moved"; refs: 82aae50ae5cf42a6b915a1960fba2792
- **78.85s | G2** Entity state changed: resource moved; state="moved"; refs: d8afdfef95ba4821a5b162d0affb2f2c
- **79.71s | G2** Entity state changed: objective moved; state="moved"; refs: 9157a01713ec4df68278824c5f29cfb4
- **79.72s | G2** Entity state changed: resource moved; state="moved"; refs: 6c62944ad2054ddd8d400d9932c878ea
- **79.72s | G2** Entity state changed: resource appeared; state="appeared"; refs: a2ad014debab47babfe79550b90263ef
- **79.72s | G2** Entity state changed: resource appeared; state="appeared"; refs: 53a52a0a78644345bfbb3d4573ca1d21
- **79.72s | G2** Entity state changed: resource missing; state="missing"; refs: 52c81300037c42438e22b5938624a156
- **79.72s | G2** Entity state changed: resource missing; state="missing"; refs: fe940506544c4969955514f8f74426fd
- **79.99s | G2** Entity state changed: resource moved; state="moved"; refs: 0d99bfd53ae64802a04d9500344b6218
- **79.99s | G2** Entity state changed: resource moved; state="moved"; refs: 99ec4ee9fdfa480b96a754db5dcb07a1
- **79.99s | G2** Entity state changed: resource moved; state="moved"; refs: 90ad95b883d043079048e7be0e98085b
- **81.00s | G4** Inputs released during interruption; refs: 756babe3d05648a3ba3ce85fd52ef527

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 6 | 0 | 3 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | inappropriate | ineffective | 0.78 | associated | `5a9112b36dc84fafaee3ceb6c3e9dbef` / `gga-1:blarglike:1164` | The paired frames show the robot far from the visible stairs and no apparent upward progress toward them; the selected action is a generic control test. | 5a9112b36dc84fafaee3ceb6c3e9dbef, 4ddf773d8daf4fa58f4bed37188d48f3, gga-1:blarglike:1164, gga-1:blarglike:1168, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000001164.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000001168.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000001164.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000001168.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `a223e590d17745d9aecbc032e4e03bb5` / `gga-1:blarglike:160` | The player is visibly stationary in both retained frames in a maze with open space nearby; battery falls by one and the action yields no visible movement toward the stated objective. | a223e590d17745d9aecbc032e4e03bb5, observation gga-1:blarglike:160, observation gga-1:blarglike:164, execution 476629a2984844b7bea4bef38eca7221, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000160.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000164.jpg |
| blarglike | cpu | inappropriate | inconclusive | 0.94 | unresolved | `793a77e806f94cf9b284b14376cda1ce` / `gga-1:blarglike:268` | The pre-action frame visibly says mission success and battery is already zero, so another gameplay direction is not useful at this state. | 793a77e806f94cf9b284b14376cda1ce, observation gga-1:blarglike:268, observation gga-1:blarglike:272, execution fcc32a363bee44e8b78aa1eba0a872ff, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000268.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000272.jpg |
| blarglike | cpu | unclear | inconclusive | 0.42 | unresolved | `b40e37d3cc0147569e0ba8d090771d38` / `gga-1:blarglike:40` | The supplied pair has a mostly black screen with only a few sprites visible; player position, traversable route, and objective cannot be determined reliably. | b40e37d3cc0147569e0ba8d090771d38, dbff6cc023cd4bb5ae742d977e3275cc, e800274fbb734dd5aa36f4072d67b8a4, gga-1:blarglike:40, gga-1:blarglike:44, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000040.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000044.jpg |
| blarglike | cpu | unclear | inconclusive | 0.45 | unresolved | `ed6436c5bd9c4f90a7af644426af05bf` / `gga-1:blarglike:48` | The paired frames do not show enough of the scene to locate the player, stairs, or a safe route. | ed6436c5bd9c4f90a7af644426af05bf, ceeaf5fd4c194cd2936cdc13a998426d, gga-1:blarglike:48, gga-1:blarglike:52, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000048.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000052.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.69 | associated | `5ab38296b6224a56bf2beba07234f03b` / `gga-1:blarglike:396` | The visible stairs are down-right of the robot, while the selected action tests rightward movement; the robot appears unchanged in the post-action frame, so the pair shows no evident objective progress. | 5ab38296b6224a56bf2beba07234f03b, 3fddd4a76cf247cea7d0c370f1f7315d, gga-1:blarglike:396, gga-1:blarglike:400, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000396.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000400.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000396.jpg, episodes/20261208_2354_r01_01_blarglike_blarglike/screenshots/frame-000000400.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `169.543s`; investigation duration this resume: `246.233s`; cumulative investigation duration: `246.233s`; per-issue limit: `200s`; new calls: `3`; recorded calls: `3`; reused results: `0`; remaining budget: `1225.596s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V886-01 | incomplete | incomplete | 45.662 | 200.0 |  |
| V887-01 | complete | complete | 96.511 | 200.0 |  |
| V81-03 | incomplete | incomplete | 104.06 | 200.0 |  |

Codex reported 3 distinct issues and 3 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


