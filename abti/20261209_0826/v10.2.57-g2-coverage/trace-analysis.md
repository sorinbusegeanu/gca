# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.56", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 94.75605899933726, "source_observations_complete": true, "updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `87f67efc42fe4966b846fd26af5f70f2` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8a96ba0ec7734635a1595fc6a4aa5055` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e37da8ca56a3428fabed8a6a4ec8c1ce` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `8bd0a8fd7b3b4d6da440af3dc6e8a0f4` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `25cff97b5d8b484cbc3611b016e8328a` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `226ac403f3e04a12acb26fb8315c8e7d` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `eb25a6e98e5945df9b7abded6cd7a184` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0e4018c2e344450c8308c08053c008ff` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `cf1eabfd5baa44c887c63cf5fba7a0b2` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4b368a2cd8104fc8ae74a88a72dc6000` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `54f0da16042246b0a19bf5b5b394d09d` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bac781526f0349bc8fe662bda21e5230` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 35, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 50, "motion_identity_observations": 40, "physical_input_events": 271, "semantic_identity_observations": 50, "spatial_updates": 296}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65c0c6f6efde449986b7c04ffb02998c` at `27.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28eadc9f64bb42ac9982157ec21bcd5e` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `18f51907691f4773b6c71b18cf00cf42` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9b78a2a8978e451a82d419dde8d398c6` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7e652bcf76cd46fd904a50e880a04128` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `de8090ed56f94108bd176485f741a80c` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6cd259f15a9149d3996b8e6ae0d56955` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e20f5a93a3814da9b641716a6201d60e` at `31.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `440018487e6442069fa90b841d2e6a62` at `32.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9cb54279b64e49b585e49c395bdf0e4f` at `32.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `29799966644f4cd0a2ae796e8c270007` at `32.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7558f2aac017403f9cbfd59cca1eb1f7` at `32.8s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0826_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.003329633740288568, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.003329633740288568, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.54"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 7440, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [10.489456558017991, 22.615985582000576, 4.7092581239994615, 27.000541556975804]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 5, "rejection_reasons": {"expired": 2, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 2957, "prompt_tokens": 98117, "total_tokens": 101074}}, "bytes_written": 24483812, "dropped": 0, "dropped_essential": 0, "events": 7378, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0002114269882440567, "instrumentation_overhead_s": 1.686877234838903, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 28, "saturation": 0, "serialization_s": 0.24521781026851386, "total_instrumentation_overhead_s": 1.686877234838903, "trace_bytes": 24483812, "trace_writer": {"bytes_written": 24483812, "dropped": 0, "dropped_essential": 0, "events": 7378, "flush_complete": true, "flush_duration_s": 0.0002114269882440567, "instrumentation_overhead_s": 1.686877234838903, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 28, "saturation": 0, "serialization_s": 0.24521781026851386, "total_instrumentation_overhead_s": 1.686877234838903, "trace_bytes": 24483812, "write_errors": 0, "writer_busy_s": 1.7038736917311326, "writer_terminated": true, "written": 7378}, "write_errors": 0, "writer_busy_s": 1.7038736917311326, "writer_terminated": true, "written": 7378}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.075254, "p95_s": 0.0866, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 297, "mean_s": 0.01574587113865234, "p95_s": 0.018782224971801043, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.113282, "p95_s": 0.1291, "threshold_s": 2.0}`

### R-04 — Missed decision boundaries: PASS
Expected: No decision boundaries are missed.
Observed: No missed boundaries recorded.
Value: `{"attributed_boundaries": 0, "attribution": {"count": 0, "samples": []}, "count": 0, "phase_boundary_overlaps": {}}`

### R-05 — Action execution errors and timeouts: PASS
Expected: No action execution errors or decision timeouts occur.
Observed: No action errors or decision timeouts recorded.
Value: `{"result_errors_and_timeouts": 0, "trace_errors": 0}`

### R-06 — Model inference and response parsing failures: PASS
Expected: Model inference and response parsing complete successfully.
Observed: Recorded inference lifecycle completed without failures.
Value: `{"completed_requests": 4, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 5}`

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3222219269955531 s; successful requests 295/295; stage samples 1178.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.29221844719087153, "p95": 0.3222219269955531}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.29221844719087153, "p95": 0.3222219269955531}, "inference_s": {"count": 295, "mean": 0.08612407341331117, "p95": 0.11558702297043055}, "preprocessing_s": {"count": 295, "mean": 0.047148393211349594, "p95": 0.08210199698805809}, "queue_s": {"count": 295, "mean": 0.05189746715467802, "p95": 0.08785912301391363}}, "submitted": 295, "successful": 295}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 1, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 1, "visual_view_counts": {}}`

### R-07 — Request, proposal, macro and controller lifecycle reconciliation: WARNING
Expected: Recorded lifecycle starts resolve to completion, cancellation or explicit rejection.
Observed: Requests or produced proposals lack a matching response or terminal state.
Value: `{"episode_end_grace_s": 2.5, "expected_episode_end_pending": 0, "missing_terminals": {"count": 1, "samples": [{"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "expected": "response or inference terminal", "id": "957073ac81484edba61ff2a9a66134ee"}]}, "proposals": 0, "requests": 5, "responses": 4, "unmatched": 1}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `167efd30dd524c9797f0ff72742dd4a0` at `52.8s`.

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 16.5527215, "p95_s": 27.000542}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 10.786564316949807}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.27272727272727265, "lifecycle_s": 59.4, "observed_s": 16.199999999999996}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 13, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 10.786564316949807}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0826_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 10.514500225079246, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.012856732006184757, "provisional_before_first_decision": true, "request_id": "6ef1f8a5b777428aa40911affd860acf", "stage_timings_s": {"commit_s": 0.009899497032165527, "eligible_wait_s": 0.0010355350095778704, "inference_s": 10.489457, "request_preparation_s": 0.00028021703474223614, "route_to_request_created_s": 0.0006794070359319448, "scheduling_s": 0.011538545950315893, "validation_s": 0.0006359650287777185}, "validated_objective_delay_s": 10.51287668501027}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: PASS
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 165, "association_rate": 0.5212121212121212, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "guidance_event_id": "d41a8569b1da4f53ba7fdb4de676b831", "guidance_request_id": "6ef1f8a5b777428aa40911affd860acf", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "guidance_event_id": "84a7604b428044a6b09abbc30a0895f0", "guidance_request_id": "6ef1f8a5b777428aa40911affd860acf", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "guidance_event_id": "f729cf1b092045d1a6a8548d356f42b0", "guidance_request_id": "6ef1f8a5b777428aa40911affd860acf", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "guidance_event_id": "4875771e6e034cfd9cf283e73347ec6f", "guidance_request_id": "6ef1f8a5b777428aa40911affd860acf", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0826_r01_01_blarglike_blarglike", "guidance_event_id": "ad112b5cbc564d20a2ad16fc6406b905", "guidance_request_id": "6ef1f8a5b777428aa40911affd860acf", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 86, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d41a8569b1da4f53ba7fdb4de676b831` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84a7604b428044a6b09abbc30a0895f0` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f729cf1b092045d1a6a8548d356f42b0` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4875771e6e034cfd9cf283e73347ec6f` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ad112b5cbc564d20a2ad16fc6406b905` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2c981558a4124d118a624bf403ae314c` at `9.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `65c698d17b094272880dc365c9dff885` at `9.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0addf8ed2384ca68ebc2481ebc038bf` at `9.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed48ede6640644df8979c51bdcac5d48` at `10.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7bb9f03f4c724864911a9a6bb867cf0e` at `10.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `728308145eb0449d9f9c9396b2ab99c7` at `10.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `865ddc83a47a416c9f286862db59cb11` at `10.6s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 3/3.
Value: `{"discovery_events": 3, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 477}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 174}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 174, "invalid": 0}`

### V82-05 — Reward attribution: PASS
Expected: Attributed outcomes reference eligible physical executions.
Observed: Attributed reward events reference a physical-dispatch trace record.
Value: `{"attributed": 31, "unmatched": 0}`

### V82-06 — Objective reward learning influence: PASS
Expected: Only sufficiently attributed reward events alter CPU candidate estimates.
Observed: CPU updates require attributed execution, candidate identity and applied learning evidence.
Value: `{"invalid": 0, "learning_updates": 31}`

### V82-07 — Objective reward duplicate prevention: PASS
Expected: Each reward event produces at most one learning update.
Observed: Each reward event is applied no more than once.
Value: `{"duplicate_updates": 0, "learning_updates": 31}`

### V82-08 — Evaluator isolation: PASS
Expected: Reward inputs and events do not contain evaluator-side score data.
Observed: Reward pipeline payloads are checked for evaluator-only fields.
Value: `{"leaks": 0, "reward_records": 685}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 143, "pairs": 0, "reward_events": 73, "score_samples": 61, "uncertain_measurements": 67}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 29, "events": 394, "malformed": 0, "scene_transitions": 0, "trial_events": 363}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 297 | 219.952 | 0.00983018498132413 / 0.012434720061719418 | 297 / 0 | 267 / 30 | 0 | 0 | 267 / 0 | 271 | 0.23573851793947737 / 0.26248567702714354 | 2 | 0 (0.0%) / 222 (74.75%) / 0 (0.0%) / 75 (25.25%) |
| Tactical LLM | 295 | 218.471 | 0.135826837154642 / 0.19414874794892967 | 295 / 0 | 1 / 292 | 38 | 0 | 0 / 0 | 1 | 0.23188608302734792 / 0.23188608302734792 | 2 | 0 (0.0%) / 36 (12.29%) / 0 (0.0%) / 257 (87.71%) |
| Strategic LLM | 5 | 3.703 | 16.20381075 / 27.000542 | 3 / 1 | 2 / 0 | 0 | 0 | 1 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 271}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 297 | 0.00983018498132413 / 0.012434720061719418 | 297 / 0 | 267 / 30 | 267 / 0 | 271 | 0 (0.0%) | 222 (74.75%) | 0 (0.0%) | 75 (25.25%) |
| Tactical LLM | 295 | 0.135826837154642 / 0.19414874794892967 | 295 / 0 | 1 / 292 | 0 / 0 | 1 | 0 (0.0%) | 36 (12.29%) | 0 (0.0%) | 257 (87.71%) |
| Strategic LLM | 5 | 16.20381075 / 27.000542 | 3 / 1 | 2 / 0 | 1 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 222/297 | 74.7% | no attributable action-effect or objective-progress evidence (75) |
| Tactical LLM | 36/293 | 12.3% | no attributable action-effect or objective-progress evidence (254); recommendation rejected without an execution outcome (3) |
| Strategic LLM | 1/5 | 20.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 147 | 145 / 1 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 2 | 140 | 140 | 0.0 | 2 |
| 60.0–81.0177503589075 | 0 | 0 / 1 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `4cb5f34d9cec4d9487dac3c14cbb105c` |
| 1.2 | 0 | 0 | 0.0 | 0 | `673604cad6294eb48cc362974f27c453` |
| 2.2 | 1 | 1 | 0.0 | 1 | `cd30c4bd47e34a11a2e571ca5cad58a4` |
| 3.2 | 1 | 1 | 0.0 | 0 | `fb8c97db9c0e49338e9f4d6ee08beb9f` |
| 4.2 | 1 | 1 | 0.0 | 0 | `bf41bed9e13d44b18d5475da3bb54200` |
| 5.2 | 1 | 1 | 0.0 | 0 | `bd8eca786ccb4ab493045fe1170eaecb` |
| 6.2 | 1 | 1 | 0.0 | 0 | `a3d8bef07d8741e1a8358fee96072a15` |
| 7.2 | 1 | 1 | 0.0 | 0 | `64655b49f00343c08385ecfb90bad582` |
| 8.2 | 1 | 1 | 0.0 | 0 | `ff818f8415024d13bc16add86a91d4a3` |
| 9.2 | 1 | 1 | 0.0 | 0 | `f25e98b062d0461ebf08a57c33beb70d` |
| 10.2 | 1 | 1 | 0.0 | 0 | `cf317cfd7bc34f8ab06371b265530e6a` |
| 11.2 | 1 | 1 | 0.0 | 0 | `240ebf8e8d064eeebaa7661e8fca653a` |
| 12.2 | 1 | 1 | 0.0 | 0 | `60f5d8785d7a426b8c13f84744ec5535` |
| 13.2 | 1 | 1 | 0.0 | 0 | `be6f611cd0284d05a686a5cd68d12cc6` |
| 14.2 | 0 | 1 | 0.0 | -1 | `5c59e9d0cbc8493683cacda3878953d5` |
| 15.2 | 1 | 1 | 0.0 | 1 | `fb6ae110532742a1b7116b08dc51f6f4` |
| 16.2 | 1 | 1 | 0.0 | 0 | `0f9175c86be5422587f169c4c6d4d644` |
| 17.2 | 1 | 1 | 0.0 | 0 | `de6eb0c61e3a4514aaa8451a6dc2d633` |
| 18.2 | 1 | 1 | 0.0 | 0 | `c977cf287cda49df899ddc6286c84d12` |
| 19.2 | 1 | 1 | 0.0 | 0 | `a69e00c554f64540a7e47907ec10f24e` |
| 20.2 | 1 | 1 | 0.0 | 0 | `eb005ebd8001448693707d1427997c75` |
| 21.2 | 1 | 1 | 0.0 | 0 | `1b044b6c2dd94623a5ef072238c590e4` |
| 22.2 | 1 | 1 | 0.0 | 0 | `2cc9b1aa3f12412c98c5f2fc1f194bb6` |
| 23.2 | 1 | 1 | 0.0 | 0 | `c43fde436a4b49ed9176dcb62f4243f9` |
| 24.2 | 1 | 1 | 0.0 | 0 | `52e3012da93e4b6f8e8f35f0adf6484f` |
| 25.2 | 1 | 1 | 0.0 | 0 | `5525eb408a214f00b44eeb5522ee66ff` |
| 26.4 | 0 | 1 | 0.0 | -1 | `b5ed567e448d47598762615c8657a540` |
| 27.4 | 0 | 1 | 0.0 | 0 | `dc798b475c954f55b39badf8da4b32ba` |
| 28.4 | 1 | 1 | 0.0 | 1 | `1f23839b1bf44118877478f7212ece22` |
| 29.4 | 1 | 1 | 0.0 | 0 | `7aa9ad2d67eb4e09a9efd0e0ad0016f1` |
| 30.4 | 1 | 1 | 0.0 | 0 | `72c8b982856543e2913a0f3c3cab38b1` |
| 31.4 | 1 | 1 | 0.0 | 0 | `6c6d0888dcd942dd9313a9ecc3751129` |
| 32.4 | 1 | 1 | 0.0 | 0 | `a07f0e170b154da79a36c34dced895b5` |
| 33.4 | 1 | 1 | 0.0 | 0 | `3e0506f72af8478eb2e9536c048364b9` |
| 34.4 | 1 | 1 | 0.0 | 0 | `92fba0336ec44c0ab45a7366e7e08b94` |
| 35.4 | 1 | 1 | 0.0 | 0 | `7d530c1bb90e44de817c58f531352f2f` |
| 36.4 | 1 | 1 | 0.0 | 0 | `6cc4245b3a504169ad0eb5cd53c9b191` |
| 37.4 | 1 | 1 | 0.0 | 0 | `2837d8280cb34abcb2534db6b2e6020f` |
| 38.4 | 1 | 1 | 0.0 | 0 | `12837d866cd84db4a7ceb164d2315081` |
| 39.4 | 0 | 1 | 0.0 | -1 | `3ca309069f084b64a04e8ffdf3c7bdf4` |
| 40.4 | 1 | 1 | 0.0 | 1 | `c42741fddd5041c49ecfb415b26bd3c4` |
| 41.4 | 1 | 1 | 0.0 | 0 | `5b72c2b49cc64fe8a8bc048822f9be18` |
| 42.4 | 1 | 1 | 0.0 | 0 | `7157453ce8634ac1ae6b0fda93c7cf0a` |
| 43.4 | 1 | 1 | 0.0 | 0 | `80354bd1ebc640069a9481d8f7039805` |
| 44.4 | 1 | 1 | 0.0 | 0 | `402a7f165a6248cdafd8aef3136a139d` |
| 45.4 | 2 | 2 | 0.0011098779134295228 | 1 | `6e6532ea3b364e40a01c0c0e089a367d` |
| 46.4 | 2 | 2 | 0.0011098779134295228 | 0 | `dc6b1f91b1f149dcba9f3632873ae8b1` |
| 47.4 | 2 | 2 | 0.0011098779134295228 | 0 | `fcba4b6105cd4d8584febb74475acf59` |
| 48.4 | 2 | 2 | 0.0011098779134295228 | 0 | `415cdf4aefd641e2b04a02f2e3ea59b6` |
| 49.4 | 4 | 4 | 0.003329633740288568 | 2 | `4154bedd55454d28a4170565513b6f37` |
| 50.4 | 4 | 4 | 0.003329633740288568 | 0 | `a4d52c8a08a84bc79572152a0e41dd89` |
| 51.4 | 4 | 4 | 0.003329633740288568 | 0 | `1df8ef5f526d4f808ed14d31549ede71` |
| 52.4 | 4 | 4 | 0.003329633740288568 | 0 | `9bc93e92fe064e079f005ea439ea4610` |
| 53.4 | 4 | 4 | 0.003329633740288568 | 0 | `a0d6ec771dc94d53893d6393fddca2f2` |
| 54.4 | 0 | 4 | 0.003329633740288568 | -4 | `62a23acbc58b4558bd4f68ac3c7663f4` |
| 55.4 | 0 | 4 | 0.003329633740288568 | 0 | `7f0083539b474088b2fbe62033c8b36d` |
| 56.4 | 1 | 4 | 0.003329633740288568 | 1 | `95c0ef1d61d24520a6720500dbdaab0d` |
| 57.4 | 1 | 4 | 0.003329633740288568 | 0 | `d5cde3358bd648bebbdace1f9de76c7d` |
| 58.4 | 1 | 4 | 0.003329633740288568 | 0 | `ed43b81e531e46d2ab9fa2d73219e2da` |
| 59.4 | 1 | 4 | 0.003329633740288568 | 0 | `0abffa8282cd455e82f41aef1d14f57c` |
| 60.0 | 1 | 4 | 0.003329633740288568 | 0 | `2514d4f61ad249b4981d35bfade2f89c` |

### Representative erroneous and ineffective decisions

| Component | Quality | Confidence | Reason | Observation | Candidate / trial | Supporting events |
|---|---|---:|---|---|---|---|
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:32` / `6a07ea7b9c7c489fb5d5e0eff465ac62` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:fb6313a736b2453bae3502c7cdd85283, learning.objective_reward:88669b13fbce4a1a8f19987284dfb456, learning.objective_reward:b400c57db95c494fa7bbdfcb8c9f89ea, learning.objective_reward:ddf57d08fd6d49c5b9470ce87fafed21, learning.objective_reward:2a37c7fc504a48b69613dce516fcd397, learning.objective_reward:8f765d44f1934fb69259886dd223ac0d, learning.objective_reward:ae104d415b1d45308477c78959e24015, learning.objective_reward:8321819a9d214d85bd0efc3862da8158, learning.objective_reward:8ce0fb9b215a4badaf2c0f5ae86c0c74, learning.objective_reward:3080291f35314f09ade3570638797685, learning.objective_reward:6daf0573d050432ab807e115591b669f, action.effect_observed:b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:36` / `b0236fcceab04b2ab3499265c0088151` | `action:0d44223ff9a2d01f` / `None` | learning.objective_reward:fb6313a736b2453bae3502c7cdd85283, learning.objective_reward:88669b13fbce4a1a8f19987284dfb456, learning.objective_reward:b400c57db95c494fa7bbdfcb8c9f89ea, learning.objective_reward:ddf57d08fd6d49c5b9470ce87fafed21, learning.objective_reward:2a37c7fc504a48b69613dce516fcd397, learning.objective_reward:8f765d44f1934fb69259886dd223ac0d, learning.objective_reward:ae104d415b1d45308477c78959e24015, learning.objective_reward:8321819a9d214d85bd0efc3862da8158, learning.objective_reward:8ce0fb9b215a4badaf2c0f5ae86c0c74, learning.objective_reward:3080291f35314f09ade3570638797685, learning.objective_reward:6daf0573d050432ab807e115591b669f, action.effect_observed:b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:48` / `cf1d360f835a4a609c62c18735a27001` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:8ed309ae98ed497e91b81ec14cfd219e, learning.objective_reward:6a50850ba8b44283928e3019ff80b49f, learning.objective_reward:8d63fa8c5c1e48789d260af918356749, learning.objective_reward:87577b848b774be79ea30803e1d25505, learning.objective_reward:b2427757289741be862a65a1047d7d9a, learning.objective_reward:013457baac6f47959aa361cfd071275c, learning.objective_reward:32077c82e3fa4b7fb18a8832bfe148fb, learning.objective_reward:ebe65e3255ec42de849665b7ee5ba19d, learning.objective_reward:e32e6f3248644988b84a9429eb812f4d, learning.objective_reward:537153a14f8544d3ac1024ac38a5f17a, learning.objective_reward:f1acf5afd24c41b58c0e45c6f6e92964, learning.objective_reward:9af38624252b4228b6d9cc5455c549bf, learning.objective_reward:26f0c63b7daa467ea45bee34ba04ce78, learning.objective_reward:64f99571ee0d4ae2adf3515001c729c4, learning.objective_reward:035bbd7d82fd4252b4b16fe97eaae00f, learning.objective_reward:7bb41d0306e44086ae853cc9347ecad2, action.effect_observed:b3b63feaa9b348daaa584ac9bfa9d37a:action-effect:0, action.effect_observed:7fcdc9da3c4d414199c1142ab7c304be:action-effect:0, action.effect_observed:67d19acdb94c4ec585d4a96e8f936f3f:action-effect:0, action.effect_observed:53b0196a8803422d99294bd6918e4d1e:action-effect:0, action.effect_observed:b37fa78f49e543aead1ce217b7fcabf2:action-effect:0, action.effect_observed:21c0900ab361499982b18a9fd4eff51c:action-effect:0, action.effect_observed:e820c43e0e754b9b9788a3c3bfe7ab35:action-effect:0, action.effect_observed:6f99edbd6f25427b8b48e1d723219b41:action-effect:0, action.effect_observed:08ae38f3fd1f412d9988992da1013c60:action-effect:0, action.effect_observed:711b6d09c9c5468fad0fc7831c94eab2:action-effect:0, action.effect_observed:41b649e038774480aa7803de73258cc7:action-effect:0, action.effect_observed:9744b0f0220144de80d44b60115c13fe:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:52` / `95ee718940824f849269fe5a69577a87` | `action:2ddac5e22c8f2383` / `None` | learning.objective_reward:8ed309ae98ed497e91b81ec14cfd219e, learning.objective_reward:6a50850ba8b44283928e3019ff80b49f, learning.objective_reward:8d63fa8c5c1e48789d260af918356749, learning.objective_reward:87577b848b774be79ea30803e1d25505, learning.objective_reward:b2427757289741be862a65a1047d7d9a, learning.objective_reward:013457baac6f47959aa361cfd071275c, learning.objective_reward:32077c82e3fa4b7fb18a8832bfe148fb, learning.objective_reward:ebe65e3255ec42de849665b7ee5ba19d, learning.objective_reward:e32e6f3248644988b84a9429eb812f4d, learning.objective_reward:537153a14f8544d3ac1024ac38a5f17a, learning.objective_reward:f1acf5afd24c41b58c0e45c6f6e92964, learning.objective_reward:9af38624252b4228b6d9cc5455c549bf, learning.objective_reward:26f0c63b7daa467ea45bee34ba04ce78, learning.objective_reward:64f99571ee0d4ae2adf3515001c729c4, learning.objective_reward:035bbd7d82fd4252b4b16fe97eaae00f, learning.objective_reward:7bb41d0306e44086ae853cc9347ecad2, action.effect_observed:b3b63feaa9b348daaa584ac9bfa9d37a:action-effect:0, action.effect_observed:7fcdc9da3c4d414199c1142ab7c304be:action-effect:0, action.effect_observed:67d19acdb94c4ec585d4a96e8f936f3f:action-effect:0, action.effect_observed:53b0196a8803422d99294bd6918e4d1e:action-effect:0, action.effect_observed:b37fa78f49e543aead1ce217b7fcabf2:action-effect:0, action.effect_observed:21c0900ab361499982b18a9fd4eff51c:action-effect:0, action.effect_observed:e820c43e0e754b9b9788a3c3bfe7ab35:action-effect:0, action.effect_observed:6f99edbd6f25427b8b48e1d723219b41:action-effect:0, action.effect_observed:08ae38f3fd1f412d9988992da1013c60:action-effect:0, action.effect_observed:711b6d09c9c5468fad0fc7831c94eab2:action-effect:0, action.effect_observed:41b649e038774480aa7803de73258cc7:action-effect:0, action.effect_observed:9744b0f0220144de80d44b60115c13fe:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:56` / `b3b63feaa9b348daaa584ac9bfa9d37a` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:60` / `59db6d8800044ded801a01022aaf2ce3` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:64` / `3bd4c30768004ee4912791277e2c2075` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:68` / `bc933dee459a4654a6fc4b10ac412ca5` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:72` / `2e586c98020a4563b50f5e5daf968713` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:76` / `fe901939a333486897c35b1538f980e2` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:80` / `e251db765cf14f4c8cdb988075c9205d` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |
| CPU | ineffective | N/A | negative objective reward is explicitly attributed | `gga-1:blarglike:84` / `0fcf330e1b9d4386a65140bc2d0a12a9` | `action:79f5e0b637a7b713` / `None` | learning.objective_reward:bb4cc362572d42229b499edaaea1619d, learning.objective_reward:a9c78e83c23e4305897ffe78605f1995, learning.objective_reward:c1ae69db17ee4da697321f5b9659697b, learning.objective_reward:a441e88d53ff462d9d13bc933a9cda52, action.effect_observed:9e2444ff6e6549b795dbcde84529c6ca:action-effect:0, action.effect_observed:046d28623969408d919608caa9cdb4b6:action-effect:0, action.effect_observed:d80d6d34b0a1420f9cca70aa72ca8448:action-effect:0 |

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 1c97e1253c6045a7a93b59181b44e7e5, 999ac411c34b400cb362c390541a46f7, b3edcc1df12540049e727a4e1968b5b2, ca6cfa0940d0423ea2da525068295357, 7e0e78668b394791874098f5a54a33aa / action:2ddac5e22c8f2383 | 3a1db50fa7fd4d2b8aea75226a9fab5e, 2e5f47357afb4c828b0334d3feddf481, 9467d5db7cce4d008475099fd13f4b67, 47f1cac911434198b117d94bfd6f0f8e, de252ed318704936b5deb1caa6eb4ca9, fdadc83dfb45458b9264ad9da5de5a75, 7ca338c4614e45e192964c08ae4e87b7, a0370438637545809f93da87b9e94507, 20e3c0da8f534630b5fb48b80bb811e5 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `bf043eb5eaf941a8b9fdee1b92a3d1af` / `gga-1:blarglike:76` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `728d72f3afa047cd869bf60049435c59` / `gga-1:blarglike:328` | 4cf906ff7f604c84b272dacf1aafdcb0, e97347c278594d3689a3ba885d0b07cb |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `f9f95e4fec2b471d91a92b72754b7718` / `gga-1:blarglike:460` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `a55ced97bda44a33916c701ccd28cb0d` / `gga-1:blarglike:464` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `f5d606d5e5ca4cafb15fef2f50934b21` / `gga-1:blarglike:468` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `a3a311ccdc9c49c2bfa92c2c1bc05647` / `gga-1:blarglike:472` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `424e486bb5ed4e42973c9a63e604dcbc` / `gga-1:blarglike:476` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `30ab62e57877486093f8b955190bd3ce` / `gga-1:blarglike:480` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `e37be45852a04fa29fec9faf0eb3d044` / `gga-1:blarglike:484` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `d464e32536014628b61dd95522d7ca9b` / `gga-1:blarglike:488` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `a0a6955917df443cba2cd2c89dc8f368` / `gga-1:blarglike:492` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |
| Tactical LLM | ineffective | 0.35 | negative objective reward is explicitly attributed | `173de9e5ac734f9581147eeba78bebd3` / `gga-1:blarglike:496` | fb6313a736b2453bae3502c7cdd85283, 88669b13fbce4a1a8f19987284dfb456, b400c57db95c494fa7bbdfcb8c9f89ea, ddf57d08fd6d49c5b9470ce87fafed21, 2a37c7fc504a48b69613dce516fcd397, 8f765d44f1934fb69259886dd223ac0d, ae104d415b1d45308477c78959e24015, 8321819a9d214d85bd0efc3862da8158, 8ce0fb9b215a4badaf2c0f5ae86c0c74, 3080291f35314f09ade3570638797685, 6daf0573d050432ab807e115591b669f, b0236fcceab04b2ab3499265c0088151:action-effect:0 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | d5691123569b45838487dab0a0a437b5 |
| learning_failures | 143 | trace_explicit_signal | 927d1e6ac7134962becdcaa1b45ef81b, 93c7a242eea641f591cb48bae939f665, 5d8727494d614252b32c4328fdcd2a0e, 3299402cf5204a9e98c5d535402d348e, 5cc421b64b7e42ba9f733771c032b0a3, c5ca6c853591412f9d9832ecbfba6940, e9813387da3d461681d375bb41db7618, cdea2cb59b8e419b932cd35f14bf1de4 |
| objective_misalignment | 1 | trace_explicit_signal | d5691123569b45838487dab0a0a437b5 |

### Component failure categories

- **CPU:** ineffective_decision=222, insufficient_outcome_evidence=75
- **Tactical LLM:** ineffective_decision=36, insufficient_outcome_evidence=257
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 10 | 9 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, registered_indicators_healthy=1 | 410 / 477 | 219 | 149 / 21 | 13 | 39 | 31 / 174 | 31 | complete | no_compatible_confirmed_baseline=21, repeat_observation_required=42, value_returned_within_tolerance=21, unchanged_within_tolerance=219, lifecycle_epoch_or_applicability_changed=26, lifecycle_state_not_applicable:success=63, lifecycle_epoch_changed=13, lifecycle_state_not_applicable:uncertain=201, change_met_confidence_or_repeat_threshold=107, extraction unavailable or outside expected range=134, lifecycle_state_not_applicable:failure=28 | d8461795188744039a4a68c906e1b89d, 9e3b8cbb313c4d32bbc345b656b19b4f, 085866b8f3ba44eeb651b55b00b23a59, fdfbfa0af3cf4bf780c00b5862ee8f8c, b769bfeef71740dda23f8a75e5cae89d, 3c55cf4e809f42deae27a8516ecae832, 85fac33f4665434c88ab79b6f9c523d0, badcac4b623d4713bc6faef143d68c0b |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 186 | 6 | 81 | available (116) | no_positive_active_gameplay_evidence=111, two_frame_activity_or_title_transition_confirmation_not_reached=111, no_confirmed_post_dispatch_gameplay_input_interval=104, feature_frame_not_fresh_valid_or_same_episode_scene=85, current_terminal_loading_or_overlay_evidence_blocks_active=17 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 17 | 4 | 4 | 10 | 0 | 3 / 65 | 11 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=6; assessment_returned_unclear=2; not_sampled_within_assessment_budget=54.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0826_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 913d313f328b49799ef2f290d3d73046
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: df109feff7ed4c96a7052b71015fcb31, 0dc10f592a784c9698fb7aee7e0ce657, 3506656c13514e4eb49954ab400d0b95, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: e28cfc13eef640a6aa930d48cbd7d6b8
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 52.8s; refs: d8461795188744039a4a68c906e1b89d, b769bfeef71740dda23f8a75e5cae89d, 9f51fd36271844f8bad73237bb7cd006, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: a20fdf73a8c246999d3573180c37e156
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 87f67efc42fe4966b846fd26af5f70f2
- **0.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 39d4b95589a841529b84b6bacf505fe9
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 943da5420f4945ee979899e1714b5ba2
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 4 times through 1.2s; refs: 325d9be68cc047b28ee8c38ae2f2b6c5, c5fa3fda76b248638250fec355268e4f, a661011399cc45ae8ac4a2e4cc08913a, +1 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 10752d52085248188bab197fa0c7409c, aea6bceb5ee840dc84010b00727ca299, 81824982654a443f8026d6847cdfe93d, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8a96ba0ec7734635a1595fc6a4aa5055
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e37da8ca56a3428fabed8a6a4ec8c1ce
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: ef21807c70ff430abe28725693b156a5
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: bb4ead5866994a78b985f5e0742cf771
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8bd0a8fd7b3b4d6da440af3dc6e8a0f4
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 4af1f3178aff44ef980e251f6d24e637
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 404de1216dc746d8ac1f6fffba06f750
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25cff97b5d8b484cbc3611b016e8328a
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: cb27360b29a840c7b2fe358135ff7306
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 09078852672643c3b53fe53ff5b40bf0
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 226ac403f3e04a12acb26fb8315c8e7d
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: b01e9c21ab104393bca7bbc8ffd60fec
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 6a07ea7b9c7c489fb5d5e0eff465ac62, b0236fcceab04b2ab3499265c0088151
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 7449a40eaf044ecb82ce3e1a48db5f78
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb25a6e98e5945df9b7abded6cd7a184
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 8fb2f16369134da0b8accd65723c8caa
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 3d5c242ea6d5460391843ede0944add2
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 7ea51d54abd34c1c8c10619752fd0095
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0e4018c2e344450c8308c08053c008ff
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: d951d52f68064bdc8cd7bde46e77a8c1, 454dff58f1304fa7b0faf63620464fe0
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 4038574edd8e4dde956afe5b693fa876
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 03a37d4ca0ee46f68312f02fe2f2ffde, a72f35156a9b4a2c92a826f7b539677b, f2e43b4cf73443d9b31eaa9db802cf45, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 2d67d0fc6d6f48188f311de4ec94e85a, 296ba88ef92d419c93657b3f0da05919
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 8f866b10a82742099bbc371905ded4c6
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: cf1eabfd5baa44c887c63cf5fba7a0b2
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ba2c8881a2a642f4a8a610faf5652d94
- **2.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:44; refs: 471d1dfb7b104e65b55c867f3279c3ac
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.27, position=unknown, entities=4 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.27; entities=[]; refs: 4b368a2cd8104fc8ae74a88a72dc6000
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: efa4c38e3bdb4dc382daa444cef8ec08, 0988d81c00f74baeacc9886ff6c3f98a
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: cbc8345e216145088f69fd2fd3a4e23c
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: cf1d360f835a4a609c62c18735a27001, 95ee718940824f849269fe5a69577a87
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: eade5eee7cec48899ac6f6f2da9eb04c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: 54f0da16042246b0a19bf5b5b394d09d
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e2f2fb6d56694f8d980662233e18cf72
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 9145b4531d574ec09ed11eed02f25e5e
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:464, identity=0.44, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:464"; player_identity_confidence=0.44; entities=[]; refs: bac781526f0349bc8fe662bda21e5230
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: 86f0b25a82b54aeb8f21dc33539a04c7, 1d3904cec6954cd1a31309e63bb046a9
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: c77c6273dc6149f399bc805f38e88c58
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 9eb8a5db662641e9af7b747bd8348f61
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: b3b63feaa9b348daaa584ac9bfa9d37a, 59db6d8800044ded801a01022aaf2ce3, 3bd4c30768004ee4912791277e2c2075, +23 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: d9d6064e822f4b6ebc4c05864458089f
- **2.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4ee00a09f85840de8b002f2f5bb3fcbf
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: dcb921a98458483692686ce017cffd5d
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 15 times through 5.8s; refs: e468f9403f914ec6bee190678523a7b0, ae8dc79878044b809ccc2c6877c933cf, 8f4ea049cf434535b8adf44042c782a8, +12 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 79f7dc67f4c34819a4134afea8ddd202
- **3.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a7b2225f140148819191757a7e008efc
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 24 times through 7.8s; refs: 431ef3f48d64474dbbb05a5c1c257219, 735cf594224d48ea9b452345cbbd862e, 9246702523cb42f5a73e1ed379f553cf, +21 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 7.6s; refs: c6b965f3ebbb4d51818c572a989d0401, 0acc554d519d4b0fa66e60cf816d1aaf, 5a04bb8b2ebd4089a3828a2b64dcd19e, +9 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: d132960b421e47e596560ec534f4aa47
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.32, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.32; entities=[]; refs: 2245a0e081114096b2ffa6af134d85c0
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 9820b619a9bc45c3857aea7f42b791e4
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.32, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.32; entities=[]; refs: f727e1bcccbc4874afdbe4a9afe761ae
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: ab6f58f3d20242b68d6bb51fce0bbc31
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: ac1022dccb6040b39f442de8f959fbdf
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: 6a96a6ca6c0d4e00a11b839cfb214039
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:780, identity=0.48, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:780"; player_identity_confidence=0.48; entities=[]; refs: 3753d574948e4680968c71a6ea2fac53
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: b7cbdd8b7380463f97b18c4852165cd7
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 8980630ba4a840b98e0a003bb9187365
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: d1742e16aaeb4ecaad0f32dd8cae8cee
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7a6605be84594f14823280cb7f9f15e7
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 85bc3b24a0b140c1b95bcdf17a5acd7b
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 801a0f890676413c82e4d2a4d3677883
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 488f12745ffd4f4b82abf6000e78a6da
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 6546c4784c594c5ba22f94070c55d69e
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: c0790d521d4040228da06ca01da1e944
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 08f3e54b00ed45758e88eeb6c782a66e
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: b7cfba8980b440e78e0a5d3cbe963787
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 18ed0e65327044d9aaa4a303cfba7226
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 047b71d41be94998ad05fcc19c3ff73d
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 61187fe4042d4b7cb34a81048e3db339
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: c052015f48b741f1bec49324785ab674
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 9ee181e923aa4d4daefbf9ad06ac88b5
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: ba52ea239a6f43d09ead36ea8e27a5c8
- **6.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:120; state="active"; refs: 1ab981e98d204e68b275c193566a9db3
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 82f939a0a576443bad674854b03fc5cc
- **6.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: bce70c7971e3469aba679fd91509b8ac
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 3cad22bb274c41569fb484e436ef72db
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 8d0222c2884f4324b947d65f5ee7688c
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 14a6c4157b97480dbe84d459e0e04abc
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: d00b044fe12f4cc18c21d2f07cb9f1d7
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 3f7bbc103a9245ea965cea885f043b97
- **7.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 843373c01a8541d9a275307496bb9c59
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: 6a051da5c5e94471a40d36a499c71d5c
- **7.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 43faf5bad7f142d69ef7e260d97f7514
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 1c13ad01c5fb4dcb929aeb26f3b7ba5e
- **7.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: e5b527f3e5004836823d49963d61eaa6
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 1b6080cb7a5d457aa41276c178a984f4
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.6s; refs: 8c730e97a6624e8e9022b9e0d03ea4ab, c209d307eef943b68dc4f1cad2bd9c11
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 194d06d0686e4a87a111350d690d0d40
- **7.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: deb56abf260347ca822ea0a8f5ab14fe
- **8.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:160; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 13.2s; refs: a78ddf482aa142c28e81615525c4a491, 21878246351b4f4da89b0fd38fe61634, 65f276cc15ab4654b96a682f2a15a5f8, +24 trace refs
- **8.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:160; expected_effect="produce the documented effect of ArrowUp"; refs: 18861f2dd0de43fb99776f5893a871f8
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 13.2s; refs: 52f266ec0a694b0a98385e8ae81b2fbb, 49b317c0989b4063a5b45df896427b8e, edffb3e91539488a9de783713402863f, +24 trace refs
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: f2c2fc50e0494a0ab11b2d3123f9c9a8
- **8.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 2f18ae393153413eab07d92379cdcf98
- **8.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 5b66946bdb3b416c8d89d27979026a93
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 15d568e0691b4f5297333bad7587a1e1
- **8.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: eb6a17aa169d490fb04890d2884136e1
- **8.40s | G1/G3** Objective refined: unavailable; obs=gga-1:blarglike:168; reason="verified_lifecycle_transition_completed_entry_objective"; refs: 177333ec5e864748a1ba73f86f9fcfe3
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowLeft"; refs: 21d9639fa7d4456cbba25a4998973456
- **8.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:168; refs: ea13de4a999a4b9e89b5ef6f16ea039d
- **8.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: befe24178fd846d7acc5200a7e34dcfd
- **8.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:168; valid=true; value=123; refs: 3c55cf4e809f42deae27a8516ecae832
- **8.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:172; expected_effect="produce the documented effect of ArrowLeft"; repeated 24 times through 13.2s; refs: 00830af3168448769c018813de531244, 6aa115ae8f004308980e1ddc99b0808a, 854b2c8d27244b619a0f1bb4dfeda2be, +21 trace refs
- **8.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:172; refs: be39f42a0a70468a8a30abdad26d094d
- **8.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: c647646f02154dc4a545038745652f3a
- **8.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:172; valid=true; value=125; refs: 91c9d8e6b479487e8c2b8e1f09d33c37
- **8.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:176; refs: 23641b192dcf4ba5aa0cc300401cd742
- **8.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 6da57dfe1cdd4967ad22bc83e4cfbc8a
- **9.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:176; valid=true; value=123; repeated 4 times through 9.6s; refs: 5cc0510bf9024496947d5dbebbd73661, 2bb431ac43b94b8fa8f68c470340b0f9, db525362def84dcd8dc5ef66a770ac26, +1 trace refs
- **9.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:180; refs: 429517185eae49c2bfa1c1abfeab4402
- **9.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 84f83872f87a4ad2a9d4f608e13f1887
- **9.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:184; refs: bab8f2283f97420289ce38742d8c0e00
- **9.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: e0fc5a5717a3474cb6dda80f09f9e859
- **9.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:188; refs: 3c2d7664bf0141148b779c59a9504cad
- **9.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:192; refs: f65e221d5ef34f63b63590073f102844
- **9.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:192; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: c3762a4bd1ae4706ae1a50317ecc7260
- **9.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:192; valid=true; value=125; refs: 380f6252c30c4da1865391adda86d20e
- **9.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:196; refs: 0cac3d40150243348a6149996bc05283
- **9.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:196; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 0b0f0781a645479395b7e523f87b759a
- **10.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:196; valid=true; value=123; repeated 7 times through 11.2s; refs: 8952d6bae6d14f79a142b143c7fc5e6d, 2d784028284844c0a1faaf84421170f0, 02ab98163ea149849a5e0784da0764c3, +4 trace refs
- **10.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:200; refs: 8d9d04aab82d470db431f5e6fe968a6b
- **10.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:200; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7b2a1ea435354fbd826df0e3a68bdc75
- **10.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:204; refs: ba2e3fd57e914b6c9a0d23d681194381
- **10.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:204; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: fe1fb2b43857493e8e272d5738ce9137
- **10.26s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 259 times through 80.32390770397615s; refs: 1bf8c82afca04becbd627e5d875f21de, 09eac06da0eb4696a44a1d0ed2da9c3f, 5b0bd8d800534bcdbf8b991ae7e08b6b, +256 trace refs
- **10.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:208; refs: ca520198faa24f4ebb2fe2492652e7f9
- **10.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:208; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: cecf8378301b4d38bee1482f657a467f
- **10.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:212; refs: d1472d1864ec4fff9afe0fd15d3a0246
- **10.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:212; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: e8f7dadeedd6499e948d689a71a07893
- **10.79s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied; obs=gga-1:blarglike:8; reason="The documented run objective remains primary; the immediate state is the title screen, so beginning play is the next ob; refs: 5efc3166e5cd49749f8a704b2b46dfc4
- **10.79s | G1** Objective validated: Traverse the dungeon, collecting nutrients from flowers and batteries, and reach the stairs down before the battery runs out; score is floor number multiplied by nutrients gathered; obs=gga-1:blarglike:8; refs: a22fc4e77e7a483f98ae7a3085a1837d
- **10.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:216; refs: 8421b08d2f7444129a7257eba983888b
- **10.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: ebf47fb53aeb43b9920c405d895719cb
- **11.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:220; refs: 57f13e54de724a06bdbc9191866daf82
- **11.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:224; refs: 5540d28176b245eaa6e02d75b977666e
- **11.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: fe83398da4b4447fae47b666cbb35faa
- **11.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:224; valid=true; value=121; refs: 05ddf0a7b18a43d7b85697ba5b84b426
- **11.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:228; refs: 8ddd596e5d454d34a06f5cec9f5646cb
- **11.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:228; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: b3e8bed2178344bd82112a7b8554e781
- **11.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:228; valid=true; value=123; repeated 2 times through 11.8s; refs: 4d5f4ffc72f64e5da35cc35747db4b8d, 43e0cfa890d44b799c42ded584059037
- **11.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:232; refs: ea626d4c591f41bc9393310ed29ab97c
- **11.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:236; refs: 884724caab474d2289b7758a9bf1e2d7
- **11.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 6b7f8092bea94b69b63159048335de86
- **12.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:236; valid=true; value=121; refs: 1453921cbddd4718a8094295fafb66bd
- **12.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:240; refs: bd27b2ecedde48a28729b8dae8c4d15e
- **12.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 7111a29845914e3a84bf1d2130133204
- **12.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:240; valid=true; value=123; repeated 10 times through 18.6s; refs: b4b319a5fc5142ff94f3b33178d196d9, 84f977fdaa094758ba6222f70f800e92, a23b7d2a310b4c9598d5ec0bc78d2ac5, +7 trace refs
- **12.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:244; refs: 821abe0945e84db794c4459629f86aae
- **12.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:244; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 51216d1d69884bbb8b1353a9a619d779
- **12.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:248; refs: 5df4b3a8c457481bb5e46bf864c3f076
- **12.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 2256720ffeb04cebbc890ea3c141afd4
- **12.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:252; refs: 7dc29dff10a64066ae90634ed50a4525
- **12.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:256; refs: 228a080fed514537a2f800713393aa14
- **12.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 784a2a536709481d9459a4523be9273d
- **13.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:260; refs: 43a53a4c54f440caa34c3160619fe254
- **13.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 0d7915cf30c9475c9abd92d75f7640b0
- **13.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:264; refs: 422493b542aa474686a76323fc5ea304
- **13.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:264; refs: 1da924aaa3374f99bd28941b0dcfd238
- **13.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:268; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 14 times through 16.0s; refs: 95f185bc49344f9f9396f20f01188166, 9c1ff46e6cc540558f9edfd58832e6bf, d8c9e3741c8f489b930ea75a0e1576d7, +11 trace refs
- **13.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:268; expected_effect="produce the documented effect of ArrowLeft"; refs: 30389e53b4464d979a9590c18fcc1b14
- **13.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:268; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: f494cb61246a4b6ab6bd764c5e5f2243
- **13.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:268; refs: 1ed7769707b1485388b24070484a3891
- **13.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 941ed99307854c8fa161d44c46b70b2f
- **13.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: d003e50604614d1f8fb6b9f3656ff0ad
- **13.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:272; expected_effect="produce the documented effect of ArrowRight"; repeated 14 times through 16.2s; refs: 04f7aa6026d246d880f708970e11c946, 0509ea792fb047e8aa4faa64a13b6793, 53efc5f0d7a643d7a131c7c3c3bbf6c2, +11 trace refs
- **13.60s | G2** Lifecycle active->success; obs=gga-1:blarglike:272; state="success"; refs: 863dc3ff96094eea96796ce50221b786
- **13.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:272; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: d9b4651cbb684380aace6533d2a8ce12
- **13.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:272; refs: 6e6a83ee524045f99e88d65435e280f2
- **13.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 4aa1b1ff36d745ada4f3904a38f2ed21
- **13.80s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 158d4dc511bc4d6bbab5a05bf4625dce
- **13.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:276; reason="lifecycle_epoch_or_applicability_changed"; refs: 05deb202a7d0497dadef04436b86231f
- **13.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:276; reason="lifecycle_state_not_applicable:success"; refs: afab7d1dd7734a3f9dd4db37e5b556b6
- **13.80s | G2** Lifecycle success; obs=gga-1:blarglike:276; state="success"; refs: 27a7064a21ac434c90384cb3e1bbff6e
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 14.6s; refs: df22a495a44945248d082eb488e1b9ee, a046b3a0a28f405c8466a2f8994289dc, 2f10484f18f74e7ca684797edd65d4d2, +2 trace refs
- **13.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:276; refs: ca1b1bb9c9da4db687641ccaa0aafb7d
- **14.00s | G2** Lifecycle success; obs=gga-1:blarglike:280; state="success"; refs: 49627e51136d4108a12f91f03848ade9
- **14.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:280; refs: b2f0bfb027e84116965703cea5c5755b
- **14.20s | G2** Lifecycle success; obs=gga-1:blarglike:284; state="success"; refs: 3cc2bca596354fd49553264d7a76c2bd
- **14.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:284; refs: a31577dceba14359a82d73e5d6c38808
- **14.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 4030216edae4453a8eca9e6f1c2d342d
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 62b21169115b478d829be79776be2f56
- **14.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:288; refs: 9839b32bc94d4fdaa9d1f4d0312f089e
- **14.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:288; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 556c225998224ad0b2a86dad0da82905
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 9e8b07e851d047749d2e4c8a6839a349
- **14.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:292; refs: 33857e1a4eaa479eba578ef7f96aad92
- **14.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:494, identity=0.02, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_track_id="cpu-provisional:gga-1:blarglike:494"; player_identity_confidence=0.02; entities=[]; refs: 5e2623b43440405d841fb6dc1eafb561
- **14.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: f31329a67cb440d295ac0e5be1648ad1
- **14.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:296; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 7 times through 16.0s; refs: fed9ff97f6cd4ca1ac0eeed0bafdc792, 7fcdc9da3c4d414199c1142ab7c304be, 67d19acdb94c4ec585d4a96e8f936f3f, +4 trace refs
- **14.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:296; refs: 49746336005c4a6aa4af753c943bc548
- **14.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 2965130099ca4fee86250df2ade266ad
- **15.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 3ac64111994e4d128735dfab51cb4311
- **15.00s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:300; reason="lifecycle_state_not_applicable:uncertain"; refs: fed603b94d7f45ffb9cd43a74bc5e273
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; refs: 762686937db843acb548cd32335818ad
- **15.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:300; refs: 66d256076adc41fe9d14534e069ca6f7
- **15.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:510, identity=0.16, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:300; player_track_id="cpu-provisional:gga-1:blarglike:510"; player_identity_confidence=0.16; entities=[]; refs: 10ad1c58e5b44d34a8c63ddd569e1dec
- **15.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:304; state="uncertain"; refs: 81a9a7d9533e4275b019b8bbfbde2598
- **15.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:304; refs: 97d653804b6444869c5a5493753599bb
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af230077d53f47fba9c0b038a6518050
- **15.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 5dc432b0b8df476bbc1a1ce6ce3e2734
- **15.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:308; refs: 582b7ad7cc584d80840718bd4537abde
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 2d9c06ad351246e2a72d5e211cd04f8c
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 2bae16fe800d4216bf96da27ac7e6134
- **15.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:312; refs: e6ca9ac9e2414337863771d9b0b7eec0
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: f3ccbfe52df642ac8dc13dc2bfc67d1b
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 5271e9fd4be34ffb9a3c1748b63cf90b
- **15.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:316; refs: b7b20e03b52d4adf99e05fd77c7a1d75
- **15.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4253, identity=0.44, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_track_id="cpu-provisional:gga-1:blarglike:4253"; player_identity_confidence=0.44; entities=[]; refs: 4fc89c4a8fbf45d7a4ebb5e6534682c0
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; repeated 10 times through 17.8s; refs: 7d5644a5112e441f8ba1ba9ba34d8a92, 4209cb92b6e947ebb19550ef9686bb60, 81406b2f773a44ac984df541eb5d7283, +7 trace refs
- **16.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:320; refs: 936a9306f05741d18600ac0fefd35b6a
- **16.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4302, identity=0.23, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_track_id="cpu-provisional:gga-1:blarglike:4302"; player_identity_confidence=0.23; entities=[]; refs: addac081605b4c248cacc34e832659d8
- **16.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:324; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: ea8a3bec5e3f4996a66ac40157bb544c
- **16.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:324; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 21.6s; refs: 2d792899b2824d758e1003a780afcfa8, 1efca6b9ff28403aa7a6aef75738639c, e6bf4762730947c9b0293497422f43d6, +25 trace refs
- **16.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:324; refs: b58d5a7b0d644acfb2eb7e766ce2cd1b
- **16.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4364, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_track_id="cpu-provisional:gga-1:blarglike:4364"; player_identity_confidence=0.0; entities=[]; refs: 760fac03450f41a18ec328d6883b2f86
- **16.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 9624c7e42315450890aa6fc68b6ab90b
- **16.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:328; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 541ca7d4d5c14f30983ebe88055f2824
- **16.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:328; expected_effect="produce the documented effect of ArrowDown"; repeated 27 times through 21.6s; refs: afb79a7262fe4dc9805c45d6571305f9, 5089b586dce74e7ead8bf205f7cc08ba, ef44100db4b84d868132583de1aebac6, +24 trace refs
- **16.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:328; refs: 1eb5f72263284e87817b64546885ccfa
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4379, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4379"; player_identity_confidence=0.58; entities=[]; refs: f45f63af195442fa9841db5f83a69bbf
- **16.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:332; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 26 times through 21.6s; refs: c1cba35d7006447c8c0f165839876a1f, 6fa1d1fb9a1340428a0658b77617876f, f1f2c5d595fc433081e4cf301c4fbf68, +23 trace refs
- **16.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:332; refs: 8b05a981831746ab9df9de1d28498b0e
- **16.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4432, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_track_id="cpu-provisional:gga-1:blarglike:4432"; player_identity_confidence=0.57; entities=[]; refs: 6ee2aaacb3564b1889544f759c2376a8
- **16.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:336; refs: 6003f864cc5947729278c9ae36fb0b46
- **16.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4509, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_track_id="cpu-provisional:gga-1:blarglike:4509"; player_identity_confidence=0.19; entities=[]; refs: 3d4b7324175949a7bc577ea16b889dfc
- **17.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:340; refs: c068ca2482154daebaa4c049bc9304f9
- **17.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4564, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_track_id="cpu-provisional:gga-1:blarglike:4564"; player_identity_confidence=0.19; entities=[]; refs: c0005d2fccbf4a98a9874504f42a52f6
- **17.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:344; refs: 0ef2481c2455422b9fc7598dade69f3d
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4564, identity=0.19, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4564"; player_identity_confidence=0.19; entities=[]; refs: d0f566ec2ddf4b2db4febff800180be0
- **17.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:348; refs: 23cb50db5aaf41f19ce03b99c9971679
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 90b8ce1220114f109b97a66cac89841d
- **17.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:352; refs: ddbd775ab6f14a12b5f71234f47c3dfe
- **17.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 09277e210b0a42fd863d597bb35c0bee
- **17.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:356; refs: 9d5f09fc7c4f4c4b85ee49babb4a1043
- **17.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e664390758ce40c6a000add1fd6dc704
- **18.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:360; state="active"; refs: 761e9acd98704f97bfbf9e8818530093
- **18.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:360; refs: bf03fac905014160a4678d0d08544aab
- **18.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:364; refs: 0c55ed1575ee460b8982372e48f3598b
- **18.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:368; refs: 1203fb636fe44193a22cb5b747288dd4
- **18.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af889d6ae4224c958df7e8f74f4b6e0e
- **18.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:372; refs: 7e9057dc5b1c4bb8b887ce7ad2a4418f
- **18.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:372; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e500447e5a7744f9b3a5323b1731fcc8
- **18.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:372; valid=true; value=125; repeated 2 times through 19.0s; refs: a7b7e044877c4d37bc166913f081a59b, 35a22fd3459743c49fbc9f5d40a677e1
- **18.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:376; refs: 60f6da79b795479a9da10d23a0fb53d4
- **18.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:376; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 68cd53500b214458b604b0dc632bb329
- **19.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:376; reward=0.0544; refs: 927d1e6ac7134962becdcaa1b45ef81b
- **19.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:380; refs: 4625a097d474420e919e2de89529fe0f
- **19.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a7ef6d421fd94013b934123cb8375465
- **19.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:380; valid=true; value=123; refs: 78e788a7eff248d88d75f69cf683d5e2
- **19.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:384; refs: 3996543970db43d6a99dd8e3d4053de3
- **19.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:384; valid=true; value=122; refs: e8ae07ab52dc41cdb7dda0e602167e45
- **19.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:388; refs: 38fa08fdc5284c46b37b03199dcad36e
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e022a4289fe04fa8805a4d71f940ed41
- **19.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:388; valid=true; value=123; repeated 4 times through 20.2s; refs: a023128a1a944f4e94229a30f57d5a54, 17d62bfcfcd14e4285bcc9a51a6cb816, 00eb2a4d08c5456ab6d501dcd0223411, +1 trace refs
- **19.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:392; refs: 890ebddec1314ff4b6d8e8205085b2be
- **19.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:392; reward=-0.0544; refs: 93c7a242eea641f591cb48bae939f665
- **19.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:396; repeated 5 times through 58.8s; refs: 03986a4edd4144458df8e419e9233c24, ee1afcdc4ea445d29b65fe127f727878, 20398a364fb343ae89924f3e4ba5fe0d, +2 trace refs
- **19.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:396; refs: f74d28add5374f97906e32a45769cc00
- **20.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:400; refs: a79baec162db488aaa845f1d697894d7
- **20.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:404; refs: 86c02b7b7ad34aeb805f88531bdf8903
- **20.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:404; valid=true; value=125; refs: 5951ae097b7a4180a8f84fc848b6e954
- **20.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:408; refs: 0a55c54e65c245f2bf1753a949fc8426
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f20bc7dca5d74cb0a5db810df42af06e
- **20.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:408; valid=true; value=123; repeated 5 times through 21.4s; refs: 8f7366ba71f44609910eda007a61f8e1, 3a988188f2ef44e28f3eb23453a7ab57, 62d1092f0ae64f31a327bf3bd25f7e84, +2 trace refs
- **20.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:412; refs: 4285ff49469546a18d78b90e221e71f0
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f89e4d9b930649568cb40d204e222434
- **20.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:416; refs: e4f8170ddf974549b53fd7ae8ec198dc
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e01d88b999e547c598b51062abebfe1b
- **20.96s | G3** Tactical recommendation selected; obs=gga-1:blarglike:324; changed_cpu_decision=false; visual=unclear; refs: 5d3d547c78c74291ab4c4ff805ec3311
- **21.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:420; refs: 19b6c885911f492b94e9ca563d6a3f85
- **21.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:424; refs: 2812f06bda2843dfa6854348d3901cc8
- **21.22s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:328; repeated 113 times through 80.32864719792269s; refs: 269b9bdffb8a4fb18c8be1de5982d5d8, 8300897828294c1e9636886de2059995, 6db02dbe9e2f49b9977f08748a6c1a41, +110 trace refs
- **21.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:428; refs: 61efd92810414c1683741f014f68a924
- **21.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b3bdec7230d5485d9590cf445e582bb9
- **21.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:428; valid=true; value=125; refs: d614c506f7cc4b0fa6afb57f9dfe5903
- **21.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:432; repeated 2 times through 23.4s; refs: d6d84be978254bfb9de941da9fa4227b, 2c6d74821be74dc490e02ebab02efeab
- **21.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:432; refs: 4d139223e11d4225ba5080d15c0269b9
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 63b23f7cf5b14a3cba28a7f0b90e1c7f
- **21.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:432; valid=true; value=123; refs: 305e5c5a63ab4b198ee5a4f577508f0f
- **21.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:436; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 22.8s; refs: ed9e2d3d435c49b49b5bdebb1d530c0a, 2813d3c559364ea895f6859b7beccadb, 7fc224241daf4d0b9b6a05dfdfbf26f4, +3 trace refs
- **21.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:436; expected_effect="produce the documented effect of ArrowDown"; refs: 3db6db05d9ad42aab270c571e55a6b75
- **21.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:436; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 20 times through 25.6s; refs: 2210f97dc1954fb5bfe69a562b934362, 30d285a10622498c97aa2b7d5f06c19f, dc99110150db4bacbfa4e8532119f66b, +17 trace refs
- **21.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:436; refs: 180e0a3277b04a3fa8e550b3797bca93
- **22.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: f72d8258532c4bfd8d9c8e2672632451
- **22.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:436; valid=true; value=125; refs: 753f68a7eccb4473becd0cb825d8d280
- **22.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:440; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 23.0s; refs: 2e3d79680f584b1ca90fb8ca80e1530c, 799c41d41617446ab3af72acac08526e, 7e9137d390694e5dba434de97da99545, +3 trace refs
- **22.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:440; refs: e2173d332a85412f9fb03ff8f700dbfa
- **22.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:440; valid=true; value=123; repeated 4 times through 22.8s; refs: eb9b907466a84dc6b663558fa9a38254, 7b0206daea6540ee9650769ebb17760a, 3bd538e854fc4405b28fe7113ddc87d6, +1 trace refs
- **22.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:444; refs: 21db7dc117cf474791115d2c36850e8a
- **22.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:448; refs: ff139dd489f642509d0444a303b20554
- **22.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:448; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f6cf7ad10eb4c5591cf4260de94c0f5
- **22.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:452; refs: df4b3a3566cc4b07bf6fb5f7e0172acd
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c032f95e92fd416584d6cc75c474ccea
- **22.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:456; refs: 66b205a1fce64cffaa57938068a05c14
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ed0cfdd9114465abab286a4688895a2
- **23.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:456; valid=true; value=125; refs: 9713fbcb03e94f38bf6290279dd4a68d
- **23.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:460; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 31f5ad4cca73488fb7e86ab4d9e959b9
- **23.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:460; refs: c5249a7bc6884db3b0c436b1586ba2db
- **23.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f5585611e0b1435cb39c28232498bf4a
- **23.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:460; valid=true; value=123; repeated 7 times through 24.4s; refs: 84550f4a2d6d43f8a4055e773279e56a, 9bfbd9f866b7460f8285a32500ba4146, b22d28ab068a448b8644f2cd6d7b2e91, +4 trace refs
- **23.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:464; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 23.4s; refs: fd38a49c6f7d4f789ec5cbc927a29881, 8b82fa801d4843e2bec725aa943cf5db
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: 76283a29347840728e433df67114c14c
- **23.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:464; refs: 386f754ce7f94a47b062d61346002a69
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1b3929b15394102809a15eabb78a33c
- **23.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:468; refs: 2f5f34ce5b2c4c88a7e3f6837151e9b9
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b60044947a6245b88d97d1d08c92e809
- **23.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:472; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 25.0s; refs: 4fb11c8a028a4493a0853a57771e595b, 767cca0bc6d6417782b2332eb1f341c1, 43012682b735453f9a9ddac209b0eeae, +5 trace refs
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 7 times through 26.2s; refs: ffacb275a26e4b52a6d110859c403432, 7934300d87214af599e7ff6bcef6a5bd, c358f1be28df468f8f886cdee8605965, +4 trace refs
- **23.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:472; refs: e4321162d6e74cd5abcb1ec20cc3ecaf
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 246f10cd60404a2ebb5c113b6da79e5f
- **23.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:476; refs: f71270d0a95341bb96843b639ae1267a
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bdb834e7d5db412593c4a489ac6cd111
- **24.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:480; refs: 4772a96a2c9c44d3964901532863a0e8
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8e6f3c16ed1840b89245db5b553a4b97
- **24.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:484; refs: 2c82ff2adf0546498f0c40936d3455d3
- **24.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:488; refs: 49c1de82629f4a71b0222726cd48b901
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c88be969c3b44d258b8674810151985a
- **24.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:488; valid=true; value=121; refs: 4d6fd452af774a419de2f2cf52ebd19b
- **24.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:492; refs: 6aea90c9fe12484cb44041121daac595
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ddc4c469b3443fc8dabbf99c2410d20
- **24.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:492; valid=true; value=123; repeated 2 times through 25.0s; refs: 15ee2c0339af41c2ac5e83cd6b22c18a, 499f0a0781144ebfa3f0b77e671544b8
- **24.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:496; refs: 38b85d87f00c49319298794e77d920fb
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c42d395903346e196747732039078a3
- **25.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:500; refs: dabc354bf6894fff952bf605d66e7f9f
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 79de8c88dee04677bf7d02d78fbfe902
- **25.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:500; valid=true; value=121; refs: 72b3271821f54a8186de2fbbd26756ca
- **25.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:504; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 25.4s; refs: fa24128cd0ac47b38b5feda96dc1ceb1, 63ff8207e826499abbe0f694b7060691
- **25.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:504; refs: 73f9d000a8d7431a8e168a91f3d43d40
- **25.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 73d94ad71339437ea8d3fab5e85e9bb0
- **25.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:504; valid=true; value=123; repeated 3 times through 26.0s; refs: 4841e0652d794c2fa399fb558b185f9f, 8a8e1aee643d4d7b82655d4ede5efb4b, 1a754664cc9543258f2b4c096afd443d
- **25.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:508; refs: 89322e3009774b52974e7687ec31b4b5
- **25.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 883d5679560748a3b79de9b28f7aedb4
- **25.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 26.0s; refs: 601680d4ff5b4b078f1d229d81124959, 9f3743fc0dda491c86993a21b3ab4c2e
- **25.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:512; refs: fe417d36cf3841e68bc4ff470336a60f
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0f68001e2adf4554aee43d58c79503e1
- **26.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:512; valid=true; value=0.0; refs: cfb96121b79a4086941eff22e86f8644
- **26.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:512; valid=true; value=1.0; refs: 3396eeef06974c74ad6d3d64fbfc90f2
- **26.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:512; valid=true; value=1.0; refs: d0ef858543924da09cbfc11d5f5eedc5
- **26.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:520; state="success"; refs: 333a59627ce947cab92eec2669c24887
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 09810b6e29f64b1e9a0abd398768c6fb
- **26.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:520; refs: 73593c000b9e4415936a0b822a554524
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2aae4656fdac44ad966b2ce193847a64
- **26.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 31712291b6b44e7ba8a1156ba4d50918
- **26.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:524; reason="lifecycle_epoch_or_applicability_changed"; refs: 4c3e1f1ee69f4fdda03d01998a46f8a7
- **26.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:524; reason="lifecycle_epoch_or_applicability_changed"; refs: a728b0dd79b34ad385d98cde468735e8
- **26.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:524; reason="lifecycle_epoch_or_applicability_changed"; refs: 04bb75ca90884a2e9930f31ff1d3cd64
- **26.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:524; reason="lifecycle_epoch_or_applicability_changed"; refs: 4ac8eb4337f742729c5c1254e9011d43
- **26.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:524; reason="lifecycle_state_not_applicable:success"; refs: aca62b28b56d498bb646b64c88df6905
- **26.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:524; reason="lifecycle_state_not_applicable:success"; refs: ebd67085eb92469e8b573e685e7f0e33
- **26.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:524; reason="lifecycle_state_not_applicable:success"; refs: 4376d491da424777a1705d1c03c3c5c9
- **26.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:524; reason="lifecycle_state_not_applicable:success"; refs: 51785fe7d125462abf154a1927b1471b
- **26.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 17 times through 29.4s; refs: d25c3785a8aa4799aa1f1939390ed341, d56a66a4fe9547f1a7da2466512e398f, 95251ce6fe824908944e2648e58f4d3e, +14 trace refs
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: 99a07d347afa4b2caa956f6245c5c246
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.0s; refs: 1a9aa6aa71954842ab3db43f97cabaae, bc7389ca20054d359dcbe728e9f7e46f, fa8a9d301f634f2a802bf28832135df0, +2 trace refs
- **26.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:524; refs: 7a3b4ec4ba6747b68e28e5bbdbfe8f22
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b5afa991572d49cd97e46325b27ed82d
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: bb29735af4304aa4834c652f60962f6d
- **26.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:528; refs: 213dd4ec26624f558fa0f3ce8014a469
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 54093f6e6f26441d9925ed72d2c8a557
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 12d6894def6c4e2f8afa818ef55b9fac
- **26.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:532; refs: b4d1fdde8d1c466ca72d88f4c4901e90
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f83d9d30f5d44ea3be0498a4d0efdd40
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; repeated 2 times through 27.0s; refs: ecd5b273d6ed45fab9a4f30febbb42a0, 21b819b13490419785bffff2c4d7381d
- **26.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:536; refs: dfdbd93d7a6246d59e713ba7c41ab0f3
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eb7e2e3e7d3f49ad9bf9bb06d1f40eb1
- **27.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:540; expected_effect="produce the documented effect of ArrowRight"; refs: 54289bd0f5c1452582fddb7c4275af76
- **27.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:540; refs: 7205af6b93ff4e2096f2b351514d4dbe
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4163, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:4163"; player_identity_confidence=0.0; entities=[]; refs: 64490f3f26f54ec28cf4f6991c8bc2e2
- **27.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 60b2b946618548408f1634763f1a3996
- **27.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:544; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 32.2s; refs: 6575080138084b2b999d9234c3c625cb, e820c43e0e754b9b9788a3c3bfe7ab35, 6f99edbd6f25427b8b48e1d723219b41, +23 trace refs
- **27.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:544; refs: 78c93c7aebd74a64abb272acd32ff4ba
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4163, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:4163"; player_identity_confidence=0.0; entities=[]; refs: 6adaa5013cb947adb9d7dc9d92c0e234
- **27.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 096455c22848446d838493bb16b89dd8
- **27.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:548; reason="lifecycle_state_not_applicable:uncertain"; refs: f47bb499d750424089fb61e104065eb2
- **27.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:548; reason="lifecycle_state_not_applicable:uncertain"; refs: e414efbd420c44d4975be6635819a48d
- **27.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:548; reason="lifecycle_state_not_applicable:uncertain"; refs: 113f4e26d2f742069f52f1da97c1cc5a
- **27.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:548; reason="lifecycle_state_not_applicable:uncertain"; refs: 04ba74e34ff34134b4dabc1a53757ad3
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 737668bd4c4a4e98ac6f87cb50ce4f3d
- **27.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:548; refs: 009c6f89982f48c39eafe545f03e5233
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4272, identity=0.08, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4272"; player_identity_confidence=0.08; entities=[]; refs: e83ae339ff514c4992f90c7b4dab73e8
- **27.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:552; expected_effect="produce the documented effect of ArrowRight"; repeated 5 times through 29.2s; refs: 0499438a713b4963a927213881abbb0b, 25a860cdb2234efd83455801c8c6b184, 3c7e18009c344c6398b390b6fe9077bb, +2 trace refs
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: c56933f772f747538eead323039fa2f2
- **27.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:552; refs: 35a84cd0aad7414aa9d6ebae8e9aaf60
- **27.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:552; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 65c0c6f6efde449986b7c04ffb02998c
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 067e3f08be0d4729a3eba4fb7a824440
- **27.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:556; refs: 4971cca0349f437cab74808e66c4ced4
- **27.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:556; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 28eadc9f64bb42ac9982157ec21bcd5e
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: f635bb51904347e5b35aaf968e3e4c2b
- **28.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:560; refs: e6b32d78ecab4eecb9aeedad9140ba22
- **28.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:560; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 1d8d2c769b0f4ed5801f5fc408429321
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: 1d88bf0cc282439a91a51cd65e250672
- **28.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:564; refs: 2603594467c148419b44a85480c07805
- **28.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fcc14e1be3f34072ac0cc77346f760a5
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; repeated 3 times through 28.8s; refs: b2cde5cab2b94f5883a968786117e639, c02bbf55e00845c4ab727f141dad2e38, 85ec4db774f64d85a56ba1121aa1f8c0
- **28.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:568; refs: e2224f7f3b0c4ed3a395c2cc76c5eabf
- **28.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6f47ab56627d497c858a0c515d7442c5
- **28.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:572; refs: 9bff4ca538be4f7e984467ea61a11353
- **28.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 18f51907691f4773b6c71b18cf00cf42
- **28.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:576; refs: c1e0065a58944fcbbeb39434df5facf2
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 39da9ba7eb03400f91e957d7a48e19ae
- **29.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:580; state="active"; refs: 4ddc8bf75cf8423897c09ee7c06b7512
- **29.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:580; refs: 0205020d27084dec9ecdce543f5114a1
- **29.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:2, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="entity:3daff69e03:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: 9b78a2a8978e451a82d419dde8d398c6
- **29.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:584; refs: 934ea3a24f1949b9a2eca838d7c5c12b
- **29.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:2, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="entity:3daff69e03:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: 7e652bcf76cd46fd904a50e880a04128
- **29.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:584; valid=true; value=125; refs: 4f969c65c98c44b48571984750552628
- **29.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:584; valid=true; value=42.0; refs: 5f70fe368177425eac3d196f212e4b14
- **29.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:584; valid=true; value=2.0; refs: cff70e99ecb94c5ab1ef8bd659f41ec3
- **29.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:584; reason="extraction unavailable or outside expected range"; valid=false; refs: 6b2cac1c5ea049bf8303fd6a8f1a5449
- **29.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:584; reward=0.0; repeated 5 times through 30.2s; refs: 5d8727494d614252b32c4328fdcd2a0e, 3299402cf5204a9e98c5d535402d348e, 5cc421b64b7e42ba9f733771c032b0a3, +2 trace refs
- **29.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:588; refs: 6b81bf388443456984e751b7b3f831bf
- **29.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:2, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="entity:3daff69e03:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: de8090ed56f94108bd176485f741a80c
- **29.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:588; valid=true; value=123; refs: 0ca1ab08dcb84963ba68dddbf4a7715a
- **29.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:588; valid=true; value=41.0; refs: ff9de6cd106242bc8c34b946c078bdd5
- **29.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:588; valid=true; value=2.0; refs: c00c5d6be80a41a8aaf260c1af725a39
- **29.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:588; reason="extraction unavailable or outside expected range"; valid=false; refs: b4f8c3b0317740c0a3a00610d75e2893
- **29.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:588; reward=-0.09047619047619046; refs: 8ed309ae98ed497e91b81ec14cfd219e
- **29.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:592; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 29.8s; refs: 14cbb28e77cd451aaa61b77be44ec73d, 870883dbe75e4da9832eaecfe4c492e9
- **29.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:592; expected_effect="produce the documented effect of ArrowRight"; refs: 891867ab4f964224af08a8aec619cce4
- **29.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:592; repeated 6 times through 31.6s; refs: 1a5570beb78142e0805a772806e2a84a, a41193edc4204f0aae77aad3f52ab3ef, 5643e5c3db0a4f3ab38bcabf4b034c3f, +3 trace refs
- **29.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:592; refs: ff3952e0ccec4b4eb9b66037b90f8101
- **29.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 6cd259f15a9149d3996b8e6ae0d56955
- **29.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:592; valid=true; value=125; refs: 0010213f507b44729e7af0b0bb25350b
- **29.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:592; valid=true; value=40.0; refs: 079171a4ff58429d8ff2b0b8a4ddf51b
- **29.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:592; valid=true; value=2.0; refs: 656e11bcd1e045edb7876c67d724f5e5
- **29.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:592; reason="extraction unavailable or outside expected range"; valid=false; refs: 9055414e48dd457bb766a261c21461ff
- **29.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:592; reward=-0.09268292682926829; refs: 6a50850ba8b44283928e3019ff80b49f
- **29.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:596; refs: 30c5dae19669481ab980acc5c2ea298b
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9f06289545bf4f3ab4a7fc3bc30c9c9f
- **30.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:596; valid=true; value=125; refs: 6009d4f2cb4f479493e7011336a5bd29
- **30.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:596; valid=true; value=39.0; refs: a4de3d74528849699354ba62fa77bd9c
- **30.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:596; valid=true; value=2.0; refs: 7c06ba55b278427a883aece253355409
- **30.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:596; reason="extraction unavailable or outside expected range"; valid=false; refs: 5eb4deb50cc44e90af7ed2aee064aa04
- **30.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:596; reward=-0.095; refs: 8d63fa8c5c1e48789d260af918356749
- **30.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:600; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 30.2s; refs: a244220a860b42a9848befdb432b21b0, 5c96b13a09bb4a36b55b5b998acffc31
- **30.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:600; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 32.0s; refs: d5e74da0310045d983364ff9d6f34357, 11eb80f463314cde8cd4ab904f474713, ae5ba9a97160400b90281775cbabc947, +3 trace refs
- **30.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:600; refs: 100388eabd0c430f90f908ffbd1ca415
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 26e86cb380ef4370b45a1bddc293eaaa
- **30.20s | G6** Learning update: action_sequence; obs=gga-1:blarglike:460; outcome="repeated_stagnation"; refs: 3a1db50fa7fd4d2b8aea75226a9fab5e
- **30.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:600; valid=true; value=123; refs: 6cf220b166bb4252b8665454e8a3bb95
- **30.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:600; valid=true; value=38.0; refs: 28eaf873ba624989a124d32c8589bbc5
- **30.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:600; valid=true; value=2.0; refs: 67c6a60dc7cc43948bfcd802ffdfcccc
- **30.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:600; reason="extraction unavailable or outside expected range"; valid=false; refs: d1720a941a814a09ab4c4a852f8a3115
- **30.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:600; reward=-0.09743589743589742; refs: 87577b848b774be79ea30803e1d25505
- **30.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:604; refs: e50a1eb232d646558a722e5ec83f0eaa
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ad27d717a004165a283e65bbdbc3dca
- **30.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:604; valid=true; value=123; refs: 646f38a59e294918ac4d00ca5bb800be
- **30.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:604; valid=true; value=37.0; refs: a721999c41f14b2f9b6fa58be8cb5114
- **30.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:604; valid=true; value=2.0; refs: a82821b548d94307839bd7d63fe3d7dc
- **30.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:604; reason="extraction unavailable or outside expected range"; valid=false; refs: 73225e3385c841d398b5b09c317403ef
- **30.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:604; reward=-0.0544; refs: cdea2cb59b8e419b932cd35f14bf1de4
- **30.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:604; reward=-0.09999999999999999; refs: b2427757289741be862a65a1047d7d9a
- **30.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:604; reward=0.0; repeated 5 times through 31.2s; refs: 0dfeab5ba7914c8bab19672d25b433a0, b5d3938ee81e44eab06c219aac971e3d, e2282b12bbeb4662b36aaf1f308cb36b, +2 trace refs
- **30.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:608; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 30.6s; refs: 1bc19eaf0d744e97b767bc4880b15bd9, 726fc2b5b8964afab7af7a49c8cca35b
- **30.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:608; refs: 07644059af3f45518220bc06c27bcb14
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c508e1d91e3b4ba8b6ddbbc1e6987c90
- **30.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:608; valid=true; value=122; refs: 1b5ecc5cb30e4a2ba9a1b309660707a9
- **30.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:608; valid=true; value=36.0; refs: 0f0792caa1fe46c3a465e374048fe480
- **30.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:608; valid=true; value=2.0; refs: fc1ec401aa49466ea5f4460a92dd6f03
- **30.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:608; reason="extraction unavailable or outside expected range"; valid=false; refs: 81c999b9a9c2401482f9f2f603298c11
- **30.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:608; reward=-0.10270270270270271; refs: 013457baac6f47959aa361cfd071275c
- **30.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:612; refs: f27ff809ddd447d9b8489e45acc90914
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 54f77b9427d943de9b05f5e558a225e6
- **30.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:612; valid=true; value=123; refs: d02ce5e85a03428bb708422169925149
- **30.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:612; valid=true; value=35.0; refs: cfa6658a619348659bc24c2abfb35083
- **30.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:612; valid=true; value=2.0; refs: c6560c82ad13420db8a5f3ae1dbfe964
- **30.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:612; reason="extraction unavailable or outside expected range"; valid=false; refs: e92e1e4759a540af93490a508ceae6c5
- **30.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:612; reward=-0.10555555555555554; refs: 32077c82e3fa4b7fb18a8832bfe148fb
- **30.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:616; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.0s; refs: 27707d02c9324ff58793c19f3ba57a72, 6f70758d22b240b8bb930496fcf8d496
- **30.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:616; refs: 7eb21f3b97274a0ba44dbf5b55066549
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: eff77974515945f6bd583c9436918c40
- **31.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:616; valid=true; value=123; refs: 621ecd33735e4f00b9254d117dd4f1f5
- **31.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:616; valid=true; value=34.0; refs: a7295b73fe164c64b4a1e21625306407
- **31.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:616; valid=true; value=2.0; refs: ae181c1ddd5e40539e2b68f5b65d753b
- **31.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:616; reason="extraction unavailable or outside expected range"; valid=false; refs: 2d81c35f5af147ccaa9342ece721753e
- **31.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:616; reward=-0.10857142857142857; refs: ebe65e3255ec42de849665b7ee5ba19d
- **31.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:620; refs: e6b994bde12e4ff989d85a18a5c2d3ec
- **31.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:620; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: e20f5a93a3814da9b641716a6201d60e
- **31.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:620; valid=true; value=125; refs: 0ff750ceb21a47f0833fb0350a1762a0
- **31.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:620; valid=true; value=33.0; refs: 91146677f1f644d79af716fa9c6c5f2e
- **31.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:620; valid=true; value=2.0; refs: b3a33a21a1de4a56829a8ff10aec34cf
- **31.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:620; reason="extraction unavailable or outside expected range"; valid=false; refs: 9609c60052a3423c8f6c12bc44132e23
- **31.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:620; reward=-0.11176470588235293; refs: e32e6f3248644988b84a9429eb812f4d
- **31.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:624; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.4s; refs: a8d8617c9ac146918404a098e5d50607, f50defcea0ad4687a40c51c5386850d1
- **31.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:624; refs: d5426e2e8c594ec0bcc71bb0afe8266c
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: df5007636bd1461fbc182c55df1ee20b
- **31.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:624; valid=true; value=125; refs: 1356e37dfcc1457a97e0159d8af4222c
- **31.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:624; valid=true; value=32.0; refs: 9d74b950d90f457e924bd6e313d625eb
- **31.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:624; valid=true; value=2.0; refs: 401a9498fb8743a7a9ad53524ebb9651
- **31.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:624; reason="extraction unavailable or outside expected range"; valid=false; refs: a4ca95a9c38d4e3f966187d5eed47913
- **31.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:624; reward=0.0544; refs: e4ae8d7016c34cfab4cda5a8059e0a7c
- **31.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:624; reward=-0.11515151515151514; refs: 537153a14f8544d3ac1024ac38a5f17a
- **31.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:624; reward=0.0; repeated 4 times through 32.0s; refs: 95b38d074b46474ea57e69de5eaa02c8, 6502e11f0e704b0facc0b07f6e16a84a, d5b72fb77fcf4c58aa4e3be46fc17bd9, +1 trace refs
- **31.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:628; refs: fbe5a4faa44f417aa27937b9a6cb6f82
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6324ab8287e54b1e8be35fe74b4d16c3
- **31.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:628; valid=true; value=123; refs: a2e79423e5164208b8e337191c4d8fe2
- **31.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:628; valid=true; value=31.0; refs: f09608c4895e42b8b50f163519810768
- **31.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:628; valid=true; value=2.0; refs: e78f1cf3509b40b0bcfd8992d96edefb
- **31.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:628; reason="extraction unavailable or outside expected range"; valid=false; refs: b77d71280e7149169af2ab9d9e607138
- **31.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:628; reward=-0.11875; refs: f1acf5afd24c41b58c0e45c6f6e92964
- **31.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:632; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 31.8s; refs: d4d8f1b4e07740248e3201e0fe3a5d3d, 44cbdfbfa3a347fc88d6f6f4bd6794e1
- **31.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:632; refs: dbb86652a26e4f3baa1fecbd64a53459
- **31.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:632; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f0906d3616d341e1930fa477fc9bef36
- **31.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:632; valid=true; value=122; refs: 352a83f9219a4544894bc76d43b4b138
- **31.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:632; valid=true; value=30.0; refs: 192a875c8fd04d6eb2538a101ed43f97
- **31.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:632; valid=true; value=2.0; refs: 2b256b444bd6425a9c5b7ad5d0dc2380
- **31.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:632; reason="extraction unavailable or outside expected range"; valid=false; refs: cbbfbe5138964deda1fe311b75b514f9
- **31.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:632; reward=-0.12258064516129032; refs: 9af38624252b4228b6d9cc5455c549bf
- **31.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:636; refs: 7a150d9c25d44bd8be031c11ba1c9c0e
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f741f687931547638ba0273c1c198092
- **32.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:636; valid=true; value=123; refs: ccb1e9d745db41049d37d0d47fc432fd
- **32.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:636; valid=true; value=29.0; refs: bffd92c2aa064b1589327e806e21ba42
- **32.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:636; valid=true; value=2.0; refs: 2d8ab3b95e9744a08cf921908664f2c1
- **32.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:636; reason="extraction unavailable or outside expected range"; valid=false; refs: f9a3ad18ac4d489d8fa3e6bf31208485
- **32.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:636; reward=-0.12666666666666665; refs: 26f0c63b7daa467ea45bee34ba04ce78
- **32.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:640; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 32.2s; refs: 68b8692ea93e462682107106439933d6, 411ad909148b4c84922702fe2e724be7
- **32.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:640; refs: 277c664441944972961ef61c098c15f5
- **32.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:2, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:640; player_track_id="entity:3daff69e03:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: 440018487e6442069fa90b841d2e6a62
- **32.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:640; valid=true; value=123; refs: cd4f781cd9ed4db2ab5be3d17271a29c
- **32.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:640; valid=true; value=28.0; refs: 9a6ab31878a145f3a8292e08576011e4
- **32.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:640; valid=true; value=2.0; refs: 24958d59be854259b4e2f3dfe10308f0
- **32.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:640; reason="extraction unavailable or outside expected range"; valid=false; refs: 74e2201e82c04e2fafa882a46888035d
- **32.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:640; reward=-0.0544; refs: b623bc5be4834ddeb20474cf8f61b69d
- **32.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:640; reward=-0.13103448275862067; refs: 64f99571ee0d4ae2adf3515001c729c4
- **32.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:640; reward=0.0; repeated 3 times through 32.6s; refs: 16a57950371b426d8e6b5bf61282b745, 57f0c30a141a44d9bf9a0a3ac07ba2d6, fb32abac4f534591a9f1f87dcd7b6841
- **32.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:644; refs: 52580be2ffad4f72b92125ab2b200647
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7b1cc7a973d546e29c44f8418f5c24f7
- **32.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:644; valid=true; value=123; refs: 0aa8989601784c5ba3e4ce0b851e992a
- **32.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:644; valid=true; value=27.0; refs: a31654ae23e84566bd9dbb1ef09ad5a5
- **32.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:644; valid=true; value=2.0; refs: 0c026a3f6e5a40d0a146109f6f4a1825
- **32.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:644; reason="extraction unavailable or outside expected range"; valid=false; refs: c428f78ca9f34e8193f5f4545673b58e
- **32.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:644; reward=-0.1357142857142857; refs: 035bbd7d82fd4252b4b16fe97eaae00f
- **32.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:648; behavior="follow target:orange battery:primary:entity:dfaec9c4f6:orange battery:1"; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; target_id="entity:dfaec9c4f6:orange_battery:1"; visual=appropriate; refs: 8df509c28a404683acfad967005e2a65
- **32.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:648; expected_effect="produce the documented effect of ArrowRight"; refs: 58bcec0a60b3488ab12951f02a35383f
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; refs: db8dc87ba4b848f0b8a957a06837ee3d
- **32.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:648; refs: 8e3788b39f354950bbd502dbf08c3763
- **32.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:2, identity=0.79, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:648; player_track_id="entity:3daff69e03:yellow_robot:2"; player_identity_confidence=0.79; entities=[]; refs: 9cb54279b64e49b585e49c395bdf0e4f
- **32.60s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; refs: 780df11dba084b089c670de4e3a18c67
- **32.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:648; valid=true; value=123; refs: 5b827f812ec945fe9b72c06e9ee18482
- **32.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:648; valid=true; value=26.0; refs: 2e01ba9b944e415fb72fa3cb00b829b6
- **32.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:648; valid=true; value=2.0; refs: 07527507cda646cc961fda1b7fbdc292
- **32.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:648; reason="extraction unavailable or outside expected range"; valid=false; refs: c94b1a407b6d41528970a95a15444f1c
- **32.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:648; reward=-0.14074074074074072; refs: 7bb41d0306e44086ae853cc9347ecad2
- **32.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:652; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 00f0b19021ef45369cbc18c301817085
- **32.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="follow target:orange battery:primary:entity:dfaec9c4f6:orange battery:1"; refs: be3f2ad72cad4859a60e3c8b791778e7
- **32.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:652; refs: 5cd9e93c7271412bac6f4ef1ca3d172e
- **32.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:652; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 35.4s; refs: 83a86663550b4931b90506308cfe102c, 54cfa7ff5dbd4504904e0cb0dbcfbbb8, 9ea010d67c134aac9456542d5653555d, +12 trace refs
- **32.60s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:652; refs: 43eacbc7880f4109a0e7179b15cabd97
- **32.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 29799966644f4cd0a2ae796e8c270007
- **32.80s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: f0fc8704a0884e608b033d8ca9804d45
- **32.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:652; valid=true; value=125; refs: b7f3077431284acbbfcd3a28cc3a697f
- **32.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:652; valid=true; value=25.0; refs: 191c20cbf4c3494bb639617f3a5212eb
- **32.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:652; valid=true; value=2.0; refs: fac040e12a2b456cbd576d12efd226f1
- **32.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:652; reason="extraction unavailable or outside expected range"; valid=false; refs: de2c4c632ddf4660a950147be61c3a3a
- **32.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:652; reward=-0.14615384615384616; refs: e80a555e70d44e5f8a3cf3ba7e75b814
- **32.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:652; reward=0.0; refs: 03bea5f4ae4d4ae08ce3da7ad55b2f64
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 14 times through 35.4s; refs: 9609f8382d5343c3a518b1b8eeeea751, 92439d0f6d4d4fab9045a3e6132500bd, 021de5fb81294a8a9be608fbe2aac8e7, +11 trace refs
- **32.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:656; expected_effect="produce the documented effect of ArrowUp"; refs: 3bbf9c39501a446da31d5e4162974a2e
- **32.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:656; refs: 62e93b5d66e140e4ae3603944e25a9f5
- **32.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:656; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 7558f2aac017403f9cbfd59cca1eb1f7
- **33.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:656; valid=true; value=123; refs: ac27a3641ebf4c6a997cc5c899389512
- **33.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:656; valid=true; value=24.0; refs: 3b8e847db56f4c1585a3424f5d915eec
- **33.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:656; valid=true; value=2.0; refs: 0f0605e472aa4567b21c3dc5d03bf5d9
- **33.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:656; reason="extraction unavailable or outside expected range"; valid=false; refs: ca2887fe5c484d51b43e264953c840f0
- **33.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:656; reward=-0.152; refs: 7c3c78ac176249019cb7a3dcb5a7a882
- **33.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:656; reward=0.0; refs: 9fa0764945d9427a8d9d8a42fd1ea855
- **33.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:660; refs: 120c1708cf294493b3be62e2414468c5
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 22de942709ab4e48be6957e3dddca175
- **33.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:660; valid=true; value=123; refs: 0118a7ed261740628f7addf1513a04f4
- **33.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:660; valid=true; value=23.0; refs: 808022b609254d2b8fb57b32a40ed6ff
- **33.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:660; valid=true; value=2.0; refs: c286735aca0b4600953872384706e31b
- **33.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:660; reason="extraction unavailable or outside expected range"; valid=false; refs: f05a128b71f94d3699fbd1b27a4a1320
- **33.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:660; reward=-0.15833333333333333; refs: f4c29623fd6c49adaa2d6dc477000eb1
- **33.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:660; reward=0.0; refs: 3db8e7af158b421cbc441edfbdfebbe7
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 7 times through 35.6s; refs: 5d5eedda598e4410bcf6064f91442a3b, b2d3fd9a71114e268084ca135c611fcb, d44a2835c7544a589a5bbc79632d8bf4, +4 trace refs
- **33.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:664; refs: 65912f56fcab4b59966a48834bc0c484
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af0f6ac4f89a4fb485b643998710d0d9
- **33.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:664; valid=true; value=123; refs: 913c4f6902394b7e88df08e619d1d286
- **33.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:664; valid=true; value=22.0; refs: ea239a79f4024ed1af3315db394cc87e
- **33.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:664; valid=true; value=2.0; refs: 539632cc5d014031810d24322f68e3eb
- **33.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:664; reward=-0.16521739130434782; refs: d47aaa5cbee9498ab0a6a06489a71d0b
- **33.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:668; refs: 6a26716ffa4c4b9791e313b455c4d258
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 37a0079b7db446e49238552905fccc2e
- **33.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:664; reason="extraction unavailable or outside expected range"; valid=false; refs: e5a1ea85933f4a8cba3b055304b9f2e4
- **33.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:668; valid=true; value=123; refs: 43e89c937a584c939f43518813db4211
- **33.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:668; valid=true; value=21.0; refs: 35c632c685c3401985a4871dceb32227
- **33.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:668; valid=true; value=2.0; refs: dd2d78c8d1d644ca8f97dd484e46f754
- **33.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:664; reward=0.0; refs: 049b0b96119f4ec09a1083752487f589
- **33.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:668; reward=-0.17272727272727273; refs: ccb725e5be7641baaf2efa44d6163b20
- **33.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:672; refs: f102d72f9c6a406a9f996aadb4ab4555
- **33.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:672; valid=true; value=123; refs: 54f6cd4e4e694bbd8bf80b0a4508d36f
- **33.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:672; valid=true; value=20.0; refs: d66ca7657fa2416d9a57956433761b92
- **33.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:672; valid=true; value=2.0; refs: e167b0e010d446be8b38e7cfa2431050
- **33.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:672; reason="extraction unavailable or outside expected range"; valid=false; refs: 43ebc359f17b4582b5984551c337d481
- **33.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:672; reward=-0.18095238095238092; refs: d560600b92ee4719a11ecd86ed131e69
- **33.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:672; reward=0.0; refs: 8dfcc6b18ef0477080455b7643e0cc59
- **33.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:676; refs: 20679befb13c46d5a0d8176a7acf360b
- **34.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:676; valid=true; value=125; refs: 3d8b76ffa08e424ea558d3d74a7146ca
- **34.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:676; valid=true; value=19.0; refs: a414a8543cc5404191830c13a3f963a2
- **34.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:676; valid=true; value=2.0; refs: 5815e9ac76ba4b92b8861e97687759f7
- **34.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:676; reason="extraction unavailable or outside expected range"; valid=false; refs: c5e7efccd68849d19dd81a6e8320042e
- **34.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:676; reward=-0.19; refs: 28ae42ea70e445b2b44d474c6b2b8ce8
- **34.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:676; reward=0.0; refs: f45c6c808ab54ee480a855dafa595058
- **34.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:680; refs: 6bec15937b50408093442d1ae1932411
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc4c094325db49c98ebc76cc0c9cf5cb
- **34.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:680; valid=true; value=123; refs: d2712dea0b4e46fa951d44754d75f782
- **34.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:680; valid=true; value=18.0; refs: 1ec6d70bc7cf40ef9d27483beca1eb55
- **34.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:680; valid=true; value=2.0; refs: 1b878e6e49c54d549bbfd43fa7ce9509
- **34.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:680; reason="extraction unavailable or outside expected range"; valid=false; refs: abfa7fb9196a4b19a4b9a7667fe84b3e
- **34.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:680; reward=-0.19999999999999998; refs: 5b17a5e96b8343efbdc9008b722cb205
- **34.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:680; reward=0.0; refs: 7885d4961b9e4460938472f3612ac490
- **34.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:684; refs: 08fb5c9550f4449981f67c84f30e3318
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5f721cb4f4124529924f16520107835e
- **34.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:684; valid=true; value=125; refs: 5f2015b03c9040f8a74b86e4eaad20f9
- **34.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:684; valid=true; value=17.0; refs: c5d4974f4766401ab724a9522e391961
- **34.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:684; valid=true; value=2.0; refs: 4523f8c070b04bb38a954ac3e7fd81e7
- **34.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:684; reason="extraction unavailable or outside expected range"; valid=false; refs: a93f30d3c2c44ad28ea57082c58554f1
- **34.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:684; reward=-0.21111111111111108; refs: 213d83ee6cd24090a9a9b5eb84522779
- **34.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:684; reward=0.0; refs: fb36af938c90406889859bda52dab4f1
- **34.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:688; refs: 99facd4485234622ae8f477cbc7e1f78
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 957cf7abb29a4faa8961684c1e90e0a6
- **34.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:688; valid=true; value=123; refs: b4a5e5515b9e493e857b05ed82f17cd7
- **34.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:688; valid=true; value=16.0; refs: dc4e80a588dd4244bcf78fe0af88642a
- **34.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:688; valid=true; value=2.0; refs: fd76b68472974dff817a8cc2f5fd6344
- **34.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:688; reason="extraction unavailable or outside expected range"; valid=false; refs: 61ee0b3365e44fe89260846ca44090b3
- **34.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:688; reward=-0.22352941176470587; refs: 898e9a86e9c8435aa8ced9975cee6416
- **34.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:688; reward=0.0; refs: 5ae04fa766494cdeb63247252d9917d3
- **34.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:692; refs: 976023449bf34a8ca86af3d46a50203f
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 48a6caa6ba774fc3987c7df37ded01b5
- **34.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:692; valid=true; value=123; refs: 7448e4f800644836a4a450f1a3549c67
- **34.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:692; valid=true; value=15.0; refs: ffb70cae3b3e49668e1d4b703c851d25
- **34.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:692; valid=true; value=2.0; refs: 3932a2cac48844408b3c46f6d90f056e
- **34.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:692; reason="extraction unavailable or outside expected range"; valid=false; refs: 707ab73c5894459e86eea761eb76259e
- **34.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:692; reward=-0.2375; refs: b679ef708bdb42ccb643b646933ca73a
- **34.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:692; reward=0.0; refs: 8378e7f2dbfc47fe9eb47957ee7cf134
- **34.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:696; refs: 88751b6566f847e6af6862c3b7f3e102
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 35b3c6cc8ed14c95b2bf5c051c409c15
- **35.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:696; valid=true; value=123; refs: 586b4e955a0b4bcd815830d319070a16
- **35.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:696; valid=true; value=14.0; refs: b2f29a36c04f4bbd95ac5b85ea596ca4
- **35.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:696; valid=true; value=2.0; refs: 02246681193b4114b75e2311f659387d
- **35.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:696; reason="extraction unavailable or outside expected range"; valid=false; refs: 06b3ac7dfcdd4f2f90ea726054f1ebf7
- **35.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:696; reward=-0.2533333333333333; refs: 4cffbf6831c64cb4ad30164fbda9cd16
- **35.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:696; reward=0.0; refs: a364c2461c43427fad4459b352751031
- **35.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:700; refs: c0acf7a800d146f8a241fc80b7a65bad
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff4ee332bc95458f8c79927207dd688a
- **35.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:700; valid=true; value=123; refs: 14d772b3adc8405a9c5c13989640b637
- **35.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:700; valid=true; value=13.0; refs: a0a489f528a34b129536c0179094524f
- **35.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:700; valid=true; value=2.0; refs: 670a70682f6048749e8832dc8054b4ee
- **35.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:700; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b8068f0c5ec4686a87fd9349244447a
- **35.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:700; reward=-0.2714285714285714; refs: d9f255e944e147efaf62692eb7be2e1a
- **35.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:700; reward=0.0; repeated 4 times through 36.0s; refs: f03e0441de824bb9a3339ef6c2c7c615, 30e9b15a48134fe2be4f7003e0dcdf16, a38016164c7349628e966916b57ffff0, +1 trace refs
- **35.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:704; refs: 5e9d4c4fccc54eb091bdf9e09a214409
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c9dcc88eaa34a18bc997ee34d236d51
- **35.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:704; valid=true; value=125; refs: 9461d05d2b6d422295d1c45fd814e65e
- **35.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:704; valid=true; value=12.0; refs: 5cdc40e045534595850748e5a0712f19
- **35.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:704; valid=true; value=2.0; refs: 2fba5cb917974baca99ae103f99f036d
- **35.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:704; reason="extraction unavailable or outside expected range"; valid=false; refs: 13ab6294609e4d828e0a2db93d272b61
- **35.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:704; reward=-0.2923076923076923; refs: bb4cc362572d42229b499edaaea1619d
- **35.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:708; refs: ec66f7a3063c47e693cd8fbb82762288
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2a360c995bb242119c9a649d41d59718
- **35.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:708; valid=true; value=123; refs: 753040c065bb4caa9129898ef7967602
- **35.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:708; valid=true; value=11.0; refs: 572bd982530c4a7abedffe2d17461cf9
- **35.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:708; valid=true; value=2.0; refs: b28322935f804cf5a4036124b3bab763
- **35.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:708; reason="extraction unavailable or outside expected range"; valid=false; refs: 540e59940f124c968a24d66e83c6af37
- **35.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:708; reward=-0.31666666666666665; refs: a9c78e83c23e4305897ffe78605f1995
- **35.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:712; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 38 times through 43.0s; refs: 69d8c96d523e4c16bd6658e036684803, 3103b502149e4d288a75ea9382eff75d, 087da74f0a8a4269bcdc1bf6fa77c702, +35 trace refs
- **35.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:712; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 38.2s; refs: 04c485d5461f4af6a74347ceeb611cb1, 16156ff99c434c1da954139f627f0f1e, 66ceb0199abc4e73bc5b9b741bea0f01, +11 trace refs
- **35.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:712; refs: 4bd924cb9e2848569d0282798d77dfb7
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 19f7cd33dec64ddc87aeffa39386d25c
- **35.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 0790537ad5244fd999ba3c09995f1eec
- **35.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:712; valid=true; value=123; refs: 83af97da496d43bd924108262d491e4d
- **35.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:712; valid=true; value=10.0; refs: 5b4f5ce9e58643ac8006ced667147351
- **35.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:712; valid=true; value=2.0; refs: 3e0163c11b494da4827b4b281c8b2632
- **35.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:712; reward=-0.34545454545454546; refs: c1ae69db17ee4da697321f5b9659697b
- **35.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:716; refs: 863bb6e01b394d3fbc159d501ab75c18
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ff327909a3b24c2d8928542e1eb79a3d
- **36.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:712; reason="extraction unavailable or outside expected range"; valid=false; refs: a1bc75986e154014a31d41f3a523035e
- **36.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:716; valid=true; value=123; refs: 03cdacf580144bea9459eb983429b83f
- **36.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:716; valid=true; value=2.0; refs: 0c851bfc40e84c0a9f6e23b0a717ca7d
- **36.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:716; valid=true; value=1.0; refs: feb516cdf218443eab8aadf305bd4e07
- **36.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:716; reward=-0.95; refs: 75935b3e84564bc3a15d216c57cd3f8a
- **36.00s | G5** reward.objective_event: floor; obs=gga-1:blarglike:716; reward=-0.8; refs: 57671a47dbcc4e0599358ea5912a340c
- **36.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:720; expected_effect="produce the documented effect of ArrowLeft"; repeated 7 times through 38.4s; refs: eab660d4b2bf4e5cb8ba1283ba87d7e3, 746222841c3d4691a326b562357ad98c, efc58073a00346a6810a31ad4de9dc4f, +4 trace refs
- **36.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:720; refs: dd84bd5600134bacbe90aee62c97e44f
- **36.06s | G2** Entity state changed: player appeared; state="appeared"; refs: a41f92edc446429ea1d599c619ae5434
- **36.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:720; valid=true; value=123; refs: b2597b418ac9401882ce8c8fd413681d
- **36.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:720; valid=true; value=8.0; refs: fec9b77fe533481899d3c620091609f5
- **36.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 52e7a40011514d20b104bc33d939deff
- **36.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:720; valid=true; value=1.0; refs: 16203894dc97431d9584c9358fc5dfed
- **36.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:720; reward=0.95; refs: 99d901d284e8468499fd5f718a3dc6e5
- **36.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:724; refs: c0ea9a8b36534174b6fa0507b48f2ddf
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b2425b8883a54997b4b717ccd4e93656
- **36.27s | G2** Entity state changed: player missing; state="missing"; refs: 6577b6df6b5b409ebd425de0bac3d37a
- **36.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:724; valid=true; value=123; refs: 3a67dd88d34b4cd7a2a4d2b7f2739be8
- **36.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:724; valid=true; value=7.0; refs: a3fd8c5d0eac4800be22463999595a23
- **36.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: a9fad0709e704342861061457004c0e6
- **36.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:724; valid=true; value=1.0; refs: 2ca38629547c4e75aa4ed33f1fdbef12
- **36.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:724; reward=-0.475; refs: efae6253fb2a4af7a4141981c7dcf0ab
- **36.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:728; refs: 841ae29cf9714c2aa4277214ea70db62
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 27ea5c5afefd4c10a340e9d918c40775
- **36.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:728; valid=true; value=123; refs: ba2d83ce3c554d93a96f4c84a69e0492
- **36.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:728; valid=true; value=6.0; refs: ccb9084837734cfda458569ed0ffd715
- **36.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 25be8f06aa71400c8bc2b06f68f0009b
- **36.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:728; valid=true; value=1.0; refs: 48aa283119bf4fc19843a7b400bcf7bb
- **36.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:728; reward=-0.5428571428571428; refs: df3f4a2a638945619769ce6a227a04e4
- **36.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:732; refs: 44b6d87245284394a4b6f1d471502d40
- **36.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:732; valid=true; value=123; refs: 359f80ebc6784daba9fbc6fa56414cfd
- **36.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:732; valid=true; value=5.0; refs: 391c6254292940cd938158f0288a5d79
- **36.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: cefb94f440af427290caba2a105cfc55
- **36.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:732; valid=true; value=1.0; refs: a298811c28084cfaaadc4ff94282bf55
- **36.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:732; reward=-0.6333333333333333; refs: 1b89f8d62f494ef1b4e7c977d2f9b5f4
- **36.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:736; refs: fff72934112c40fba5f9b6e9952ee1e6
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9c7cd8ba57cc42128f4ef1380980b7ae
- **37.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:736; valid=true; value=121; refs: a33f2d92c33b4b16b71bd94447ee9474
- **37.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:736; valid=true; value=4.0; refs: e439c5a469bc4665a98f8fe8c7aec664
- **37.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: 52b2bd2e465947d9b85c942de1be80a0
- **37.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:736; valid=true; value=1.0; refs: b3efb967dfef47508d4387d29406a288
- **37.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:736; reward=-0.76; refs: 8feb33840df84b219c9f7c295262e811
- **37.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:740; refs: 4e933d67a64747d9a26353234d31fa4a
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14f681f8291c4365ae3d832b22b86b7a
- **37.14s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 4ab21a3dfbbc49748c4f18c9ad7d1a98
- **37.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:740; valid=true; value=123; refs: 2e5e2d213ffa4922bbe7a123dcd7e239
- **37.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:740; valid=true; value=3.0; refs: 50c05428be0a4b74983691c855d3629e
- **37.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: 29b39cebcd004c25a54c14828af24261
- **37.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:740; valid=true; value=1.0; refs: aa8fef52eba442a9b39b8a54da5437f8
- **37.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:740; reward=-0.95; repeated 4 times through 37.8s; refs: 9fbea3ebbb4144c8a331bf7a826b8209, e400e3f588fc47e88e2a6f434999b8fa, e355a53c9b2d45e8b03e18549b8fbe49, +1 trace refs
- **37.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:744; refs: 34f25f5d624749beb9e0b3572da84f95
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: a5bddb9c3d60423c91a624ec8347bb91
- **37.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:744; valid=true; value=123; refs: 8cc7a27f357c4a48847e0b52b3358a7d
- **37.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:744; valid=true; value=2.0; refs: a313aeb0d6f24b51a18fc16a1da1657e
- **37.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: bbda75624bc7469184d022e85387ef3c
- **37.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:744; valid=true; value=1.0; refs: 1f27985180e546f3a80e72de9f3524b0
- **37.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:748; refs: 13af30bcaec04b5490627fef303a7c70
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7200395f73a7483f85a052302f4b08bd
- **37.42s | G2** Entity state changed: player missing; state="missing"; refs: 1f2bbf490ba7497aad9e19b9b8b8fb08
- **37.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:748; valid=true; value=121; refs: 4bbd4ebfbcf847df97fd7ab377bbad4c
- **37.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: 96ebf512ea5e436fb8915ea7bbad6224
- **37.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: 60d51d7bf6f84625be3d068594a4f486
- **37.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:748; valid=true; value=1.0; refs: cdeecd939cd84b8fb26d02787b82d679
- **37.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:752; refs: 6e41df2307424c69a028b105cab556ac
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fb20eea62eec412686e5b8e05f16d4ca
- **37.70s | G2** Entity state changed: player appeared; state="appeared"; refs: c1869111ba634af0b28bae9e74f462dc
- **37.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:752; valid=true; value=123; refs: 5c200caa0af74673b0692b7d34b56bd6
- **37.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:752; valid=true; value=0.0; refs: 739e2ec88eac4ba48d9807985cb23d37
- **37.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: 6366c1b169144d8ab7edfbdbf5c03d57
- **37.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:752; valid=true; value=1.0; refs: aa0b13f2af474895a2d19717e23d051f
- **37.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:756; refs: 5fe9d8e483e448d3815dd0c94af2e3a0
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1cf463b3f2a74de893806279c342a1ec
- **37.97s | G2** Entity state changed: player moved; state="moved"; refs: 1cc763d1ef214cf098f283307e434411
- **38.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:756; valid=true; value=125; refs: 858f6d22900e4588a9f5cb1bd600784b
- **38.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:756; valid=true; value=0.0; refs: b07976cd6dbc4eb891d09c965355b5ca
- **38.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: fbb428996af44e4da9080c7fdc48b729
- **38.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:756; valid=true; value=1.0; refs: eb4548199570410f979bc3d6f9a174f6
- **38.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:760; refs: 05f800e4f8d44623895285474b93f55e
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8c35f78b5663499fb5da2018772f596d
- **38.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:760; valid=true; value=125; refs: c30f3668f3734aba8fd7d726486ed026
- **38.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:760; valid=true; value=0.0; refs: a2e6048ede2b4549a5119ff5260fd27e
- **38.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: 5997617bdc434bc5aebec536e30f1635
- **38.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:760; valid=true; value=1.0; refs: 4755ae59435643ef8fe09d53f54fabf9
- **38.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:760; reward=0.0544; refs: a2203ab3f6df4a01b9a2eb4e944aa441
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: a54bc57e3d404030ad760ec97c3fd1a5
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f50bfe4be80e4c118dde83f0fb7c6ca6
- **38.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:764; valid=true; value=125; refs: 504f0d93aa364da8b724f3316135fe53
- **38.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:764; valid=true; value=0.0; refs: c509b87f1ef84457acde645f1ddb7740
- **38.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: 0e44e8d0f0cd431d970b7c0fa1297577
- **38.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:764; valid=true; value=1.0; refs: 46504c6312d846778763ed85a17c1758
- **38.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:768; state="success"; refs: d72aebdc793641cfa54927fd060fa567
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1c1eea21307c42e7a2d095c8521b5dd3
- **38.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:768; refs: e0e4e259efac4567b5b0377586232e95
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0b7c1d7d01e4037bda49e530a8648c9
- **38.51s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 35c847a000ee4061890b2d2e0433b5a4
- **38.51s | G2** Entity state changed: player missing; state="missing"; refs: 7cef2a51dab04755aa4a704c60629ec6
- **38.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 59d48a2b044841ae8c18e859e7c56762
- **38.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:772; reason="lifecycle_epoch_or_applicability_changed"; refs: c56ba6469e624c6ea1b367a0cf55573d
- **38.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:772; reason="lifecycle_epoch_or_applicability_changed"; refs: efcae1fbf4ee4b5d924c215432195c0a
- **38.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:772; reason="lifecycle_epoch_or_applicability_changed"; refs: f34e5bb24201416497d1e800833ba6c0
- **38.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:772; reason="lifecycle_epoch_or_applicability_changed"; refs: 0a99e9bfcf8d4b83b28116f4a2a286fb
- **38.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:success"; refs: 78e596da49d24982b7cc6ad0eb886314
- **38.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:success"; refs: 484d429e41804dd58abbfeef05bb5b42
- **38.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:success"; refs: 5a5707ac4e194eb28fe92a3774bfb021
- **38.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:772; reason="lifecycle_state_not_applicable:success"; refs: f8815e96b89b49eb8a2ad7a3f644c654
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: f3de156f20d844d989754bdcb88debd3
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.4s; refs: 413a50149acd4e18be9db03664c8b886, e69ae1c5e5ef4d93a1c62f46ab4dc992, adce568b9dc44a569b5c95905d55be0a, +2 trace refs
- **38.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:772; refs: 76742c6b7cde40be87a83af7a752efa2
- **38.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:772; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d81f17eb9eb14202af6f41fd6724f56f
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 9658085123ac440b89da96f7dac86e0d
- **38.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:776; refs: fd366e5bdfa845cb89a6ee00718850cd
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; refs: 31a3ccc9a6d34fc4b0e790ff28f1b458
- **39.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:780; refs: 71242ec06edf4f9c870f5c149c6fa396
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7824a4e9279d4f68bbd93da4aedce632
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowLeft"; refs: fcd6e9c8bfc64f0085aaa5e16e7d17ca
- **39.20s | G2** Lifecycle success; obs=gga-1:blarglike:784; state="success"; repeated 2 times through 39.4s; refs: 4a7f450138fc44ff98945204fe2360d9, 57dba428e43c4a0a884e3169196b75d8
- **39.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:784; refs: 808741a2aa864e9ebbca09987a0f3c9e
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bbabfed73c464947bcb394649f5741a7
- **39.33s | G2** Entity state changed: player reacquired; state="reacquired"; refs: ce88307bbed348ef9042da2b57092c2c
- **39.33s | G2** Entity state changed: player missing; state="missing"; refs: d7c7dd71e1da4e73930962c0899aa791
- **39.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:788; refs: f092cee0cf4540afba9864961f512988
- **39.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7616, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_track_id="cpu-provisional:gga-1:blarglike:7616"; player_identity_confidence=0.0; entities=[]; refs: 99442f947b5541e8bc58231ab82d9a37
- **39.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: 7b034293dc6e48078bc87add72de85b4
- **39.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:792; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 43.0s; refs: 18b773afcc4e4aa2a73b01cf4cb28a52, 861f71e4d0cd4c88a5689700319c6b27, 7baa0e247e02481ca8eda7cf17c1895b, +15 trace refs
- **39.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:792; refs: b253ce77bb784589933baf43cab32943
- **39.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7655, identity=0.10, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_track_id="cpu-provisional:gga-1:blarglike:7655"; player_identity_confidence=0.1; entities=[]; refs: aa3191db1541489d9838c26254b4acf0
- **39.61s | G2** Entity state changed: resource appeared; state="appeared"; refs: 361d62b807064bf3b09f8fa6948c67ab
- **39.61s | G2** Entity state changed: resource appeared; state="appeared"; refs: b829ccb9f5f348adabe6e28b626fbbf9
- **39.61s | G2** Entity state changed: resource appeared; state="appeared"; refs: 22204b6d7cc94aa1a6762d92d834293f
- **39.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: b02d3a2eeaf84e4783577f08b09c7297
- **39.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:uncertain"; refs: 583dfd39a88d46218e8cec437a183a04
- **39.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:uncertain"; refs: 7966be5517ad4ee09eed0f6ad2b8578d
- **39.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:uncertain"; refs: 604b6a2753c24303adced687fdd29fd2
- **39.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:796; reason="lifecycle_state_not_applicable:uncertain"; refs: 5c5f28fd9c0841f89ce9762b6cc21995
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 968281ed221b4419bbb9b5215532c54f
- **39.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:796; refs: cdd933e46a6e47e1888f6093b96b5d05
- **39.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7655, identity=0.10, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:796; player_track_id="cpu-provisional:gga-1:blarglike:7655"; player_identity_confidence=0.1; entities=[]; refs: 97fd3d4f6d6541d2be790b4c7ffa19ac
- **39.90s | G2** Entity state changed: resource appeared; state="appeared"; refs: 733f041f8f364b3fb41ad7e85aa2c6ca
- **39.90s | G2** Entity state changed: resource appeared; state="appeared"; refs: 97c1c48f8dbc46f79d064b2650100db0
- **39.90s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9573bea9b76d4a4c8ca2ffb8bc4c2e2d
- **40.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:800; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 42.8s; refs: 973459aebddf412199bcbe2901ac18b5, f8c5ed88a5c2492e92912bc5b0c3c790, 22d76d11b5ae43f5b78e3f099bb9b1db, +5 trace refs
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 3a158fbf23fd4a9aade594c95da4563f
- **40.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:800; refs: fbbaf08250924afda40d3c1a5d9de72b
- **40.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11142, identity=0.09, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:800; player_track_id="cpu-provisional:gga-1:blarglike:11142"; player_identity_confidence=0.09; entities=[]; refs: bcdb5598e48b48efb828cf64e2467e8b
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 9e31c45fca634accb246fd635de1439e
- **40.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:804; refs: a8adb9e9d8df4daa832cda72157f0397
- **40.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11142, identity=0.09, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:804; player_track_id="cpu-provisional:gga-1:blarglike:11142"; player_identity_confidence=0.09; entities=[]; refs: 73a1a64c07734a47b0487c4aec53bf26
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: b525ac189b7f403b96b806315b09df46
- **40.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:808; refs: 2f99467f03f0432198af988b047dde47
- **40.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11185, identity=0.43, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:808; player_track_id="cpu-provisional:gga-1:blarglike:11185"; player_identity_confidence=0.43; entities=[]; refs: adfb43b2faa54abcbffc8213ba0fbc58
- **40.47s | G2** Entity state changed: player reacquired; state="reacquired"; refs: be29b22213d74898bfb33ac1b5197a00
- **40.47s | G2** Entity state changed: player missing; state="missing"; refs: 053e2f8b7ec64f91aadf60c22d474cce
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 12 times through 42.8s; refs: 172380720e1247f09a424c8485918cee, 6f3c0a4890b44cc6bc8e99603ff53dcb, c887abd288dd4cd987625a84b2671e55, +9 trace refs
- **40.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:812; refs: 6b28ae46775d4985828231cf396b8a62
- **40.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:11185, identity=0.43, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:812; player_track_id="cpu-provisional:gga-1:blarglike:11185"; player_identity_confidence=0.43; entities=[]; refs: 0a060ac5db314c8fa58cd330e4f6579a
- **40.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:816; refs: 957326dae2f1438bac02a95cc910ad8f
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dbed3e34767340749195c6bb9a042f67
- **41.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:820; refs: 38f920a30ab043bb916da21ed17d42b8
- **41.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.80, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.8; entities=[]; refs: a1169400560d4a93baa84f6750eace5b
- **41.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:824; refs: 9c6606f827974fe6b6a818b77ff19de5
- **41.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:824; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.83; entities=[]; refs: 21fc516c0a814a2eb2f84ef9bff10229
- **41.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:828; refs: 5eec6004ef7e4b22a59cb76c6abbf894
- **41.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.84, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.84; entities=[]; refs: d9808e2ef63b4cbf91acf8c0ffcdd890
- **41.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:832; refs: e493fea943aa429e8fbd1ff1c9074e98
- **41.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:832; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: c80640b5366f4ec8a41cb90b29d6cd59
- **41.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:836; refs: f9c173cda616434a89cfaa55a35ff4c4
- **41.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:836; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 97d35ac03a504286b5bfd576887e7822
- **41.87s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 723aca28375b45b3a7b970864faa896f
- **41.87s | G2** Entity state changed: player missing; state="missing"; refs: d5005c5e40d9413881f3480ea8734901
- **42.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:840; refs: 80b33e9d5b444038a5a77dee25af3d83
- **42.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 1b0e2d0bf5f441fd8051335f47399a3f
- **42.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:844; refs: e67cc860d1bb4bacb6efa4c8eeb0ec9a
- **42.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:848; refs: fb77be6acf9648768c9c7d3d8db434ca
- **42.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 570d63328f1743ddb863360b3449fdbf
- **42.44s | G2** Entity state changed: resource moved; state="moved"; refs: f457599801954b95b13bcb1a4804b4e8
- **42.44s | G2** Entity state changed: resource moved; state="moved"; refs: 396f6128b7ff468f834cbbe3282c39e7
- **42.44s | G2** Entity state changed: resource moved; state="moved"; refs: 42c941b871e04a108174a31506e6f957
- **42.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:852; refs: 145725014ed745c5b4ccc3554dbb788d
- **42.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 96682004938742eda69e8ef5e4848c51
- **42.72s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d6046241aa9540e79a8ec38f60d2b390
- **42.72s | G2** Entity state changed: player missing; state="missing"; refs: b890af09aff34b38bfe80e2dd8645368
- **42.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:856; refs: e7e11c2fb0594713a5084e8fa36e996b
- **43.00s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:860; state="active"; refs: c2531fc3dfdc4fd389c11da2de600cd2
- **43.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:860; repeated 2 times through 44.8s; refs: 23bb6181bab849d1a5cc1a7be4964879, 626d125be521408d81e3c76884c2add7
- **43.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:860; refs: 03abaa42b4b64917bc7a699da609c3e5
- **43.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 03c9d02ba89943d6ad5d23e86c09d6b4
- **43.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:864; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 43.4s; refs: 34c8a05bc1ce4bedb77b2b42217c986e, 5a5189286e564851ab339246ae0ed143
- **43.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:864; expected_effect="produce the documented effect of ArrowLeft"; refs: e9c3d34929ff4658891d24b76c0bc97e
- **43.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:864; repeated 4 times through 43.6s; refs: 70f1fe8980d7402297ec6e334300ee1c, 5d53731e13444c0f8f61e1c100c878f2, 5b750a6675484655be0fe689ad6760c6, +1 trace refs
- **43.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:864; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 12 times through 45.4s; refs: 095fce21b1a54f7e9c6f76699c3d82a1, 827e904494a8416e830ae7840df823ad, 36c3f5468e03438b97fd8b166cfe275d, +9 trace refs
- **43.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:864; refs: 2afe0253434e4cf7a964403ee9f78405
- **43.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:864; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: fdecc5e146264d25a93556987ae44623
- **43.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 397589204f8240af823f4c316a67d17d
- **43.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:864; valid=true; value=123; refs: 04c430be686a4a17863e5be5d7055d30
- **43.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:864; valid=true; value=34.0; refs: 2e86187af2de4d049dab670555c690a9
- **43.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:864; valid=true; value=2.0; refs: 4cda948ea1ed40f185853f0ab0940a0d
- **43.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:864; reason="extraction unavailable or outside expected range"; valid=false; refs: fb64bd40a8d74b2eaf016fa842c91bd0
- **43.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:864; reward=0.0; refs: a7ec1caabde945148d86a18623682668
- **43.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:868; refs: 2089cc8f62194b2b96f7cd822cb8c09d
- **43.55s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d88b7ab84a0e417e9ff48ceb43f6d939
- **43.55s | G2** Entity state changed: player missing; state="missing"; refs: a740dd9680af464b8502796af5b374c2
- **43.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:868; valid=true; value=125; refs: 1efe9e81cf634a968be0838cb5c2b851
- **43.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:868; valid=true; value=33.0; refs: cbe2c7e493b34bc6aa9c803c658e94b0
- **43.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:868; valid=true; value=2.0; refs: 7f1d3cf401d3420d88bde612f150a5e2
- **43.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:868; reason="extraction unavailable or outside expected range"; valid=false; refs: d57adf390c624b488cb4f2f4766c2f17
- **43.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:868; reward=-0.11176470588235293; refs: 8f8ac57be3144b1aae3756a79d968080
- **43.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:868; reward=0.0; refs: 656554dd654146c09e3088807b231d89
- **43.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:872; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 43.8s; refs: b47ff913b7bd438f8f38092bd0db8f69, d1b853fecd764567b1e2b6852de98cdf
- **43.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:872; expected_effect="produce the documented effect of ArrowUp"; repeated 6 times through 45.6s; refs: 17c464985689491a892f834b49223581, 470751cc37514c0eb110a81b2ec7239e, 1eeb40afb93146629080dfdc7476fdc1, +3 trace refs
- **43.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:872; refs: 97d8c48efc0046efba85d2b6e6839a59
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b6fe146ba3c04609aaa5073a2b80bfcf
- **43.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:872; valid=true; value=125; refs: 1dff4b9812da451bac6a7f84d4a50a30
- **43.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:872; valid=true; value=32.0; refs: 3d2fab6ec5d84a60b38d984ce7b6ed1f
- **43.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:872; valid=true; value=2.0; refs: 628264c69b0d4c7ea9379ed35ed5f1de
- **43.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:872; reason="extraction unavailable or outside expected range"; valid=false; refs: 67186f2db2a942a8ab65cb47d92bdfdd
- **43.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:872; reward=0.0544; refs: 2954844f3444407daee7dfa1db0e2d0d
- **43.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:872; reward=-0.11515151515151514; refs: bd99ef3f14844a2ca82e8dd91de48709
- **43.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:872; reward=0.0; refs: 1ca5eb99a4ae4237bb1c4b9a3587cbc1
- **43.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:876; refs: 16056c0fb7dd4dd3b6638164df1c5367
- **44.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:876; valid=true; value=123; refs: 0f8f78c59c0e44ff9e55c2a8b1e60243
- **44.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:876; valid=true; value=31.0; refs: bc880669344542068e113469c0ada592
- **44.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:876; valid=true; value=2.0; refs: a7e079f062a24ad79fd577c6838329e4
- **44.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:876; reason="extraction unavailable or outside expected range"; valid=false; refs: b697a624b75e48439a3d57a5b34fd665
- **44.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:876; reward=-0.11875; refs: c74e7674d563402a86773c5fb4f4bd99
- **44.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:876; reward=0.0; refs: df7f1ec2232e4b16b290ea7fba3b39b7
- **44.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:880; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 45.4s; refs: 1ff685b4615a4842a5648ffa27b4bd85, 9aa86f904f5843d8a4c8e839b8f2741f, a522ed35f0e148b29f76cedd32e7ca72, +5 trace refs
- **44.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:880; refs: 950fae5db2ed456e9a928e2b76096dad
- **44.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 9294efbbf6b442538b812cbd9b49c2b2
- **44.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:880; valid=true; value=123; refs: c3ed1100ce0d4d05992baa5825556475
- **44.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:880; valid=true; value=30.0; refs: 19ea838de23247b8a777eaa63d239514
- **44.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:880; valid=true; value=2.0; refs: fe69c15e1e634ba4ac8b54e6997c97a8
- **44.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:880; reason="extraction unavailable or outside expected range"; valid=false; refs: 3e35f967862a4525987c26480bf020aa
- **44.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:880; reward=-0.0544; refs: 0db427375ea749f89d89dacc3aae7024
- **44.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:880; reward=-0.12258064516129032; refs: d3a4b25903cc4f44bdcba8e268cac53a
- **44.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:880; reward=0.0; refs: a82ee3abd26144f19f5b25fc07baf28b
- **44.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:884; refs: f68534fe57ed413c86333d31a5e42d47
- **44.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 470064dee14a42d986e57fb5c97a99a9
- **44.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:884; valid=true; value=127; refs: 11b1216fd5cf4a259621ec9d4bfd300b
- **44.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:884; valid=true; value=29.0; refs: c132e33044744448a505c93b9c209383
- **44.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:884; valid=true; value=2.0; refs: 081202b5fff7430ea2d7b3fa650a3e9d
- **44.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:884; reason="extraction unavailable or outside expected range"; valid=false; refs: 5073fe30d8ad4c94b6b7ea8fd39e95ec
- **44.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:884; reward=-0.12666666666666665; refs: 195897c23a854a7ca96af720fcf3bbc9
- **44.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:884; reward=0.0; refs: 29fb594aeb13417899d589c75621609b
- **44.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:888; refs: 0082d1314ad64d59bcdc982050f42371
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 6a5758a57d294c35ab43b7ebb6ad812c
- **44.43s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 23fb864a4fa24cc3868c970b60a3acfd
- **44.43s | G2** Entity state changed: player missing; state="missing"; refs: 559e85e26b3c43a09aa7472a14f16fbc
- **44.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:888; valid=true; value=127; refs: b30fb3d71e094bd8b213ff45d3e28d29
- **44.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:888; valid=true; value=28.0; refs: 95684be564ce4787bdd779353a0b638f
- **44.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:888; valid=true; value=2.0; refs: d0c88016c59e401bb9b6ce5b432d91da
- **44.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:888; reason="extraction unavailable or outside expected range"; valid=false; refs: 56dc87ad2b5a4fec9557c0b0e6084dc5
- **44.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:888; reward=0.10708661417322834; refs: 9432984b5ac845509282875874c8d319
- **44.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:888; reward=-0.13103448275862067; refs: 68095552df91438d80e4abf5fae1995d
- **44.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:888; reward=0.0; refs: 8e9c189b28d2416ba453bc4e8e271afe
- **44.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:892; refs: 716198225e5f40e3ab3370532f243693
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 41c0acf07d534d31a04d74399548d029
- **44.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:892; valid=true; value=127; refs: e32f5540a5714738af16a4890de574b9
- **44.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:892; valid=true; value=27.0; refs: 18305cc44baa4551ab2688081de924bd
- **44.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:892; valid=true; value=2.0; refs: 19099e7f77f046ce99dc8a2dd8c1ae11
- **44.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:892; reason="extraction unavailable or outside expected range"; valid=false; refs: 25c21c28d11845c0b6bc27226022b5c5
- **44.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:892; reward=-0.1357142857142857; refs: cdd84868919b48fc869375588503ddc5
- **44.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:892; reward=0.0; refs: c647c7cf90fa48c7a798f2007d9b01b7
- **44.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:896; refs: 8fb8b0d646db44e6a1ae5ec45d1458d9
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 0a9b82e9c7c64d10b50fc7a5cfc325b0
- **45.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:896; valid=true; value=127; refs: 8921c43382974892974360237457b2e4
- **45.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:896; valid=true; value=26.0; refs: ad0f1664b6444370a0037c43d1ee4a6a
- **45.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:896; valid=true; value=2.0; refs: 2c578deac5164195bd813fb71879c6c6
- **45.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:896; reason="extraction unavailable or outside expected range"; valid=false; refs: d98b3ba89fb5443d9c9d032835c38858
- **45.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:896; reward=-0.14074074074074072; refs: f170c7416cfb4f54932645939eee46b6
- **45.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:896; reward=0.0; refs: 2f865958f0e94f3d9ab051c2128a41af
- **45.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:900; refs: e5f35728132e4926a3d49da0b91679b3
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c8815b5636cb44f4afadab70aa1eabcb
- **45.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:900; valid=true; value=127; refs: 32fdb10e679c490489d1c00766768de5
- **45.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:900; valid=true; value=36.0; refs: f18c5129d24c4bc8bcabc1dd7a7f4266
- **45.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:900; valid=true; value=2.0; refs: 1530cb1b909d41d7b8a0c4caca0c196d
- **45.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:900; reason="extraction unavailable or outside expected range"; valid=false; refs: 4c6568175b2e460f85afdfd6aa831f71
- **45.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:900; reward=0.95; refs: 27521c8890e040d9baa3160f86838612
- **45.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:900; reward=0.0; refs: 797df6b1d98548db86835a2b50e2432a
- **45.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:904; refs: 3cb823ed84cc4a3a93cbe20ad49512cd
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 09771f91b5374550840e8612650a807b
- **45.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:904; valid=true; value=127; refs: bd8c2993f8d34420bf57f3f5bb390d51
- **45.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:904; valid=true; value=35.0; refs: 8ba11bccdefc4ac78979c584d7a927db
- **45.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:904; valid=true; value=2.0; refs: d5ec34566193451490fa201b6bed53e2
- **45.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:904; reason="extraction unavailable or outside expected range"; valid=false; refs: 18d97054e96d4929b75bfcad573b83d3
- **45.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:904; reward=-0.10555555555555554; refs: 409aa9c3236e4ac1a0e0383a227723a2
- **45.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:904; reward=0.0; refs: fcc8de6f16444f91be660061857f9122
- **45.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:908; refs: 079c606114fd48ecb2bfa3e2cd2a1960
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1ec3889019814c61911011d18b104165
- **45.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:908; valid=true; value=123; refs: c6f7fa368d0e420e966980c8c4549686
- **45.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:908; valid=true; value=34.0; refs: ee2835759d7c426f9fc627bfba5ace4f
- **45.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:908; valid=true; value=2.0; refs: 1b94fc25310d4d57b4ea55684d233b29
- **45.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:908; reason="extraction unavailable or outside expected range"; valid=false; refs: 76e45904aaef4035825ca5189cf6fd6c
- **45.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:908; reward=-0.10857142857142857; refs: 1ee1c842b7ee4b13ba11a18ba43d8199
- **45.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:908; reward=0.0; refs: 98a100a8ca764963a72b18cbd01a19eb
- **45.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:912; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 47.0s; refs: 6e55278f5bab478eb6e4defbcb20f9a4, 0de042b51f0947049964aa8bbbb679ce, 2ad0baa287764dfb9c7aa09155b311e7, +5 trace refs
- **45.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:912; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 47.0s; refs: e2d1873eaab84122bbbe2e32d350885e, 39e2c20218c444798c09bdce9297d22f, 0a3fa820ccb5417c8c9bf1f9142d480b, +5 trace refs
- **45.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:912; refs: 887cc2360c4e4c97803cdd7392440e1b
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f646330b3f2143d287e6d2370228598b
- **45.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d1adacd1ab824d87864e97fb5bffedf2
- **45.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:912; valid=true; value=123; refs: eee7d06487344b0b93285f392f0e8191
- **45.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:912; valid=true; value=33.0; refs: 86ed9e5d0b964b75a0e852d52720e445
- **45.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:912; valid=true; value=2.0; refs: d650d1ce33094f7b81d21eb4974de18e
- **45.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:912; reward=-0.10708661417322834; refs: 768962eea6cf4dc39067542cce053787
- **45.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:912; reward=-0.11176470588235293; refs: a441e88d53ff462d9d13bc933a9cda52
- **45.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:916; refs: d7438cf4328c4d0aa5a3078ba24accae
- **46.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:912; reason="extraction unavailable or outside expected range"; valid=false; refs: 814816292eea432da4f02d6c01a19b62
- **46.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:916; valid=true; value=123; refs: 03fd0de4fc614c34a0392f211135ff13
- **46.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:916; valid=true; value=32.0; refs: be8981452f494b46a356edd84e0c9923
- **46.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:916; valid=true; value=2.0; refs: 94e47b1809c14d1db165ee3e2522b15e
- **46.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:912; reward=0.0; refs: ea585010298c4f6b8c25096ee632145c
- **46.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:916; reward=-0.11515151515151514; refs: d5efbb26df4c45d9ac0280d09a20758d
- **46.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:920; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 47.2s; refs: 89f52b1510ee4e27b772eae033f720fb, 54b76e2833a143f8b1e00743a7f3f758, 6149eb0b050a440ab3919b4b76cb8333, +1 trace refs
- **46.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:920; refs: cf05832d94c244e0bbaa63ce8f6097ea
- **46.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:920; valid=true; value=123; refs: ccf6acddcbcc4c71b3eb499ba6eef6c3
- **46.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:920; valid=true; value=31.0; refs: 63a7e31b5806466a8b3b8d14fbae31ac
- **46.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:920; valid=true; value=2.0; refs: e63dc2e3861d49cab17121aa0ba4856f
- **46.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:920; reason="extraction unavailable or outside expected range"; valid=false; refs: 873984e9cb2949c7bdb03d30a840c0e7
- **46.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:920; reward=-0.11875; refs: a63500d0eb854760b46a583da5d40c47
- **46.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:920; reward=0.0; refs: d1070c64bdba4adf8e2ee37bf88d9482
- **46.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:924; refs: aa40bd37828d4ceeb585411d35b637d8
- **46.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 617039d3be7649a1a01ffbee54f0281a
- **46.39s | G2** Entity state changed: resource moved; state="moved"; refs: 8a776e9ed5174143bf72b25003aca74e
- **46.39s | G2** Entity state changed: resource moved; state="moved"; refs: 26fad7f2ebed4463a8718ab95aa11849
- **46.39s | G2** Entity state changed: resource moved; state="moved"; refs: 743d5028700c4d17b46210fe043171a9
- **46.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:924; valid=true; value=127; refs: d44cd8973ab942f4abccd04fc9713c41
- **46.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:924; valid=true; value=30.0; refs: 6449d58dcf0f4eed9803363aa6d68b67
- **46.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:924; valid=true; value=2.0; refs: 96309b1e97a140238eefcaf7adf4b506
- **46.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:924; reason="extraction unavailable or outside expected range"; valid=false; refs: a592de013eb847fcac3e55cd441bd925
- **46.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:924; reward=-0.12258064516129032; refs: bac6517d14574093ab8f745764f61da2
- **46.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:924; reward=0.0; refs: f236b635442a4c999345b72ab638d548
- **46.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:928; refs: a4c916b5bc354ffb8a848be848aff685
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b41522465b7b4c9784b556422582f10e
- **46.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:928; valid=true; value=127; refs: fc31b942c78a4884aa9a08acaa11f909
- **46.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:928; valid=true; value=29.0; refs: f67abacc7a28438193a056abbac92167
- **46.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:928; valid=true; value=2.0; refs: a0ceca6e2a1b46fb80fb8fbe5337a4a3
- **46.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:928; reason="extraction unavailable or outside expected range"; valid=false; refs: 581d053d85c04d5c9faf56fc2a5c134f
- **46.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:928; reward=0.10708661417322834; refs: a9c48544b3444f76be950a5f439db070
- **46.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:928; reward=-0.12666666666666665; refs: ebe484b297674956b0a5c0690a3d3d5a
- **46.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:928; reward=0.0; refs: 6e36f5d2734d42ab85927efc58b01db2
- **46.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:932; refs: f7b709c618404a6781631c2f64998a0f
- **46.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:932; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 0ed6e715c7754587abd959bd2b6a6a39
- **46.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:932; valid=true; value=127; refs: 434f59d8f2df493493b1594640c906d8
- **46.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:932; valid=true; value=28.0; refs: 81cce44a15b44eabbc998477a9fa7621
- **46.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:932; valid=true; value=2.0; refs: f800293ad283406496afe3379b1e3949
- **46.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:932; reason="extraction unavailable or outside expected range"; valid=false; refs: ae4f999cfd184f4db9ee1421fdcf4d8b
- **46.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:932; reward=-0.13103448275862067; refs: a5bd1e7c6732408db037f01258325224
- **46.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:932; reward=0.0; refs: 48eff5fa030f4ab386ea076d3b740599
- **46.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:936; refs: 3343ef1ad6154f3ca1635ee0a287c935
- **46.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:936; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e83ae3c073df45159b0b635a3f21ba2a
- **47.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:936; valid=true; value=127; refs: a2baa96e6799471d9b6d911e238a32e7
- **47.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:936; valid=true; value=27.0; refs: 2c690367620a451c8c625fd2b6d2c40d
- **47.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:936; valid=true; value=2.0; refs: ab21f4e8c92a4cb199aa0f759a3f30c8
- **47.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:936; reason="extraction unavailable or outside expected range"; valid=false; refs: a3a08726859544779dc7f5ab03709aac
- **47.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:936; reward=-0.1357142857142857; refs: 31062f20cc02458eb073fec97e25c2fd
- **47.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:936; reward=0.0; refs: c60e93cdd6a04742bdfc072c6edb9710
- **47.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:940; refs: a399cf18817f4b738fc271ef109cb1fa
- **47.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:940; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: e60865e883eb483797a52a4604d47259
- **47.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:940; valid=true; value=127; refs: be337c1c06b84783958e0a681f9bc05d
- **47.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:940; valid=true; value=26.0; refs: 1fec5dcaa0c04094afd7f178e323a604
- **47.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:940; valid=true; value=2.0; refs: c2fff080c0e747378aa6d9795e74d431
- **47.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:940; reason="extraction unavailable or outside expected range"; valid=false; refs: f576a96c085e41359980cc25b35b7955
- **47.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:940; reward=-0.14074074074074072; refs: 90633dde71634306a6d35601f14478d8
- **47.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:940; reward=0.0; refs: a0197eb00bb248d2b2ddcd6554d8c48a
- **47.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:944; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 511d1fad4255490ca8c04211b5db35f7
- **47.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:944; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 9c12e64b0a874fc19cb1efcd19f41645
- **47.20s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:944; refs: 0de0b70ab7d14d55bf0c455906cbec03
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8e0ceacd12854e9c8e06e04e5c7202ce
- **47.40s | G4** Physical input dispatched: ArrowRight; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; refs: 8866d3f119bf42fc845c0a83053fa7b9
- **47.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:944; valid=true; value=124; refs: c46425fad0a54ec9a5a72b25264e293f
- **47.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:944; valid=true; value=25.0; refs: e5c4b7e3ac61406f9607c6d02b95dddc
- **47.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:944; valid=true; value=2.0; refs: f2d40650bccc42ffbee04ec3a5c22f56
- **47.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:944; reason="extraction unavailable or outside expected range"; valid=false; refs: 5b179fb3e83a466daddd186c9112aab2
- **47.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:944; reward=-0.14615384615384616; refs: b4acbd383b9242eba3a42e49ab9596fd
- **47.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:944; reward=0.0; refs: 62385d92b75c44a29aeac518cfc0cc66
- **47.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:948; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 47.6s; refs: 7515c5bea1c8488d968832c10f917a78, efa885485197443880fdbccf489957b8
- **47.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:948; expected_effect="produce the documented effect of ArrowRight"; refs: 2ba1518ed16a4e97bced722b841607e9
- **47.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:948; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 51.4s; refs: 374a014088604350b7e942a7b3b670fe, 2ad1577bf4b948d78504efa182a9cd78, 970682ab913347948eba484cbeb55512, +18 trace refs
- **47.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:948; refs: 384574e1093d4d05b06ead93ac12e963
- **47.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 56878cc5f04e44529cf2601fbed100bb
- **47.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:948; valid=true; value=123; refs: f634829fb8824e81bbefe228e00f68bc
- **47.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:948; valid=true; value=24.0; refs: 72cb89d6670a4aa68c492502ef0523a5
- **47.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:948; valid=true; value=2.0; refs: b92634d13bb14b00944d70cbd7567503
- **47.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:948; reason="extraction unavailable or outside expected range"; valid=false; refs: 7d9324bb3a4b452d95be1e634f338761
- **47.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:948; reward=-0.152; refs: 209f9e9910d1490cb056a8bc91829136
- **47.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:948; reward=0.0; refs: 8fed2c4dbe1449bbb04d5e9d3e41a925
- **47.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:952; refs: 79587a067d77421eb79872a5a0ad0b3a
- **47.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:952; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58a3d1dcf31443158e085819907c2e0a
- **47.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:952; valid=true; value=123; refs: 82e0ef14af8345348ece01cd25b301ce
- **47.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:952; valid=true; value=23.0; refs: d048c214d55a4b76954b9a2c84bbad9d
- **47.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:952; valid=true; value=2.0; refs: 58936177ffa5490195477829263f509e
- **47.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:952; reason="extraction unavailable or outside expected range"; valid=false; refs: 45b0dc562d054292832e07154e804480
- **47.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:952; reward=-0.10708661417322834; refs: 776ee99294224f829694489655e25533
- **47.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:952; reward=-0.15833333333333333; refs: 538b8fbd03b844f5b04e61c29b53d6fc
- **47.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:952; reward=0.0; refs: 4cbfcc0d7ba1464dab0baae34bc82cb9
- **47.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:956; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 12 times through 50.0s; refs: f59940fee09a4552b51d7dbb03f5ea6a, 3193f84afbde4eee88e13c726dd959ca, 87876d414ec340e1ac994e7e2f117c3e, +9 trace refs
- **47.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:956; expected_effect="produce the documented effect of ArrowDown"; refs: 43ccf2528629457d821d2d330d1ef9db
- **47.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:956; refs: ab4416c690bc45c598a83b3045a35435
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9db2796053394dc5b9fb6597754acd5d
- **48.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:956; valid=true; value=123; refs: 76532e1d8a1140f0a3ae075682aa8eb9
- **48.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:956; valid=true; value=22.0; refs: 50357f44107d4670b66d093b604007b4
- **48.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:956; valid=true; value=2.0; refs: e381562e1fce495f8b677122fc31d9e9
- **48.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:956; reason="extraction unavailable or outside expected range"; valid=false; refs: 44af3408df4942ba87dd0a12e14676e8
- **48.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:956; reward=-0.16521739130434782; refs: 41e116bf7ac34644b50534aa290953e9
- **48.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:956; reward=0.0; refs: e8253bfc55d04b7dbf201c0e056c454c
- **48.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:960; refs: c3ddb8516c784bdfa25e63a2181e8482
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bc1d3902e9d34a20905385691928dc05
- **48.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:960; valid=true; value=123; refs: 65e98ea7f027438299413d84aa8a7f0b
- **48.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:960; valid=true; value=21.0; refs: 105f8585669b4bde8e33b485740bc998
- **48.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:960; valid=true; value=2.0; refs: 4789bba338b045c8b2f529f9f5b9aaf5
- **48.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:960; reason="extraction unavailable or outside expected range"; valid=false; refs: f82edd37056b40448ecd78bd6ffff8e1
- **48.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:960; reward=-0.17272727272727273; refs: 72a258ad86654cc587e21d426a130ebd
- **48.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:960; reward=0.0; refs: 6dc776762045443b9a79db227a18614e
- **48.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:964; expected_effect="produce the documented effect of ArrowDown"; repeated 9 times through 51.6s; refs: 372e43b0287e4ababc9284d6fda43b60, 9fea388780664e0da8bc873daed67e1c, dec3144251c149c8a2b7eef9c3476de2, +6 trace refs
- **48.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:964; refs: 1d7d359c6a454676b8d5eef2eecd7952
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b10e5b14a4b24a61a8c45fec520489d7
- **48.31s | G2** Entity state changed: resource moved; state="moved"; refs: 5c706ab4403c46c99febfa1b71a86475
- **48.31s | G2** Entity state changed: resource moved; state="moved"; refs: c9a85cd7770d4e91a06fb972ca938019
- **48.31s | G2** Entity state changed: resource moved; state="moved"; refs: d07d76712f3541b09de39e21a6894048
- **48.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:964; valid=true; value=123; refs: 0a058ba593ff40c28742e780648d6126
- **48.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:964; valid=true; value=20.0; refs: e9798ef8b3fc4d20a11b587a5bc2ace2
- **48.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:964; valid=true; value=2.0; refs: 5dd5088c7cc2486788e315fe87676782
- **48.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:964; reason="extraction unavailable or outside expected range"; valid=false; refs: c4fd53fd06e44b97931d31008d56fb7c
- **48.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:964; reward=-0.18095238095238092; refs: b0987503b6e544bba82b793fcdc5ba16
- **48.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:964; reward=0.0; refs: 4cd9a99365964677b1b3a65eef73585e
- **48.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:968; refs: 9722734e5fea4d3aaa3a592ba12b1e41
- **48.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:968; valid=true; value=123; refs: f510e476c4ab491c905b44e0b13dce83
- **48.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:968; valid=true; value=19.0; refs: eb33b5875ac540f5ad22681356b768ac
- **48.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:968; valid=true; value=2.0; refs: 79dc5d89e48549d1855e26d006790088
- **48.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:968; reason="extraction unavailable or outside expected range"; valid=false; refs: ea9d127f45624b6aad62af7f6ed45a09
- **48.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:968; reward=-0.19; refs: 8b4e9d4324114155b5d8e40bcf261044
- **48.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:968; reward=0.0; refs: ea5bce6af95a4a4cbb81be2108c086a2
- **48.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:972; refs: 7f76914a54a14602af7a7fada88b837c
- **48.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:972; valid=true; value=123; refs: d6c8a06b2d124bf8aedc1fc87ec179b5
- **48.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:972; valid=true; value=18.0; refs: 1b4343faaadc410ba9c4fa1f63264acd
- **48.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:972; valid=true; value=2.0; refs: 04fbda8ed730478fab4597c74ab2492c
- **48.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:972; reason="extraction unavailable or outside expected range"; valid=false; refs: a7bbb820685e422f94ee25a2ce1f875e
- **48.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:972; reward=-0.19999999999999998; refs: c78ce4c8a8f9431891cd31fe57965c55
- **48.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:972; reward=0.0; refs: ec5858b53291478383926195fb627888
- **48.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:976; refs: a6221e43034a46d192909e0c71423ea6
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2f1f460d60aa4e93913626552161e686
- **48.90s | G2** Entity state changed: player moved; state="moved"; refs: b93c4a37f1aa46a5a0b0bb9ce55a9e09
- **49.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:976; valid=true; value=123; refs: 39e70f511a304615954cede07e49a5e3
- **49.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:976; valid=true; value=17.0; refs: 7418b8d9f62c4b08b4feda7ed046eb79
- **49.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:976; valid=true; value=2.0; refs: 29a02461671b44be945af875d36ab18c
- **49.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:976; reason="extraction unavailable or outside expected range"; valid=false; refs: e77bb26b4b884e2fb341dd0d3f9e45eb
- **49.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:976; reward=-0.21111111111111108; refs: ae6edd16fae0427b966fdac7c770ea1f
- **49.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:976; reward=0.0; refs: 09b7f5654d364ac8aba5f61fbdc02f92
- **49.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:980; refs: 2a05be80ab1d495c9555bae8e8dce787
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 03f80ef759314deebf7150bb3994178c
- **49.17s | G2** Entity state changed: resource moved; state="moved"; refs: 921db1e84cff41ab8483e77201e0d7b3
- **49.17s | G2** Entity state changed: resource moved; state="moved"; refs: 3c5348c1e1cb43ba852e37c270c0ae0d
- **49.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:980; valid=true; value=123; refs: 7e3bde9575c1444092e979c36a5e079e
- **49.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:980; valid=true; value=16.0; refs: e8bca86570f14f24be7aa2a0dd57a85f
- **49.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:980; valid=true; value=2.0; refs: 5998337838274cc0bd6c4da4eb9a9b09
- **49.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:980; reason="extraction unavailable or outside expected range"; valid=false; refs: e879aee2d8b94b418f8f5d5fce0a07e0
- **49.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:980; reward=-0.22352941176470587; refs: 9626cfe7befe4d4fa672dda2d66d1d90
- **49.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:980; reward=0.0; refs: 190dd3f6559d48a19fd7614cdcd7b494
- **49.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:984; refs: dd62df92128e4293aacdbfeda6e627ea
- **49.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13752, identity=0.06, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:984; player_track_id="cpu-provisional:gga-1:blarglike:13752"; player_identity_confidence=0.06; entities=[]; refs: 6dfa8973a1d44e12b6e8c26679dad867
- **49.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:984; valid=true; value=129; refs: c05c8791f191462196e81439ccc57c1f
- **49.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:984; valid=true; value=15.0; refs: fe75f313604a4966a6f1221374d2ffeb
- **49.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:984; valid=true; value=2.0; refs: dbd433f172434d77ad6fc9cca7aacc71
- **49.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:984; reason="extraction unavailable or outside expected range"; valid=false; refs: be7388f9b8734ec3b3421748be8e44eb
- **49.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:984; reward=-0.2375; refs: 1238584bd13745668000fa9aefda75eb
- **49.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:984; reward=0.0; refs: 1442fb4b5d1b495baaf42132375b949c
- **49.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:988; refs: a30e0a0e85bf47f8ad5100640fceed2e
- **49.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:13752, identity=0.06, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:988; player_track_id="cpu-provisional:gga-1:blarglike:13752"; player_identity_confidence=0.06; entities=[]; refs: b297c924480e495c9cacd0801832f4b3
- **49.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:988; valid=true; value=129; refs: 71653965f6dc48c498aac1816ffe3fbc
- **49.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:988; valid=true; value=14.0; refs: 0ce223d5a97840eaa07b8b23fa76838e
- **49.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:988; valid=true; value=2.0; refs: f2b8a1ebef9d460bbdc39fcbfcba553d
- **49.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:988; reason="extraction unavailable or outside expected range"; valid=false; refs: b365598fd43d44418ed3806eaa25aa09
- **49.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:988; reward=0.15813953488372093; refs: bbc3d91a4c554d69ac1667157786a628
- **49.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:988; reward=-0.2533333333333333; refs: fd97a6487500445ba74d2c6c62e34069
- **49.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:988; reward=0.0; refs: c7f2f965781b4cabad45eac0b6193759
- **49.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:992; refs: 7f16443e818e49cf991b5ce4a2bef733
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: ed1f3fe6564a4ff89cfa22212db3451e
- **49.73s | G2** Entity state changed: player moved; state="moved"; refs: f65caebc123a48799766717602ed01a8
- **49.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:992; valid=true; value=129; refs: e809ab8182d641b89e6c8ae811e72437
- **49.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:992; valid=true; value=13.0; refs: 0b60c5f2bd9e412bb82210d282c0c5bf
- **49.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:992; valid=true; value=2.0; refs: f488bcbc1eec4faaa304ed1511da4843
- **49.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:992; reason="extraction unavailable or outside expected range"; valid=false; refs: d84ab3316091427795fea5e46ddef03d
- **49.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:992; reward=-0.2714285714285714; refs: eb815fa6b93e4a85899ca57f067bd62f
- **49.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:992; reward=0.0; repeated 4 times through 50.4s; refs: e990175bd7d04f06a49d34e66c7bae17, 9c367fea43ef4cf1badf82949a4c1639, 6f011c9e368844a4944deec7228dde63, +1 trace refs
- **49.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:996; refs: 447d2c6d86ef44f19891729a30d562ab
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; valid=true; value=129; refs: c7807de636b94a9f994d8822336cd8c1
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=12.0; refs: 130b85318ef24fa4b6df1507518d3a03
- **50.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: 077f821cd2b048d9a6a340a8f3b3a9ca
- **50.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: aaf7f1df17df4ccda6c46eb5b8252559
- **50.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:996; reward=-0.2923076923076923; refs: fb6313a736b2453bae3502c7cdd85283
- **50.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1000; refs: 2948b5dd27bf4cdeb7cddbb130c6df8d
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9b3be16d3646420ab4f72fd88209ed78
- **50.02s | G2** Entity state changed: resource appeared; state="appeared"; refs: c4f859c7869c4c0a8415fedd4f71a26e
- **50.02s | G2** Entity state changed: resource moved; state="moved"; refs: d39640cce9aa4907ba0d41bddb96a069
- **50.02s | G2** Entity state changed: resource moved; state="moved"; refs: 708e6a402b244fcd8378a77f49eae617
- **50.02s | G2** Entity state changed: resource missing; state="missing"; refs: 489c1af57c084163996e8ebd101b40ea
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; valid=true; value=129; refs: 3c996f0fe3fd4e1f9f8be716e167c8d6
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=11.0; refs: b2bdbe835d2e436da6b708ce5a46795a
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1000; valid=true; value=2.0; refs: d740bcbf12e142fc96c6c11f17b70fd7
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 2a8bbfedd27647179f0e5cae8860d2e4
- **50.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1000; reward=-0.31666666666666665; refs: 88669b13fbce4a1a8f19987284dfb456
- **50.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1004; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 50.4s; refs: f7d145d041e04eca9efb37208492b6c8, a49537ecd2b64cc1ae9377fd5f32ebdb
- **50.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1004; refs: a875728babae4eabb9b524c651d09efd
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 38a4f0a27f6f4db58b0fba70b908c044
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; valid=true; value=127; refs: 68faaac5ecff47e4bf1ea4b47a75125c
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=10.0; refs: 3e3f4aad7a5c40e491217a385cd04ace
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; valid=true; value=2.0; refs: beacdbff79dd4aacaf9271ead2df8407
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: d7c5578b4792429481d74ef146ac46b9
- **50.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1004; reward=-0.34545454545454546; refs: b400c57db95c494fa7bbdfcb8c9f89ea
- **50.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1008; refs: 5c4f460faf344010a88f0073bfa173a1
- **50.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:4, identity=0.79, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:3daff69e03:yellow_robot:4"; player_identity_confidence=0.79; entities=[]; refs: b63d68ad59bc41e2a7dfd9620a460478
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; valid=true; value=129; refs: 9a2cbf79cd344f34aadb16ed7cf84c5e
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=2.0; refs: b2d1f27886944ed7933e99f452862089
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; valid=true; value=4.0; refs: 6156aea7ca7648b6b18f20b7d2e74e66
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 314714b8ae404da8b75af1ab6931a3e6
- **50.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1008; reward=-0.95; refs: ddf57d08fd6d49c5b9470ce87fafed21
- **50.60s | G6** learning.objective_reward: floor; obs=gga-1:blarglike:1008; reward=0.8; refs: 2a37c7fc504a48b69613dce516fcd397
- **50.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1012; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 3 times through 51.0s; refs: 00e6390ba0744cccae863a80dcca5300, ca72bea66a4c4b879f5470c2e75d9185, 78f60d8a15a24d13a792f2ee61620d03
- **50.60s | G6** Learning update: context_invalidated; obs=gga-1:blarglike:1012; reason="contradictory attributed objective evidence"; repeated 2 times through 50.8s; refs: 5b039cd231cf4c36b6590f54409b2b3b, 4e3ae5333ce04edb8acce5398d88a4bf
- **50.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1012; repeated 2 times through 51.2s; refs: 77498b4fd5d4453db2933a41d2ee6025, 4b7ab6da198347fc827c4f1044fa220c
- **50.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1012; refs: 69ba8c9c7d1c4d91b312d277cf02780a
- **50.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1ea590b4e2404686b6707c1548491d55
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; valid=true; value=127; refs: d580c28ea6764c7782e072fe0856d5f1
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=8.0; refs: 4f1cabe4d11146be90404aad375231de
- **50.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; valid=true; value=4.0; refs: 424b07bf97394b79b42b7c73b59c9ed3
- **50.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1012; reward=0.95; refs: 8f765d44f1934fb69259886dd223ac0d
- **50.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1016; refs: 3c2107058f3144f992e96ccbf303e94b
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 40ec0421301a4266b8356e3a0ac82288
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; valid=true; value=131; refs: 1b4510fc7fe04d2baeb38f013c7a0745
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=7.0; refs: 0214073b28434ff6b53db5e924c46f58
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1016; valid=true; value=4.0; refs: 2b062490c82a49d599e58b1970f4ecc6
- **51.00s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1016; reward=-0.475; refs: ae104d415b1d45308477c78959e24015
- **51.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1020; refs: d0d34ad0a081469eafb55a58eb196c19
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: efecec58056c44b3acc04bcb0b63b26a
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; valid=true; value=127; refs: 52edb644666f4631b530d6a49f884cb0
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=6.0; refs: ffcbab0af6ca431eb9e32090e5f56339
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; valid=true; value=4.0; refs: 15ecdd5fe1f342239324cd1fa5254206
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: d0a74ad464c846e39f7ffccb204db0bb
- **51.20s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1020; reward=-0.5428571428571428; refs: 8321819a9d214d85bd0efc3862da8158
- **51.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1024; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 51.4s; refs: 08480610379d4c00a9e55bfc15f7fe24, 6edb4689a606418882a3d251dba458a3
- **51.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1024; refs: 687b7bb60c5e405692ce8da31fbb456f
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4598a0c3fa8b4c99b1d66480c749effb
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; valid=true; value=129; refs: 46448ad696364c05b0360abedab81dc3
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=5.0; refs: 589403e542c24cf19fd66654481dfd41
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; valid=true; value=4.0; refs: 1bd6535657ac414397a70f7d314d450f
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: ab321b5f271c4816b3f4dfae239f3547
- **51.40s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1024; reward=-0.6333333333333333; refs: 8ce0fb9b215a4badaf2c0f5ae86c0c74
- **51.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1028; refs: fda4c2701f8044f08e91d706030e5358
- **51.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1028; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 03b1f24cace94456b18e296400a7e4d7
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; valid=true; value=129; refs: 416107f858fa46ffb489451110b2f688
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=4.0; refs: a8053073266b48fc9c3d5ef5b3e6a9d1
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; valid=true; value=4.0; refs: e9b5e70d22e5407abd6001b3d6058ec1
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: 59d22adc3b2e43dcbb2cda6fcb1148f3
- **51.60s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1028; reward=-0.76; refs: 3080291f35314f09ade3570638797685
- **51.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 51.8s; refs: f9481962a7ff4ec7bfbbba5e1cf923ee, baef023854794cd5ab2e393b7b3611d7
- **51.60s | G6** Learning update: context_reused; obs=gga-1:blarglike:1032; repeated 2 times through 52.4s; refs: 6374944a9d8449e9883e6e0e17ae4340, f5bd51528cbb41958246f71bfea0184d
- **51.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1032; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 51.8s; refs: 0035e42754c646d68e28e4d019be7bdc, 3eefcdceef414f54862c83a5fb15de03
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 24cf8b9e66e54754882a9ba41e685ce2
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 9ca2753c955247f2a4f84eb5f572dcda
- **51.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 9d3587cf508442768e419b1f38df617f
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; valid=true; value=129; refs: b92ff2ffcbbf409eae98802378e17cd7
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=3.0; refs: e8b8657081a845f4bb4bb5e384977dbc
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; valid=true; value=4.0; refs: ef15489300e848e88a10c031ea5fb758
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: ea3581694dc84ba0bcbfb0324915842b
- **51.80s | G6** learning.objective_reward: battery; obs=gga-1:blarglike:1032; reward=-0.95; refs: 6daf0573d050432ab807e115591b669f
- **51.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1036; refs: 2d729e5d58b24b58bccbc6941c061430
- **51.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 35c59f51ff5f4b07b9c3db2718ff7d98
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; valid=true; value=127; refs: 1cecd87955ff4307b3898390b9a26063
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=2.0; refs: 8de64cf296c14a2e985eede2b7312281
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; valid=true; value=4.0; refs: 6cd2648c02264176a6b4e638e09193a2
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: e6d82dc2f440425e92ec19f7b1c5ab7d
- **52.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1036; reward=-0.95; repeated 3 times through 52.4s; refs: c189ad30d82c44279b1b8b8f7b8075f4, cc2585bbc70b49b88ead86f0eca25705, 5e76c8099f1d4f88be91a17ab50792f0
- **52.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1040; behavior="follow target:orange battery:primary:entity:dfaec9c4f6:orange battery:5"; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; target_id="entity:dfaec9c4f6:orange_battery:5"; visual=appropriate; refs: 0bf3a6bccaf34d5a91e5e7e7124a9b0f
- **52.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1040; expected_effect="produce the documented effect of ArrowUp"; refs: 42d4a73c85e7491aa4e463842cba22d0
- **52.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1040; action={"params": {"hold_ms": 200, "key": "ArrowLeft"}, "tool": "press_key"}; visual=appropriate; repeated 2 times through 52.2s; refs: 90731a7a35ad4ddb94093b172bedc949, 245532da32d047c1b09c78a8647149cb
- **52.00s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1040; refs: 5ff789547098410d8a0b594579022984
- **52.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: e4d7cde9698849d2882fb7b4b5befa27
- **52.20s | G4** Physical input dispatched: ArrowLeft; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; refs: 484f555a625c4f6989ae62a87c97d4f1
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; valid=true; value=129; refs: 81774ad80b8b49049636ad363aa6bb4e
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: b43c16693baa4b2e8f9eff45ebeaa083
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; valid=true; value=4.0; refs: 8ca57d18795845778cb8e10a9cfaf866
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: e9429be4394e4180b8e6d7c71b0ca748
- **52.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1044; behavior="follow path:region:primary:general"; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; refs: 8f1aa7ab14bf4adcb92eca9e72cdf492
- **52.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1044; expected_effect="follow target:orange battery:primary:entity:dfaec9c4f6:orange battery:5"; refs: aafc83ac4a414b87a4594e15071e747e
- **52.20s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1044; refs: a71d77299a834931a3fb4e4613adc555
- **52.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:3, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1044; player_track_id="entity:3daff69e03:yellow_robot:3"; player_identity_confidence=0.86; entities=[]; refs: 011a63776ef447aaa3d1ed2d1410d03d
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; valid=true; value=127; refs: 106542e866064a57825034c8b9b06ba7
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=0.0; refs: cf645bd0487340eea98535fab81f3d13
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; valid=true; value=4.0; refs: e620d3abca134fc38f3f1eaa20799f75
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; valid=true; value=4.0; refs: 361b906e5a5c42ebaa3452a6086c2b15
- **52.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1044; reward=1.0; refs: f1b490f2cdf24770a3cf08922d5d017a
- **52.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1048; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 52.6s; refs: 98778cb5fc1e4f40bcb635af951caf5a, 700aa0e52cf04682b9c64f506890029d
- **52.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1048; expected_effect="follow path:region:primary:general"; refs: 841ecc7a036a4ec68addb498024ccb7a
- **52.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1048; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 52.6s; refs: aa30736d7607487dbbdcb96ae60f0d1d, e188695a865b45028c91d8df98d4647f
- **52.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1048; refs: 26f4e3ff1b7448e5bb7638da35a50e2b
- **52.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:4, identity=0.79, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1048; player_track_id="entity:3daff69e03:yellow_robot:4"; player_identity_confidence=0.79; entities=[]; refs: e53d27ad048e4354bc2fe07d5516771d
- **52.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 5f779cd771e84039a6a320e38507ce04
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; valid=true; value=127; refs: 2ca593bd06634d9f8e102a91ec63e17e
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=0.0; refs: 2cdf112fee08492097ce023427202595
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; valid=true; value=4.0; refs: 773865bea1ed48239907e3c44c8ccdc3
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; valid=true; value=4.0; refs: f6743056b924462eb3a78127dc737dea
- **52.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1048; reward=-0.05271317829457364; refs: dcbc64a9a92345c2be182a89dc128742
- **52.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1052; refs: 2772c94203a647589d67093a2e7f81ac
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 888b6d7ae6834c79aaddee57ae52488d
- **52.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 53.0s; refs: ac91f6f5daf64755a63b5558f4d7b9c1, 2918c56c88d846c18e99d1406b878e3a
- **52.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1056; expected_effect="produce the documented effect of ArrowUp"; refs: 3a68c855a92f4830a1bc04ea26b848d6
- **52.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1056; refs: 4ede313bc40347608a45de3cb2d77fa9
- **52.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1056; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 53.0s; refs: 055533aa1e7c4544999f75708b268d92, 57bf196f459142859cfda53b5947efbe
- **52.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1056; refs: 99c08870c572455f8f74c1344a1011e6
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 36fc3e6b144e4ff49c9e91e470219ddc
- **52.96s | G2** Entity state changed: player missing; state="missing"; refs: a593504086d04131955947df22adcd8a
- **53.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d507d119b88b486882bb66dbe1232f5f
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; valid=true; value=2.0; refs: df63edcd7f874778a39fc65038a2aa90
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=0.0; refs: a055198777fe4d86a8294039873f6f39
- **53.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1060; refs: e995091cb72e4e1780d6870e2603c4b1
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c87a86beecc349e687601756199228a2
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=4.0; refs: d8eb5656b7d04270a2240f4d448af5bc
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; valid=true; value=4.0; refs: 38a11f0beffe48a2801ea197c3ff6c69
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; valid=true; value=2.0; refs: dc3fce7168e14ced914951db64201000
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=0.0; refs: 0fa38d748b1d4fd39b02657be2fcff63
- **53.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 53.4s; refs: 8ae44613bef848cb83a6427609bc9b18, 4206b2cc0fdf44c484f90e34c4f6425f
- **53.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1064; expected_effect="produce the documented effect of ArrowDown"; refs: 25fe41d5607440f1ba0f13d7c704c3a9
- **53.20s | G6** Learning update: context_reused; obs=gga-1:blarglike:1064; repeated 2 times through 54.0s; refs: a4874a6d20014d54a41295c6110444a1, d9415071e18a4e208a3b39574a7dd6f2
- **53.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1064; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 53.4s; refs: 3f51b15ff13b4c7191fa8a7ff6e95bbe, 3bc57d960cfd423bb5338e1895ec8f90
- **53.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1064; refs: 832a0c5b9870441b8d4508124d10dacb
- **53.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=70 (+64 provisional); obs=gga-1:blarglike:1064; player_identity_confidence=0.0; entities=[]; entity_count=70; refs: 480f436a0b1e426ea3f77ccd2bc91c0a
- **53.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1d5a9a950ef14052acb933cde3709baa
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; valid=true; value=2.0; refs: ac57dcc841614d6c9fae318982eb2a45
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=0.0; refs: a3ed9638aede403e950e114a602135cd
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=4.0; refs: a33be7a6b7b244c58a821bc53a5e6a4d
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; valid=true; value=4.0; refs: 7814b7f88779489db11c5ba67db962ce
- **53.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1068; refs: af5bb4f1028f4e13b14c8906b820b3c4
- **53.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: 91729bb899614eb497ef31ba40b645d7
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; valid=true; value=2.0; refs: ce323f3d3c1448379be46649cfd40f9c
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=0.0; refs: ee881346bc474bea852f122a8db3373c
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; valid=true; value=4.0; refs: 33bd2860816f4474959f7ef7c987ac0f
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; valid=true; value=4.0; refs: 9c6ee82302e144fc8cd1a464ad301432
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="follow target:pink flower:primary:entity:ba5d62b0f4:pink flower:9"; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; target_id="entity:ba5d62b0f4:pink_flower:9"; visual=inappropriate; refs: 742e32bf8a3b49f181f3a96d6fbc0b71
- **53.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1072; expected_effect="produce the documented effect of ArrowUp"; refs: b4867c9dec84425e8c78d755cf1cac08
- **53.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1072; action={"params": {"hold_ms": 200, "key": "ArrowRight"}, "tool": "press_key"}; visual=inappropriate; refs: 262487af214c4f368d085013c84e73ed
- **53.60s | G3** G3 inference context validated at 35% utilization; obs=gga-1:blarglike:1072; refs: 99a1be9d0c124f54ba8c87b5bd437d84
- **53.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: d022b79ce50b4026887e6c28e9049c5a
- **53.80s | G4** Physical input dispatched: ArrowRight; action={"_behavior_expected_effect": "complete Traverse the dungeon, collecting nutrients from flowers and batteries, and reach; refs: 2fa69c62a6e3405aa53c872a285f8dc6
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; valid=true; value=2.0; refs: 0f5555816da949b9a6643b6c0dca5b61
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=0.0; refs: df4c9197c9694ae693641e0f2a07b263
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=4.0; refs: 6127512c24e24a7bb2f823ec5c073c5b
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; valid=true; value=4.0; refs: 040fe8833c02456981b482f3cd9930f5
- **53.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1076; behavior="navigate right"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: b2eb5c4a70e24a7ab1f774692e9e5ffc
- **53.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1076; expected_effect="follow target:pink flower:primary:entity:ba5d62b0f4:pink flower:9"; refs: 596d0a9c5b0846618868e0dbfb5b2042
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 46ed57b4f8b64627b086b1d0421889c0
- **53.80s | G3** G3 inference context validated at 26% utilization; obs=gga-1:blarglike:1076; refs: 2f57eb711b8e4ec996ee449c81b8f4ca
- **53.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: c43cf3a43cd64a9392ac74cb950e63ca
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; valid=true; value=2.0; refs: c4b0b55a5e3e4686a55c64716bad9373
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=0.0; refs: b12c958b15da442bb2c21c405307e5ad
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=4.0; refs: dc8429e9e8dd44c18b1d971d77f5e03a
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; valid=true; value=4.0; refs: 7558dcb1382249b8970a0ac848ec26f9
- **54.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 54.2s; refs: f7e086e9e9974179854821aaaffb7ad9, ff8d4cb65bbf45e1a2a285760ec0dbae
- **54.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1080; expected_effect="produce the documented effect of ArrowRight"; refs: 50447d9c02494fb785c134ad96736527
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 735b603b28d84a0db3fed754d35998e1
- **54.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1080; refs: d1119c6fbf424defb0dd8a3a8893f69d
- **54.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.86, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.86; entities=[]; refs: ab3ecd7483924d03833c537f1ad94acd
- **54.05s | G2** Entity state changed: player appeared; state="appeared"; refs: 7f0dfb922b164bd78355b197c99a6a7a
- **54.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 27e8314d7821443f97654ccdd13edf63
- **54.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1080; valid=true; value=2.0; refs: 403ca4d18c49424fbb3cdaa2301d7324
- **54.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1080; valid=true; value=0.0; refs: c736027b312a474f90c08eae9a7632ad
- **54.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1080; valid=true; value=4.0; refs: e883b65f9ae745839a5892ec6d896304
- **54.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1080; valid=true; value=4.0; refs: 0f1d579e4627423f81e2bee0a4ac79d2
- **54.20s | G2** Lifecycle active->failure; obs=gga-1:blarglike:1084; state="failure"; refs: b77f9385f8734057b0f4bf18a7ee68a3
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 30e1bba99ed14b219e5cff6dc7fbd11a
- **54.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1084; refs: b952219a910346f19775a2d9d8d76f53
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ea50eacb508430aab534dd3aa728292
- **54.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 636818b3b1af42ca88617eeb8887bdbe
- **54.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1088; reason="lifecycle_epoch_or_applicability_changed"; refs: de7d964acfc840ad909d548c0a44cdb2
- **54.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1088; reason="lifecycle_epoch_or_applicability_changed"; refs: 9cc679e02f844a0697c915173a7fa1b6
- **54.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1088; reason="lifecycle_epoch_or_applicability_changed"; refs: 4a3915c073d94e7aa6d09fb1025de787
- **54.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1088; reason="lifecycle_epoch_or_applicability_changed"; refs: 3d99d13300524eb7b55608ae5263952e
- **54.40s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:failure"; refs: f41ce1937bb64ac1902c0a4320e3c883
- **54.40s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:failure"; refs: 2f1d77da5c1f4e26a06870de8b396466
- **54.40s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:failure"; refs: 6ae7611cfcd341c5923c28649894d76f
- **54.40s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1088; reason="lifecycle_state_not_applicable:failure"; refs: 40c00eb59f64488e991576d83dc8d939
- **54.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1088; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 55.0s; refs: 2d83aad7aa394102afff685042253216, c526bd240e7a4aa0b12a44e2763e3b59, a709c6832b684763920c03c7e3986b69, +1 trace refs
- **54.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1088; expected_effect="produce the documented effect of ArrowUp"; refs: ffcd0dad3b2741269f5be0a99fcfa23e
- **54.40s | G6** Learning update: context_reused; obs=gga-1:blarglike:1088; repeated 2 times through 55.2s; refs: 347e157aa5ba486ab2b84bf6aaf09641, de531dc963704b89817cc665fafa88e5
- **54.40s | G2** Lifecycle failure; obs=gga-1:blarglike:1088; state="failure"; refs: c6a87f93233f467fa58e9fa9f9a37ae6
- **54.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1088; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 55.2s; refs: 5fcea6b3f2e64bc38beb89e068f6e664, b764b6df59a94371adc3ca949627d8bd, 96da9622e4a143dc8f2829eb0960d99f, +2 trace refs
- **54.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1088; refs: 684d98a6c0aa40a9b33d39c23ae43eb6
- **54.60s | G2** Lifecycle failure; obs=gga-1:blarglike:1092; state="failure"; refs: 5c5f21958f824ba0a837aa21a747e63f
- **54.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1092; refs: 695f44f665d0459985fc686d070a5470
- **54.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fb72a5c11d7849b6b0ac0349a7ec5ab5
- **54.80s | G2** Lifecycle failure; obs=gga-1:blarglike:1096; state="failure"; refs: 2dd2cbecbc704a0ca99ddb0817bc38f9
- **54.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1096; refs: 01a08d92b7a74ca0b071aa8a4ed07109
- **54.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0247449d93084c91969bb46efc5f470e
- **55.00s | G2** Lifecycle failure; obs=gga-1:blarglike:1100; state="failure"; repeated 2 times through 55.2s; refs: 87dddcfbde404afdb9910504d1b4614a, bec8b8bb9f6145f98c571da1726f7552
- **55.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1100; refs: 95ff3a3197c4432ab5ddaca04c759435
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: df5ac6929ac244abad02853ed25d2203
- **55.12s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 7a0c1a2e1b4a4b0aaaf5734cb4d2fc4e
- **55.12s | G2** Entity state changed: player missing; state="missing"; refs: 5fda90f49bda451290964882ef5940ab
- **55.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1104; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 3 times through 55.6s; refs: 1efd22102bea406b8da9b81b47fa3a95, 76daeefbf8874ce6acf129b2a7f05251, f03c16dd459445659bd71f75787450c2
- **55.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1104; expected_effect="produce the documented effect of ArrowRight"; refs: ed1d13afc00e449eb8f77a0cb329fc99
- **55.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1104; refs: a5befd0667704de6a50ee1385ba8227c
- **55.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4682e3da325341219e0d85b01dad8f7c
- **55.40s | G2** Lifecycle failure->uncertain; obs=gga-1:blarglike:1108; state="uncertain"; refs: 045be4eca813444198ccd9e5b2c45590
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1108; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 55.6s; refs: 285ec0708910436295155c3c6ede1e1d, abccee34f4f94dcaacfbbb458f7c0610
- **55.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1108; refs: acfd29d9a6d8448c8ff11c06f1deb903
- **55.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4964ce0d2f8d4027bbed97ffd849a443
- **55.40s | G2** Entity state changed: player reacquired; state="reacquired"; refs: c7dc3f54370d4efcb17051cb022ef6b9
- **55.40s | G2** Entity state changed: player missing; state="missing"; refs: d7d09acd0c3b4a278a9e69cd13210bf2
- **55.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 880d7a41a91b4b99989f488ff27704ec
- **55.60s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 6179f3bd0f0348a79ec97ca0759b3b42
- **55.60s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 49a375635b4946d6ba212a14d6fd486a
- **55.60s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 009a833ed9f84ee0b4c21984b1aaa26a
- **55.60s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1112; reason="lifecycle_state_not_applicable:uncertain"; refs: 8af865ed80e74a8ab0cf314bb015dd82
- **55.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1112; state="uncertain"; refs: ffcb49f186774fbbabdcfedcf78b5c3b
- **55.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1112; refs: 1ff1798189994350be5fb127b985ec4b
- **55.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+59 provisional); obs=gga-1:blarglike:1112; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: bb2472eb2e7c4e8fb90fada4097f6817
- **55.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 10 times through 57.6s; refs: be199a24d17743079d0fbe5cbfa6b52a, af5b172a840c4e0596af51a015bf13bb, 180a484123274e6d867260de17ecdebd, +7 trace refs
- **55.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1116; expected_effect="produce the documented effect of ArrowRight"; refs: 178f95721eef417094a9858f476e98a1
- **55.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1116; repeated 5 times through 57.4s; refs: f3c0fa304e4c4ded8afe8705c125dd9a, 8a55d1e7748a418f8c793aa1a786254c, 5af93613f0d24faa937033328fc48f42, +2 trace refs
- **55.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1116; state="uncertain"; refs: 523fa2a5154b4da0930369bc0f58a17b
- **55.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1116; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 57.6s; refs: 9744b0f0220144de80d44b60115c13fe, 9e2444ff6e6549b795dbcde84529c6ca, 046d28623969408d919608caa9cdb4b6, +7 trace refs
- **55.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1116; refs: d351046aa1394243a387b5141d6f6db9
- **55.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.90, position=unknown, entities=60 (+3 provisional); obs=gga-1:blarglike:1116; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 35462437325345b6b404ed8138a95cbf
- **55.95s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 1b0b5b8c046e4a14aaa075e28d82a846
- **55.95s | G2** Entity state changed: player missing; state="missing"; refs: 8805b4adf7e644d0bf3a342caaa6469c
- **56.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 2522992a3c6944d295cad7685dc8a9dc
- **56.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1120; state="uncertain"; refs: a1cd149bf80b40648da47fb36f223695
- **56.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1120; refs: 0a0f5524813b4ec590ff329fce286cf6
- **56.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.90, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.9; entities=[]; refs: 2e07bd55bd4448528f277c69eb69dd38
- **56.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1124; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 57.8s; refs: a67921472a7b4092a6ef648cba38faf2, 7bc4fd9be78a4fc68f103434d05de796, 7b2610d491654b35a7d22b64f6d590bb, +2 trace refs
- **56.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1124; state="uncertain"; refs: f37ba8b8aca0491b9b173951063a749a
- **56.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1124; refs: c9d70e3c855a4e02a463bd92dc7b94af
- **56.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1124; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 69e9656fd3fa427cb44e36c235fa86d7
- **56.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1128; state="uncertain"; refs: 7872f867a2a94020b89020f3a9d67ac2
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 50ba043dd8224a04a5239dfdaf5574f9
- **56.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1128; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe0f331b91924510b46667bb532490f8
- **56.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1132; state="uncertain"; repeated 11 times through 58.6s; refs: dc635fc3388049e5bcfd1b6e0b57d46b, 9abede07fbb64944b6b225b887dbe48a, 63d949987ce54378ae4bf0d3a62aca9b, +8 trace refs
- **56.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1132; refs: 75836d340f03423488a36b7df73209fa
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 08117f46203745f9b6abadc401b65a8a
- **56.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1136; refs: e5d9d4cd8b324e039b8a7eeddd10e028
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: be2f9406f47f4da0b8a605221fa34cd8
- **57.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9cf479873cde4099908d6833509cec63
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: af4039f41a48405c9458874d80721a83
- **57.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 527a14d2ac344ccd879e1ea5a74eede5
- **57.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1148; refs: df2c77327acc4286b4d38b561ed9e08c
- **57.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.83; entities=[]; refs: 7413800499e74203ad6f336fecf802cc
- **57.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1152; refs: 36c21b9ad3ac42629efdab5dffd8e309
- **57.60s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.83; entities=[]; refs: 678bc3101bcf4a468031aa30f265f5cd
- **57.63s | G2** Entity state changed: resource moved; state="moved"; refs: 827d2e5592554fec8169128d5821b630
- **57.63s | G2** Entity state changed: resource moved; state="moved"; refs: 6aa318eb197b47b0b9bf1aa3252e1b4c
- **57.63s | G2** Entity state changed: resource appeared; state="appeared"; refs: 90ac857263a54b8ba01df8c2a8660fea
- **57.63s | G2** Entity state changed: resource missing; state="missing"; refs: a5991a7ab5a54a1583ec8a0d3e3a41e8
- **57.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 59.2s; refs: 90336a4b78af440a84cb7c3d3437eeb8, 58f0cd6cec2247e98c2e271810c51f5f, 577cb105ad2b41d0b2a51f00c662d678, +5 trace refs
- **57.80s | G6** Learning update: context_reused; obs=gga-1:blarglike:1156; repeated 5 times through 59.6s; refs: 079fa8ec411e408f8223bbf2dfb5452c, 5b1caf588b9e4059b04acb6a6df5eea5, 76914db0d649405bb55a4954908e7189, +2 trace refs
- **57.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1156; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 59.2s; refs: bc9ac1177f6d4531b0fb344a15a44941, 7cbff3bf40904ba591cc4a84f36d6db8, 4de311b5c71f4ff0b51eaa833112618f, +5 trace refs
- **57.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1156; refs: 39eea744589140b2a3ac1359e4e45e33
- **57.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: caaa667d4d954ec0b2b9dc906821a3ca
- **58.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8fbecaa58df1491088c4f46a4362457c
- **58.00s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1160; refs: 1d4a007ef16c48d69a55045e559d1762
- **58.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1160; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.83; entities=[]; refs: 586c97d98cc4466292a7c00fa82e39fa
- **58.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1164; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 59.4s; refs: 0f3d5f409f424466905126a19360315e, 36efe184410a42dd9e01198dcf86e9e6, 2c4d6e0b16a64d7a8e973a77ca824f2e, +1 trace refs
- **58.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1164; refs: 448f594a10204ac781758770b9b17055
- **58.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.83, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1164; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.83; entities=[]; refs: 53ac902c9f8e429e87cc53a0038fd263
- **58.20s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 7492d348561e440a9b2a9b913ad54ef6
- **58.20s | G2** Entity state changed: player missing; state="missing"; refs: 69f7168011e4404798abe8a4efa0f3f4
- **58.20s | G2** Entity state changed: resource moved; state="moved"; refs: f4cf332eaaef49fb8a953f80a4ec292c
- **58.20s | G2** Entity state changed: resource moved; state="moved"; refs: e2417763a1f949da9d91ed86e97ebc90
- **58.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1168; refs: dfd157ed8cf24fb0ba7df54050cb797c
- **58.40s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.83, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.83; entities=[]; refs: 76e261e12cbc41e3ac0ce55bcc7fda37
- **58.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1172; refs: f2952912b079480c9897d4bc3969e786
- **58.77s | G2** Entity state changed: resource moved; state="moved"; refs: d4525e4bab3749278748c133a7cbb992
- **58.77s | G2** Entity state changed: resource moved; state="moved"; refs: 1a89c8f348bf445b80821ce09c6610b7
- **58.77s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ccd599ad075543c6a871a2cbc99c9489
- **58.77s | G2** Entity state changed: resource missing; state="missing"; refs: b4b2584167e54209a7a510446fc76f2e
- **58.80s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1176; state="active"; refs: 3acd251a48c74a218cf703f49f9a02a6
- **58.80s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1176; refs: d67c32ecaaa748fd8912b4caf084ae9e
- **58.80s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.88, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.88; entities=[]; refs: 4ea4bd169da74866a35b3a04efb338c3
- **59.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1180; refs: e1d6a6547e81462296cae5c7a307253e
- **59.00s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:5, identity=0.88, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:3daff69e03:yellow_robot:5"; player_identity_confidence=0.88; entities=[]; refs: ba2a9551c91d4d8f8cff8de10057201c
- **59.05s | G2** Entity state changed: player moved; state="moved"; refs: 4192b594aa424320a2cad96877fc850c
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: e85955eebb654e63b36d5e661e3002d2
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=34.0; refs: e2b0b9a227b04bf59e68589bec99ff95
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: a342ce7a3ca442e1aa3891af7e7cb07c
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: d0d8736796584f24b4755913a1b1014a
- **59.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1184; refs: 9e238d4588b946a1a4a730fe650310b9
- **59.20s | G2** Spatial snapshot changed: player=entity:3daff69e03:yellow_robot:1, identity=0.91, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:3daff69e03:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 78a403f9fdd844c9bf8f4d32164135be
- **59.33s | G2** Entity state changed: resource appeared; state="appeared"; refs: a786c5a8cede4be49864fdb9e05f2cf7
- **59.33s | G2** Entity state changed: resource missing; state="missing"; refs: 9455a8558db944249b6d89a271e5abd4
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 6996004421374419beb3ccc0a89b3294
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=33.0; refs: 96374fb3313b491b84e4fb9d774c9f91
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: db159f29e72a489f8135743420bfe22e
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 022d6ab29fde4ffda7a64a4d8aed148e
- **59.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1184; reward=0.0; repeated 3 times through 59.8s; refs: 2c15914dbd67407498bc01ab218a6324, edd8f6e55e5b4425a273c553906d41fb, 575cca8009ea4ad3ab2200cd976ff46e
- **59.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:1188; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 5876bc6267fb4266bdfbd90d2baaa5be
- **59.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1188; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: e80f6639b59f420a80fc2b0d3e2b6027
- **59.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1188; refs: 8c9f1c0b1dec495e81132ec671f961bc
- **59.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1188; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 42d12611a53846bc94a525de011ee593
- **59.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: f0f76b633ccb434abb23725082385d34
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: f204d31694bc4e3f859f2d2317c7f3f6
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=32.0; refs: 8eb809b7222942c2b435928eb265f848
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 772c7957e2974ac886087763971935ab
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: a3ce9cfd5c6f4ca09857270ddb4cd485
- **59.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 59.8s; refs: eba0ceaefee0488fba4899dc10d733ab, cb1c8ba1c90c426a82867eca03d09ca6
- **59.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1192; expected_effect="produce the documented effect of ArrowUp"; refs: c0cc07bb14f94f108aa0797ce0f848c7
- **59.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1192; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 59.8s; refs: 5e60e0569cb04f53868d0b8e610b0be9, 8ef0f2dd2eb548a3b56aa549fe385262
- **59.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1192; refs: ddaa1bd64b7b4f81aa0a013b47f5b9a5
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 33c38c068fac424eb6e7598f1660724f
- **59.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: eddb57fce5404313a2c62b0ee02b02a6
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 298aced278f049b6ac56e5dc5e69e267
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=31.0; refs: 2a9ed4fe4fbc4d23abe8d073c357b03d
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 4a205edfcbce495fbcdec2d63acd0f92
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 59947997284c4fa49acfe1a6f1456838
- **59.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:1196; refs: 183286ce966b443e8040bb084461d382
- **59.91s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 4fb555160d08479185c09bc83381fa8c
- **59.91s | G2** Entity state changed: player missing; state="missing"; refs: eeea1ba555704c5dbb673035c3b024cc
- **60.20s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 09ff53c9e1cb4eb2becfc59f1119de9c
- **60.20s | G2** Entity state changed: resource moved; state="moved"; refs: 2774edc1668b49b7b6c460934049b255
- **60.20s | G2** Entity state changed: resource missing; state="missing"; refs: 33c37075f501426ea59f6889215608d1
- **60.82s | G2** Entity state changed: player moved; state="moved"; refs: e93e8787871149aea03b3e34322c42b3
- **61.05s | G2** Entity state changed: resource moved; state="moved"; refs: a12486f74e82431b81b5f7793cf3b085
- **61.05s | G2** Entity state changed: resource missing; state="missing"; refs: 533b424208574d6a8ccb44fb1435d618
- **61.31s | G2** Entity state changed: player moved; state="moved"; refs: ae5bc1b0da4249ed8b0827861ba598a6
- **61.90s | G2** Entity state changed: player moved; state="moved"; refs: 69b7a2f90ab341babbb5182f283f4e51
- **61.90s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4cade38596e541f48c94ba3991d5b8e3
- **61.90s | G2** Entity state changed: resource moved; state="moved"; repeated 3 times through 63.33216644800268s; refs: e3d3c4a0f09a4c1b8e1892796d2a4908, 1d6839832a2b4a7084d092333b50f483, ce800f058a1d48da940ba841f7b3f850
- **61.90s | G2** Entity state changed: resource missing; state="missing"; refs: 673b4d5989854cd79209347f1e18da06
- **62.47s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 1512e76c726e416284a7ef6f30c64bc4
- **62.47s | G2** Entity state changed: player missing; state="missing"; refs: 34b8828a10c6470386ab0076194ce7c3
- **62.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5bb7f100969a434bac6a5bdd1452749e
- **62.48s | G2** Entity state changed: resource missing; state="missing"; refs: 80fa73cd84f14f6da65091b0eced9e45
- **63.33s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 064b07cce78b4ea4bc90d9c424fedb80
- **63.33s | G2** Entity state changed: player missing; state="missing"; refs: 368ba3675ff84c2faf23b520a7eb3ede
- **64.16s | G2** Entity state changed: player moved; state="moved"; refs: 14ecb607d73f4b65bc263cd4b893a510
- **65.02s | G2** Entity state changed: player moved; state="moved"; refs: 833f5334226b46e580355671184be12e
- **65.88s | G2** Entity state changed: player moved; state="moved"; refs: faa90bbfd3374f06bfb11a07c1e2f18b
- **66.17s | G2** Entity state changed: resource moved; state="moved"; refs: 34e3f88578fa4dd5b218c06d9f3491e4
- **66.17s | G2** Entity state changed: resource appeared; state="appeared"; refs: 676cc27d25f74a3099fc74d6624b27f9
- **66.17s | G2** Entity state changed: resource appeared; state="appeared"; refs: cb13549268664ecea57dbe43df1babf3
- **66.17s | G2** Entity state changed: resource missing; state="missing"; refs: 3beea7cd48234dcab8946a9e25ef28b2
- **66.17s | G2** Entity state changed: resource missing; state="missing"; refs: dbc1922953a7448dbbc982e757d8967c
- **66.46s | G2** Entity state changed: resource appeared; state="appeared"; refs: e2615227c1364a3383e67948fda6aa9a
- **66.46s | G2** Entity state changed: resource appeared; state="appeared"; refs: a458eb64d0a2488795b4f44566f24bac
- **66.46s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a2548f72f5b942f1a1a5fbcff44a7a3c
- **66.46s | G2** Entity state changed: resource missing; state="missing"; refs: a09e850dd74c4ce18bf31e74e98aeefc
- **66.46s | G2** Entity state changed: resource missing; state="missing"; refs: b15e3a86fe5345f4b959bfe2ecb3a593
- **66.73s | G2** Entity state changed: player moved; state="moved"; refs: a4ab8590d13a4087bc9ebb6bc11bfdd1
- **67.02s | G2** Entity state changed: resource moved; state="moved"; refs: 7a7d156a8efc4b49bebf8f945311cc70
- **67.02s | G2** Entity state changed: resource moved; state="moved"; refs: cce3f63237934c10856b95f3f537b838
- **67.30s | G2** Entity state changed: player appeared; state="appeared"; refs: 3eb4da616d344b0e89e33fc25c1eb20e
- **67.30s | G2** Entity state changed: player missing; state="missing"; refs: 2aae803d61284515ab3ad66b17add358
- **67.59s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 68.7404170249356s; refs: 9b2c8116bb224228a60176f7d22da908, 729f62d3033345bfbf28bf525ccd547c
- **67.59s | G2** Entity state changed: resource moved; state="moved"; refs: 146f190227b5472f944b1711affc50c8
- **67.96s | G2** Entity state changed: player missing; state="missing"; refs: e0edc8639f2e4780a1a794d2b9e0412e
- **68.43s | G2** Entity state changed: player reacquired; state="reacquired"; refs: e9a9b4643f5347cd9e99052fd1c20ce2
- **68.74s | G2** Entity state changed: resource moved; state="moved"; refs: 84fb4e32f78f465e96f98e28dbe78bb1
- **68.74s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 51df0c0603a045d3b051c273d374ed65
- **68.74s | G2** Entity state changed: resource missing; state="missing"; refs: d2eb529b6d1b4ca0b74e36658d07cf13
- **68.74s | G2** Entity state changed: player reacquired; state="reacquired"; refs: db6094ab5e404141800f7ba1bf7f53d7
- **68.74s | G2** Entity state changed: player missing; state="missing"; refs: 160b76a646ff4326939f5ce13ea0375f
- **69.83s | G2** Entity state changed: resource moved; state="moved"; refs: ec3c630392c34e9c919df6fbed2ac525
- **69.83s | G2** Entity state changed: resource moved; state="moved"; refs: fee7e5cf6fbf4396bf3732431704e809
- **70.12s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 82817a72c7d5437abe9d1bfc68cd3473
- **70.12s | G2** Entity state changed: player missing; state="missing"; refs: f171711f1b9840c2bcbb9be580ce49e5
- **70.97s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 6d22f86cf6ce4a719d6ad74c607dc1c7
- **70.97s | G2** Entity state changed: player missing; state="missing"; refs: 7849963e596c4dbfb8d5745fa8cae5ce
- **71.23s | G2** Entity state changed: resource moved; state="moved"; refs: 839a7660ab9f46879e5c2778cebf82f5
- **71.23s | G2** Entity state changed: resource moved; state="moved"; refs: 026c79065e2b43ab9e86405374cd99c7
- **71.23s | G2** Entity state changed: resource moved; state="moved"; refs: c38ca96b8cf94bfa948c2dc1e79bfd0a
- **75.03s | G2** Entity state changed: player missing; state="missing"; refs: 4452a43672ac42d89f7eff512e444397
- **76.73s | G2** Entity state changed: player appeared; state="appeared"; refs: 348a180095ca4920b3d3bd864166bce0
- **77.28s | G2** Entity state changed: player reacquired; state="reacquired"; refs: cf04123bdbf14c12af46548656d0773e
- **77.28s | G2** Entity state changed: player missing; state="missing"; refs: 67d6fb18dea74cbd9073e2073ad6152f
- **77.54s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0fb28761228e40258c2475a789cf523c
- **77.54s | G2** Entity state changed: player missing; state="missing"; refs: 89f9a45226af4240806b6eb3a2569c70
- **77.80s | G2** Entity state changed: player reacquired; state="reacquired"; refs: aff6c1908cdd4cb5b16728ab8f5416d4
- **77.80s | G2** Entity state changed: player missing; state="missing"; refs: 9827a9ba3e3b486685c03de8aa6aa4b2
- **78.09s | G2** Entity state changed: player reacquired; state="reacquired"; refs: d194ee036bc8477fb0ae9644281d6ca6
- **78.09s | G2** Entity state changed: player missing; state="missing"; refs: 82bc888949844cff97564448718eb306
- **78.34s | G2** Entity state changed: player moved; state="moved"; refs: 634617968b354486b9891f559043380e
- **78.61s | G2** Entity state changed: player moved; state="moved"; refs: 0c204d0fc73a4b09965e7dc59d61c985
- **78.90s | G2** Entity state changed: player reacquired; state="reacquired"; refs: ba976927a9a748978aa3cd76c3ac26c0
- **78.90s | G2** Entity state changed: player missing; state="missing"; refs: c8bc4da5d24e4479867b52f7be00ef0a
- **79.19s | G2** Entity state changed: resource moved; state="moved"; refs: e0f73e4b9f8a44429fcfe8157c300dc4
- **79.19s | G2** Entity state changed: resource appeared; state="appeared"; refs: c1775cd7bd8f4235b7005941f49538ea
- **79.19s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 80006368cee34ad9a5f5009ad510087f
- **79.19s | G2** Entity state changed: resource missing; state="missing"; refs: 1a05fb9f2ea441e68537bd5918de9d07
- **79.19s | G2** Entity state changed: resource missing; state="missing"; refs: 02d6db1361624087b8de49be547f30e1
- **79.47s | G2** Entity state changed: player moved; state="moved"; refs: e8aa690175e449fa86238b0448576659
- **79.48s | G2** Entity state changed: resource moved; state="moved"; refs: 09e0116d6afb4f7d8259b5cefacba8ea
- **79.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cbae99ce682142df933372222131998e
- **79.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b7172ec566eb4656acae705ec8934375
- **79.48s | G2** Entity state changed: resource missing; state="missing"; refs: 0b07045022944ab79d158b3b6b9dbb14
- **79.48s | G2** Entity state changed: resource missing; state="missing"; refs: 3851a4cd7afb4fb9b6d99c64f983e8ad
- **79.77s | G2** Entity state changed: resource moved; state="moved"; refs: a6912988cbcd4a16a8062cd6a66290a6
- **79.77s | G2** Entity state changed: resource moved; state="moved"; refs: f0d5c02b711b4200bc2bccb4229c40b9
- **79.77s | G2** Entity state changed: resource moved; state="moved"; refs: 0de5e503e7d349b486902392be62e93f
- **80.05s | G2** Entity state changed: player reacquired; state="reacquired"; refs: b1b05d91414440ab800b534442bb595f
- **80.05s | G2** Entity state changed: player missing; state="missing"; refs: 944e4a348b3e4a2084785ccbf7ed6a85
- **80.33s | G2** Entity state changed: resource moved; state="moved"; refs: e9f7d43f33e5406bb1381b267e4333f2
- **81.02s | G4** Inputs released during interruption; refs: 19df9f80758f46858f84698476c5e595

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 5 | 0 | 0 | 0 | 5 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | inconclusive | 0.63 | unresolved | `0bf3a6bccaf34d5a91e5e7e7124a9b0f` / `gga-1:blarglike:1040` | Frame 1040 shows the player at lower left and a visible battery to its left; ArrowLeft is a plausible direction toward it. Frame 1044 shows no clear movement toward that target, so outcome effectiveness remains inconclusive. | b48119b8ee56450ab201ef14695dbc99, fa199d731e104abeba0ba84ed93f7691, 0bf3a6bccaf34d5a91e5e7e7124a9b0f, db8dc87ba4b848f0b8a957a06837ee3d, 780df11dba084b089c670de4e3a18c67, observation gga-1:blarglike:1044, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001040.jpg, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001040.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg |
| blarglike | cpu | appropriate | inconclusive | 0.65 | unresolved | `8df509c28a404683acfad967005e2a65` / `gga-1:blarglike:648` | The player is on the far right and visible batteries are to the left; ArrowLeft is directionally reasonable. The paired images show no clear player displacement. | f4d36aff5c4b4885aa87119b1627b593, 3724695b5e6342c0871cc3d5030dbb52, 8df509c28a404683acfad967005e2a65, observation gga-1:blarglike:652, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000648.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000000652.jpg |
| blarglike | cpu | unclear | inconclusive | 0.57 | unresolved | `8f1aa7ab14bf4adcb92eca9e72cdf492` / `gga-1:blarglike:1044` | The success overlay and depleted battery indicate a terminal state, but the images do not establish whether this action was issued before or after the terminal transition. | e6e6219bd64242b2a74aeff5e44394c5, 518868a21794486c8e75633a2287eee7, 8f1aa7ab14bf4adcb92eca9e72cdf492, observation gga-1:blarglike:1048, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001048.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001044.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001048.jpg |
| blarglike | cpu | inappropriate | inconclusive | 0.69 | unresolved | `742e32bf8a3b49f181f3a96d6fbc0b71` / `gga-1:blarglike:1072` | The pre-action image already displays mission success and battery zero, so pursuing a flower is not appropriate to the visible terminal state. No dispatch evidence is supplied for this selection. | e224f1c316cd404ba833e4c064acc774, 35877531a3a9492bb5bd0b464c435986, 742e32bf8a3b49f181f3a96d6fbc0b71, observation gga-1:blarglike:1076, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001072.jpg, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001072.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001076.jpg |
| blarglike | cpu | unclear | inconclusive | 0.61 | unresolved | `5876bc6267fb4266bdfbd90d2baaa5be` / `gga-1:blarglike:1188` | The player is in a corridor with nearby walls and possible vertical passage, but the supplied images do not clearly establish whether moving up advances toward a relevant objective. | f010dc0ba44e48639cadca8c19f208c3, e1b74239e5cf473e8677942def882b4c, 5876bc6267fb4266bdfbd90d2baaa5be, observation gga-1:blarglike:1192, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001188.jpg, data/experiments/V10.2.56/20261209_0826/episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001192.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001188.jpg, episodes/20261209_0826_r01_01_blarglike_blarglike/screenshots/frame-000001192.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 2, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `99.353s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `1400.64s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V10-SPATIAL-LOCALIZATION | deferred | None | N/A | N/A |  |
| V889-05 | deferred | None | N/A | N/A |  |

Codex reported 2 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


