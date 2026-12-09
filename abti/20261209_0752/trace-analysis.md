# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.53", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 107.16993804089725, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b7510d8cbbef4b1cb3c04259f9ca8e64` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3dcddedb0d094902896fe2f719dce9a2` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `93eb7d0f20f84a74a156f572b8d34a92` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d12b6d115c404f70a42a9594d098b7e8` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7d3af76c202442518c7b38d0809f922b` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `67649720e6a74748a8740eaa3a8f5a11` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `482503d9a04e4e7785fd62706e8be99a` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bca25a77c9674ebf9f8a7140e20cc4d6` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3bda84942b904179bd8c30d8fa6faac2` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bc0eea1ec937459d921515094d97a1f0` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `01b66ef07d4f44dc8f2b20adcabb0852` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d47c1883cccf43d8b879fec05c11a371` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 2, "motion_identity_observations": 2, "physical_input_events": 271, "semantic_identity_observations": 0, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `73ebd8c8cd8e425e90f327c220dc3215` at `27.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f3f0dd2e63de44ffa84a69eb2b8be418` at `27.6s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0752_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.50"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 7386, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [6.381992934970185, 21.26182960101869, 32.61752236110624]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2904, "prompt_tokens": 65679, "total_tokens": 68583}}, "bytes_written": 24317755, "dropped": 0, "dropped_essential": 0, "events": 7324, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0002458819653838873, "instrumentation_overhead_s": 1.323300588876009, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 25, "saturation": 0, "serialization_s": 0.24176467105280608, "total_instrumentation_overhead_s": 1.323300588876009, "trace_bytes": 24317755, "trace_writer": {"bytes_written": 24317755, "dropped": 0, "dropped_essential": 0, "events": 7324, "flush_complete": true, "flush_duration_s": 0.0002458819653838873, "instrumentation_overhead_s": 1.323300588876009, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 25, "saturation": 0, "serialization_s": 0.24176467105280608, "total_instrumentation_overhead_s": 1.323300588876009, "trace_bytes": 24317755, "write_errors": 0, "writer_busy_s": 1.4093295610509813, "writer_terminated": true, "written": 7324}, "write_errors": 0, "writer_busy_s": 1.4093295610509813, "writer_terminated": true, "written": 7324}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.07623, "p95_s": 0.0882, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.015541934369834334, "p95_s": 0.019171478925272822, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.113403, "p95_s": 0.132, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `540674dbe11544cd810a6a91bdca6812` at `81.98923454189207s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.32212542300112545 s; successful requests 295/295; stage samples 1177.
Value: `{"recommendation_age_s": {"count": 292, "mean": 0.29369613598060973, "p95": 0.32212542300112545}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 292, "mean": 0.29369613598060973, "p95": 0.32212542300112545}, "inference_s": {"count": 295, "mean": 0.08925060570610971, "p95": 0.13890285801608115}, "preprocessing_s": {"count": 295, "mean": 0.039351115492961795, "p95": 0.0902715700212866}, "queue_s": {"count": 295, "mean": 0.04373326818853364, "p95": 0.09545733302365988}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: INSUFFICIENT_EVIDENCE
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 1, "dispatched": 0, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 292, "selected": 0, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 21.26183, "p95_s": 32.617522}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.809678240912035}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.23905723905723902, "lifecycle_s": 59.4, "observed_s": 14.199999999999998}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 14, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.809678240912035}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0752_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.523153777932748, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.012107076938264072, "provisional_before_first_decision": true, "request_id": "ae64beae11f04ed1a97f2a546c840872", "stage_timings_s": {"commit_s": 0.1274039869895205, "eligible_wait_s": 0.0008161040022969246, "inference_s": 6.381993, "request_preparation_s": 0.0002284189686179161, "route_to_request_created_s": 0.0005790980067104101, "scheduling_s": 0.010724019026383758, "validation_s": 0.0004510571015998721}, "validated_objective_delay_s": 6.521631348063238}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 88, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0752_r01_01_blarglike_blarglike", "guidance_event_id": "fefa84e42317471e8cb95b5fec78d928", "guidance_request_id": "ae64beae11f04ed1a97f2a546c840872", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0752_r01_01_blarglike_blarglike", "guidance_event_id": "744db3b8eb424dc5b9536889f2dbcaf3", "guidance_request_id": "ae64beae11f04ed1a97f2a546c840872", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0752_r01_01_blarglike_blarglike", "guidance_event_id": "1e32df7ac2334915930ebd2416c20f7c", "guidance_request_id": "ae64beae11f04ed1a97f2a546c840872", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0752_r01_01_blarglike_blarglike", "guidance_event_id": "cfccab7487bb411baf14e4e1f407c436", "guidance_request_id": "ae64beae11f04ed1a97f2a546c840872", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0752_r01_01_blarglike_blarglike", "guidance_event_id": "8bc18a1cc95f48d2bcf0fd0414eedb40", "guidance_request_id": "ae64beae11f04ed1a97f2a546c840872", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fefa84e42317471e8cb95b5fec78d928` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `744db3b8eb424dc5b9536889f2dbcaf3` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1e32df7ac2334915930ebd2416c20f7c` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cfccab7487bb411baf14e4e1f407c436` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bc18a1cc95f48d2bcf0fd0414eedb40` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ea8d2ecaa4444bc3a6adda1635e4564b` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `af59365e17d04820be49267877ff1bdf` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f5466c0a5d6d49d4b24e92049cdab032` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4a73cd939c064485a74dee8478669153` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ede6581872204a2992f9d4c2ab4fbb85` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `95c3bb54cd64463ea62892038fe8f6f7` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8f244f2f5bc64d94938c05374c346bdf` at `7.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 2/2.
Value: `{"discovery_events": 2, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 466}`

### V82-03 — Indicator temporal consistency: FAIL
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 1, "reward_events": 147}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3019ea436e934dd3b7ec1269106f0183` at `50.0s`.

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 147, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 38, "unmatched": 0}`

### V82-06 — Objective reward learning influence: PASS
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 37}`

### V82-07 — Objective reward duplicate prevention: PASS
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 37}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 652}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 1, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 110, "pairs": 0, "reward_events": 25, "score_samples": 61, "uncertain_measurements": 85}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 95, "events": 550, "malformed": 0, "scene_transitions": 0, "trial_events": 455}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 217.344 | 0.00980796055438668 / 0.012435334036126733 | 297 / 0 | 267 / 30 | 0 | 0 | 267 / 0 | 271 | 0.23912517439249242 / 0.26511207001749426 | 1 | 0 (0.0%) / 297 (100.0%) / 0 (0.0%) / 0 (0.0%) |
| Tactical LLM | 295 | 215.881 | 0.12989778291805001 / 0.21638281305786222 | 295 / 0 | 0 / 292 | 28 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 28 (9.59%) / 0 (0.0%) / 264 (90.41%) |
| Strategic LLM | 4 | 2.927 | 20.087115 / 32.617522 | 3 / 0 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 1 (25.0%) / 0 (0.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 271}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.00980796055438668 / 0.012435334036126733 | 297 / 0 | 267 / 30 | 267 / 0 | 271 | 0 (0.0%) | 297 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| Tactical LLM | 295 | 0.12989778291805001 / 0.21638281305786222 | 295 / 0 | 0 / 292 | 0 / 0 | 0 | 0 (0.0%) | 28 (9.59%) | 0 (0.0%) | 264 (90.41%) |
| Strategic LLM | 4 | 20.087115 / 32.617522 | 3 / 0 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 1 (25.0%) | 0 (0.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 297/297 | 100.0% | none |
| Tactical LLM | 28/292 | 9.6% | no attributable action-effect or objective-progress evidence (264) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (3) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 140 | 140 | 0.0 | 0 |
| 60.0–81.98973972094245 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4b0f9af0e83d4c0a9b4cc6f49ddf03c8` |
| 1.2 | 0 | 0 | 0.0 | 0 | `b8d1c413940d49f1a1481084f41c488c` |
| 2.2 | 1 | 1 | 0.0 | 1 | `495d9ad0bf4e4e37a863c41ff6cff137` |
| 3.2 | 1 | 1 | 0.0 | 0 | `fa2920cead3f4f52b22cad1da8e7fadc` |
| 4.2 | 1 | 1 | 0.0 | 0 | `45727e344fa84768bbb99d3dfc7f7723` |
| 5.2 | 1 | 1 | 0.0 | 0 | `de45671607694384bd4a2e6009fa6c28` |
| 6.2 | 1 | 1 | 0.0 | 0 | `7a6c5f105c7b4096a9262f6b7910700e` |
| 7.2 | 1 | 1 | 0.0 | 0 | `a8e5f19240a34c7c827eee60c1175c50` |
| 8.2 | 1 | 1 | 0.0 | 0 | `2e77ff29fa554a85841736beaff061a0` |
| 9.2 | 1 | 1 | 0.0 | 0 | `9838c04c803b403aa3da7543f6cba27d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `bdc4958e319942d1a62004cbcf0ecbea` |
| 11.2 | 1 | 1 | 0.0 | 0 | `2d9c5b18f9f44fb59004f57f1ed037b0` |
| 12.2 | 1 | 1 | 0.0 | 0 | `3c78aada6c5445888ee4cb6730e89163` |
| 13.2 | 0 | 1 | 0.0 | -1 | `fbdc5bb12d1d40fd8e7f0b4f4594ca1c` |
| 14.2 | 1 | 1 | 0.0 | 1 | `bf7f19e63545442a800e3ddc68994298` |
| 15.2 | 1 | 1 | 0.0 | 0 | `6dca521b6f444b41bd4091f83d547933` |
| 16.2 | 1 | 1 | 0.0 | 0 | `9bf08c5e730e45bd8509cb2a436319eb` |
| 17.2 | 1 | 1 | 0.0 | 0 | `ee5b04c9dee748cfb61c12be08b91ac9` |
| 18.2 | 1 | 1 | 0.0 | 0 | `8a3c343ec0bd409bbeca924f070ecbbb` |
| 19.2 | 1 | 1 | 0.0 | 0 | `fb0ea11fe8df4c61a693d6cb4df7c3a7` |
| 20.2 | 1 | 1 | 0.0 | 0 | `55fae797915f42699fb2376068cdcc3c` |
| 21.2 | 1 | 1 | 0.0 | 0 | `8fdc1ea21b7545b1ab27c318b4830659` |
| 22.2 | 1 | 1 | 0.0 | 0 | `1f6c21e879a246c49295d2fe69864bef` |
| 23.2 | 1 | 1 | 0.0 | 0 | `9ee55e8cb1794134b522aacfb6525a70` |
| 24.2 | 1 | 1 | 0.0 | 0 | `077727ad53a2472791b9a600b4326c03` |
| 25.4 | 0 | 1 | 0.0 | -1 | `3588ff54bb854644ae9c463b845b41c8` |
| 26.4 | 0 | 1 | 0.0 | 0 | `e014ec618a5f42dbac265283417426a0` |
| 27.4 | 1 | 1 | 0.0 | 1 | `c44fedfa806a476e8f2ea2903fc7644f` |
| 28.4 | 1 | 1 | 0.0 | 0 | `4be5dc4c14bd4d3b992e7e31c1cf6a6d` |
| 29.4 | 1 | 1 | 0.0 | 0 | `81b6390bfb324fad8999590da634858e` |
| 30.4 | 1 | 1 | 0.0 | 0 | `09634c2f167a47bb9203449f037b5a04` |
| 31.4 | 1 | 1 | 0.0 | 0 | `b4e18dd6e5904257932f13068be91dbb` |
| 32.4 | 1 | 1 | 0.0 | 0 | `6a1f1ef099934c5e84f52ce8cc66183e` |
| 33.4 | 1 | 1 | 0.0 | 0 | `b7987c0d39504739abba0df96bb35ccb` |
| 34.4 | 1 | 1 | 0.0 | 0 | `a9a9265b71694005a9ab4003adae56cb` |
| 35.4 | 1 | 1 | 0.0 | 0 | `8fddf518a1dc4511a6a287b038f82877` |
| 36.4 | 1 | 1 | 0.0 | 0 | `5fa39774a12d4b7eb542a64c41167774` |
| 37.4 | 0 | 1 | 0.0 | -1 | `9f5cc2674c00433588a3bc84ba2f8fb3` |
| 38.4 | 0 | 1 | 0.0 | 0 | `e885cc12a9e040ab84262508a8f46a90` |
| 39.4 | 1 | 1 | 0.0 | 1 | `fab328e7f7a04d84a20c4d7151f08a3a` |
| 40.4 | 1 | 1 | 0.0 | 0 | `fd5856b04e624502ad143e47ffbb8874` |
| 41.4 | 1 | 1 | 0.0 | 0 | `b97a23ba1dd8476db533e0f453c25d09` |
| 42.4 | 1 | 1 | 0.0 | 0 | `73770988b7b8482dade57d9972d3b048` |
| 43.4 | 1 | 1 | 0.0 | 0 | `1a1965a86943416789f9e000ff982c02` |
| 44.4 | 1 | 1 | 0.0 | 0 | `66f9fb2c4b31450d9c24a5fff0100d27` |
| 45.4 | 1 | 1 | 0.0 | 0 | `3971ef2891cb4e97a781786edd8baa3e` |
| 46.4 | 1 | 1 | 0.0 | 0 | `6124bb8937764e34a1a8d6fc4331a146` |
| 47.4 | 1 | 1 | 0.0 | 0 | `6648e167a89c4b10a883d65a54fbac63` |
| 48.4 | 1 | 1 | 0.0 | 0 | `bf15bb440803479ea5c2377ce4ba0377` |
| 49.4 | 1 | 1 | 0.0 | 0 | `39da82565b9c4986b25d877f3fe65559` |
| 50.4 | 0 | 1 | 0.0 | -1 | `4f2b15292fa940fface9e60457954aff` |
| 51.4 | 1 | 1 | 0.0 | 1 | `e224e78e9b604f1986604738d89d21cf` |
| 52.4 | 1 | 1 | 0.0 | 0 | `2ec0cc4336de43448bd40a4c467b6daf` |
| 53.4 | 1 | 1 | 0.0 | 0 | `b8ba83eed4f2411ea9baabe6cf66474b` |
| 54.4 | 1 | 1 | 0.0 | 0 | `b2a4b06d26de4e90b0c7cc7b9faa44ae` |
| 55.4 | 1 | 1 | 0.0 | 0 | `db0dbecdf0694930acc9ae8d1675f294` |
| 56.4 | 1 | 1 | 0.0 | 0 | `9df0981d75ee4c7cb332f3854b906ee1` |
| 57.4 | 1 | 1 | 0.0 | 0 | `715458dfec314dd8be0d87c487954636` |
| 58.4 | 1 | 1 | 0.0 | 0 | `dd57bdf36ad149f79d9ea37221c9fac8` |
| 59.4 | 1 | 1 | 0.0 | 0 | `a61a63a8827e497c8d2bebbcf7a67bf1` |
| 60.0 | 1 | 1 | 0.0 | 0 | `1e46174640c047c0a6f6c76940b29f34` |

### Representative erroneous and ineffective decisions

| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |
|---|---|---:|---|---|---|---|
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:32` / `b859e875c3374bc4bc73c99b1c348b98` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:d18c690bfaf54761820b4ac33537353a, learning.objective_reward:f1603c15ac7447bb802b423811f2f963, learning.objective_reward:e19cbacd438141af91116cd5663448c4, learning.objective_reward:801c69111928473d89a8225c45dab93a, learning.objective_reward:83bac29572214ddf8e8022b922bfa25a, learning.objective_reward:e0186cb16d034d42a569f07000634087, learning.objective_reward:b56f77fc13424d5298d8f3b7338eac74, learning.objective_reward:19e12514903940fc930a8ab956ea2ac3, learning.objective_reward:49e04e2682284c2ebbea5fc1fecac679, learning.objective_reward:bdf362f7a3fc4b9b9bb79a06b142f293, action.effect_observed:84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, action.effect_observed:9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, action.effect_observed:6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, action.effect_observed:1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, action.effect_observed:0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, action.effect_observed:c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:36` / `84ac1e0636f141b2b6e80eeff2b5a84b` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:d18c690bfaf54761820b4ac33537353a, learning.objective_reward:f1603c15ac7447bb802b423811f2f963, learning.objective_reward:e19cbacd438141af91116cd5663448c4, learning.objective_reward:801c69111928473d89a8225c45dab93a, learning.objective_reward:83bac29572214ddf8e8022b922bfa25a, learning.objective_reward:e0186cb16d034d42a569f07000634087, learning.objective_reward:b56f77fc13424d5298d8f3b7338eac74, learning.objective_reward:19e12514903940fc930a8ab956ea2ac3, learning.objective_reward:49e04e2682284c2ebbea5fc1fecac679, learning.objective_reward:bdf362f7a3fc4b9b9bb79a06b142f293, action.effect_observed:84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, action.effect_observed:9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, action.effect_observed:6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, action.effect_observed:1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, action.effect_observed:0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, action.effect_observed:c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:40` / `4b4e10762fe4421ea9ec3a0c9b67138f` | `action:88dec47c43791522` / `None` | learning.objective_reward:f8616baa85f14f1faadd8b5a5cfb7fd1, learning.objective_reward:7017c567d8694e91b1018c9c799b0611, learning.objective_reward:6f3fc81efdd9439a90dff434fbc6f206, learning.objective_reward:5ff30e8dcbf34dcc8b4bb07db1cc2e4f, learning.objective_reward:9ed76ca71dc740b78dac9ef1be0b3aba, learning.objective_reward:8fcbe4f7ffa7422a95da244dcfd7e7cc, learning.objective_reward:4ae562234d38410ba5e7f2d70894e282, learning.objective_reward:4b26ead1ea1446d091b07d8e7e16ad5d, learning.objective_reward:1097bc904b7c40faa7b0cb28ee18f449, learning.objective_reward:60c065e0adee4e54959b5cc9d4362894, action.effect_observed:d6b3cbe0604249bebbaf11dddb73c0f1:action-effect:0, action.effect_observed:05993ae3457f426089cb6e53284a3451:action-effect:0, action.effect_observed:fea7a521580042bcb681738a5f02719e:action-effect:0, action.effect_observed:dba20ac772724ec58dd28a2059f8769a:action-effect:0, action.effect_observed:08534f69a04c4bbb95616c89473f03d9:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:44` / `2ec75e6158a04bfca311673d747a28ee` | `action:88dec47c43791522` / `None` | learning.objective_reward:f8616baa85f14f1faadd8b5a5cfb7fd1, learning.objective_reward:7017c567d8694e91b1018c9c799b0611, learning.objective_reward:6f3fc81efdd9439a90dff434fbc6f206, learning.objective_reward:5ff30e8dcbf34dcc8b4bb07db1cc2e4f, learning.objective_reward:9ed76ca71dc740b78dac9ef1be0b3aba, learning.objective_reward:8fcbe4f7ffa7422a95da244dcfd7e7cc, learning.objective_reward:4ae562234d38410ba5e7f2d70894e282, learning.objective_reward:4b26ead1ea1446d091b07d8e7e16ad5d, learning.objective_reward:1097bc904b7c40faa7b0cb28ee18f449, learning.objective_reward:60c065e0adee4e54959b5cc9d4362894, action.effect_observed:d6b3cbe0604249bebbaf11dddb73c0f1:action-effect:0, action.effect_observed:05993ae3457f426089cb6e53284a3451:action-effect:0, action.effect_observed:fea7a521580042bcb681738a5f02719e:action-effect:0, action.effect_observed:dba20ac772724ec58dd28a2059f8769a:action-effect:0, action.effect_observed:08534f69a04c4bbb95616c89473f03d9:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:48` / `888caffce7b94c87a79ab1082960a03c` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:5332f487a67e4ec2ab40d7039424b058, learning.objective_reward:76936d83b7e54770b0aace30dfeb1281, action.effect_observed:02f9cbffa9ce42c3b351337b3222b25e:action-effect:0, action.effect_observed:d19c1102bf254ee09d737ddfa8610d38:action-effect:0, action.effect_observed:032eaccfc0664ef4825771936d87d114:action-effect:0, action.effect_observed:bed4c4c46e164059883827bbf33ea5f8:action-effect:0, action.effect_observed:647e5644880d478383c3bf24d1950925:action-effect:0, action.effect_observed:ccb9b0db6ad34f55937bb60e1f64c9c2:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:52` / `fc2b91fdcb284b3b9ebe9017f27ec529` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:5332f487a67e4ec2ab40d7039424b058, learning.objective_reward:76936d83b7e54770b0aace30dfeb1281, action.effect_observed:02f9cbffa9ce42c3b351337b3222b25e:action-effect:0, action.effect_observed:d19c1102bf254ee09d737ddfa8610d38:action-effect:0, action.effect_observed:032eaccfc0664ef4825771936d87d114:action-effect:0, action.effect_observed:bed4c4c46e164059883827bbf33ea5f8:action-effect:0, action.effect_observed:647e5644880d478383c3bf24d1950925:action-effect:0, action.effect_observed:ccb9b0db6ad34f55937bb60e1f64c9c2:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:56` / `02f9cbffa9ce42c3b351337b3222b25e` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:60` / `f5b4d0125b2148ea84ba566eb6d73c5d` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:64` / `99d61ee9ed7344dbb1ae99180f40c4ca` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:68` / `ed04331111da413688f611d959303cdf` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:72` / `0f0fd399e53d47c5ba769e308f21391f` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:76` / `73209593b79d413d82a1279d5a23476e` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:2d6ad8ef31d84e48b6f0e3264d8249bf, learning.objective_reward:8213c5e84d414bdca8d3331214bd95f5, learning.objective_reward:2557db07154c4fe7b2b3c00dc798fd55, learning.objective_reward:0fb22e8e387d41b7a2bc6e8355e9e849, learning.objective_reward:e6e9e075e37f4a7e9090dfff6ba0dfd6, learning.objective_reward:d5873ccd908f4ec18682033c78121d68, learning.objective_reward:82bb7234c36349b0b5d3a5e455f199f7, learning.objective_reward:f30fdc13c0d844acb78337bf9b8c3f30, learning.objective_reward:6c729e367f964dba8b0583b801579cc5, learning.objective_reward:dfcbbf4535a64b09b29e3f50cf60cd4a, learning.objective_reward:a96a9d5416d242f392a1fb9b3685cbd9, learning.objective_reward:9bee07360ac143e08745cf381eb9e3bb, learning.objective_reward:7ec93f10fc44499cb3447a44a632ef7b, learning.objective_reward:7db567e6e01547478b9fc16d6da184de, learning.objective_reward:7a2a7142f9b443c7b5846f3b85d21010, action.effect_observed:0b6954813baa4ea5996ffcde909f887e:action-effect:0, action.effect_observed:48ca7cdc24d445c38fdda16c7f9e25f2:action-effect:0, action.effect_observed:7a8b7cda9e6744299d658f267c4f8619:action-effect:0, action.effect_observed:6fe52c33dda3470da8ff801f0f607663:action-effect:0 |

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | f701bfce25304329bb27e536933fc6dd, 5f2f8fd948834f24adfc3d1e43d2a29e, 41254867961f4d91b96f3c7b052091c1, d28b7226469540339f9ce4873a11b715, 80a62b7387da442e821128a2971d7990 / action:0d44223ff9a2d01f | b0f6481db9584695a5e040203971b081, 04a7624ac2e64d80ae87eb8a1aa093d4, 27f233dbcae64235aa362d654201b10e, ad7de00118f142f3be23bfe4bf687b80, 26e076a3fa864ce6bdd65160de968888, f01264b4d1e34122ab21334ce7a2ecad, a04250eba0e1418eaa68591dec591853, 874f6ce51df74e33a68dddbb50af48ee, f68de1bb8477453087684aed613715c2 |
| repeated_stagnation | ineffective | 0.9 | d28b7226469540339f9ce4873a11b715, 80a62b7387da442e821128a2971d7990, 687b3fac70ec4f9f965afeb8f52cbb52, 4d792cba68404f0096d23c08ea604524, e8f65f0e9dbc453b9b143d7d3340de9e / action:0d44223ff9a2d01f, action:88dec47c43791522 | 149045993a76480897d72f5b9ded29f9, 874f6ce51df74e33a68dddbb50af48ee, f68de1bb8477453087684aed613715c2, 04330a257a414df195a9e83293a50d50, c36b33affe794254a39da7f792285e2d, 4884613b8a29450dabda3715d053520d, 619e03abf6754b848484d5edb87f1589, 07b0776715cd4b21a314d25ce60236c7, ed0fb70e69e94be4a74a7b02cae46b94 |
| repeated_stagnation | ineffective | 0.9 | d28b7226469540339f9ce4873a11b715, 80a62b7387da442e821128a2971d7990, 687b3fac70ec4f9f965afeb8f52cbb52, 4d792cba68404f0096d23c08ea604524, e8f65f0e9dbc453b9b143d7d3340de9e / action:0d44223ff9a2d01f, action:88dec47c43791522 | 78f89498ee3d4f25ab56eb243bdff736, 874f6ce51df74e33a68dddbb50af48ee, f68de1bb8477453087684aed613715c2, 04330a257a414df195a9e83293a50d50, c36b33affe794254a39da7f792285e2d, 4884613b8a29450dabda3715d053520d, 619e03abf6754b848484d5edb87f1589, 07b0776715cd4b21a314d25ce60236c7, ed0fb70e69e94be4a74a7b02cae46b94 |
| repeated_stagnation | ineffective | 0.9 | 2a79a82de32b49e585d7fd14a35dc812, f9d54a916c3c43d58cefb5720760cce6, 671c27ca688d4955a386c24203bbe69a, c3205fbc0fb2466086f8db05b26db98f, caa995b6c5bb4b72a7b0d1cc68e09a99 / action:2ddac5e22c8f2383 | cd84744c78e8401d9bd82a2aafbc6c16, b19f833a69b648848b0c1c767fbec4cf, 27c8063d35b94779be898d3a597d1c9c, 9d96eb3cc9144dcc88914eca21692d20, 41b56e4366dd48f29ba26ecc54aa60ac, 9894c6d66c0e4a7a92d2d840bdfe1978, 0af476e4557f425d90f67d046369855b, a63a9a842a8d43faa6c22b2583e6c370, 3f4bb5462ce641069a4dafd1862af9be |
| unknown | inconclusive | 0.25 | 0078115644094a78b3fb9df038698f93, 1110795293bc49b89e993420ef7960eb, 5150f4fae70e4b689036f7588168bc22, 5de1a9c042d344b8921e2e4eb07a99bc, 84166600609a4ada8087b30877ef4fdc, b71b06258944421fba6f981e0044d929, d3b48ca99bac436a9bea0147e036bb5b, dd4e944f5bdd476794dfd477e80f30e8, e14d0a495b864d97aa60397fdc755400, ee917975599b4f49853538e0441c2548, f2b5ba124fce4556b8f5569a1a93d1f9, fd461627fc034b0b831d09b7e1adab7c / action:79f5e0b637a7b713 | 52db510dbc744142945d0f6da981a0f8, 24aa331d394847b8bce169a05389ec45, 0231a2f9c40f4be38df83f6f40988572, b88de83c94a7403a9824c67a7c8457a4, cc72b1959bfb409c9113551fa964b729, e4cf2259644542c9b35d5a6c8675f47e, 1610963289b04bc4bc1ed752ea54d8b5, 847f0d2a29ae4539ba488851a5cd34fd, 76d7b60d9f164d1c9e1d8e59bce67a1f |
| unknown | inconclusive | 0.25 | 0078115644094a78b3fb9df038698f93, 1110795293bc49b89e993420ef7960eb, 5150f4fae70e4b689036f7588168bc22, 5de1a9c042d344b8921e2e4eb07a99bc, 84166600609a4ada8087b30877ef4fdc, 92d1d3f55e7b47cdb9de3fe8093b181e, b71b06258944421fba6f981e0044d929, d3b48ca99bac436a9bea0147e036bb5b, e14d0a495b864d97aa60397fdc755400, ee917975599b4f49853538e0441c2548, f2b5ba124fce4556b8f5569a1a93d1f9, fd461627fc034b0b831d09b7e1adab7c / action:79f5e0b637a7b713 | fa9b5f412e6146c3a6158a495be3e190, 24aa331d394847b8bce169a05389ec45, 0231a2f9c40f4be38df83f6f40988572, b88de83c94a7403a9824c67a7c8457a4, cc72b1959bfb409c9113551fa964b729, e4cf2259644542c9b35d5a6c8675f47e, 1610963289b04bc4bc1ed752ea54d8b5, 847f0d2a29ae4539ba488851a5cd34fd, 76d7b60d9f164d1c9e1d8e59bce67a1f |
| unknown | inconclusive | 0.25 | 0078115644094a78b3fb9df038698f93, 1110795293bc49b89e993420ef7960eb, 5150f4fae70e4b689036f7588168bc22, 5de1a9c042d344b8921e2e4eb07a99bc, 6e66ef50e3584a9a88778734540ae19d, 84166600609a4ada8087b30877ef4fdc, 92d1d3f55e7b47cdb9de3fe8093b181e, b71b06258944421fba6f981e0044d929, d3b48ca99bac436a9bea0147e036bb5b, e14d0a495b864d97aa60397fdc755400, ee917975599b4f49853538e0441c2548, fd461627fc034b0b831d09b7e1adab7c / action:79f5e0b637a7b713 | 970b7d52babc4db8870cd3170b3bd4e2, 24aa331d394847b8bce169a05389ec45, 0231a2f9c40f4be38df83f6f40988572, b88de83c94a7403a9824c67a7c8457a4, cc72b1959bfb409c9113551fa964b729, e4cf2259644542c9b35d5a6c8675f47e, 1610963289b04bc4bc1ed752ea54d8b5, 847f0d2a29ae4539ba488851a5cd34fd, 76d7b60d9f164d1c9e1d8e59bce67a1f |
| unknown | inconclusive | 0.25 | 0078115644094a78b3fb9df038698f93, 1110795293bc49b89e993420ef7960eb, 5150f4fae70e4b689036f7588168bc22, 528eaafe579a49a3b72d6be25fc73a15, 5de1a9c042d344b8921e2e4eb07a99bc, 6e66ef50e3584a9a88778734540ae19d, 92d1d3f55e7b47cdb9de3fe8093b181e, b71b06258944421fba6f981e0044d929, d3b48ca99bac436a9bea0147e036bb5b, e14d0a495b864d97aa60397fdc755400, ee917975599b4f49853538e0441c2548, fd461627fc034b0b831d09b7e1adab7c / action:79f5e0b637a7b713 | abe908a419ab4f489ededdbad8b28e37, 24aa331d394847b8bce169a05389ec45, 0231a2f9c40f4be38df83f6f40988572, b88de83c94a7403a9824c67a7c8457a4, cc72b1959bfb409c9113551fa964b729, e4cf2259644542c9b35d5a6c8675f47e, 1610963289b04bc4bc1ed752ea54d8b5, 255e5014d5d34bc49cba4cb97c7cef38, 15cd9af5723448aaa505ebcf94d0f2ad |
| unknown | inconclusive | 0.25 | 0078115644094a78b3fb9df038698f93, 018ec062bd2a409aad7d20110203a0ca, 5150f4fae70e4b689036f7588168bc22, 528eaafe579a49a3b72d6be25fc73a15, 5de1a9c042d344b8921e2e4eb07a99bc, 6e66ef50e3584a9a88778734540ae19d, 92d1d3f55e7b47cdb9de3fe8093b181e, b71b06258944421fba6f981e0044d929, d3b48ca99bac436a9bea0147e036bb5b, e14d0a495b864d97aa60397fdc755400, ee917975599b4f49853538e0441c2548, fd461627fc034b0b831d09b7e1adab7c / action:79f5e0b637a7b713 | 0a67c7fcddfc45979d76abdc07f1f3f5, 24aa331d394847b8bce169a05389ec45, 0231a2f9c40f4be38df83f6f40988572, f69b9a88a14a4f2a89a2eac16078b34c, a049bdec3aff403baf37d5fc6c671e56, e4cf2259644542c9b35d5a6c8675f47e, 1610963289b04bc4bc1ed752ea54d8b5, 255e5014d5d34bc49cba4cb97c7cef38, 15cd9af5723448aaa505ebcf94d0f2ad |
| repeated_stagnation | ineffective | 0.9 | caa995b6c5bb4b72a7b0d1cc68e09a99, f2b5ba124fce4556b8f5569a1a93d1f9, 84166600609a4ada8087b30877ef4fdc, 1110795293bc49b89e993420ef7960eb, fd461627fc034b0b831d09b7e1adab7c / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | 46f81821b78e4118aa280fc97c37d50f, a54249ceda804dc98f7f31eb0ad560a5, 786e008c2e3b4ef6b3141308db389ab8, 544b247d58824e75948bedcbda0d30bd, 09acca654e874062ba81a8d8b7c9388e, 744706fc842c46eca14cf9d971b2f671, 1a594df771b1470fb4ebe59967a0cf17, b88de83c94a7403a9824c67a7c8457a4, cc72b1959bfb409c9113551fa964b729 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `78ea3e8f50a941cab5162fe46c3f29f6` / `gga-1:blarglike:76` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `bef167a6cdd04dcbbfcfd693e6e87870` / `gga-1:blarglike:424` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `9a1d5d79251b4c1aadf93058d2f10f02` / `gga-1:blarglike:444` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `46806f547f634eb3898982ca3be4ceb0` / `gga-1:blarglike:472` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `77205c8cc83c4f4ea03e133677771c84` / `gga-1:blarglike:504` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `ef77b5afe5ae447ebc4aa9bfe1f811cc` / `gga-1:blarglike:516` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `85d95ee5bf104b48a7063f03efeb0999` / `gga-1:blarglike:652` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `48770311a0114b8599fdd652a2baaf2f` / `gga-1:blarglike:656` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `09ac6dd2d1e849de904ec7aea781da6d` / `gga-1:blarglike:660` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `3f75e6fcfd5c4bd1aaa0f59a56e44ece` / `gga-1:blarglike:664` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `24afb7c45c29407f9dc8aa79fb8255b2` / `gga-1:blarglike:668` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `c11da7942de142a6835c8fc61c87565f` / `gga-1:blarglike:792` | d18c690bfaf54761820b4ac33537353a, f1603c15ac7447bb802b423811f2f963, e19cbacd438141af91116cd5663448c4, 801c69111928473d89a8225c45dab93a, 83bac29572214ddf8e8022b922bfa25a, e0186cb16d034d42a569f07000634087, b56f77fc13424d5298d8f3b7338eac74, 19e12514903940fc930a8ab956ea2ac3, 49e04e2682284c2ebbea5fc1fecac679, bdf362f7a3fc4b9b9bb79a06b142f293, 84ac1e0636f141b2b6e80eeff2b5a84b:action-effect:0, 9d13e24203ff4ac3adf3bd80b0214bfe:action-effect:0, 6369c535ff2d4857b1bb3133d947e1f7:action-effect:0, 1ee894e5fcf74d78bf56821c0669be0a:action-effect:0, 0d3f71810ee940b7b40225db9e4cfa0f:action-effect:0, c2ef65d56c2a4783957461379ae245c4:action-effect:0 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 110 | trace_explicit_signal | b4bf0844399e43ff9f5e281f581c4394, 7ed760928ea34940a9a8bbf7093dda91, 5632705db95e4060b099ee91438bddc5, 3b99fe49625c411a80cdec9085a1de15, 9bb803b27b3d444bbd3fc6cce5f5778d, ea00adab61db4842b860eafec572674b, 4233e1fec2f94284b4ee3435b856c55c, 1fff2cc80cc44d61a9ea353bb0c615db |
| stale_guidance | 1 | trace_explicit_signal | 540674dbe11544cd810a6a91bdca6812 |

### Component failure categories

- **CPU:** ineffective_decision=297
- **Tactical LLM:** ineffective_decision=28, insufficient_outcome_evidence=264
- **Strategic LLM:** ineffective_decision=1, insufficient_outcome_evidence=3

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 9 | 9 | 5 | objective_model_unavailable=1, another_strategic_request_selected=2 | 381 / 466 | 255 | 105 / 0 | 13 | 40 | 38 / 147 | 37 | complete | no_compatible_confirmed_baseline=21, unchanged_within_tolerance=255, lifecycle_epoch_or_applicability_changed=28, lifecycle_state_not_applicable:success=77, lifecycle_epoch_changed=13, lifecycle_state_not_applicable:uncertain=181, extraction unavailable or outside expected range=170, repeat_observation_required=43, change_met_confidence_or_repeat_threshold=62, lifecycle_state_not_applicable:active=47, explicit_event_value_seen_without_applicable_absence_baseline=1 | b66f4e02d9e840308d6fef167f91dc53, 42d95939561d4a20a03382ff0c220e61, df13262fb68f48929c79a6488c32e38f, f8272db06ae541d1bdd517df4b883326, 9d4e8fd01d5e4cac93d2f25fe5acd37c, 0fd5991a540f4fd1af540b90bdbd72bc, ca779bbf47e447fea365f19e44ba75c0, 29ab06fcf384403c9882986a1f1f3b98 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 196 | 6 | 71 | available (106) | no_positive_active_gameplay_evidence=101, two_frame_activity_or_title_transition_confirmation_not_reached=101, no_confirmed_post_dispatch_gameplay_input_interval=97, feature_frame_not_fresh_valid_or_same_episode_scene=76, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 86 | 0 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: not_sampled_within_assessment_budget=85.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0752_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 9d19d595b414421caed27433d3f90e06
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; repeated 8 times through 1.8s; refs: 87a25a0ff325425b99ace37b9fd24c97, 0e0af28b1d634e7db21ea5f6c9cc521d, 34e896ec61ca429ab53fdf30931a9f63, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 1663a6f2667043d6b2529b799007e1c9
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 48.2s; refs: b66f4e02d9e840308d6fef167f91dc53, df13262fb68f48929c79a6488c32e38f, ca779bbf47e447fea365f19e44ba75c0, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=appropriate; refs: 9a66a868513a479281885d92015160d8
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: b7510d8cbbef4b1cb3c04259f9ca8e64
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: 0c5e67c9ee404b39aa4bdab4cb5090e7, 3a667d8727b34f36a81d692890924370
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 48cccd285d264c608a3e1aff63f06b49
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 487f8f18541d424cbce2214fa57fbf8d, 4cf0f4c40d9041119ac6b2bbf1512abf, 0c9c752e550b4fb5b19b6ae77d3c8d8a
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 4eb3db0fd7374a019354f669aea9dafe, 78b832db1cdd41088e63fc813af12750, a9b00e3ffd02475ca9a802c620de6f96, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3dcddedb0d094902896fe2f719dce9a2
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 93eb7d0f20f84a74a156f572b8d34a92
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: ac01c6c6c25a4e98af3970c4fa2a7575
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 31a598498fde4d37af6b9ad3a001f220
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d12b6d115c404f70a42a9594d098b7e8
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: d030a7d6d6884daba95fe9410fe6eb7d
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: 5b23271eb04247e4b8f3aedcd9a82e7e
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: d77ba06f5a2443158c6411596f695ebf
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7d3af76c202442518c7b38d0809f922b
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 90f0a716b8734aaeb8a8a11982d78a6a
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 26a456fe51e8430fa7d3579e43e4ea45
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67649720e6a74748a8740eaa3a8f5a11
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: a128f467ba9f42b092d59aa0c869e76c
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: b859e875c3374bc4bc73c99b1c348b98, 84ac1e0636f141b2b6e80eeff2b5a84b
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 4eb7d6b14a224a2ca255e97669001802
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 482503d9a04e4e7785fd62706e8be99a
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: aa5575dd2b134ab2808cf58cecdf8e36
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 8756bdb2bb2c4fbd908b1f1c78a9c3e1
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bca25a77c9674ebf9f8a7140e20cc4d6
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 723a173ac35649c382dcb3a9e4a4941e, 202e059653bb438f928783d4f3455fcf
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: cff1ccd7cd8f477aa9cef14b7d7ee4a9
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 27301e72b96e474687da1075888ca6b1, 8fc3da29ecfb46cd80d0f844f0852b09, 4f63046c618c435ab279ef2f570e9f8d, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 4b4e10762fe4421ea9ec3a0c9b67138f, 2ec75e6158a04bfca311673d747a28ee
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 0a683300f6d1454187cc31f622754469
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 3bda84942b904179bd8c30d8fa6faac2
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 826d429482a24a04bf33e8d425b29d09
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 8dcbcdf461c74a8d821fde1faaea3725
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:241, identity=0.12, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:241"; player_identity_confidence=0.12; entities=[]; refs: bc0eea1ec937459d921515094d97a1f0
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 54255fdd3bce415cae42122f49e038c3, 3223177b21764d2eadae7037179a8fef
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 87e6ef2293db46f0a5c92fae5fab107e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 888caffce7b94c87a79ab1082960a03c, fc2b91fdcb284b3b9ebe9017f27ec529
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 664f7ed078c745e5a4b5c0cb85616533
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 01b66ef07d4f44dc8f2b20adcabb0852
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 147e0a9b2d674a78af214d7f9bc13be2
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 062cf48b0eac4415bd4e95516b7c7c01
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: d47c1883cccf43d8b879fec05c11a371
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 5f7693e72192439c9e5932ef557bf0c7, 15b43a10172f4e479613128940759402
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: b9e03c9032464fc98989cce0b8582d1c
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 45b7a20af8d046f1a9d42b3d741923f2
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 02f9cbffa9ce42c3b351337b3222b25e, f5b4d0125b2148ea84ba566eb6d73c5d, 99d61ee9ed7344dbb1ae99180f40c4ca, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 0b1a8e8d6b17491b8df65ea06958f7e6
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f4a630dc96ec44929f4b9f70de48b28d
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 201ecf68e1b9477b85d6fc0f16987cbf
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: c3ec1da16c7b41b2b0ab9b2731a4a48c, 33c303e73ee341a9b57d9b6f2695c154, 8f8eba6eb5d34974af12d041ef46a9be, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 062d2e4d85aa4583a66df6ad2e438691
- **3.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 01201578b13b428ebd2f1f30463eb76b
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 4af0a7bb516c40819f7220b0b988b68d, 1f66d1f10e4a46559f0d79f64ec14185, 8c5c00c223ce495f8474b3014e226757, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 5.2s; refs: 6e470526b2f1469fbba94ef1c211b1fc, c1352b1a0d28480e8f01295da78015a7, bb0d5ea49e504f4ebd7a779c23583034, +3 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: b657da3db05b4e759c047403cdf8f464
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.33, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.33; entities=[]; refs: b8ad882dad314b3eaaad2764d62f1f42
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: b666d974b72d4d218eff8460acf02190
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.33, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.33; entities=[]; refs: b3552f33a0c9464cbce0a0a17fc390de
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: cacaad39d5e6428897a82b638b561d6b
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 91165611135d42c1a9377a6d53b20f41
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 32638ca755584f31a267a567fa556913
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 79023af2222241b0abe80adb1729fdad
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: ababda07b6134ca2be7d091cd30ae71a
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 831b6a9013c94a20b0fc12134535ac8c
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 4c3a4d69d93d4ad0aab45666686db636
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 1fe1451a6f82426497e9d86eee77104e
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 8153f4a1090c455c95b26c5802fd83d6
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: f63dc92bc9f54a58b66ae89f5cee35e9
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: ce1f68dd73cc446197bbc7264863ceb2
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 8fb1d44d4f3a4d30bcb74c79de7a92af
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: edebdb3749ea4e80a3c355a7141bd7de
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: f1281872e4aa4460ae85032072ff7c9b
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 99148cea44d6481d910aee802c98d731
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: d62fe1e6fee3452685ddaca75ccfec15
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 1417103abec94892b67edf12b0191eab
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 1664bc5d85a344759251307a94a87a64
- **5.40s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:108; reason="verified_lifecycle_transition_completed_entry_objective"; refs: bc9781f5614b401d990c1c944f291111
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowUp"; refs: ac4ca19b23f04f98b671632aa3b0484e
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 818f26bc8b3c4b789c4fcf4bbd64d8ee
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 8.2s; refs: 1cb9d86f51a24e3598d55f1845e1e793, 6cab0d4140964b5faadfbf1402a2b12f, df306feff9db4cc088a56212c2ab6194, +11 trace refs
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 35927bca03a7460e93521bf1e541dcf8
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 56111e2bda4e4f54abccff22a387b035
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: ced7d063fa154839b21552108bace75d
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: ab67cd90f6ef43c38dbdb7121e234a5a
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: d1e57aedeec54e9aba9d0e78d6a045ed
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: ebd17ae6fcf2441182710fa11428fca0
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 817a844c154c430a89a460788f73772a
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 41bebfcabf9a49ec92b0a3d58ebee2b1
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 5356e1885a9443848210b697174cf9bb
- **6.81s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the stairs down before the battery runs out; score is fl; obs=gga-1:blarglike:8; reason="The game is at its start prompt, so beginning the run is the most useful immediate objective before pursuing the docume; refs: efb05e6947804da8b1f3cb97119299c9
- **6.81s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the stairs down before the battery runs out; score is floor number multiplied ; obs=gga-1:blarglike:8; refs: 35d4698d915349c3861ff03eb15337ab
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: bd746028a7cf47dc97d83013feb01f68
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 4dbc9040c97f4eb09c1b074042d75f50
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 8399bc31a8604819b9928bd9d3b6ebca
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 08fab057fb3a488e99b8927063fe91e6
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 97e6970362ba48a1a82b18f142d0c663
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 8fd7e4d3664f4fd5b4fd989ca479917b
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: cc1b8d8c0654408885e1c3bcae495e4e
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 9e63ff2f310844ce98d6b6fc12e4419d
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 9930c1dadb23469bb85305fd1fce7244
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 969856909a414b85ab4a64c8f2a0e1a7
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: a502152a10fb4f49841c121e1ee3c77c
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: e44086a2ceed478db6fcc02be4eb0123, 097831c5afe74299bb7b2b609da7bb4b
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 1dc1f626a9ea409193a854e2760b264d
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: fe3e9aefa9a54e5a81620315a740f6e8
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 53 times through 18.8s; refs: c0cfac0122b14c2db6904e5cd6f0619f, 34c5cd024aac46e098b52bff16a42f0b, e75a94ed68c041dd9df19b7f72d2170a, +50 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: acd8bd569c154687b3ba1ae24a7b0efd
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 12.2s; refs: c5c5a296addd4905b658ae59d3ee2aca, 378340d4f5b149f4901eae8980742622, 29c01962114742ca9066b31b92a7888f, +17 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 21d1334c387e4becaf568f71700253f5
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7cdbe919155c411b8d54133318505534
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 989e14b09bd24aa089559f042c343041
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowDown"; repeated 52 times through 18.8s; refs: 13bb50dcb64641dc8aee0279c3338627, 7f6b766d2bb2447eb3ac0e7ff615f501, 5b19d8c3b38343388f53375a3c1794df, +49 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 4cd7a253b8d84b74a5c3098636e5b8d4
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 705bb075cb73472ba8710d462e4627c6
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: e66b7f1aa6244225ab795acf8b68918c
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 85ef584e48804429be73fb3ab55e6bcc
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: ccaef4f28c9942469c172f396e9c4c54
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 34e5c927f6c4414d807e374b43fd0dc9
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d81b0750f3b94d02aeebbbba5c94c507
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 16d43fd7a24c4deabafeb1eb058ac005
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 0a530f05c3214e3db6697ab54af974f5
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 8428516012944009bb37d8827924a2ab
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 7f84e8572076487a97d37b2fd3e2edc8
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 753b3af955dc4aedb046877088ade937
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: f3189848d2aa4df59dcbf98437e9eaaa
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 29f9d04fc47648c3bf18620b72b74607
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 5144f646460040abb91c4d2322153a9b
- **10.79s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 257 times through 81.00798430491704s; refs: 89b90de574e044cda09888ab5b9d35c3, a951d5859179422ca648f80991984e4f, 59e086dc348145dc8abc1861b6fed4f4, +254 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 2be7d2c7debd4ceea8ca016d6a992142
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 9e79ba8a61394228b6690d9fb75a3beb
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: de0a2b1e600043d1a52ef4c26f353e68
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 97bdc3417cd94186a3b2550bcdb13fea
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 0de99134dad347bd9ad70bcce27e8b02
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 04e85b55dc1e42c7a85ba4f37741e0bb
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 546065169ed74d34a52ceaa98b534ea9
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 5d4b056b06754062af9f5ef498ccdea9
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 2daf1b412eb14e8ba088d8ba7f29bf82
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: cb5258f7f245422b8371628327b5df89
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: a9074db6f6e6438d8f104cf7d1dc4a94
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 891b1ff061f740fc944f933389bc1cce
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: b889b1c272eb4759b4688f5f650bd0d6
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 0d839c5f18db476aa372c7262fade6dd
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 5cee63e9efff45ff90a101de11ca8875
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: b0ab5d56f99049c79584ab1efe205e29
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bed176337862453c8220bf2909484183
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: 63c08be9d3d94c4db8199b26bea73c6e
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 13.4s; refs: 0ddd2c5cc2064dafaebb34232ccd9b79, 64ef7986cb9e4d3587f43c1d6063b19f, 93af2182678241999b5fa8f33b940049, +2 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 49db862de90d48e78d4ff3244165b942
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 878d0ac366f74feb8b1e42ac7ed0c33b
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: e15275ed65954c07b0124507f1d7373a
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 7274d9c782014987909ef8250cf1cb60
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: e08e06b605bb41198b0433e9cc7ea67c
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: a1752aa3069c4fd392085ade135be2e8
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 99f83980f95b43b0b9531f5e613996ca
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: d5337e3c54ec4185bb11f9e0f467c880
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: ec9b4d313d784d05b6e56f73165a87c1
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 2e482190d8ec427eb7b04feeed7471c3
- **13.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: fc071c3209a246c0a2e4a7907698f48c
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: 6679140b07f84686b8c00373e1fe9b14
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: da617a46add84fa19c5aa9e652a150a0
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3671, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:3671"; player_identity_confidence=0.16; entities=[]; refs: 06c6f3f829fb4166b45c46445332dc4a
- **13.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:272; state="uncertain"; refs: db8cfb5fa0294344830cdfb439f3b4bd
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 18.8s; refs: 5578615313644950861bee5401fd7634, 9d13e24203ff4ac3adf3bd80b0214bfe, 6369c535ff2d4857b1bb3133d947e1f7, +24 trace refs
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 4b5063af8faf4eadac225bae26de8f8c
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: d588dc2f3944469dad50a4d32595c716
- **13.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: af8b86f761b744399217aac40c5d260c
- **13.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: 90cd0e62d0cd4d4ab275a45efdb3bece
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: 090e075be7374127997a79f23ddc1742
- **13.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3708, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:276; player_track_id="cpu-provisional:gga-1:blarglike:3708"; player_identity_confidence=0.16; entities=[]; refs: de1385cc2d764bb5a76dba1ac5b8729c
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: 27e3c963bca246b6b995c7416b97e767
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: c5fa2add5fce48cb878b7f5d77d57cac
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2fbdb8b5f51d41998f29e0dcfc2f938b
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 0f03cd337f964ef895575f3c493ac4ed
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 8fa068b7d3e94e1c86688547364a02a2
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3834, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:3834"; player_identity_confidence=0.0; entities=[]; refs: 41642d9b11d643f68e558375b7de38ce
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 4b2ee6daa29f4eea99aacb74901be3a3
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: edeef7ce057b495f80646637e1099df8
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3862, identity=0.35, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:3862"; player_identity_confidence=0.35; entities=[]; refs: 3909d6c8f9d445e98cb507bed0bad702
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: b310be88e5d74609a95bfb7a416f623e
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 1fa0452e9cbf4560a3917d17772812c9
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3862, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:3862"; player_identity_confidence=0.35; entities=[]; refs: 52e72aed317745b0a06256a8a0e516f5
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 9b3435a2469840138b1d6f3e32e75db2
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 511ece253a9743b6887aee968b7c37c1
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3952, identity=0.30, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:3952"; player_identity_confidence=0.3; entities=[]; refs: 91549efc0dfa410680e24114695f9b6e
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; repeated 9 times through 16.6s; refs: 2171bfacfd574bbda83e058dcd402b8e, ff67f31da7d742dd8cdc0a82eb12f77b, 203a22437c3c42aa8f170f30f831b865, +6 trace refs
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 223677cbb25149c389299c8f8572c1e9
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3952, identity=0.38, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:3952"; player_identity_confidence=0.38; entities=[]; refs: d66974617ddb4de9bae13933f94001cf
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: a5cb0ca190284a19b29e95e68504d517
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3896, identity=0.25, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:3896"; player_identity_confidence=0.25; entities=[]; refs: 1a5fbfb6d9f14411b73a4ff18db80192
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: aa06a85b6c1943f6bf263ddd4cd0a62d
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4089, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:4089"; player_identity_confidence=0.32; entities=[]; refs: b08335487ab840d9a35ce00e17af23ef
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 8a4d7593281547f990cd1571a92fa106
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4089, identity=0.32, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:4089"; player_identity_confidence=0.32; entities=[]; refs: f0bdac64c85b4fddba3ad6d4060432ed
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 196d571774c344d0b01ef60487011294
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3780, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:3780"; player_identity_confidence=0.19; entities=[]; refs: 733fc786a42d4142bf47fdca0f53df83
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: f5ded88d19484f218df90a703093e605
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4267, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4267"; player_identity_confidence=0.19; entities=[]; refs: 8c6ef93f50744c3a9daa80bd008583ab
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 72db798a8ac54b808940a8735acdf0aa
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4327, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4327"; player_identity_confidence=0.19; entities=[]; refs: 3c282ba470d14341b0f3d16f02c6addf
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 9f814b4bb036413ca8c4fd5c80cf8085
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3780, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:3780"; player_identity_confidence=0.19; entities=[]; refs: 410785b9951c4a0eaa2feb9b48d558dd
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 2fed7701db634e8aba81af1f4ab7fdf7
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4444, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4444"; player_identity_confidence=0.19; entities=[]; refs: 37644230edc94c23949cd2776e805faa
- **16.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:336; state="active"; refs: 6b4af653c3ec40deb7e823151215f00a
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 06a2894d923147a3a9d56d3ee1c67326
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4503, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4503"; player_identity_confidence=0.19; entities=[]; refs: 4f6602f0c03b408986d050067ad59d48
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: ab66c55eae9840939813744933489ebb
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4563, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4563"; player_identity_confidence=0.19; entities=[]; refs: 92572f1bdc284538ae5d1aceffc665f4
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: cea33d4d303743fdac1ba80949c39e56
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4621, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4621"; player_identity_confidence=0.19; entities=[]; refs: d7b95d1baa6f499592da125d8fa08cc8
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 9d94c77bada7407d8d078dc2c40e70de
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3780, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:3780"; player_identity_confidence=0.19; entities=[]; refs: 5f6dbd47e03c4fce9a8dda04df3593a1
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 3c256c6d4f414685ab4237950565f064
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4739, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4739"; player_identity_confidence=0.19; entities=[]; refs: f0f4f91f7670488582066f0d0fb3be3f
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 03dcfa30448b4aa788f89796885cf7ce
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4799, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4799"; player_identity_confidence=0.19; entities=[]; refs: f256988172a2409aa272c91bb4894a8a
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 0bb7eb0903d94843ad35d7e60a586d2c
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4860, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4860"; player_identity_confidence=0.19; entities=[]; refs: 061d723ce34245a0937f646cd371268a
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: cdbdebadc46449b78fa2af1026861836
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4919, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4919"; player_identity_confidence=0.19; entities=[]; refs: 50a44533b0f6489d994ed78c274fc481
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 98bb6371cd87483b915eec1e0a3a1458
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4980, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4980"; player_identity_confidence=0.19; entities=[]; refs: 155f3561c8304ac18c264280dbc2ffb4
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 7c108e86cf7842aeacab0d1996b83b06
- **18.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5040, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_track_id="cpu-provisional:gga-1:blarglike:5040"; player_identity_confidence=0.19; entities=[]; refs: 9a031364b5a7431794fa890bf5930d7c
- **18.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:376; repeated 2 times through 20.8s; refs: 51a6198d58f04b05b65ea3bd1cc80f1d, ab287238e7de4d04926061954d5abb2a
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 683891e14c7348a0bf379ed51987f7e1
- **18.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5100, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_track_id="cpu-provisional:gga-1:blarglike:5100"; player_identity_confidence=0.19; entities=[]; refs: eca6cd2a86a448cb9df9f068d8b31bcc
- **19.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:380; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 11 times through 21.0s; refs: 5933832edb8d48bc9935a6aacbbca00f, c81b99c2f9aa493a9642c927978b6280, 80f52554d5924702b46d2ba8b3890f57, +8 trace refs
- **19.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:380; expected_effect="produce the documented effect of ArrowDown"; refs: 78b9360063274278a30efe8f2987c45e
- **19.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:380; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 24.6s; refs: 9be920ab540a42d489298d66485c685f, da6f78169a544aa1bab7f6293f014280, e7c979c796ba405fa460671f1032319d, +25 trace refs
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 808b705d5f3b4f0a8dd4743632a4746a
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5160, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:5160"; player_identity_confidence=0.19; entities=[]; refs: 954469b4bc764b2aa3e5deb3ad458c6e
- **19.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 30ddfdb342304f908781d5da46afa8bd
- **19.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:384; expected_effect="produce the documented effect of ArrowRight"; repeated 19 times through 22.8s; refs: e3c0a3d646e2409aa00181dda0618f84, 1c8e9dcc031c4a51934b1708783e617b, 256d549dbe24456099f8395c76d1a0f7, +16 trace refs
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 37949104696343849c2eaeb133d55dd3
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5220, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:5220"; player_identity_confidence=0.19; entities=[]; refs: 37648a5e14c64ac296603c278c6977e7
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: ce03595cbd924106b417fd8e5298623c
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5278, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:5278"; player_identity_confidence=0.19; entities=[]; refs: 26bf5145d6c445ceb6cc5b196af45704
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 98326bb027d44f22b7a46a94fbf7fae4
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5340, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:5340"; player_identity_confidence=0.19; entities=[]; refs: 456f92853a18425b9d6c8adb0c2607cd
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 6f89e4d21c4548319f7fb13ca92daf90
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5402, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:5402"; player_identity_confidence=0.19; entities=[]; refs: 729b7ecb269d459c91e756b51c467168
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 8cd8eb8c25e9400ba1791187c8519bdd
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5461, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:5461"; player_identity_confidence=0.19; entities=[]; refs: ab9a8227ec2145579652db32928be6f9
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: b813bedabe64491d85e4b112d22dd448
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5519, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:5519"; player_identity_confidence=0.19; entities=[]; refs: ec6fd3ca9a964d01959885c4480b32d2
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 080eb270ffeb48939f3b2b910a28642c
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5581, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:5581"; player_identity_confidence=0.19; entities=[]; refs: 643013db58fc4670b59cf0eba1c3319f
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 4eb487a2db0a4cbebd855984e26111e6
- **20.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5639, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="cpu-provisional:gga-1:blarglike:5639"; player_identity_confidence=0.19; entities=[]; refs: 82fba07abbf6420883606fee50a63908
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 0527c869598b44aa947f6a858948ffdc
- **20.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5697, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_track_id="cpu-provisional:gga-1:blarglike:5697"; player_identity_confidence=0.19; entities=[]; refs: ec029dfaeb0c41cda34c32b727b26c29
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 7b603e790be249ebaecc7aa2f00c25ae
- **21.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5757, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_track_id="cpu-provisional:gga-1:blarglike:5757"; player_identity_confidence=0.19; entities=[]; refs: c9c880ac4cbe4f378469662d6078bb42
- **21.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:424; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 9273fd1b0da8484ca96f0ce2abaf675c
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 252b5841eaa54890a12408670b172f55
- **21.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5816, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="cpu-provisional:gga-1:blarglike:5816"; player_identity_confidence=0.19; entities=[]; refs: 04d61d4f6b8b44849bea376315c4962d
- **21.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:428; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 22.0s; refs: 2ad6ed1b79af4dfab35d3d8dd6ee392c, 5f2e17ec4a284f6b84a7752ff51bae12, 77f067aa184f4d40beb61844249f0840, +1 trace refs
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 35506aff8f1b43989e09a889a81dc401
- **21.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5875, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_track_id="cpu-provisional:gga-1:blarglike:5875"; player_identity_confidence=0.19; entities=[]; refs: c680cf86d853437aabcaaecd08b68a26
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: c89ca59c9c3d48c68f2378b180b54219
- **21.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5932, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_track_id="cpu-provisional:gga-1:blarglike:5932"; player_identity_confidence=0.19; entities=[]; refs: 25ea64f5e91b41178e6d047200809576
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: cf891d3c7b8647c2b7702c72b4aee3ba
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:5993, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:5993"; player_identity_confidence=0.19; entities=[]; refs: 7bf567ba9ac74aa4b857335df27cffd8
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 9ece0bd03e9d4bf797fa842c4f4a5d8a
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6051, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:6051"; player_identity_confidence=0.19; entities=[]; refs: 35dd1070b90840caba4376e8389961a3
- **22.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:444; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: df43d9b02f9b4b788952a3c64aef298c
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: b5ebed328b23445d92ebb42243f1d5f1
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6113, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:6113"; player_identity_confidence=0.19; entities=[]; refs: 141173fe835047e8b324d890bd399313
- **22.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:448; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 11 times through 24.6s; refs: e9114e4e485e45e293b3aa1e49d7f335, c3db728960b34b24a7cf3f13cdc38ebe, a713e992a3114c39901ce0aeff17d8f8, +8 trace refs
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 23c2266778e14e1f8b41c19cae3c5f78
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6173, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:6173"; player_identity_confidence=0.19; entities=[]; refs: 3639c5ccdb5a43e992bdfbee859e491f
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: da8d04bc71e04110ba9f84c29b9057d1
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6234, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:6234"; player_identity_confidence=0.19; entities=[]; refs: 76bb88307c9a4557ab44df654b9068f8
- **22.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:456; refs: 87bfc4de299d4768bac182e149cc78e8
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: f97899a85bf341f682253bcadd6e08d7
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6294, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:6294"; player_identity_confidence=0.19; entities=[]; refs: c04268ce5ac34fae9d7f925f1a700837
- **23.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:460; expected_effect="produce the documented effect of ArrowRight"; refs: 9d18426ac8474cd9a0a4d8775617bb1d
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 5b6e6db9c05944e29264a26c8a0b8cf5
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6352, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:6352"; player_identity_confidence=0.19; entities=[]; refs: 3e62e88bad9042778a75db2b5ab64d7c
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: 766cce81d1094aa39e1c63a3bac87881
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6412, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:6412"; player_identity_confidence=0.19; entities=[]; refs: d5cb558350b742e09e30a1f2b54be117
- **23.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:468; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 24.2s; refs: 88306c45c9ee473e9a676021f0f9f481, 1655b19415a64d06b09ea0bad1ed4910, 37c8b14fb3d1479693f04adc97e1a559
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 48580b998d05413ba858af04beb9e99c
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6471, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:6471"; player_identity_confidence=0.19; entities=[]; refs: bd7a940a2ade4d35b598888a3b0676e6
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: 118f96d9b4024b9db58733e5aa0f8660
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6532, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:6532"; player_identity_confidence=0.19; entities=[]; refs: 0d7bf7589a014857bbfdfd1ad600f10b
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: bb9538b0b23c4183ae3959b1b8fe75e2
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6591, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:6591"; player_identity_confidence=0.19; entities=[]; refs: a40d5c6ad45d4690836f895b458001d1
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 0370da8019dc4be5bbd717e0efd91612
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6652, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:6652"; player_identity_confidence=0.19; entities=[]; refs: d23c3f011cc546e89f0a13afd38182c6
- **24.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:484; refs: eb14584dd2a344d78b62246d76f43631
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6711, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:6711"; player_identity_confidence=0.19; entities=[]; refs: 097370e680104f4b8d9fd6de11d47549
- **24.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:484; valid=true; value=0.0; refs: 29ab06fcf384403c9882986a1f1f3b98
- **24.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:484; valid=true; value=1.0; refs: 3ee3770c4086476bbcbc1945a9afd411
- **24.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:484; valid=true; value=1.0; refs: d54544e8ab2a4e5c82ef83452c531e2d
- **24.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:484; valid=true; value=1.0; refs: 3756777be8c145f6a56626188d55ef1f
- **24.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:492; refs: c22f521669f54d338fc139d72c3de179
- **24.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:492; refs: 18bb9510ea51426d8b62b1c4a0cffbd2
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6777, identity=0.19, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:6777"; player_identity_confidence=0.19; entities=[]; refs: d56c3968928f46bcabac108eebcd4b06
- **24.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:492; valid=true; value=0.0; refs: c4a0f6913a764c46a36205788b9f6b66
- **24.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:492; valid=true; value=1.0; refs: a15f1ee77c564feaa446dc3689e2ad06
- **24.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:492; valid=true; value=1.0; refs: 76f9e985e33340658b86bb8c79f7b317
- **24.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:492; valid=true; value=1.0; refs: 92886bbaccca42f0aea53011877e6b41
- **24.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 25.0s; refs: cda41b141d2f49dba9823eab73abb905, 628c4a6eb1f14edab96dea05bc250850
- **24.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:496; expected_effect="produce the documented effect of ArrowRight"; refs: 2a9b4308605a470786caadaefe8beecd
- **24.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:496; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 1f675a2ca5de49aeb475e70cc3baf730
- **24.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:496; refs: 4fee045ee157494297d9bcc2b05b0036
- **24.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6838, identity=0.19, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:496; player_track_id="cpu-provisional:gga-1:blarglike:6838"; player_identity_confidence=0.19; entities=[]; refs: af83d8a52a7f410a8f6e7b9b147d24fa
- **25.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0ff74096e29e473b90c614e323909f21
- **25.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:496; valid=true; value=0.0; refs: b7911780645545f087d93e7bb431c320
- **25.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:496; valid=true; value=1.0; refs: 0dbd9feca1ab4e97abef67bb2d3097bd
- **25.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:496; valid=true; value=1.0; refs: f58ff141bfdb486ea07c223a0c2a34a8
- **25.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:496; valid=true; value=1.0; refs: 7444b9fe0a56438e8b272faf373d65fd
- **25.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:500; state="success"; refs: 29e7b59738ca4dfba0aed2085dad1e5a
- **25.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:500; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 55531bf1e0dd412d8d1266dc271d1f8f
- **25.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:500; refs: 18dfac056d5a4e26996d70f177cf163b
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6897, identity=0.19, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:6897"; player_identity_confidence=0.19; entities=[]; refs: ed403ab853a649a79482a4d618ae6778
- **25.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1ea42f479800484fb028e825cb787082
- **25.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:504; reason="lifecycle_epoch_or_applicability_changed"; refs: 4b9ea8e0934b40e083cf497cd93936d2
- **25.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:504; reason="lifecycle_epoch_or_applicability_changed"; refs: cfcdec666fce42458877ed82b430e579
- **25.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:504; reason="lifecycle_epoch_or_applicability_changed"; refs: b8f7083436ed4c2a9efa9f2bf14aa167
- **25.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:504; reason="lifecycle_epoch_or_applicability_changed"; refs: 090d1d218caa467a94a64c7b7a9212bc
- **25.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:504; reason="lifecycle_state_not_applicable:success"; refs: 564076c7fe1647558cc82c35e70ae674
- **25.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:504; reason="lifecycle_state_not_applicable:success"; refs: 36c41d5ee3d64ba1bcb2a0e8c2c118b1
- **25.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:504; reason="lifecycle_state_not_applicable:success"; refs: 14a7ff3f59914116bb5d2a1c402d1237
- **25.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:504; reason="lifecycle_state_not_applicable:success"; refs: d94791f607a94222bde5fb82e0984129
- **25.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 25.8s; refs: 5a24b340d5d745849c4f7daad97db268, 5c1e2b35450a474db401405db707552c, c1babfca889d4810b6728a2aed37676d, +1 trace refs
- **25.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:504; expected_effect="produce the documented effect of ArrowLeft"; refs: e99642676dcd40d78e9271c8857a579d
- **25.20s | G2** Lifecycle success; obs=gga-1:blarglike:504; state="success"; refs: 3b82fd8c574f4878baad43f873bc2e5e
- **25.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:504; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.0s; refs: 4c7cad4a46544360a80340b57cee7ad6, 9cc61a4fdc0c4d40bbb87595b35e176e, 64b145669c02485891650b0bc96794a2, +2 trace refs
- **25.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:504; refs: e5083cd89c0f447ebc51d14dd8e3d520
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6956, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:6956"; player_identity_confidence=0.19; entities=[]; refs: 6b7511d4f78b4e9aad33e415e0e59be9
- **25.40s | G2** Lifecycle success; obs=gga-1:blarglike:508; state="success"; refs: fd9127bbddb94884afdb5beb4c04f6ab
- **25.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:508; refs: 4ac03212e029426095744b29b77c6e1e
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7015, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:7015"; player_identity_confidence=0.19; entities=[]; refs: 062994697f3340f984887e1e8159ef4e
- **25.60s | G2** Lifecycle success; obs=gga-1:blarglike:512; state="success"; refs: 998e5d23e61142a9aa1fd0adce6288dd
- **25.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:512; refs: da5c6a328f374eb0a32833096800ceb5
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7076, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:7076"; player_identity_confidence=0.19; entities=[]; refs: c684d528b1054248b4721dfbaad90fce
- **25.80s | G2** Lifecycle success; obs=gga-1:blarglike:516; state="success"; refs: 7c0da2f02206427097b8fc5485725b12
- **25.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:516; refs: 96a8cdfc0316404ebc2483d3050886a7
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7076, identity=0.19, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:7076"; player_identity_confidence=0.19; entities=[]; refs: d15739da253a42ec9281164222a76a64
- **26.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:520; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 23 times through 30.4s; refs: 23b65b6235b34f6fb09af2a87b215ec8, 8727b0dca70b4443973ee6aa637fcb34, 8c829521a7044b37b90092e69ecf6088, +20 trace refs
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowLeft"; refs: 6fb2508b43f94f7cae208ad101de4770
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: 5dff70a3f174463ea4458af04c678dcb
- **26.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:520; refs: a610502d2abe4f51951410eed7af762e
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 819cf1a62f3643768fb374ccb9cea93a
- **26.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:524; state="uncertain"; refs: a86187c7739f4c23856d90f11adbb8d0
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 31.2s; refs: f71cb1667cd843749135bd175968e8b5, 38a2a408dc044c9b8af5f7bbf2ab017d, d6b3cbe0604249bebbaf11dddb73c0f1, +23 trace refs
- **26.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:524; refs: b5eb5eac0ed948d1b325dc1f9ed08f7d
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4062, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:4062"; player_identity_confidence=0.0; entities=[]; refs: c1246f46792c4c3eb2e8cb33207c8010
- **26.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a9921c40f1444933a03ff2754e62a4c7
- **26.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:528; reason="lifecycle_state_not_applicable:uncertain"; refs: b3ec53ad19874a7b890d1a411611df42
- **26.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:528; reason="lifecycle_state_not_applicable:uncertain"; refs: f45b4fab850e4c55b98aa5e591998bf3
- **26.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:528; reason="lifecycle_state_not_applicable:uncertain"; refs: 7881123c8d0b4268a60f7cbd80d9056a
- **26.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:528; reason="lifecycle_state_not_applicable:uncertain"; refs: 1fafd625bfff49149ab046a922e6cbd0
- **26.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:528; state="uncertain"; refs: 4e65750f25ca42c7939ac086cd6802a1
- **26.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:528; refs: 81faf81e355d4ab68c9a285776fc32e4
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7270, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:7270"; player_identity_confidence=0.0; entities=[]; refs: 5bdb0607c025424c8bc43851f561c73e
- **26.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:532; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 31.0s; refs: 619e03abf6754b848484d5edb87f1589, ed0fb70e69e94be4a74a7b02cae46b94, 49442a058b8b423e916b40ab4d4519da, +9 trace refs
- **26.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:532; state="uncertain"; refs: f76eb9e58ec04feb9341b2abf81d517c
- **26.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:532; refs: c392bf12a26047d3ae7502ed8d786e23
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7340, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:7340"; player_identity_confidence=0.0; entities=[]; refs: 098b4d397108493da057910940605871
- **26.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:536; state="uncertain"; refs: d896ded239994ccaab05c92b31e62299
- **26.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:536; refs: 0569ddd70c1c4ae4969c227956630986
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7340, identity=0.00, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:7340"; player_identity_confidence=0.0; entities=[]; refs: 55ae33279ef54b47a307a44de4058994
- **27.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: a5c3a61b74f74557a93ce5046313de33
- **27.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:540; refs: c075c1d14ce64a76a096e2404934f6bd
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7368, identity=0.32, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:7368"; player_identity_confidence=0.32; entities=[]; refs: 966f82c448644413aa49c152fccda080
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 72ec4eeaf0044e95bcd5705177d8c269
- **27.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:544; refs: eb84e7ab4c954329a906b043fe2db913
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:6968, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:6968"; player_identity_confidence=0.47; entities=[]; refs: fd012a1c5e2740bb84504f26af21c3fc
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 7ad33634c7d34a5ca9ed61467ac688de
- **27.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:548; refs: 7fa1e0b9d7ab4e24bec97dc74f6ed5de
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7098, identity=0.67, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:7098"; player_identity_confidence=0.67; entities=[]; refs: 73ebd8c8cd8e425e90f327c220dc3215
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; repeated 9 times through 29.2s; refs: 0089056bbca0413087bcbd121192a399, 9db14de385fb4f0db11d09ce22680f21, 156bb3d4493e4826bcadc5bdee4fd679, +6 trace refs
- **27.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:552; refs: 06d3ec196d1e4f46aa916772ab143ace
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7098, identity=0.67, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:7098"; player_identity_confidence=0.67; entities=[]; refs: f3f0dd2e63de44ffa84a69eb2b8be418
- **27.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:556; refs: 1cc12e6d0a584f838229e917752f9ddf
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7580, identity=0.27, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:7580"; player_identity_confidence=0.27; entities=[]; refs: 7c37e27213da42f9adc6be8cb95d9927
- **27.90s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:424; repeated 79 times through 73.77451938099694s; refs: c8895de203a24580ae657f03aa96187d, bbde5becfde2477eabbf0ac9fae5420c, 9c6c23dd52c64c16a9508619d28c67aa, +76 trace refs
- **28.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:560; refs: 2eaf6a909c724191b6ebccc7dd962e03
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7611, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7611"; player_identity_confidence=0.46; entities=[]; refs: 44dd2a731b9747ddbf9359db13e39ce1
- **28.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:564; refs: 578d34e04ab94ecc9dfa8cb0dbfa5cb3
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7611, identity=0.46, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7611"; player_identity_confidence=0.46; entities=[]; refs: dad14f34d17c4d209b132e30d09d628f
- **28.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:568; refs: ad9053f937b24181b1f62e9c264b2646
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7733, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7733"; player_identity_confidence=0.35; entities=[]; refs: 8703ec156251408e8dc865a8662bb05d
- **28.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:572; refs: 15f9964ad97748d59dce2dc4cb331dcf
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7792, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7792"; player_identity_confidence=0.35; entities=[]; refs: cd3bbe0a97844574a5b44123e27575b3
- **28.69s | G6** Learning update: action_sequence; obs=gga-1:blarglike:436; outcome="repeated_stagnation"; repeated 4 times through 59.165920892963186s; refs: b0f6481db9584695a5e040203971b081, 149045993a76480897d72f5b9ded29f9, 78f89498ee3d4f25ab56eb243bdff736, +1 trace refs
- **28.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:576; refs: 939a9538dc074429baa0f58e3417cfba
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7850, identity=0.35, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7850"; player_identity_confidence=0.35; entities=[]; refs: 7084ac09cb074ea4bfa46a2407f0b41c
- **29.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:580; refs: c5f4d99bbcd24b459d01f1ccc908f316
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7850, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7850"; player_identity_confidence=0.35; entities=[]; refs: 357a24626cde4a22934cba5b0972eb58
- **29.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:584; refs: cbff5effe1c54e449550e2a235309a8c
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7cf95c79ce5e4788bb3d2167e2029297
- **29.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:588; state="active"; refs: 7c50dfc0512b43d3959756de3a2be217
- **29.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:588; refs: a96cd612ddc84b6d8dfe0ede3277791d
- **29.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:592; refs: 263d21ceea40428a808a78253b7f20ea
- **29.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cbf5ad1258c6470286e1f6deb84c9462
- **29.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:592; valid=true; value=35.0; refs: 0157f72e12084ac39a2616adfa8aaf9f
- **29.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:592; valid=true; value=1.0; refs: 379b02ebf90440ffb2a2824a20eed13f
- **29.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:592; valid=true; value=1.0; refs: f3f5c75f307b4f3f9b7da56cf14699ea
- **29.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:592; reason="extraction unavailable or outside expected range"; valid=false; refs: 4c1353e5fdb84174b90640c37ff40662
- **29.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:592; reward=0.0; repeated 10 times through 31.6s; refs: b4bf0844399e43ff9f5e281f581c4394, 7ed760928ea34940a9a8bbf7093dda91, 5632705db95e4060b099ee91438bddc5, +7 trace refs
- **29.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:596; refs: 401900eace074abd8816cc14a7add101
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 31b9f97936d1435f9472a9d987cc9c71
- **30.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:596; valid=true; value=34.0; refs: 9a920a69fd574b0380bcded88ee0d56c
- **30.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:596; valid=true; value=1.0; refs: 0883d730c7e2430a82d69da0d4615378
- **30.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:596; valid=true; value=1.0; refs: df101f9a09184a5ba8cbe6372c275dec
- **30.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:596; reason="extraction unavailable or outside expected range"; valid=false; refs: 4d565626c365414b9caf2944eb93393d
- **30.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:600; refs: dbd90fa8cc864efb8bf84981d0e431bb
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 82f482293e144ab688ba8248af4d0373
- **30.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:600; valid=true; value=33.0; refs: 4d449bd792e8452b86a12885fd815970
- **30.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:600; valid=true; value=1.0; refs: 20ddfd70251147e092b15dac5a2778c9
- **30.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:600; valid=true; value=1.0; refs: 11c67ee5719a48399c4cdb8c0b9421b0
- **30.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:600; reason="extraction unavailable or outside expected range"; valid=false; refs: 67c482f59ccb49a497d4de7083e1d0e0
- **30.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:604; refs: 71534031d32b4089a646b7c8e3375599
- **30.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:604; valid=true; value=32.0; refs: d3be45bc1e9644ce8d0cccbbe84318bb
- **30.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:604; valid=true; value=1.0; refs: a80f9efe33eb4621b9f952271ed91425
- **30.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:604; valid=true; value=1.0; refs: 0ef940c5737047e89d3fe20910625ae0
- **30.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:604; reason="extraction unavailable or outside expected range"; valid=false; refs: 8b3ae077c1aa46afb75b4a363eb37780
- **30.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:604; reward=-0.3257142857142857; refs: f8616baa85f14f1faadd8b5a5cfb7fd1
- **30.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:608; refs: 6ce6065ce3a04328af022be345332f46
- **30.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:608; valid=true; value=31.0; refs: e708f80c58f24b8396d193492c6e2d4b
- **30.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: 44f1d8570f3e4aa8b0e31aff35d06171
- **30.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:608; valid=true; value=1.0; refs: 99b6875d21bf4e3fb074b3cb17d78d42
- **30.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:608; reason="extraction unavailable or outside expected range"; valid=false; refs: e1c553fab7924e3e93b5a858f13e2b44
- **30.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:612; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 31.2s; refs: fe4c540e7bd348078d67b84d6d774307, a763ee65e4124075ba2045b799bf2dce, b78ab37681724df2b61e6938a858c804, +1 trace refs
- **30.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:612; repeated 2 times through 31.0s; refs: 9f7c7451f177477689e3f888e3ef5b96, f005bed9652948d9a2a747c791f6cd40
- **30.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:612; refs: 6f64e13762cb4aab9b555f97a1c6d28f
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1436d2f2a5bc4360b2f29eabde3939a7
- **30.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:612; valid=true; value=30.0; refs: 795874e40f53464cb3ffc760160b092a
- **30.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: 9ace0b32d62b4f5c9f071a4268138859
- **30.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:612; valid=true; value=1.0; refs: 68739c8765f1469fb91656b8f7968955
- **30.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:612; reason="extraction unavailable or outside expected range"; valid=false; refs: c3258300b2654defa70462e6467010fe
- **30.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:616; refs: 56f4c241ea78415e84d792f499e4eb0a
- **31.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:616; valid=true; value=29.0; refs: 67815d63a1ff465fbb7fbc9f86a789a1
- **31.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: a31b7c19697e4215879277a2961a7832
- **31.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:616; valid=true; value=1.0; refs: 65f1b29d232945e9b8d14099ac3624fa
- **31.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:616; reason="extraction unavailable or outside expected range"; valid=false; refs: 489085075cff4c7997c84ab03a8801c9
- **31.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:620; refs: b0365a7d8de548a2b21a89c44b3841ed
- **31.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:620; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: dad6a391ea8440b8936cca9594631605
- **31.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:620; valid=true; value=28.0; refs: 3536dad391854e66bb27533d735f3473
- **31.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: a28aa4787ca241c6932ace579f6035c1
- **31.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:620; valid=true; value=1.0; refs: 09fe7e76a0bb49e5a20c461bc090a20d
- **31.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:620; reason="extraction unavailable or outside expected range"; valid=false; refs: e6520074e9c74312ad4161efd4580851
- **31.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:620; reward=-0.475; refs: 7017c567d8694e91b1018c9c799b0611
- **31.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:624; repeated 2 times through 33.0s; refs: b12f4fb78419415f8b223b8f99ef91ad, 01fff25b6a5c45c1bdb8103b7c055981
- **31.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:624; refs: ee160af69e044e48a1ff2d08a1cc4921
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dce24ffedc8249b7a35a5f7cbdad96a7
- **31.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:624; valid=true; value=27.0; refs: b8e80b8cdf654dd0aa9c19cf1c7b4e0d
- **31.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: c808c1fd22fe4a779a2fb172f0e469be
- **31.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:624; valid=true; value=1.0; refs: 11461c686f1e4440b7546b32afdc8271
- **31.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:624; reason="extraction unavailable or outside expected range"; valid=false; refs: 8b3cd1096cc54f7ea2dd486e4594cc40
- **31.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:624; reward=-0.1357142857142857; refs: 6f3fc81efdd9439a90dff434fbc6f206
- **31.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:628; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 32.4s; refs: cde39df996df4f839b859891ac7e421a, 23f8ab83f2c94905b9afad1fbf43a6b8, 35925ed5b2d047d0a1e6dff49a80aba0, +3 trace refs
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="produce the documented effect of ArrowLeft"; refs: 945fd113b6cf45ce834cca4e9efc5acd
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 32.4s; refs: 394905da24f34c698644c5cca16c0a25, 63ba5f9d242946d0a823b95569a6ea77, 8c64beb36a1546d8b2382d2214808559, +3 trace refs
- **31.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:628; refs: 5d5594dee117459f970c14ebf88ac280
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d01053ef90f44254be15b98079299085
- **31.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: eef307b839514c8b97045e0b6ac54694
- **31.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:628; valid=true; value=26.0; refs: 969b2f650f464617a6063e4d9b8ea0ef
- **31.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: 87cc3c7e8d69402da2bcb3efbe0a7756
- **31.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:628; valid=true; value=1.0; refs: ae64bb92f89f4922b61a4f0e017fbe4b
- **31.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:628; reason="extraction unavailable or outside expected range"; valid=false; refs: 6c7a55c60ea64ec890803fa4591258d3
- **31.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:628; reward=-0.14074074074074072; refs: 5ff30e8dcbf34dcc8b4bb07db1cc2e4f
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 32.6s; refs: ef131f7dffc944368ea580862bb6ce68, 7bc57fb829eb483fb4d728fb18a832ce, 76cb2f5e50cc4f75a6da8870200fabbc, +3 trace refs
- **31.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:632; refs: 09c700eaa3554d0a87250c6d7b0589fb
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e5611d1b3c6e4e288158fb5d8f975d52
- **31.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:632; valid=true; value=25.0; refs: 79985252c36d4a5ca399de52573ac72a
- **31.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: de74b8056c5c4871996446c360059d8e
- **31.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:632; valid=true; value=1.0; refs: ba5708ebb6b949bf91385b089060ccca
- **31.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:632; reason="extraction unavailable or outside expected range"; valid=false; refs: ad164c928db14483a9a6322344b1f4cb
- **31.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:632; reward=-0.14615384615384616; refs: 44e3ba54493c47ba893322fe80dfb1c2
- **31.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:632; reward=0.0; repeated 2 times through 32.0s; refs: 0a7f34ae9c8840d18f671867b3b6c55d, 8a560445ac0c487299be9b1b472c0394
- **31.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:636; refs: 6b13be38de464fa6b441acb1b5575ce1
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 596d293206184f829aa541671f51913c
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2aeeff6de60547d9a99a4b8d935b5a90
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: a13f515dc5164f798d6cd6f7dd437c0a
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: 533bc78a03ad4645b6e1b2d715192e19
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: 71750b508ac945158bf0233832432b52
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: e66373959edf449f9584c496cb0b4379
- **31.99s | G2** Entity state changed: resource appeared; state="appeared"; refs: 99161ce98e1746e5807d1c0a68be8d51
- **32.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:636; valid=true; value=24.0; refs: 97ea3defd63847daa28b41e6e0ddbde4
- **32.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: a72056893dc7423fbbf37625a1bb783b
- **32.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:636; valid=true; value=1.0; refs: ff59f2ca3ca64620b73f66afe8009a50
- **32.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:636; reason="extraction unavailable or outside expected range"; valid=false; refs: 1f5ad1d6200b4d8ca856afec09335fcd
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: e0b983ee8de34f4f929fc1ac5a40fe43
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 880a155e8db141b6a30ec8de9759ae2e
- **32.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:640; valid=true; value=23.0; refs: 0c1add1e31c8492d91ee3cab240d0a4b
- **32.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: 199bdf7268034a01a33cadf9da06eb56
- **32.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:640; valid=true; value=1.0; refs: da4ea81d102247baa85059c13f8f9e0b
- **32.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:640; reason="extraction unavailable or outside expected range"; valid=false; refs: e04e4e6fc6c1431c9a027d13cc16aea1
- **32.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:640; reward=-0.304; refs: cd0183147d0b47ec870dc327dc85fdd0
- **32.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:640; reward=0.0; refs: 227021e3568c468fbd8f2fd0b03672f0
- **32.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:644; refs: 4b6b6ba0d15d4a20b487d0aef2e1dea7
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 6299299afb7b402f900f7fb696176d9b
- **32.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:644; valid=true; value=22.0; refs: b08496005eff4cc187dd1504c72f96d3
- **32.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: b549fcb4a2aa419d8c2f9ade485e3bc7
- **32.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:644; valid=true; value=1.0; refs: 6a57777713bc4314abdacdd34e780dce
- **32.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:644; reason="extraction unavailable or outside expected range"; valid=false; refs: aff07a48d8984632a73ebb0798317796
- **32.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:644; reward=-0.16521739130434782; refs: 468c63ca59124c22bd13e1569862206e
- **32.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:644; reward=0.0; repeated 3 times through 32.8s; refs: 940a4ffb33ac43b185000a18b8657a98, 43197e7e7c604315896c76735cb7cd49, 4cbc8d34c9474b4d891065765049cb94
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 77c9a646297742c58c04872a5bc11e0f
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 631b997c4adb457b8e5d35f24ac06276
- **32.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:648; valid=true; value=21.0; refs: 0ff41ecf74d841418acb1f7e652ce977
- **32.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: 31867f3b301240b899976dc151172d95
- **32.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:648; valid=true; value=1.0; refs: 742a90ac0af74dcfbd815102ee719dd4
- **32.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:648; reason="extraction unavailable or outside expected range"; valid=false; refs: 2a145587db824d6fa0c494b6b53c0fcd
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 33.6s; refs: a1530f3bf7c14c3fb075f667d6479e23, 556d0e42aaf14babac515f2153c862d7, 60dd381f4b194571a424fac6c3fc6d89, +3 trace refs
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 36.6s; refs: 16f1bd312bcd4b60b2fb70fe1eccb96d, 6e7b2b75571f43ceabc148dcc130b5bc, f6f8ce286f494eb7986db81206b4348b, +18 trace refs
- **32.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:652; refs: 2066dce4dac94f6886271280b213f984
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0af194ed79d64a09aa2e86c80e6d0ce3
- **32.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f8c472df81f14f858020478879e8f9da
- **32.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:652; valid=true; value=20.0; refs: 97b201500d944ba8bf749fdde895e235
- **32.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: e8cf7f658d8c4a25b02aa5ca1333264c
- **32.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:652; valid=true; value=1.0; refs: bb5cabef13bd4f37b54d34bf4c4ff1d4
- **32.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:652; reason="extraction unavailable or outside expected range"; valid=false; refs: 96e53df1a65f45c2952cd80b95d94799
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: 59ccc8ec7a4c4389a2f6344b547161a6
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6fa55e03be4e43e6b5a6adb3b935563d
- **33.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:656; valid=true; value=19.0; refs: 517ea356d1e0427baa06c0df07d69a3b
- **33.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: 095961a6f9f4491ba046daf871163842
- **33.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:656; valid=true; value=1.0; refs: f67666d712a9439f9d457418f9116e9c
- **33.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:656; reason="extraction unavailable or outside expected range"; valid=false; refs: 20196808904a4da9a2dd96125d56843d
- **33.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:656; reward=-0.5181818181818181; refs: 41e3f94e959942f6a0bb540860bb4e8f
- **33.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:656; reward=0.0; refs: 4b90fe1207d545c1b1f5077b31a0a6c6
- **33.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:660; expected_effect="produce the documented effect of ArrowUp"; repeated 10 times through 36.6s; refs: 6d3e6cd3160147a583266efaf6f9b195, 6b9d3f6b533143ecba3b56ee3a7d95c6, d64c2195ee624cc19793d6b99150436a, +7 trace refs
- **33.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:660; refs: dd32ba50bb14478c8fbf95c02c355538
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 83d119552fa941528073ef491d71c7c6
- **33.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:660; valid=true; value=18.0; refs: 8b5c05baf04646d7b1eada52de8c99b2
- **33.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: ba1a1cd13bd849599fb70f4dcd2465d6
- **33.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:660; valid=true; value=1.0; refs: fd2fc9cd30a9465e938f50d3f38bafcb
- **33.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:660; reason="extraction unavailable or outside expected range"; valid=false; refs: cc5fd897ae214c1da094df65fe6acfc9
- **33.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:660; reward=-0.19999999999999998; refs: e99d0205dbc046feb9b5461190824edb
- **33.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:660; reward=0.0; refs: a6c6228db2df417abaf23c0d25e0f628
- **33.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:664; refs: 66caa406808f46ba9579fad2effc4e0e
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 274c4a6d0d8a4d599b0c34e3e7db9f2b
- **33.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:664; valid=true; value=17.0; refs: 95cd8dd1108b49dcba9d1a04a53b9073
- **33.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 780179797ac3488fa0d66d90d0bbde6f
- **33.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:664; valid=true; value=1.0; refs: 2cba5db3d9f943fbb12721a133dff513
- **33.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: 3ef3aea6f890439db7d108aa941b3b44
- **33.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:664; reward=-0.21111111111111108; refs: 5817cf4421684899b6f55c48759267ba
- **33.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:664; reward=0.0; repeated 5 times through 34.2s; refs: 7520009803094126bae4dce721eb943c, 40b0999b30c14b86829efc6d9994e0e0, a2d6f93ef7164d5784c6c8629817082a, +2 trace refs
- **33.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:668; refs: cf7324a05faf4dbb9a083ccea5725457
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: e691ed0e35f84e01acb75e6e106237f7
- **33.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:668; valid=true; value=16.0; refs: ddd38bb91a6448389f4e8c2441f3a4ec
- **33.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: bcb0146e13ef44be91ea514abca20098
- **33.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:668; valid=true; value=1.0; refs: 0e7d6d627e4542d383df74288e84add1
- **33.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:668; reason="extraction unavailable or outside expected range"; valid=false; refs: 92e3da40012344c98b48c7bf95ce5337
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 4500071b1a97449eb060dc1ac91c1b7c
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 574bac21e13d423d8e96bcb372547ce4
- **33.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:672; valid=true; value=15.0; refs: 548a9fe8265f45a583f27ddf5305004b
- **33.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: fae2f34b22d24823a6cbe81fc531a9a1
- **33.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:672; valid=true; value=1.0; refs: ae05f265a56b48e681057be84a58266b
- **33.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: 1aaa901e5df047c5bc4920ebdcc90c9e
- **33.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:676; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 35.2s; refs: 7e7695f03a7a4762921b9e2ca4d1f88e, c1cb3a76f67645ef9ea8b378d2490979, 78ff57867fca4862a34ab0cff9f23438, +5 trace refs
- **33.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:676; refs: a3b3a4260dfd4f328dbf8833dbb91548
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f15bcdc18e0a4fc0923a707cffa95aba
- **34.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:676; valid=true; value=14.0; refs: 6b716e2ecbfc4e0da5d6f15dc02bd73b
- **34.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: 78a2bc613120491abafbe2815e5e90e0
- **34.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:676; valid=true; value=1.0; refs: d77d127b80b849f890869f062cc29722
- **34.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: 7bcccd77f6684f2eb2086703f6eace88
- **34.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: ea781e0b847e4723b7957b1b7deb816e
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: b769f022f9104f6489529cab398cc7df
- **34.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:680; valid=true; value=13.0; refs: 79ef5fa944f7428b91a02bd2873c216c
- **34.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: eeb66a2dba5a4bc89aac4a0e6650e169
- **34.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:680; valid=true; value=1.0; refs: 3d07252f847044b6b4a424578cf83c8d
- **34.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: 7ab3c17970c348fdacbf65773884350a
- **34.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:684; refs: 3538e67fb8e14dbcab8531968d5ff6ad
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 5721336300c94d44b9d1bbd714a33682
- **34.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:684; valid=true; value=12.0; refs: efb20a48e8874e8db8f774241bed378b
- **34.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: 3614a90ba55340b89a16b1228bce5500
- **34.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:684; valid=true; value=1.0; refs: 18a591f57bc945abafde2bc7502bf1f1
- **34.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: 8453d54ff7584f4c8167c897e9ee3fb0
- **34.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:684; reward=-0.95; refs: 1dd40564dc8549b59f4bbaf7c1c09ffe
- **34.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:684; reward=0.0; repeated 2 times through 34.6s; refs: 5ff54e7d7efb4e52a843e46feaf03c24, 811fbe56ae9e49c380ed1f6d7b1b8c94
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: 66a289e032134b04a2af7b3e7090356a
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 2345fd8524f24443abd3363c62f37793
- **34.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:688; valid=true; value=11.0; refs: 208c5005f5014bffb780a9ebc0a79397
- **34.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: 041783d8939a444197e056e0a9419856
- **34.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:688; valid=true; value=1.0; refs: 026440bda9024eedbfdf01a427bcbd50
- **34.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: b8903db2f8d24c4e931e9b2cd9c018d6
- **34.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:692; refs: e71fbfaa25504e3096a7350b2a8aa5dd
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 348cbab0f38545a2b3444011f7f2e1f7
- **34.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:692; valid=true; value=10.0; refs: cc2a9525f96b4ab9bbb38182acaa5e1d
- **34.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: 7253d699d96f4aea89724a27ff6c45b4
- **34.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:692; valid=true; value=1.0; refs: 68edd8c861ef43838148ebbb24cd7c6c
- **34.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 2f0f45614b39406c986c8f71f2ca3d22
- **34.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:692; reward=-0.6333333333333333; refs: aa4ce71072d44495ae3258e0cd2c4231
- **34.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:692; reward=0.0; refs: 8f7f99c0f4b94a4998a5d1c835fbe76d
- **34.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:696; refs: bd8c991a475b4aef9120bbeef0f39555
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 80f8fdbca2f744a2b0b1167168364fb6
- **35.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:696; valid=true; value=9.0; refs: b734e65dc6b84a24a6640b9b4d171ad4
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: c2dff53c63e7423cb5d6d2ab11c921cb
- **35.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: e9cc94aae18a4cae81d530aa4bd53768
- **35.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:696; valid=true; value=1.0; refs: 6561161757b24aa1a95c4c9f4298a824
- **35.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:696; reward=-0.38; refs: 8dc00287778c4808a7364724998edb27
- **35.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:700; refs: 923dbe846ae54fcc9c12f152c7af6fca
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9e5cd90a72464a4ea657a1729f60360a
- **35.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:700; valid=true; value=8.0; refs: 519fec15fc444a8eb08abc89a8c88d69
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: 73f2234b718349328c46565596718f0c
- **35.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: 5e8469de364f47bf8de9982e58cb0343
- **35.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:700; valid=true; value=1.0; refs: 0c00422b7e06408694c024d77ca83fa8
- **35.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:700; reward=-0.42222222222222217; refs: 2d6ad8ef31d84e48b6f0e3264d8249bf
- **35.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:704; refs: f022c494076348b39aa91a9f3efc3a6a
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 3dcc3e351e7e40ce8d58c632c8994f58
- **35.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:704; valid=true; value=7.0; refs: 139928298c2d4e6a8eb6735dc8973890
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: c5b232fb1b004f03be14226a0779cad2
- **35.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: c8d3cd6237514a08a785a48ce629200c
- **35.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:704; valid=true; value=1.0; refs: 1195dca1e9cb44faa848b6b70d35229a
- **35.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:704; reward=-0.475; refs: 8213c5e84d414bdca8d3331214bd95f5
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 35.6s; refs: fc70de5ad29a407596801859754da035, cf3e30a7d8c44e8ca0497cd340f159e9
- **35.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:708; repeated 2 times through 36.2s; refs: bde186602cfa4107a32332d3c3ac8154, fc1d4ac71b97431190267159335724fd
- **35.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:708; refs: c2640704fb3d4e03bd9947d38d42631e
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: acffe2bc17a14410882136b21379afc7
- **35.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:708; valid=true; value=6.0; refs: 0e8c49165ab94b0e929fb73576a63590
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: c608de195a014648ab9fd73932fc06b2
- **35.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: 890f5c71eff045fb83ecb834a2153edc
- **35.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:708; valid=true; value=1.0; refs: dbbc422463164860a5122cdfde81e310
- **35.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:708; reward=-0.5428571428571428; refs: 2557db07154c4fe7b2b3c00dc798fd55
- **35.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:712; refs: 16ccfed9187848bfa330b8875eebba31
- **35.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:712; valid=true; value=5.0; refs: 6a7a57d0f0ea483ebd491f44acf24402
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: e50948dd45be42c6b1126387fb64591f
- **35.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: e399c8dcdd5b492ea42ffd7663098777
- **35.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:712; valid=true; value=1.0; refs: ebb580b5672b4dcda75d6f8d27e23974
- **35.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:712; reward=-0.6333333333333333; refs: 0fb22e8e387d41b7a2bc6e8355e9e849
- **35.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:716; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 36.0s; refs: 15d9d082356a4c37946a614978fabddd, c712c2a8913b463ca6a1c90d6be70520
- **35.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:716; refs: 43e906477cfd4791af4e5c266e9557af
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 405f8afa75ee4397ab8a47fb7aa9e90e
- **36.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:716; valid=true; value=4.0; refs: fe842931bdf64b2d9d4d25f97c5f0296
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: fafc7f8da06d4c9bbb84364f2c716b57
- **36.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: 884c947bd6e2493883873273bf5846fe
- **36.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: 76c3a29ebed74bf18d83a54dac1e87c5
- **36.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:716; reward=-0.76; refs: e6e9e075e37f4a7e9090dfff6ba0dfd6
- **36.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:720; refs: c11fe97805aa4b39a42ca585afa5e2dc
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b076098e0a334bc991459b2ebe1fceba
- **36.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:720; valid=true; value=3.0; refs: 95943836cbb745bbbe306b08192cff09
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 293c0c0cf0ad4ddeb09a83963e7ecc6d
- **36.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 640641335fc14dec8ddabc1dfc384804
- **36.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 8f32535bb9a44bbd8c297d82ad140170
- **36.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:720; reward=-0.95; refs: d5873ccd908f4ec18682033c78121d68
- **36.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:724; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 36.4s; refs: 99cbd77fd38d4c83a480874a4c9f0862, af9bdb0d5a5a491d9ad0b90bfb749baf
- **36.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:724; refs: 9fc1a15b1a2d468d9f4ea6fcf0a07840
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 09542f44a8694b678d225cb51b5b39dc
- **36.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:724; valid=true; value=2.0; refs: 8da869fabc934875beef6cb2844c7cf6
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: b87cb2cbd75746ffbaeecd28cb2e601b
- **36.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: d3bd97e2525a4262915983276e768286
- **36.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: 30750050538844f4ada87e7f0cb4d5bc
- **36.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:724; reward=-0.95; refs: 82bb7234c36349b0b5d3a5e455f199f7
- **36.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:728; refs: e6b14913f60942da939e12454d819978
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6ca6743b1d79481b8d1f20eac18a3649
- **36.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 91ba05f75f7b4cdd8aa6123f0a71c4b1
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 70179492070b40df9025a089b408bf5b
- **36.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 0d05138f80104d9bb3cb71b782c0362b
- **36.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: c6d7544c32bf49b8961252df66baab11
- **36.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:728; reward=-0.95; refs: f30fdc13c0d844acb78337bf9b8c3f30
- **36.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:732; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 89d2756b7c9c473690feb73c41763e6b
- **36.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:732; refs: 45a38b3395224feaa6868000022ea697
- **36.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:732; refs: 4d5373aa7aa74df6a2de62574e6d4b02
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: eda8095bd468461dbc3b24e09ec2d0d0
- **36.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:732; valid=true; value=0.0; refs: 1b4805bae48b45c48c4191b07d59664e
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 61f38200f880475aa133bcf402d60ad5
- **36.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: 00c7a67ec3874cd68c632ca9e462309d
- **36.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: b4f834015d664f9ba662ad8e99fe4884
- **36.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:732; reward=-0.95; refs: 6c729e367f964dba8b0583b801579cc5
- **36.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:736; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 39.4s; refs: ab8a40dbf2eb40e49bb5ef1f6f9f7334, bd3e17f479954afc9cc1929460c1ade6, e8a4f39376ab48c1a1b2267e892498d8, +11 trace refs
- **36.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:736; expected_effect="produce the documented effect of ArrowUp"; refs: 3d53d6332f354944b3484ede9ce984ae
- **36.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:736; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: d969927f91764420983f1d6c10eb32b1
- **36.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:736; refs: f8ad1d04556d42ebb289b27b28239228
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ed342142c20d49bd9d759e9d268787ca
- **37.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: af35f6b8fec24ca68bcde25414be3084
- **37.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:736; valid=true; value=0.0; refs: 59e4bf3a69494619b5aa551847fabebd
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: c79f39c53e01461d914c1fa282566a4d
- **37.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: 2f6e1fabf4fc400092056df3e2121a7a
- **37.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: fcd5ad821ad14483bdaea6046583bca4
- **37.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="produce the documented effect of ArrowRight"; repeated 31 times through 43.0s; refs: e581312aec9e4193a33db7081cf4392e, 9db1ac0fbaff4d66bc3d935e5a226a78, d80070b0401d4bb0ad6ba7103e899357, +28 trace refs
- **37.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:740; state="success"; refs: 7186f6a44d424377a58522937490b643
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 13885c516cef48ca918db6e3c48d6410
- **37.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:740; refs: cf387f0a2916452c87363b3dd269c3a4
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9aef2b20b6cd4384ba3e12cc4371fc06
- **37.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1fd9e8c6bf0443daaf134eb4ebd554f0
- **37.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:744; reason="lifecycle_epoch_or_applicability_changed"; refs: 819599939ce141fe925281eaf818c8c2
- **37.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:744; reason="lifecycle_epoch_or_applicability_changed"; refs: b3cb4bbddae74b65b38438dd527b97b5
- **37.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:744; reason="lifecycle_epoch_or_applicability_changed"; refs: 18a38fca4f794d5f80ea9f4a3baa1e6f
- **37.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:744; reason="lifecycle_epoch_or_applicability_changed"; refs: aa45d9a7c4154fd8959aa66d3b86802a
- **37.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:success"; refs: 19a29fc850974ab5a5201f11ece2cc56
- **37.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:success"; refs: 33f5cb5ab1ef458abd8926b7b2c6be05
- **37.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:success"; refs: 7cd6c4658ac6489d86dd18ac025b056e
- **37.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:744; reason="lifecycle_state_not_applicable:success"; refs: c05bf42deadc46bb81e77fa26af53f1b
- **37.20s | G2** Lifecycle success; obs=gga-1:blarglike:744; state="success"; refs: c38a1c5ff4434511b826402f3a81074e
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 38.0s; refs: c18089d7288e421e87c3fbed4be9f42a, 054324fd52544366bff2a5de30e236e8, 00f1f9ca3cc14b14b51ad2873884c2a3, +2 trace refs
- **37.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:744; refs: bb5b1443381f467aa3ebd4be2f521f18
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bfb0d777f7044ca4a874d9ea20e0bef0
- **37.40s | G2** Lifecycle success; obs=gga-1:blarglike:748; state="success"; refs: 7229eb50dea94104b5052a16c58e5da8
- **37.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:748; refs: dffe5c7040d84143b218943debf1d77d
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5d25170f7c18402889deede2a2fcbcd5
- **37.60s | G2** Lifecycle success; obs=gga-1:blarglike:752; state="success"; refs: d3ce9bb99e654835ac85d59d0f025ad8
- **37.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:752; refs: be413f4ded5c461a9fc929f5edac2038
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e11fcc1f3e11493cbabd5bce901778c7
- **37.80s | G2** Lifecycle success; obs=gga-1:blarglike:756; state="success"; repeated 2 times through 38.0s; refs: 8ad0914376df4f309b4abdac488dd8c3, cd59f3492a7a4b2991eebd5269f6f06f
- **37.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:756; refs: a4107bc3949d429e815ae0563b28ea75
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5a5138629eb94e0f9cd0186bc447ca78
- **38.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:760; refs: 72ae57469dd14e72b12acea55d99f8b4
- **38.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7269, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="cpu-provisional:gga-1:blarglike:7269"; player_identity_confidence=0.0; entities=[]; refs: 84d7a07548a14175bf3a19597ad33b70
- **38.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:764; state="uncertain"; refs: 9b4f6ef1c88f437ab6d69ec190ba5323
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 42.8s; refs: 047db28ec87d4632929ae999b582f4f7, d19c1102bf254ee09d737ddfa8610d38, 032eaccfc0664ef4825771936d87d114, +21 trace refs
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: a7a94614a4cb413ca4b910f7e6853a7c
- **38.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7269, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:764; player_track_id="cpu-provisional:gga-1:blarglike:7269"; player_identity_confidence=0.0; entities=[]; refs: 9e731571cf6943ba84c6e50d29fac360
- **38.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 5bbc65508d2c4139a764e27c05d30ffa
- **38.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:768; reason="lifecycle_state_not_applicable:uncertain"; refs: 76dbf0003ea74c3f8b73f4bda86be5da
- **38.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:768; reason="lifecycle_state_not_applicable:uncertain"; refs: 787f39e651aa4edaa6525293b6fe0db4
- **38.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:768; reason="lifecycle_state_not_applicable:uncertain"; refs: 0621ec03d66e45d391c39cc20c49104c
- **38.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:768; reason="lifecycle_state_not_applicable:uncertain"; refs: 641636513b0448daa54c21cd1fcca508
- **38.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:768; state="uncertain"; refs: 6e1a1745488b40a297600231723210f6
- **38.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:768; refs: 72bd9d19fe954ef5bbbe6eee7be201ad
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3f826016f55b4f38aa9e8c842829902c
- **38.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:772; state="uncertain"; refs: b68e282933f8492d9da3d09bfe58d8f5
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: 5a6a7f02428b4bc998256ca67fe1146c
- **38.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10665, identity=0.16, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:772; player_track_id="cpu-provisional:gga-1:blarglike:10665"; player_identity_confidence=0.16; entities=[]; refs: f87f5eb2530341768b9ee835d5b7f197
- **38.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:776; state="uncertain"; refs: 52075a98781b4fbf9ff8284bc5078877
- **38.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:776; refs: 8bd6c914dc944a94a696089117ae2221
- **38.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10665, identity=0.16, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:776; player_track_id="cpu-provisional:gga-1:blarglike:10665"; player_identity_confidence=0.16; entities=[]; refs: 1e8b62105d244ce79349216078278fa7
- **39.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:780; state="uncertain"; refs: 1de460064ff04635997c9da47495e1f5
- **39.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:780; refs: b004ca65ccb842deb6fc89bc7b13c31b
- **39.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10421, identity=0.11, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="cpu-provisional:gga-1:blarglike:10421"; player_identity_confidence=0.11; entities=[]; refs: bd54f3e455d44feaab5b1f1ba5a814c2
- **39.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:784; state="uncertain"; refs: 1f13e26a057d46a19876e6733f79c608
- **39.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:784; refs: f3092b865f2c4e7da9f9435ab4061114
- **39.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10421, identity=0.11, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:784; player_track_id="cpu-provisional:gga-1:blarglike:10421"; player_identity_confidence=0.11; entities=[]; refs: 6685bdfa7c4243b59903a9d96da1dfab
- **39.28s | G2** Entity state changed: resource moved; state="moved"; refs: 9417628a99874db3a879be56f70d6b86
- **39.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: 174817915305455ba5c309ef0f465642
- **39.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8e928cff209d4409a2b16c26beff8fd5
- **39.28s | G2** Entity state changed: resource missing; state="missing"; refs: d62fc18159f541508554f15e6da5ecfe
- **39.28s | G2** Entity state changed: resource missing; state="missing"; refs: 38022efaed7f4c5190fdf74e8638862d
- **39.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:788; state="uncertain"; repeated 10 times through 41.2s; refs: 2cc036ec091e407c8cbfb20f6f875a98, 4e90516e4b6848eda48170c15e4a2d7b, 254cd548d18d48df86357865b31f7729, +7 trace refs
- **39.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:788; refs: c650439a1b534400b23d944f2d5089b7
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10895, identity=0.17, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:10895"; player_identity_confidence=0.17; entities=[]; refs: 97bb5a30bbb04fbc933416238adf94c7
- **39.58s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4cf77830cbf743bfb0f73d35ae28a34d
- **39.58s | G2** Entity state changed: resource moved; state="moved"; refs: 8952adf7e02b4096bcb2e22d0794f437
- **39.58s | G2** Entity state changed: resource moved; state="moved"; refs: a60d82c899b344e4a365fe0af4112b72
- **39.58s | G2** Entity state changed: resource missing; state="missing"; refs: 6d17c1fd3fea4770a3a0ceae8e2d6098
- **39.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:792; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 40.0s; refs: 14341803e97d4062ab9553ee5b0ae3b9, f575d3943a22471bb08ebd2e4ecb306c, 45b928f509d8414fb97903dda7b4fea6
- **39.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:792; refs: 9e87379440e043bfb81daa6148f05539
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10913, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:10913"; player_identity_confidence=0.42; entities=[]; refs: 73a39d976552455fb9c4521ddda3b494
- **39.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:796; refs: cdaa719f0ce24fc6bd20c10e5bb4f48d
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10958, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:10958"; player_identity_confidence=0.57; entities=[]; refs: 40294e6bebe14931a00730cb4c5613bd
- **39.85s | G2** Entity state changed: resource moved; state="moved"; refs: 41b620ded7fb4f468bc38c72b5798f6c
- **39.85s | G2** Entity state changed: resource moved; state="moved"; refs: 42fff47ca4af4cc3947ff9140ae6731c
- **39.85s | G2** Entity state changed: resource moved; state="moved"; refs: cd080d52485f49dcab09e58b25cf3fdc
- **40.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:800; refs: 78d8259139b941beaa7109eece9c638a
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10958, identity=0.57, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:10958"; player_identity_confidence=0.57; entities=[]; refs: db897fc94b21455489f8799a56180e00
- **40.14s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9e64f1267cac4daeae2064cdf0cd93f5
- **40.14s | G2** Entity state changed: resource moved; state="moved"; refs: f9f68d6d40154e72bc69319c07b89833
- **40.14s | G2** Entity state changed: resource moved; state="moved"; refs: 8989f114010f4ec9ad652f01f1684a22
- **40.14s | G2** Entity state changed: resource missing; state="missing"; refs: 5d4259032953453da045968f14e8a044
- **40.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:804; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: f52f1f467e43424ea5c298db1c7c4700
- **40.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:804; refs: 6ca77a12b5224a7c88d2651de2711634
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3922331921f14821ae190ce686929281
- **40.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:808; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 41.0s; refs: bc0cfd166d2a40c08669105a25cb3947, c7279efb225e4144b63b3d54ec4b2cea, a9092abc57dc446f805d341a992bd0e5, +1 trace refs
- **40.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:808; refs: 33504d3fe17b4234af02689c88ea3be6
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c067fa34f12c45ebb32dc0e47042ca1c
- **40.44s | G2** Entity state changed: resource moved; state="moved"; refs: b9e48531408a4cfca2e943a6e8653df5
- **40.44s | G2** Entity state changed: resource moved; state="moved"; refs: d0adf5be83c9447b88bbff1eda85d333
- **40.44s | G2** Entity state changed: resource moved; state="moved"; refs: beee766dd367428a95a10c08691fc209
- **40.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:812; refs: 2fd135efb7814dcd91d45b16f9223e1f
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d78b36389cbc406198553d1629fe62c8
- **40.70s | G2** Entity state changed: resource moved; state="moved"; refs: 238fe55a48cf415d9a6cd208e147c664
- **40.70s | G2** Entity state changed: resource moved; state="moved"; refs: fb8f0b3e598f4f79b32e39393aac6b8b
- **40.70s | G2** Entity state changed: resource moved; state="moved"; refs: 7f2608d5490146fa9a2848f27e1038a8
- **40.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:816; refs: 8714b8a347d04213bae827eed163452e
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 47fa8c1e813a4ea0b5d3e220d7a938dd
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: 5189371777a741d7aedbe76fd8c29f5f
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: 808176557b394d348c79894cec40db42
- **40.99s | G2** Entity state changed: resource moved; state="moved"; refs: 2ac33160fc95450daa3bc1954d6d1d21
- **41.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:820; refs: f72a49dc17a742769c545ce1adfcc6dd
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 701204f006f84be49cf9eef6b0e3eb85
- **41.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:824; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 93a808874c26400ba86ee26a128dbf29
- **41.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:824; refs: b4abad279d274a49a87dbb8197735d32
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 669d0f7162de48d8a04eec471aa66bf8
- **41.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:828; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 42.0s; refs: bf29628cbdb04d1f9e43da56854c5ab9, 9bb155dafb944f749d86a634432492fc, bb11f768e8e147abb318477abb94f65a, +1 trace refs
- **41.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:828; state="active"; refs: 2b2cc5ecee3d4ad0acb619f9d798c144
- **41.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:828; refs: ba27d0143eec497bbcb1ce4bd4968010
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 59a5ad5106cd48a284336c3bb4b6cf9f
- **41.54s | G2** Entity state changed: resource moved; state="moved"; refs: 562952c77aad4a459b6d03ada1fffaae
- **41.54s | G2** Entity state changed: resource moved; state="moved"; refs: 17b27752d046405393778c9a3e21da17
- **41.54s | G2** Entity state changed: resource moved; state="moved"; refs: ff7356f804c64ebd80c468baa855600f
- **41.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:832; refs: c2078a4495db47259d6cf5b3b08ebf1b
- **41.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:832; valid=true; value=35.0; refs: 0ec738674597475bacd2f5d96ef25a4b
- **41.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:832; valid=true; value=1.0; refs: 12eb02fa79324dd6889d21c5bc6c1303
- **41.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:832; valid=true; value=1.0; refs: 1c34b1bbfc5344829c45dc1d705225a7
- **41.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:832; reason="extraction unavailable or outside expected range"; valid=false; refs: 90efe2cdd9984b758c4ed2b674301f14
- **41.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:832; reward=0.0; repeated 8 times through 43.2s; refs: 264ce8bec86d4c488f97107f5e25a4d3, 4559100418a04a71b39b42cf7fce0d71, d8440360cd31491eb874c82308720b7c, +5 trace refs
- **41.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:836; refs: 218fd4b75aac445e86b908fe83bda877
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e804c84a72f44d8d904005023ee0fb9b
- **42.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:836; valid=true; value=34.0; refs: f101482cfb31473abf078b0a637e2f16
- **42.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:836; valid=true; value=1.0; refs: b2c8d834b23f4e2281d33fbc546eb37b
- **42.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:836; valid=true; value=1.0; refs: caa50a8975254813a0574ebff7f7110a
- **42.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:836; reason="extraction unavailable or outside expected range"; valid=false; refs: 8b18f6e99fa3401ba9aff18e319530d6
- **42.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:840; refs: 7f4b6e7532c84b9da4a9727792d4eaf8
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 33128b148645443ea99c097a5a6f4311
- **42.15s | G2** Entity state changed: resource moved; state="moved"; refs: f65cfba9a0844c4b9b02b844f8a62b0d
- **42.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:840; valid=true; value=33.0; refs: f87dfc145bdf441bb0706cf8303f24ab
- **42.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:840; valid=true; value=1.0; refs: db01abb0948e486ea6d8ff2bf1b186d8
- **42.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:840; valid=true; value=1.0; refs: 687168a260244792a9aac39d9ab941f2
- **42.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:840; reason="extraction unavailable or outside expected range"; valid=false; refs: 1a2b75b3249a4921a3b768b475c52199
- **42.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:844; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: b6797441663345eb91c8a5e1f1b1d0f9
- **42.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:844; refs: 5df0ef742e584839921571875fbac725
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a9c1a975a6de42a1ab786a6eae1bc1fe
- **42.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:844; valid=true; value=32.0; refs: d3ecfd009693434a854db92556f096d6
- **42.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:844; valid=true; value=1.0; refs: b19beb51726c45ccbc9f4eeaf97a8a4e
- **42.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:844; valid=true; value=1.0; refs: aa7c47232ee243dabdc393688d529964
- **42.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:844; reason="extraction unavailable or outside expected range"; valid=false; refs: 8e1aa08d924b44f8a6751bf1923c4e36
- **42.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:844; reward=-0.3257142857142857; refs: 5332f487a67e4ec2ab40d7039424b058
- **42.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:848; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 8ae892d81a9b430ea478561a59bfe2a5
- **42.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:848; repeated 3 times through 42.8s; refs: 0bafc82e21304c9eb5e733468d4c39d3, bb39c9c7f4f34c8cab4082d2f31c7aa8, 31e3b7c3a1164ef78b05b8721cb2def8
- **42.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:848; refs: e15b08a3ca784e3fbf83a179738671d7
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: d0fbff59fa934189804993878bb66b44
- **42.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: dc682d069d894af6b3967b43d7c0a856
- **42.44s | G2** Entity state changed: resource moved; state="moved"; refs: 25c416b97f174c78abd9b93a630454e5
- **42.44s | G2** Entity state changed: resource moved; state="moved"; refs: 0098699eafd341488b0f6495ac3a4e73
- **42.44s | G2** Entity state changed: resource missing; state="missing"; refs: 30acb856d39748b0a78adbb9eb6eb597
- **42.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:848; valid=true; value=31.0; refs: d1c9decc5e1a4faba6a34a35037e27cb
- **42.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:848; valid=true; value=1.0; refs: 87c6d17160d4426f92252f0e560319c5
- **42.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:848; valid=true; value=1.0; refs: e0de87fe45be48c385de570ccc1e9f91
- **42.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:848; reason="extraction unavailable or outside expected range"; valid=false; refs: 41123a1fd1164f08a58fc9322f3d7795
- **42.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:852; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 80f5c7d5df9744b6b91f5d25a2ca9517
- **42.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:852; refs: 887feee1a7e04955b94fdbe2ac2bb916
- **42.72s | G2** Entity state changed: resource moved; state="moved"; refs: a06cbffc085642cc817a79f0d7ac0573
- **42.72s | G2** Entity state changed: resource moved; state="moved"; refs: d2d38859446f41778d6e1adc29029139
- **42.72s | G2** Entity state changed: resource moved; state="moved"; refs: 278b4be604c8439991111855e614cde1
- **42.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:852; valid=true; value=30.0; refs: 0c7d787e188045c9b22417f2907fd6c5
- **42.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:852; valid=true; value=1.0; refs: 235db569565d4b21bef33cbc64be6962
- **42.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:852; valid=true; value=1.0; refs: 43cb7dbaed554e819855bc867b173968
- **42.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:852; reason="extraction unavailable or outside expected range"; valid=false; refs: 2bfbd0a360c649d89e4d53c8763a9375
- **42.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:856; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 5c72ae867066443cb3a9b1c526987b25
- **42.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:856; refs: 47e0995458ed4a1a805e1c0c5e0cc30e
- **43.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:856; valid=true; value=29.0; refs: 7e9d7826a55344288d22e3680a847a2b
- **43.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:856; valid=true; value=1.0; refs: 3ccd1cc4961a48849f08fc426a4b4384
- **43.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:856; valid=true; value=1.0; refs: 9f192fdd59d345ecbfa18fcc44fd223a
- **43.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:856; reason="extraction unavailable or outside expected range"; valid=false; refs: d1fdc37dd677433fa5df36ca3974d937
- **43.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:860; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 43.2s; refs: 13556a7929b24800be82d6d0d559df66, 69eea6b020994875b9fe21b292a358ab
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 31 times through 49.0s; refs: 2196184802a348cb8c6cae4110deb273, 9635b63e185545ceae7170e506c72103, 680a1472269149098db522e0f0884974, +28 trace refs
- **43.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:860; refs: 8df7b2e2f5b84d99a284c54e7ee816b2
- **43.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 385709aaf0fd4c82a37cce66bc1b9ae1
- **43.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:860; valid=true; value=28.0; refs: 687a70fb8ca94343b4afd3a26a3175ca
- **43.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:860; valid=true; value=1.0; refs: a5508ea53d224c2c9e9cc52b99385d37
- **43.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:860; valid=true; value=1.0; refs: 775271643cf44b6db32389563d1cc01d
- **43.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:860; reason="extraction unavailable or outside expected range"; valid=false; refs: f8e07f1953db4e4898908fb000618b6c
- **43.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:860; reward=-0.475; refs: 76936d83b7e54770b0aace30dfeb1281
- **43.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:864; refs: 4f789841de89487bb595a2985448f60d
- **43.29s | G2** Entity state changed: resource moved; state="moved"; refs: 58475e53b97443fc9a03979a64ed5c74
- **43.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2cde8081cf1345099826b4410263ec93
- **43.29s | G2** Entity state changed: resource moved; state="moved"; refs: 7171b7b74e4a48a4ae30cc7720a45a25
- **43.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:864; valid=true; value=27.0; refs: 97235a32f16a49d69ef836b2830262a2
- **43.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:864; valid=true; value=1.0; refs: 2d3e8d5312d8454b9df4292d84ee96ad
- **43.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:864; valid=true; value=1.0; refs: 11f54e2897684a0f8d9a280026dbe3dd
- **43.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:864; reason="extraction unavailable or outside expected range"; valid=false; refs: 8d25d2d8605b44b08646963e659d2dcc
- **43.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:864; reward=-0.1357142857142857; refs: cff93ea38c3c4eb3af834959b3b77b20
- **43.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:864; reward=0.0; refs: 027ffe6ffbe04809b45493c660a0b2c9
- **43.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:868; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 44.0s; refs: 97f1ee773aa644ba98d54e42c075e28b, f7d8924908554b7e848db793ed16ce05, bc79491b6a4e445789520851aeeec799, +1 trace refs
- **43.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:868; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 47.0s; refs: 25a48363a45f44d8a74cd79c3f761ee3, 597b1b8ccf7640bc9891e8c0b256736b, 261fc9e6597848d784955cd77412a130, +7 trace refs
- **43.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:868; refs: 8585149eb2004ab9a15a28698fa84d91
- **43.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:868; refs: d98bafbed54646e98dc24adcefa559ce
- **43.57s | G2** Entity state changed: resource moved; state="moved"; refs: 8d27b737c0424ba987a7f9f0f6f9607c
- **43.57s | G2** Entity state changed: resource moved; state="moved"; refs: 2b20ce0e8a0f413abf50df952d87f90b
- **43.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:868; valid=true; value=26.0; refs: 49608e74956f4432b8507675dfd82a8f
- **43.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: 347c43a227e24135aae383cbe8357901
- **43.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: 128b67bff36843cdb2966603729f0aed
- **43.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:868; reason="extraction unavailable or outside expected range"; valid=false; refs: fee9e2af900f4b3daea01260ce7014a0
- **43.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:868; reward=-0.14074074074074072; refs: 613e59a62afd4be2a31b5c28fe2e1582
- **43.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:868; reward=0.0; refs: 7fe0627f90d14a5498f6f9d862dbcb50
- **43.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:872; refs: c7c7f6154f0541e3a52efddb1921c833
- **43.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:872; valid=true; value=25.0; refs: 80bd3c928a7d4f61bef60273e6adf6ad
- **43.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 1d9a81ef00df47a1a0fa7a6b86677aea
- **43.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:872; valid=true; value=1.0; refs: 10b0c18af9de4afda73c4195733b71e7
- **43.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:872; reason="extraction unavailable or outside expected range"; valid=false; refs: 4a20dcfdac5b4edea7fde84603fe395c
- **43.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:872; reward=-0.14615384615384616; refs: e8f8e2f4964f40d986359256a5215079
- **43.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:872; reward=0.0; repeated 2 times through 44.0s; refs: ba9f2a8e9bf04fad9056cff80824a2cd, 3300484b9e8a4335b2f46a4dc0e59494
- **43.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:876; refs: f82b73d181844f8a9d1b8be2238f864a
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 87e777039fde466dbb3ef0227e4349a6
- **44.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:876; valid=true; value=24.0; refs: 81c899aebae34e7caa259c7bfdda6381
- **44.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 3892c7f68c3d4360994cec17c32d88ac
- **44.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: a84dd5d513e747358d85dd3d64884893
- **44.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:876; reason="extraction unavailable or outside expected range"; valid=false; refs: f36152ab51014766bb73f20ca400baba
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: 1ca577d3da954587bdad99163f5698f0
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f003314596b845f8b2be43ae805f9045
- **44.13s | G2** Entity state changed: resource moved; state="moved"; refs: dab8cb491ad745a5aaf061c28fe94be3
- **44.13s | G2** Entity state changed: resource moved; state="moved"; refs: 38c59877f0ea440cab03b6006f8094d1
- **44.13s | G2** Entity state changed: resource moved; state="moved"; refs: 77159c77e48840d0812aac32e80bf9c2
- **44.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:880; valid=true; value=23.0; refs: cc68110a71924045bc435395571104d5
- **44.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 6f5dd6646abd454d8f53e59cb7064a74
- **44.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 6982dae2f5d348169fad790c88ee8c92
- **44.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:880; reason="extraction unavailable or outside expected range"; valid=false; refs: 42f9d12967064fd58c7ec5e2dd630a6a
- **44.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:880; reward=-0.304; refs: 41e01a40a99a4a608640179ce58dbeb3
- **44.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:880; reward=0.0; refs: deb61d5aa2324ed3aee26caff9266126
- **44.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:884; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 44.4s; refs: d05047f872954a199e50b99126553348, 9250e33056514ff99a81c81dfe8ed213
- **44.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:884; refs: 3bbb775d84114b8fb976c97474c5ed45
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ad3fb8722c34c0a89488e22b9581bc0
- **44.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:884; valid=true; value=22.0; refs: cf1ac4e499ef40f5aa295ec23111480c
- **44.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 5f3350ef7cfc4a1d81e3d6ed73aa7e6f
- **44.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 10b0ecb9f093462bb3eb565c1218f19b
- **44.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:884; reason="extraction unavailable or outside expected range"; valid=false; refs: 47a4862d9219458494ac58f1685bd910
- **44.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:884; reward=-0.16521739130434782; refs: ec8acff2ba3046bfbdbf163b6aaf8cf4
- **44.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:884; reward=0.0; repeated 3 times through 44.8s; refs: c4eaa13991a242068a98afd051d815ac, eb171d0fd0584a96b103feb9846f34e5, 78ff6a78adc9413280b42ed46c385abc
- **44.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:888; refs: 148d47edf73a4911a99e9bc56024139b
- **44.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 63824b0c265f493eb071d4e7498377d0
- **44.44s | G2** Entity state changed: resource moved; state="moved"; refs: 9ce13dde819a4e6da64bad3ec39c1800
- **44.44s | G2** Entity state changed: resource moved; state="moved"; refs: 7104c1bb3b9b4b0487d6372475992f48
- **44.44s | G2** Entity state changed: resource missing; state="missing"; refs: f4653be7a4d54a749b20040e459a1a47
- **44.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:888; valid=true; value=21.0; refs: d859b35b1fad42d4934e4f54d99b4e82
- **44.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 9fd9e55eecc045d3bd110852dceb0cd1
- **44.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 88390ee78dc44251903133016b378ad6
- **44.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:888; reason="extraction unavailable or outside expected range"; valid=false; refs: 2557ecf9ff0c49dd80c02b358d3549f7
- **44.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:892; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 44.8s; refs: f68eb90270c2406ab799dfb1ac94e315, 334f9a9238b448e1845539d4abea2836
- **44.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:892; refs: 1cb4d25e7b47479d9c58b551ce9a7f1a
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c311fc3ac13542f58943f8f9054b2b67
- **44.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:892; valid=true; value=20.0; refs: 6c030b0d3817425489e1321680dabe3a
- **44.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: b6e9db52507b4cf68ba4e93798f99ac2
- **44.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 75f4a1a1e28e409fa6f31b848f458dbe
- **44.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:892; reason="extraction unavailable or outside expected range"; valid=false; refs: 2e4fe4e6ead84506a6bc7632e43edfdd
- **44.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:896; refs: 9987c52ee4e944759bbfe5606dbb9662
- **45.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:896; valid=true; value=19.0; refs: 0600c75cb46f4635b16c02bbe8c92c97
- **45.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 31c6db263d804cde9c5b784ab4f46712
- **45.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 3a60581f157a4f72be42a5cf794b3349
- **45.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: 5f98bb797325419e8981e3023f492bac
- **45.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:896; reward=-0.5181818181818181; refs: ddd5316d67194f11a85bd5547b244a55
- **45.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:896; reward=0.0; refs: 258e2d1a149649ef896a3097ac6dc642
- **45.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:900; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 45.2s; refs: d31d652db3dc45fcb4648cb76743e37a, 29278c82e1aa46ec9d79ce7f78b54494
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: 415081e1e19a425c8b6bf83401bbe916
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 50da4b270f024a33932e720666bd36c6
- **45.02s | G2** Entity state changed: resource moved; state="moved"; refs: bd4b96d40cca40e7b80768e8bdcf9fc4
- **45.02s | G2** Entity state changed: resource moved; state="moved"; refs: ec9b84276f144deda7281d673e8a4a08
- **45.02s | G2** Entity state changed: resource moved; state="moved"; refs: 4a4ac5f293914774900b8a950441e7ea
- **45.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:900; valid=true; value=18.0; refs: b190b24b6fce4d628915cc52446b00c1
- **45.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 9aedebcf65fe4f4c82b5ef2121a34124
- **45.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: e4d014e7e3d140998a458b6f00bea44f
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:900; reason="extraction unavailable or outside expected range"; valid=false; refs: 99a613c43f744a658ef46a11f629bd38
- **45.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:900; reward=-0.19999999999999998; refs: 54a405bff5d148de86e1110d84cbf6bf
- **45.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:900; reward=0.0; refs: 74f59560f3874b46a49f3b3fafd1275a
- **45.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:904; refs: c0c508ed54b44deea0089e821e14a8ef
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec1ee8b1295b4aa58a5367d173ff0730
- **45.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:904; valid=true; value=17.0; refs: 746c22cfee0f433fbeb4a7354ba28e56
- **45.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 4f7674f937954298a77b4eb4bffceca8
- **45.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: c6eae00ca62f42bd97b7cac834caf10f
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: 3d4fcb1b5bb345489fa3e029876c0324
- **45.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:904; reward=-0.21111111111111108; refs: 7428965a2ec546a9beafcee7bdd07f3a
- **45.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:904; reward=0.0; repeated 8 times through 46.8s; refs: 7e8f5456a72a418c80099ea48bad6c5b, b5bca881ac36465ab243904c06957f4c, b25a541753a04d369f5b45208d2a905f, +5 trace refs
- **45.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:908; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 45.6s; refs: 990fc652d2b34c13bb249dc9e7b1185f, b0b51c0de3ec4e1ba5d18b2b5d208ef0
- **45.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:908; refs: 98faea26d0a74f1bbb442ecc6954402b
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3666c1b6d392425b87ba85a451386572
- **45.58s | G2** Entity state changed: resource moved; state="moved"; refs: 941f7cf117594899ba252fe524d6c850
- **45.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:908; valid=true; value=16.0; refs: 3e6f535fefed451fa07a5d70522317f3
- **45.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 02ba689a555546b5a0a5218e821040a1
- **45.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: d307710dfc974eaf9a83516183a8b547
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 1f1786cf926046ea87c284229078de3e
- **45.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:912; refs: 918f3b9518cf4f59af8b881f5cf58512
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f8486907ae914096966a7321ca1087c6
- **45.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:912; valid=true; value=15.0; refs: 1fea8ae901ce4f799485625fc19ca2b4
- **45.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 78eb345de3e043759a6d45e2eb1f9a9b
- **45.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 16e75070e65c43cbbd99b8ff33ce24de
- **45.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: 7af172872539497bb1f23d485c24fca8
- **45.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:916; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 46.4s; refs: 1ddf7a8d23fc45ddbb1603ed8311b960, f65f6568abb14d18a6f6d04b9b95c8d6, 720400934ad44c55964c315365f3f505, +1 trace refs
- **45.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:916; refs: b6014b5444414c33b2ac3ac1f6d77111
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6b2f4d1f46684b9d8a3e6a84ddb2a3b3
- **46.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:916; valid=true; value=14.0; refs: fec578f669684dab8e7b82b90c52b1b4
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: 93460d15f4ff410cad5cda0ed65d3573
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:916; valid=true; value=1.0; refs: f663f044ec704d6ca94670ec9559b239
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:916; reason="extraction unavailable or outside expected range"; valid=false; refs: 25f37a3527914fd2916ac655d892dd76
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: cb9353df4ce14a11bd05e8e2a1ca684b
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: a1f410f617024131b09bfa8d378fe560
- **46.15s | G2** Entity state changed: resource moved; state="moved"; refs: 29e9ef463efd407c9fb7480269d44375
- **46.15s | G2** Entity state changed: resource moved; state="moved"; refs: 29b9c7181b9f42fca5a8171469ba3b52
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=13.0; refs: c963f640d977461e8ebbbec1865d669a
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: c97b4786290045a4856aecb5991cfc06
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 569e707d05b84ee0a74595bfe627992f
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: dbd0c804bd9e46fa87fc6dde3b595f37
- **46.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:924; refs: a8291e47df964c1fb7b32f006dd8d16e
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2ade19c987214bec8881512d5aa871fc
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=12.0; refs: aab7517e879d465cbfe1a141dd03d7e7
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 840aa122980a4446b98d8e9025b48020
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: d21d39781a3c426992e2be6b5ac78564
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: 288ef171d8a04a42bd67e4009eb9993f
- **46.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:924; reward=-0.95; refs: d18c690bfaf54761820b4ac33537353a
- **46.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:928; refs: 43b5217b7e2c438bb6dcb056ec961533
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 41d7162aab6643d6957d1e5389aa11a8
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=11.0; refs: 124b7586abd949d7958d4810ac436068
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: c5b759f0c97f4ae79119bcdd8a9ced72
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 57b4e3bf71ff4f549686d1eaf0fbce7c
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 0de9624ff4114c3b8d1a5a9f55b560b8
- **46.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:932; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 46.8s; refs: 785b5de5f791450692597df39606b5e6, 2fe9ce736c0a429ea9266c9a77093e4d
- **46.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:932; refs: cdcbeb4c753e40458552c45e7d487cb6
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 538d3e627ef54f1eab5702e3f7caf955
- **46.71s | G2** Entity state changed: resource moved; state="moved"; refs: 737e2459f6134b8baecc84033ba221a4
- **46.71s | G2** Entity state changed: resource moved; state="moved"; refs: e6bf69ade93543cc9112fff87102c8ce
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=10.0; refs: c2a7791e2722468da7994f1f87ec9da8
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: ee361bff7da242c18cdc3f2337cef2a9
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: ac57735d74124d7db57641973a55c564
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: 5d7b37511f244b2f8f662f3b9726606c
- **46.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:932; reward=-0.6333333333333333; refs: f1603c15ac7447bb802b423811f2f963
- **46.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:936; refs: 0fe7826bae914841aaf259ccc5b75e83
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: ebc18c3403f14b9fad7c128b39b69f54
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=9.0; refs: 4680403a6fca4b418177b6040bb09dbd
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 1a24b60c24644dff9fb09e579d7eb6f1
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 79785d3f9afb40c093bef9f00c0d789f
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: 98bbcb75b4824e52b590abec272d122f
- **47.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:936; reward=-0.38; refs: e19cbacd438141af91116cd5663448c4
- **47.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:940; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 47.2s; refs: 0540e37e7c3c4551bce5a6a8c7e4d503, 683212d7027d4ff5a370df0ef2d18964
- **47.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:940; refs: c8a7766b17ee468b8786ccff5dd938b4
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 328efc1b2e0b4bd2852290bbf04a30f6
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=8.0; refs: c6a2dcdf70784dc4bd098a28dc4582c4
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: d0aa8731709f4b77ad774c346221cc7d
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 15dbdd7296a84b24a8a848d6f73eb3eb
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: 8c70f26b133847a1965442fb1fc8badf
- **47.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:940; reward=-0.42222222222222217; refs: 801c69111928473d89a8225c45dab93a
- **47.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:944; repeated 2 times through 49.0s; refs: 95ce894dc7774ac7940146106c6dcd6d, 0b765740c8354abc9b7048f6661a9e96
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: ecc13aadf7474c0ebca5ab430e3326ba
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: e6fa98cb33964ac58d4e6ec5e38c1ac5
- **47.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3769cf7ab1e1493b92b91e068b90c944
- **47.28s | G2** Entity state changed: resource moved; state="moved"; refs: 765232893acd4031b23b4c8072b18f80
- **47.28s | G2** Entity state changed: resource moved; state="moved"; refs: 5077165559ef41d8b7d6724f626e5b72
- **47.29s | G2** Entity state changed: resource missing; state="missing"; refs: c164753a0c244d3d9b24924e5fedc574
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=7.0; refs: 7d25a8845cb64040a7a25871e0405873
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: b76ed1d18ba64bfc9b86a8d0af519c63
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: 5bbcdfc7997a4a67b595f2883a491708
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: c12dc5e2435e4eb6927cf1a4fec27086
- **47.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:944; reward=-0.475; refs: 83bac29572214ddf8e8022b922bfa25a
- **47.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 4499cf294c074694bbbec46268ef6a63
- **47.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:948; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 49.2s; refs: b71da546d1274273ab9ef2c8087b63a3, 86f119f01b144d7e92f12b02bd88e1c7, 9cab02bd98f64fbca67f579078c9f4c8, +7 trace refs
- **47.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:948; refs: 977e763822644051a3daf5f1e1c72e67
- **47.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:948; refs: c475014afde047919146a659ce4c8f61
- **47.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:948; refs: 5d4536a800044633b9259269a496febc
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7fa8af8a2b8b499c820eec8faa951f41
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=6.0; refs: a4d48f067a04458d9d283f76baaf89c3
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: e8139898f8944d48a953b3938c133c0e
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: d2a625818cb3464c93953309fa810b21
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 4b8316d59ac949f4b1565635c3fc2951
- **47.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:948; reward=-0.5428571428571428; refs: e0186cb16d034d42a569f07000634087
- **47.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8aeceb9a19324b1fb774ab9152f47adb
- **47.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:952; refs: 2edd48507b094b6ba4057fb514842dee
- **47.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:952; repeated 3 times through 48.0s; refs: 4892154a52064447819b979495771682, 1858ad61792b49e29173cb6d2c4464f1, c77d0caa320b4417b4614198e07907d8
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:952; refs: 3c6158b025cc47828d716668716078be
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 3a7aea2c8a0448129d5e1a90db3916d1
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=5.0; refs: 9a943c0fb2cc448abea7adb72bbe0f14
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 661ebe3e68a943438a1edb16f6c029a8
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 986c8b4054f64b08bc679242de710f31
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 4b39c74ce3234dd09a6db599ee434105
- **47.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:952; reward=-0.6333333333333333; refs: b56f77fc13424d5298d8f3b7338eac74
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: cd3d43f26e344b2d915a5cb2ee97f3a8
- **47.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:956; refs: 865c9aadc0824b41ad44ce4ed32dec87
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 452a49f9ecf141dcb2fc3df0013b9ac2
- **47.89s | G2** Entity state changed: resource moved; state="moved"; refs: 1c79ab11f3c84261af149edfda35fcf2
- **47.89s | G2** Entity state changed: resource moved; state="moved"; refs: c42f459826c54e6fb743f56e6331997f
- **47.89s | G2** Entity state changed: resource moved; state="moved"; refs: f0efaa9494354a8b9f6bdf72eec51447
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=4.0; refs: 2a0f228bd94d4b2b970943996f62f546
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: e508fa401de841398022ae01f0aa0bd6
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 22d10fb9ac1a4f86a6dac1b9f4ef4c54
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: 52c94435a58e4bd69c8d37f025fa2f34
- **48.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:956; reward=-0.76; refs: 19e12514903940fc930a8ab956ea2ac3
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ea90397efaaa48028ed1998033ef9a00
- **48.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:960; refs: ed219935e4c344c49891a07aac475d46
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 617014ab18354dcc9895f9d5a98a4e20
- **48.17s | G2** Entity state changed: resource moved; state="moved"; refs: 2fb8f9b667bd4a2e82a76306ce098b10
- **48.17s | G2** Entity state changed: resource moved; state="moved"; refs: 9f44ef3097ef4a67909d24e447888d27
- **48.17s | G2** Entity state changed: resource moved; state="moved"; refs: 65d76053518d4b548d6904d0d0981f3f
- **48.20s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:964; reason="lifecycle_state_not_applicable:active"; refs: 5dd8c6501d2648bdac3f238237a7d37d
- **48.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:964; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: fa3be3730bbe42e5a4b5a403dc06beb1
- **48.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:964; refs: 6b3cee2c53c04342934e878db40d734e
- **48.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:964; refs: aa717603c7ef47d58345444c6ca6254c
- **48.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:964; refs: 4a16bef34f0c4b0297697d8176468f28
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: b0c99c97a7c846c3b4e893a1b5a59210
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: 2eedfee20f174d2785506325ae620d0c
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 0b1383d339a24ba59897865299819657
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 35de6bba54ee4fd190eb3dcb963d41d3
- **48.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:968; refs: e309fe0f03cf46e08a80e325b0c99e7a
- **48.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:968; refs: a909bcde152d438d9f5eb83874050125
- **48.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:968; refs: b850beb873184c6880885c964dfd8451
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 9034192636b54394936e88d00cb39b39
- **48.46s | G2** Entity state changed: resource moved; state="moved"; refs: 1c6a14876ba04f70a179de271bc32845
- **48.46s | G2** Entity state changed: resource moved; state="moved"; refs: 1c6314f6525d48939340d108893f5c4d
- **48.46s | G2** Entity state changed: resource moved; state="moved"; refs: fa1912f6eba74707a287bc2d157307d2
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: b8be264849c24be197afd999e7f03824
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 077a3e708c4b405bbb512a92e484982b
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 3cd01e122320421db7cc4f8393e84c26
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 38248b6103084625b02bb2deb7ea8404
- **48.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:968; reward=-0.076; refs: 49e04e2682284c2ebbea5fc1fecac679
- **48.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:972; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 01a1d985360d409782fba7501487a466
- **48.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:972; refs: 32659a4390754641902f31dd7122c885
- **48.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:972; refs: 872464e7405b43ec9f1f8656a5f85697
- **48.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:972; refs: 7f10e52385934327a82659b9e8b21111
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2fa78546400547c3a96cc2d4b683f402
- **48.74s | G2** Entity state changed: resource moved; state="moved"; refs: c1513768c6a546d481ef692ddf4e1d5f
- **48.74s | G2** Entity state changed: resource moved; state="moved"; refs: d8dd6f08ea044add907ef34c6a6c1bc2
- **48.74s | G2** Entity state changed: resource moved; state="moved"; refs: debbd50986a04ff98a42ca25e71aea24
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=0.0; refs: 25ee37d43ae84aeba3a58bf4ad0179a5
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 73f53bbfbd724e96994dda96c14333a4
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 3000d2f703c44eeaab17c737b927308b
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 8ccb711ac4814fe88bcada6d5aa3d842
- **48.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:972; reward=-0.076; refs: bdf362f7a3fc4b9b9bb79a06b142f293
- **48.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ee15ec3cf0bb401b909c63868f48b261
- **48.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:976; refs: c9d9583265a2452593b4b26ce2e38934
- **48.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:976; refs: b1f7987047664b83ad611c2054a1d5bd
- **48.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:976; refs: a4fd46ac9bee46c3b57699dd6813ab67
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 59abf4b5374749e8a84eaa20e90c0bff
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=0.0; refs: 5ad208484d03447bb6d6014b534919bd
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: 4fc97972fc84414ea58b34324c948757
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: bddc7ba250914afcabef113c3ca129e8
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: ac112812d3fb49fbb120ebe399686fbf
- **49.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:980; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 82b86b74753a44569bc094a4035f3676
- **49.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:980; refs: 476315926a854d989189f373469ed348
- **49.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:980; refs: 2503e2b3f70842d48478941bd984c249
- **49.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:980; refs: f6381a4c06b74d97a6d64499b4cd98ae
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 7e30f8df713d4b6489d57a1f3013e174
- **49.03s | G2** Entity state changed: resource moved; state="moved"; refs: bb97eb082fb84d009b7ef30e1aac3d27
- **49.03s | G2** Entity state changed: resource moved; state="moved"; refs: cb2641235eeb46a896b21bdc23a18b5e
- **49.03s | G2** Entity state changed: resource moved; state="moved"; refs: 7081dfb550e6471f8d1c3ef391ac1ff3
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=0.0; refs: 6ba8e0cb32d44f689a55069b1c4e4b0f
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 5a055f9d4ed842e4b8b68696cca37261
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: ec4b75276a244e5f8c581cd0e42b1c6e
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: 0d26813ee336494c847b58e76bafd47d
- **49.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:984; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 49.6s; refs: 2612cf3c755142189aa38a8751b6bf26, 3bcb4a8181c949c19cf3733e5311e04a, b35afa21f3bf42558988b3ea54c88d4f
- **49.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:984; refs: 13376edbc4544ff18a8252c3983122e3
- **49.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:984; refs: ecb26df04d49465d95b90210f6240abc
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 49.4s; refs: 40faaf3189174989967800d17196bb19, e27fa9bc330d43659ec8588cf8ad6181
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: d70ea4205c7944fba98e4b00eb4c7caa
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 168b976ad01f4344a67c5464a3e547c3
- **49.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2b2da81d77ac4542b3b5f6802515b691
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=0.0; refs: 9db1518589e44f73a312f140f0a44e91
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: 5da63640d55b4803b1dd23651a705b49
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: edfb35ac37b74ffc8e107386c448a3ca
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: a528a26c88034d8590a057e93af0ccc4
- **49.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:988; expected_effect="produce the documented effect of ArrowUp"; repeated 29 times through 55.0s; refs: 5b7426e6a72e4abf905e42fb33e0b4aa, 6757c69069a348e9814e559867997683, 90116541753c4a7a97192fbbf59cdbab, +26 trace refs
- **49.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:988; refs: 9a5dab1a63cb4f05b86d2b5c18ba4d10
- **49.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:988; refs: d4b7b890ff72479d9cd5fbe39ac3853c
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: 18e112bfc4754c839af19c4e48754e8e
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: fc38704049c84d3f9a76b75f19ece6b7
- **49.60s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d3aebc6548034e43b037d2b319d5aa47
- **49.60s | G2** Entity state changed: resource missing; state="missing"; refs: 9979c7a0aa8343358ce51d4dea53fc6e
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=0.0; refs: 307299df336a4b739d0a622315729610
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: bdcc61e1e1e64649a65c323de0b63936
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 9b1e4b16143748ef9719559efce3c21a
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; valid=true; value=1.0; repeated 2 times through 50.0s; refs: b6f4753a0d90401ba76e6a1c751d91b2, 91eab16001d34fdb945cfd6f3796e680
- **49.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:992; refs: 8a07f9b1db944bb7afb35f0d0f59fcc0
- **49.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:992; refs: 9c66ac8813e74f3f81678beb10500415
- **49.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:992; state="success"; refs: 811b1248a872480babef1742c754880e
- **49.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:992; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f3d473d0f6ee4c84b2a36c1292151f13
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 4f37442279b6470bbb261097ac1a7035
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6262b9f0a6c1421ca21f0911e64d753b
- **49.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: d4d5c8595a604ca499bedc4c6be47469
- **49.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:996; reason="lifecycle_epoch_or_applicability_changed"; refs: b14eb40538e342f58975fa16a058c253
- **49.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:996; reason="lifecycle_epoch_or_applicability_changed"; refs: ba183d27d17f4dd09bc73416a82c44eb
- **49.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:996; reason="lifecycle_epoch_or_applicability_changed"; refs: aacd8d290d9c4534a2cf8c707658af35
- **49.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:996; reason="lifecycle_epoch_or_applicability_changed"; refs: bc9823a23e254ab4a02dd654beb92d45
- **49.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:996; reason="lifecycle_state_not_applicable:success"; refs: a28790d5b33b415099bd8ba7fb8ae503
- **49.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:996; reason="lifecycle_state_not_applicable:success"; refs: a6cf06879e4045c9bf7b84f0e7c3cc09
- **49.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:996; reason="lifecycle_state_not_applicable:success"; refs: 850c855aa25b4663a9d3824f7dea63d1
- **49.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: ab634925988b49e1bdc87437879e9876
- **49.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:996; refs: 3eb01fea5b354cb6a86ad356270380e2
- **49.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:996; refs: dc94a59cc8194a92b854fe0b14d6887d
- **49.80s | G2** Lifecycle success; obs=gga-1:blarglike:996; state="success"; refs: 0d37bf0f48484e058b0f2c462b3d125b
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 50.6s; refs: d89bd955c05641fcb8cc8e72348c1f40, 36ae683c90b2466bb4337b254be7c224, fceebcb25be5471a814f89b47d6ef4d7, +2 trace refs
- **49.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:996; refs: 65fce46779084f228ac934bd851936ef
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8899d25501d0438f88e5929ef0a00fc7
- **50.00s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:996; valid=true; value=true; refs: 6be9be875a2045ecbb46b447902f603e
- **50.00s | G5** reward.objective_event: mission_success; obs=gga-1:blarglike:996; reward=1.0; refs: 3019ea436e934dd3b7ec1269106f0183
- **50.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 51.0s; refs: 48fec243b88a45e0a8a1c25aed1edf52, 25cb3fc3935a4585aa76803b2ffc3c53, 495e1d3878574107ba2d83d499553e94, +3 trace refs
- **50.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1000; refs: fac8a680e5964bddb34f4d59e52ebfad
- **50.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1000; refs: 8e9f44189f9d4851a781f8bc215adc53
- **50.00s | G2** Lifecycle success; obs=gga-1:blarglike:1000; state="success"; refs: f85f41409c134fa2a22742931df783fc
- **50.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1000; refs: 3bcfca43b800420584de3ad061e83c87
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: a802b9836d8649909b8ab385999a7445
- **50.20s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1000; valid=true; value=true; refs: fce1b7c4c65a40688d99040abfe62d19
- **50.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1004; refs: 53093011af8a458ea39161db764e8402
- **50.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1004; refs: 0fd18a62c2c64f359a55f3b93c1c0cc1
- **50.20s | G2** Lifecycle success; obs=gga-1:blarglike:1004; state="success"; refs: 5698a1eaad484e7db17fc65156188b71
- **50.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1004; refs: 3196fc313a7841d1a3e6dd2839c21a05
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a205d4b36382499a9999dc9498062506
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: e1bb3d546a824922b0a4b14ecdd85fbe
- **50.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1004; valid=true; value=true; refs: e41e74d7c7bf49a3991cd51ff7351a4c
- **50.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1008; refs: e29e803f1e9f41b18e0e7f338056a9e4
- **50.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1008; refs: 0ab8bbf019cc4416a1a341e93fc2c6b6
- **50.40s | G2** Lifecycle success; obs=gga-1:blarglike:1008; state="success"; repeated 2 times through 50.6s; refs: 6609a3db24f44b42873b8822232b7409, 843f84ae8b6e42ae903dbad3e7119948
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: 5b90c213c03a44de8d42322cca40d5a1
- **50.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8a6a7fb804b047c18d5127a0f9d68b9c
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 58d84445153d46408daced1fc75c180d
- **50.60s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1008; valid=true; value=true; refs: e9cadf28891648278ad4e8da06f983f3
- **50.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1012; refs: b62e7bc3f85343d48681388f0798d798
- **50.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1012; refs: e94a0055ad3b4399b8285e85a342003a
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 2acb91529f264651826d1fa4bf028525
- **50.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10745, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="cpu-provisional:gga-1:blarglike:10745"; player_identity_confidence=0.0; entities=[]; refs: b4b68ca3e1e34931ab9ee9225d8d7e3a
- **50.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: d7358f7262c145ef915d925882a54de4
- **50.80s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1012; valid=true; value=false; refs: a96e4aeccd1a4df7b15ddd63b3a4239f
- **50.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1016; refs: 6be410b77ad74b24a3bca0f7c42253c7
- **50.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1016; refs: 07b7e9c3dd4642cda39c2c2b9bb750d5
- **50.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1016; state="uncertain"; refs: d56d1ae1404549159ac8c0a79eb417d4
- **50.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1016; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 54.8s; refs: a1ccf60a10514d15aca1c26d901b43df, 5f58b5b384a54df09d0c0baa92a3b04a, 0b6954813baa4ea5996ffcde909f887e, +18 trace refs
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: 9560a4f7a51641d39a72cf380f5d5220
- **50.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10786, identity=0.10, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="cpu-provisional:gga-1:blarglike:10786"; player_identity_confidence=0.1; entities=[]; refs: d9353a1991224e969567e0686080dcc0
- **51.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 38802e64fc9945688ca85d9f48a0a063
- **51.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1020; reason="lifecycle_epoch_or_applicability_changed"; refs: bd736afa44a54f468f4562a08911389d
- **51.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1020; reason="lifecycle_epoch_or_applicability_changed"; refs: 7eea3f68a9a54a16995007518105b879
- **51.00s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:uncertain"; refs: 0ea378855db8466a84873d4981204be9
- **51.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:uncertain"; refs: d4e5537ca6754d658472e7b55a6b2309
- **51.00s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:uncertain"; refs: eaccb48de6884d938fd2d5d3eb9fb6ee
- **51.00s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:uncertain"; refs: 7262882239974d3eb5c6f00a53c298b7
- **51.00s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1020; reason="lifecycle_state_not_applicable:uncertain"; refs: 58d78d008f16402bb1a9b19e191c7930
- **51.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1020; refs: 582506b80bba471582d35f0f94ab6e94
- **51.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1020; refs: f26905812dba4dfdb04df23baff87d23
- **51.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1020; state="uncertain"; refs: b288de2d3a8743b483ee12327d0a9577
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: 6a5c743d5d4f445fb4e324e2b1800c3f
- **51.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10846, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="cpu-provisional:gga-1:blarglike:10846"; player_identity_confidence=0.32; entities=[]; refs: 781d21935d424091a0f40ffee53743dc
- **51.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1024; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: b6eaec74f1ee449cb06778dd5de921e5
- **51.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1024; refs: 13c068b0e95f4521bb414257dc6103ab
- **51.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1024; refs: 818c5e4f27274d0ba979597055293050
- **51.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1024; state="uncertain"; refs: e239587957584fb7a9cc5d2a0d7fb201
- **51.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1024; refs: 528a84721c46491eb578a95c37223c2e
- **51.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:10846, identity=0.32, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:1024; player_track_id="cpu-provisional:gga-1:blarglike:10846"; player_identity_confidence=0.32; entities=[]; refs: 8a71a5eb5b7a4a9a986b226630357c71
- **51.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1028; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 51.8s; refs: 470872a0a4cd41639da4218d97f32b11, def7135af9b34f92a43013a601765263, d0b0fc07f96943c98e41be523a4b5a2f
- **51.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1028; refs: 49776f314d4a48adb522fa42447a7df1
- **51.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1028; refs: 9dc3aba8feeb428386a00381608bd950
- **51.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1028; state="uncertain"; refs: d229cff1ff2a434a914aba8d3eab9e1e
- **51.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1028; refs: a4a008d035f74a92a5bf25b116513eda
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 196ada7352314553b5eec8faeebc79cd
- **51.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1032; refs: 07205b87f6224968a13bb4c9b3879573
- **51.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1032; refs: 8481c65f581f44bf8c6673a291e7d907
- **51.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1032; state="uncertain"; refs: 4ea3572ba38d47f89104b1a802ba3888
- **51.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1032; refs: a1f9fbd5dc43442896027ca9d26e6e55
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: d8a1c95b45014e318bdf5e7d4bc380c8
- **51.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1036; refs: 4a34b8a2bf92419bacfb630eb368c157
- **51.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1036; refs: 34de4d483a6a418bb2dd9f15161e4982
- **51.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1036; state="uncertain"; refs: 3285831c15344de8b77fbcaa1a3e1695
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: 1da05ce3ba1b417cacb34b4dbb141359
- **51.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13832, identity=0.07, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="cpu-provisional:gga-1:blarglike:13832"; player_identity_confidence=0.07; entities=[]; refs: 16f3852eaa414fa0b741e778c3447328
- **52.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 52.6s; refs: 5551eca329ea47cf8d84eb3456fc6ca4, 76dbc2bb082d4f73b4828ccf05a6052a, 5d5efa64c53d47f5bdd634d586112a3a, +1 trace refs
- **52.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1040; refs: f17a0627af614381a35a315d4ae8e4bc
- **52.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1040; refs: eaddbad2a2b94f18ac9e4929da24ca1b
- **52.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1040; state="uncertain"; repeated 2 times through 52.2s; refs: 21ff5a9a98fc45f3ae57beb9b24bb2f7, 6aadf006f2e74e40bf219aa61de82d48
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: 3a14f7419a1b4c81a9c1301df8beeb86
- **52.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14446, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1040; player_track_id="cpu-provisional:gga-1:blarglike:14446"; player_identity_confidence=0.22; entities=[]; refs: fd1db11eba7f47fba68c63be5de01e53
- **52.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1044; refs: e1ca334f47d84054b5b944c217769ccb
- **52.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1044; refs: ee5d49e60cbe49bb8de5d222268fc8ac
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: 59b587d419524c4c8c7c64c345bcbcad
- **52.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14534, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1044; player_track_id="cpu-provisional:gga-1:blarglike:14534"; player_identity_confidence=0.45; entities=[]; refs: 2cbd7ff680ca449fafed035a88b64e6a
- **52.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1048; refs: 1420fb13dfe54a0cac0b23c519229125
- **52.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1048; refs: 6d99cbe1b0ac4fbe8cd56370dc96659b
- **52.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1048; state="active"; refs: cea9fbf4e5cd4a02aa81ddeee24c9e5e
- **52.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1048; refs: 94439ecdb95b4871b8f2be88c3296ee7
- **52.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:14534, identity=0.45, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="cpu-provisional:gga-1:blarglike:14534"; player_identity_confidence=0.45; entities=[]; refs: cb61485efb5847bdbf823a966c91215c
- **52.60s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:1052; reason="lifecycle_state_not_applicable:active"; refs: f00656888d694f128ca401270d6e1901
- **52.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1052; refs: 2efd8751a6e44156ac25e49a96d1c8e5
- **52.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1052; refs: 7dfcadf2cb344e3590d1c129225dffe1
- **52.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1052; refs: fc72911e2d574646ac4581e779bcc34f
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7356fa8b68c54eac9defbb3252954538
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=43.0; refs: 1541b328c7e94f28acb11e7952c1fd5b
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 2fe8120690fd4e1e81b20b729886e52b
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 5302e22b5b7e4eaf9594b029a25df5df
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: b4d869cae9c445e6bc5f6aa14244e766
- **52.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1052; reward=0.0; repeated 15 times through 55.6s; refs: d90ac12e8c5842a9b35d2b815b97f6b2, d082c47c04154f4fb0263e58b66a80b9, a855762d6c9f4dafa299d2cc2b75fa40, +12 trace refs
- **52.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5005ea1dc13f4f5eb219289b93c3f1f0
- **52.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1056; repeated 2 times through 53.0s; refs: 1232218958b24aeeabc6da6fadf907a5, 1f694eba1a97473a9c420f36b8214daf
- **52.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1056; refs: 7525acac7fc04c53abd5e35f20cd1c06
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 040079815bab4359acb46d1b807c550e
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=42.0; refs: 22602298019a401ca0aacc40e4fc57b5
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: 5ff8b84e04914998af7ab43da2e08922
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: e865dd9fe61b43ccbe24edafbd7a6141
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: a3b3ffb137fa4e908a3a5ebd4e18414c
- **53.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1060; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f5b6431254634379ba17a02668934b8f
- **53.00s | G6** Learning update: context_reused; obs=gga-1:blarglike:1060; refs: 121759a027e8454e979544629cb979e3
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: e3b191f3471045678d39ad349f057994
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7745234083604f2bb57e50bfdb63652a
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=41.0; refs: 8a9d49c29c9243aeb57f9f4cfa81bf7f
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 895bbcd0e42643f797fbef1ade98a268
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 56bf936f87d245809fe250131c4dfc55
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: eafb311edb3a4c75a4caed78779c5435
- **53.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 9ea9ff092fa44f10b6a806ce5902d8c2
- **53.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1064; refs: cb82dbb567d244099d5ca5223c2feaf3
- **53.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1064; repeated 2 times through 53.4s; refs: 706e7636765741e4a57eab94d1d4ddf0, b46f6b077c4e4997ae0a65b95ea9b3a9
- **53.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1064; refs: 29e0ed76e27a4378a19f4aed3e13ab39
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7d7a02e5baed4b12a13f529444e38fc7
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=40.0; refs: ed44e97589b94a0bab72c59c6f4fe36c
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: a77c0c77516b48dea1fa9bba202b4ff6
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: f369bb658c9c45208fad524b7aa19b35
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 63abeb69bed34a68b11396a1e6c877e2
- **53.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1064; reward=-0.22799999999999998; refs: dfcbbf4535a64b09b29e3f50cf60cd4a
- **53.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1068; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 584e548a50644308af23b421d746e6c8
- **53.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1068; refs: 937105758cdf4494b6d3e42826e66be2
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: c4c1b5c8bf3f4b319a1c5fb14bbcdeb8
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=39.0; refs: 8c41785692f74504883a53f8d4f7d4cb
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 49d774a19e534e4a8dc99d898c4883cb
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 7a35032c601040e0b5a0e98bff14a104
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: edf919c62e6f4d7b9fc4ebf82ef56790
- **53.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1068; reward=-0.076; refs: a96a9d5416d242f392a1fb9b3685cbd9
- **53.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 53.8s; refs: c1e4f6ac871744f9903e5194c1f980e0, d7e82a2e860a4a6d8ad6de536bb66550
- **53.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1072; refs: 006ce5423091410cacc489e15d503bd1
- **53.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1072; refs: 66b13b72919f4902954777a5e355c84f
- **53.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1072; refs: f4b7f09fe295443f8c80d2db3592ba79
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 79007cc0e97048c8b639c57bc59610a6
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=38.0; refs: 5e15cb9d404d4797a0f886c25cc9b0e2
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: b04c94edda11475aba75def16b5e5e8c
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 2e973a9e35ad44a294cdabeebd66cbd9
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 107e0e5f66cf43b880cb76ea9d096f15
- **53.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1072; reward=-0.076; refs: 9bee07360ac143e08745cf381eb9e3bb
- **53.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1076; refs: f6ef6b04877d4a6d8334c86cdfc2c578
- **53.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1076; refs: d0dbbce261d045afa25ea56a4cf5453b
- **53.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1076; refs: 6590485fdeb8494892412945805cb7db
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 49673e11771841b5bab2d7042fdb5812
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=37.0; refs: 1c484d3c9f744c4fb7a06f4dcbd867b7
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: 800c2a21ede2465797d0454e78c32f40
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: e9ca203887294e0c99527ec264323d48
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 6a1c62875e6549cd9de30edd5a880bc7
- **54.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1076; reward=-0.076; refs: 7ec93f10fc44499cb3447a44a632ef7b
- **54.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 54.4s; refs: be2e5a5edcc2471486d2c3563882704a, 52c29c46909d4f689778686862019f8d, f6a4cdcb22a345e7a8f74e59565a0883
- **54.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1080; refs: ed14cb629ed74666afc0e5b6d60cea85
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 7b90a7910d1d482db119cfd0ba323298
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=36.0; refs: 03bf2f5a46014debb62b22c0babd1a34
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 07485167a66a4180ac14ebfecedfbff0
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: 76ccc2e4d77846b2bbf247ed14358b6f
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; reason="extraction unavailable or outside expected range"; valid=false; refs: 3aeca4c4c07b423597a983ddc3c7d841
- **54.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1080; reward=-0.076; refs: 7db567e6e01547478b9fc16d6da184de
- **54.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1084; refs: e68c851ab94f42c988e03e46524b8992
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 5f39353b53f041e8a53c34fd7ca03386
- **54.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1084; valid=true; value=35.0; refs: f108846011524715a4928dc4b8c913b8
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 2c51b44f3af04f31bf20f0302a503862
- **54.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 7f5d212760364e7581d4a0258a7b1aaa
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; reason="extraction unavailable or outside expected range"; valid=false; refs: 24b7c80836bc46c5b72c4a363858f519
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: 84cd607644d149d8aaddb41fab3679a2
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f0fff00378654d85854e5f4baf3290e2
- **54.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1088; valid=true; value=34.0; refs: d16731e1ad78416d9a303e03d5ba65d0
- **54.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: 6f75ecab549347338d9d0d140b6cb165
- **54.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1088; valid=true; value=1.0; refs: ec6522364f6e4c0bab145a7dc03d7071
- **54.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1088; reason="extraction unavailable or outside expected range"; valid=false; refs: 96ded90532f8485dbe63e97594e9e15e
- **54.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1092; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 54.8s; refs: 38d57b0029fa430d9a162dc5b402808e, 543426b4b34e40109fecd97bd5c92600
- **54.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1092; refs: e9d415f24dea4530a2071d6e696ec8de
- **54.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1092; refs: 78875ebee0534835a66e1bce475c4fce
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 60006594b4554c149ac241cb72791458
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4a018cf77b4c4563a6475e4f608f7965
- **54.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1092; valid=true; value=33.0; refs: e90ee9cab5d84070b9e7cfd1816010cb
- **54.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 379482cf53224765ab3feb86285ff816
- **54.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1092; valid=true; value=1.0; refs: 38a9e3025bfb4fe2a3b2f59f7f2c96f4
- **54.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1092; reason="extraction unavailable or outside expected range"; valid=false; refs: 312cf8ff4adb4289a70dcd73cba43de3
- **54.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1096; refs: 31158e4290934e4fb9f4b4ab0ee3d993
- **54.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1096; repeated 23 times through 59.8s; refs: d59ceba64ba9416089de7068b158c06e, a76c155a99f949cdbb5d18ab8ac6e649, 198ae806e0354139af077d4e8d0bc767, +20 trace refs
- **54.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1096; refs: fe6db3fd0b80489a81eadb16b4cae6fb
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: a87e4b0082b8471e860fd3f0ceb78741
- **55.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1096; valid=true; value=32.0; refs: 8937efb2fc0141f5ac339a36013fda4a
- **55.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: b93a88b4a0d249909e9ce2745bbd3427
- **55.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1096; valid=true; value=1.0; refs: 375fd7082cae41259008de8d7089560f
- **55.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1096; reason="extraction unavailable or outside expected range"; valid=false; refs: e291d1f5f5e0496fa479ac19b6fd5140
- **55.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1096; reward=-0.304; refs: 7a2a7142f9b443c7b5846f3b85d21010
- **55.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 55.2s; refs: fd99a28f804140b4811e765dde3c6736, eda6562788ee4e5f968b16b86211db9e
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 59.8s; refs: 8dd4e762194d47e18bfbd81205076675, f78355cd8f164158afe23bbc0258b98e, b3f11287bfb144218b3ce980a7f133ac, +22 trace refs
- **55.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1100; refs: 60a631d3a497417f9e0cfdde751d70e4
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: ae5b8adb7b0f4acd995a4167e7701fa5
- **55.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 70ed6ba2cf9246229462c4d030e435bd
- **55.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1100; valid=true; value=31.0; refs: 57200a32a93d455dafa38a71795da368
- **55.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: ab52a45d8ff34ecc9c8e08f760a2bb60
- **55.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1100; valid=true; value=1.0; refs: 8a4b8a43500c4a408292e9cbe4de3916
- **55.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1100; reason="extraction unavailable or outside expected range"; valid=false; refs: 8c6c7639ff77441f9ba551a4df5c4258
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: 5e3b6cb4eda0484e882ce8a19872ccd9
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5089b585c32b477db58454789f3bd647
- **55.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1104; valid=true; value=30.0; refs: b367a78870314b32a2ad91b96331a835
- **55.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 76aa9d4fbf48479389c416fdd968f668
- **55.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1104; valid=true; value=1.0; refs: 02c190fc77534a6fab70bcee7c5009fb
- **55.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1104; reason="extraction unavailable or outside expected range"; valid=false; refs: 80fa0b9b3b3547b584aa6669ca689bad
- **55.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 55.6s; refs: 8365a56e688449209e5319e098d839bd, 47482f0799a14e0ba66df5984c9b479b
- **55.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 57.4s; refs: d9772446dee54554a7028db4356ddc56, d31b87de271b4b5a9fc1130f53edfa70, 95842777fd334001af5339e13a9f41ef, +3 trace refs
- **55.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1108; refs: bee8925f79074660a49bb2706075bbb0
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 09f6b1a0264349b392d5be8b22980209
- **55.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1108; valid=true; value=29.0; refs: 7c976cabf8df42bfae6cf2005566952a
- **55.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: a35fb8a2739a4b5e857846791c224448
- **55.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1108; valid=true; value=1.0; refs: 6c4c12485c74408795a4440cc1599552
- **55.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1108; reason="extraction unavailable or outside expected range"; valid=false; refs: edc63bb4233c4339b7d6934ca7d497cf
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cb6664ed6bbf4b30a526c7c09fe02cff
- **55.73s | G2** Entity state changed: resource moved; state="moved"; refs: d50385652fba4ed596d67d10890db2fa
- **55.73s | G2** Entity state changed: resource moved; state="moved"; refs: b63220a848e24966a73b8d1ecc609ea1
- **55.73s | G2** Entity state changed: resource appeared; state="appeared"; refs: 74a66bf5656a47ec96cd3eb20c2549bf
- **55.73s | G2** Entity state changed: resource missing; state="missing"; refs: eacea9cff64d4ba5a293dca7f2cc3f3b
- **55.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1112; valid=true; value=28.0; refs: 1ad4f57abef546b9965cc117a9b54dd6
- **55.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: da0553c26fcb480e9829cfc59476bf71
- **55.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1112; reward=-0.304; refs: f6a3ec3fef0d4c278603040383867bad
- **55.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 6 times through 56.8s; refs: 957fcf4885274a9cbe2c72ec8ff200b6, 51538f780c414b148ae4cd2fd5dc63c2, 086a17922d844ec6a64fb4cda5d23354, +3 trace refs
- **55.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1112; refs: 9092be778a9c47a49f5647770f1a85e2
- **55.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1116; refs: b71123710088412cbc6fb93f871cde02
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 8ad64f2befec446d95f190c2dafd33b2
- **56.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1112; valid=true; value=1.0; refs: 48e31689cffc435c8e66d2074f9b3665
- **56.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1112; reason="extraction unavailable or outside expected range"; valid=false; refs: 2627f8dfaec649f49166e151b442c177
- **56.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1116; valid=true; value=27.0; refs: a141bdc8e0724bcab4f4dfea4831d573
- **56.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1116; valid=true; value=1.0; refs: 22f8b0ea385c429b80aa7ba2fc3ada61
- **56.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1112; reward=0.0; refs: 6b47e5693e62422091f33c2e7ed85af6
- **56.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1116; reward=-0.076; repeated 2 times through 56.2s; refs: 41c6be8e620e4487bace7b87723d7ffc, b2945c707fb04f11a9d2a84c44e0a490
- **56.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1120; refs: dced59e2df2e480e8a053818dda38a69
- **56.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1120; refs: d4434c0c3367491bb3d0419c0ee49392
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2032b158f1944951a29d4624be4a87f6
- **56.05s | G2** Entity state changed: resource moved; state="moved"; refs: 42fe8c40eceb4f9a9dddab61591467be
- **56.05s | G2** Entity state changed: resource moved; state="moved"; refs: dbcfb0ed62b64fdeb86c9c7a8f641e3d
- **56.05s | G2** Entity state changed: resource moved; state="moved"; refs: f04e4b63ecc64e8abef094b01a6de76f
- **56.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1120; valid=true; value=26.0; refs: 5b72097eb5a84f59b4a9c31007c52c0b
- **56.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 83f6954a7b7640e7a9ec9156a02e71d5
- **56.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1120; valid=true; value=1.0; refs: 3b5741c6eb544cd9bfd27b052bf3af1f
- **56.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1120; reason="extraction unavailable or outside expected range"; valid=false; refs: 8d5ce1a695434f57b6ee809efa288d91
- **56.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1120; reward=0.0; refs: f078c1afe867485cadfcbb43e180280e
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: 40128a3039d044c7b38d26c9a9e87294
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3e453592360543e9bbacc7bfd2c979bc
- **56.33s | G2** Entity state changed: resource moved; state="moved"; refs: ee6818ccdbe34bb6b6accd5e5cd9a22c
- **56.33s | G2** Entity state changed: resource moved; state="moved"; refs: 4a5021b8978a44a2af3223e71874bdbb
- **56.33s | G2** Entity state changed: resource moved; state="moved"; refs: e9d73a32291c4b95bde798ef3aa3c513
- **56.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1124; valid=true; value=25.0; refs: 032a857e17a84bda8afc7db748cfdaf3
- **56.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 490e2fce4b584fa5a94586352ffa35f0
- **56.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1124; valid=true; value=1.0; refs: 06f2e655d6004aa0a07fed001c582efd
- **56.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1124; reason="extraction unavailable or outside expected range"; valid=false; refs: 452bfbb5fd224fe7aa06457a6eca9724
- **56.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1124; reward=-0.076; refs: 354a650d32dd48cba00341914f403bca
- **56.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1124; reward=0.0; repeated 2 times through 56.6s; refs: 3b8c5fc2d0a840028b5da45256db6f45, cb3005b64da84abbb4b3bc180d56b736
- **56.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1128; refs: 27e86930e7e9411e82dc66269fabe962
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 21a7247363034bffb643d5910e393d60
- **56.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1128; valid=true; value=24.0; refs: e6ed1c13d0a142e5bf730d1f37937ce8
- **56.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: 1b53fcc659524853957c3b053eece747
- **56.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1128; valid=true; value=1.0; refs: d6e452a8a7944518adf326f9217fc81e
- **56.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1128; reason="extraction unavailable or outside expected range"; valid=false; refs: 5590827f8b5144ac935f4fd2078d411a
- **56.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1132; refs: a12f220667f442ed935f3c2be59c4a07
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: cb147a71cbbe468ab75a25f2a370f670
- **56.60s | G2** Entity state changed: resource moved; state="moved"; refs: 1a4f45778e7749f2a982f958c914d59b
- **56.60s | G2** Entity state changed: resource moved; state="moved"; refs: b00bca385ad24ab78c3b5c75f7821d6b
- **56.60s | G2** Entity state changed: resource moved; state="moved"; refs: 1769cbcef3764d3591e42426dd85f361
- **56.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1132; valid=true; value=23.0; refs: 8e849e7dc55f4f3e949cb81f25d6937b
- **56.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 29e639b9255043a5b0327356db635c6c
- **56.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1132; valid=true; value=1.0; refs: 093268429eeb498ba374f08d6fe3bc01
- **56.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1132; reason="extraction unavailable or outside expected range"; valid=false; refs: b0aba8c25f164d498232988e57897ec6
- **56.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1132; reward=-0.152; refs: 0c533af625f6436d9a86413fcfc9ae43
- **56.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1132; reward=0.0; refs: 54df88c2821f4d2e84bd78aa65ce73ed
- **56.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1136; refs: a6f015502e29414ab7c004cc907fe0be
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 905470c5b32f4f53861fe86ef3224da5
- **56.89s | G2** Entity state changed: resource moved; state="moved"; refs: 46cb3a116d4d4ea5a54c5cfebd63ca63
- **56.89s | G2** Entity state changed: resource moved; state="moved"; refs: 37cc1f8e080b4dcf90cf6ba112004dfe
- **56.89s | G2** Entity state changed: resource moved; state="moved"; refs: 55f8b389e8034e8e904237779e56273d
- **57.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1136; valid=true; value=22.0; refs: 946bb6a0817441b790ad7b296fc4bed7
- **57.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: ecf1f46a1dbe48aaa1abb311202519a1
- **57.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1136; valid=true; value=1.0; refs: f5a80bdac60f4512bdd88615b9c91931
- **57.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1136; reason="extraction unavailable or outside expected range"; valid=false; refs: 2a8e32d5f68941e28702201d38d061df
- **57.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1136; reward=-0.076; refs: 205ca8d1da254d5bb9a36ee78458a8c6
- **57.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1136; reward=0.0; repeated 3 times through 57.4s; refs: 6df16cbe15474ae8a87893977836152c, 5b0c13aaafb2471dab1f147a639031ae, 212baeebb9924edaa01a23317b9b7619
- **57.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1140; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 57.2s; refs: 1b4beba1bb1742ef88b80da362003ea6, fde1ba217d02404ab8fa597e8259e16f
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: d86307383c9d497789ba74f848dd19fa
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6317a1bd85ad484c8cf064867687bcc6
- **57.18s | G2** Entity state changed: resource moved; state="moved"; refs: b68b558358104c76b483f384495386c7
- **57.18s | G2** Entity state changed: resource moved; state="moved"; refs: 65f4ddce7a1445478d6dbe3679f22c69
- **57.18s | G2** Entity state changed: resource moved; state="moved"; refs: b0dc6117f0264745942732f8b32935a2
- **57.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1140; valid=true; value=21.0; refs: c785770197f64a838ada3d962d2722bf
- **57.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 5dea09a3198f495b8cda54d04a6d3238
- **57.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1140; valid=true; value=1.0; refs: 6f3afb9c2f524047bdbe95c42cf5fe23
- **57.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1140; reason="extraction unavailable or outside expected range"; valid=false; refs: ed2cadbbd9254f87ac14f055fc46d00b
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: f70bad8f3aac43b994d302637a7dbb1f
- **57.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1144; valid=true; value=20.0; refs: a518dfd490c4442a9ffe4e43c41d92a6
- **57.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: b4e13a89972645a7a14aa95d22009aaf
- **57.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1144; valid=true; value=1.0; refs: 00ee25cb246c4a889d4e38601ec4a53e
- **57.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1144; reason="extraction unavailable or outside expected range"; valid=false; refs: a33e5619230c48c8b3472e80d0898a78
- **57.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1148; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 57.6s; refs: f45508c1646d4c148dc179e457d4da3a, 0ab7665d57c24aa79f42516d05f25756
- **57.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1148; refs: 115d24aeae6d4275b491b5f0cde4d37d
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f9b4c4211e5f4a35a2f5b6118301f369
- **57.45s | G2** Entity state changed: resource moved; state="moved"; refs: 060952b9248e489da7697cc15b987347
- **57.45s | G2** Entity state changed: resource moved; state="moved"; refs: 1d181b4d14434037925f7da5160165b0
- **57.45s | G2** Entity state changed: resource moved; state="moved"; refs: 839dcb6ef4ff45d8b35697a0903d978e
- **57.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1148; valid=true; value=19.0; refs: 60d701683426464d86673da73f425f01
- **57.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: 00248ac29e9f4b03b8a74a334348a666
- **57.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1148; valid=true; value=1.0; refs: d4f03cbc0a884a859f073d8c11c2a9fe
- **57.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1148; reason="extraction unavailable or outside expected range"; valid=false; refs: 6c096a374d6743c18841fe6b2ec96005
- **57.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1148; reward=-0.22799999999999998; refs: 6fff34b001d142c199ac19f595b61b1d
- **57.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1148; reward=0.0; repeated 10 times through 59.4s; refs: a0faea93aff741a0b1f5b21c57c8ac75, cc772f26895a472d9b1411afb6bec4b6, 05023a8e368a449aa8701364c984789b, +7 trace refs
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 4fa2562c5901480e8457009ad478a90e
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a39486b15c54ac4909cb5b962876728
- **57.74s | G2** Entity state changed: resource moved; state="moved"; refs: dffe7f54d86a4929b114327a2da3aa8b
- **57.74s | G2** Entity state changed: resource moved; state="moved"; refs: 60b2dfab1a844e19834d9173f4360fb1
- **57.74s | G2** Entity state changed: resource moved; state="moved"; refs: ad7ce68005b843ceaef22435c34721d9
- **57.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1152; valid=true; value=18.0; refs: 59c04f07223e4dd3afe373ea7061e7cc
- **57.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: e8d66366954c4bbb8dd0d489f0da5062
- **57.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1152; valid=true; value=1.0; refs: e3984ed0f82c45c5a830c5e1d6f94119
- **57.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1152; reason="extraction unavailable or outside expected range"; valid=false; refs: 7d81a446d75f4b56914a81f6b56d1c89
- **57.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1152; reward=-0.076; refs: 9ed76ca71dc740b78dac9ef1be0b3aba
- **57.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.0s; refs: 080263e91742490f91d56d41201d872e, c8c810e3e2d64169a6f152a1ba005434
- **57.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1156; expected_effect="produce the documented effect of ArrowLeft"; refs: 8173b5d58dad4fbebb7d7586aa631a74
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: bce6127ccfd74bd7ba0f0be0fcd29e7e
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44ec15c4348a40919a677956881b07d7
- **58.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1156; valid=true; value=17.0; refs: a092c98b237a4c07a64b37c59b5fa87a
- **58.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: 2b5209022ade4ee186e1f8efc5e3d561
- **58.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1156; valid=true; value=1.0; refs: eb907a876ab9427ca77eb774f5576423
- **58.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1156; reason="extraction unavailable or outside expected range"; valid=false; refs: ec3cd122360342ef884c7176b0c16ce1
- **58.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1156; reward=-0.076; refs: 8fcbe4f7ffa7422a95da244dcfd7e7cc
- **58.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1160; refs: 83379d4644884ced9c2debeb75ffd672
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 4a46e4752f7548198280d4230700cca6
- **58.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1160; valid=true; value=16.0; refs: 3cd12e01079647bab9ec01aac7c990c6
- **58.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: e3d7a409133848168f5cce4b5f74c42d
- **58.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1160; valid=true; value=1.0; refs: 2615669c21df41479cacab5e79d56780
- **58.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1160; reason="extraction unavailable or outside expected range"; valid=false; refs: fd8ae895453f4165adfd0168bbc10ad0
- **58.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1164; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.4s; refs: 6994c68a31244470b8eb5d07edf428b1, b21101b4d2cc4a13899cbbee40c38b4d
- **58.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowLeft"; repeated 4 times through 59.4s; refs: 2dfbbfaeddf9473d9b393cf0f6465f9f, e9b3a504d731401187dfcd6fe80b9480, 2f301d133d374d3f88ced35b3001b798, +1 trace refs
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 92da556e108546ee9eda13bd8025460a
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6d79b24e29dd44088b15164985c7ba47
- **58.29s | G2** Entity state changed: resource moved; state="moved"; refs: 2cdf3da8aea84e6598951c415e3ff9aa
- **58.29s | G2** Entity state changed: resource moved; state="moved"; refs: f753bd94aeed409cb72def4c9ef6d1ed
- **58.29s | G2** Entity state changed: resource moved; state="moved"; refs: b344309561ef46bd94d4dbed5e9caf49
- **58.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1164; valid=true; value=15.0; refs: bcb1f4b650df4c9b9e68f7a2f78f03a5
- **58.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 410caa5ec4f9420a9bdfad7c7d59c394
- **58.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1164; valid=true; value=1.0; refs: 7647d6c0f4aa4db5a0b861b56683921f
- **58.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1164; reason="extraction unavailable or outside expected range"; valid=false; refs: 30cfc7bbf07947febb9c42291306f206
- **58.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1168; refs: 7533da7f980f44d48f849f2907ab9c63
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 364a9418ff734b1fb01bf30ad49601ce
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; valid=true; value=14.0; refs: b3c0ba33b8d744d0ab5d4c4843409c46
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 6f7b6d5c738745a582d172d2558040db
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 936983e494234c4fb3d19a0e56a1f0a9
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; reason="extraction unavailable or outside expected range"; valid=false; refs: 70b9a017f3d747eead88eb963a05ada9
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 58.8s; refs: 162ab19b8a0c470e81add047d8b2bd4e, 60f07074bb2645aea43207954840b70f
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 7b91c7cea6c74db59f2388a150784ea8
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 463d583276294a86b2ce65d555475736
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; valid=true; value=13.0; refs: 60a63b4373b04c219f9555499ad86b6d
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: e6a800eb457a4bfd9fdc0573670ca4ae
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: db1baffdc02b41d895898ddc5dd77479
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; reason="extraction unavailable or outside expected range"; valid=false; refs: 50f1fe3482f94b46bc2e2d7548620766
- **58.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1176; refs: d0843c2cbb6d49d59a627e25099dd5de
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1fee1f601f664a908aa769f9789d7af9
- **58.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: ba973e71eeae44e488857848bfa79029
- **58.86s | G2** Entity state changed: resource moved; state="moved"; refs: 76daad8fbd8648afbde11fe7f41b6adf
- **58.86s | G2** Entity state changed: resource missing; state="missing"; refs: 72552c9560534e5bab1f5ee0b05bb49b
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; valid=true; value=12.0; refs: 51867981a4bf4d4ca36a987cbbcef4c4
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: b5db2ba1ca0f419da73c95c421a4d07e
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 6c573aa238cd4cde97b07f013f14fa4f
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; reason="extraction unavailable or outside expected range"; valid=false; refs: bd37eed881904294a3be8180a7bfbc2e
- **59.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1176; reward=-0.38; refs: 4ae562234d38410ba5e7f2d70894e282
- **59.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1180; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 59.2s; refs: 723520b6dec545558b14adaae12b07dc, 22dd845df8444f3b96f8dad76d5572c1
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 96871de984314df7a91593277db6bc9c
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 686eaed469ec428382f6c16dd7b5b417
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=11.0; refs: 825c5438b77e4a1f8a559e6c1f76de4d
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: a88ca1a0ed1f40a7a6ab1dbf77c5d02e
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 69c887da46cd4a4f8b2dbd31913eb0d0
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; reason="extraction unavailable or outside expected range"; valid=false; refs: bf3a3b99e84c4718b90b4f34996c2513
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: bf451357780f4dd390b60dd1d6ef2669
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9eeaa975d55149bc90b8e6391e2768e1
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=10.0; refs: 2e92f0408c4443978a84477e58b90781
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 76e6852aa4924ae2ab2c4b02f5de91a4
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: eeed6cffce2642879b93dd9ce6c7975a
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; reason="extraction unavailable or outside expected range"; valid=false; refs: ee28bd4cac9641f5ade261d4b461f368
- **59.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1184; reward=-0.152; refs: 4b26ead1ea1446d091b07d8e7e16ad5d
- **59.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1188; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 59.6s; refs: 3745400f2cd247f684b790c597638530, eaf42e86ea9943ed97fb1d1028fffdff
- **59.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1188; refs: 32c4070e16d84748acb5b0a7d9801d4f
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 165104cfddff4ed3898292d23bd43e3d
- **59.45s | G2** Entity state changed: resource moved; state="moved"; refs: d739bfa8f799431d89d81383fc729795
- **59.45s | G2** Entity state changed: resource moved; state="moved"; refs: 2cc68257728b458c9c28c004a0eb53c7
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=9.0; refs: fc3d927c8abf48669c2e9cb14d9c201f
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: aa33a7d815bf43b6b981e1e19bcdf21e
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: cba061896b524288aaf5413209737578
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 78ae5ed9321e417389a3afec0e931abf
- **59.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1188; reward=-0.076; refs: 1097bc904b7c40faa7b0cb28ee18f449
- **59.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1192; refs: dba4060140ec44fdbb6a110aaaaa5b15
- **59.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: 6bc24ea570f04994946a548acd7956e9
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 6ad059f0886b4acbbbc6a882541f72d4
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=8.0; refs: 1a46c04324e24de9b7592a2ac8fb6ae5
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: ea3f657891b3421892b0b2147754a7c8
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 58fe0a0381a547f4a357405a82f9b39e
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: a69298049a9b4503b9ac239a69a9fa46
- **59.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1192; reward=-0.076; refs: 60c065e0adee4e54959b5cc9d4362894
- **59.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: fc55c17a899d467fbae6125427e61d56
- **59.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1196; expected_effect="produce the documented effect of ArrowLeft"; refs: 2082f313a7544059a8d9f354b9549233
- **59.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1196; refs: 4e93af8fba66454e84f9b3fd519a037b
- **60.01s | G2** Entity state changed: resource moved; state="moved"; refs: 1b5cb65eb04944e68b61e165ffb71d4e
- **60.01s | G2** Entity state changed: resource moved; state="moved"; refs: f70012f49c55427db9b43d8763c6b254
- **60.59s | G2** Entity state changed: resource moved; state="moved"; refs: d03fad537f1147f48a2852f5887d08df
- **60.59s | G2** Entity state changed: resource moved; state="moved"; refs: 1adfa67afdc640a5a87e4c06c3cf09ab
- **60.59s | G2** Entity state changed: resource moved; state="moved"; refs: f8773f8fac564c93ba489d202f4823c3
- **60.89s | G2** Entity state changed: resource moved; state="moved"; refs: 67c2db15522e422fa24bb64b6dd82af3
- **60.89s | G2** Entity state changed: resource moved; state="moved"; refs: 7d817fc5bf98441c8236bd2474f5737c
- **60.89s | G2** Entity state changed: resource moved; state="moved"; refs: 7534ff91a4de477099f18e6e45eb02bc
- **61.47s | G2** Entity state changed: resource moved; state="moved"; refs: 7868e22aa5b24bfabccd4e9114f2eeb4
- **61.47s | G2** Entity state changed: resource moved; state="moved"; refs: 01241e75319b4335b3210f720d335118
- **61.47s | G2** Entity state changed: resource moved; state="moved"; refs: 806ad74ccb3b4b8c8658a86a25e1c2d9
- **62.03s | G2** Entity state changed: resource moved; state="moved"; refs: 4840f7c1c8264fc7a9150d0cb8f1e865
- **62.60s | G2** Entity state changed: resource moved; state="moved"; refs: b492c550253044d783785e49c8f2721e
- **62.60s | G2** Entity state changed: resource moved; state="moved"; refs: 77ea82ccbc844025b322eb0652ca0986
- **63.16s | G2** Entity state changed: resource moved; state="moved"; refs: 4b98bb6174144ccb863f97ac0e1fb59e
- **63.16s | G2** Entity state changed: resource moved; state="moved"; refs: 959c6bb54b014effa80dff5c7be5ba44
- **63.72s | G2** Entity state changed: resource moved; state="moved"; refs: 2c699c8b93144ed8807f617966037c07
- **63.72s | G2** Entity state changed: resource moved; state="moved"; refs: 4a7e30d5e3254f3cbc94b336c6639dad
- **63.72s | G2** Entity state changed: resource moved; state="moved"; refs: 64af4c682d6f42bbb3690cf8b8c7a50b
- **64.60s | G2** Entity state changed: resource moved; state="moved"; refs: aa4834fa90b54871a18829ae3e5860cd
- **64.60s | G2** Entity state changed: resource moved; state="moved"; refs: 530b1c2f88f84ecda7d58ac40245d983
- **64.60s | G2** Entity state changed: resource moved; state="moved"; refs: 72dee319391b4e8fbe60d8f2616df377
- **64.88s | G2** Entity state changed: resource moved; state="moved"; refs: 04129186b20340a3a2164f8138ef154d
- **64.88s | G2** Entity state changed: resource moved; state="moved"; refs: ca7c50e157cc4e08812a32252e9413c7
- **64.88s | G2** Entity state changed: resource moved; state="moved"; refs: f94060f872d844f9986b29443cec12e5
- **65.47s | G2** Entity state changed: resource moved; state="moved"; refs: cd40c68e19ed4466bbdfc37acb3a04b9
- **65.47s | G2** Entity state changed: resource moved; state="moved"; refs: 8b69cd1be9d145b49b8648a74e5958b6
- **65.47s | G2** Entity state changed: resource moved; state="moved"; refs: 52153815f3eb4d2080da57e34ed721c6
- **65.75s | G2** Entity state changed: resource moved; state="moved"; refs: d738e7e884f34accb4f59c91f97fa070
- **65.75s | G2** Entity state changed: resource moved; state="moved"; refs: 0b665e2f35584823a924e24a46f7c765
- **65.75s | G2** Entity state changed: resource moved; state="moved"; refs: bae2c00d1467429a8447f8dbd1437e2c
- **70.89s | G2** Entity state changed: resource appeared; state="appeared"; refs: 12eb6656773349ce8a112951057f4568
- **70.89s | G2** Entity state changed: resource moved; state="moved"; refs: 053ca588332c46f5a36d9b948d85d708
- **70.89s | G2** Entity state changed: resource appeared; state="appeared"; refs: a6be782e4e0e499b945c66efd697676c
- **70.89s | G2** Entity state changed: resource missing; state="missing"; refs: c35692ba29284d54a4cbb284f208c8cf
- **70.89s | G2** Entity state changed: resource missing; state="missing"; refs: 720defaf2a6c4da791c809657ec75056
- **71.46s | G2** Entity state changed: resource moved; state="moved"; refs: 8b9ce454081e41fa847047973e471ab5
- **71.46s | G2** Entity state changed: resource moved; state="moved"; refs: 8dcd0f8618e04439a456e5884c575fa6
- **71.75s | G6** Learning update: action_sequence; repeated 5 times through 72.90878308494575s; refs: 52db510dbc744142945d0f6da981a0f8, fa9b5f412e6146c3a6158a495be3e190, 970b7d52babc4db8870cd3170b3bd4e2, +2 trace refs
- **71.75s | G2** Entity state changed: resource moved; state="moved"; refs: a9e990ebfc2c4b9ab0d5b5b572e4d76c
- **71.75s | G2** Entity state changed: resource moved; state="moved"; refs: f7a07c9fb9b0463b87228d9cef1b94b7
- **72.05s | G2** Entity state changed: resource moved; state="moved"; refs: 3fbbf5606b2442308cac5f0315fac160
- **72.05s | G2** Entity state changed: resource moved; state="moved"; refs: da0928f662114361a877273bd5086bf6
- **72.05s | G2** Entity state changed: resource moved; state="moved"; refs: f5521aa1a31c4bd3bc67519558d71a25
- **72.36s | G2** Entity state changed: resource moved; state="moved"; refs: af84088cfb3546db81385a73fd1e7f64
- **72.36s | G2** Entity state changed: resource moved; state="moved"; refs: fa2b8e4bb06f46a58f6f17f7460a2466
- **72.36s | G2** Entity state changed: resource moved; state="moved"; refs: d3c5cfd5ac044b77bc083689942f9bae
- **72.64s | G2** Entity state changed: resource moved; state="moved"; refs: f1507c5d91a34125b35cf6976ede1379
- **72.64s | G2** Entity state changed: resource moved; state="moved"; refs: 49cccdfe3e57451282ea8c368e44eedf
- **72.64s | G2** Entity state changed: resource moved; state="moved"; refs: 3bb6140da050403a8efab82cfe3714df
- **73.22s | G2** Entity state changed: resource moved; state="moved"; refs: 0bf5e596b3a44220bd901ba78cac7c0c
- **73.22s | G2** Entity state changed: resource moved; state="moved"; refs: 9422ec1fa6ce422fa804f84fb3677ea6
- **73.22s | G2** Entity state changed: resource moved; state="moved"; refs: 9e62a2586dd44196b57ad32143426b57
- **73.51s | G2** Entity state changed: resource moved; state="moved"; refs: b74c62406c594616907da8a19e50b5d4
- **73.51s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b5241566d4174563ae360684eb044810
- **73.51s | G2** Entity state changed: resource moved; state="moved"; refs: e776b7dc841d45b4ae69a9c2972bdb1c
- **73.51s | G2** Entity state changed: resource missing; state="missing"; refs: fe7c10176494449cbf8eaf84e040a241
- **74.06s | G2** Entity state changed: resource moved; state="moved"; refs: 990d6f8f367446abbffc0e901c20f988
- **74.06s | G2** Entity state changed: resource moved; state="moved"; refs: e978de48da84402e815985d47e83cf3f
- **74.06s | G2** Entity state changed: resource moved; state="moved"; refs: 8554509550be4325875448d3eb313f92
- **74.37s | G2** Entity state changed: resource moved; state="moved"; refs: 49b7cdd10ea34a9f915e903fb72372dd
- **74.37s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 47b064942c224c97bbef35a082023139
- **74.37s | G2** Entity state changed: resource moved; state="moved"; refs: 3d810f6e1d994e5191df3f7f93ece65c
- **74.37s | G2** Entity state changed: resource missing; state="missing"; refs: 2af3938dc0b44dc7b2a4bfbdf1a2578e
- **74.64s | G2** Entity state changed: resource moved; state="moved"; refs: 52f8aaba8e2e4fa2b9bcbd090d19850b
- **74.64s | G2** Entity state changed: resource moved; state="moved"; refs: 1a7132e7a0b7400e92b59c3b8e5ea33b
- **74.64s | G2** Entity state changed: resource moved; state="moved"; refs: 7077e110a5f64b66873127618d5aeed2
- **74.99s | G2** Entity state changed: resource moved; state="moved"; refs: 4952f615aefc4e33a85e4eed47f76c18
- **74.99s | G2** Entity state changed: resource moved; state="moved"; refs: 1f7c5ebfe30441d0b376d7259620cf43
- **74.99s | G2** Entity state changed: resource moved; state="moved"; refs: ccab52ee1d8243aebcb84f3861b3ca3d
- **75.21s | G2** Entity state changed: resource moved; state="moved"; refs: 5b40aca9d0824ae097adf801b58a48cb
- **75.21s | G2** Entity state changed: resource moved; state="moved"; refs: 06ae110c26a84e6bbda2532c829a81f6
- **75.21s | G2** Entity state changed: resource moved; state="moved"; refs: abf0a0a8fb75418da9eaed90ad01faf3
- **75.78s | G2** Entity state changed: resource moved; state="moved"; refs: e82f9e57b4ff4fb0afb70daa85ef7387
- **75.78s | G2** Entity state changed: resource moved; state="moved"; refs: 61de24b73d2a4bab95eb6506de72d5fd
- **75.78s | G2** Entity state changed: resource moved; state="moved"; refs: 00dbb799d4e94a83a7fa8f278b0aed69
- **76.37s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2fa7876218bb41af8836d4c6756c9dd8
- **76.37s | G2** Entity state changed: resource moved; state="moved"; refs: 29d2aa313d87477d99b50cec466a19c9
- **76.37s | G2** Entity state changed: resource missing; state="missing"; refs: b5eac418a71247a4b1326dddbf775b08
- **76.96s | G2** Entity state changed: resource moved; state="moved"; refs: ea65f78de0394a7e9c5f8982287f174a
- **76.96s | G2** Entity state changed: resource moved; state="moved"; refs: 3d96e93ee5874c539bbcfbdcafdddd8a
- **77.55s | G2** Entity state changed: resource moved; state="moved"; refs: 639182c5586649358ee9c599ad246eef
- **77.55s | G2** Entity state changed: resource moved; state="moved"; refs: 514c87db9eba4514bfc4145829951626
- **78.13s | G2** Entity state changed: resource moved; state="moved"; refs: d9a3aaa65cf04c8a84f18c9d8766d57f
- **78.13s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ed4c8aeb73504a839da8d178388e0186
- **78.13s | G2** Entity state changed: resource moved; state="moved"; refs: 1c6fdf6e30a244ee9fac9fd106c66f75
- **78.13s | G2** Entity state changed: resource missing; state="missing"; refs: 83336a52ec824b89b5a02159fc1287bb
- **79.00s | G2** Entity state changed: resource moved; state="moved"; refs: 06c59b86bd6a454d885541c21ba5c77e
- **79.00s | G2** Entity state changed: resource moved; state="moved"; refs: 75200f03b232476f97744f8c29e22377
- **79.00s | G2** Entity state changed: resource moved; state="moved"; refs: 96711f8640e74c6f9658187bf3bb4714
- **79.30s | G2** Entity state changed: resource moved; state="moved"; refs: 26715802f87642f4bc087ee433876ea1
- **79.30s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f1b6254451a34c01a25d6c4b92ce4c96
- **79.30s | G2** Entity state changed: resource moved; state="moved"; refs: 556287f87d5d41149064c941703cc33e
- **79.30s | G2** Entity state changed: resource missing; state="missing"; refs: ffde1dd6b3454bbcb78a696169151fe4
- **79.58s | G6** Learning update: action_sequence; obs=gga-1:blarglike:1176; outcome="repeated_stagnation"; refs: 46f81821b78e4118aa280fc97c37d50f
- **79.88s | G2** Entity state changed: resource moved; state="moved"; refs: 8d0403556a62455bb1f190113ba740ab
- **79.88s | G2** Entity state changed: resource moved; state="moved"; refs: 5a65b66bc1d14407b7989f82b919b85b
- **79.88s | G2** Entity state changed: resource missing; state="missing"; refs: ac69bed67283414aa625eba0dea207ff
- **80.17s | G2** Entity state changed: resource moved; state="moved"; refs: a352024baf824c348ac5dbb695f632b4
- **80.17s | G2** Entity state changed: resource moved; state="moved"; refs: 83b2f7ded8d849d4a24ae0ca13e06c4a
- **80.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b57630767a8c4204bfb967f500b55629
- **80.73s | G2** Entity state changed: resource moved; state="moved"; refs: 1ac37461af3d4536b6b0324f41967fc5
- **80.73s | G2** Entity state changed: resource moved; state="moved"; refs: 22f0b37f57f4498e8d526a02dbb46e0c
- **80.73s | G2** Entity state changed: resource moved; state="moved"; refs: 0c3418ed806548618a3acf648185cd94
- **81.02s | G2** Entity state changed: resource moved; state="moved"; refs: 69acca8a43b148c3abc1d9be0b055d6a
- **81.02s | G2** Entity state changed: resource moved; state="moved"; refs: 77f243661a2545139e1a447fb3e9fabc
- **81.02s | G2** Entity state changed: resource moved; state="moved"; refs: 860e8a57c7db4b08b3edf3bdf9d49f1d
- **81.99s | G4** Inputs released during interruption; refs: b64cbf4f952c464a8c9858303aeb71fb

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 1 | 0 | 0 | 0 | 1 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | inconclusive | 0.78 | unresolved | `9a66a868513a479281885d92015160d8` / `gga-1:blarglike:8` | The pre-action frame explicitly instructs the player to press any key to begin; ArrowDown is a key press. The paired post-action frame remains on the title prompt, so the visual pair does not demonstrate progress. | 87a25a0ff325425b99ace37b9fd24c97, 9a66a868513a479281885d92015160d8, 0c5e67c9ee404b39aa4bdab4cb5090e7, gga-1:blarglike:8, gga-1:blarglike:12, episodes/gga-1:blarglike/screenshots/frame-000000008.jpg, episodes/gga-1:blarglike/screenshots/frame-000000012.jpg, episodes/20261209_0752_r01_01_blarglike_blarglike/screenshots/frame-000000008.jpg, episodes/20261209_0752_r01_01_blarglike_blarglike/screenshots/frame-000000012.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 2, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 2, "timed_out": 0}

Classification freshness: `current`; classification duration: `63.2s`; investigation duration this resume: `424.294s`; cumulative investigation duration: `424.294s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1279.471s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-PLAYER-GROUNDING | incomplete | incomplete | 155.852 | 200.0 |  |
| V10.2.53-SCORE-REGRESSION | incomplete | incomplete | 156.132 | 200.0 |  |
| V8.8.9-T05 | complete | complete | 58.141 | 200.0 |  |
| V887-01 | complete | complete | 54.169 | 200.0 |  |

Codex reported 4 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


