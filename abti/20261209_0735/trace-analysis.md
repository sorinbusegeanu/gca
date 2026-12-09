# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.49", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 95.6955139990896, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e2fcb63f144c4d74b3936306d0478082` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0a532c5f7514a6083ec0bf4f5120cef` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7b3c1f7f6355400e9c078039a9f845b4` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ca4c049f0bcb4f588ac6a845821b4037` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6e1597d8c26646c4a4640ab7bbfda073` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `53030fd46a4249798c76f18f952590ca` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `156f13f4245443bab09077525c5e0d4a` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b01415d719404c3cab5e7701b549d3c3` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `27a4d614d39445179c4e09333d91d5d8` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb8c57534b5b47c3b41c12b6e621670d` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c996733136834a9d8e527f525f368d51` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0f301acb83024f3c995af7a2b7a0959f` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 97, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 104, "motion_identity_observations": 93, "physical_input_events": 267, "semantic_identity_observations": 102, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f51002e6dd144c16b93dee8d7c254dab` at `18.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `471376d0a54a4a1d9e088f1acd4f9c31` at `18.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a9fbb32d4c2a4d0097642d33b723d426` at `30.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2d1c520a92fe4950833ee9b932253d23` at `30.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37659adccc4b458b96f3eb9976ef9f11` at `30.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6be38c0aac774a28ab8db43c312bc33d` at `30.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `39aaf464a4ec4475a08f697cd22726b3` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1218f432356c46b2aad9d93801f758da` at `31.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `19f7ac935f044273927b5b98cc134f43` at `31.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c6cc41dfe2e648e5adedbbf163b7b7d1` at `31.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be88f1669771428d9fa13089bcc96df1` at `31.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d9c5c2fa9323448f81e2fdcd96b69d6b` at `32.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0735_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.48"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6035, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [6.479891336057335, 25.656673197983764, 5.693792055011727]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1597, "prompt_tokens": 65811, "total_tokens": 67408}}, "bytes_written": 22570461, "dropped": 0, "dropped_essential": 0, "events": 5973, "finalized": true, "flush_complete": true, "flush_duration_s": 8.928799070417881e-05, "instrumentation_overhead_s": 1.3468949226662517, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.21457510732579976, "total_instrumentation_overhead_s": 1.3468949226662517, "trace_bytes": 22570461, "trace_writer": {"bytes_written": 22570461, "dropped": 0, "dropped_essential": 0, "events": 5973, "flush_complete": true, "flush_duration_s": 8.928799070417881e-05, "instrumentation_overhead_s": 1.3468949226662517, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 14, "saturation": 0, "serialization_s": 0.21457510732579976, "total_instrumentation_overhead_s": 1.3468949226662517, "trace_bytes": 22570461, "write_errors": 0, "writer_busy_s": 1.4555685964878649, "writer_terminated": true, "written": 5973}, "write_errors": 0, "writer_busy_s": 1.4555685964878649, "writer_terminated": true, "written": 5973}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.074867, "p95_s": 0.0857, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.015271481444043193, "p95_s": 0.019161825999617577, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.110778, "p95_s": 0.1274, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4e701f2bfba94fe992d6829029c3823e` at `79.49010219494812s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.31259995605796576 s; successful requests 295/295; stage samples 1170.
Value: `{"recommendation_age_s": {"count": 285, "mean": 0.28688882948675504, "p95": 0.31259995605796576}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 285, "mean": 0.28688882948675504, "p95": 0.31259995605796576}, "inference_s": {"count": 295, "mean": 0.09009908454105953, "p95": 0.16494130808860064}, "preprocessing_s": {"count": 295, "mean": 0.03337916235628901, "p95": 0.08228685799986124}, "queue_s": {"count": 295, "mean": 0.0376628399850264, "p95": 0.09040549001656473}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 285, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 267, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 296, "cpu_suppressed_by_lifecycle": 33, "dispatched_actions": 267, "effective_actions": 270, "physical_inputs": 267, "selected_action_decisions": 270, "selected_decisions": 297}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 6.479891, "p95_s": 25.656673}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 6.77604996599257}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2895622895622895, "lifecycle_s": 59.39999999999999, "observed_s": 17.199999999999996}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 12, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 6.77604996599257}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0735_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 6.507898689014837, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.012588661047630012, "provisional_before_first_decision": true, "request_id": "1fbf40591be948c199889c6b53deec68", "stage_timings_s": {"commit_s": 0.013180603040382266, "eligible_wait_s": 0.0008223870536312461, "inference_s": 6.479891, "request_preparation_s": 0.00022821908351033926, "route_to_request_created_s": 0.0006410150090232491, "scheduling_s": 0.010751636000350118, "validation_s": 0.000466196914203465}, "validated_objective_delay_s": 6.505912684020586}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 89, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0735_r01_01_blarglike_blarglike", "guidance_event_id": "c547f19b840e43c590a9efe2e58c0b5c", "guidance_request_id": "1fbf40591be948c199889c6b53deec68", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0735_r01_01_blarglike_blarglike", "guidance_event_id": "2a8ca0895e17470380b08394774523b0", "guidance_request_id": "1fbf40591be948c199889c6b53deec68", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0735_r01_01_blarglike_blarglike", "guidance_event_id": "cb124cbd068c44e6bff0d980a629a216", "guidance_request_id": "1fbf40591be948c199889c6b53deec68", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0735_r01_01_blarglike_blarglike", "guidance_event_id": "3db12d4c1c0947d296327151d8a671df", "guidance_request_id": "1fbf40591be948c199889c6b53deec68", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0735_r01_01_blarglike_blarglike", "guidance_event_id": "c45df32dd8284efd8ff1d4fe945d1fdb", "guidance_request_id": "1fbf40591be948c199889c6b53deec68", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c547f19b840e43c590a9efe2e58c0b5c` at `5.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2a8ca0895e17470380b08394774523b0` at `5.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cb124cbd068c44e6bff0d980a629a216` at `5.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3db12d4c1c0947d296327151d8a671df` at `6.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c45df32dd8284efd8ff1d4fe945d1fdb` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `42c7c51516604177a22d6a03fba07ab8` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `72ce12e9ea1347d8a3ef8f0b3291b60d` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `273e4f67da054214b8eb2d6daba852e1` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c016347bd81482c9e7b034e7db29822` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0ba09331f724ae18080c6b00924e9ce` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `facb052b4513468499ebfaaeb2ca7637` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9c83d79d779948efac7ea40888204ddd` at `7.6s`.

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
Value: `{"context_reuses": 0, "events": 401, "malformed": 0, "scene_transitions": 0, "trial_events": 401}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 224.178 | 0.009845509568169738 / 0.013098657946102321 | 297 / 0 | 264 / 33 | 0 | 0 | 264 / 0 | 267 | 0.23215191266830829 / 0.25337455107364804 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 297 (100.0%) |
| Tactical LLM | 295 | 222.669 | 0.12502156648650703 / 0.2523909319425002 | 295 / 0 | 1 / 284 | 42 | 0 | 0 / 0 | 1 | 0.228339530993253 / 0.228339530993253 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 285 (100.0%) |
| Strategic LLM | 4 | 3.019 | 12.610118666666667 / 25.656673 | 2 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (25.0%) / 3 (75.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 267}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.009845509568169738 / 0.013098657946102321 | 297 / 0 | 264 / 33 | 264 / 0 | 267 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 297 (100.0%) |
| Tactical LLM | 295 | 0.12502156648650703 / 0.2523909319425002 | 295 / 0 | 1 / 284 | 0 / 0 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 285 (100.0%) |
| Strategic LLM | 4 | 12.610118666666667 / 25.656673 | 2 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (25.0%) | 3 (75.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/297 | 0.0% | no attributable action-effect or objective-progress evidence (297) |
| Tactical LLM | 0/285 | 0.0% | no attributable action-effect or objective-progress evidence (243); recommendation rejected without an execution outcome (42) |
| Strategic LLM | 1/4 | 25.0% | no accepted, applicable guidance influence record (2); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 136 | 136 | 0.0 | 0 |
| 60.0–79.49033038399648 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `b87dbcfefa08427eb13955981e74c7a9` |
| 1.2 | 0 | 0 | 0.0 | 0 | `ec5901726840444fad77900b9021f289` |
| 2.2 | 1 | 1 | 0.0 | 1 | `474625a797d54457bf19692a95bffbe9` |
| 3.4 | 1 | 1 | 0.0 | 0 | `d2d0d557a9594062bbe9eb08908c4a43` |
| 4.4 | 1 | 1 | 0.0 | 0 | `d2f04f660f344e26815fcb034fd01eba` |
| 5.4 | 1 | 1 | 0.0 | 0 | `d7f8dffe97644732b1cd611b86b1176d` |
| 6.4 | 1 | 1 | 0.0 | 0 | `934dc97a42914d18ad49b774c243135d` |
| 7.4 | 1 | 1 | 0.0 | 0 | `c77841eb24ee4ae28f4bc8a46676bf5b` |
| 8.4 | 1 | 1 | 0.0 | 0 | `3e29edc743064a968305960d6bdc58e7` |
| 9.4 | 1 | 1 | 0.0 | 0 | `2b1739d060e74b95a7ed548131821ef2` |
| 10.4 | 1 | 1 | 0.0 | 0 | `cb9e6a56cf9f41e4b4a8f37639ae3bb4` |
| 11.4 | 1 | 1 | 0.0 | 0 | `6c347a04ef2141118486583085e1c50c` |
| 12.4 | 1 | 1 | 0.0 | 0 | `aa75350fcf3a4250bf35ffaf1aad06be` |
| 13.4 | 1 | 1 | 0.0 | 0 | `24d0f5e160724ceca1030edbf089f87b` |
| 14.4 | 0 | 1 | 0.0 | -1 | `597f4d848e914306bc8f2b64f4ea0cb9` |
| 15.4 | 0 | 1 | 0.0 | 0 | `32dded644b48479daad3f3e96729bb7c` |
| 16.4 | 1 | 1 | 0.0 | 1 | `b843298dae4444c3bd46e74eaf5463a0` |
| 17.4 | 1 | 1 | 0.0 | 0 | `9d0916592ae84ccca819f896f1ffa436` |
| 18.4 | 1 | 1 | 0.0 | 0 | `cfa094ec9434439c8e1362f325bcb7e4` |
| 19.4 | 1 | 1 | 0.0 | 0 | `9c2329fd5b2340518c160ea0c0f56b0a` |
| 20.4 | 1 | 1 | 0.0 | 0 | `3eafbfe34b4c42419a718c2a9ada6b2f` |
| 21.4 | 1 | 1 | 0.0 | 0 | `7ed1f8e20f0f43b48de732a104a0b191` |
| 22.4 | 1 | 1 | 0.0 | 0 | `f24b64dca428435198619a571c5e30fb` |
| 23.4 | 1 | 1 | 0.0 | 0 | `e99740b472054588b85b7b4b74741341` |
| 24.4 | 1 | 1 | 0.0 | 0 | `a59e6211a8584b9a80b5d0ae762e6a1e` |
| 25.4 | 1 | 1 | 0.0 | 0 | `aeea0e84bacb4d1b8eb11a5c2dd09d3d` |
| 26.4 | 1 | 1 | 0.0 | 0 | `3688bf8ff0e24ffd8ae21d06df4ef688` |
| 27.4 | 0 | 1 | 0.0 | -1 | `effa99e6baa14025bf4d770ffd8d4e0a` |
| 28.4 | 1 | 1 | 0.0 | 1 | `1565148971dc443b9a877977297c18bb` |
| 29.4 | 1 | 1 | 0.0 | 0 | `a67442d129fb4a148e88ce48c5eae476` |
| 30.4 | 1 | 1 | 0.0 | 0 | `27b59457e6424f2ea5eee7b3018f1200` |
| 31.4 | 1 | 1 | 0.0 | 0 | `37ebf1a57a0048fdb22a3706ede2d94a` |
| 32.4 | 1 | 1 | 0.0 | 0 | `53a79ab40a7d4c31a586801c482a229e` |
| 33.4 | 1 | 1 | 0.0 | 0 | `a4931ba6e41146fb885779285cc6aed2` |
| 34.4 | 1 | 1 | 0.0 | 0 | `7b888ccb798a4a27a5d84f4bf82e9718` |
| 35.4 | 1 | 1 | 0.0 | 0 | `181185cbc1bd40e78d334b2992b1b737` |
| 36.4 | 1 | 1 | 0.0 | 0 | `20049de8e1e34249bc2a0c324c92dd01` |
| 37.4 | 1 | 1 | 0.0 | 0 | `467c78903eee46ec97c442f004790569` |
| 38.4 | 1 | 1 | 0.0 | 0 | `963686e4e7e24434a2a72d487ce525b6` |
| 39.4 | 1 | 1 | 0.0 | 0 | `f7f660e9deda4ea7a78d4ee18be94cff` |
| 40.4 | 0 | 1 | 0.0 | -1 | `84002efa4e8849e489c62227169e496b` |
| 41.4 | 1 | 1 | 0.0 | 1 | `652a8801554b46868087e3a1fa064ed7` |
| 42.4 | 1 | 1 | 0.0 | 0 | `ccb8a6d5615c4255bc69af8b6ca445bf` |
| 43.4 | 1 | 1 | 0.0 | 0 | `dafb771845e0483eb9cdbcffa47b4060` |
| 44.4 | 1 | 1 | 0.0 | 0 | `fa0f1d7cdebf4912a826c4a1f4138988` |
| 45.4 | 1 | 1 | 0.0 | 0 | `b8e0ba69cf5c4452a97dc75b06166510` |
| 46.4 | 1 | 1 | 0.0 | 0 | `72157e3a045b47bb95b8304cdb4fa330` |
| 47.4 | 1 | 1 | 0.0 | 0 | `da77118f29be48d18aff6bd14dee1b11` |
| 48.4 | 1 | 1 | 0.0 | 0 | `91cce19b009845f38883e2eb21977863` |
| 49.4 | 1 | 1 | 0.0 | 0 | `2209d96e97744527ba94df6e1f48cbba` |
| 50.4 | 1 | 1 | 0.0 | 0 | `1050b7952e254d4e8a838c5860611c05` |
| 51.4 | 1 | 1 | 0.0 | 0 | `a23b8b7fb28249a281e62f7b70761edf` |
| 52.4 | 2 | 2 | 0.0011098779134295228 | 1 | `17faa1efacc84b64877bed09a85c088e` |
| 53.4 | 2 | 2 | 0.0011098779134295228 | 0 | `3af32af68cdb4024a68e74cd7bd06c0b` |
| 54.4 | 2 | 2 | 0.0011098779134295228 | 0 | `76b9ff50bee5496bba73e01d9942cd78` |
| 55.4 | 0 | 2 | 0.0011098779134295228 | -2 | `e9482ea5a0014302aea0d3d29cddd80d` |
| 56.4 | 0 | 2 | 0.0011098779134295228 | 0 | `a78023038b25484faf6daf7b6b3df836` |
| 57.4 | 1 | 2 | 0.0011098779134295228 | 1 | `917ce215f07f4338b292076732c4c63e` |
| 58.4 | 1 | 2 | 0.0011098779134295228 | 0 | `0be79baac22647c2814176127186824a` |
| 59.4 | 1 | 2 | 0.0011098779134295228 | 0 | `2c98d18976054cd4a90f24dda401acc7` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 0 | `97b6ed1464024226a02224575f2ebc25` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 342c5bc362134476896cf618e0661da9, e7b6aef7a3b9494eb8cf1662d36df874, b4d959ef13bc440fa9ace2af208094ff, ba6c6c16774b4f02a204301560264c69, a423a5119e994fa789fcf55471ef37b3 / action:0d44223ff9a2d01f | 1dae7fffd88b4a529d40af81906b3a5b, 4a1d528efe0e435a83c5e33b44c3209e, 4f5dcc5116134099928abdc7552d4571, 8977284747b042c2ba13f33fd7d9b674, c36fe9b35da84a47ab4c1d335e3e2ff1, 7db5835a4fae48bb9e5588943c2438d5, f118ea70ba2841e396d6600d81b57589, e76c1d7d5ff14693bed0cd2c0dbaf21e, b56826c080d64719a17daee07090fd20 |
| repeated_stagnation | ineffective | 0.9 | e7b6aef7a3b9494eb8cf1662d36df874, b4d959ef13bc440fa9ace2af208094ff, ba6c6c16774b4f02a204301560264c69, a423a5119e994fa789fcf55471ef37b3, ca054420e852464194b4947167f5154c / action:0d44223ff9a2d01f | 3567af65d1d042e997d185b89bed4334, 8977284747b042c2ba13f33fd7d9b674, c36fe9b35da84a47ab4c1d335e3e2ff1, 7db5835a4fae48bb9e5588943c2438d5, f118ea70ba2841e396d6600d81b57589, e76c1d7d5ff14693bed0cd2c0dbaf21e, b56826c080d64719a17daee07090fd20, 08cd71e0b28042da9c757f21718a8e82, c499dc138e4e4d30bf00d8c7c802481d |
| repeated_stagnation | ineffective | 0.9 | a423a5119e994fa789fcf55471ef37b3, ca054420e852464194b4947167f5154c, efe5e281b1cf4a15b72c08e893681ca7, 2227fc86f3414839a040be706fa6bb18, 02ffe32080c54cf1aaed693f48a946d5 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 25bfcac2cf444aa489a218fb9ed2f153, 08cd71e0b28042da9c757f21718a8e82, c499dc138e4e4d30bf00d8c7c802481d, 31b1e589526d43f9a9e51b956c971d2a, 129201a592a642988728d0d5ba30bdba, a1bbfc5ee86c4d32864c88e044445126, 321aaacd9b654247a10928abc3872fa5, 2f50bafd590947f6b73a205c4f4b2f23, a0c74574bb4041079e5b9abaa1a7af9b |
| repeated_stagnation | ineffective | 0.9 | a423a5119e994fa789fcf55471ef37b3, ca054420e852464194b4947167f5154c, efe5e281b1cf4a15b72c08e893681ca7, 2227fc86f3414839a040be706fa6bb18, 02ffe32080c54cf1aaed693f48a946d5 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | aff6ee8889924627ba672caa2ec5c1ef, 08cd71e0b28042da9c757f21718a8e82, c499dc138e4e4d30bf00d8c7c802481d, 31b1e589526d43f9a9e51b956c971d2a, 129201a592a642988728d0d5ba30bdba, a1bbfc5ee86c4d32864c88e044445126, 321aaacd9b654247a10928abc3872fa5, 2f50bafd590947f6b73a205c4f4b2f23, a0c74574bb4041079e5b9abaa1a7af9b |
| repeated_stagnation | ineffective | 0.9 | 2227fc86f3414839a040be706fa6bb18, 02ffe32080c54cf1aaed693f48a946d5, ac7ab3ec24b3485da6649ee7a6d439ee, 53f725f47264448eafe01d04cdca0058, b3bb8ab7b5544374bba122158565c17b / action:2ddac5e22c8f2383, action:88dec47c43791522 | dd5ff3bf00a74876b8e7dcacf1da544b, 2f50bafd590947f6b73a205c4f4b2f23, a0c74574bb4041079e5b9abaa1a7af9b, 075a71d5548240da8f6a755137474815, 7d26ade9e5034a5d845f0ff12ea1c273, f91f1d6ba3ac41c581f620eaae1925be, 8a405cb8eff346728c88ecda68de9226, ad5f3bf10aa64cc48c1fc69df38c911f, d71390c41ba84f609c7fef32456673e9 |
| repeated_stagnation | ineffective | 0.9 | 2227fc86f3414839a040be706fa6bb18, 02ffe32080c54cf1aaed693f48a946d5, ac7ab3ec24b3485da6649ee7a6d439ee, 53f725f47264448eafe01d04cdca0058, b3bb8ab7b5544374bba122158565c17b / action:2ddac5e22c8f2383, action:88dec47c43791522 | 6bfdbade3741462c94381bce87318ff5, 2f50bafd590947f6b73a205c4f4b2f23, a0c74574bb4041079e5b9abaa1a7af9b, 075a71d5548240da8f6a755137474815, 7d26ade9e5034a5d845f0ff12ea1c273, f91f1d6ba3ac41c581f620eaae1925be, 8a405cb8eff346728c88ecda68de9226, ad5f3bf10aa64cc48c1fc69df38c911f, d71390c41ba84f609c7fef32456673e9 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `43bee4ff0a5d46b18add768fcba91da8` / `gga-1:blarglike:80` | 0c3df943c88d42ffa5c43bfaaae3a11e, b9597937c98d448ca8ea4090a523699d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `126b7987ad344efa9c2e36e8f96be37d` / `gga-1:blarglike:360` | 7ee3a40001e04247ada41187e0a18fd9, b31282fa20904c68993db78e7c200572 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9079d6b74fd14831b6646a55d2881f9e` / `gga-1:blarglike:364` | 5610571532c24bc180171322f831bd5d, 96d854086c394a10a132231cdfcad0bb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5bf2b9fe63f34f4988365f6e147f1d49` / `gga-1:blarglike:476` | 3b1877a25df84018be98976a76f8007c, 917889efabc249c69e7c10cc0e1a2fae |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5f57ef3cc9db43168e6cd365932e5659` / `gga-1:blarglike:480` | ece99bf0f0ec4ca1977c4666e4710c37, b73b54cf53634f328acc3aae1b1d8e27 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `191471095e8b4f648036c01e8b3a85fa` / `gga-1:blarglike:488` | 8d613e75eca4441aa05feed57b782dc3, b233f6d6e8ca4d7ca1cf630ea870ae7f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `8e66c26bbe7b4cb18a25ca469d420fe8` / `gga-1:blarglike:492` | 6102809273934a7a8c4c15649f2d04cb, 940f8334545f418b9151f841787c05ad |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `3f2c52c1349243fc96e155bf73fb33e5` / `gga-1:blarglike:496` | d42ed805189e489ba1aca438e06bbd1e, 95b3f10aaf6143ff8a0e4deb1bb67028 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6f824d4771174eeb941d4216a962267e` / `gga-1:blarglike:500` | 7606cab44a7b44ba86485c3a04118be2, d33c732802fe4b8c9e0988f058a2ed5f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `f236db1901534a429067828d18392c23` / `gga-1:blarglike:504` | 83c0b7bddce946cfbec5a39b34488181, 2c66932b71324e4b9744efeeaa5723f8 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2d79131720ee46e8aac9936b7485c95b` / `gga-1:blarglike:508` | 6277f3d5a3a646459d9c94f1edcf9a2d, e6774f82b3a84780a5d0a9cf9006528f |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `bfffcb37de844c94a373ac4eddf684e5` / `gga-1:blarglike:512` | f36eaf05f25f4ad59046e24180de6d82, f3ddb1a7975f4e718c928df77c24d8cf |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 4 | trace_explicit_signal | 01bc0834026241098f9cb0528d27608f, c45baabd1a664f8281a7ba4581eaaf8b, 859b8797c05a45089ca9260c9fc5ab58, 7d0d121f2e5f4f2e84523bc44c4cd456 |
| objective_misalignment | 4 | trace_explicit_signal | 01bc0834026241098f9cb0528d27608f, c45baabd1a664f8281a7ba4581eaaf8b, 859b8797c05a45089ca9260c9fc5ab58, 7d0d121f2e5f4f2e84523bc44c4cd456 |
| stale_guidance | 1 | trace_explicit_signal | 4e701f2bfba94fe992d6829029c3823e |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=297
- **Tactical LLM:** insufficient_outcome_evidence=285
- **Strategic LLM:** insufficient_outcome_evidence=3, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 4 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | indicator_definition_validation_or_registration_rejected=1 | ef502f5526524f3da9ad83ad0074b1f7, c8b8282975c24d4c8b067a4f1795de72, f65938a96e2f43b8b29441868514953e, ca338cf72a97464bb958ce3c9318ff4e, ec5efb6a761449dfa6c225ec142df9de, c173a24d369244a1bcb812c6e5fba681 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 178 | 6 | 86 | available (123) | no_positive_active_gameplay_evidence=119, two_frame_activity_or_title_transition_confirmation_not_reached=119, no_confirmed_post_dispatch_gameplay_input_interval=115, feature_frame_not_fresh_valid_or_same_episode_scene=93, current_terminal_loading_or_overlay_evidence_blocks_active=22 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 132 | 23 | 22 | 124 | 0 | 7 / 97 | 24 | 4 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=14; assessment_returned_unclear=2; not_sampled_within_assessment_budget=74.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:932`: reported `0`, score evidence lists 1 behavior candidates; refs: 5b599366db9c4973a5c987a933d9f23d, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:932`: reported `0`, score evidence lists 1 behavior candidates; refs: 4318f81d2c124386ac3dd98003ccbbdf, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1012`: reported `0`, score evidence lists 1 behavior candidates; refs: 41a5ed9d90814505a0d6ef3f5f077a27, action:semantic:behavior:follow_path:region:primary:general.
- Candidate-pool count mismatch at episode `20261209_0735_r01_01_blarglike_blarglike`, observation `gga-1:blarglike:1012`: reported `0`, score evidence lists 1 behavior candidates; refs: f0c6e85d6c044f72b3357e15a5a7bce2, action:semantic:behavior:follow_path:region:primary:general.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0735_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: abad8cbd632e4c83ba95dc4f8b2dafdf
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: f0f6849014a3483c86caa22fc481dd8a, 9c18c92583ca492296fe82786a791e0e, 3ffc2161b2a84348a61a76c50bbefa6f, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 6784876422c14a159963fff6d3486f03
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 35.4s; refs: ef502f5526524f3da9ad83ad0074b1f7, f65938a96e2f43b8b29441868514953e, ec5efb6a761449dfa6c225ec142df9de, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 8048477a14e24941a9e675ec468451cd
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: e2fcb63f144c4d74b3936306d0478082
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: acd62049b7884a9e87814091a8d9f771
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 5a26f5942b604993ae8102b8cd861a60
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 3798f61047154370b0aa400bbc84d5c4, 250dfc99b039454da55c923eb0f2e276, 76be6f82dcd741d592258bbbfc06ac99, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 93ab610ce8004369b15f4a99bfdec8a2, 9bdc6f360e9d4795857cdf264ed58e17, c632d118952e4f1397e0e6a49fa371fc, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c0a532c5f7514a6083ec0bf4f5120cef
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b3c1f7f6355400e9c078039a9f845b4
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 48e40c1ca0cd41f0881a4d44fec3a815
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 206449ccc1ff4d51a28bd01582c7a14a
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: ca4c049f0bcb4f588ac6a845821b4037
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 6764b4761ddd469989a4fe687d725dbb
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 12f96a1eb305427f8d25516d64213a54
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:172, identity=0.22, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:172"; player_identity_confidence=0.22; entities=[]; refs: 6e1597d8c26646c4a4640ab7bbfda073
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 4fddba01a2bf498cace4b5a2e8782324
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: d31355161d134b9288db1d958228e0a5
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53030fd46a4249798c76f18f952590ca
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 287cb6d37d014bfca1e881fa8d9917ba
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 26f2ed45387d49869aac001545407240, 3ff1c0ee15894a5d80582a4fee422327
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: c1145ce006834d3894f3873474e09856
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 156f13f4245443bab09077525c5e0d4a
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 08691310df4c43379b5e9785838823e9
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 0614c4083ce24e0fb780c0a7aa08efd5
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 588a5696e67d41b5ab906b1d85faa739
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b01415d719404c3cab5e7701b549d3c3
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: b446c18b62234adf8a518e34842830ed, 96bf3eb2151d47f3a304d5af5483ec03
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 4f5dcc5116134099928abdc7552d4571
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 12 times through 4.4s; refs: 417c13de30af4b269faa78d5e1f15464, e12cfc0ec3dd4dd69490c633be98794d, de880f46e3144d12af82ac6af9f69038, +9 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 3a000c48ab6f4deba9d7000e227cb0c2, 50a8287be5a547ca8d50a9d5d1b132ea
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 44648dd4fd8a4e28a477177e5d274566
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: 27a4d614d39445179c4e09333d91d5d8
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: d472aba6a341451490acbab89936abd8
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 23e3bd604a1e450d86b0a0fb18c76158
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:402, identity=0.46, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:402"; player_identity_confidence=0.46; entities=[]; refs: cb8c57534b5b47c3b41c12b6e621670d
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 91cbe73fc6ec49e9a815b94363f5d936, f87d8ec6df93415aae91016e47c8e889
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 38c8d361c18c41b5ac00cea5567ec45e
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 38a53c1d42a244798722ab49f9e86671, 61ec70ad4efb4f029bca511d5dfcf57f
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 4c174bf8d6a04c0d8942d5d222df2961
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: c996733136834a9d8e527f525f368d51
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0ba61e3b9bb942eaba68f03e0c505e38
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 677026cbee62465aaf80322a50e7c942
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.35, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.35; entities=[]; refs: 0f301acb83024f3c995af7a2b7a0959f
- **3.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:60; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.2s; refs: df6065aad3954e51a6b0abf699941161, ecaab8f98a174c6cbddfecffe7a46d0a
- **3.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:60; expected_effect="produce the documented effect of ArrowRight"; refs: 481a3f284b6b49cbb8dea6359c64fab1
- **3.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:60; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 8.2s; refs: 3c1fc9420bed468bb830ec40d68b9f21, 25d446e22dfe4c8fae100bf8a29906a0, 71c16a3be00140c48f5036e8ca944044, +24 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 7f80a96578294b5f973a476c4b50335f
- **3.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3dbccebf59334b4b808bb82cb993a462
- **3.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 3872c4b9224e4c63a0c06341e5f5d325
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 67b7f184533b4329b3a84adfefa73fbe
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.37, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.37; entities=[]; refs: 3e77e9ea7dbe4cb08ef2e74f4122de58
- **3.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:68; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 25 times through 8.2s; refs: 823d152d3e5b4982ab8bc4e4608c1227, 4d44848f4c8d473dac28038848551bbd, 96175b91694b49b9adc271848ea921b7, +22 trace refs
- **3.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:68; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 5.0s; refs: 3a6ede65600b48698c9b8f5a1e6f550d, abf6573ce14141be95baf75f05f2e7c7, 19c24ca515cb4ad582398f6ff5d5e601, +2 trace refs
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 1fd43f357e094ba99d2cb8fb20b55e15
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.37, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.37; entities=[]; refs: 33b6a60701ae409881b288ff95d545db
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 913e8c6d28bd4b98903de204a9121d35
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:474, identity=0.31, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:474"; player_identity_confidence=0.31; entities=[]; refs: 83d78eb8f65547cdbe29b5ecbedc08b8
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 755f93ecc9124737a29f6ea015ea70e1
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:474, identity=0.31, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:474"; player_identity_confidence=0.31; entities=[]; refs: c7344108d8ad4dbabea6aa1124613c85
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 72ee25e9830843fdbbcf5a00a1551312
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 33f8bdf3801e462c9dbb35947dadf817
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: 97866acc00e44194b8e93a2750e88a98
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 7b330eadca394b1c985d44ee56cc92a9
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 3fa82276990243a9a18332d015ea72bb
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 1dac68ba8f37445ba5724a3e63b89755
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 70996a6d9a78470baeb89e7c88d07564
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: f1b82b952f874a3aad13c0bc5ac1cd8e
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 1f8fbe3cedde416c94bb2a3ca2eeeb9e
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: cda5c82bc2534b3e8394c6181b2ff422
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 2314a675e1fd4132ac7d7b13754ae0a4
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: cf1ac8eb5fa346c9a93cfd28314ddab3
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 048ac96aca584a5a91c0566a79bdf119
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: e7fd858f0a414a98b7176e0493532c76
- **5.40s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:108; reason="verified_lifecycle_transition_completed_entry_objective"; refs: d511063e9b5b44698cce218abf5eae4f
- **5.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:108; expected_effect="produce the documented effect of ArrowUp"; refs: 18dda00962f9456885690c0a2dfab5c8
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: d025fc71c1974c57bf2167ce9004b883
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: a1e45637af6c495fa2526c1fecbe7939
- **5.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:112; expected_effect="produce the documented effect of ArrowUp"; repeated 14 times through 8.2s; refs: 7ce516c791bd4c25a8e882e42bc6fa11, d3866039a4e1402faed55963b755ca2e, bbfc8965787c45669cf405f659cae1af, +11 trace refs
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 0c7b07e0df974f0292da8afe45ab78d3
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: c597bed0c653400585f1fbdcd3e3d048
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 05aaac66c15b45ebb0682d86fee33625
- **5.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 4d2a70dcf0b34c47984eff52ad4bf90c
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: f43d5768f58b4d828238ac9527892319
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 66c85e33ffa44493b5ba92ddfdaaa4a9
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: c91780d08e6342c9a59cbc48fa125141
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: c6baf9d9d20142aba0af8de9de3f90c3
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 007f96a85aea4d8a94d22161209b5c09
- **6.78s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; score is floor number × nutrients gathered.', 'source': '; obs=gga-1:blarglike:8; reason="The run has not begun, so the immediate objective is to start it; the documented run objective remains gathering nutrie; refs: 52c6f54e945640d19bfc0d4c97f0b3d2
- **6.78s | G1** Objective validated: Gather nutrients from flowers and batteries, then reach the stairs down before the battery runs out; score is floor number × nutrients gathered.; obs=gga-1:blarglike:8; refs: 4930d9781e8441c5bd453a01f745bd2b
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 37f80748c7324137894b5cc88fdd775d
- **6.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 8b4c9c65a84d40379b129dfe041fb8dc
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: ffa1280be2d24f0b8ab07fc6d82b9871
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 5dd6a1e41d12440497ce60d312107b8e
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 51416693c3024d97be39f0df3779852b
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: fab7f6434c194d4995abc3b9b6df842f
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 2d61d8da82a247c1b39f39263858303c
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: cea29880efc64f34a5e614702c703f06
- **7.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:152; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 4f21ef8580ac4862ac5be319dbd4d1cf
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 3d2d40b5a2164737a7976ad2919a993a
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 1833812f61f048e2ab1e1881e88cc775
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 85d386314f624e778ec9962df64ab6ab
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: 1901992c4b7c467cbd667423a3d19e92, 50698d9680b04f0291e4d60caaac9198
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: bf627996d7f744beb6d1d3d7c607afd6
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: b1e20f54b324430a89249f589c6590fa
- **8.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 28 times through 13.8s; refs: 03b6effc41bb4b2f9dceee2c4adbaddc, d8faca611edf427a88a519a9d7349e13, f85cdc87b5d14f7488e47e2cbad076be, +25 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 3ea26b31b1c14fdfb722692a653fc435
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 13.8s; refs: b3882f5c64cf49c2827b9b9075ae4ea3, 6a47d729575b4cb8aa3c43b66974edef, 776d249285ee4a9aa8be3c432226013a, +25 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 7efd6c1723b9498593583f688e94e3b2
- **8.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a039651748a3427fb347eda2ad36a19f
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 27 times through 13.8s; refs: 33d3ba3c64584ef3b64e377f989baf7f, 73f12c3aa0cc45d19158ddf95c6719d7, 42af2aa4dee64d06bd5d5b45c80d82dc, +24 trace refs
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: d90a3f215c6d48aca8e14eca366b862d
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 27d6e862a8544d689a624d0314d2c29f
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: f7c3470266bc477a84c9d5b29a1e7587
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 1e291d314b3a48bcb6120dbddaa54cb3
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 68e14b27432e4bca96fc6214927d496d
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 8f95d1c8c54149949e23d3f120b5f321
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 231a41986db24f529ceeb06912932aaa
- **9.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:188; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ca4042128d534d758780f4d04fa4ef56
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 176804b5165e48f19dc058a40d38dd0c
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 6e50b0d9e34e4540a3334d1fc8d3f365
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 95367cf4891e4c4c84c00346386d4759
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 1ee03c21260a426f9f028d4e7f815655
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: fd1e22d51fe54248885077f1f92cd668
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: c1fb5258efc945cc8cd8b50f80bc4476
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: cd9ee51f931342afb5459106116b9982
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: fc83aa32cd4149bda3cf8487e3bd5bcb
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 39c34d63c9b547a5b115de478dd4a94e
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: e9b73464c9884ed8a040f96fb4d6663d
- **10.82s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 78.6451887889998s; refs: be7c1c7d0f904485a5be2f327018ea61, 2703ec13124b41ca95a10a9474bb10e0, 3ab5bddc8bc74fcca7d6e8bc937f1d5a, +255 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 44ac0127095d483aa3ba5377cb19c5cc
- **11.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 75af77b585b248688f3af282424f9a69
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 5f8a1b5afe53470a88f4eb38a3842d30
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: c4283ecb44894f979453a4959b9a7868
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 7c1e49b8aa1e41aeb50c46fcc42e18b4
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 712b6cfe376d4389b14b1df18922de8b
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 35c3c07844094d52b2ab47aa1ba6a929
- **11.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: e164cba3a8f94d49b9d1e3228397ae65
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: b284884db3b046a186762009402fc23a
- **12.00s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:240; repeated 4 times through 35.2s; refs: 04c73fb5e6074e4da2cde95c9c80db8f, 96d48bc840134142ab35825f061a4e48, ac327fdee1da420a957321b50d6c337c, +1 trace refs
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: a02cf5e63faa4b0691b36c0cf8e89523
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: a30ba10cd04249708574068030ed206d
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: e806a8f36a574e6893d1a5265ec86b40
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 26ec5e263c94476eb91010efac41b1ce
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 44d9fcce93ea4f71845bab26cca34be4
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 646dc1b3ca3b4a9b84b1290bd16cdc68
- **12.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: df234f2954e54592bf1da9745e8b2020
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 961eb67e6fea416fb78fdb73e1ac4e74
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: d73e759f6a814910afe82b11fa653faf
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 5cd16894b61643c69d8ef3f86effd978
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ea162af44660413bb4e3800db36f93ea
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 2856498c05f042a08e1b81b735a0301c
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 6ad3bb561abf404aaea2da765fe5f692
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ac161e8a40c4410f8b2b9a29ae7f77e7
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: acbf47ac06704693aa26b40eecab5930
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 71d90c4581064725990e46416b83a800
- **13.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:276; refs: 09c9a51b63904f388657e76d9c5412f6
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: f7221930ed6f4212bf854a8ecc332bbc
- **14.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 12 times through 16.2s; refs: 221e9de44cc74ab2ae7c7cb36b3e3ceb, 8f5c5e8addf44c6fa7ec64a479e46b01, 38aa0bb4a05f4a2ba15e118f4a9f4a33, +9 trace refs
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowLeft"; refs: b6cbbbdcf918406a9a6bbb393a5fa54a
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 7bd7e90a8a02422781219264e2012fa4
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: f2d9e30ef4a44e86b4939debe351bda7
- **14.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 30bd774305cd47769c80967392bf203b
- **14.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowDown"; repeated 12 times through 16.4s; refs: c7f9d2232fbc4d63a1db6cf10767763e, 1075510c6ad34decbdf4ef9065761042, b587fd33f5354d199cd2be6f547fbf9d, +9 trace refs
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: 12316cd8b5144475943820f3b17b8ffe
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 442b9a58f1f34e668d52188bb3825b2e
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 660a3cc26af547f2818c0f3c88d40b5a
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: e075c771fb8f4bd0b0a8f29155397563
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: dbcf916fea5d42fc9189584918d50cc6
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 9ccacd7acc7040708ca123777723c424
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: 4d32344282984cf692dbcc586f079502, 5feeae1a228c4715a6d9cde62168eabc, 2c54babf64494fc08437b0120ef27cad, +2 trace refs
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: d7965c1cb8f6498db9f2e7edf2d5709d
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: c724e3be8b984c2da75f67ab4a2ac1d1
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: ab62827a7afc4906b162c2a9a9ab4584
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 76ac465684014b79a4f6b5143c4b8907
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: 7b0015bb275c4f59b9529bf421133d9d
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: a99c2ced89894e328ecbd4a1ddaffb22
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 1444e0a741b043078afc2d1980c3980b
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: 17caf02520fe4accb06d967b82a74649
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 0258ad66802d4537b99c4ce61d988685
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: 1bac0de8a5344e53996741f2cc7be4c2
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: 37802c77e918491693f952d95a30e47f
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 5e4d1025cf0d4056bf36eb445ab01579
- **15.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:439, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_track_id="cpu-provisional:gga-1:blarglike:439"; player_identity_confidence=0.0; entities=[]; refs: cea2eb7220cc49cf913d3c4aea8595e6
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 38f9702ac05a409f94c2dff06729277d
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 16.2s; refs: b74e0faeaf0c4a1da3941d787dc7b1a4, 93fecc28743b40b0975e2ec0442578db, d0d235c5cb234087b98865122c08525b, +2 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 199a32bf7bcc47c4b3258e66253d2c49
- **15.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: ffbcdc932f1748ceaec0efc90d097f58
- **15.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1b12bb8681924e1982ef0b8b3a448673
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: bd258886054f4cf4b40fe66af1502e3d
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 9af8526432f84f308709a02883f08840
- **15.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.12, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:312; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.12; entities=[]; refs: c4437ee79b15403c9d7a0f149726af8a
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 9c82e6ba2e5447e7bea19327de762018
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 04737e43685a474e91687792bb80788a
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4210, identity=0.21, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4210"; player_identity_confidence=0.21; entities=[]; refs: f6eb3926f3be498da5e3b3132dd210e9
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: b831bb53b439420db719e005ce26b181
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: e78c2942bd67459d8c11e3f47fbad77d
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4210, identity=0.21, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4210"; player_identity_confidence=0.21; entities=[]; refs: ff43d0c0a2f34821a97e92778b0cfe2c
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 557fad9fb82d454aa78034a5aad1e0ef
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 86465ae1f0ad47cf9d0a5183e8ba5e5b
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3997, identity=0.37, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:3997"; player_identity_confidence=0.37; entities=[]; refs: 651290f87c9243d6869ee43b90312ffb
- **16.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:328; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 7 times through 17.6s; refs: 2ec03a66b60d400fa1c86e6b595e028d, 8dc47b06db38466789c22749eb6a84d2, 8d7ff3e7fe2d44298d7cc32e4c9d4fd3, +4 trace refs
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: dc42beba33e94cdb9dc631d58285187b
- **16.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:328; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 17.6s; refs: a282be5a91994a799e897a81a7027b45, 76ebd22e94404753b532ba569a55cf6e, 0614e95da2e44db6bb4d034df2e9ca90, +4 trace refs
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: a38d59a1162f407cbedf8d8bb63f7f70
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3997, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:3997"; player_identity_confidence=0.51; entities=[]; refs: 0d523fa4b66e4bac8798b93d9150c3cf
- **16.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 82275358b9784a81a000bb7d94302105
- **16.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:332; expected_effect="produce the documented effect of ArrowRight"; repeated 7 times through 17.8s; refs: b266b994ebfa40f9b3fb03b362673847, 87474180634a44e0883aeaa357c96226, 29d1110cb8d94743985cf408e4cd574c, +4 trace refs
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 9 times through 18.2s; refs: 2bcba07b9adb4cd29d25bff1ffd014dc, 977f90deed2540e69a3725fa0556b725, ffb7b06edb8746a68ab51aba480f4389, +6 trace refs
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: c3e2772233594a4e95429ae99b56af7e
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:3997, identity=0.51, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:3997"; player_identity_confidence=0.51; entities=[]; refs: 7a0c42fa373d436d875eab27df641482
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 0e81fc1060894879bb43949a9c75d356
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4469, identity=0.54, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4469"; player_identity_confidence=0.54; entities=[]; refs: c32cdc034644444eb878b5cdbcac6fd6
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: c7b0659d480f4f34ae91ddd531ee0f0e
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4504, identity=0.41, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4504"; player_identity_confidence=0.41; entities=[]; refs: c75c7eec77a0483db077d4b01f9068be
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 127805a488d64f7a8e0604a034bcdba4
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4504, identity=0.41, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4504"; player_identity_confidence=0.41; entities=[]; refs: 9758fbb7560a4ccba0a550635f085b54
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 52ce1ed76f624f37a2a45acffc60fbf5
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.57; entities=[]; refs: b61b637c43b84a9aa78d4806ae5893e1
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: cfc9a9a641c643d9b8c48c71f530f722
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.57, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.57; entities=[]; refs: 52e7c303d97b4127a833679a8332309e
- **17.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:356; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 53090559385b4c83940e144aa6708e5c
- **17.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:356; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 22.4s; refs: 5b2c30ba1474440e9665c29263a9115c, 32fcb86d936f42a0b90f41e654582a50, a3cc2e273bd14d33afdcfbdbbe9afd4f, +21 trace refs
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 469502fa00c04e619142cdf60bf5c845
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.28, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.28; entities=[]; refs: 7eb52958d2bf4bc78e5408cc44002db3
- **18.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8dfefc45eb8242fa8cf1d6f3fdef2ef7
- **18.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:360; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 18.2s; refs: 23ac34b043e84aaf8153e4d8d99f0eef, 029f3ae92280401684bce2f093cca73c
- **18.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:360; expected_effect="produce the documented effect of ArrowDown"; repeated 23 times through 22.4s; refs: 5234bd9e0a46496d9de457a64d31cbb2, ef756622fd5b4d53bd9d4f90b4163f82, d464e4cf40c54fc1a6ca2b5587d34eaa, +20 trace refs
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: c662499190f6453e911c7dbac5a9e3fc
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.65, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.65; entities=[]; refs: f51002e6dd144c16b93dee8d7c254dab
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 83884e0effff48f4881792e2055e8bad
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4457, identity=0.65, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4457"; player_identity_confidence=0.65; entities=[]; refs: 471376d0a54a4a1d9e088f1acd4f9c31
- **18.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:368; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 21 times through 22.4s; refs: e498a580f2124009880265a2d9bdb62e, 1503f55446a3407689a7e443abf5bf35, 67ed636c65e04ade8139bef979137bd0, +18 trace refs
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: 320c27275af84b0eaa8353aad5112d20
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 31c71aef05c54f889463f7824ed65060
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 78c4ec70450e44ce9d731bc548121a72
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 8df2b4a5dea14b828c6fec945926560f
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 91bfb8b90a574ffbb7bb755ebd9fa37f
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 42daa465e0e84a518b94975aa7d8424e
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 421008fe7ed84819b2621013fd001b32
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 74c3935b831241a1acb969a928c4116a
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 158837d9cd6342f6b30b7e70d63671e6
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: d638de3363c84d5eaafa48710a8e86c9
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 60191d7150cd436fb95bf60478716a80
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: ae07abce3ca14573909535b172c32f3c
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 101d7b855e024b4cacb2ef6eeb1b429f
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: e81e2325c09647fdb6a9c5a7461219a3
- **19.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:396; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: b3d80492d1514d09b6b897d358cc4a6f
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 75dd63b1dfa04b3a84dd47d7963f2e6c
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 837ea1a17da441ee832a56281c98bf8e
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: 0d9cb49069ca4f9b944ba8bfe3cdb7c0
- **20.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:404; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 5db70a394b1745acbcd484ddf9357a6f
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: a3420b876ba94bb78fd926948e9216de
- **20.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 4a3ba69dbdd747d4a33a7f249f359294
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: 8fda56da010e4fd5bff81e579567b364
- **20.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 571140e9d60a4517bfcea09321e2e221
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: cd4f9ab34d50440fb5a8ad5f75c02f12
- **20.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: dd387b6a2c0245a496371d0af7e3dcc9
- **20.99s | G6** Learning update: action_sequence; obs=gga-1:blarglike:324; outcome="repeated_stagnation"; repeated 6 times through 71.47588819696102s; refs: 1dae7fffd88b4a529d40af81906b3a5b, 3567af65d1d042e997d185b89bed4334, 25bfcac2cf444aa489a218fb9ed2f153, +3 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 84ef626df5b74205a3391369cbd91e4b
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: 7d073d8ed8224a4c9167af3008a275ad
- **21.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: ae4c31bf1be94341979da2eaff83eac9
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: e261911c6d2946bbb892426063927a1d
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 212367ad665b40c496e751216ade40a1
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 68d70b3e2a66471997ae107b11885f08
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: c9e2d6cf673a407b91f9afb6ecfc7b4c
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 3a0eb5f497634d74a0b9cb0a678e88ba
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 03565f5c6c2c4b079f0e02d1aa50cfd7
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 990e16b5f0e9498ebfaee533267c182b
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 65f60adbdfe343b194da492831b55fc0
- **22.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:448; repeated 2 times through 24.4s; refs: 7c956375217e48c19fc434159451abce, c57b83c18a3546a38c340cd0b9d50454
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: c61b2db8832842e6882e2ea4a047e450
- **22.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 2eade042c3074eb29754b645e294e011
- **22.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:452; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 7 times through 23.8s; refs: 030ce3852349472aaaa16d422d03e839, c1b2276cd92f482d848cdcc856cbb41e, cf4692b2badb40d783edb56a06bd31d9, +4 trace refs
- **22.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:452; expected_effect="produce the documented effect of ArrowDown"; refs: 051da53d954c4c988ff3a821d7a30c80
- **22.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:452; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 26.6s; refs: 1cbbc8f76cbe47019b1e18be23facf8d, 7926077438ba48579312f7469e7ffdeb, b2016ca4dfe745c7a7c9fe49ead962cd, +18 trace refs
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: 577f8bcb34b74e6b86fae8ac297a0c87
- **22.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: a11f40a7527549bf970692d9add79c84
- **22.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: c43e98b8ccbf4b3e85925da6df42c9eb
- **22.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:456; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 23.0s; refs: c843d07819e94201b767016e24cbda1d, 1bdfe764b1eb4a919d0dc9fd2e35dd14
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 87eb4e72d34647838935a6b5c83f744f
- **22.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: f0d5d1b1c8bc4e809f9730eb1799a4c6
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 36beebc26b324fa8a0fc9ed7ff49399a
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: c263ebbeef4a41cea305b9e89447d960
- **23.08s | G3** Tactical recommendation selected; obs=gga-1:blarglike:356; changed_cpu_decision=false; visual=unclear; refs: e1a4069f1a1b4b31bacb96a37633bcd0
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: 880a8fc31e54414f8d8203dbb323c6a2
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: c6d73c3c26714b6b93330a3e57a5540a
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 00ef0e6fae28405f973aac319705b2b0
- **23.34s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:360; repeated 47 times through 68.47320230398327s; refs: 8bde890dbb084f8586b8368ede83e453, 3bbde248b4bd4cf38741aa4694965daa, 7abc97c285d24ce7a5efbbeed6b43d54, +44 trace refs
- **23.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:468; refs: 7a0f7d49c0844833999ff112756238c2
- **23.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 7428a7a62ed94c4ca9e704d9c7068176
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 9 times through 26.8s; refs: f9898e705ecb466ab0381815d2bf9ea2, 43251e1092534a89847cbb3fb3074f49, 7d2c4a2e3bc64b0ca4c1f3f4fbd0a8a6, +6 trace refs
- **23.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:472; refs: ce7aa194fa0348e3b56c9d5871d93dda
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: bdfbc174d6914942834ebb4e77bfe2a1
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: e90a82321bf14d3daaf5e9b734955da0
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 4c7f09d946704e738b7c890f4db1e87a
- **24.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:480; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 25.8s; refs: ef3d0e5546494616bf7d8083cbc07bc8, 8bfe4678b33a4df6a28f281b96b5e4fd, 216b78280e1c4a69907def05329ac3b7, +7 trace refs
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: 968d6db696b242a4909b9df63da10f79
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: efe3e31ede8046748700f11de49e1273
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: d9f7103a5f324970b323b25de68c9444
- **24.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:488; refs: 0f05e65c123646a997cdf635f48806b9
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: eb1ab52abc534725b36c702de7582e4d
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: c76e73eb78284ab1a5a5e397563af76a
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 92b8574c48f942829454cf50d699b355
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 9b629737b7994a42bcf8b3bb780f91eb
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: 31401685d536499bb9979551b6a40184
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 9fe345dec1b94f949632ff3bacb84b68
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 404a6037761f4affbce28b20dcbe8074
- **25.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:508; refs: d6d136e12d4c42eaa11d317530ed7138
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 8e07ea1c3b5043f8829e1351f0d99e97
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: c60607d47d8a4e26acdc4b0ade3d59c5
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 97b0b830f6d74eee970d0f31c81bd878
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: d7e3c1ebf7de47d18ddfd6ce277e389f
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: c1dd0fbb6ae24613a03c9c6775fd136c
- **26.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:520; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 26.2s; refs: 6ec64071d5614c47b06c0dbaaba6ae84, 7160253f7c3749da9f97c830d4f7d493
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 8c153b3301e946048aec8151c4161603
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 1f77fa00dc114edfa339f7b14a656bfe
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 61504f46feaa41b19013e12d4130fe81
- **26.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 10 times through 28.2s; refs: 25adaaad91f943ec8147af689f077f33, 9e8cb00aa6c44091871fedcf94d42f22, 52b4e5ed2cb54f82b88161cace22b4ce, +7 trace refs
- **26.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:528; refs: e3b2f6e103804400bdc2f7bde582a91f
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: cb8c9f639c7c45b5893064cf0ead222b
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 2a15e7f7d97145948f4add800c763856
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: b2d249b2acc14d9c94d20d5c0473f03f
- **26.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:536; state="success"; refs: f55ffef272234cbf960998bca8579a4c
- **26.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:536; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: dd7cdff648cc4dd68be78517840f603c
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 7cdce6e5080b47f6ab0f743d2f914565
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: a12641436dc14e07aee6ffd0ec920d73
- **27.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 9a60695fae39461eaee4c6287c209b09
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; refs: b4db64aa7a484f5a8eaff0d761955aa8
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.8s; refs: 743a1f5a87c14df0809244128beb287c, d807ff4393f640e880510dc5ec64ac0c, 2daf0f0faf5c4fa092d1ce231054def4, +2 trace refs
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: fa34017bb60243d4ae2fcbd9989f72a0
- **27.20s | G2** Lifecycle success; obs=gga-1:blarglike:544; state="success"; refs: 1914c2dc1c464aeabdf594efb11c279c
- **27.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:544; refs: a1aa35a866d34c268b26c519e525adec
- **27.40s | G2** Lifecycle success; obs=gga-1:blarglike:548; state="success"; refs: d47b97ffb04b4f00898606a7f9c567b0
- **27.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:548; refs: a08c7317c95949758103d2a2642b34df
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: 3cf446fddf674ab295ddad153ef1100e
- **27.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowRight"; refs: e127e550bbbd457a8ed3fb166766cc1c
- **27.60s | G2** Lifecycle success; obs=gga-1:blarglike:552; state="success"; refs: fb867fa3d0764da98634a46134e5c929
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: ad5e8bdddd1648a6a3f1f5d52f932aec
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4334, identity=0.19, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:4334"; player_identity_confidence=0.19; entities=[]; refs: fed2ac29800d401d914874136b31686b
- **27.80s | G2** Lifecycle success; obs=gga-1:blarglike:556; state="success"; refs: 4ada37ab3be84a85be953014535730bb
- **27.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:556; refs: 608480c0674f4cd3a45bd660a791a22f
- **27.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:556; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8203801334e045c0881465babd3cc1f5
- **28.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 393da4f956de4b9db2d98478b0846705
- **28.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:560; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 31.8s; refs: a294f4e318074aad8b919eef40628ce6, cd44d4348b5e4547b2520467fe0b48de, 99defed122c2439d929a220622a031e2, +17 trace refs
- **28.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:560; refs: 5d002ac527c941478cc556f5583f58d6
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4290, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:4290"; player_identity_confidence=0.0; entities=[]; refs: 365dd67f347f453d9832fed8200f602e
- **28.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ee285ac67307481c9a0fa7239dabdf31
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 2cd9626687e542949e34895a72acd842
- **28.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:564; refs: e188224b29b240ffa9e5d89854dae2b8
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7804, identity=0.00, position=unknown, entities=64 (+54 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7804"; player_identity_confidence=0.0; entities=[]; refs: 6ce69133201a40c7ad6eca7f6db21afe
- **28.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 28.6s; refs: 3746a9dcea50474b82cfc72241311ee5, c163241f14614340999a5f491236de50
- **28.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:568; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 32.0s; refs: 321aaacd9b654247a10928abc3872fa5, a0c74574bb4041079e5b9abaa1a7af9b, 7d26ade9e5034a5d845f0ff12ea1c273, +7 trace refs
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; refs: a5431aca5c184e1ea81852b188cb7457
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: bbbce1fc8f5e4204a09722b349f0a930
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7875, identity=0.00, position=unknown, entities=54 (+3 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7875"; player_identity_confidence=0.0; entities=[]; refs: c2fc0583f060403e9633c5c17250d57f
- **28.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:572; state="uncertain"; refs: 2a5a1dbd09904137b6e50c1065399497
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: f8132b256a9040af834623c0dcb8453f
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7875, identity=0.00, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7875"; player_identity_confidence=0.0; entities=[]; refs: 25ef93ab8a55429088a875123c572cdc
- **28.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:576; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 29.0s; refs: a02aa3ab88ed499a862bddd6b9400607, 826eedd3e8344b9a8597f452e48353c2
- **28.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:576; state="uncertain"; refs: ac65497ba01242d5a4df4678c24336fe
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: b9c853e0795249e193dfa01716c4122a
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7881, identity=0.15, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7881"; player_identity_confidence=0.15; entities=[]; refs: d6f78f3f78114ae9b939939dd24c3f8f
- **29.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:580; state="uncertain"; refs: 96b86450679b4856a261902364a2c820
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: bb9d78a2dbc14412baa97f27d0407140
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7881, identity=0.15, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7881"; player_identity_confidence=0.15; entities=[]; refs: 6dc3d31c719544fa901a8901ff986026
- **29.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:584; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 29.4s; refs: c7e396995a054869bcd3f55285932508, 416ed747f19e4367a2c09c07c8fbbff8
- **29.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:584; state="uncertain"; refs: 5fb9b47242944939adc4dc81b4f649ca
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: d08203c6b9fa4b27bd453c829b96ff0e
- **29.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 845feacd25344058a8341ad839049893
- **29.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:588; state="uncertain"; repeated 9 times through 31.0s; refs: 97cd36f5434f48f6ac2790f596a47de5, 57cac296f6464d24901371ceb94f453f, c688775c694f49e5924a4832226a78ce, +6 trace refs
- **29.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:588; refs: 876c225b5d0248e8bcc7245edabab2e7
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7987, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:7987"; player_identity_confidence=0.52; entities=[]; refs: d429391549ae4a018cfe9539d9b01810
- **29.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:592; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 30.2s; refs: 73b5292af5ec43c19c9b78dca1fab3d3, b48df40d4b354c419f7f3a87773eb0ad, 07d5f9e6585d47cd9d130830932da477, +1 trace refs
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 6f5a588a3bf4410fade949e8f7471bc8
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7987, identity=0.52, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:7987"; player_identity_confidence=0.52; entities=[]; refs: d9863f9a047b4a268b67a22ed9e1b993
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: b129f3b90b8f460ebdf89bc978bb7bf4
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7877, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:7877"; player_identity_confidence=0.16; entities=[]; refs: 2e17990528df4a1eb1008548df73fc59
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: 99d8a86374d641498cb2c07c45800823
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7877, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7877"; player_identity_confidence=0.16; entities=[]; refs: 319f077d866e473889eb52f01e201080
- **30.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:604; refs: 02f425088887424ead9fbbbc03299b14
- **30.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.82, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.82; entities=[]; refs: a9fbb32d4c2a4d0097642d33b723d426
- **30.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:608; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 31.0s; refs: baa9046e37e54b88b8ed7a2114b15de6, 5caec68deab8442a9b91b5925a87b9c7, bede8aa271cc4c6bb26d12d77ec53a62, +1 trace refs
- **30.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:608; refs: bb0b2b79a2624730ac8bf6f4af3b563a
- **30.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 2d1c520a92fe4950833ee9b932253d23
- **30.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:612; refs: 2134a5abd8314ff3ad750233db4a7dff
- **30.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.87; entities=[]; refs: 37659adccc4b458b96f3eb9976ef9f11
- **30.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:616; refs: db08f78be8fc462cade1c197b03c7b9c
- **30.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 6be38c0aac774a28ab8db43c312bc33d
- **31.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:620; refs: 092f03e30ac94e4db7b1ab1c4631adf9
- **31.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 39aaf464a4ec4475a08f697cd22726b3
- **31.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:624; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.4s; refs: 977b04d1e24d46968d7e08440c4db670, bb099a45c711432583b94dd1d0038e9b
- **31.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:624; state="active"; refs: 2cabac1ecda14982a3cded42976c92e3
- **31.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:624; refs: e4b5cae59c83400d8c69230ef89727b6
- **31.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 1218f432356c46b2aad9d93801f758da
- **31.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:628; refs: 03f74ae8cd9b4627b9526d2ba88465fc
- **31.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:628; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 19f7ac935f044273927b5b98cc134f43
- **31.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:632; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.8s; refs: cd24cdae9c2b42b6bc85566dda45f9bc, 0c3ab64ced184dc7973317f0b5249da5
- **31.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:632; refs: 2ec34d637be04f59afa42fc8e99c9bcc
- **31.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:632; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: c6cc41dfe2e648e5adedbbf163b7b7d1
- **31.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:636; refs: fb3839ea078f4f1fa42d86c56ffd3d85
- **31.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.88, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:636; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: be88f1669771428d9fa13089bcc96df1
- **32.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:640; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowLeft"; visual=inappropriate; refs: 60d3e93a7de24bf492467d4732a944fc
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=inappropriate; refs: cf5ffa6f405b44e4b1838188a61aa606
- **32.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:640; refs: 95d1bd06c36b4504a58003e526fca02f
- **32.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: d9c5c2fa9323448f81e2fdcd96b69d6b
- **32.20s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 87ceaa2e7eb94a09b034461f78e4d7ea
- **32.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:644; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 32.4s; refs: 03f61d62292e4817ad886fa65c2811c6, f134576423b94178b92c6bd1ed263c3c
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="follow path:region:primary:general"; refs: 054338d157eb4699b6b03da174a9842d
- **32.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:644; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 32.8s; refs: 9722c01d39594d4c9d0f96cb6150d2f0, 4548c0977b3f4cafa8aef4f676eebdf5, 911b9ec1bcc44edc8c17bdbcfbfc3178, +1 trace refs
- **32.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:644; refs: 2a5837eb69ea4eb28a9a0f6b96c524a6
- **32.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d40cd5bc56954177b883906f9d4572b0
- **32.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:648; refs: e86fa8643eae4907ab186c9f7b44f3f5
- **32.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:652; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 32.8s; refs: a692de365a9346a2a05b0dd16f8964db, 55bc1cb47ac247a8bc1311f407f01077
- **32.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowRight"; repeated 2 times through 33.0s; refs: bdf4a1ee2d6840cd9ac30dd014b8344f, fde34eee79484161828915a67ffbf051
- **32.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:652; refs: 58b76fe3ed274739a08a2769403d45c5
- **32.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:656; refs: 68814419dc3044e095faa56dd246f08a
- **32.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.89, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 087a58c7d32f4ef9ad47b141d7988d72
- **33.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:660; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5b540fa254ff4519a718748393252ea2
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 34.2s; refs: 9b262eb5b5e6443f858c53bed0bc076a, 4d18f9f5892247df937d784c106d65bb, 4cf3a6ade65847acb5d681dd1badd1dd, +4 trace refs
- **33.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:660; refs: 0bab7b92573c490da9a96ce6937dbdf8
- **33.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: 1c2b27ba19934730896ab54d90214c83
- **33.20s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: a5833b82957b4bc1b557ca642fdd2ccb
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 34.2s; refs: 3d8afd28300e43d5a52a456d2ea43ff1, a99f693b692e4db18e5b99a0e7a323d7, b392b0af7fcf485684af55c83717a979, +3 trace refs
- **33.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; refs: c5fa58a8c8884132a61f85f3c01c5416
- **33.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:664; refs: 5ce4e1c730dc47ee82aacdd36f313b3a
- **33.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:664; refs: a2e4c8b8b2f9490cb99ae7fec4171638
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: e6a4d31311d44f108b5785806bc540f1
- **33.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:668; refs: d9b865fecc634bb2998568856e5ae652
- **33.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:668; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.89; entities=[]; refs: de5b6972486843639ab9fe97b773b284
- **33.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 34.4s; refs: e5820bb560ce4a9f9f58766c0722c454, d9e0f2012e0247108c4e21d6bfb8c65d, b78c501ba94b44bd849a68cfc1200e80
- **33.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:672; refs: a88ec83a784d49509d4a12c4c5ebf913
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 79ffcb64dcd747208e9ea4b4eda494bf
- **33.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:676; refs: 365ee44267f04d2aaf48140e029736a1
- **33.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.93, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:676; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.93; entities=[]; refs: 8da50660e1b14a8689f97f685224edd0
- **34.00s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:680; refs: fe6fa8846b874a439d42686c1b1e68b6
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1f94fbb84b3d49a5a227a33a3b405205
- **34.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:684; refs: 8d208f29aeef4671898dd4686aa5cb9e
- **34.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:684; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: ffff10deb5614ff6831d53b22020b103
- **34.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:688; behavior="follow target:pink flower:primary:entity:13e79da55d:pink flower:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:2"; visual=unclear; refs: 9b960bf2aa2940d5b11598265ed5ad7c
- **34.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:688; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 2ff80c05c5b944e096173f27844c2fa6
- **34.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:688; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 91cf4158c8db4d9887f627d9a5f24fe7
- **34.60s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 5bd7f497fc8047829c0b939ac3b96ae8
- **34.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:692; behavior="navigate left"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 6bde0857d2e54101a42fed20dcab382f
- **34.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:692; expected_effect="follow target:pink flower:primary:entity:13e79da55d:pink flower:2"; refs: 157671a12a2c4186909d54acaf96822d
- **34.60s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:688; refs: 1b7e56b6a30c42d6a492361b0b5cc6df
- **34.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:692; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 8442a891ebaf469fad0f10fae627d9ba
- **34.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:692; refs: 76ceadaf00d447e6811f1d8ae748f02d
- **34.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:692; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: 6dcb359fef314bd2a76893a38faca06a
- **34.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:696; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:2"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:2"; visual=unclear; refs: 36e2feb6a3a24a1eba95bddc8d77fc37
- **34.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:696; expected_effect="produce the documented effect of ArrowLeft"; refs: 1056a5364c1d447bb4718a3884a16a4d
- **34.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:696; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 35.0s; refs: 4165c4087aff4894815f401a4ec8f8ce, a98f61521f0244aa8f5606e709d2c939
- **34.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.95, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:696; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 6a4480e6ce444f9e809229b2e204d008
- **35.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:700; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: c279e170e9454435927a8be789a4df38
- **35.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:700; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:2"; refs: 4f2cd064cf0f4e799f5601db5e945324
- **35.00s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:696; refs: 52f0617b55a94b75805e30b048464917
- **35.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:700; refs: 0278ab0ef10c4b2e9d57c0fd70f9c280
- **35.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:700; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: d4c16463f87c4167840ca603c21516c3
- **35.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:704; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 36.2s; refs: b3120fc5ba5a4e689957a070743327ce, f50a516e764e46f183c0c753221f1bd4, 423b0f44f540433d85edbd26ae9732e5, +3 trace refs
- **35.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:704; expected_effect="follow path:region:primary:general"; refs: 8572319e062449d5b4557f2a15b3c6ca
- **35.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:704; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 36.2s; refs: c6244394744f4942960f01136c136d19, 5c608eaa44d64fcabca342242be176a8, b002b1a8f0744e308c79ea2539f8ea5b, +3 trace refs
- **35.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:704; refs: 5908a97bf1d6431b8335249b2f914c67
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 8fd3abc073ff46048babefbb67b3539a
- **35.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ae01410a5fa04badbd4ce0f29827ce04
- **35.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:708; refs: 26b0098051cc49549a3a14089909aeac
- **35.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.96, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:708; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: b046cce968eb4bab9c58d519ed2e7a04
- **35.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:712; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 36.4s; refs: 8f4691f2d59b4c5fb612ea498439922e, d7b7aeea7cdf49f3a4312693b0dc7357, 986bd08f3a7a449995ed88104c785de7
- **35.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:712; refs: fe75a00a3aa54ebc900727241c3e4c64
- **35.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:716; refs: a66730ed972640348bf653fc0541d208
- **36.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:720; refs: 4864827cac814951a89eb50b34fa596d
- **36.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:720; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 06205c19557d4afc941a4eaff58b32d5
- **36.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.97, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 89540387494d4fac85552abeca4c5d44
- **36.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:728; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 78127a64e2cb47fab7f393193c770927
- **36.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:724; refs: 03e56a03cb304483857abcc2952d861e
- **36.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:728; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 36.8s; refs: 238b1a14c8014b3888366b99a30140ab, a8dc273ffe9c47ff8fb28f15cb072d06, 06b75a21121c4d4bb1ac0fbbbf099177
- **36.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:728; refs: bae6d299c3b140f5a3a89c40352fc403
- **36.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:728; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e33713a261fd4b1cb8fa603cc8a22b76
- **36.60s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 06d19186fd1b447db7359514f7bdf356
- **36.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:732; behavior="follow target:pink flower:primary:entity:13e79da55d:pink flower:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:4"; visual=unclear; refs: 583111336af84d639432d5bf4c1276cc
- **36.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="follow path:region:primary:general"; refs: ec522b6a9b3d4a259c6eb664de731262
- **36.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:732; refs: 7706c2adbc5441f6988f6c99247d345b
- **36.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:732; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 69b15f4b785a46ed9e6a6649ea66750d
- **36.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:736; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: c2f3792fcdf14973b68eef286f246fff
- **36.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:736; expected_effect="follow target:pink flower:primary:entity:13e79da55d:pink flower:4"; refs: b6e1463cad5d4746993c910a5a3e973c
- **36.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:736; refs: 1e159e5030234c9bb0ab1983e29ca106
- **36.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:736; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 18a9c62f5d224e77b264c80a6797468f
- **37.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:740; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:3"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:3"; visual=inappropriate; refs: 731f854476fd4bd391274cc55dae173b
- **37.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:740; expected_effect="follow path:region:primary:general"; refs: 20bc4b6fc32f4da5915bbf4d46b2d609
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=inappropriate; refs: 8ec78d6d6dae4730984a636728c4071b
- **37.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:740; refs: 46c256e9b3294ed99303afb95647ed85
- **37.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:740; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 9e383287ea154c4da38ac9fc6bc64de3
- **37.20s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 4ebda5e19fb84f42a1d4dad6498f5572
- **37.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:744; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: ff44a8a1dbfc49d49cc9bb54ffa3b167
- **37.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:744; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:3"; refs: e72017e699f24142851268070563574a
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.4s; refs: d22bd68825944ee1a943ea6b93f89783, e91d652ccf68482cb24327d58679d20c
- **37.40s | G4** Physical input dispatched: ArrowLeft; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; refs: 28bf9fd0e13642768a7b380a07ee191e
- **37.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:748; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: df6ba2658113410b875124677828196c
- **37.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:744; refs: 810e1985670a4e8eb5f57b2fb95a8cfb
- **37.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:748; refs: de94c7cf88764ee68af1abf9ed4a4467
- **37.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:752; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f442bf52bc48405bab922591954cadaf
- **37.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:752; expected_effect="produce the documented effect of ArrowLeft"; refs: e4b1d46588934dcebd8adcc78b373c99
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 37.8s; refs: 119de74e8378406eaa3937946ce260ef, 22c3ba3e5e414369945a44572dfbb452
- **37.60s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:752; refs: ebbe8fafcc1e496785b2553ab570aba5
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: f401b7b14bb043948d4c8ef6a779f793
- **37.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 12373c01639e4d86acfc8de95d3041a3
- **37.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:756; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 79e089929d7742609181d5bf1e0cbaf8
- **37.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:756; refs: 62281659189843389f4fd178ad7a3d5d
- **37.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:756; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: cb5ae8d23f4e4f01a679e55a17689cf9
- **38.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:760; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:4"; visual=unclear; refs: fcc45d7587ff47c2a28f5e72bcfb31e9
- **38.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; refs: c5e6d23ed9c04eabaf6358f8ff96916a
- **38.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:760; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: b0182ccb801c4da48fe43e4f98d4d880
- **38.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:760; refs: 4818951c600c4f278437993ef27f4c32
- **38.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:760; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 35c2be94f1b54afbba0f560ee7796b8d
- **38.20s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 2af05e2880654413a90d9d05b30e7777
- **38.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:764; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 749249481b1246aab2caabc03910ccc9
- **38.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:764; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:4"; refs: 8eaa9f4f4fbe428e9e7136e3ec966bfd
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: deb8ceb842b949eea2434bfebb8e7afa
- **38.20s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:764; refs: b81c8927b9d64b26b39f974d1d400c42
- **38.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:764; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: efaa67a1f0004888a3cb798687d9a5b1
- **38.40s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: 6c6655db7fce40899c54bcdb0709d83a
- **38.40s | G3** CPU selected wait; obs=gga-1:blarglike:768; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="advance the active objective"; visual=unclear; refs: 3aa05ed9275b4d9c926f872562da7311
- **38.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:768; expected_effect="produce the documented effect of ArrowUp"; refs: ec84c1398b084d618d9cd5480eede2b3
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: e510f6de7ed441a8b8cc361d9422b948
- **38.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:768; refs: ddcf18e23b5f428585532678248a7a34
- **38.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:768; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 2499282ce08b4cbc80293936b737cfbb
- **38.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:772; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 6066a594b1004120a0da1f56793246d4
- **38.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="advance the active objective"; refs: 1a30930dc848433abbffe445b36fb508
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: c5c02ce523cd4638ad6a1fb16a304e15
- **38.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:772; refs: 49022ec3c54b4570adfb23888b572538
- **38.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:772; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a1b61dd85b4e4cb399e677abaca6a2bc
- **38.80s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: c743672097c04fa4bd408ccfc037c0db
- **38.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:776; behavior="follow target:pink flower:primary:entity:13e79da55d:pink flower:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:5"; visual=unclear; refs: 1de88ded872747818281f8e176032496
- **38.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowRight"; refs: 7e3f520d4d9c4cd9936e4ea219537f6a
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 7b256932bc684667a63d05afb120a42f
- **38.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:776; refs: 5732f1c97a18443f9c5862abb81bb3da
- **38.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:776; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 812506a173b04150b3744c79024eb817
- **39.00s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 3a769b01ccc2453ba0a2254c2c57f055
- **39.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:780; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 045ddfe1865048a6820f707f00f8bb42
- **39.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:780; expected_effect="follow target:pink flower:primary:entity:13e79da55d:pink flower:5"; refs: f11532aa23644edf94d48cf1f7904089
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 1851152def1f4777af0631fbc57a19e9
- **39.00s | G3** G3 inference context validated at 18% utilization; obs=gga-1:blarglike:780; refs: e4f25772bb22473d80e4992829768ef0
- **39.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:780; player_track_id="entity:aefade79e4:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e0ac7bf570974483bc8533170af2a93f
- **39.05s | G2** Entity state changed: player appeared; state="appeared"; refs: 4c21565b09104d47965ecda9282cf752
- **39.20s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: 8e6bb2642f844098bb43f466d6ba6f72
- **39.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:784; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 4 times through 39.8s; refs: 7f927ef2f78840fb91e0e9d8e9e2b3f3, 2b95e2eb7768460b9b7bf20e38b29c5a, fd78ec05e207499b9fcb0c228ec41db6, +1 trace refs
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowRight"; refs: 17e1e5c68bd1447da1e8f5d23c0394cf
- **39.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:784; state="success"; refs: 95cf93dc954d48719fce3b09be15812a
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:784; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: bc3f7fa23f1644f0865fb5343df5855a
- **39.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:784; refs: 574dc50068fc4a40bda7507d9b9b95fb
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b0b17158ea4449a991fd40433488da0a
- **39.32s | G2** Entity state changed: player moved; state="moved"; refs: 94b1f3b922cb41e1b890a31ee2989f7e
- **39.40s | G2** Lifecycle success; obs=gga-1:blarglike:788; state="success"; refs: f68225de43ab43279334202d5bc82baa
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 2 times through 39.6s; refs: a7bfc784428f439bb97d9f3250ae043e, 0587fba8a1c549a4ad2837fa13f1c504
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: ac533c1e5e2c4742ac0e543f4fb6c36b
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1d777ceb4e174ac0a2cd70d48d856a98
- **39.60s | G2** Lifecycle success; obs=gga-1:blarglike:792; state="success"; refs: 9b8f977f09604550a346f38bf72af8c6
- **39.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:792; refs: 20617ed169aa4fcba954687b77585a5d
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d59dd270a92143fb86e5b3efb433ffda
- **39.80s | G2** Lifecycle success; obs=gga-1:blarglike:796; state="success"; refs: a4a0ad58faac4620aa2231834e5080af
- **39.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:796; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 257f21602b2a4a8c943850b00e9d73aa
- **39.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:796; refs: 94718411015941faa3709a2148bfb744
- **40.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0aca2899832641709daafe4363b2a7a0
- **40.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:800; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 40.6s; refs: b55160e96e1546b0a7b54986bf077176, 55b0a7d0be684e59b918c5dd6897a409, 72c058f9971743c5811b6af5f9da97dd, +1 trace refs
- **40.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:800; expected_effect="produce the documented effect of ArrowLeft"; refs: 9a59e269433e4b1d88f17f78d6ece9f2
- **40.00s | G2** Lifecycle success; obs=gga-1:blarglike:800; state="success"; refs: 9af69f9be7db4dc1851fd119fc051957
- **40.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:800; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 40.8s; refs: ee0aebbadbb54c9e9bbe0e1721f29502, e7a96a1ba4464837b5b7d49bc0861679, 45b4f990968d4c6a83680a8f4693b867, +2 trace refs
- **40.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:800; refs: be5d983f44384d1eb2b4eabc24275a8e
- **40.20s | G2** Lifecycle success; obs=gga-1:blarglike:804; state="success"; refs: 62a21511ad244df48b0449a113e7d3b9
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: ebec66c3abe2484a9c7fde6c3fccc886
- **40.40s | G2** Lifecycle success; obs=gga-1:blarglike:808; state="success"; refs: 5f1c0d99bc06491b801f56f40b93155b
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 18b7578dd2564ffb84ab518a9e179e95
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b1b864fb38443869fbeb9a65b02440a
- **40.60s | G2** Lifecycle success; obs=gga-1:blarglike:812; state="success"; repeated 2 times through 40.8s; refs: 794e59e7f6984064a2bbc0ddca734112, 6f377238e152421db8c3208d263b935e
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: b4f6368e4f26488c884c6c1e7d034059
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7f2abdc382ee43cfa10dfdac9c3c9155
- **40.80s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:816; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 25 times through 45.6s; refs: a4e9cba63c534b57aac9551bf244fe3c, 6fa269f0f77644428593f87ede84ae8b, ce32cd303a1843f39664f9250eef7f57, +22 trace refs
- **40.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:816; expected_effect="produce the documented effect of ArrowUp"; refs: d964b8b4aac84cde9120f6ae6dd54b38
- **40.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:816; refs: fc7aea622b014e199b83b73edac644e2
- **40.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8013, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_track_id="cpu-provisional:gga-1:blarglike:8013"; player_identity_confidence=0.0; entities=[]; refs: 842819f7ae774d8fa11b697487aa3965
- **41.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:820; state="uncertain"; refs: fc0d295e4cdd483c9e1428102fec40d8
- **41.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:820; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 24 times through 45.6s; refs: af47aef81cd7482daa1a756e192fbc77, 04ef6a1e70b54adaa5c449d321b58fa4, 60d264d544724763b1e6dedd587e64d0, +21 trace refs
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: a4667ea7ffe24f1a8ce6f93e60515732
- **41.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8013, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="cpu-provisional:gga-1:blarglike:8013"; player_identity_confidence=0.0; entities=[]; refs: 2db21603d7e6464ea09b7ee4da856c62
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0b2a542a41474ec1ab7de2904ed3fe47
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: 269fb15822754b4d850c359979fbf4ad
- **41.20s | G2** Entity state changed: resource appeared; state="appeared"; refs: f7c3944a8530486db63ff1c989733f28
- **41.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 67028a2805d4484da1ed4dedaa288aa1
- **41.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:824; state="uncertain"; refs: 80485d24431943fe8e9d4438613d424d
- **41.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:824; refs: ee040bdb72634cd5b9875c74dc0fd86a
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53146f79cde54b268a09f49552fa6483
- **41.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:828; expected_effect="produce the documented effect of ArrowLeft"; repeated 11 times through 45.4s; refs: 8a405cb8eff346728c88ecda68de9226, d71390c41ba84f609c7fef32456673e9, 78ba12683f79410abb5f42efa2e76c8e, +8 trace refs
- **41.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:828; state="uncertain"; refs: 5622b47853d348c99c23ea89c64d6bdb
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 2a63b72784fe4919a28d830ba91589eb
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9f8f1a644c2c46c58b085b271822506a
- **41.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:832; state="uncertain"; refs: cfd9b54081fe41c68c957128943e6f95
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: 497cd7ffb12b479f89775c62aee311f0
- **41.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11525, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:832; player_track_id="cpu-provisional:gga-1:blarglike:11525"; player_identity_confidence=0.0; entities=[]; refs: 473d906c19104f3eb2785851762a87d6
- **41.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:836; state="uncertain"; refs: 5c36a3ee83fe42eb8bf3b1de887ac629
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: 17a61c32d6ef4c47ae7fa9ecb2efb6a9
- **41.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11525, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="cpu-provisional:gga-1:blarglike:11525"; player_identity_confidence=0.0; entities=[]; refs: f66bd85005954700ae3a526aaeb4f3ce
- **42.00s | G2** Entity state changed: resource moved; state="moved"; refs: 346dea4789cb4d2da35179a59cc80742
- **42.00s | G2** Entity state changed: resource moved; state="moved"; refs: 9c49ae6e089044dd9da748777fd0d4ea
- **42.00s | G2** Entity state changed: resource moved; state="moved"; refs: 4ada85e60bb64e7ab8a66bc01322067f
- **42.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:840; state="uncertain"; refs: 2f06df084bb340f1bdc86f757a5dd4ba
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: a13de39d3ae1449ca14c1d104b3fe9cb
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0bdb2cd12741453588bc7f7761331f00
- **42.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:844; state="uncertain"; repeated 17 times through 45.4s; refs: 9f997d2dba20418d84270e206d6b5cda, b1d4964b501041de801bb77454953690, 7d3c2287aeac47d7bb189010ebaa557a, +14 trace refs
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: f0e4b5ba692344d8a8a15c20d26ca7b3
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7720f8018cbc47168e141de264e4b530
- **42.26s | G2** Entity state changed: player moved; state="moved"; refs: cd8fc5871d63411eb31d211f9dd80493
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: 03dd6f6ac2854d36a03364cd8399ece1
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4ed26b69b294be99b016049dbca9e8b
- **42.52s | G2** Entity state changed: resource appeared; state="appeared"; refs: 19a575dce07d44c3aefb684a7c77aa38
- **42.52s | G2** Entity state changed: resource moved; state="moved"; refs: 38de1183c61b4a0e8d20d37645901564
- **42.52s | G2** Entity state changed: resource moved; state="moved"; refs: f5cfc9038b894be0a2e6d652e04177f1
- **42.52s | G2** Entity state changed: resource missing; state="missing"; refs: afc75f7569904ce5b98ea14b95b51e52
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 2bd1ad8f31bb4d38aab3461b24601f72
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c6e42b4376a4f18b62c1818a6685a24
- **42.79s | G2** Entity state changed: player moved; state="moved"; refs: ca320bde9f9d448587e7d32bd3eee2bc
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 20789e1aa6a647dda2cd8095dc3697f5
- **42.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fcc24635d58649be84c06c243f676b20
- **43.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:860; refs: 27deff329f364c21a85e9c8d75dc17f6
- **43.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.8; entities=[]; refs: 75df1db639c04c5db407a3ffb4016f0a
- **43.06s | G2** Entity state changed: resource moved; state="moved"; refs: fb072367b7a548e7a52f2820e349b303
- **43.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:864; refs: 6ecd48f10ba9457a97a14cc44055a819
- **43.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.82, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.82; entities=[]; refs: 78a84833209d4f82a4e793a5737e5f36
- **43.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:868; refs: 5cf81791b401490b97a21c8ce89da4d5
- **43.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:868; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.83; entities=[]; refs: 73bbc507acd64f85b1f0654f0a3807f0
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: a18e0e5056fb44fdbdf83de87155d7ae
- **43.58s | G2** Entity state changed: resource moved; state="moved"; refs: 92ec9db6cc174d86b3aea53ad3b6ec3d
- **43.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:872; refs: a495827393864ec5ac8f44a6613e2c22
- **43.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:872; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.84; entities=[]; refs: 3488335fb05a4be1a3fb9098bc358332
- **43.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:876; refs: deff3ac190cc47ea81ead5f100df132b
- **43.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 0ad70249e1594aedb734593420596df1
- **43.87s | G2** Entity state changed: player moved; state="moved"; refs: 83eaced81281435c8793b3a41ff1bd3f
- **44.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:880; refs: b3d76a0928a946d381a6ffa413c6dc44
- **44.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: f98c07b563874c34830b8058c616c4f2
- **44.14s | G2** Entity state changed: resource moved; state="moved"; refs: 06238627067f4be38414ce4870b0946a
- **44.14s | G2** Entity state changed: resource moved; state="moved"; refs: 2373750a736f4d93ac0a5dbb1111f124
- **44.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:884; refs: 13f72b88fa7848939523ab2359514fcf
- **44.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 138689f870dd47659969330b70ce11b4
- **44.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:888; refs: 02cebbee4f1746eb856c16f1bf97d30a
- **44.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: b5a8c18148a94399a78efe658f66d4ca
- **44.41s | G2** Entity state changed: player moved; state="moved"; refs: 8a7d6b9810714d17af2df5866f3dca6f
- **44.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:892; refs: 66cc7d21d71242788ff3b9e0af3b9601
- **44.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: f2f0be8786164038a0505267aab3d8a9
- **44.68s | G2** Entity state changed: resource moved; state="moved"; refs: 2412b290a9a34194994c21ed83d8829a
- **44.68s | G2** Entity state changed: resource moved; state="moved"; refs: 49512be3f055498780d2427bf2757da9
- **44.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:896; refs: 2ddf9b68bcd040dc9e61ca15f1f76456
- **45.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:900; refs: c99fa530550d490b9de7b1422c5d38fb
- **45.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:900; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 356775709cbe427ea95c0a9f1cb28a92
- **45.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:904; refs: c7c3f8a09a1047b8a9761caeec30f977
- **45.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 4b70c3677c0947abab319e6bfa73484c
- **45.21s | G2** Entity state changed: resource moved; state="moved"; refs: 8deeb6a1054e4e008080be04e181c4f4
- **45.21s | G2** Entity state changed: resource moved; state="moved"; refs: 190d31023cd242c79e6de3591d0c9d72
- **45.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:908; refs: 0303e52dee954195bd34c1dfa792e514
- **45.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 6ecb1e27d2154a19879b8972ce1942a3
- **45.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:912; state="active"; refs: 7539d9cd6e0c4b4582c98a42163cad94
- **45.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:912; repeated 2 times through 47.6s; refs: eac9802a0e7b4690a24917e1f3bf1b98, 49c0c3590c974062b35ab7394c458c96
- **45.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:912; refs: 4071ca82a0b3414ea6cdb69338deabc2
- **45.75s | G2** Entity state changed: resource moved; state="moved"; refs: ce0d56b32f93415f86bba575ee017fe4
- **45.76s | G2** Entity state changed: resource moved; state="moved"; refs: ea775ba388764a269b34d397c11783a8
- **45.76s | G2** Entity state changed: resource moved; state="moved"; refs: 4bfe7a7a039b4d9f98fc66283ee7290d
- **45.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:916; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 46.0s; refs: e9b61d198a8f4baeb070d093ad48d1dd, b8969cf81cfa4b6490989e12f5644cf1
- **45.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:916; expected_effect="produce the documented effect of ArrowLeft"; refs: 358525897e5e41aea25d1be733dcdda8
- **45.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:916; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 47.0s; refs: eb14a12fcdc34a39ba1f95a4deeb53e3, 8f402d3403594c6c802cc48efcf9c283, 7d295137a80f48148d50c2652d9217ac, +4 trace refs
- **45.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:916; refs: b92e67e1d0a44842b35e86815c9762bb
- **46.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: edbabc7603d44138a0a1bf083976ece8
- **46.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:920; refs: b449eb7fb49347f786c45d8f7b632526
- **46.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.85, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.85; entities=[]; refs: 6a5c416bfe2b4b2fa00872541074eb46
- **46.03s | G2** Entity state changed: player moved; state="moved"; refs: a30cf7e59495494fbcaa142eb2c88bcc
- **46.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:924; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:13e79da55d:pink_flower:5", "_entity_type": "pink_flowe; target_id="entity:13e79da55d:pink_flower:5"; visual=unclear; refs: 3b66d6ae0f68434da97c1768a18793b9
- **46.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:924; expected_effect="produce the documented effect of ArrowUp"; refs: 1a1c366508504928b2ac009df1a132b7
- **46.20s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:924; refs: 1d7bd0a6b1064932aa8cf7f5fcf66b92
- **46.32s | G2** Entity state changed: player moved; state="moved"; refs: 24eb60d5c0284b0bbc26d02ff49f1328
- **46.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:928; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d3f4147813b2471994636732e4581eba
- **46.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:928; expected_effect="reduce distance to the tracked target"; refs: fc53394272c348098979975a7d13a6f7
- **46.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:928; refs: 8aaa9cba061a4a7f948f393c2a4b3c65
- **46.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: e550a175ed814ac9a16f038a7bf38cca
- **46.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:932; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: e09c30814a8749df8263801c6970ec8c
- **46.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:932; refs: d3701f13a5da4cf5ac50aefd1a2f37da
- **46.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: cb57228b6df44bbd906a2e380d36879e
- **46.64s | G2** Entity state changed: resource moved; state="moved"; refs: 4fd24be1a8224d45bc36c956985699d6
- **46.64s | G2** Entity state changed: resource moved; state="moved"; refs: 19e13ce50e2e46489708bcba99424ca9
- **46.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:936; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 47.0s; refs: 96f46b3965294627b5b6914499cfe7c6, af956128a5044cb2bc570376c255d457
- **46.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:936; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 47.2s; refs: 748c301ad0e8405d8effa331da5afd76, 3dd6da0797734e4a8956c9815a149147
- **46.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:936; refs: d5165fdac139496c81267107dcc8a705
- **46.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:936; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 65c6ddbd97b2464da101f43d6a91195c
- **46.89s | G2** Entity state changed: player moved; state="moved"; refs: a7153cd305aa4b2bb5e7df487364ad13
- **47.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:940; refs: b4ab75adb25e44e78c03f864f504ab09
- **47.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 384dd0d7b8ed42b4a03f9e2ebde27185
- **47.17s | G2** Entity state changed: resource moved; state="moved"; refs: 4c661b6deb474ef8a8a31964d0a4581d
- **47.17s | G2** Entity state changed: resource moved; state="moved"; refs: da8fa0cfca13420996d5cdf59204fa29
- **47.17s | G2** Entity state changed: resource moved; state="moved"; refs: d2265dc6e46d4308a13c4cf2ec0ee245
- **47.17s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 47.431137962965295s; refs: 0c56d083585c41dcabc3a9882b63f541, 2a4d1a9abf43448092ae71e508608b5d
- **47.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:944; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: bc82bb53a8464c3984e53eb4fd7ec67c
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:944; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 47.6s; refs: ef744281011a4505be77434778dd0580, f3ad3c3795574ef29122ddf9d786d0f6, 2234c575cd1745709b501eb041cda229
- **47.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:944; refs: c082b1bf6b1444598f5507037a982ead
- **47.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:944; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 891b86b171294c7c8a6703d6e6539c5b
- **47.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:948; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:5"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:5"; visual=inappropriate; refs: 92c84db1744045dbb9bca4a5cabe331e
- **47.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:948; expected_effect="follow path:region:primary:general"; refs: bd986dd063904f14bbb65f84e33fc5dd
- **47.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:948; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: be5bd85b92f34d8ca7ba901eac759981
- **47.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:952; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 3ee44e7fb7a34c6cb5e9fb88f3fdabe4
- **47.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:952; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:5"; refs: 04987a0f6d9d4b2ebd3ac03ee7c0efbe
- **47.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:948; refs: 7e6842c7d31b494eba212466fe1c6c52
- **47.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:952; refs: 63012999a751442fb2292c49e513b8c5
- **47.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:952; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.88; entities=[]; refs: e34dd7fd48b24b0d8512652db1086995
- **47.70s | G2** Entity state changed: resource moved; state="moved"; refs: 79c1d589ee0f4e3ca1a26af86811a837
- **47.70s | G2** Entity state changed: resource moved; state="moved"; refs: e12ed8b1a6b6423f9511c10242cd5fcc
- **47.70s | G2** Entity state changed: resource moved; state="moved"; refs: 57016a01c0584c0a86aefa4af2726069
- **47.70s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 47.964516797917895s; refs: b6ae085ff97c4d50b419c7c99c073ae1, e8ec0f0499784577a6baf896372e2f8d
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 48.4s; refs: b1c7833f38c64960af7e592dabf86f1d, c80b2bcecde547bbb1f0034e03238e4a, 41f93faf03fa4ef1a5afc30f11f34ca9, +1 trace refs
- **47.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:956; expected_effect="follow path:region:primary:general"; refs: 904ab1c466d949488f1f2e55c5d22da3
- **47.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:956; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 5 times through 48.6s; refs: 4392fc0232664cb4bd238f62afeae44f, 6d8346e0d38f4f0ab54bb5f653ef1b53, 0dc0fc45715644bdaad2de1e2bfa021e, +2 trace refs
- **47.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:956; refs: 75e00bc892c247448928937c431c3688
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3eb443194664c04a3eaf71cf529461e
- **48.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 7a14c583a08849f987d3387d12bfecd8
- **48.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:960; refs: 5e96dab6751b45e08dd17bf2c017d950
- **48.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.87, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:960; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.87; entities=[]; refs: 6aae1fe850904493b59895632ef87b25
- **48.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowDown"; repeated 2 times through 48.6s; refs: 8ade88a936c048c7a979818453a406fc, 61b76e4726ff4a1986e8aeca86c1116a
- **48.20s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:964; refs: 6af965fba7ab4b8ba35749ce336ed0a6
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c857c6d4a4424dd0978a98d0b3c78047
- **48.24s | G2** Entity state changed: resource moved; state="moved"; refs: ff12350f1cf244878f8b01d7f2524326
- **48.25s | G2** Entity state changed: player moved; state="moved"; refs: 380696b69f8e4549b61dfed182c5aa97
- **48.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:968; refs: 1dd146697f5f4290ad3201ab82b3d593
- **48.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:968; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 53614f7e18ec4b93bb9c94cea501d515
- **48.52s | G2** Entity state changed: resource moved; state="moved"; refs: 73df0f357bed45aaa2f84a38dd6fdede
- **48.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:972; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:13e79da55d:pink_flower:7", "_entity_type": "pink_flowe; target_id="entity:13e79da55d:pink_flower:7"; visual=unclear; refs: 09d4556a5f784a0abfcc15949cc00f7a
- **48.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:972; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 2820b841879f4214af71c4977217fbe5
- **48.79s | G2** Entity state changed: player moved; state="moved"; refs: f9ab7fd5b20546308c98cc90c7e1ebbc
- **48.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 45b886c9b6ea4bb3a62363cd66306b49
- **48.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:976; expected_effect="reduce distance to the tracked target"; refs: fd0df90b7b3d4df7869da7fd572f2e31
- **48.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:976; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 49.0s; refs: 2661cc4cac1542b89bf90a28f7bf237e, b81d1f5cd48a4a05a5a20056eb8ee5fb
- **48.80s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:972; refs: dd3f6f718a9a4c7192f98fc18a842b1f
- **48.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:976; refs: 5623ef35cc35459fb8aca0a67abf3ec6
- **48.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:976; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 1d0dd82989394bbb9621c111c5b4bfb7
- **49.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 67a4ead41ea841b6adfa9fd65fe82087
- **49.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:980; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: d6772322d5b9413098619265636878c0
- **49.00s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:980; refs: dead16e78a404a86add4385d1daa143e
- **49.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:980; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: df637d5396f1484aa7c3b875a5e6bf3b
- **49.05s | G2** Entity state changed: resource moved; state="moved"; refs: 7f99e7422623487980c1ae13005bda75
- **49.05s | G2** Entity state changed: resource moved; state="moved"; refs: 50ea98d964b148b79fc7c143d908bc4a
- **49.05s | G2** Entity state changed: resource moved; state="moved"; refs: 0cdf2bb02d2340d883e7de61cb056cd8
- **49.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:984; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 72ffa83e41c84704a0580dabd871794a
- **49.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:984; expected_effect="produce the documented effect of ArrowUp"; refs: e1628960b60c4352b803fb21059a2ad0
- **49.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:984; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 0e22011a09ba4b9b9cdd52dca4e02215
- **49.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:984; refs: 6ad8a665986b4b7cbb5a70b37b684ec8
- **49.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 71a6d572f0d741db96e079ca8d20ff87
- **49.33s | G2** Entity state changed: player moved; state="moved"; refs: ff9984b5d6144b2993417becd7c809ac
- **49.40s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: fd30a6bc128141ee9a11ffb4d64a7629
- **49.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:988; behavior="follow target:pink flower:primary:entity:13e79da55d:pink flower:6"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:6"; visual=unclear; refs: 69920ea8f09d42dab939a4bd14fa5653
- **49.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:988; expected_effect="follow path:region:primary:general"; refs: 44193fbeb68745ce9328ab50db5349bd
- **49.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:988; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 49.6s; refs: 28c9b4b1279144dfac02f34ac27e7d2d, c383a47f38084cddbd94f741e028369f
- **49.40s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:988; refs: 6f325fcb960f4ae69ab324347a23d2fc
- **49.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: f67b4516bbdd4144a766a16da4624f95
- **49.60s | G2** Entity state changed: resource moved; state="moved"; refs: 43c6bbab478d4a1b82b719a2e48485ca
- **49.60s | G2** Entity state changed: resource moved; state="moved"; refs: ea08318cdf7248369cb0cb387ed9348f
- **49.60s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 56b804b987ec4cafa7f63e333254f7b0
- **49.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:992; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d04754fd0c984b11873679ff440cbe66
- **49.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:992; expected_effect="follow target:pink flower:primary:entity:13e79da55d:pink flower:6"; refs: c87798e63d4340c1903f12c3388c1a07
- **49.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:992; refs: cf93d1d86a9045b2ba7cad92355be99e
- **49.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:992; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: b1b38821b7d14bedbffa967715614bd1
- **49.60s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 49.86541690293234s; refs: 07175978781445cc91bb1e821bab5d0d, 67b214ca87ba48d9bff4bfc50da338ee
- **49.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:996; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 50.0s; refs: 8234122acafd4c7aa58dc557ea75ac14, 393445d998564eb5b14f190733349f48
- **49.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:996; expected_effect="follow path:region:primary:general"; refs: 6357b0d960dd4c9795f34b82319cd04b
- **49.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:996; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 50.0s; refs: 9ff6866fb6d94f1381ae2d11885a5a27, 9588b6ad22aa4c0c897effa13ad4d06d
- **49.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:996; refs: adc3221497b1409997f929b55bfd3ff7
- **49.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: c1471359cdc745eb9edea64bff0d3f17
- **50.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 0be7c256dde34a48a5370157827e298d
- **50.00s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1000; refs: 7829697aafa04382a021834abfb58614
- **50.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1000; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: fb57ccc059bc464a811e969aa8564d2b
- **50.13s | G2** Entity state changed: resource moved; state="moved"; refs: 538dd58852e24befb366419ae9b41eed
- **50.13s | G2** Entity state changed: resource moved; state="moved"; refs: 181821b38d404dd8892249d3d013ff5d
- **50.13s | G2** Entity state changed: resource moved; state="moved"; refs: 9ef190aa30d347aba7645917c405da55
- **50.13s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 50.39240463601891s; refs: 763e12b76f7242fd8784298766d0ff76, 3e1453399a6b4b3f8a0cff794a746885
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: a0b25173ee3345ec9c1905321ea15c80
- **50.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1004; expected_effect="produce the documented effect of ArrowDown"; refs: cde9e362c8cd4249bf74e36607ee8a65
- **50.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1004; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: aec3263850ce47fd80c815af3456d766
- **50.20s | G3** G3 inference context validated at 31% utilization; obs=gga-1:blarglike:1004; refs: 8fc0ad33159d459989622fa3ccb17b14
- **50.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: c0a17395a3c84b45a566abef66d814b3
- **50.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1008; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=inappropriate; refs: 6df6a1e8097d433ba9c3674ead591424
- **50.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowDown"; refs: 5ca2acb7fb8046cbbb9a5fcda95b3309
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=inappropriate; repeated 4 times through 51.0s; refs: 4d4f3ac3f8dd47068bc814c355f6d2f3, 17a56d44508c4218bfb78357dc2d0b7f, 5bc3c55cb6fe47a1ab95cf607581dffd, +1 trace refs
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: 4772ddbbb69d4465a28be33c6a785413
- **50.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: e2c64b73cf344bf380363966512ce355
- **50.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 6f83340f48e74bd4b7f5b62400ae66c7
- **50.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 59e8dab84c7b430dba733ce8cccdb70a
- **50.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1012; refs: fd41c1c67f374e99b7c92add4d004299
- **50.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: bedc7da9cc004e5c9d2cbf3d094e5333
- **50.66s | G2** Entity state changed: resource appeared; state="appeared"; refs: 28d72a6113654c25944ef44b8f5d8fd6
- **50.66s | G2** Entity state changed: resource moved; state="moved"; refs: 06e96abac2464b79bbda8ff8fca72367
- **50.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1016; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 51.0s; refs: 4d3b2020e2a14e4385ffca2f1b912e16, b75e7974892245199d09eb07c87d7105
- **50.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1016; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 51.2s; refs: 53839b154d244497a100809cec409762, 8dd38a509dcc4e989d54164147a06ba1
- **50.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1016; refs: a3a19f5b94914c32987c555e8fac0df9
- **50.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1016; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5065917a87a34817b9ea2dd3640fc377
- **51.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: f6c083056b06400e89a2460b4b20f644
- **51.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1024; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d89c144f030e44f3808b3ebe6f105b66
- **51.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1020; refs: 911cec7420e74e44b7edb9ed80a818be
- **51.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1024; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: da8ac3c9ae2b43cdbbc266754c176e6e
- **51.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1024; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 01c3f2e7cee0405081c8668b7f116651
- **51.20s | G2** Entity state changed: resource missing; state="missing"; refs: 15f79fe598c649319677306e098b4d36
- **51.40s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: b6e10a30695547e8b41f74731a804b86
- **51.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1028; behavior="approach tracked target"; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:13e79da55d:pink_flower:2", "_entity_type": "pink_flowe; target_id="entity:13e79da55d:pink_flower:2"; visual=appropriate; repeated 2 times through 51.6s; refs: 2d2f4d13495840af89ade7ae3c98283d, 9b45b6f0c81a499986b9b6ad1beff821
- **51.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1028; expected_effect="follow path:region:primary:general"; refs: 2396dfc42b6f4a7db53210425a12ef7f
- **51.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1024; refs: 0dc7d8fb96b94425b0044e31a5356a73
- **51.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1028; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=appropriate; repeated 4 times through 52.0s; refs: ff0ddaec4ea14f769638b1c86f5eaf19, bce7d993a12e4c0f9c3565ba3e4c4721, 1b05ff07f05b4dfb8e0afa32cb7dcd9d, +1 trace refs
- **51.40s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1028; refs: 485d7b331e99488ab0622d9d5806c5cd
- **51.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 65565a3372884f3e9be1c3bfa9d9e00a
- **51.60s | G4** Physical input dispatched: ArrowDown; action={"_entity_semantic_role": "resource", "_entity_track_id": "entity:13e79da55d:pink_flower:2", "_entity_type": "pink_flowe; refs: 41f0f26008a6431ea2706e843cbe1908
- **51.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1032; refs: 2381c765f5754fd592277eb3d5d900f4
- **51.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1032; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: e02a9107ef1d4e91a7340536bb55b9de
- **51.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1036; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6af1244c0a904788a9647e7d65068606
- **51.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1036; expected_effect="reduce distance to the tracked target"; refs: 4c658817316a499780515a9be9959426
- **51.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1036; refs: df03149df6d345e284ff9485e6f23a3d
- **51.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: d4f6b491e897412d843b045cdccd708e
- **52.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1040; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6e8cfbd085c746269a8e7bc23f068845
- **52.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 9971e3eabaea4da8ba707a4ebcd35e59
- **52.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1044; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: d27b962819a24db99ea27ada4c9e9c9b
- **52.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1044; expected_effect="produce the documented effect of ArrowDown"; refs: 29148d36797b4b67b9a50efd4abbef94
- **52.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1040; refs: 4868621699974367981d54acf4ecb08c
- **52.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1044; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 52.6s; refs: c86dc2d0700d470b95d7f268d18fc4ef, 8c0e415cf0a042fd8f5d3d8e0d9d3df8, 609a858ee3c04623a9332d4ec78cccbc
- **52.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1044; refs: 7637801eaad64fb796fe0fc84f43e6d5
- **52.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1044; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 5c626a65ab6946b4a025153e6f87ab3d
- **52.40s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: b344a6e8e163429e93a8ca111ace7b43
- **52.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1048; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:6"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:6"; visual=appropriate; refs: 899e0c82c93044b8baf84ea8e4a038fd
- **52.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1048; expected_effect="follow path:region:primary:general"; refs: 648bd954fe9841f0bcf61ea32e1cc5b2
- **52.40s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:1048; refs: c9d91941cd854812ba935d74fe7b5064
- **52.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: a36b4d00807d41788bb61992038a8ec1
- **52.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1052; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 0d541d034b3443269d0c1f1d762684c3
- **52.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1052; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:6"; refs: caa67853b99e4105a27e49369fb66817
- **52.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1052; refs: 1fcf44cc45884cf88fde0a4f10582b49
- **52.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1052; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 18d60ed5f16b4bd38eda64b49ec856c3
- **52.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 53.4s; refs: 9cd3ecba3dd840fca546d81699445c28, b46fd35f1c90455ea68a515712dc3f74, 94c27438078e4b4ba6a5d7629ecb2066, +1 trace refs
- **52.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="follow path:region:primary:general"; refs: 132c6a00ab484d27823484062d535a07
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1056; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 53.4s; refs: 930cbc05ecf74db8becf0119a678d1cd, 7e601cc36dd54f92875d795996b62717, 84630fd4a2c74d05b90cc9c0d168b811, +1 trace refs
- **52.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1056; refs: 8897c86c45dd4b6dbe83fe10429888ec
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: b1acf9cbd9074acfa81dca265a7b51f1
- **53.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 62b173f567b746deb73bedd65b26c892
- **53.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1060; refs: b5a39741f9da44f29968ede51b52f6ab
- **53.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 68c5befc0e7c43a19cfd14280848df72
- **53.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1064; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 53.6s; refs: 49d3f40f4fac4a09803cda510beebfda, 3abde51b5a8e4d12ba70090bca21cdb9
- **53.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1064; refs: 372259d098ea436cae4f749362d5d288
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 047ecc5eb14d46e88037224cfee1dbf2
- **53.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1068; refs: 11ed485e276746549001d47d3d074993
- **53.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: b9a94021ec4e4ce5a619ef4dafe39269
- **53.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1072; behavior="follow target:pink flower:primary:entity:13e79da55d:pink flower:7"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:7"; visual=unclear; refs: 7217d090143c4c95b4d15f9b38af9bc4
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 16dd34d632d14fe2b4b5f5e81bf59262
- **53.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1072; refs: 82b090ee3264451fb443817178de39c8
- **53.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: b9b3b9515faf4eff89f1dc81958b2253
- **53.80s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: c64b513f9d8d48ec81a05d70b1e39a6e
- **53.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1076; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; expected_effect="produce the documented effect of ArrowRight"; visual=inappropriate; refs: 2d8fd388adac48588cb214c27640b74b
- **53.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1076; expected_effect="follow target:pink flower:primary:entity:13e79da55d:pink flower:7"; refs: 6f723ab1783f4528a9a27b7680c768ce
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 0c40de7b24e141c2a32abb4a0b3ae252
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: b26c5468851e4d8e85e656b8088d8bc1
- **53.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 4226f4420e2c44239d1bc9d8bb7fcf5d
- **54.00s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; refs: 86118696a55646f5b33f8ab13de7ecc8
- **54.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 6 times through 55.0s; refs: c9ea0f5df6f54241b3c09bba17a753d8, e2cd788b32b647369266838332d9f921, 48b3fa4cee4049eab885ff30825b7587, +3 trace refs
- **54.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="follow path:region:primary:general"; refs: c22e359a999e4456a93e89d179d709b4
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 55.0s; refs: 0dc34b6a988240f2aeff4bc6fe74752e, 58364ed7f35048afadc158d10520d251, 48dfcc90ebff4376bec245fb8eedab6e, +3 trace refs
- **54.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1080; refs: 583a44d9998a400a9a61e8ff9ce5e691
- **54.04s | G2** Entity state changed: player missing; state="missing"; refs: f993c8b9fde9463c89c7a09dff04d547
- **54.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 32cd0da8c3134890b098108693130ed4
- **54.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1084; refs: 08dd676d1f294058b70055c0dbad76e2
- **54.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1084; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 4247348e55f648c49e20b30396cb1cbd
- **54.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1088; expected_effect="produce the documented effect of ArrowDown"; repeated 3 times through 55.2s; refs: aa5b2349ac574c68a3595fbe77f92d0a, a9f98de3270549d895907f67036c59d6, 98c9dfd900c54984a4a8d96b00efc775
- **54.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1088; refs: b59575c17c074e3195432ee00c580032
- **54.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1088; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: e1476afbe4e841da95b4c94060daa170
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: ec23a26f329b4a6080870993f7591675
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4429952b47f44cae9d3c8f52e4ed73d5
- **54.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1096; refs: 378becad783b4e34a403683fa8f7456b
- **54.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 1a4bdf36875c47df852d689a5367b24d
- **55.00s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1100; refs: a37f96f71a634a2c88e0e40b981d3e3f
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d64c0aab0577464683a91c9d7ebd5ad0
- **55.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1104; behavior="intercept target:pink flower:primary:entity:13e79da55d:pink flower:7"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries, then reach the stairs down before t; target_id="entity:13e79da55d:pink_flower:7"; visual=unclear; refs: 2d23e252b01949f2be051c287fe43f7f
- **55.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:1104; state="success"; refs: efed027bb113439c9976918802d5e4e0
- **55.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1104; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 5270df2b0f7a4a04a53ec98fc105b6cb
- **55.20s | G3** G3 inference context validated at 30% utilization; obs=gga-1:blarglike:1104; refs: 6a257b97075b4388a76985ed559a2e54
- **55.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: b14ad1ac23d9457bb9d7cbf745cf7657
- **55.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 3fdb75d5074d43bea27efbfdfe887241
- **55.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 2a7c98f7152846b6922b3c76bc554cc4
- **55.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="intercept target:pink flower:primary:entity:13e79da55d:pink flower:7"; refs: 0c33988547e64ebcb077a31d87748aa0
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: eb7047498ac841c7b6aa39fe71f2ead3
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1108; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 56.2s; refs: 97f3fae61d0d4e819827a1018bad635b, e9eee52693e245339baa264722c364c5, ed4c457753e14015a92a1d165f660528, +2 trace refs
- **55.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:1108; refs: c2b74917362646a39cc067d3138b619a
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 952853e628a84ab4a1c6d5a39662703a
- **55.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1112; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 3 times through 56.0s; refs: 2a401926bcb74466be7300fbd70d9561, a3f869fe253045628859fe704e288824, 681d70b7b5034d268f7c53cf0f6daa8b
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: 93aa98d560b74152bd37e7e7c86511cb
- **55.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1112; refs: 60e7b4e748ef486cbfab7a798fe1c6cd
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4316b7017e934c68bb949e9c0ce4e7e5
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: ec0d2cc8c1784d95a0a22aac8e25c978
- **55.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1116; refs: c4d219c283f74c559ae457bbf3ea7884
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b4e0eea900644b9934e9bb35217c2a9
- **55.92s | G2** Entity state changed: player appeared; state="appeared"; refs: 3a464b7d1f3849e5b6ba960c18ea686a
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; repeated 2 times through 56.2s; refs: 91ef02fc55bb4300b48ee7f566818008, 756b4ab8075e4bf89dc2413fd66f86cc
- **56.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1120; refs: 5de418e52be945858451bdf244e7b470
- **56.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11712, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="cpu-provisional:gga-1:blarglike:11712"; player_identity_confidence=0.0; entities=[]; refs: bf190ca1d90340f4b792ae117e851abd
- **56.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1124; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 3 times through 56.6s; refs: 112015a354fc46c6b1515b166884bfce, 3a178aa52efa4057b4e40e905387acec, 6a302efddfd145ca9c4403fb80329901
- **56.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1124; expected_effect="produce the documented effect of ArrowDown"; refs: d18defe4140c4e4fb0644b4493c0f3a9
- **56.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1124; refs: 6d3239c8f86a42d7b7881845803cc1c2
- **56.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11712, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="cpu-provisional:gga-1:blarglike:11712"; player_identity_confidence=0.0; entities=[]; refs: 59a2437890dc405e8355948453df9b3c
- **56.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: 7baccc8b49ab42edb47319c181b2319a
- **56.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1128; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 59.8s; refs: fcf84e67f5b24f97913ae45d2e8af25e, 4a608f4eb7d34a2284ddedb160c8e14c, 7b9f084fdee24a2fb7c68f5ed68414d5, +15 trace refs
- **56.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1128; refs: da1b166bf4d4454787db3c98f896b712
- **56.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11712, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="cpu-provisional:gga-1:blarglike:11712"; player_identity_confidence=0.0; entities=[]; refs: 6203162b4e3342489e842ceee7439711
- **56.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: cd9ae1b319b14452b94b74262c8ab485
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; refs: 6ffb808cc78b4355ae3bc8d6610fd116
- **56.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1132; refs: 2eddbdb16b804d1390bfb9c99f95a2c3
- **56.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11712, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="cpu-provisional:gga-1:blarglike:11712"; player_identity_confidence=0.0; entities=[]; refs: 15d7155d7ed14e9aace402a88a29a113
- **56.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 57.8s; refs: ebdf7a7033b9490e82620c5a34ec0293, e8e69af3b0244e45a85f4d7ba6e34aff, a8aad40adcb749d4b211a32c1f81bf50, +3 trace refs
- **56.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1136; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 59.6s; refs: 635c0fa5b9f542c8b2504edd8b431e26, 484aed9a5a1a49d7873bf19fc406ef69, 304ee0cce960482f886f7108f6b3b07f, +5 trace refs
- **56.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1136; state="uncertain"; refs: bc43b9ab53f744c4a93cd786670fe2a0
- **56.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1136; refs: aaac7915920d4471bd4f528a886405d1
- **56.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e29d791aaaeb455ea3ffbcf8dcd422ce
- **57.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1140; state="uncertain"; refs: 887276c1d947421488d5179d00c14f3a
- **57.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1140; refs: ecc869884bed439a971d9e32c414b8e5
- **57.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15955, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1140; player_track_id="cpu-provisional:gga-1:blarglike:15955"; player_identity_confidence=0.0; entities=[]; refs: b86dfba27645412caf87172249ef64f4
- **57.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1144; state="uncertain"; refs: c09ee024f09a4af4adb175c2308b87e7
- **57.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1144; refs: 4c89666bb94a4fadbe072d9e283f3654
- **57.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:15955, identity=0.00, position=unknown, entities=49 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="cpu-provisional:gga-1:blarglike:15955"; player_identity_confidence=0.0; entities=[]; refs: 1d4412b823d4430ab5be77350624b138
- **57.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1148; state="uncertain"; refs: 382c7639d6434e1b8c1afaa01c24ad4d
- **57.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1148; refs: a367b63b19fc4de480c828222b009782
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 10507ad79aee4cba80c3d6f85328b044
- **57.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1152; state="uncertain"; refs: 5db3fabcfc1e431590fe9a327ed52f31
- **57.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1152; refs: a8af8322a4a1401084639dc74c33d3bc
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6f359e2e6f904923b724664a1e345581
- **57.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1156; state="uncertain"; repeated 11 times through 59.8s; refs: df89e654cc514c47a74f9af4d6f41798, 4dd722e26be34717a561346c4837eb7f, 9a23a969f6c04328b115113e806f39d8, +8 trace refs
- **57.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1156; refs: b4e24543132044d69a2182feca6fb8f5
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e5bf7d8f6ee41db9f073f4c5e4625e6
- **58.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 10 times through 59.8s; refs: 93d891640a4f43c9bcc36226b568aa64, 8edbf52adc774b8c9ecfd62cc4501424, 3358ee3878124e479fa7c282ba725a5f, +7 trace refs
- **58.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1160; refs: ab0f466ca35640f9a69cbd53dfdc26c1
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 71ec24786f524aa28255e2868f8d7558
- **58.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1164; refs: 0814cbef17b849c69229f2896f7031fe
- **58.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9aedb78e600c4952882ba652d5911afe
- **58.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1168; refs: 206e51fba7c1499c9a0d016b2df474b0
- **58.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:3, identity=0.81, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:aefade79e4:yellow_robot:3"; player_identity_confidence=0.81; entities=[]; refs: e6993385243542ed8945cdc11f5d6bc4
- **58.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1172; refs: f8a19726b0d1416c87d84149b0b692dd
- **58.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 57bece2fc2a846cfad85321c4e6f6ea6
- **58.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1176; refs: bbca02df39234bff8990e6c516863311
- **58.80s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: 330e4ee0be1d4ba38a0da05edd566cf2
- **59.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1180; refs: 9aa1cce4f4284e9b868236e6a2b0c127
- **59.00s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.86, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.86; entities=[]; refs: bb93101f9e014c5a844e059b548e5ef1
- **59.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1184; refs: d25890f0fb40425ab46e83e0cda8a15b
- **59.20s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:3, identity=0.81, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:aefade79e4:yellow_robot:3"; player_identity_confidence=0.81; entities=[]; refs: e6710c4b34a147a1a6bd853ee1a4ecb3
- **59.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1188; refs: 0c015e60b73c48cfb223524e927fd8b8
- **59.40s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.89; entities=[]; refs: 0f0ba20c3b964b03a7e1f33625e60cf9
- **59.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1192; refs: 3a097a5a0a044814a556b48997ca3686
- **59.60s | G2** Spatial snapshot changed: player=entity:aefade79e4:yellow_robot:2, identity=0.89, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:aefade79e4:yellow_robot:2"; player_identity_confidence=0.89; entities=[]; refs: b262a6d98d7e465bb10eade077c78b55
- **59.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:1196; refs: cda083470c3a478dbc880519645e5f59
- **59.97s | G2** Entity state changed: resource moved; state="moved"; refs: bce2bfc00aeb4bebb28c19362deb0d9c
- **59.97s | G2** Entity state changed: resource appeared; state="appeared"; refs: e92db53d183845b5b021670457c98702
- **59.97s | G2** Entity state changed: resource appeared; state="appeared"; refs: 2f2db99462774d1380b07fc45677ed7c
- **59.97s | G2** Entity state changed: resource missing; state="missing"; refs: be98a567c8474bc48d55e6cc7e61450a
- **59.97s | G2** Entity state changed: resource missing; state="missing"; refs: 45cf149d3f594b1bbe7855ca13538d2e
- **60.54s | G2** Entity state changed: player moved; state="moved"; refs: 9e86b39bbae843d5a7996797aa8f3c00
- **60.81s | G2** Entity state changed: resource moved; state="moved"; refs: 25841f96b4ab44488d8b680011745e51
- **60.81s | G2** Entity state changed: resource moved; state="moved"; refs: 43b0a451ae514a669d5a4a5077c825ed
- **60.81s | G2** Entity state changed: resource moved; state="moved"; refs: e507923a5e644ac28c5d72b1a289044b
- **61.10s | G2** Entity state changed: player moved; state="moved"; refs: 7f3ee869c83e4f3598e11d0d0da1a6eb
- **61.36s | G2** Entity state changed: resource moved; state="moved"; refs: 00abd871a61243bab0bb0e2418d16d85
- **61.36s | G2** Entity state changed: resource moved; state="moved"; refs: f5268d7e374e48a2869053ff109a5c2b
- **61.36s | G2** Entity state changed: resource moved; state="moved"; refs: bbddf0e45c4e44d592a12ad136f810f9
- **61.37s | G2** Entity state changed: player moved; state="moved"; refs: 68e153bd91994437a649e2874ac2b217
- **61.63s | G2** Entity state changed: player moved; state="moved"; refs: 8515a47a97d7413297e6633137e6940b
- **61.90s | G2** Entity state changed: resource moved; state="moved"; refs: edff53e3bf634d9ab59cc17d29bcdd8b
- **61.90s | G2** Entity state changed: resource moved; state="moved"; refs: 35f753c164d940ae832beadef4cc3c45
- **62.18s | G2** Entity state changed: player moved; state="moved"; refs: b5cb0d53fa774bc783879e4230c13cb6
- **62.70s | G2** Entity state changed: player moved; state="moved"; refs: 0bb17486087e4852a28b61a9e470e8cd
- **62.70s | G2** Entity state changed: resource moved; state="moved"; refs: 7dffcab3a1464c8689f3c19515cf2948
- **62.70s | G2** Entity state changed: resource moved; state="moved"; refs: 622fda61f3734ba5be8a3fdeabb7583a
- **62.97s | G2** Entity state changed: resource moved; state="moved"; refs: 90f5bf801d304c9aa7b3d9adba0f4d70
- **62.97s | G2** Entity state changed: resource moved; state="moved"; refs: 5e1d64ae4e7d4af4a8b826313f19b361
- **62.97s | G2** Entity state changed: resource moved; state="moved"; refs: 530f4eb098ca4096975da0613220ddfa
- **63.25s | G2** Entity state changed: player moved; state="moved"; refs: 19f2f0d7d90344deaf4f5e097ae17e02
- **63.51s | G2** Entity state changed: resource moved; state="moved"; refs: d6a77a2905184dbdb4450abb867f1dfa
- **63.51s | G2** Entity state changed: resource moved; state="moved"; refs: a537fa288fc545d1bdd5473b6c1de173
- **63.51s | G2** Entity state changed: resource moved; state="moved"; refs: 46fa474351854c27a00d5d73eb92be4a
- **63.52s | G2** Entity state changed: player moved; state="moved"; refs: d4bb52cd0c394057a23d02236966f600
- **64.07s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0ad5b5049b89490c8b13a05249f2b2ab
- **64.07s | G2** Entity state changed: resource moved; state="moved"; refs: 98ad5db1aa714f3ea17bf8b4313ba191
- **64.07s | G2** Entity state changed: resource moved; state="moved"; refs: 7e9b6835b8fc4f8c918d9b46d2bc6db6
- **64.07s | G2** Entity state changed: resource missing; state="missing"; refs: 865a1245940f4f3f95944aa29c61c370
- **64.63s | G2** Entity state changed: resource moved; state="moved"; refs: 8a6f714b15ca400aaaa69c3a4385e6ea
- **64.63s | G2** Entity state changed: resource moved; state="moved"; refs: 4872514c1bf2451c8b281efa311172c5
- **65.20s | G2** Entity state changed: resource moved; state="moved"; refs: 8fc6e15e9757412081aa1a5631a398ac
- **65.20s | G2** Entity state changed: resource moved; state="moved"; refs: ed57184d17754732922be67eabcf1392
- **65.20s | G2** Entity state changed: resource moved; state="moved"; refs: 9da8067e56f147dd9527ef097eac3089
- **65.48s | G2** Entity state changed: resource moved; state="moved"; refs: dc490dcc2f8649a89d7e9806cd13ebc2
- **66.83s | G2** Entity state changed: resource moved; state="moved"; refs: 037db8a00eda474f86efccddde31a816
- **66.83s | G2** Entity state changed: resource moved; state="moved"; refs: f221580dd9b846849f2c55f47374ec2f
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: bba75e7f4347402c9dbe850d2c2e4bdc
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: 32ef862c11514fda95f86d2eda3229c5
- **67.11s | G2** Entity state changed: resource moved; state="moved"; refs: 85904f7ca16f43168a4a978135b68316
- **67.63s | G2** Entity state changed: resource moved; state="moved"; refs: 5e5f428bd4fc40e6b2c7de065cb3f3d1
- **67.63s | G2** Entity state changed: resource appeared; state="appeared"; refs: 39fad71da6f1437bbd2b1f4d4f77b927
- **67.63s | G2** Entity state changed: resource moved; state="moved"; refs: f47db0fe272d492a943b8749d4958fe3
- **67.63s | G2** Entity state changed: resource moved; state="moved"; refs: cd22194c2c3e4001a4715dcc998a2c2b
- **68.21s | G2** Entity state changed: resource moved; state="moved"; refs: 0ae37bdf586b495ab96d431b53597f01
- **68.21s | G2** Entity state changed: resource moved; state="moved"; refs: 1b994859e4aa4c8b9b10a3b0ec0811bf
- **68.21s | G2** Entity state changed: resource missing; state="missing"; refs: ed3c790110e44560a69f4ee196cc101c
- **68.74s | G2** Entity state changed: resource moved; state="moved"; refs: aee73642d31741809d794b44fa05a1e9
- **68.74s | G2** Entity state changed: resource missing; state="missing"; refs: 15b436a63a1844ea9584983f4fc6674b
- **69.30s | G2** Entity state changed: resource moved; state="moved"; refs: 7d621e451f4b45c790e034284add3847
- **69.30s | G2** Entity state changed: resource moved; state="moved"; refs: 59ea58e2c0e54a3793220179180b3ea3
- **69.84s | G2** Entity state changed: resource moved; state="moved"; refs: aa2c655f7c9a4033a1b261cec0a85ec2
- **69.84s | G2** Entity state changed: resource moved; state="moved"; refs: b12336f133a34b21a58fae616066b163
- **71.21s | G2** Entity state changed: resource moved; state="moved"; refs: 552d000e02374319bda5a597100e2967
- **71.21s | G2** Entity state changed: resource moved; state="moved"; refs: 31e465b3fd8543fe9ac1ee46761a584f
- **72.01s | G2** Entity state changed: resource moved; state="moved"; refs: 2bb10c75590d4c6f993412a983588f1d
- **72.01s | G2** Entity state changed: resource moved; state="moved"; refs: acd0462563644a83b45f7d1fbac0dbc5
- **72.28s | G2** Entity state changed: resource moved; state="moved"; refs: 50bd9f3cde1540deab4b07de65cbbd1e
- **72.28s | G2** Entity state changed: resource moved; state="moved"; refs: 56981a7225544cc59648e61ebe1590e0
- **74.62s | G2** Entity state changed: player missing; state="missing"; refs: 6fad589d3b8e41a39690e59caf8c8a1c
- **76.53s | G2** Entity state changed: player appeared; state="appeared"; refs: fd0b82bcc51b44a78c3b75f7bdf11b6d
- **76.79s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0a375805471245a5bfb9fe5862877299
- **76.79s | G2** Entity state changed: player missing; state="missing"; refs: 793309f8abe14d62b0053b87ded8795a
- **77.06s | G2** Entity state changed: player moved; state="moved"; refs: be43283a1af745138f4948c52d40f355
- **77.33s | G2** Entity state changed: player reacquired; state="reacquired"; refs: f5cf7506cebd45ecbdb5eabd5f71c76e
- **77.33s | G2** Entity state changed: player missing; state="missing"; refs: 764d445a01e947b983a55bb13fc1fe74
- **77.60s | G2** Entity state changed: player moved; state="moved"; refs: 8a473ddaecf74bbf964bb05c71d90a74
- **77.86s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 43d2a447f9f14fdbbc755056b0928312
- **77.86s | G2** Entity state changed: player missing; state="missing"; refs: 6978673396d2428b89cd4ec0d15b22cd
- **79.49s | G4** Inputs released during interruption; refs: 74bbc3db838a41fe950f9112100d38a4

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 9 | 1 | 5 | 0 | 3 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | effective | 0.72 | associated | `899e0c82c93044b8baf84ea8e4a038fd` / `gga-1:blarglike:1048` | Pre/post frames show rightward player movement toward the pink flower on the right. This supports direction choice only; collection is not visible. | 899e0c82c93044b8baf84ea8e4a038fd, 14fc7bdc77dd4ad1a6430f41f3945b95, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001048.jpg, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001052.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001048.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001052.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.82 | associated | `60d3e93a7de24bf492467d4732a944fc` / `gga-1:blarglike:640` | The chosen leftward direction faces a visible wall; the paired frames show no clear movement toward a resource or exit. | 60d3e93a7de24bf492467d4732a944fc, 3ecc64f739d843138527ed69c51f9bc5, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000644.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000640.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000644.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.78 | associated | `731f854476fd4bd391274cc55dae173b` / `gga-1:blarglike:740` | The selected target is visibly below the player; the post-action player position is left of its pre-action position, not closer to the target. | 731f854476fd4bd391274cc55dae173b, 06f714a87e274dd7b80e2878d7ad6cba, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000740.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.73 | associated | `92c84db1744045dbb9bca4a5cabe331e` / `gga-1:blarglike:948` | The selected target is to the right of the player; the paired frames show upward displacement rather than movement toward it. | 92c84db1744045dbb9bca4a5cabe331e, ee725272f12b4c61b84e1af067ebc4e1, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000948.jpg, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000952.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000948.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000952.jpg |
| blarglike | cpu | appropriate | ineffective | 0.67 | associated | `2d2f4d13495840af89ade7ae3c98283d` / `gga-1:blarglike:1028` | The target flower is below the player and the selected approach action is ArrowDown. The paired frames do not show clear approach or collection, so appropriateness reflects direction choice, not effectiveness. | 2d2f4d13495840af89ade7ae3c98283d, 4945e01a899544dc9d70039f5fd9c258, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001028.jpg, data/experiments/V10.2.49/20261209_0735/episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001032.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001028.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001032.jpg |
| blarglike | cpu | inappropriate | inconclusive | 0.6 | unresolved | `2d8fd388adac48588cb214c27640b74b` / `gga-1:blarglike:1076` | The selected rightward movement appears blocked by a wall; the pre-action screenshot displays a wall-collision message, with no clear movement in the post-action frame. | 2d8fd388adac48588cb214c27640b74b, 1639cb9ee2c9425babc4addc3f6ebdb8, observation gga-1:blarglike:1076, observation gga-1:blarglike:1080, execution 8c23eab802f94bad8a81df26d3ba3910, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001080.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001080.jpg |
| blarglike | cpu | unclear | inconclusive | 0.57 | unresolved | `78127a64e2cb47fab7f393193c770927` / `gga-1:blarglike:728` | The screenshots do not make the player's precise location or the intended path to an objective clear enough to judge the leftward movement. | 78127a64e2cb47fab7f393193c770927, 41cd7bd2475a400c946fa08674608001, observation gga-1:blarglike:728, observation gga-1:blarglike:732, execution b88125f3f48f487e839e4cda907df6fe, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000728.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000732.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000728.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000732.jpg |
| blarglike | cpu | unclear | inconclusive | 0.59 | unresolved | `69920ea8f09d42dab939a4bd14fa5653` / `gga-1:blarglike:988` | The apparent player and target positions do not show a clear rightward route or a measurable outcome across the brief interval. | 69920ea8f09d42dab939a4bd14fa5653, observation gga-1:blarglike:988, observation gga-1:blarglike:992, execution 836fcbae3e244710822beea34241627c, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000988.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000992.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000988.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000000992.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.78 | associated | `6df6a1e8097d433ba9c3674ead591424` / `gga-1:blarglike:1008` | The selected upward tap appears blocked by a wall; the pre-action frame reports a wall collision and the post-action frame shows no clear movement. | 6df6a1e8097d433ba9c3674ead591424, 2dacdbd5935644498e3611d6d3cb3130, observation gga-1:blarglike:1008, observation gga-1:blarglike:1012, execution 20dc29a068ea445ab3ddfa3e3609b7ed, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001008.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001012.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001008.jpg, episodes/20261209_0735_r01_01_blarglike_blarglike/screenshots/frame-000001012.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `155.045s`; investigation duration this resume: `98.279s`; cumulative investigation duration: `98.279s`; per-issue limit: `200s`; new calls: `1`; recorded calls: `1`; reused results: `0`; remaining budget: `1246.389s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V102-01 | complete | complete | 98.279 | 200.0 |  |

Codex reported 1 distinct issues and 1 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.
