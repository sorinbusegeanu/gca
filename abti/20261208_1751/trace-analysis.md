# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.29", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 96.16311104036868, "source_observations_complete": true, "updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cad7153bb3fe48afb000e70a5faa139a` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2ceb06de2e6f42a59d69658c7e90396f` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e80136f26cfc4b3a90036302d3516cf0` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `02a8b1b56ce549faa9cb3d7b08246fae` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `46fb5c3a0ce44745af7d01bde02dd686` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `58770822b1294fc18b2d3bd050942339` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e732bcbe47824fcfa17d7c050e018db2` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `185bd978bcec4e848ee846bc54675a93` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4d6576b6a1234f4d81cd4528fc91dae2` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4651254ddc974756811005e5f7932f6f` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6c602d7f3ab14f0e99c21d94ac29a8a5` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `82a02956ea89477ba5d2927448b3c0b0` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 11, "physical_input_events": 268, "spatial_updates": 294}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9df874853bed4fdeab599635630f654b` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `78ee9b9ff1e44d1887ea6577249ea7db` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c729dc95350f4eb88b93b92d9eaadc1a` at `15.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9d429fee79b7431b91f79cb30b0f2ef5` at `15.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8e8be91d0d0f479f968cc3c9d1934b85` at `15.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `55a688aa5dd847b5bec44e428e7dac1f` at `16.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5b12b8fceba5457a914fc87887167b53` at `16.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cfec42ebaa5941e58e63b084f95668b8` at `16.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `419d56406a9f4ac2ac128cb0f7d9c054` at `16.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `824a06b71a944b35aa44e1dec43f8311` at `16.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fecd6ba11c144fb298b6054f43fa2274` at `17.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1751_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.28"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6389, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [7.850921889068559, 17.91960849496536, 28.402445615036413, 6.186295032966882]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2680, "prompt_tokens": 94080, "total_tokens": 96760}}, "bytes_written": 20414955, "dropped": 0, "dropped_essential": 0, "events": 6327, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00020744907669723034, "instrumentation_overhead_s": 1.1085043792845681, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 77, "saturation": 0, "serialization_s": 0.21250095474533737, "total_instrumentation_overhead_s": 1.1085043792845681, "trace_bytes": 20414955, "trace_writer": {"bytes_written": 20414955, "dropped": 0, "dropped_essential": 0, "events": 6327, "flush_complete": true, "flush_duration_s": 0.00020744907669723034, "instrumentation_overhead_s": 1.1085043792845681, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 77, "saturation": 0, "serialization_s": 0.21250095474533737, "total_instrumentation_overhead_s": 1.1085043792845681, "trace_bytes": 20414955, "write_errors": 0, "writer_busy_s": 1.3080299192806706, "writer_terminated": true, "written": 6327}, "write_errors": 0, "writer_busy_s": 1.3080299192806706, "writer_terminated": true, "written": 6327}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.075278, "p95_s": 0.0866, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 295, "mean_s": 0.01485063263207232, "p95_s": 0.017927156062796712, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 296, "mean_s": 0.111306, "p95_s": 0.1264, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `152aaf06990a4727a5adb6a1ab9d8cd9` at `80.50777340400964s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31931172602344304 s; successful requests 293/293; stage samples 1169.
Value: `{"recommendation_age_s": {"count": 290, "mean": 0.29033400709700674, "p95": 0.31931172602344304}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 290, "mean": 0.29033400709700674, "p95": 0.31931172602344304}, "inference_s": {"count": 293, "mean": 0.077323333061866, "p95": 0.12167343101464212}, "preprocessing_s": {"count": 293, "mean": 0.027572897669331586, "p95": 0.07530703500378877}, "queue_s": {"count": 293, "mean": 0.032199549763272724, "p95": 0.08059435104951262}}, "submitted": 293, "successful": 293}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 290, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"blarglike": {"decision_count": 295, "lifecycle_samples": 295, "recovery": null}}`

### R-12 — Action accounting: PASS
Expected: Completed high-level action counts reconcile to executor events.
Observed: Selected actions, completed feedback, macro/program completions, physical inputs and effective-action totals are reported separately; physical input events are not treated as action commands.
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 268, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 31, "dispatched_actions": 268, "effective_actions": 269, "physical_inputs": 268, "selected_action_decisions": 269, "selected_decisions": 295}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 12.885265, "p95_s": 28.402446}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 8.352172674029134}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2861952861952861, "lifecycle_s": 59.39999999999999, "observed_s": 16.999999999999993}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 3, "cues": 16, "unattributed": 3, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 8.352172674029134}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1751_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 8.102518639992923, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013343023951165378, "provisional_before_first_decision": true, "request_id": "6dc7da6e4f314dfdaa87beff926797c5", "stage_timings_s": {"commit_s": 0.2358745449455455, "eligible_wait_s": 0.0007271860959008336, "inference_s": 7.850922, "request_preparation_s": 0.00020987493917346, "route_to_request_created_s": 0.0006893259705975652, "scheduling_s": 0.011959835072048008, "validation_s": 0.0008468820014968514}, "validated_objective_delay_s": 8.100902623031288}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 141, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1751_r01_01_blarglike_blarglike", "guidance_event_id": "cad43f21f595404993005d8353b8614a", "guidance_request_id": "6dc7da6e4f314dfdaa87beff926797c5", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1751_r01_01_blarglike_blarglike", "guidance_event_id": "9b6c61cad98d40799e1d731af311a5cf", "guidance_request_id": "6dc7da6e4f314dfdaa87beff926797c5", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1751_r01_01_blarglike_blarglike", "guidance_event_id": "597f77fee50744fba54a220bce28e9fc", "guidance_request_id": "6dc7da6e4f314dfdaa87beff926797c5", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1751_r01_01_blarglike_blarglike", "guidance_event_id": "336deff81575428286773783667b6179", "guidance_request_id": "6dc7da6e4f314dfdaa87beff926797c5", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1751_r01_01_blarglike_blarglike", "guidance_event_id": "dd2e446eeb7240cfb0b8a0ffe69ab438", "guidance_request_id": "6dc7da6e4f314dfdaa87beff926797c5", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cad43f21f595404993005d8353b8614a` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b6c61cad98d40799e1d731af311a5cf` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `597f77fee50744fba54a220bce28e9fc` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `336deff81575428286773783667b6179` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `dd2e446eeb7240cfb0b8a0ffe69ab438` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `486be45cc9ee4ebc87d418aa041e4409` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7e8ad3a1bc924ebc8fd3cd6870b6bb30` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0384ee5ce49a4a85b36c2836e6a02d85` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `de944e909ba64e09b761cb3bf99914f3` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9007211e4c284ac3b188e50d7ec5959f` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8405cc5340e84bf7923e590e0249c074` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `203a29f8d5954eff9a0a440f74775e10` at `8.8s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 226}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 55}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 55, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 282}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 55, "pairs": 0, "reward_events": 55, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 319, "malformed": 0, "scene_transitions": 0, "trial_events": 319}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 295 | 219.854 | 0.009020620671700749 / 0.011820370913483202 | 295 / 0 | 264 / 31 | 0 | 0 | 264 / 0 | 268 | 0.2368417819262545 / 0.26300979510415345 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 295 (100.0%) |
| Tactical LLM | 293 | 218.363 | 0.10570408056335963 / 0.1956352130509913 | 293 / 0 | 1 / 289 | 23 | 0 | 0 / 0 | 2 | 0.24881502549396828 / 0.24955262197181582 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 290 (100.0%) |
| Strategic LLM | 5 | 3.726 | 15.08981775 / 28.402446 | 4 / 0 | 2 / 0 | 0 | 0 | 1 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 5 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 268}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 295 | 0.009020620671700749 / 0.011820370913483202 | 295 / 0 | 264 / 31 | 264 / 0 | 268 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 295 (100.0%) |
| Tactical LLM | 293 | 0.10570408056335963 / 0.1956352130509913 | 293 / 0 | 1 / 289 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 290 (100.0%) |
| Strategic LLM | 5 | 15.08981775 / 28.402446 | 4 / 0 | 2 / 0 | 1 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 5 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/295 | 0.0% | no attributable action-effect or objective-progress evidence (295) |
| Tactical LLM | 0/290 | 0.0% | no attributable action-effect or objective-progress evidence (267); recommendation rejected without an execution outcome (23) |
| Strategic LLM | 0/5 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (2) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 2 | 130 | 130 | 1.0 | 0 |
| 30.0–60.0 | 148 | 148 / 1 | 138 | 138 | 0.0 | 0 |
| 60.0–80.50796750898007 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `726e12e646b34ae89b1f3eb4988f6cd9` |
| 1.2 | 0 | 0 | 0.0 | 0 | `aaa42f25ffc04b87b786a2fa9b48ef1c` |
| 2.2 | 1 | 1 | 0.0 | 1 | `828dbbd8394843c08b836eafb00bbe8a` |
| 3.2 | 1 | 1 | 0.0 | 0 | `d30fe6193d534935a9de8a661710a2b5` |
| 4.2 | 1 | 1 | 0.0 | 0 | `38a4f3bec11b464ebdc45079e6cbfd99` |
| 5.2 | 1 | 1 | 0.0 | 0 | `14d2e40698964201994d9f9b911ce22f` |
| 6.2 | 1 | 1 | 0.0 | 0 | `58920fc2fccc47f39ddf2d8ff603bcca` |
| 7.2 | 1 | 1 | 0.0 | 0 | `d2d68184322f4dc1b4c9b6de44f8fa67` |
| 8.2 | 1 | 1 | 0.0 | 0 | `c2e9de375aa849ce816fb08f2b9e173f` |
| 9.2 | 1 | 1 | 0.0 | 0 | `60e77a9a2cb0430da6b776928f65c684` |
| 10.2 | 1 | 1 | 0.0 | 0 | `10f26d040a1c432db8b5908d7e3685a7` |
| 11.2 | 1 | 1 | 0.0 | 0 | `ffb431dde155479c9b4e6fb09fe7abea` |
| 12.2 | 1 | 1 | 0.0 | 0 | `53aa6e2f10ea48a798b45c8f5626a85e` |
| 13.2 | 0 | 1 | 0.0 | -1 | `888f1810fb5748b7a67edafb80204a57` |
| 14.2 | 1 | 1 | 0.0 | 1 | `ae715325675145a0be13742f6a9c92f4` |
| 15.2 | 1 | 1 | 0.0 | 0 | `da838bec52344c7eb2612157ae15f7ef` |
| 16.2 | 1 | 1 | 0.0 | 0 | `32fb89f1633f4d449647925d143f7b60` |
| 17.2 | 1 | 1 | 0.0 | 0 | `5faa20228230457e82160c66fea8efe2` |
| 18.2 | 1 | 1 | 0.0 | 0 | `295ca94bb7844777b55e797793dea19d` |
| 19.2 | 1 | 1 | 0.0 | 0 | `c125c8f5fd5543bb9b1267f2cb4a40ca` |
| 20.2 | 1 | 1 | 0.0 | 0 | `0e7cd5bfb57940f5a9e671702804dec7` |
| 21.2 | 1 | 1 | 0.0 | 0 | `3c32c8a159ee45749b8fdd2eb10e8b60` |
| 22.4 | 1 | 1 | 0.0 | 0 | `f7040e492be34e68b8fc7e99220a2f91` |
| 23.4 | 1 | 1 | 0.0 | 0 | `9c8f2e42e4654f94b004200c38b24e18` |
| 24.4 | 1 | 1 | 0.0 | 0 | `1c01a86f8c9a4d8689a207d79022bf17` |
| 25.4 | 1 | 1 | 0.0 | 0 | `25bdf45b20354d62a7ac5d58b53fc2e3` |
| 26.4 | 0 | 1 | 0.0 | -1 | `0d1785c44d4a4624bb7bb533c2cffb06` |
| 27.4 | 0 | 1 | 0.0 | 0 | `834b89ef054a48948b44db160095bce3` |
| 28.4 | 1 | 1 | 0.0 | 1 | `a5374ebefa2548429821534c3407064f` |
| 29.4 | 1 | 1 | 0.0 | 0 | `893bb15709564e84b1ed7208d015b691` |
| 30.4 | 1 | 1 | 0.0 | 0 | `f16f0bd13f36478f94e48e001e5e5948` |
| 31.4 | 1 | 1 | 0.0 | 0 | `5b6893bf56d04fbab0838ed7dde48cfa` |
| 32.4 | 1 | 1 | 0.0 | 0 | `39067a02e74444d49c48f02de316fc25` |
| 33.4 | 1 | 1 | 0.0 | 0 | `47f62432f87e4b639da1f9391761fb5e` |
| 34.4 | 1 | 1 | 0.0 | 0 | `afb25620fd6a4e8ca21c0240e5f94330` |
| 35.4 | 1 | 1 | 0.0 | 0 | `202defecbf93444f8fe30264abcd68bb` |
| 36.4 | 1 | 1 | 0.0 | 0 | `f2546a4bde03422da4c55192c09c4f10` |
| 37.4 | 1 | 1 | 0.0 | 0 | `c171710b4ba940768c1c7e35a95606e0` |
| 38.4 | 1 | 1 | 0.0 | 0 | `5155f4e0e76d48878885736f8cc10cdb` |
| 39.4 | 0 | 1 | 0.0 | -1 | `fabe2bbdd37746ffa07e8cd0ca5e71b4` |
| 40.4 | 1 | 1 | 0.0 | 1 | `6d1676c79adb4de593d8efece4609238` |
| 41.4 | 1 | 1 | 0.0 | 0 | `e5ba473aeaaa47febc237751151be5a7` |
| 42.4 | 1 | 1 | 0.0 | 0 | `a2ee1d2080a7431c82d0c39223e4e2ba` |
| 43.4 | 1 | 1 | 0.0 | 0 | `fb11a5c5df4e4b54b836396924731ee9` |
| 44.6 | 1 | 1 | 0.0 | 0 | `27d25cc9d26a460f83aeaf592f3e6b62` |
| 45.6 | 2 | 2 | 0.0011098779134295228 | 1 | `ddb67e56cef640acbcea745a703f3ec7` |
| 46.6 | 2 | 2 | 0.0011098779134295228 | 0 | `03ce16f6851644d394c735405a0f1c60` |
| 47.6 | 2 | 2 | 0.0011098779134295228 | 0 | `14d217341c144fbf9bf2e43b469a6115` |
| 48.6 | 2 | 2 | 0.0011098779134295228 | 0 | `1f80ea44170c400794b0fed7a22e53d3` |
| 49.6 | 2 | 2 | 0.0011098779134295228 | 0 | `1389153b50374ac6b67b9fa1b8bb2981` |
| 50.6 | 2 | 2 | 0.0011098779134295228 | 0 | `d74291dbb7c74d06bb375a507d9c3004` |
| 51.8 | 2 | 2 | 0.0011098779134295228 | 0 | `a77fda0de9eb44d18d7af3009d31759c` |
| 52.8 | 2 | 2 | 0.0011098779134295228 | 0 | `22910ef5e22f471b9306a4aa5254a32a` |
| 53.8 | 2 | 2 | 0.0011098779134295228 | 0 | `b3c9c3c0914644eb90d01414450f24a0` |
| 54.8 | 0 | 2 | 0.0011098779134295228 | -2 | `27a346ccf8734ceebea993e386e3384b` |
| 55.8 | 0 | 2 | 0.0011098779134295228 | 0 | `be4866b2d64e43f4b35ec46710f97022` |
| 56.8 | 1 | 2 | 0.0011098779134295228 | 1 | `28e8cb2c77804a2db16c9eee15d290a8` |
| 57.8 | 1 | 2 | 0.0011098779134295228 | 0 | `f98787d98c7644efbe6155033ba0ac3e` |
| 58.8 | 1 | 2 | 0.0011098779134295228 | 0 | `eadca1d0da494f4ea614d85989105330` |
| 59.8 | 1 | 2 | 0.0011098779134295228 | 0 | `a172b42b8f554a269432604f12d91efc` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 0 | `1264d101419c4fd0a7c50a52e6448a2f` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 2a3b3bf77acc404680ab20110167678e, 2882fda81efa48fcae9b89066f5a462e, d9e499256fb54d0bb52d4cae1fe71a73, bceef51f07d84a189ca5b9c00762b9c7, 10387b38359d4be8a60c8890bfb9eefa / action:2ddac5e22c8f2383 | 6949c79ffdf54e88bad55e34c4f7952a, 184cfec632294a89bc81b58f40eebadf, b823a0cf599f4ffda3edd17064da7661, cd67b2bdad7c418f81446df900515e56, 8980c9803eeb4b268f6cf4194b4653bb, 789ced6dac704e40a5a4d8924cf5bbe6, aef598e202f840da859d8478c4de2a7b, 65316954f5654f32b7040510584b4533, faaa00c3cf104519a1a149d7ce709c5b |
| repeated_stagnation | ineffective | 0.9 | 2a3b3bf77acc404680ab20110167678e, 2882fda81efa48fcae9b89066f5a462e, d9e499256fb54d0bb52d4cae1fe71a73, bceef51f07d84a189ca5b9c00762b9c7, 10387b38359d4be8a60c8890bfb9eefa / action:2ddac5e22c8f2383 | aaee78bd77d64acda66536a49526594c, 184cfec632294a89bc81b58f40eebadf, b823a0cf599f4ffda3edd17064da7661, cd67b2bdad7c418f81446df900515e56, 8980c9803eeb4b268f6cf4194b4653bb, 789ced6dac704e40a5a4d8924cf5bbe6, aef598e202f840da859d8478c4de2a7b, 65316954f5654f32b7040510584b4533, faaa00c3cf104519a1a149d7ce709c5b |
| repeated_stagnation | ineffective | 0.9 | 10387b38359d4be8a60c8890bfb9eefa, feaa81a7d0174678ae83d61f472947f7, 1dd9a844d3bf48739081cd66630f0f64, 0fc074d573ce4524b8c4f4494cfffac8, f3b1c7e3021241ffbe9523e5b9ffd1d8 / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | fae596145a484d808af6e27e62ba26c8, 7272e95c5eae489da48155cb44fd1d29, f9177af849ee4e3ebfb09ade27a82b31, 73ba83ebdef5462e917482652176c4eb, 11b3dddce76f416ba3c734c72814b9e0, a7b157c992634d2f9e96cea34004e5e9, 87561a782e6843c5b1e83b3395fc03ef, 189abc198ed4486e9f3de6fc80a9e692, 2f223f6395bb4a2ba1fcc2ef4f077363 |
| repeated_stagnation | ineffective | 0.9 | 10387b38359d4be8a60c8890bfb9eefa, feaa81a7d0174678ae83d61f472947f7, 1dd9a844d3bf48739081cd66630f0f64, 0fc074d573ce4524b8c4f4494cfffac8, f3b1c7e3021241ffbe9523e5b9ffd1d8 / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | fb29b9ec163b47d183765c4fa500576c, 7272e95c5eae489da48155cb44fd1d29, f9177af849ee4e3ebfb09ade27a82b31, 73ba83ebdef5462e917482652176c4eb, 11b3dddce76f416ba3c734c72814b9e0, a7b157c992634d2f9e96cea34004e5e9, 87561a782e6843c5b1e83b3395fc03ef, 189abc198ed4486e9f3de6fc80a9e692, 2f223f6395bb4a2ba1fcc2ef4f077363 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9fdc499a3c694c77906d841a457d171c` / `gga-1:blarglike:304` | 94361cc9445e4beb861dee72e3a5fd39, 1a84e5e6358d41a09d906c3c5b55593f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `57dac55e85284dde8b581a703fff1e2e` / `gga-1:blarglike:572` | 72eed4f3119841419bbd028fc83ed519, 5e1352ccd4844c43a388aace884090a7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `1b837ede92e04a48bb57d933909de147` / `gga-1:blarglike:576` | 870a1c883c9944c6ba1e4ae44721e746, 81b6e60c467e4138be9ef3c5478ee818 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fa29d3ad5e1e496682ccacdcf206f3d9` / `gga-1:blarglike:580` | 03867aa1a8f148fa89d626ca2bb0a8c8, 39f26be234e4404f97ea2ce756a51a62 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9409081b9c7345e4a2cf56414843a543` / `gga-1:blarglike:584` | 81181c8d79e84c59b6b089862ffa8615, 48af53a2bb4b4748904b58db6f73c89f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0b70b71568034dd2b43a91ee539fd187` / `gga-1:blarglike:588` | 08de021c46574de0bc03e0637c180bf6, 33de3619112b4ddeba9541db12b87c36 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7887bb0dff384f56a1337935ad84c985` / `gga-1:blarglike:592` | d1629a0cd4434d949b248ba2e489540a, 1530b1d71fd647e6b72ff60dc5165e0f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `17b2b672adb24a74849c4a0f334adcd0` / `gga-1:blarglike:596` | b3eeb6c3f9f749589b4dd8028fa759f6, 0d9484867ef140a280a7fa7d3f93e943 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `fdf7b68a1532442ebb08823aafbcb3c4` / `gga-1:blarglike:600` | 0735bcc2c63b4bb786ef8a0fbe785f33, 884f08c4221748419b00eb18e6011429 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `d7a5350d92bc42c094144eeddbf890bd` / `gga-1:blarglike:604` | 54c89c8b9edf4e2f987b5053d907d71a, 838937012a594d04952a0112cb5649c9 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e1ba6c7014c345d4b149c179f22c4f73` / `gga-1:blarglike:612` | 4b61ed96f90b47968d7b00ed1cdafc56, 52df22a1eeb94e36bfd32159e48f2ddc |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6c1a4d2c1a1b42fa81332e6d97a14e9b` / `gga-1:blarglike:616` | 6a01fb7897c042339f7730c95c64589e, 3fa6846e62c14ee7b886ebe2ca4b4fbe |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| learning_failures | 55 | trace_explicit_signal | 001de0da0c9a497ba8f8c662cb5ddff0, 75a2117975ce4f829637abbd095e482c, 7ddae06cca0d45b69544628f70bf6133, 3323715eba094a0ea92d172bf08853f7, 4d40284af41440e8873d6289eca021fb, 33df1c5b7139464ab8d82ca7fa9815fe, cde5fa0a6c0641c48f7a125511ed662f, 78258f539a9a4a61953f912e6374579f |
| stale_guidance | 1 | trace_explicit_signal | 152aaf06990a4727a5adb6a1ab9d8cd9 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=295
- **Tactical LLM:** insufficient_outcome_evidence=290
- **Strategic LLM:** insufficient_outcome_evidence=5

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 4 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1, registered_indicators_healthy=1 | 226 / 226 | 162 | 56 / 0 | 4 | 12 | 0 / 55 | 0 | action_trial_or_execution_attribution | no_compatible_confirmed_baseline=8, change_met_confidence_or_repeat_threshold=55, unchanged_within_tolerance=162, repeat_observation_required=1, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=28, lifecycle_epoch_changed=4, lifecycle_state_not_applicable:uncertain=68, reward_has_no_action_execution_or_trial_link=1 | 7a07d4bc913945ecbba355476862f72a, cb84edaf955a44dda1932d782edf6e6c, 032a2a79461f4dafb74bb215d034ed51, 761d76ac1c1f4e439f7f9c1f40112a4e, a09ae951b0744a0986ccb38ce4906be2, 693af6e9ac1f4f8c9cd14da2445de941, 14a3535ee5a845dfa8c4f15d955ae508, 9847e276b33d4600af0d4ec0feee1fcf |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 179 | 6 | 85 | available (121) | no_positive_active_gameplay_evidence=116, two_frame_activity_or_title_transition_confirmation_not_reached=116, no_confirmed_post_dispatch_gameplay_input_interval=112, feature_frame_not_fresh_valid_or_same_episode_scene=90, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1751_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 241e5e4fcc64468985af8e86a18bc95c
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 7fcc5204debf4498b445bd56a5d7fd33, 0560a1ffb51746abbf94ce2d2c410ec1, 9f59feef3b404ee3999e3e663eecdeb1, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: d2a162730cbb48258ee7687d6c719b68
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 50.6s; refs: 7a07d4bc913945ecbba355476862f72a, 032a2a79461f4dafb74bb215d034ed51, 761d76ac1c1f4e439f7f9c1f40112a4e, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 531e70872dc04d7e8daa5fbbea9e9abe
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: cad7153bb3fe48afb000e70a5faa139a
- **0.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 47c4ace4cd4a4b7995d50b5a1a2d9e88
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 6141319838974112962aa393c257ed8f
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 992e42f387204610b2a99ab64543d27a, 0c0b52d6aa9b4575a99b7ff5e75af3d4, 7293780fad9042f1a2d7016a61b2f257, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 566e9f433902462db246bb47efd777f8, bc88b990cf934af5bb1017012154bb08, 8ffd824f47244752bd40fd18413c4203, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ceb06de2e6f42a59d69658c7e90396f
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 94d3c0562c2d468c849fefeb06b76e8f
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: ebc9e16e51324f3fa4ed0e80b7dd9644
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: ac92881c2760452394977546e789b787
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 725906bc4d5a40ccb4312d92ed507a97
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 9e7504bb6bf04b3c8fddf96ea49632d5
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: b1f114942ace4113a7698e9c97b8a053
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: eab536a734b045b7933c31e5b69cd9c9
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: a896dfad21d04c3590952010932a4e12, 014f9c3164fb46b992c8b24f01843af0
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 245648c4ebb648829c57b8b4fd481bf0
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 70bfd746e0da4a13b8488831e53f1ff5
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: b4dfe12c77d24a228679a74349a1c1f5
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: f22704d68f6e48c5bf62108d47bc7c18
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.40, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.4; entities=[]; refs: 185bd978bcec4e848ee846bc54675a93
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 2982c025558845e393b36865fff8282e, bb285e60660b49a9ac879cf30cbc509c
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: c6bc654c79fd4bd2ae0b28ce6cb9918c
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 534d9324be5641aaabc4657ec64afd88, 82f592c04da04126ae16f6db506514c4, 7b8052160e374beba4f103785cdbdd74, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: ea833332da7d49e59374a80ee48372a7, ef0272e18cc440c389769d5e38c563a3
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: dcce8b34f13f4f7ca4d15bfe5988076b
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 4d6576b6a1234f4d81cd4528fc91dae2
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: e6945ac32fe4480583f8b2c146966432
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 8d6a4eb8ae884aec94484f100952c4bf
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.59, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.59; entities=[]; refs: 4651254ddc974756811005e5f7932f6f
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: f184909a27c446e79a977c00ae77dc70, 625cf7510f114813a4b750d2dc43d39c
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 2fc1fbffdbd0460b906ef3421fea0c2a
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 8cbd93f4138445c19fab27865120657d, 881269c3ebd74dbca94b23d4878decb4
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 28cba232718144f189d7a91846fd468e
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 6c602d7f3ab14f0e99c21d94ac29a8a5
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 746d9860f30541359d29ce21aa4c2b6b
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 72080725888e4f42bb0cfa67ec80a7c1
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.43, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.43; entities=[]; refs: 82a02956ea89477ba5d2927448b3c0b0
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 680ff8d35e294101b622ef5f5311dd7f, 61172269e9e141778c689a792696a8cc
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 12e9840fb6c64903b2bf0c042883743b
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 83c343e641d345fc98c2055271dc8e91
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 3a388d856a0347ab82e62d4ff8488df4, cd8f76f696db424cad2df49f494ff5a8, 1caafe911a534e919a51e0a0230afaaf, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: bd89ffe8ff3b4a548929f4b014a9764a
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 0fdad02358ee44a2a19ce4aa2cbcf256
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: d91f53ccfc2743faa5813a18bdb3d998, 865a00eecafa4505aa81016abde9c88c, 9a4efc8cc3d64365b683dec87f0cf738, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: fa7832194b1a45cd8cee0a39723add4d
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.39, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.39; entities=[]; refs: 76dbd8ce1f6446949e3aa58a7d90739d
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 6b028354da9b4941828acb7541a21c7b, 8ddf1ab2b6ae4c019f147a30761fd45c, 81436df94b0941b2b7b11b7e99725955, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 9 times through 6.4s; refs: 4632e97abd584353a2c7601ae87eec5e, 73e695112fb24e23b2074e10605c8faf, 5b0884a3efe54906b40bc14865824ccf, +6 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 29a08078b34a4adaa9f7fab68271acb2
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 164bead604fe432caac3a5fb7f80e7d3
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.4; entities=[]; refs: 6ecd0ad107c44cc88b9f1364efe9b878
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: c7be2fafcaf149f6a6df13d9f84c2432
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 1e0e1dff5191493bb7a75141f8d85995
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 8df9ffb1d3654c728fad69396dea3879
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 8c57c0eca5554fa1b33ffd202feedff9
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 9093cffb18504f67b2e142a6f14eb448
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 0865df60892944fbaa9f0507adeb6ed2
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 9a57e26a39b44c4593aec41a9cf37247
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 7491c2661c8646e1861bc5cfc63e7a29
- **4.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0ee1115bed5c4ff090fe40d9ac203c4b
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 81458c7087974748920c728e7704f1b6
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: e9edd296d06c4d1ca43689f0e09c0fc0
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 95c4f325ed17496fa299117032e5afc6
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: aa89db1acc9744c3836e1f30a0027902
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: f4e92d0717604628bde547c33e32c0e8
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 90461e56f7bc4742941087f5f4b26561
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 5734f94bc9ab4801be2caca60717e6a2
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 4cd3513ccf074a418824a09491df6e35
- **6.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:132; expected_effect="produce the documented effect of ArrowUp"; refs: 73e3627364154716be1295fc24010abf
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: ccc6030e78b84ca288c99dc96ad3e0bc
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: e6fcb8c10c1c4561aaa14eb29bdb39ce
- **7.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:140; expected_effect="produce the documented effect of ArrowUp"; repeated 4 times through 8.2s; refs: 97bc394fc35048f9b1c5a197db6a7ebe, 358db53e924b47678e429d97d53393e2, 604a6193aa1a4c68b05934ab066d1707, +1 trace refs
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: f0a750233ad24a6ab9e40498110b5846
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 708650661399435bb9a6f565a50ae7f7
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 7ae67bd53a5f4235bab8eb5cee2f06c8
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 591cbc70a1a2477b9df2c160b498012d
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 10528cb070b143c583fc00fe7fb47247
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: f31fad887fd54a469a3b09404d0d9625
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: 3412c1e2ed364f8a9b3d50e2dedbc808, 6c652b06b1fe4b8a91f98e25f6d2c14e
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 7d8ee648cbe44b13a5f4dd404edccb3f
- **8.35s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the stairs to descend before the battery runs out; score; obs=gga-1:blarglike:8; reason="The documented run objective is established; the current screenshot shows the game has not begun, making starting the i; refs: 428cd6945765431597254bf50f3e382f
- **8.35s | G1** Objective validated: Traverse the turn-based dungeon, collecting nutrients from flowers and batteries for power, and reach the stairs to descend before the battery runs out; score is floor number × nut; obs=gga-1:blarglike:8; refs: a691297a2d4d4070a2afae1d2def050a
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 24 times through 13.0s; refs: fea71bfc61e5434e91bfad167f72c80e, a44ad95998624b79b85ca36191e010c7, 4631d3b211764282bb8654cb338a8161, +21 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: f1b6db455b374c3eb5bcac962acd63e4
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 12.2s; refs: df5a63dbe53941d99966e4a96a1a714e, d37cfdfb4dc844edb40687e3cd05bfe3, b1abd352bbb9408fa25a77a2e7989d30, +17 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 8015ad77c05747edb2fbb0129874a6e7
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 5ef595272996493ab77b71a17641409d
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 71f8688041d542d7bf758063c1a62ded
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 12.4s; refs: b4ac10e0ff74410c8fc0a921a95604cc, 8327e1f0a6184cc3b3a27f52c0cfd0da, 8aa0342fb262454bbbc8016639ae5565, +7 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 94433f434f7b45819c328592bf2cf9c2
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: b51b376d42084b6bb782bb9bcab1a92f
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: d7fee3623b3846c6bd08889864bd1379
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 2ab622856bf44532abef75b84a7f5ecb
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 5d13870f7d454454a29b999cd6aea0d0
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: deb42800950041ceaa2b5cab2c29161b
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 14ce8e08e13744c18b71662304c7f6a0
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 49fa7476747c4b7cbf9a1c3ac2d003ad
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 49d130123cb2402f8fb7672775aa2b4f
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 397fcf43bacb419ba0cef14528f9d812
- **10.75s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 255 times through 79.43570027896203s; refs: 031ebf67d02e467b9cf95a6a5e06a3c8, 493f8625f35c40e49ffd3e5422ca1c7f, 34b0a5bc9e9e4c9496a6e87d2e806798, +252 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 5c55061ceb2a4110b970e4c303be06a1
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: de36f3cf216e416ebcb3e269c2a823ab
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 52201828a7564621961e5236693e032f
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: f5610db6f3f34e4aaf8d3bb8a9084160
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 3797b531c732444a9e1438f0b191eaeb
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: 660cbea2cbdb4c2d8a433b65baa0d9e4
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 4dc07c333cb54ef1a7c9f2e4e8c2628e
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 4286ef6031024b3cb296f35fe30dd34e
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: d2d35678d9a34788b8c3e8cd451fc5f7
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 11f755fb892e4394b06eec5895fbcab0
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 3856eb051d054b3d9122da2029aef624
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 6298474d5d2d4faf9d0d3e2ce5d1ff35
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: f2ffba7fcee2423fbc0ccdc43f3ec446
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 13.6s; refs: 2c87baadee694c02be1f3c2fe0b1d7a6, 5f21da0ee0b2473eb6f84adb7e19c103, af0a6a90afa64706a2dd1ef3b501a303, +3 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: cca86a1bc86e44d4aa894732121520e2
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: 086b541105044a4a8f8ae2c56f6a8c04
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 4bdd36e5319b4bff9a87286d4c858d71
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: 5121c2ef7e154623a4eb89172d851bef
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 904d2694a66743e09f4401eb517862a4
- **13.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:264; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 9 times through 14.8s; refs: b8fdd1d715e24b28aad57f045643ef9f, 1035fab2f91e47fd85ca7ef7689d147f, dc7111f14c344f0eadfcca1631d61741, +6 trace refs
- **13.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:264; expected_effect="produce the documented effect of ArrowDown"; refs: 05406a77533c495495a5eb0daecb733e
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: 6db9395111f645e1a19de8875a309a01
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 215df6795542481596194576df80bdce
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: 1a77916807454b6eae0d9871c67da324
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 4c538bd815b645889afbb2a29d133373
- **13.60s | G2** Lifecycle success; obs=gga-1:blarglike:272; state="success"; refs: 27cc5fbab9d84f5cb41e5c829350cbd2
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: b6ef36797a6c4ee0b9450e81276f0fb3
- **13.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: a3a10c9118e94b97b4d56e771ea046c4
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 14.8s; refs: 0a305a0a5e5e4be5bc6f528c56d47b31, 369fd141e8bf47c8b8242ee8593b2631, c24b12e3571d48d5bc98cdebda7c59f9, +3 trace refs
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: f483ef60cfa14e6c8719174420ca052f
- **14.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ca210591cdce4e368450a0736503bd4b
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: 4ca22f8e2694440799e3c700a5aa2158
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 5f943bd347a146b1aabb5b12d8b8529e
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb901a0cec874d3fb06cfcf707b6180d
- **14.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 15.0s; refs: b823a0cf599f4ffda3edd17064da7661, 8980c9803eeb4b268f6cf4194b4653bb, e0f5d43fb4ca4deeb7fe93cf2ff325f5
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: a5b9cf7781f24901a0a1447a3a9f9acd
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: f35299d7596f433ca74ce124ad86dd7e
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: b69b9541d2054885a0d19e3a58f1ad8b
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: 53bca8c7ec6943d59f457c2afc5da56a
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: 7d85651ca957457ab0ac139b264835fc
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c7e9519e81fe48d29127817f736c8261
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: 16b7dcf81c1e47438c5c17e81184e9d3
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 69bc289a92b748c4bb71021e9b8833e0
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 498ed56b5b1d4b8f98407fac7a18d051
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; repeated 17 times through 18.0s; refs: 4de5260ea1ac4e2c891dec1f6f7b2ba8, 84f7ed2574ab4e049e6ffe923a6df4fd, a8e93353f4e94931b414215aafdb0863, +14 trace refs
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 4bd4409666294d908ce49504e463e345
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3930, identity=0.59, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:3930"; player_identity_confidence=0.59; entities=[]; refs: e248f1656afb4957874cab9cbbc7cb99
- **15.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:300; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ff68631457c14747be029f4223e61410
- **15.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:300; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 20.2s; refs: 9b7dab6df9044ff6a8d34621d15db97c, c9f28a9ad52747b6b2a98dc5c21b0bb0, 40bd2c26cf0e4029ae5b6fa251223876, +24 trace refs
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 08e425c47b1d42f2ab3ce10910ab1cde
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4018, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:4018"; player_identity_confidence=0.61; entities=[]; refs: 9df874853bed4fdeab599635630f654b
- **15.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f32cf51cf55c471680bb06aef1878e33
- **15.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:304; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; refs: 7c00f5e0be6142e0a56cdf0c1d22112c
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: b468dd8c32c446fa9f20ee229555c3c3
- **15.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:308; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 25 times through 20.2s; refs: 83a1f538996f46fc9d18fa14e24202cf, 4a2ffa1b79834c5e8d9596eaa18cdc9e, 88826440d1914cda91adada692163a35, +22 trace refs
- **15.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:308; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 20.2s; refs: 3f9c871d754040399c2836ba6db9265c, 5a985e1bead64a20b6541d9471e56e33, 5204d24f05b24caa842f9941983f007c, +10 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 6c29ad3cf78f4a50bb92db7b8477145b
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 43d10a91f4984408a7c99f58c7e5f06f
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: d1d7539302514097a0f274ad9fcccd30
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: ee6492516d834b54947530815fb154aa
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: a5589469ddcf4ab9b61fc593700ea97c
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: f17d43cd57ff4d90959ac42bf034b6e8
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 59e88ab2fabc49af803ce77935302ac0
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: f58cacd43b43473691d9ac7566591fd9
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 42aa128e6c6748a89f3c4f8b63ee6624
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 397b06e3a6874132b3320b9a2c0a0422
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6582a0fa91ae4282b823bf0714f75a2d
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 78e3ad4b6e3f4c91a3b8e884fce80239
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 62b6c095ed5645c38401d4d772307303
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: ce63c9d99ad543478e759ccb8a866fa2
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 87f6855a6c704b40bb202fa319a140d7
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: 7136553f5e964625849e1ccb8b4345bd
- **18.20s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:364; repeated 4 times through 54.0s; refs: 3a35c4c97a3441d2a02360256fb5a3d5, 214f926d2670441d9bb587ca7d0f3e34, 08a129e3b05a4a20a6bf90d86252df19, +1 trace refs
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: bf11d99cc8ba4677a525cb4fa4c400af
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: b976f3b8c20f4bb391ad85946a7cc094
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 187e574387a84e21a41563d7c8cf6556
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 0ab95910582d43b29155f5759eec8b87
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: d751b58f10664e328539e0ced8c53793
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 7919adb765674363b9c57895b400f4dc
- **19.27s | G3** Tactical recommendation selected; obs=gga-1:blarglike:300; changed_cpu_decision=false; visual=unclear; refs: 2ee8ece9143d46ca99d52735d6bc2af2
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 648272ac6ee9460fbced1bfefb108917
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: fe682abe6ce1417d973118d9d91c7946
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 4a1c9f89c119452eb8c2cbfafe0e2450
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 159e75052bbe4ee8bfe9ff619f3e2772
- **20.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:404; repeated 2 times through 22.2s; refs: 81ca58f5acf54c099e69ee088bbc7360, d05746fc170b4b25841aaa75fa68a8ea
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: eb8cf1b794cc4074a2fa714e4f48e6fd
- **20.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:408; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 25.8s; refs: a4847bc393f54f3f98fcf88bafb3328d, c6e2a040d65646ac854c7976d67b02f6, 5439d37c7b2d41a6949a5ddbf2ee4595, +24 trace refs
- **20.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:408; expected_effect="produce the documented effect of ArrowDown"; refs: 8a84a4e89a8544cf87d5ea696481ea42
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 25.8s; refs: 59793ecc60b1453cbef13bcae76d1ae6, 6bbae12a19fa492a9e1e547d56eb7041, cad4c9be427f4579aefa3bcac5bb2109, +24 trace refs
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: 772556306cc74b5bb5e3abd532d65a4e
- **20.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3f8076dbf4a24293b3a81bd4f80f301c
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: f990d4c1e4284a52a60d7e5db15f0417
- **20.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:416; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 23.0s; refs: 3cc7e750bd374240aeef609fed2545be, 03cb6480f80b451b8eddc3e012987982, 5b9168cadad44cef9b845f7272cbe055, +3 trace refs
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: c471dbbf6f1e4cb79a727b774cf2a616
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 21269de142a5493ca1ccf806ef0c30a7
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 30438f56349b4dcb80e374366cd729a8
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 1813a3e1131d4ddfa235388f0d959570
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 75a09da5dcc7457b98e2c81bb7554e99
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: e8bb5a5ed4c3402c9be10969f40397e6
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 7c77b445550a407b9574682a9d9ee1a5
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 489aaa3e7e634605be247fc87e47a5af
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: df1e1fd992804bd3b343c6120bbb93c8
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ebc4f61891bd4aeca560da31d3a7be65
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: dbfed975517c4434b91f2bb090ce10c6
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 41eb4da1f6034ae8ad19c5ef29e83500
- **23.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:460; refs: 7a753e04b3a04cb4abd1c7857fd96011
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 2119db02392b4cc58285b737eca1d9bf
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowLeft"; refs: 42cfa4396d74450290ca667f0aee70c0
- **23.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:464; refs: 7917afb8f9754952b33194c668a476d1
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+51 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 43c6965f3d0b4dfea508218dd47ec7cc
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: e1f2f241822c4d788b65c9f3a87da098
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 3819a82a18bd4ce7adaf5d365163fc72
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowLeft"; repeated 6 times through 25.6s; refs: 0ef5354dc860476c8a99d4fb7f2b913c, 2f634bbefc92435f886646957c413f2d, 8f90e7a33358463691cb93777f256255, +3 trace refs
- **23.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:472; refs: f86e8d83eddb427394fa48aa3b500941
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: e900e71c8876490a8af3763044d7d022
- **23.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:476; refs: e95c84bb44d74b5da9b4781301f600e9
- **24.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:480; refs: 15a5176046de449bad72f23c9fddfc53
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 01fdcf350cb14ff0b6d7440efe9df940
- **24.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:484; refs: ab20bf597cf64c38ade16296ba2fefa0
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9c526bf37ebc48de93b0bc50545078f9
- **24.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:488; refs: 3fd06dd843274197a61bf6752dca0563
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+51 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 9d7153ee25a24327890d2ef8b2b800f9
- **24.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:492; refs: 44cd9b66db9141d6bbcb97d5f07e8e5d
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: b32d314a02b0499e88c601ee1f2f2e37
- **24.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:496; refs: 68088717affd41108bbad785671e79d1
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2a626bb888d147c2980736794730db14
- **25.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:500; refs: 80040f02dc624c6692b47b4d67c66e3f
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f35a97624ebf4bf8a9e48527b130d255
- **25.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:504; refs: e16c691e9f3f403cabb2aafc36b44974
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: aa6422b2815343f78d3da6f15548a9f3
- **25.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:508; refs: 980f01bea55a43be8db4ba9ee0cf893c
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 169aeccda9e9453faeec2c35f260ab9a
- **25.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:512; refs: e2a9bf417c6b44edaf04880284e5e8ef
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 4b2c497293d043e5b445512967e40ea3
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; refs: d21939acfefd4d3a8c25e6e6c70883c6
- **25.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:516; refs: ec950c0853824898bca069a7e6fe2765
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ba5ead78760945fd9df7f8352e255a29
- **26.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:520; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 13 times through 28.4s; refs: ebb1f6be1c0245a79c7a06c09747814b, 19170b9e6db04a939fa493d2d827240a, 2bd3e8e5ae504d738cc57c0ce08cf17c, +10 trace refs
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowLeft"; refs: 8975fbfdbbdb4ff38317794448460f7d
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 9ec2cddcea074282804048917077fbf4
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 769249fe8c71453ca3f2fb39969f6531
- **26.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 45f3f36e749d4694883cbe40a101cdda
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: e6876263203d438898d12b336dfe098e
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 48638639d50f4fe98fbf72172d462522
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: 0ce39ba7cc50463aafa7f44f053bba57
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fd3bf34ad57a41aab4fc23360c834752
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: cecdcc98626340eb9df68294784dda2b
- **26.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:528; expected_effect="produce the documented effect of ArrowRight"; refs: b52670b1b8364b768da9d23332d5514b
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: f0582fb6b24242e7b3c26037b35b4f12
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: 1d7df1c783f34195a09ebaf6319b1c06, 04f2830ffd7245a597b30cfde79a871e, ec2cd7fdd7e2469a9384795793adbbf1, +2 trace refs
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: c41562bbe33c437d8846bd28a643f46a
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 214bbbaf91244b709cc188cea52eac6e
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 8d4d46f821494b08bbdc3103fb434290
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 80ceadc0e9a84b4b8b9af32ca5353f42
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9c784c36a62468088db1e12b1c16e23
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: eefc46e46c054a80bbf6d50fe013dfcf
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: 8483bcdecce34d93836c5f647d88cdf6
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; repeated 2 times through 27.2s; refs: a67ccb0833bd4a13abf984516327cddd, 8083d6b4fa5f4cb1894b9e6095f46fd9
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 563d41c32ec742ddbd503a3b828b5172
- **27.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:544; expected_effect="produce the documented effect of ArrowRight"; refs: 9ebefe3fe83944f4abae47ef8a68c70b
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: d7b9844a239248dcbb2a9916ac322c66
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 0c1773fac3c140c7978747c7d51dbdd7
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 32.8s; refs: 214adcfcf4b642c1be6a19af3eed7164, e7d1738230f64ee4a30b80c84233b1a9, 7b772c3c4df04af1a9db587b0cd5775b, +25 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 8cc79c5196254b3aa72f523f3cf3499a
- **27.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: a3f2f790b2ab43e89923c1e659891b2b
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 4c67b5ee42dc4290866b074373444a53
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: 4882d96324e744f7bf25c55d821fdf7c
- **27.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:556; expected_effect="produce the documented effect of ArrowRight"; repeated 13 times through 32.6s; refs: aef598e202f840da859d8478c4de2a7b, faaa00c3cf104519a1a149d7ce709c5b, f9177af849ee4e3ebfb09ade27a82b31, +10 trace refs
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 559ed54504c945d69d16462e9991fec0
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 1a0287d38456479296125388c373a208
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bee02368e0a746619dc6f6458a82bf43
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: dc2aabaa46064a1bbbd6e59147eee909
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 64d6b31544a647ca86c25c505d2c6c53
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: c9a50478f3a449fab270a07b0afe39d2
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: d8a95f8e895242d2bf313dd8b4dc5675
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 82faf2a837e24e7fa771acba1c5c3031
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 88042927b1c64b82b73785e058ca6b00
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: 9b2fad8eb63d49139d5bfdbf4b51bc68
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 60e383d77b564bb69786ef4f130a12f1
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33457c50fc0a4f7c99cac011d2ddaf1f
- **28.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:572; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=appropriate; repeated 2 times through 28.8s; refs: 7e3db25b6aca42e5b78a21aee6b31685, 6c5c4be34ab94d3da98ce1f17edd735d
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: a33d48cb698f42d0b3205d3a2a52513b
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 5537f90840aa4103b933dafa3aeaeed6
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; repeated 9 times through 30.4s; refs: 812c8ff851af4dd5839d538a00686256, 7b8df3175e6849dbb334754e64f84de6, 7e3aabbc6cea4d2a96562c44f546149f, +6 trace refs
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 0f06eb9359034a2fb942c94a11d2c472
- **29.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:580; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 29.2s; refs: 03675efef2114d3cac0e0e25e4001393, 96f112b2d95348bab049a030b2889c1c
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 1021710cd7794ad08167c3a67d3c48b7
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: a2c5fbc77b564007aa6ba1ff677cb6db
- **29.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:588; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 12 times through 31.6s; refs: eaf9d329fa8b493ca5bd4deaf701a5b9, f9476644030046dc92a9d651c7e6db5b, 2e68025279754ab893b507b76cfac3cc, +9 trace refs
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: f7b6dc7cf8c947649aa476c6ed525660
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: 8482de48e31641ff85d0af67f57ea72a
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: ec5222e504e14d9081748b230d22ff79
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: b104899475584d49908d39f371daed2f
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: a5cc8850b2014262825190ea9fde61d9
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: 5363098c126844cd9b695dd83f263c2b
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: bcc8181c1b344291b5e44adedd2c16b0
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: cc4e2b5c13ab4909b968cae815c07833
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: b48b9638e5c249f2bcf4cf5b90f06f4a
- **29.59s | G2** Entity state changed: objective appeared; state="appeared"; refs: 46a9346288794cb5b5f070e674e9816d
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 556a75e1995045a9bb64be1c0426fab7
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 894ad225d8e14098b65f85ae2dfc3158
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 3317556761d8421eb693dcbef61af742
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 58540b2261724d5eaf95bfb2ff118ab5
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 1238f9df1f0542de9b0a4495ca5eeab9
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: cefefbc5e5ae43aaa9f4d8eda565b695
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 11eca0399bde45e7a1f655e784cbaa90
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 056837bb374e4f97af646135b28da05e
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: bd2ea8eae83043459bbad5dfca959301
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: d500f151e9334194b401a34595ed7a61
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: f81f600abe5f4094af0bc9d692f56ed4
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 9956db534aa1405392f249028ad74519
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 98e5545cef8b4c85ad62a0a7c9461ca4
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 68586c0a80384fd6a890ccb88f5f58ea
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c594176008de4e959119af96bb63f164
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c3edd9c9ee1d4746802b12ab61e477ad
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 007f4073f02d446fae558fec579336ba
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: b9e4115cf7e340c0b68c87d6ee59abb3
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 943fed36f99d48729b77f994f7209982
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 5b6e4947148a45638f3abfa509424c6e
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: a76558ce75164d2da4daa911e91ca8ff
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 59f8b9b511904e4c9fb345d5ea391ac5
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: e6a935b95cee432cb92f513bf5a43232
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 4cfe4ca46f9449a0bedf0d81a971ea74
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c57f779133d149deba39d8ee807fcf3d
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 8efb5d8e6066489a9609c10056b3313e
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: e27024eb40d8455999a5098d6463a264
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c3e1fc19b6334177a393feaf350dd417
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 89ee7aabc33c4b3e902fae412a653b42
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: bc3e9e80a6f843a6a50fb7d9ac6ced30
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: bc802a451bcb458bb18efd3add422c55
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 1483a7a5782d43ed938bf788a8da58db
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 1015069815614cb39f609b9d6275aa85
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 71797c165d9141f8a30ed5b6f4f87aae
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: a1367251119f42a795c54cc5bec25bcf
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: a95d4fcf40434f49bc8771dbebc2658d
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 16eb2cb835a44b6b9e3b596912e88d38
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 5fa2aa1f15354551a8c62e2839d97ef8
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 7e4ad55a82634310bed515a8a9d0e5d8
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: ef6557ec189c42bb9be6e595078bff32
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 79fcaafad89d43b289468770ac030202
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 0a4efce722774185ae828a30009f10f3
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: f731944baa6248659816d514db6e3f23
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 9e967c1ca02a413f810fe36a461838c7
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 7943f5105e0242bbb5d1426223418155
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 069a6e46331a4b4b92c6216e623b236d
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 5c0fec8c19204f83add87a5796699148
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: edb254da6f174897b9e9a4a5ac57e6e5
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 450c0614c6344b2d8bde38f3cba349c6
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 09c11f8c44c143ef99312929cda8c83a
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 62d270d6bf424165a019524dc9ca32f2
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 069722a66fc54c74ac47a6fdf7da4c51
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: a168914b21da4df9ae991df31f8e752b
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 12043b5b8af64213b08bdbf3955e0bc1
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c1ecd6905d5340da933a90b782c820a3
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: e8b7d1e614474e1b8a17e40cd292e968
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: d3ce3f6968e34beaa7fa9b5d612180b9
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 24b39866dc8c417bb7d819a42c1f4614
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 4b4108799e754c37adeadd5c31e70332
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: ac49a5732d72465cb8cea909aac32a70
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 8d0037a0b41b4591b7dd0c430e7f71b8
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: c1eba71a1f2e445fb92a833b8fdfac64
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 904164d56d484b6cb490a91a5133315e
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: 2c9c66a3d6d74105b56a6984cbfe4953
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: d0b0c895598f42d7a4b92345354df3a7
- **29.60s | G2** Entity state changed: objective appeared; state="appeared"; refs: d82672bdf110485090a4087dfea4f7ab
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: c248b15f725546409425ee76857835b7
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 0befa52b214645fe83dc809357a81c3e
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: ed4f8f3cf5634864b8615f2c0d3144d3
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: f4b90102c7c64036a03d9aa595865772
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7c2948b46b384ee8a1f070368ced56cd
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 588c40f108bf4f3b843e0eca01842544
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4281b2da13c146e9b4bbbb3e836b8b6e
- **29.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8120b71b3e56443a87b56eb6fae2bba9
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: f01bcb924c094149b08b1fe57fe5ecc8
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 3995c1c598d6431ba7162ca5fe5f0c09
- **30.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:608; refs: 9928b0a878804ebc9f6e2a1d73ff7dd0
- **30.41s | G2** Entity state changed: objective moved; state="moved"; refs: 055f17e3b362473f9dab886646a07904
- **30.41s | G2** Entity state changed: objective moved; state="moved"; refs: 7631fabccf8149f0a734d11a1a81b350
- **30.41s | G2** Entity state changed: objective appeared; state="appeared"; refs: 3d7a2dc6776646a493d45514427873b7
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: 6278410d29e649978a49dc5a3eb897e5
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: 2118c8c11d734318adc1592bed64a8a9
- **30.67s | G2** Entity state changed: resource moved; state="moved"; refs: 424db7e8d35d41868c4b5bdd7676d9b6
- **30.67s | G2** Entity state changed: resource moved; state="moved"; refs: 4c5416b01d3a4336975c5ac93d7988d1
- **30.67s | G2** Entity state changed: resource moved; state="moved"; refs: 0537f6eb074b4cf7a0ef8e8172fcc315
- **30.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:616; refs: 80512c7ba8fd48ec9038756be5acdb84
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: b8cf714ac0f243f293e23f19618ad767
- **31.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:624; refs: 345f8c4ce3b94636a0cf9550512bbf97
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d5170dd77a4a4536ab2e748189cc513f
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: d74a910f44c54aa29e7e9386bb5bf4e9
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1060137c5b734feda0b8fb801d89558b
- **31.49s | G2** Entity state changed: resource moved; state="moved"; refs: 5abdeec44d124300b34c587fa99b30bc
- **31.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: f97bce31f7ef428e93bce4da996abf23
- **31.49s | G2** Entity state changed: resource appeared; state="appeared"; refs: ef5fdeb5c0ee4a609e83ee13ed497d8a
- **31.49s | G2** Entity state changed: resource moved; state="moved"; refs: 16991086eb4f4d7b98a69a5b3efbff13
- **31.49s | G2** Entity state changed: resource moved; state="moved"; refs: a21e2cac08e043df9dc97a2f1c3f98fb
- **31.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:632; refs: 627c1704c28c41389cfe26657b6b88d4
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 97d788ea60c0444d836750ea07c51cb8
- **31.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:636; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 32.4s; refs: 364514b89e9a47e993df6f0f7f4904d5, e6cb8b8765c94ad1b45ee9f8b1da3b24, 574d02f9314a478ba9d18ec86db9e3ea, +1 trace refs
- **31.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:636; refs: d064dccb9c554d08b1004ff1585961a0
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 089bca429a0b480f85f5601d87be640b
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: 611a37b6fd5c4ecfb3da792171b747f9
- **32.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:640; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: a83b5e418f3845faa73bcb3ab8fc93db
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: 84521743137c48c7b661fd4d5eada082
- **32.04s | G2** Entity state changed: objective appeared; state="appeared"; refs: 04c6fb6673964f22895cdfd1805c9e6b
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: c06eb03829fb4575b45b4969d7752912
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: f46aa4ebcea949b79a385bd5f015197e
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: e5a79ef9e1684bcbb828294a94f16675
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: 3f35da95691941b4aed939f090493ac6
- **32.04s | G2** Entity state changed: objective moved; state="moved"; refs: e6addd771b0c4829adc1b60596e7e4d7
- **32.04s | G2** Entity state changed: objective missing; state="missing"; refs: d1f0dd2cbc114b558df5842ff4ba6744
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: 9bce0a1911b2487b9fb42890888c1702
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7988cada7804f94b702d9e9560e568c
- **32.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:648; refs: 0d4ec240b1cf46c9bdae6a2abdecdf62
- **32.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 24f5832072a14ec4b6b90d7ef59efb9a
- **32.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:652; repeated 2 times through 34.4s; refs: 4eb842f48a244efca03a38d9101ceaf8, f016a69208a446978420a6efa2ab0ef5
- **32.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:652; refs: ce558f031b614b8c8d425c713a374153
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3700dd7f7e084a2a87f29046a1580865
- **32.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: a6e5256d81f7402dafa4cd9a5d627ec4
- **32.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 33.0s; refs: af5e40e3da6d4942a3574be54072dde5, d13613970330461ba01503efc06ce19f
- **32.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:656; refs: a12bf66f15c54e04a4dc76ba0ff9b679
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: e0002c3fe219493eb03bf09741ed24e1
- **32.88s | G2** Entity state changed: objective moved; state="moved"; refs: 9bce817db2194be4a5c3a982d7f3dbc6
- **32.88s | G2** Entity state changed: objective moved; state="moved"; refs: c288b19e898449628bf4596340dc00f2
- **32.88s | G2** Entity state changed: objective moved; state="moved"; refs: ff22fe88baa245828e75752682454770
- **33.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:660; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 33.6s; refs: 0607d1059b134423804156b30de4b56d, b4d1c1d5f38043f79d9483eabad3ff7e, 4afa9b792d394ad0955750633b60c4c3, +1 trace refs
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 38.2s; refs: c4d22c0f227044e1a14788479feb9123, 799b6bb693314edc968487340ae09acc, ce766dabccd34d668a727076321727f3, +24 trace refs
- **33.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:660; refs: 35d84f3f55f24907979a638abd2d153e
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2229e953b51c44bd955f37ae33afb5a7
- **33.14s | G2** Entity state changed: resource moved; state="moved"; refs: 9c90c86a11e44effaed80a26bef0cbcf
- **33.14s | G2** Entity state changed: resource moved; state="moved"; refs: fcef2853b78244f49622d9449fb9549c
- **33.14s | G2** Entity state changed: resource moved; state="moved"; refs: e05278759a4b411eb9f31719caab0de0
- **33.14s | G2** Entity state changed: resource missing; state="missing"; refs: 7ed4ffc4b98740d5863bd553ff87f090
- **33.14s | G2** Entity state changed: resource missing; state="missing"; refs: cb31da1d3f1547789bdc4e4bc2fa4297
- **33.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 346fa224249a42adab7928e3bd3185ad
- **33.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:664; refs: 80037a940e2448029ca514bcf833d4fc
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 950d6f730f1b466fa058364664fe7ab1
- **33.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:668; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 37.8s; refs: e012069f08c64d68a92934d1bd8a3882, 6facae4f45e84357abe355df6728943a, 36b1261186824df98d0013c978ff2735, +9 trace refs
- **33.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:668; refs: f0876a4f96a8450e9c8bacfcb38c6da4
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=54 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=54; refs: ea59d38787264e1fac5af684df309ec1
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 11c6a19d8db142e2bbc89a6f023d2378
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 41c789cf09ec49e1b20585112c3e7498
- **33.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:676; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 54 times through 44.6s; refs: a98b300c529e4e6cb752a68642e1001a, 21d3cd62e8054c34854232d7d7eb7bcd, e2e6718ca6564f2784bea9b2599e3712, +51 trace refs
- **33.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:676; refs: 9db31f996e7145c7b7ad1c5011458dec
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4f3e099ae18d42159f1ac32e4b2f7af7
- **34.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:680; refs: 6f9a947d398e47fba2fe213ba5406101
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: a3f19e8a02ff464b81b3790da2d78fdc
- **34.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:684; refs: 9d9e8a55a7314d0bab3f6b25b268cf04
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a74c985ae67f4f7c8705c41f72d3a3c2
- **34.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:688; refs: 85780a99551a4e33bb8a2c2fef4fad2a
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 12232863da614d85ae08675904282d04
- **34.48s | G2** Entity state changed: objective reacquired; state="reacquired"; refs: 5487a77f6014459aa615bf570965d5bf
- **34.48s | G2** Entity state changed: objective missing; state="missing"; refs: 3629817373f2433591ae503c6ac89e59
- **34.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:692; refs: 5e9459f54a174ae0aefbd9aea3e4649c
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 9adfa8407c574b2faf0d74b32651b74f
- **34.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:696; refs: d63599264a9342a3a8aad213bc3765ef
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e3c4f57c9ba84bffa9ca50e5a5a26dcf
- **35.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:700; refs: 699b0a1dfb234e90b0a043dfef2bc376
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: b0daa95a8e9247a097ce101b62e63f5e
- **35.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:704; refs: fb25a26bcb0e4fcf8b46bb55fa842056
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4c64e5ed47584882b11d8dad8062349f
- **35.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:708; refs: d47a343082d949dbb26e20c48b702738
- **35.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:712; refs: af1b429d41e1458e8d59367d68ef5d71
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 55ec22c8be334bf9ad2b0e01110ce124
- **35.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:716; refs: 1d2edbdbd74a469887177e1be6e73bd1
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: bfc75d37989e45d2b653951679a42ea5
- **36.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:720; refs: 74c54b235eeb4403b89472cd2c41d41e
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 804d4cc8ef5a41969d5a18dcbd953c7e
- **36.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:724; refs: bec60d5683ec4eb0a2999ba7d72a7c33
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 2734933181834000b9c314692db44e43
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: 55c49eaa318644cd96eb9e21d7da6d64
- **36.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:732; refs: f4a9cf1e5b7b40f89ffe9f8a3085b371
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8213c9ba6740432cb172ed9be2b0e1f6
- **36.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:736; refs: 3708760bfe99410bbe56b83e5f7b44bd
- **37.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:740; refs: 459283413060492c83bdae5f181fcca0
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 5c04876356e443e5be0c3f5b3faa6385
- **37.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:744; refs: d4cc5cc907774fb4a896fae1f8a999d6
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37fb65eb949e4b96a3e4a0529616e874
- **37.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:748; refs: aeed4aac5a7744a79f4f5beb993a5ecf
- **37.41s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:572; repeated 68 times through 79.43917264405172s; refs: 926313a641514cfba8dc6bac27c2f622, 9bf2e10d505940658a360fbe25b5f413, 473974a9eb534d3383fedb518d6d4a44, +65 trace refs
- **37.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:752; refs: 1a1dd9f1a4544584aed3a9528cce0f78
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0d32a9bde074c84aa7554e9257a9b54
- **37.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:756; refs: 0ee532b7087d422a987979981cd2bc6e
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 5e625f9ff87d4502bc252b336b4f09a7
- **38.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:760; repeated 3 times through 46.6s; refs: 70b5cecdfc7f4b9f89c0db1c0f25f4f0, 00cb65a410944ec495e4d6a7faf5075f, 92496ba750bb4231b2279e3e6df1cf02
- **38.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:760; refs: 2bf785efb2504000a2595fe477517065
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a3c9a38fcd034619b2c3def4f8e09f62
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="produce the documented effect of ArrowUp"; repeated 33 times through 44.8s; refs: bd5a2f1e9c404877ad54b34ed8763985, d5dc10858a7f45ccbe4e9fe0bf1fa9cc, 81d70681d8714c36bcf2781b7e4841d7, +30 trace refs
- **38.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:764; refs: 6f427dda275b4a2e84fcb4c659a968e8
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+51 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 416476182abe463b8de7b6bcfeebba9f
- **38.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:768; state="success"; refs: 702dc9c8c868486992c53636cff5d4d6
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: be8975e28b5a43ce8fb471441c8179e8
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: e02d08bd374e410ab88f7c212fa43fc6
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: ce66c843e8e445f78a895b8a07d8eb7c
- **38.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0dac12b9fd8f45e6b129e67cbd74a21b
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 4814355fe1964f4294e1b915e61b4557
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.4s; refs: 4e6cbc18ba954874a1ada1acb9c74d23, 91892b568e9e43eb8cfcfd84a4a800d7, 85b076477391417f805f6ddba500ffb0, +2 trace refs
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: cc5c0b53a5c44a7a9ef35869c68a9a7e
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ce009fdaad84cc49d7eef48485bb822
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: e5480f2974f742efa6d7785716c4f5d2
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 4b5c0714afe44560a68a801fe77296ad
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: 056ee5bcf87244669609e037002d3793
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 2448129b0a0141f691acf04fea670da5
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; repeated 2 times through 39.4s; refs: 9d6472f0a1a44732a147b98fa2aa91f2, 2e0ee574d8674a0aac08f48dae1ca873
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 2f6b21191e8145849f0e1d6a4fc2e782
- **39.27s | G6** Learning update: action_sequence; obs=gga-1:blarglike:600; outcome="repeated_stagnation"; repeated 4 times through 69.5951915839687s; refs: 6949c79ffdf54e88bad55e34c4f7952a, aaee78bd77d64acda66536a49526594c, fae596145a484d808af6e27e62ba26c8, +1 trace refs
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: ca94e5d1ec694b36a93cf0843b652366
- **39.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: 54758d96bee4402d83cbf8cd9dc180fc
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 44.6s; refs: 772f357a38724cdbb49e83d8f9211625, c3140a96955142f18f3f598efcd27a6a, 4456692132594d6e9af104bdf129aced, +22 trace refs
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 7ac3edc30f3049e0b69be9c1f95c70a3
- **39.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 538b28aeb3cd4f1983fe251982348a30
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 393d4abe1d9342328752e83b362246f0
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: 3d12a809089d4e9a8acf6ef303342225
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 8429af83731b4c85be6ba6a444a4b7e8
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: 3eee45a23ddb41ee99dd798d34145a7e
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 19510cfd23274b1a9c8ca95e97035016
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 53e457005ac140eb98f93ebcffabf574
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 62c1c93fa94e408aadbb87045c52f22c
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 36b07cd7968d43f693b6d432943edcdb
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: edaa36fd941b4556be3a19032373b664
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: 7ea20ea3131a42d59a3747d3e06bcca9
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: c2e043020c05424a8ce597d87b098620
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 11 times through 42.6s; refs: 5aec877bff8646d9b7b695c035021097, 88636ebff74b49809d7f87459a014fd8, 0266c490b79b4deea37ea35fc1bf2e2f, +8 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 6714a4cff2d74f5e8f7e6e93e16db8c3
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a8e1da05444a47cab21d5b2a3a317adf
- **40.62s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3eacb2100b664e47ba569f0da65f828e
- **40.62s | G2** Entity state changed: resource moved; state="moved"; refs: ef6712883afa413abb69ab83c616a326
- **40.62s | G2** Entity state changed: resource appeared; state="appeared"; refs: 456fd65b878b4eba8fea54bf9b0777cf
- **40.62s | G2** Entity state changed: resource missing; state="missing"; refs: 35e01bac3aad4b40bafcd7979da71211
- **40.62s | G2** Entity state changed: resource missing; state="missing"; refs: ceb0e9974fd74494a1083b797a444ae3
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: 326cfea2ab6048cf976c9c86ae591d48
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 59588d751d9440f9bbfdb793590a004e
- **41.19s | G2** Entity state changed: objective moved; state="moved"; refs: ad300879416346e2a1102933666a1f04
- **41.19s | G2** Entity state changed: objective moved; state="moved"; refs: 30adb62f5b594f6db664e7710300c6b1
- **41.19s | G2** Entity state changed: objective moved; state="moved"; refs: de05ca559d934924a300692f778e5c2d
- **41.19s | G2** Entity state changed: objective missing; state="missing"; refs: 630960d994ff42f79d8f1cb4ed7b82dd
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: 0b992fff1fe54137846632a49d3a8c75
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 5ffc017be9b34b3e9ffabac03b1eafcb
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 586a299924904746a3c951784670fcab
- **41.72s | G2** Entity state changed: resource moved; state="moved"; refs: 48de301001c44d8cb01e7a085bbc1eb9
- **41.72s | G2** Entity state changed: resource moved; state="moved"; refs: e5407c90c533480a8d9fb346e870a9d6
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 429118cf7a2d4f6bb07d1ebc8acf3aba
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 7724b264452f425a9984ddfa118374e4
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 1849ed43d63b4f38aa75eb192109c742
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 1b8bf86371e94e38a6301dc4e2791540
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: e5eb5c2bbc3a4fd99c0106b26e37e221
- **42.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:856; state="active"; refs: d82b990cb5024bfea52cb05709d29e79
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: e1b4586ad069418ba4a26fd79e0c057e
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: 0997923c2ff144418c3343a639cd4941
- **43.09s | G2** Entity state changed: resource moved; state="moved"; refs: badf96276c4242c98ca5a2165bdd48ed
- **43.09s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 66ae88c79a9f452e802db8afb5cdfb41
- **43.09s | G2** Entity state changed: resource missing; state="missing"; refs: 20ac4e148ac34e41b239ff4e828b41e8
- **43.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:864; refs: bab0fc9a777e475ab91a97d54e55eaa1
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9cb852c334454139b90b0f5138039eca
- **43.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:868; refs: c8fbea7183254faa909f43430f4ee372
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+51 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6b24120037ba4dfd9a403ca27ece5b5f
- **43.66s | G2** Entity state changed: resource moved; state="moved"; refs: b1c4736047864ca6b3a36b6b59bebc0a
- **43.66s | G2** Entity state changed: resource moved; state="moved"; refs: 67868e0828fb482ea9ea696123dcee2e
- **43.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 626270b028bf4db8895c3255b7df4e28
- **43.66s | G2** Entity state changed: resource missing; state="missing"; refs: 063223a1b1b241d29ba18bfd439bb410
- **43.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:868; valid=true; value=0.66; refs: a152191233fd4c9bac029a486c59aea2
- **43.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: c708a22ca3d94f7b810b88413fe72d56
- **43.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: 49943dc6e63f47629c0ae4872f63d534
- **43.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:868; valid=true; value=1.0; refs: b0a3a12eda2c40c9b153aaa691fd6e65
- **43.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:876; refs: 7caade15209646968ca3c5fa1d1ac167
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=51 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=51; refs: 5d8e8932fc914b05ae945ee73c24a8aa
- **44.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:876; valid=true; value=0.64; refs: b6f59a8c5dc942cc94fd3c2e749340c6
- **44.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: 9ae0bab981e540cca953d03180579f26
- **44.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: ef846d76de1141cba51ee302b2ff803c
- **44.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:876; valid=true; value=1.0; refs: be2615ad83394719ae75e06207d05188
- **44.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:876; reward=-0.018000000000000016; repeated 4 times through 44.6s; refs: 001de0da0c9a497ba8f8c662cb5ddff0, 75a2117975ce4f829637abbd095e482c, 7ddae06cca0d45b69544628f70bf6133, +1 trace refs
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: ba280798ecbd46baa4047585f6f6c3c3
- **44.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:880; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 2a1a877a9f2a4eb4a158f3da6dc3cd12
- **44.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:880; valid=true; value=0.62; refs: 235d3d5cba60425bba9494a8e6e2d791
- **44.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 5eac4518c10c4d459573c48825369d35
- **44.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 48096af523e54ce69dca4f4373c2c7cc
- **44.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:880; valid=true; value=1.0; refs: 5d3d0c6d1829431a91ab96aa75172dbb
- **44.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:884; refs: 78c16114aea048ec89fc1097156849bb
- **44.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:884; valid=true; value=0.6; refs: 155f473366344607a8250e061fb665eb
- **44.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: d6a2efb5f8b44c129a4b856ad718779b
- **44.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 662ffed69f8843feb2262d738d5c32da
- **44.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:884; valid=true; value=1.0; refs: 69a607ddd0764926a52f5322049dea7d
- **44.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:888; refs: 896b0c18d0d14093a90852977ddb889c
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 66076a2446c44f22a69ed09a1917241a
- **44.48s | G2** Entity state changed: objective reacquired; state="reacquired"; refs: b71ee76c5cd941b491bd8c4cc90dc074
- **44.48s | G2** Entity state changed: objective missing; state="missing"; refs: 5e4e9c4ba67d40b59305b75645d182c5
- **44.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:888; valid=true; value=0.58; refs: ac822ac3e1ec468ca0acb7cefb6aa2b5
- **44.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 85ff635a2d134a1e9f154e7ea05ece0f
- **44.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: e096f3075a324ed288a3812395a5a6a7
- **44.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:888; valid=true; value=1.0; refs: 1a64776b72974489b6fd87671d54c603
- **44.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:892; refs: 95aa508dbc3e4e2194c609b073b3e60a
- **44.76s | G2** Entity state changed: resource moved; state="moved"; refs: b1e9b0845b1e4c769066541536fff7cd
- **44.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 45d49853d6b34c1aa6323b0c8fdba0b9
- **44.76s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1c629424b4b144c4ab5d99e5ed39b2b8
- **44.76s | G2** Entity state changed: resource missing; state="missing"; refs: 9568a70d2d4f454e96d6ec63e88c5e66
- **44.76s | G2** Entity state changed: resource missing; state="missing"; refs: f871689a9a694e73839b31cd18114f24
- **44.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:892; valid=true; value=0.56; refs: fc1223c3747d40f6ae00a25b5709d2fb
- **44.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 0145829ee6654d69b78b4d900767ff1c
- **44.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: b2e00f364a754bae8fb93259e27cf57f
- **44.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:892; valid=true; value=1.0; refs: 1f2aeb0f82a34b1ea3c5b3f78185e51f
- **44.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:892; reward=-0.017999999999999915; refs: 4d40284af41440e8873d6289eca021fb
- **44.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: ec8cd454d9334671b869f2a183dfeef2
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 20ed56fdd07142559b3e0dec85dae1a4
- **44.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:896; refs: a868f2c57b5a4dcc95e25391884475b5
- **45.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 267d04b742d1439094ea7943a4de8214
- **45.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:896; valid=true; value=0.54; refs: 5e1e9f86132845f78e214c9b4e236425
- **45.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 417cbb910f5b42278ebc7aea43fba185
- **45.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 99c914113ec64a7ea4c7519dcfb2c9e9
- **45.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; valid=true; value=1.0; refs: 0df78750295d4d95b58e66e19eada126
- **45.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:896; reward=-0.018000000000000016; repeated 4 times through 45.6s; refs: 33df1c5b7139464ab8d82ca7fa9815fe, cde5fa0a6c0641c48f7a125511ed662f, 78258f539a9a4a61953f912e6374579f, +1 trace refs
- **45.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:900; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 15 times through 47.8s; refs: 9965ba644381412abab486a2617494fa, 0ace5c5fb25f4aa9941d06e6416456d4, 79daeddec02c4880baeba0efbcf69dc8, +12 trace refs
- **45.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="produce the documented effect of ArrowLeft"; refs: 0caacd46a70e4aad8245bd585fd7f3f0
- **45.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:900; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 50.2s; refs: 8f92c6420e8e4c83863e97688a5fb07d, 13f1dacb486d4f42998cdbc65ef26707, dc0501ef7cfc48e09db542dfa8b4af59, +24 trace refs
- **45.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:900; refs: e1422dd9efac4a3b913abd61494d38c5
- **45.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9cb4d89056494de19a7f69b6f1afcc56
- **45.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:900; valid=true; value=0.52; refs: cb9fd1f656e04b25bf80698861ac630f
- **45.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 151b81274e2e449abb493769c9391665
- **45.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 7182b7d560e742fea5c60a9fa9465676
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:900; valid=true; value=1.0; refs: 8a0bfca20093432d95532593ab854de9
- **45.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:904; refs: b1489706328b431f9f0fcb2686db71d8
- **45.32s | G2** Entity state changed: objective reacquired; state="reacquired"; refs: 71a42eca6110414bac2e9ee469ea23de
- **45.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:904; valid=true; value=0.5; refs: 16945c9f6d5b4360b024f2495c76e1ff
- **45.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 1e1fcd8029014d75b8300e119aa8ef48
- **45.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: 44822bd36e934a628adb76d0082dc5c0
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; valid=true; value=1.0; refs: dac026360bf64eebb93caa57d9c98b32
- **45.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:908; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 47.8s; refs: 26e3828c36404c24b6b8cac6747c3b7c, 47bd30fa4da5429e8d478771ec4fd8cc, 629b38e07fd34d62ac4ff9c59f01274a, +4 trace refs
- **45.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:908; refs: 2f093fbc3458460084b888ffc8460c4e
- **45.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:908; valid=true; value=0.48; refs: 072a3391d6304955b9fcdc500cc167f6
- **45.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 97b31230906b4a6d86d0957d61e39dff
- **45.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 7ee3ed1188694fa8a259e9678bd193bf
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; valid=true; value=1.0; refs: 4ee4d99a1de54a0d9539e022113be5ed
- **45.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:912; refs: 4cc20932f15c4712bf404bd45f9ae3a3
- **45.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:912; valid=true; value=0.68; refs: 44bb67bfb9db46d093596efd506364dc
- **45.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:912; valid=true; value=2.0; refs: ae40515ddf7b443c939db0482518f43d
- **45.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:912; reward=0.18000000000000008; refs: a6eba39c67a546269e8640de3d1bc65d
- **45.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:912; reward=0.9; refs: 9f131031cea14746b55a6d90d03eb6e7
- **45.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:916; refs: d2dd1a16048c478c9e4dac19ed1fcc70
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: afb4ed0c2a5c4dae935ef892e90c9396
- **45.86s | G2** Entity state changed: resource moved; state="moved"; refs: d52e3090b4de4983a91e8f0c472f5316
- **45.86s | G2** Entity state changed: resource moved; state="moved"; refs: f48e8ab7ac604a8a958518381c82b647
- **45.86s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 519f6155998545d3bf54f42f0667d3c1
- **45.86s | G2** Entity state changed: resource missing; state="missing"; refs: b54bcbfc5f6e42a3b19a59b5e2d19a95
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:912; valid=true; value=1.0; refs: 9dea71c4ef074772a66c0def8e1b8eb7
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; valid=true; value=2.0; refs: b4d6f2baf9644d88b61ce8fe3b3c1dfc
- **46.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:916; valid=true; value=0.66; refs: 7af6f4acb74746aea20430c0d993737e
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; valid=true; value=2.0; refs: 0fdf3b24e11b4c4589be0afd63dd38cb
- **46.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:916; reward=-0.018000000000000016; repeated 2 times through 46.2s; refs: e7cf051ce15a40cb9a423ead39b9ccf1, 7c9973e61f3c4820adbce2500d41af40
- **46.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:920; refs: 85ed33e2fd174350bc15ed6805af6a10
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=0.64; refs: d443e7b2746f45ab8d4fca24c4b2facb
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; valid=true; value=2.0; refs: 2ac0c2db503044d9a66be6cad058aa03
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; valid=true; value=1.0; refs: 63f75ed4cb8f48f8ad3aace13839ef17
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; valid=true; value=2.0; refs: e00cbde1697d43ceb4e94f3072739438
- **46.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:920; reward=0.8; refs: 2d624013cae34d26acbd5b997588f906
- **46.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:924; refs: 8c79f8de3a8240d4b8bfa42276444553
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4c954d615ccb4f838fe4a1c7c51b375a
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=0.62; refs: bd042ab4a591470c99d428d1348931bb
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; valid=true; value=2.0; refs: 9177b58685444a058134fd838d387b33
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; valid=true; value=1.0; refs: 45af971877f94e528c65941c8744d7b2
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; valid=true; value=2.0; refs: fc195094a1dd4149a998ac9d14600775
- **46.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:924; reward=-0.018000000000000016; refs: c254a23ce2fd4b3e9d8649005d37aa45
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: f7b5e02d142b48c4acd815183d7249c7
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=0.72; refs: a94859b62b324475813f588e9d3af806
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; valid=true; value=2.0; refs: 9a76fa31905e4c8c844b50d18816fdcb
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; valid=true; value=1.0; refs: 0ba4abfb44164b76a60639895985c99c
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; valid=true; value=2.0; refs: 18a3b873de294a0d88bc0f2c3ae958c6
- **46.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:928; reward=0.08999999999999998; refs: 33311a89b0e7471cae8a4a05da6b6fa3
- **46.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:932; refs: 9760a6ef33c84ddd9445bfb213abea58
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=0.7; refs: b5b73c5e95f043c3802f142b37b2c127
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; valid=true; value=2.0; refs: 98ab06498c5a45d6af8dcdf2b4c9c817
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; valid=true; value=1.0; refs: fd0e3467440448d6ba313fc95aa104ef
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; valid=true; value=2.0; refs: ca31ddf0589f42f9a2540793b14a9bed
- **46.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:932; reward=-0.018000000000000016; refs: ffe602eedcdd4cadb5d51bb48e245c7b
- **46.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:936; refs: 0fddf5b7616f459eae1976f440e345ed
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=0.68; refs: 0f0cf934405d4c26a62cf12d9538ee35
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; valid=true; value=2.0; refs: b8827d6025e747d5b4cbe2fed95f0b7b
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; valid=true; value=1.0; refs: a5ffe3f9c4084776b83e0a834cdf6d0c
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; valid=true; value=2.0; refs: c3e88fa3ad414f3d80bc2e47c3f5a2db
- **47.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:936; reward=-0.017999999999999915; refs: f1b0b156bdc64b708c0d699baa98db24
- **47.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:940; refs: 189f1579df174abd9264b62a7ace25db
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=0.66; refs: 0f15630fcd2a45f4b3d080868c0a0274
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; valid=true; value=2.0; refs: 55f14cd4c57f42858deb7df30206e75c
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; valid=true; value=1.0; refs: d88012f380a64486a280a5700fe72d19
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; valid=true; value=2.0; refs: 9a4669a9e7224573914aefb495ba4554
- **47.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:940; reward=-0.018000000000000016; repeated 5 times through 48.0s; refs: a6e7ddb86cac470ba55aac907aa6f6f5, c426212fc40e4baa9a1d12e00c25a095, b31bde67e90f4b21bb9476d63b752592, +2 trace refs
- **47.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:944; refs: 92d5c3ab723c47a98c46f7fd54a52084
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: a90c39423817476e86ebd2cacc0058bb
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=0.64; refs: fc8371899c0747ae874153a25de26085
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; valid=true; value=2.0; refs: 4a3c20589086423ba65418376dd97b55
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; valid=true; value=1.0; refs: f82b5b8023d04bbebc3ec12c836f353e
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; valid=true; value=2.0; refs: 99f3116a374d49f8b59756e75efa3bcf
- **47.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:948; refs: 9b69baa8fcc74bf294b2197918d268f6
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ea406c290287488eb39f9adc23818dc8
- **47.49s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a9f724fcf27c4b83a42f13343f4e5584
- **47.49s | G2** Entity state changed: resource moved; state="moved"; refs: 10c0551133e046efb0dd81df61107512
- **47.49s | G2** Entity state changed: resource moved; state="moved"; refs: 573adc33b2af4ccdbb0ffc99c52db953
- **47.49s | G2** Entity state changed: resource missing; state="missing"; refs: ef9b5ff9560c4315bea4637ea3c9e738
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=0.62; refs: ea3a620ef5d247dabf11f32985867e0a
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; valid=true; value=2.0; refs: b8d7b161114245a08e4d0a2c788ff535
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; valid=true; value=1.0; refs: 33a2393abbc842a285fb5be82c2776c8
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; valid=true; value=2.0; refs: d943c41ce03743e190b4d42056aee616
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: 07093d5322f34407bdb859585631a07b
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=0.6; refs: 1ec91ea3995a46d192d185b18cab413b
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; valid=true; value=2.0; refs: d1dae45eaa72436b8c90e39a6c39f4f6
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; valid=true; value=1.0; refs: 5d864bf78c5345c8b3c87cf4e7d8e36f
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; valid=true; value=2.0; refs: a9aaca5b843049ef99cc3b6c54108c73
- **47.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:956; refs: e2b8b16b21d24d9781f9cc55d31c7a02
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=0.58; refs: 7dabdf147beb489281ce9fdd5ec1fde4
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; valid=true; value=2.0; refs: 19eea388ede043108743542553f9e203
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; valid=true; value=1.0; refs: b47620bcce9a4c05b13abeada7458c6a
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; valid=true; value=2.0; refs: f6ff15a9830040e1a45865309ed00ab4
- **48.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:960; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 12 times through 50.2s; refs: 95ee67c70925420392e14cc8b872db38, 7d561f781970426fa8167ac463e3af6b, ee89d0beb8e4469bb620cc7d2675e44f, +9 trace refs
- **48.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:960; expected_effect="produce the documented effect of ArrowDown"; refs: 656909e1da2445ffa8a36caf975d4885
- **48.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:960; refs: d7a72b0d357040979d81413bbb7cb7fd
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: b63e23227cd7407489ab5c27151c703c
- **48.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:960; valid=true; value=0.56; refs: c9ae2ec207c64f52ae3deda3ec54d936
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; valid=true; value=2.0; refs: bacabd483e904d47821b7cf76def247e
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; valid=true; value=1.0; refs: f752edc55c3f4072adcaeeafbd7d92d7
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; valid=true; value=2.0; refs: 533e081bd2ad4d869e4b1db3858ba408
- **48.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:960; reward=-0.017999999999999915; refs: 818eb2a1def348369a5b7af264122e68
- **48.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:964; refs: 8955b9c518224f9eaf8438f070c779b2
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee53bde69e9849a286d7181c4efaa871
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=0.54; refs: 5f0cb65f3f014e7fadb40e18f9f19d66
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: 63b479a60ef64254bda9e7e21111fe22
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; valid=true; value=1.0; refs: 85a668c7120d4c31bb5eb407ae32a0c8
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: b2e857cbf76549e582a2751e52ae7751
- **48.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:964; reward=-0.018000000000000016; repeated 7 times through 49.6s; refs: f05fdefa8b344a93adc44dcd183dbcec, f288e2d0319a4bbba9a6dd32700c4066, 37b548c02ac548fea0f560cceda04521, +4 trace refs
- **48.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:968; expected_effect="produce the documented effect of ArrowDown"; repeated 5 times through 50.0s; refs: e10113ef9cc34e5cb5936f34d8f4c5cc, 63afee2a8eaa4a86b356b5fcdcf7d12f, c6350fa8eb674ae983ee703bf0d6a871, +2 trace refs
- **48.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:968; refs: d26ff53d4bf945e0937c9fc45cbc7a4c
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=0.52; refs: 3e2bfdcb8a4347438aedeb4a7e66b0f8
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; valid=true; value=2.0; refs: abae5bf1760947499be35586b652a38e
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; valid=true; value=1.0; refs: 8358d6f6c50b4948912ddf617695ce0d
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; valid=true; value=2.0; refs: e4dad28dc86f4e22b2420c5bd921a42e
- **48.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:972; refs: 81600c1c83c84094833e01e73aadf3af
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=0.5; refs: da5bba9903ec45309d707c6d74d2770b
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; valid=true; value=2.0; refs: 25a148038f4448f99b519be6d8873f3a
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; valid=true; value=1.0; refs: 146ea6fd09e74d22aa55a803ecd9d636
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; valid=true; value=2.0; refs: b3b17dce703740ac9a5d225b0974ab5a
- **48.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:976; refs: 776a7c9670c7419e891ad6d40a81781f
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 735737362fde4c55b3a5a8de2658e4d8
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=0.48; refs: 86047d6db58e4f1d93d74de8c1c176d4
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; valid=true; value=2.0; refs: cb22c306f7a74260826e476e95c31b86
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; valid=true; value=1.0; refs: add7b08552d74bff87fbd61328953618
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; valid=true; value=2.0; refs: 5ccb2f4d4f1949ddae388fb42d1f2048
- **49.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:980; refs: 839cfcf3ec804d11b534d531bf1a8070
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 668a8731061e465eb4a2e39f408d4ca8
- **49.11s | G2** Entity state changed: resource moved; state="moved"; refs: d1b76a092b0a4011930a21a989963a48
- **49.11s | G2** Entity state changed: resource moved; state="moved"; refs: 33d13be9eaaa44bfaf5bbc4cb8b0ebb9
- **49.11s | G2** Entity state changed: resource moved; state="moved"; refs: c5d78a49370946828c0cb00afe181d19
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=0.46; refs: 7672d1da4e71444d8b2b986bfb1c4b93
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: c416bcb714de4717b575f7da2924af4c
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; valid=true; value=1.0; refs: b204b6886fea4a7e966a74e0ee26a7ce
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: 25c7d4a499b24e9f9f7b6f9e776b3964
- **49.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:984; refs: 6f58814d75624e40b114f323454e024f
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=0.44; refs: aadf665f06294764b379793fd74f2497
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=2.0; refs: 159e9c3d653f431392533f4b3fffeebd
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; valid=true; value=1.0; refs: c066675a50584f728cff94bac7c3f43a
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; valid=true; value=2.0; refs: 6715b7a0df584fbda9fd7012c393aaf2
- **49.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:988; refs: 2372a613e5b74b37bae02b834b0d780e
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=0.42; refs: 4cdb0f1c041d43d8b6c904ac0bf2404c
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=2.0; refs: 4530212ed2604426875aeae00ca4a73a
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; valid=true; value=1.0; refs: 86064243e4b0499486ace61a7e8184a4
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; valid=true; value=2.0; refs: 2da97e8d00144c31adf88a033bbde9a2
- **49.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:992; refs: 6a13087fb4a74d11a0a4aaf0980e967b
- **49.68s | G2** Entity state changed: objective moved; state="moved"; refs: 81af061a4a2143478f440b1464277279
- **49.68s | G2** Entity state changed: objective moved; state="moved"; refs: 8cd43c411e72412fa7c5f190f171f245
- **49.68s | G2** Entity state changed: objective reacquired; state="reacquired"; refs: 061effa7c73d4bc68853f7d275141965
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=0.4; refs: 1d415040f3ee4a57a87658db7d93534c
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: a80905390de84387a90dda11870de1df
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; valid=true; value=1.0; refs: eae6f5f8bc024c91a55bdcff43d8552c
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: cfc4ba39bcad4284bbd7f6d94a442e97
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=-0.017999999999999915; refs: 715d746a444a4f7a895dd5eb6b8f2f35
- **49.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:996; refs: 193ce33bfc814e3d8c4472f3b69f1988
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=0.38; refs: 13cc84fa58c24a95ac97ffdd44b1baaf
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: ba0138bd03ea4564b8de4c63d3b17460
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: c12ed11ebe6840f9869610a4865040e5
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: 3958476e1af6407d800b6f5150f95874
- **50.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:996; reward=-0.018000000000000016; repeated 2 times through 50.2s; refs: 147281b6b94d4b0e803cc3d9fe0c9d8d, 09086503c2dc4858b7e2c4f900117723
- **50.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1000; refs: 9081a64a726f4eb2ab062512a6d2c640
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=0.36; refs: 51dcc132dbfa4786bcd2af7dea669610
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=2.0; refs: efde65e3647f43adb40dfa73f0814db3
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; valid=true; value=1.0; refs: c222cd16b0864bdfa99cde5e2fcb3b28
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; valid=true; value=2.0; refs: f25d5c6fe42a41e0b8f3a47072e809c3
- **50.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1004; repeated 2 times through 52.2s; refs: 1392506d22094cf4aeb70b188a6ee506, d82e9803c219449db36a06b93ff63c25
- **50.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1004; refs: 63e19bf341a246d5a214b01a9354276a
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=0.34; refs: 61d18ee38be24de391f306fd1ce35c39
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=2.0; refs: 1c59b1f4e537424fbbbbada51827a510
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: 38d0a231a4b146eb898f1b2a0ae4e600
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; valid=true; value=2.0; refs: 9c1b95e93a4d4cae940aa3e0c7712a5d
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=-0.017999999999999915; refs: 6a06b5fb7baa48f1aafef1c9b29b6f71
- **50.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1008; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 47 times through 59.8s; refs: 7426792753d3471a9c0301f9b4b7e056, 6d4f9018d4a84e01a9c40e9d20eaa0e0, f59c8d73562d4b9e8ba44c083774d476, +44 trace refs
- **50.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowDown"; refs: ab95a656ae0f4a39b4e214a7a7f48b5f
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 54.2s; refs: 5248a5278aaa4943bced4a0119c6ca20, 7f9cfba040ec4861b6b63321ef6ed545, 805b88f7204b4c278aabd72508cd2410, +16 trace refs
- **50.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1008; refs: a5906dfe99074480a6ed8934963f6da6
- **50.48s | G2** Entity state changed: objective missing; state="missing"; refs: dd712bfa8c99406d9a213f016b0ce963
- **50.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6cfe44189bab4a0b8588206360f6fb76
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=0.32; refs: fd68d85c814f4c73a62eba674c3e350a
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=2.0; refs: a87ec5414c634ca1b7329ca11276e849
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 83585fba6906488e89f1451dacb2128a
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; valid=true; value=2.0; refs: d13c864c66084932947b379d13751dec
- **50.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1008; reward=-0.018000000000000016; repeated 7 times through 52.0s; refs: 73a96ef2bb5c4aadae2c3f37590e17bc, 52d7db5f8d024548b2a9981af6b05aac, 475e4b39e3b145e483a1d17059e6aeb0, +4 trace refs
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 35bc3bdbb03c447287ab273dc7d7df00
- **50.73s | G2** Entity state changed: resource appeared; state="appeared"; refs: dc90eca589fd4f9f91af61ee425f9069
- **50.73s | G2** Entity state changed: resource moved; state="moved"; refs: 2515f881a68e4b7f995539b3f7a31372
- **50.73s | G2** Entity state changed: resource moved; state="moved"; refs: cdc9ff6420aa43d48f35afde2e3fc722
- **50.73s | G2** Entity state changed: resource missing; state="missing"; refs: 20cefb41ddfc45f8a36a79b5d4d28f1a
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=0.3; refs: 15bb912e24fd4ef3b882ee319cc37c00
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=2.0; refs: 641ddfdb81fe4061b1c51fafb9d75048
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: fb01f23d567a4085a178877b6b0f3905
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; valid=true; value=2.0; refs: 2d94d0c9f87941c587836d3e353b2bd7
- **51.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1020; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 54.6s; refs: 2f0a9f1ba9b2488aa85e14a67a2a64e2, aab25a528da946b6ac7e9809c87720b1, 6f2343da198d4ab9bbc2423e18c764a2, +7 trace refs
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: d5ca9dcea06141b289ff314d1b3e0a70
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=0.28; refs: db52b1bff5a64c64b307c5cb759d01e9
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=2.0; refs: 5b73d43e9de74209af19c33bf2651158
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 2dd243844f9c47ec83584971c3271ebb
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; valid=true; value=2.0; refs: 30bce2a1899144da9db3f9a365467b89
- **51.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1024; refs: 24d92c51b7c6401e96a4cd7d0e1e9165
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: abe958407c5d4a2d8f3289a25137375e
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=0.26; refs: aa34e2a077654e9a85249ad3bf6300ad
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=2.0; refs: 7a75af973f2c43e0a0c0955ee34b8c02
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: 2f601eda38b74e0884810f8aeb561709
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; valid=true; value=2.0; refs: fc67c81f1fb14f7b9dff737654411710
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: f20c19b688894db8be27419bfedeb641
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=0.24; refs: 81ac0b215e224f7ea5be1a04d2838b11
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=2.0; refs: a768c141ba0646c7ab90b476e648b70b
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: af55deeab425432298fbc3cea75a6aa1
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; valid=true; value=2.0; refs: f5262248a598480ea713930aee512fbd
- **51.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1032; refs: 371e43daedf84f3f8c270af4bc916fef
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3b55b7b6bd1245f69e482d63e91f9a91
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=0.22; refs: 74e3e47ddcfa47128c9a823991c6c101
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: 51af212bc49f421397c7f4392f4bf5d4
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: f49ae71e6045451486a77d57a3cf1f71
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: d7a8ac9bdae7443e90f9e542f6706013
- **51.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1036; refs: eaaffbe341d94234baa23c6ad2ef4b58
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=0.2; refs: 0966712383764238b2715434a8f9a6fc
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; valid=true; value=2.0; refs: eafcb717f12746febb569e6615162ad5
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: 23b1f044f787421cae3ea08115c13cf2
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; valid=true; value=2.0; refs: f280bfa9e15a426c8a6e0bb14ac68068
- **52.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1040; refs: c46b47d097324fb8aec285097a3e8ed4
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=0.04; refs: 76ebdb78baca4714bb6847a27a8312c5
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; valid=true; value=2.0; refs: f5197d285cfd459292911bf44ba7d268
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: 6fac39465c9c4d9584c173877bb61c98
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; valid=true; value=2.0; refs: 70e3fec7c69d4cff8746e69f5ef17118
- **52.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1040; reward=-0.14399999999999993; refs: 8c7340601d9e4a86abdfd86d1b11050f
- **52.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1044; refs: 5ce6f434ace64a599138cb60919d209c
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=0.16; refs: 1d346053ab574884aca0d0bef4b85c31
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; valid=true; value=2.0; refs: 6d06357cdf0444bf96d75749e2141bbf
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: 07f83e31871a434dbe7f821fdf69cc2f
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; valid=true; value=2.0; refs: 193f7738442e43c0bb0df6db4dd201c7
- **52.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1044; reward=0.108; refs: fa31e7b692bd43ac9b05057fc469a390
- **52.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1048; refs: fe33d89f07c44306af0bc2c562f3d203
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 778c1d5dad854492869f570fffd514cb
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=0.14; refs: c223a5840dc74e5a8e63817216b1eaa8
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; valid=true; value=2.0; refs: 258dea6160ba4c29b14492313afbcca5
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: a027658cebc04962abeb7c0cb66f31a9
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; valid=true; value=2.0; refs: 38f21217349341779b51cf83d1c57e3a
- **52.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1048; reward=-0.018000000000000016; repeated 4 times through 53.2s; refs: f5a4e4affd0444c6a3f6c2abd210977d, fcb57bd3d2e44dc0b6b640729e1f3cec, d927f2a24d434430b852cf4d16256111, +1 trace refs
- **52.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1052; refs: 73cade0113fc4c3c8fbf55fe17948cce
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 14ad04681f8b4412b9bdd2f47fdb7b4a
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=0.12; refs: 6d5c883489e6417b956d4a8838423a52
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; valid=true; value=2.0; refs: 167145fface644889c5fa3a5ff69bb34
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: 4d142f762fa14df7b69ac509e3734db1
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; valid=true; value=2.0; refs: 401085d45cb441b8a22fcc480c1a5b36
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 4025dd0ce89945df90631bee2b47c253
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7f122f0e86fd4e909018c28f8355d6fe
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=0.1; refs: b1c2298c377e40f99eaa74dc7257def3
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: e647b521f33240a39198128d724f7094
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: f13a6341b4574b28bb7342c73b9d19db
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: 5f312cddcff8428fbdd33f29b9ee9735
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: ea20cdcc02bc4bcf81e6d057ba3b4636
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=0.08; refs: 7b3d0dc621e34e82a4f52617f998a457
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: 10c6fd7deaac490982f43c6a62743c82
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: d063d6535a884a398a243645c7edd226
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: 8497a2ada3794c7a9d1ceed469bbee2c
- **53.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1064; refs: cbf4f6fc6fa94e4abbc3c8fe50a72673
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 2735e929536549f68dd43a04d4ea962a
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=0.06; refs: db83320b14414fc8a25d155a306f3e3b
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: 4b81f2a8b7194b548090d999cd21f0a5
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: 1f81a0b397f64a89aa0d6052e625b9e5
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: 02f2ee94736245d9b23133d500cc6dab
- **53.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1064; reward=-0.017999999999999915; refs: 03517e5ce3794873b9033d231513bc7a
- **53.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1068; refs: 0643976c115744eea045cc9d646b66cc
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=0.04; refs: 364b4a756f5740a1985a3e7500a8e22b
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=2.0; refs: 2226bfc423964396a242de854dbbfac9
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 1baea73938ca4ac5b29eda682530ab2b
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; valid=true; value=2.0; refs: a669c59ab5404b39836bd5f451783a56
- **53.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1068; reward=-0.018000000000000016; repeated 3 times through 54.0s; refs: 1dc623d793ce41cf826def0a26c581a0, cdd6bce65c1f43548741a4ae4a7bfd16, 0e9423c24a974c79979f2e9964a84180
- **53.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1072; refs: 7afb7312fb2849a38868ce019435c47b
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=0.02; refs: 59380a40af8043e2a7f98ea799fb5f7d
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: 1cc40dee2f28401bb3afeaec81ca3313
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: f6e0c6320a3249ba800bf5e5bd8d4043
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: 4ac0e03bf1cc4a438f728c4f2be5cea6
- **53.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1076; refs: 580a626b97a54e47bd46e52cfe66953f
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: ffc4df07b4734be0ad96b0c41e18768f
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=0.0; refs: 6585fb2ea00e4816b9407c0406f480d4
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: be12e25a15a640f1b51e94a8f50f1816
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: e917932b2cc141d5a8e33c2534d20d3c
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: 1e4d8cddb76e4219aa2f887d5d7e54d5
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 8d60cb94ef6d451ab662e96e11f03d01
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e883ddd777e24310a5199f6dd3e906ce
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=0.0; refs: 0ebe1cefc8054bfa9be825800c7d0b79
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 8500dc0b882049999c08ccf0517170e8
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; valid=true; value=1.0; refs: bed03217dc494da9b4f9afba566a8c39
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 9d096251dcc14c33ace1e3e6915209e4
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: cd9c2cdaf60f4fd896a76d42f328e3b5
- **54.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1084; valid=true; value=0.0; refs: db306f0bd9884816ac24e91852856931
- **54.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: df35443257654697b7c87d68cf0f38e0
- **54.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1084; valid=true; value=1.0; refs: 6bc55db312424999a36f610ced07f634
- **54.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1084; valid=true; value=2.0; refs: b4cf8b254d064aa8ac8ae78f8ff03c6a
- **54.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:1088; state="success"; refs: c41f694ffb6a420b8f54784b92be1ffe
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1088; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 40561d850d4841f2bfb8aa1b23064fc1
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: d3349d3a99e7458f87cbc6a3b29f698b
- **54.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 78c7f03abab64d29873acea729d4ece7
- **54.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: 139a8a40d2e64b809a22679cef6ef346
- **54.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: f840ed90c71240609ae1e2456967a17f
- **54.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: 43bfc48034d04dfab672cc2282e07b3a
- **54.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1092; reason="lifecycle_epoch_or_applicability_changed"; refs: 54ffd0a880b34329a3b8e6251f50007c
- **54.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: 90132e2b92db445bae240cdb2f4e7839
- **54.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: ed34982cecbd45778f47d77271050b5d
- **54.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: 991f9c451ab540daab9e3b59c6e69302
- **54.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1092; reason="lifecycle_state_not_applicable:success"; refs: 86e9d18457e9493981e5843e353d6a83
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 644d23e76aa547d086dfd5ee6f53e6e6
- **54.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1092; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 55.4s; refs: 647c945177cd423e92c5135b0628c675, 4fbbbfd7a33c48788c501ae98790009d, 29a105a8575246c2bc7c4e8b97d92e5f, +2 trace refs
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 0ecece5a00524c5f863d27788ad82cc0
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 1eb1ef0bd53841f5b6b240acb146470d
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: c5b8dc4dbf8e470e93eb363491ad4dff
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 2cf0b791753649a8b7e41ca67e98c270
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 60c4aaf14c02467aa35dd30192a75603
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; repeated 2 times through 55.4s; refs: b4d439cdecc64e069ec54bdd96f61ff9, 943c7ebb87844df8b15c72c6a5dd6c22
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: 0a6475926b8e47b5b618b4ce0bae81b2
- **55.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="produce the documented effect of ArrowLeft"; refs: 35364fccf0184993be122d61218a8b20
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: 85fa7fbcfc064cddb234afb89c21d655
- **55.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1112; state="uncertain"; refs: 322ae7583c1747398ce9583fe3cb2804
- **55.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1112; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 22 times through 59.8s; refs: 2c755e562d0b43f5bf45a0472fcdc01d, 7dda7d772455438282a6388383b6389f, 24b19d0c28464fa9b9721920245120a6, +19 trace refs
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: 2944ea0cec5145f2964ba0faf2a92be9
- **55.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2a20bdb076144591a607e33c72621b7f
- **55.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: 5036bc96199f45109aaed60799d507ed
- **55.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: 4d5945fe53ef4e72b5a62ab29c520c07
- **55.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: c0d00a777c6d464882077a592b5e9c5e
- **55.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: 83e4d9fbb88e4095835bc1328f6296e6
- **55.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1116; state="uncertain"; refs: 160b61fbba2745c2a82f588ac05123f2
- **55.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1116; refs: 711d806c76b8401f9a8ccab5d8444e90
- **56.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1120; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 59.6s; refs: 99891ef09d834a0f80ded1531a2f105d, 9c2bcc13da274fe8ac4f69d5fc675e92, 49dd7de1e1d24b99a37fa09a202afd00, +7 trace refs
- **56.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1120; state="uncertain"; refs: 176701154c064cba8527313f0f47e5bb
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 98d8dafc18924570a59ba862d413d748
- **56.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7f605c7b85a54d038f599b199653340e
- **56.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1124; state="uncertain"; refs: 272c4824665e427981f75b851e57d4b8
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: c6a1677b434c4fb7b8e2cb11339d8daa
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 021e865453f141108b3b905a9445b24e
- **56.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: 6aa92b23c51147d6b013d0c6e282391b
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: e33cd4d5fd32411da522615fe8ded5a6
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f9a34008629d42b2a91c4a99b11799f4
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; refs: 216e0ce3a4724dc3a8f9eddd332a5f0b
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 5ef917e9a7144807853168a39ab0a8a6
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7aad0e00cd4847389a2db56d7ce3fa62
- **56.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1136; state="uncertain"; repeated 10 times through 58.6s; refs: 1375f966ae6d47c58a8baf1282ef3d9e, 4be66af1ad0646e5b0544baa02d6f945, fa462658b32f47108467f70ccf744488, +7 trace refs
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: 57f43fdae493468abc524923cf78a11b
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 6f5a2022968e4913976d6f896276a317
- **57.08s | G2** Entity state changed: resource appeared; state="appeared"; refs: ba6c0694254c4577b0d337ebf00e0b85
- **57.08s | G2** Entity state changed: resource moved; state="moved"; refs: e3138bf5ad2f45caae1c52fc5af5a907
- **57.08s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ff87376221104e389377fe1e3fdc6b1a
- **57.08s | G2** Entity state changed: resource missing; state="missing"; refs: 610b9455c32a4ad6a13647389d81c71d
- **57.08s | G2** Entity state changed: resource missing; state="missing"; refs: f19b108d7d9b43d2a964cd366efdd2f5
- **57.10s | G2** Entity state changed: objective moved; state="moved"; refs: 5d65eb76e6ee42138f1274f6556273e6
- **57.10s | G2** Entity state changed: objective moved; state="moved"; refs: 966f03d9d1024c3c82d407ac8101d57a
- **57.10s | G2** Entity state changed: objective missing; state="missing"; refs: 4817f50515ab42d8acb31a18ce64d353
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: d89e6c98185f435083486550cfcdf3c0
- **57.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1148; refs: 0eedd3a122b547519a0b36680d0d6e24
- **57.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1152; refs: 687346b27f8d471a88cebf76d27a887d
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: ce1723507d3b4a328a0c859ee7e26a17
- **58.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1160; refs: f8b417d9baf7438d86286c986b31ab2c
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: c0ec0d752ac94d75b27798caa7cbea4d
- **58.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1168; refs: 36a06e4e909d4e259132282e6c35a15b
- **58.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1172; refs: 882f7943cfe74a24a35072b030f303b1
- **58.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1176; state="active"; refs: 711bae413f1140e7bc12327c9d96045e
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 82859db02d594f25a043068050869a42
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: 01bb70325b0f4ec59abfdcc8433f6254
- **59.03s | G2** Entity state changed: resource moved; state="moved"; refs: 93f2f7b9a3ee444e821f4bcd348314aa
- **59.03s | G2** Entity state changed: resource moved; state="moved"; refs: bc74da1c09ce493b83e6043f75e8f8b0
- **59.03s | G2** Entity state changed: resource moved; state="moved"; refs: 4d94faeb14d84a42b59551018630285b
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=0.7; refs: 80a9a147b1d548f3a8c32f70aaab4b72
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: fb9fe398855f4110920c113f8132923a
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 54a85e9e7a6e47049e4d4621930e75ca
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 96345ea6d2ea4b87bea406ccc732ec9f
- **59.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1184; refs: 1aa0c591394244f298d10fa62e107a19
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=0.68; refs: 18850b7911804d8eb5872a1255772a79
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 2d98729cf61643c5b8e424a3649db8bb
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: dba60426bc1448e48883a5e3a1767e67
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 9798735bafc64084b40959f462213586
- **59.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1184; reward=-0.017999999999999915; refs: 2444764845554a1fa6595e744f4347b3
- **59.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1188; refs: 12825661757b43d896aefeef10db930f
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=0.66; refs: dffa4fab7bd24772be1e95646d324548
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 79ce284940b14b7a8b3b09d7b24cd332
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 4bd90dfb81cf494caa5c30aceb2e87f5
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 0d118a63e68a4e70aa22bc2870da6da4
- **59.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1188; reward=-0.018000000000000016; repeated 2 times through 59.8s; refs: 3ef583eb953847c9bfcf070ba2cd83b9, cf84537f5b9a4d95b6615cd9b39e4b5e
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: 1601a739fd0f41828b4c5066acea6d4f
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=0.64; refs: 9442cf0c23c34d43bfa189e58a7a6813
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 569e66ecb0df4d23bbef2322ade5fcf1
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 9f98c7a03db64678a6e9c768af7c4217
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 026d171b4e4242ed9f2c34146a5419a7
- **59.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1196; refs: c5af10d3049c46278bda1b9377eac324
- **60.19s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 62.100715770968236s; refs: 7f711d0a4db14dd187ffe9eedef15a0c, f11e22967c93459284333456f67db14d
- **61.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0b5b6b1f1c3d4b2c87d94176967428f5
- **61.81s | G2** Entity state changed: resource missing; state="missing"; refs: 0ade421c7fdf4405946ce6559c44c5d2
- **61.81s | G2** Entity state changed: resource missing; state="missing"; refs: 33ab0795ec8a49c7a0406f7be1f3a735
- **62.10s | G2** Entity state changed: resource moved; state="moved"; refs: 35145110adf7435781851bfff0dba18f
- **63.24s | G2** Entity state changed: resource missing; state="missing"; refs: e55c20c1567a47539c99b846e891fa8f
- **63.80s | G2** Entity state changed: resource moved; state="moved"; refs: 3ddc5817004540bfb6cf8246b49153e0
- **63.80s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 75faa75a88b549b2bca28bd91b977a2a
- **63.80s | G2** Entity state changed: resource missing; state="missing"; refs: 34bc58df0f8c445a89027872b1b8dd85
- **65.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: faa2f86db04e4c029ef93934b2ff0260
- **65.20s | G2** Entity state changed: resource moved; state="moved"; refs: a7fda493bfe44bba9ac40cf9c3aae1fe
- **65.20s | G2** Entity state changed: resource missing; state="missing"; refs: 37b8305e3ee0423f9ec58ff79b51a398
- **67.18s | G2** Entity state changed: resource moved; state="moved"; refs: 705108ec13fb438cade5e962c60c886c
- **67.18s | G2** Entity state changed: resource moved; state="moved"; refs: 37afb7e55f3849309023054873d4c33b
- **69.06s | G2** Entity state changed: resource moved; state="moved"; refs: 42e18bd3ba5445c780fc6a4e4bbe182d
- **69.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a235d1b6124f4937a6019c6011dda57b
- **69.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: c6e187cde6d346b9a4cd6bd68b7c9e51
- **69.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2f7b31433349490fa1ae68883a2bf5f0
- **69.06s | G2** Entity state changed: resource missing; state="missing"; refs: 10355f7e750f43c1a2c3228b83673e95
- **69.60s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 759ac9f6964d47d2821b98cc06819a7a
- **69.60s | G2** Entity state changed: resource moved; state="moved"; refs: ba556a33a8bb4963bbb0c4ad98c995eb
- **69.60s | G2** Entity state changed: resource missing; state="missing"; refs: c9c4b59625024c758d203f1561885f23
- **69.60s | G2** Entity state changed: resource missing; state="missing"; refs: a50f1278a0ad410fb0296cf612a6b959
- **69.60s | G2** Entity state changed: resource missing; state="missing"; refs: a6b07375fdb94bc6ba011d93bc11efce
- **70.46s | G2** Entity state changed: resource moved; state="moved"; refs: 278ebb77501d4b2484262d1e9d7dd7a0
- **70.46s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 51168ae8ca6b44fba2c3ea2f0d2cdf2f
- **70.46s | G2** Entity state changed: resource missing; state="missing"; refs: b337dc96b86a4920b66d93dbd93b0ff6
- **71.01s | G2** Entity state changed: resource moved; state="moved"; refs: 94a412bdcea54c75bff8082264c9981f
- **71.01s | G2** Entity state changed: resource moved; state="moved"; refs: 51aa091b869e4f7ea515409308d5321a
- **72.43s | G2** Entity state changed: resource moved; state="moved"; refs: bbafd42ac0264c7fa2ac021a407705e6
- **72.43s | G2** Entity state changed: resource moved; state="moved"; refs: c18aa593c9374f9f9d1cfe4883e57876
- **80.51s | G4** Inputs released during interruption; refs: 6271843ad5bd4c1d986dc174f8e40e05

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 2 | 0 | 0 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | inconclusive | 0.61 | associated | `f32cf51cf55c471680bb06aef1878e33` / `gga-1:blarglike:304` | The player is visible in both retained frames and shifts downward into traversable floor; no immediate collision or blocked movement is visible. Objective progress is not established by this pair. | f32cf51cf55c471680bb06aef1878e33, 5616ec5e6e4948dcb32800ba8eca6566, befcd416d40347c0b563e70c9c4161e4, data/experiments/V10.2.29/20261208_1751/episodes/20261208_1751_r01_01_blarglike_blarglike/screenshots/frame-000000304.jpg, data/experiments/V10.2.29/20261208_1751/episodes/20261208_1751_r01_01_blarglike_blarglike/screenshots/frame-000000308.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.59 | associated | `65d96662752d488583135d9a12ee17a2` / `gga-1:blarglike:572` | The yellow player shifts right between the retained frames into visible traversable space, with no immediate obstruction apparent. The images do not show objective progress. | 65d96662752d488583135d9a12ee17a2, 102d6fd2e9474b98bbf730c63a681d35, ab2c5a4c36834a25a9f2951e8b7244d8, data/experiments/V10.2.29/20261208_1751/episodes/20261208_1751_r01_01_blarglike_blarglike/screenshots/frame-000000572.jpg, data/experiments/V10.2.29/20261208_1751/episodes/20261208_1751_r01_01_blarglike_blarglike/screenshots/frame-000000576.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 2, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 2, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `86.95s`; investigation duration this resume: `221.444s`; cumulative investigation duration: `221.444s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1290.473s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-01 | complete | complete | 122.072 | 200.0 |  |
| V889-03 | complete | complete | 99.372 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
