# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.44", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 101.6668900847435, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `10a05350931f431981a5da5d58aba2ad` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `03efab6108e548b2b94e74591cbf7112` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a4016724653f4f309e7ee2d9151b7ee9` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b42ad48402484cee99ea97fa00cbff9c` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4de0e3685fd1417c8eb5eeb004b2ab18` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `58eb9cb17f454314b05951f9b39a7444` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `965893fb1a4845a2acc8c90aad0ee2e9` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b7b2263d5b084f33b1b63e558f68df9f` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6876cd3a73b144be99b6b9eba4ec114a` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0b0ca83a6f54231918bb801fe8895ae` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f0adcc54ea81457497a9712e6687ada7` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ac48684f66de423b80710d18349741b1` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 34, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 143, "motion_identity_observations": 115, "physical_input_events": 270, "semantic_identity_observations": 129, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ed73ca1aa4a44b09bbba4a12897bdfad` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ba4607fb7ba14d66abce95bc30fba3e4` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `afd5ab62a9b74fd8870d7241d6dfd306` at `28.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d0dc24de09dc4265b86f1f8874d826e0` at `28.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `da279f2eb44c45a7abe1fca23e237880` at `28.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0b8ba819f67e405abd1d4ff5318bb2eb` at `28.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `953bbfc2b42e45d792f291321f65679b` at `29.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `991b6b1e5a3f4ff38693f8db4542a960` at `29.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `1ac1572578094bafafd6efdf958678ab` at `29.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f8d8916656af4bb18a3c47c6beba09c2` at `29.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ad2b5cf1b49e49b1821b07bff3cd6100` at `29.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ffdca458613e43edb27adedc64948032` at `30.0s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261209_0650_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.43"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6423, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [7.571246106061153, 29.13548123498913, 34.47679286100902, 4.607306975056417]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 4, "rejection_reasons": {"expired": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3579, "prompt_tokens": 101028, "total_tokens": 104607}}, "bytes_written": 22697572, "dropped": 0, "dropped_essential": 0, "events": 6361, "finalized": true, "flush_complete": true, "flush_duration_s": 0.00010885391384363174, "instrumentation_overhead_s": 1.2735455299261957, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 129, "saturation": 0, "serialization_s": 0.2285833453061059, "total_instrumentation_overhead_s": 1.2735455299261957, "trace_bytes": 22697572, "trace_writer": {"bytes_written": 22697572, "dropped": 0, "dropped_essential": 0, "events": 6361, "flush_complete": true, "flush_duration_s": 0.00010885391384363174, "instrumentation_overhead_s": 1.2735455299261957, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 129, "saturation": 0, "serialization_s": 0.2285833453061059, "total_instrumentation_overhead_s": 1.2735455299261957, "trace_bytes": 22697572, "write_errors": 0, "writer_busy_s": 1.3731615667929873, "writer_terminated": true, "written": 6361}, "write_errors": 0, "writer_busy_s": 1.3731615667929873, "writer_terminated": true, "written": 6361}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075648, "p95_s": 0.0883, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.01588363254727208, "p95_s": 0.023203745018690825, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.112397, "p95_s": 0.1353, "threshold_s": 2.0}`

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
Value: `{"completed_requests": 4, "failed_requests": 0, "in_episode_parse_failures": 0, "parse_failures": 0, "post_episode_parse_failures": 0, "submitted_requests": 4}`

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.3174929800443351 s; successful requests 296/296; stage samples 1172.
Value: `{"recommendation_age_s": {"count": 284, "mean": 0.2920491822743559, "p95": 0.3174929800443351}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 284, "mean": 0.2920491822743559, "p95": 0.3174929800443351}, "inference_s": {"count": 296, "mean": 0.08497920802226479, "p95": 0.15376121597364545}, "preprocessing_s": {"count": 296, "mean": 0.03190067510483975, "p95": 0.08122872596140951}, "queue_s": {"count": 296, "mean": 0.0381915170870048, "p95": 0.09245089697651565}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 3, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 284, "selected": 2, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 266, "completed_programs": 3, "completed_without_physical_dispatch": 0, "cpu_opportunities": 295, "cpu_suppressed_by_lifecycle": 30, "dispatched_actions": 267, "effective_actions": 271, "physical_inputs": 270, "selected_action_decisions": 271, "selected_decisions": 298}}`

### R-13 — Action persistence and cancellation: PASS
Expected: Repeated proposal cancellation and ineffective held-input persistence are visible in full-trace accounting.
Observed: Terminal action execution records do not show excessive cancellation.
Value: `{"cancelled_fraction": 0.0, "execution_states": {"completed": 3, "started": 3}, "terminal_executions": 3}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 18.3533635, "p95_s": 34.476793}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 7.861121573951095}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.26599326599326617, "lifecycle_s": 59.4, "observed_s": 15.80000000000001}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: INSUFFICIENT_EVIDENCE
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 0, "cues": 11, "unattributed": 0, "unattributed_fraction": null}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 7.861121573951095}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261209_0650_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 7.59908296901267, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013453198014758527, "provisional_before_first_decision": true, "request_id": "427135f5941a4218af142b9609122210", "stage_timings_s": {"commit_s": 0.012569589889608324, "eligible_wait_s": 0.0008121749851852655, "inference_s": 7.571246, "request_preparation_s": 0.0002272069687023759, "route_to_request_created_s": 0.0006341609405353665, "scheduling_s": 0.012112210039049387, "validation_s": 0.0005298240575939417}, "validated_objective_delay_s": 7.597544981981628}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 85, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261209_0650_r01_01_blarglike_blarglike", "guidance_event_id": "e05c0bef86334a0c8e4479ec89dc3157", "guidance_request_id": "427135f5941a4218af142b9609122210", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0650_r01_01_blarglike_blarglike", "guidance_event_id": "75dc310972bb4690874a8a89fca18ee5", "guidance_request_id": "427135f5941a4218af142b9609122210", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0650_r01_01_blarglike_blarglike", "guidance_event_id": "2bc2b6ce705c41509890e9ef22ceaf61", "guidance_request_id": "427135f5941a4218af142b9609122210", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0650_r01_01_blarglike_blarglike", "guidance_event_id": "f065f7170e544159aea8a56f9d103bb0", "guidance_request_id": "427135f5941a4218af142b9609122210", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261209_0650_r01_01_blarglike_blarglike", "guidance_event_id": "d52f48ec0f094c50b2170f48e48c2a5a", "guidance_request_id": "427135f5941a4218af142b9609122210", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e05c0bef86334a0c8e4479ec89dc3157` at `6.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `75dc310972bb4690874a8a89fca18ee5` at `6.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2bc2b6ce705c41509890e9ef22ceaf61` at `6.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f065f7170e544159aea8a56f9d103bb0` at `6.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `d52f48ec0f094c50b2170f48e48c2a5a` at `7.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5a4fd58e72f4422c9a9b4fa955ec3354` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `188b5a9b4bfc45088a3dec71c238a728` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6982693bd95a48ab8c1c93c52159ac0d` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `98e4fc12381d46e6a3ffd2e305361829` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `629e57cc72c947bca0cf553cd2b1b6f3` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ac8af91d8bb34163b9d7702809d2a665` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `08d2f4c4408c41c982d0be8630cbbf68` at `8.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 28}`

### V82-03 — Indicator temporal consistency: PASS
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 0, "reward_events": 6}`

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 6, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 35}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 6, "pairs": 0, "reward_events": 6, "score_samples": 61, "uncertain_measurements": 0}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 363, "malformed": 0, "scene_transitions": 0, "trial_events": 363}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 221.884 | 0.009936090854493488 / 0.01480948505923152 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 265 | 0.23410232827573604 / 0.2541549149900675 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 220.395 | 0.11781973342806089 / 0.2335045060608536 | 296 / 0 | 2 / 282 | 61 | 0 | 0 / 0 | 3 | 0.24151165535052618 / 0.2503278120420873 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 284 (100.0%) |
| Strategic LLM | 4 | 2.978 | 18.94770675 / 34.476793 | 2 / 2 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 2 (50.0%) / 2 (50.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 264, "hybrid-cpu-explorer-async-vlm-v3": 1}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.009936090854493488 / 0.01480948505923152 | 298 / 0 | 268 / 30 | 268 / 0 | 265 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.11781973342806089 / 0.2335045060608536 | 296 / 0 | 2 / 282 | 0 / 0 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 284 (100.0%) |
| Strategic LLM | 4 | 18.94770675 / 34.476793 | 2 / 2 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 2 (50.0%) | 2 (50.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/284 | 0.0% | no attributable action-effect or objective-progress evidence (223); recommendation rejected without an execution outcome (61) |
| Strategic LLM | 2/4 | 50.0% | valid guidance was accepted/influential but no attributed action outcome is available (1); no accepted, applicable guidance influence record (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 1 | 132 | 132 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 1 | 138 | 132 | 0.0 | 0 |
| 60.0–80.5825353419641 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `935b6401b7384d288632bf07b030110f` |
| 1.2 | 0 | 0 | 0.0 | 0 | `c675d21c76b54318b5aa6914a555f1c9` |
| 2.2 | 1 | 1 | 0.0 | 1 | `d4fc3ca7adc04a27a170475ee351faa2` |
| 3.2 | 1 | 1 | 0.0 | 0 | `599012a5cc2848e9a223eca212650656` |
| 4.2 | 1 | 1 | 0.0 | 0 | `47e2197660704efb995cb5ee77a0b754` |
| 5.2 | 1 | 1 | 0.0 | 0 | `8ca037c04a5f4607956c24abe5a23cd7` |
| 6.2 | 1 | 1 | 0.0 | 0 | `6897d74054884c4b9d3c0270684d0950` |
| 7.2 | 1 | 1 | 0.0 | 0 | `d2391177d36040e7ba28f7f2373e578e` |
| 8.2 | 1 | 1 | 0.0 | 0 | `6553bfd61a4f4ba491e3a3ae4e5ea0bc` |
| 9.2 | 1 | 1 | 0.0 | 0 | `3f9e59a517ea4301877f0b7174a28cce` |
| 10.2 | 1 | 1 | 0.0 | 0 | `ef047e6338f64897bc2844e83aec70a6` |
| 11.2 | 1 | 1 | 0.0 | 0 | `46707d40fb004317ad7e7f9b512b8bd7` |
| 12.2 | 1 | 1 | 0.0 | 0 | `ff07c34b74a64449880a5b3eb2572403` |
| 13.2 | 1 | 1 | 0.0 | 0 | `9e21c5643f814fd5b818e8962d78f9bc` |
| 14.2 | 1 | 1 | 0.0 | 0 | `aae0e806594f4ce397ba71af9a803e4d` |
| 15.2 | 0 | 1 | 0.0 | -1 | `87e483176fb14f6fbd7633e79e71c51a` |
| 16.2 | 1 | 1 | 0.0 | 1 | `5675daa92ca64ac8b4af33d78e5593e8` |
| 17.2 | 1 | 1 | 0.0 | 0 | `e65e1b08b79b4c0fb0160266d791d276` |
| 18.2 | 1 | 1 | 0.0 | 0 | `261b01729f184b34bb8ac12d315a22fd` |
| 19.2 | 1 | 1 | 0.0 | 0 | `17ffe79b41554999b36773cf1c5a4955` |
| 20.2 | 1 | 1 | 0.0 | 0 | `b9b8570ab0384807ac08a945ad0b44c3` |
| 21.2 | 1 | 1 | 0.0 | 0 | `822137ce70b24aa2b8c1912c4f9a22c6` |
| 22.2 | 1 | 1 | 0.0 | 0 | `02c35062e2d544108fa0409bc08f17e6` |
| 23.2 | 1 | 1 | 0.0 | 0 | `5c03ba036f1d4953ac336ffde4f6d316` |
| 24.2 | 1 | 1 | 0.0 | 0 | `a2082f84f76543d8993e5bd55e2f1624` |
| 25.2 | 1 | 1 | 0.0 | 0 | `12db51894e194bd59e97899e1fe093cd` |
| 26.2 | 1 | 1 | 0.0 | 0 | `db11366c630c4035a89f7016d9f5e2a7` |
| 27.2 | 0 | 1 | 0.0 | -1 | `dbc0709d18214e5db59ba667d3dce843` |
| 28.2 | 1 | 1 | 0.0 | 1 | `880d5dfb2257451d9e5b87c6a8edce87` |
| 29.2 | 1 | 1 | 0.0 | 0 | `b63a055339564fb2ae9a7fc3e810e66b` |
| 30.2 | 1 | 1 | 0.0 | 0 | `c51443656c2e4db69c2a5b03e2e48ed7` |
| 31.2 | 1 | 1 | 0.0 | 0 | `df4387e383c047469b492eb6090f5a3c` |
| 32.2 | 2 | 2 | 0.0011098779134295228 | 1 | `998d760d876a4e7ab99bf5c42e33900c` |
| 33.2 | 2 | 2 | 0.0011098779134295228 | 0 | `38dceea21742492db13f4daa050e2b33` |
| 34.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f64c5dc18048414a9ee3b029b9966979` |
| 35.2 | 2 | 2 | 0.0011098779134295228 | 0 | `73e6fe6fe5764d359785d33210871f5a` |
| 36.2 | 2 | 2 | 0.0011098779134295228 | 0 | `9e43680bfc744484b0af4443bab74157` |
| 37.2 | 2 | 2 | 0.0011098779134295228 | 0 | `11d3600021d54e40bf4d4cf3c9370095` |
| 38.2 | 2 | 2 | 0.0011098779134295228 | 0 | `029fef4dade54ef0bf38ba38423e5321` |
| 39.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f1aa1e04fee24ab8884e067ec741a103` |
| 40.2 | 2 | 2 | 0.0011098779134295228 | 0 | `fa8793002be64e71aed9cd38362fed28` |
| 41.2 | 2 | 2 | 0.0011098779134295228 | 0 | `5f85ba54fe8e46938367c3a6c9d48877` |
| 42.2 | 0 | 2 | 0.0011098779134295228 | -2 | `fac69959098745bbba2d40b57a78aa1b` |
| 43.2 | 0 | 2 | 0.0011098779134295228 | 0 | `d94d7b69325b4c389338794a76fa8661` |
| 44.2 | 1 | 2 | 0.0011098779134295228 | 1 | `c41d76c03e904ff08ebaa29d7aaa2ea9` |
| 45.2 | 1 | 2 | 0.0011098779134295228 | 0 | `e35a70f3bb6340f18c9152f1b6bb9125` |
| 46.2 | 1 | 2 | 0.0011098779134295228 | 0 | `577f3c9e41c44b33b80bca20006dc335` |
| 47.2 | 1 | 2 | 0.0011098779134295228 | 0 | `a6c2f5f165f04d2386628b0f7c53c418` |
| 48.2 | 1 | 2 | 0.0011098779134295228 | 0 | `3928a4341a934f32b3fddd81b8203436` |
| 49.2 | 1 | 2 | 0.0011098779134295228 | 0 | `3fcddd347604438e996717ef32ea7880` |
| 50.2 | 1 | 2 | 0.0011098779134295228 | 0 | `69e62eb129c64681bbcf0324d46d8441` |
| 51.2 | 1 | 2 | 0.0011098779134295228 | 0 | `f1f6bf2417ab431d928f91de6a626cca` |
| 52.2 | 1 | 2 | 0.0011098779134295228 | 0 | `805a208e0c95449dbb34ca70180c4346` |
| 53.2 | 1 | 2 | 0.0011098779134295228 | 0 | `809b1d8533544c39b2e83b846b87f903` |
| 54.2 | 0 | 2 | 0.0011098779134295228 | -1 | `f37e5149b57540baa9424b94d8c8ca6f` |
| 55.2 | 0 | 2 | 0.0011098779134295228 | 0 | `5964758f51b94719a5cc181df9dd5c8a` |
| 56.2 | 1 | 2 | 0.0011098779134295228 | 1 | `176f0b9f5f5849ecb53843d9f3797e83` |
| 57.2 | 1 | 2 | 0.0011098779134295228 | 0 | `b17882cb61fd424ebe72dee89169b6e6` |
| 58.2 | 1 | 2 | 0.0011098779134295228 | 0 | `55ce94ca024e422692331240b2de8a4d` |
| 59.2 | 1 | 2 | 0.0011098779134295228 | 0 | `194d04a98bd34be7a5691e9f96f0b0f6` |
| 60.0 | 1 | 2 | 0.0011098779134295228 | 0 | `6b6ef4b92f014de59936a3d899d552c8` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | cb0478b4f699454891fb3802d87c6001, e78e7e321667442a8e1284e6adacc726, 504a04198f634530abcdd9531fd588c7, d1be959226584ef5bfdfe0ebbb492d9a, d5fa212079dd4e6c9dd76035725dd2e1 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383, action:88dec47c43791522 | 12f417bc751942998d529254f1a9bfbb, 3879d630ada54ca3b1c89d0a4be3556f, 21b467a58e6c4145aaef5020ea1ae520, 8da59861b34f47748084a36934428a76, 3e531dd796a84ba195314bc68498adfb, 25adaf29d4df47f49091f777241c1c0e, d96719390f54415f9a688531d54cc052, bf2c1d42c7d747d8bd45fc2923f7159e, 22a39dedae8d4536a57f912555a56e8a |
| repeated_stagnation | ineffective | 0.9 | d5fa212079dd4e6c9dd76035725dd2e1, a8484c21e7d644b1a6dee796ca5a2261, 9a4f9ad335ca499c965a373ea074375e, e262a67b4d7c45ea83a4c99236dbf8cc, d7c87cb3aa4a4e06b31092b1abcc3a50 / action:88dec47c43791522, action:0d44223ff9a2d01f | 05b09874159d47c58c4b2536251e29ae, 9c2a4495184f44e497c0c23afbe00501, 41d2dc6edee34ef6837da3bd97cb5857, c4a607565af7478682a43f5a1b6dd302, 8048149bbe5c4a6c9c0b5fc0d8f082ed, e4d503b034e34287af88953755572ebb, f70be05317584168b3698aec2918cbbe, 9032548933f4416c89a06da6ae13f230, 5983a1816c1a4168bb03637ab5fef053 |
| repeated_stagnation | ineffective | 0.9 | d5fa212079dd4e6c9dd76035725dd2e1, a8484c21e7d644b1a6dee796ca5a2261, 9a4f9ad335ca499c965a373ea074375e, e262a67b4d7c45ea83a4c99236dbf8cc, d7c87cb3aa4a4e06b31092b1abcc3a50 / action:88dec47c43791522, action:0d44223ff9a2d01f | 973f6f396f46400fbcd371d667b01059, 9c2a4495184f44e497c0c23afbe00501, 41d2dc6edee34ef6837da3bd97cb5857, c4a607565af7478682a43f5a1b6dd302, 8048149bbe5c4a6c9c0b5fc0d8f082ed, e4d503b034e34287af88953755572ebb, f70be05317584168b3698aec2918cbbe, 9032548933f4416c89a06da6ae13f230, 5983a1816c1a4168bb03637ab5fef053 |
| repeated_stagnation | ineffective | 0.9 | 975d0c8229404d309c136e200eaac64e, ed81110cfaa947ea9900b6dad0198077, c09d558b31d74d87b2c0911012a4e193, 060263a292e042d5aea180355543dbac, 0433200eebb6457d8450bec7a8c24566 / action:79f5e0b637a7b713 | 3db07ed60bdf4ebca32be2279733244c, 68ddb84b874d451e8e18ffd86eb6921d, 885aff3b7e3948788730ee2319bdc63a, 727671795b5b41c0a1ce85eaf69930cb, 3b7a78c5b05d4f1ba5c5b2e9c6c60929, 303b1251c8e440f199faeaeec038e279, f5b3d3452f3d4269836d6c2e99690ed2, b548fc347b94403a8f9c1b393ae2a854, ac92ba5ee84a4e2285b984319ca2bfcc |
| repeated_stagnation | ineffective | 0.9 | 975d0c8229404d309c136e200eaac64e, ed81110cfaa947ea9900b6dad0198077, c09d558b31d74d87b2c0911012a4e193, 060263a292e042d5aea180355543dbac, 0433200eebb6457d8450bec7a8c24566 / action:79f5e0b637a7b713 | 45efaefa9a5245d7bb5866f46d7cbe19, 68ddb84b874d451e8e18ffd86eb6921d, 885aff3b7e3948788730ee2319bdc63a, 727671795b5b41c0a1ce85eaf69930cb, 3b7a78c5b05d4f1ba5c5b2e9c6c60929, 303b1251c8e440f199faeaeec038e279, f5b3d3452f3d4269836d6c2e99690ed2, b548fc347b94403a8f9c1b393ae2a854, ac92ba5ee84a4e2285b984319ca2bfcc |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `cb517f8116804423974a383e45de5d18` / `gga-1:blarglike:76` | 343889347b7144aca07292c73d4c713f, c55220ffc928497dab3c8c197deb4732 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0f35edc98f1e4af98e8acc29408b8c07` / `gga-1:blarglike:436` | ab3d3968b47843d09756fb1c91e9945d, eb74cbad0f08449a9aad7f2636358a19 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a134e0ab07bd4dedb6ec94ca8d030b90` / `gga-1:blarglike:440` | 6756a0b920644e749336bb46751cd068, cbf22152be7243e299f16d77ee1f6f8d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e40799b925bf44c6bd0ecf029106613d` / `gga-1:blarglike:444` | bd7e58b67f7740dda1548631f797a866, d94a28cf2c9d4d22acad0c1ef7a51f68 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `5cb11500e9f74ac3830a8be4bd1b9abd` / `gga-1:blarglike:448` | 4f910fddf92841e382510dff0de42da2, 2ef625a93fe342c5a10d19779590baf2 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `00da1d70e7dc4cb78b36a02615d0c565` / `gga-1:blarglike:452` | b83ad8f13f544c3a83200432e6dbf9e5, d3800318e78640dda4f47b67c846fa6d |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `64f7f9d6d6704a2d9c02f5fa2ffbedea` / `gga-1:blarglike:456` | 8d7bbe27d78849f98273119dffa585a6, 62c3f953fa8c46369a3ca0554b77bac5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `b0a7de36f1ea45ac8ed2d3d5d5831d42` / `gga-1:blarglike:460` | 9bb8732865ed4e2b95fbde736a85f213, 36e67b579a9344c2b34c38b3d1f6448e |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `533c8cf0459b4e2ca903b22c0da397b4` / `gga-1:blarglike:464` | d73098891b2f4593a94eb7628909760c, c43a4a39908b4c6cba6c6791990876e4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `26f80d822282410b95fc38d56fee9fa8` / `gga-1:blarglike:468` | 455283120711462b960b40bbace069fa, 2f96a6f0126b4c709299687b22ca8b13 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `4b87dcd5649741b9a85e17b5facce221` / `gga-1:blarglike:472` | f28fea25d59a4f58b37ff47343a2e089, 719ad03518f44c11837ccbb18accc9fb |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `e32b8bbb9fff417eb7fc525dd717ca98` / `gga-1:blarglike:476` | 62ceb2bf7e794a5ab5866e5406745473, 04a634904f5c4c899bd3c31184561d68 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 5 | trace_explicit_signal | 82ce4aa9ee8d42b5a349af45ed91c5f1, 0e0ca5072a0248228cc96c268ab00d45, c6fc1d25359a42209049cb75db73962b, ae12244f41d34d4d88a8234189aaf1f3, 28282fd30c4d4feaa7d398cc4a66592c |
| learning_failures | 6 | trace_explicit_signal | be122a7ecf364098b1a27c6a542df59d, 7c5d186982fc4296be7f6f606650e31f, 03ec471fe9a84f58b2099f03b93d453b, 1af5900408d64f1d8d81e1765c0fc8a5, 6bb674d71ea84109af435ce693c609c8, b5f34a5797854299b56b7fac6f13a2cc |
| objective_misalignment | 5 | trace_explicit_signal | 82ce4aa9ee8d42b5a349af45ed91c5f1, 0e0ca5072a0248228cc96c268ab00d45, c6fc1d25359a42209049cb75db73962b, ae12244f41d34d4d88a8234189aaf1f3, 28282fd30c4d4feaa7d398cc4a66592c |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=284
- **Strategic LLM:** insufficient_outcome_evidence=2, invalid_or_erroneous_recommendation=2

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 1 | 9 | 4 | 4 | objective_model_unavailable=1, another_strategic_request_selected=1, discovery_retry_cooldown=1 | 28 / 28 | 18 | 6 / 0 | 0 | 4 | 0 / 6 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:uncertain=56, no_compatible_confirmed_baseline=4, change_met_confidence_or_repeat_threshold=6, unchanged_within_tolerance=18, reward_has_no_action_execution_or_trial_link=1 | 6ec8a0df686e4f0d85dba14cd7f07f92, 894ee1a663e644f0a80e9436af05db9b, 44f2779e8df04c2c87107a5d90e76159, e0ee515ccca54b52baeadf7020c87cc4, 3cb38f6e635142b5b3f070eabbeeb52e, b7c14189534844459dd41e70d749a616, d64390d2235c4c61981aa470d5552a89, 99d9c04219ff408a9be22e9d547b710c |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 189 | 6 | 79 | available (114) | no_positive_active_gameplay_evidence=109, two_frame_activity_or_title_transition_confirmation_not_reached=109, no_confirmed_post_dispatch_gameplay_input_interval=100, feature_frame_not_fresh_valid_or_same_episode_scene=79, current_terminal_loading_or_overlay_evidence_blocks_active=18 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 27 | 9 | 8 | 10 | 0 | 2 / 74 | 21 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=19; assessment_returned_unclear=2; confirmed_execution_not_linked_to_decision=6; not_sampled_within_assessment_budget=51.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261209_0650_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 58d58137580944b0987d2ef107f15d7e
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 4b8a4f7d330a4e69a45a023b5e11bd3b, 0b4dc6b7aeb046a2900396c93f833cd2, 6dc05a391f1b4a069d63c3ca7a8499d3, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 4aabe0330d02449c9256d3f14960e1a8
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 55.8s; refs: 6ec8a0df686e4f0d85dba14cd7f07f92, 44f2779e8df04c2c87107a5d90e76159, 3cb38f6e635142b5b3f070eabbeeb52e, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: d56e4b4219714e76ac388aa535bff3eb
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 10a05350931f431981a5da5d58aba2ad
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: e5646cbeb01f41dc8cfa3ab5853ea85d, e89f0c3c9ed04bd79f64bbd8c493d742
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 429240cbcdad442bafe844c19326e4f9
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 70fada1ecf3240d093720beec8baf24f, a4b2df29dc7343ddb14bed2d420f1e78, d73f76a6059e4fb5b6e8747f92a7e768
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: a2b3142b671d4ee0aef92d5b773e5c67, dd71ad03f56e45c8aa6ffe778f021c53, fd8c58458f004f1b9eaa2fc7692a9f93, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 03efab6108e548b2b94e74591cbf7112
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4016724653f4f309e7ee2d9151b7ee9
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 3d26f92b564d44db80223b7db47ca39c
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 5713f889b0014c8fb53a3a87e12c145f
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b42ad48402484cee99ea97fa00cbff9c
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 0433e6c0db084f1c9694d1a489fcc429
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: 86c2792907484273bf92ff375082c6c9
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 3f9fa1d73af44a7b94952e66579eeb67
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4de0e3685fd1417c8eb5eeb004b2ab18
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: b2fa0e11438c46e29acb3be6a276e6bb
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: 5c6f7762f794491ca91134b6e7fbad81
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 58eb9cb17f454314b05951f9b39a7444
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: a408c1a1ca8143619512392d791998f3
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 40a832405e1b4787967f8030be499e55, c37d482cb7744637ad08025fc45c6bf5
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: 65af254add30471398dbfd819b6dc335
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 965893fb1a4845a2acc8c90aad0ee2e9
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: b451943afb61403688d94b4e9fb013c2
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: c09f081c14f945aaaaa82589af01eab1
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b7b2263d5b084f33b1b63e558f68df9f
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 544fd17862a3483eb042e831f2d3776d, 29123df5b80d4ed2b2037f7b844cdf0a
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: 21b467a58e6c4145aaef5020ea1ae520
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: 6a2f1d7b3e6c4966bb53cbdec25221a6, e6c5f78b27914cdba998192e3e60babc, 30366f8ac4984b12a3344664ad07dace, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 87286798847f437b9836f7ae6c73e0da, bbd6608508364fddb1cc45ebd5682371
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 45ab9e4993984bfe8a964c93978f255d
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 6876cd3a73b144be99b6b9eba4ec114a
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 837e7707e01342cd870fbdcff1bca85d
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 9a6677a5d0b7467abd73f6afccd12ce8
- **2.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: a0b0ca83a6f54231918bb801fe8895ae
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: 7f7040f02bac4b22b44e9b40bfa0f8ed, 3048fa6887c44049ab3d355e15d4cc57
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: 0f30c87180bd4531ad85cb1441340034
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 31cb01a60f3a4886a38cbdcff63ffe79, 3691fcebac4c465d9a629b0877a9044f
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: f6c560f0eb9c4d32b9a86ed3c76269b5
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.48, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.48; entities=[]; refs: f0adcc54ea81457497a9712e6687ada7
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0a56c1ba5d5a46588191d958419c1564
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: fc2a04e1ec1d46679fbca4b523d4f4e4
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.46, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.46; entities=[]; refs: ac48684f66de423b80710d18349741b1
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: ec8ad5c3ff0240049beb7405b616d6a5, 12d6cd2daf6d4467af4657a51c3ce213
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 3e531dd796a84ba195314bc68498adfb
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 9bf59d91a49f4acdb834eb2463219612
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 98143084bbc7461989db317e5b6f0720, b6957651f5e54e37a8c2121001dc1900, 98cfff77c75b4c0d8ef5481619a37eaf, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 2b4ef6fa0f984a3b8c9d31157f461e9d
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.46, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.46; entities=[]; refs: f242cc72f6b04ef4a80d3f5f898ba9b5
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: f1cffb149cd345c79d32c955138f5a60
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: fe54ac5b9900456cbe07a2d777a26060, d277210571d7400587a01a59de6f87dd, c341a7165f2541bcab4dd5bdc4fdd9c7, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 7fe18ae69a18498d80f974d78c608089
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 28efbb36a4b4453bae60bacdf5ad04bf, 55c179d1408c40ef98bafa83ee359577, 494e289030054e63870306607b44e035, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 6.0s; refs: 90935d3a0cd4411f88ee0c3f7c66228c, fff3b9cb11e1418dbdc73abdd9850f48, 8506fb6238e4434792d97e0260cc93ec, +5 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 92188ce7164842638b1a2ba470369537
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.42, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.42; entities=[]; refs: f31e528043824b8f9ea6821c891cce91
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 253b90a2689e4aa6bd57409e18f65e6c
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:465, identity=0.40, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:465"; player_identity_confidence=0.4; entities=[]; refs: fc58ca04efbd47b9b216c417270b5bb8
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: 59814133074540c8a1f642335bfd4121
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: 7969628c94f14aeda7ca3e16c07968c9
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: c41de47faab44ae2947903d7efa6b8c1
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: 632aafaac5d043ad948074810f125edc
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: 85f7b078c362492e8b654219f9069ff2
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: 0ca3f0683d2a46b0b5f2a1436462793f
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: faa5e0f9ced84f9589318bda7a8a0107
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: a28dc87c43b44750a083c6f9978daa75
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: 20e7f8b8f81749c3b9395d0152ced44e
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: c66b9bc678014ed4aa9c53f41fc460da
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 8764ae12eb834cd383492ef835bc68bf
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 31f37775c61a45ec8a400ef90423dfcb
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: 1ebdcb82b5e84d50bf9a8c3fbe906683
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: 8caa6109f4b043b9a90d2ce5c43a8895
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: d8130f1b056c4c54870aea3cdb521be6
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: d18b1cda373c4877b91c72452a0db2a1
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: 56cecd3f05a5413fbe594d88a14bd026
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 50daebed2c3143dc9f1a1dda17f14261
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: a9520e65680e46b1904cdea0171d0443
- **5.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: b1b35dccbcb84fa7a1b29e0be7fefcf2
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: bf62a5e7d76d4d6e81533f56db23aa30
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:781, identity=0.47, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:781"; player_identity_confidence=0.47; entities=[]; refs: cdcc98305d8e4af7b1f043c8305d44af
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: cc9f39eddc934023829492b40eded2a0
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 67a08bc8a5b94d6b9f9c51404a7d7a20
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 89f70239efcc40c5b6a9643f69f37a19
- **6.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:124; expected_effect="produce the documented effect of ArrowUp"; refs: f5a1651a8b434e33b96927966df35b7c
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: 3d9a64bb234c4d80a6fbb07b78345b35
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: ee7082a940d94989a49a85a2b1b9eb38
- **6.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:132; expected_effect="produce the documented effect of ArrowUp"; repeated 5 times through 8.2s; refs: 3f14db27296945a0b40f24fbee7056ba, d5f9f689452342ef9bb42fea16e15c4f, ea4b8d5b022f4966b7e1c6d6de1342a8, +2 trace refs
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 22b58d6d161b49cd88068b6da5d4ebda
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: 90b3f03de7eb4fe487c076e9906a6d6d
- **6.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:136; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0b405d4e8eb4139a33e2eaf683be636
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: 205c1086b7764db6b23c3a76a66c5828
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3c54945fdcd94a3d94adadd575789f60
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: e7e4f185e84a407a85f1b4ddb621a118
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ec0e02747b3f4466b9257413f6569291
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: 4f0a395d9704406d82b704898ec96d7d
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0103f54ef7f24cb2bd27f288ca1dcd0c
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 91bb0701c27344ed8b727d909346317d
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: 65cd390efacb461cbd4cb8d63101ae5c
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 44c905beb1cc483fbda12d9f4b5cc1f4
- **7.86s | G1/G3** Objective refined: {'primary': {'text': 'Gather nutrients from flowers and batteries, then descend the stairs; score is floor number multiplied by nutrients gathered.', 'source': 'documented', 'evide; obs=gga-1:blarglike:8; reason="The screen is a title/instruction view prompting a keypress to begin; the immediate actionable subgoal is not yet activ; refs: 3f1ad3d53f024d8b816c9da355d35ec0
- **7.86s | G1** Objective validated: Gather nutrients from flowers and batteries, then descend the stairs; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: 7a683803633745009e4b85998dc7d322
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 4fe3f3281cd1465d89badf397764c94c
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0d7de984dd64cf583cf4eb9e5954f4f
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.0s; refs: 19af0db593e84d1085d8fd067283f65b, 9a853b92bdff4115a33f0ef1538bd415
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 80a2ff97abc84e1d9cc562d02f324223
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 23acc54472ef4fcd930373db4f67d04d
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 28 times through 13.8s; refs: a6a239a2723049be88b34627e7b40887, 3d51359dd35b435c86b8a51e63928a2a, b16cc0ce5033450bbdafebda36d246bf, +25 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 664e19eed0eb425f8cb56eedc3d16e93
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 13.8s; refs: 29ea1948d9584d50b452b6b48a3cad83, f96bbbc3b01d47e28a2c5317fcc52315, 274b06411e5043f3be8e372540bf89a6, +25 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 4ceb9c3ed9bd446e924830b96b7fbc73
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 08a74303194340aa8266de50d268fb85
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: c5a6c3dad0234d39a93f3134d896b602
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 133a87f4f2f645f890029220613f8eb7
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d26685ac70941c78408aecb1b291489
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 13 times through 13.6s; refs: 9d0b6403711c4801b6d77c5a0f8f7bc9, 352f36f127fb49b493fd194906268423, cb425d248ffa428a815aa56c0a8b0d9a, +10 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: c06aaf5426b94f9eb2c0b3a3014ff909
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 75e6058db6c34cd7ad845a0130c6f983
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 73a46f9c957f4e93b18edd0656636417
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: abce00dde08244ea83b4f9150b1b10c3
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 639d3f3fb3fd4bbc8c821a81d392a1a5
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 852654cec4c54813b7bce200f28194cf
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: 5301ae6b86fe495a9ce0a026916da859
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: 4fa93f695de7462c867ffa4fbaebc99d
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 7de9f723c8fb474c9759aa68d7c72a93
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: fda620b37d094b259e44f9507f383349
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: 8c61c37dca684562a69e0e9de8a5af7b
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: 7036bff4af9947d7b2bf23129a498ecf
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: ded05dbc937a463da0ef4f05d1660243
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 8d41fe8b4af34c2d97b0705f66740fca
- **10.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:216; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0fd2b630b934faf89dc8a603da71a48
- **10.83s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 79.81096105696633s; refs: 694481c2a698417a979f91c6e0799250, 55bf01063bb74ef3a0c543be798e1a2d, 0327edd1402b42fd87302151908b46c8, +255 trace refs
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 644cedd6b16949b0a4b0503457a5e81f
- **11.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:220; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 93128408eeac42a1adc2625c0d3efb32
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: f8bbd1913aa9459a97aae92a74a951ab
- **11.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:224; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cd63e3948447484297e8ec19f83e473f
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: 9c5fd60d14d6424696a05be151d0c164
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 084cf55ba87943dc972bb8ac1c65361c
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fe3e2bc862b84585b7e03ca329b2c904
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: dafe7ad4905342bdb4376de938b0aab0
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ee74b88267064a7d81775b6e082cc45c
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 56c92db70af14caab5ca001e45174c3a
- **12.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:240; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3ad51de9cb884a0eb26b4b4b8dd6a9fa
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: a81f1f57cae94026a1cc76f1ac10bbc5
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: a8c5f58c2ebb4ec4ade6097b5be81351
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2ff4ed7ccc804b659d4e694a093cc22b
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 28e2bc1e745d4bc49cd3f5c264f447d5
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c33d0238bc6f40caadcd669209039cb2
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 24e879e91d69495bbbb4ab1969817534
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 30c9abaaac1649e9b8387df30cdbee5e
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 568b944446da46359ccc8bf2dae60fe0
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9539185a841d479bb085f80b25235de3
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 92aefc8f430f4c2b92428d7de3514f9d
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: 92796244257d446a87bb06c54dd1abea
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 19041e326c5a490e801c879011ac9daa
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: f83a929c23f44902b55f2de14c8c3329
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a4e1992fd2a647d3abbca7487e8d620c
- **13.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:276; refs: b3bcee0e723347cab4d1f7dd0ca9ae24
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: fbd891ad226e4a1d9ea7f5728bf2a320
- **14.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:280; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 33 times through 20.4s; refs: 9aef06ecfd7c429a952d2fb14465c381, 30d1d9f6a148424298a8d83823f7b529, 3fd0efadbcf045bcbd00abaa6824ce27, +30 trace refs
- **14.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:280; expected_effect="produce the documented effect of ArrowDown"; refs: 1a1bf0d59bcb43938e97a57db0a47486
- **14.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:280; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 95d343a797dd40c88d4578c499d7fdec
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: 015b0a340c1941a194d2047e3acf2aca
- **14.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 39e8a5d2ee14439bb472c0ae3292299a
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: 87f1ab2bd4ec4f4f8270242ce8d881ae
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 3cb59e54d600426399c867efe0c27c61
- **14.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:284; refs: 7e06fdde8c1c4e38a39ae5c9618e2f41
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4e178fabb5a4d32ab56a8c2f2f88d37
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: bc92525fa05147ff97427a257d3fc008
- **14.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:288; expected_effect="produce the documented effect of ArrowLeft"; refs: d72e75d543bd4207bc327c9b0f24b9d8
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 19f57b8d623f4aeba6bc43741602d5ec
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: c7827e3067124c83860e8290ab3c423c, 637ec9df28c640d1a01caa3858cd8603, 0f165c8e852048149d0c9b760d44032b, +2 trace refs
- **14.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:288; refs: e451f841f7e64f82b3c6be21d3d8aeb9
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72cfe8b1155c41ea9e6f56bd43e2789e
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: aaca7c55f688414d9f514271f2166aac
- **14.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:292; refs: 348e39c0ce1a4608b2c0b0780af5389b
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: af30b8d3a6b64a34bfddc72792d8631e
- **14.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:296; refs: 390b124a7f5646c59f982f0ea3fa3768
- **14.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:296; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2886c4066bcc46d6bf55d51b4dbf273b
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; refs: fb5b26909c5049ef85f672dcdf7ffe9d
- **15.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:300; refs: 917569f0eb8344408376ef1e21512886
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 75fffe4fcd6749bab25e5f81620c0881
- **15.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:304; expected_effect="produce the documented effect of ArrowLeft"; refs: 8375cd2e68a547aca518f8bab91aa9f1
- **15.20s | G2** Lifecycle success; obs=gga-1:blarglike:304; state="success"; refs: 96fd2fe23abf4fb3ac49a8688bfe0b30
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: e324168d53dd4674bd1c4313c93de3e5
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 851db240605d4e348fcb75b3b2e4ee52
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: f414348e932946eea099ae08264200d2
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 20.4s; refs: 3fef9053d48f48b292eaca7f40582585, d0895c4cc1054b9c91108db70ecc7954, b1f45bab337d40e78fe6bc858063e797, +23 trace refs
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: 75e99b6f9a1c436c8f9975764053eeb2
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ac9ff700e6304223ae76c74698890093
- **15.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a4017459d65143609c112e55916c1281
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 2a79db298426444cb53c3a2293430a82
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: bce84c9f38db423395831047dd08d5cd
- **15.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:312; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 74615628e1bc4ec2a73b5602d69f9a2e
- **15.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:316; expected_effect="produce the documented effect of ArrowLeft"; repeated 12 times through 20.2s; refs: d96719390f54415f9a688531d54cc052, 22a39dedae8d4536a57f912555a56e8a, 41d2dc6edee34ef6837da3bd97cb5857, +9 trace refs
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 1db23aa965244d00bdf2534ac331c68f
- **15.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:316; refs: 33a07b10178a4fa798632a2632a4090b
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d95a83593edf4f7a9501277a46946b62
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: 40b4a47f3a4c43b1be2a3f0e420b6f1b
- **16.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:320; refs: 1b2590c16b704ef8a84014a147e70b3a
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 444d7bdb68a8433cbd0167f3df80725d
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 42dfb622837a4b379e6fe9e7e999d2f1
- **16.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:324; refs: 033fd595fc2445b08243ae0bbe05e876
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: a8f1d71f64c34a488f8ce34e576e7c43
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: f063885aab2547be9e54e07c3f21a6b5
- **16.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:328; refs: 6f83e49e480a4522b8d1a78ec7408242
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 67251116e1a44ced820295db84b38151
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 10 times through 18.4s; refs: 1a3003dd4c894fe6ac3d1b77ec85230a, 19d5eb3247934c97b16f937353462589, b49e3a3feb324e189bad48fba6a823ec, +7 trace refs
- **16.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:332; refs: 53d928de086f40e09091242dfd9de65f
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ccc1079fb82e4ccc90c0de523ef27b67
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 3e6c32a036ad4a7f9285678ecba7be8b
- **16.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:336; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2d1605b8a5ff4609a04e33fb306fd754
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 2546a3c505234dcca6a4f03f71fb5e40
- **17.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:340; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 21f1fab1315f4e7cafc93aecdf85648d
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 02d16875ec0a4309a58c91663e97a1c8
- **17.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b02c68751870477c999d24967de84916
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: 338f25a5927e4579aa4798bdf22f7c83
- **17.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 71d4c7fb502a4b92bfc89a07533da4a1
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: 68444d7e550b4fd0b45523c9b25e5faa
- **17.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:352; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: aebc1d54a5d64cb5b36bba09275a0cee
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: 68eacde7abbc40bbac20785220cfa21a
- **17.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:356; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 7f236c08dca74dbb87655b34d1251bcc
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: e24b61fddbee4aee9c7fba17d4946468
- **18.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:360; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: ad27ed00cb444dc285190dc8c80eb0a9
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 953de1ce3b88482cab52b2be69136fb4
- **18.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:364; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 3149bf64e9d842248e0b3425408b9579
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: bff4dab920f6429d9cf380f41dd4bd06
- **18.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:368; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 0a0002efdcac4e5997befd29bb32dcf8
- **18.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:372; state="active"; refs: a5e75458834e4501b98ff0f39b82fcaa
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: aae6c67bbfcf4ca6bfbdb9c380352caf
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: 842aeacc125c4f8987327026a00bab12
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: ea67af07e6474560b67b172a3431d3c5
- **19.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:380; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: a522f8f6dd4b4b3997b2a4c012633dcc
- **19.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:384; refs: 517b3dfdd6ed4105b74c35d30d4b7cd6
- **19.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:384; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 138811f6a9544209bf0f0a733c55d19f
- **19.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:388; refs: 30645f948cc84be2a32298c8d3fef5ef
- **19.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:388; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 17da0ed63af04ca6811dbceacc22cef4
- **19.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:392; refs: 41ed817aef074b91a0c80e8615b34ecb
- **19.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: a7a7f909c59343c8892da53860545271
- **19.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:396; refs: 5d9680105c78444fb3e461f690a240a4
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: 81f376c5aa2e4c4987717bc393f13272
- **20.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 77b37a40d24f40efb2ffdf6625daabcc
- **20.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:404; refs: e2d63076f09549f09ea01e2317654783
- **20.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:408; repeated 2 times through 22.2s; refs: 436b7c6021a543da9865638241d2ec12, fa81fda2c3fa4fb5898ea7616c165e88
- **20.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:408; refs: e7bd1703a3b14820b2db58c2a9c218b2
- **20.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:412; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 21.6s; refs: 9774acb4a65c444aa04d581257de0da1, bdefb2d549fa4c4da6220fd4c7ecdc9d, 8b75bf44a537468889cd8e3f5ad4e001, +3 trace refs
- **20.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowLeft"; refs: 115a0cbea8e64646afc3cf8dc03a5498
- **20.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:412; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 25.8s; refs: 0137e9361159469eb5c1dcc1ebd6c5fd, 394197c4ad2444cfbec3bb38218af19b, 0d89abacf1d546a3b0566bcebbb8d1a9, +24 trace refs
- **20.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:412; refs: d8279bfdd6af4788853bddf68e8a193b
- **20.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ed7782a275b44721a928d5ce1d899206
- **20.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:416; refs: 2e1ab659c85c4364969e4646b02e3e2f
- **21.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:420; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 23.0s; refs: 708ec83f8d2044e1bcf3ce0e6e78d235, eea2534553654a54a2ca8fde06da5491, 6fa144fcc1824b4ea7bec6df403e0ed6, +3 trace refs
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 37e956270cde458cabecea88484a8f94
- **21.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:420; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 1792c4318d2e488aac0e5d7d19557a0b
- **21.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:424; refs: a2481754497240cfa1911391be763856
- **21.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:424; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 2453f2e5ef94485bae272956ce07c194
- **21.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:428; refs: 508a512876754fe7a3431ee0ee6cf358
- **21.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:428; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: c05352a3db134645bc07f69ea12b0a41
- **21.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:432; refs: 95bf3a09215446a9868e70de2a85c2a4
- **21.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:432; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: ced5bf6d9d3b4c65a8834b82b2e93d2f
- **21.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:436; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 13 times through 24.2s; refs: f0821e97a89d4eecb3f614c7ff75710b, f3a362c3a6984c528194fe324ca4d7c6, 735453614f9a421d82801c263cd9a553, +10 trace refs
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 1744662dce2a4d6b81afee2df998524e
- **21.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 8f4f4dad46734a7faa698732f3a56237
- **22.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:440; refs: 746dfe2a9faf41b4bf71dba504e3820e
- **22.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:440; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 97de966b17b0410d8ba047d4e5151f50
- **22.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:444; refs: 5c0440a6ecc840b7959871f56902d9dc
- **22.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:444; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 4ff7d0a651d14523a8ccca3db1c5beac
- **22.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:448; refs: 9b3620f9809447eaa60bc996b2503a4f
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: c288410d5a524ed6aee7baccfe828093
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: c4ac121f1e6b414f854b12fa6dd1fa20
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 8c93f322d13f46028bab9fd5812d711f
- **23.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:460; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: f3a0fdfc1cf1433f92215868f4ee377a
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowRight"; refs: 9f6567cf05c14e7ebf466521832a5c29
- **23.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:464; refs: a829e57e90d042d2b4c913620af1b1f3
- **23.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:464; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: ab7e274948c54c12a987678118e1f1cf
- **23.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:468; refs: cc9dac21646a40c9a64b9bfde3a52d66
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowRight"; repeated 6 times through 25.6s; refs: c1ff53cc33ab47e4a82ba4edaa0c573f, eb32a3bb13be451f857f157d90b224ea, 04ac37a65bde4c879ea06e007333fb38, +3 trace refs
- **23.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:472; refs: 63be92815fd54177b1a8e0f41bb54324
- **23.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:472; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 8c26f4e3167147939779fb073f07029f
- **23.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:476; refs: e7ee528794804bcdbbdb7718a0219710
- **23.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: b117650719d44f238eabf1a6014cb5b6
- **24.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:480; refs: cd0671c6676d492a84615c49a1534ffe
- **24.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:480; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 31ac456194fc4097a4c338a734e872a7
- **24.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:484; refs: f604117657a5435ba8390bdc576e854c
- **24.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:484; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 475e9cdcc3fb4b9f88405dff887bfa28
- **24.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:488; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 24.6s; refs: 9e620e2017bb4eb698f97ef6be967e72, 82f520006eea4410aefe82f5e34c6d8b
- **24.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:488; refs: e1403beb503d4012afa63b4265b9aa1b
- **24.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:488; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 9f0c6183888641808487fc51c52903cb
- **24.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:492; refs: cbc2696ec0ea4389abfce9a275d83cff
- **24.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:492; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: c9a3514c23ff47b89a81ce8e99faa740
- **24.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:496; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 25.8s; refs: 0fa2e360ca85433cab456aacaca6da31, ee5d0dce571542f6ad95104a5f39829c, 2054e94e5fb84df8983f7aaf63c6c85a, +3 trace refs
- **24.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:496; refs: 3d22a127e0cf4aa88876b668a7063567
- **25.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:500; refs: e0f37c9854e6444a8fc9e518359fa069
- **25.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:500; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: f285f50018ce40c7ae8b2be3511cdc90
- **25.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:504; refs: 4034ceaf1ddd4f0bb9f82a9ff82c0dce
- **25.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:504; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 214e15423346427c8685758fb7412e6f
- **25.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:508; refs: 956adca64a604e18a7d12f3bc3c575c9
- **25.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:508; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: ac2742f523c743b680362d8915be4485
- **25.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:512; refs: f176ca7ac8d14b38940bde7aee9fee0e
- **25.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:512; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 623af033c88d4da28ff35f65c9572c3f
- **25.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:516; refs: dda602580baf412ca5a8c5a3e53b058a
- **25.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:516; refs: 6da59ef823984369a50bd1ab40b8cba4
- **25.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:516; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 95db5d1b407c4ee9a6dd61130c685f61
- **26.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:520; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 6c83c080dbde4934a8cbdc27233c1fd6
- **26.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowRight"; refs: bc9f0a5eff544bb197bbcb8b19be235b
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 919a081208584aa1b87c3dd0502d1df6
- **26.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:520; refs: 1c7949695052483db91e695b2df2cbe1
- **26.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: a4294543f44b488bba534f0868927617
- **26.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: ddd1c81346c4414cb2b03fee9b452bf6
- **26.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:524; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 2a589cd3cf24435d99a116a3395eae80
- **26.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:524; expected_effect="produce the documented effect of ArrowDown"; repeated 26 times through 31.2s; refs: 1edf80dbb15a42178b14309f5dc8dbc7, d771bd4b41d84879bbbda75e9dbe6050, b1bf74b18f534dfd8292f63b896bdf5b, +23 trace refs
- **26.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:524; state="success"; refs: 6c1f648e597b453792c96a58a5cac1b7
- **26.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:524; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 2eb79785224d47d4942786a39021f431
- **26.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:524; refs: 71a0626d9f734cf9bb06bf7d4a53af9d
- **26.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 46f3d492cc994c9e8ac268309b16140c
- **26.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 13d9ab1c420c440f8845ba063de63451
- **26.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:528; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 12eba7e9a8754a6bb1f0f1709494d219
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: d147c1a201da40a9b4c09523e1e80235
- **26.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:528; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 27.2s; refs: a12e8794ae04490c811d7646e1161cd0, 994a61a2c1cf443b8ed21d1a2ff1298c, 8df06f8c152849458f5cc1cf952247d1, +2 trace refs
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 24f5c4e9fe874fed866051c3e635f17f
- **26.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 162c6062c33646049edc6e0fccdb854b
- **26.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:532; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 27.2s; refs: 3b61272196664d278a3f13f4d32c4e4c, c9c34e1ec6a04fafb1f934213f8ec9b5, c756c542cc184e4b951370f69470f106, +1 trace refs
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; refs: 3b8681b3243a4bd4bcdcdbefe49ab8a4
- **26.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:532; refs: 3206032bfbf04f7cac7fc4a688c74382
- **26.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: fa5bcf596a1a4583a1f9c4e07e20ac0a
- **26.80s | G2** Lifecycle success; obs=gga-1:blarglike:536; state="success"; refs: 6255288ddb5d4a189c3c34afcb5f47e2
- **26.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:536; refs: 63ec00c04751416192b4d296a11043d5
- **26.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 535f8ffbbfed49f6b3a8db3e9a619f01
- **27.00s | G2** Lifecycle success; obs=gga-1:blarglike:540; state="success"; repeated 2 times through 27.2s; refs: 11aad29478914d5f9ef887343cb3efa4, 5a5c50a99c584863b4573b87c12e5b65
- **27.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:540; refs: d2a994c5da194fb0b4b6245da4f98fea
- **27.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:540; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 9dff67e8c26e4408a5a4bf95919ebe1f
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 1712b7ecd52a4778902586be9ec64ca4
- **27.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: ead3122a4b1b419c9f0ef09edfb1b9f7
- **27.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:548; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 27.6s; refs: ea38df29084e4b939687e4aa554950ac, e833b559e4364d4ba131bd7302f69101
- **27.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: 72a862f2b2fa42c8ad5dd8f393cd94e7
- **27.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:548; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 31.0s; refs: 0da1768d78ec4e9099fa52b44f78f87a, f0afbc7e68fb469cad3b8ab4241925c2, 7b9905ff03dd4191a70d967e5f2036aa, +16 trace refs
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: e67a6f641178469dbf71aaa35ec129bc
- **27.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:548; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: 9b3c68f21a5f44e898ae4add3be7ca1d
- **27.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 1c8708c1d9f94d59b660068105c53142
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 0a09f8ac2cb1458090cfcc33f2c8a287
- **27.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:552; refs: a417892f5a774245bca76895dc251a6d
- **27.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:552; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.56; entities=[]; refs: aaaba38240b0403bbc860ea437bba007
- **27.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:556; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 9465388aa31e4cde8dd6fca6efd69784
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 998b74942fed4620b4d76b828189baee
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: 4106ecf18e0744d0994324baedb7edb3
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.69, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.69; entities=[]; refs: ed73ca1aa4a44b09bbba4a12897bdfad
- **28.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:560; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 28.2s; refs: 41a25628ee7a4b9a986e223193978624, c199ff76323a4a828b08df5b65b0f130
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: 25ed358270984ee6adaecd52764de42b
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 09ed68d4c4604e71b18b8200e100afe4
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.69, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.69; entities=[]; refs: ba4607fb7ba14d66abce95bc30fba3e4
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; refs: de192362bd9141e1825f78e4a2c6e2d4
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: f2ea468a47b64c5d8ce1a44bdb681a23
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.69, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.69; entities=[]; refs: afd5ab62a9b74fd8870d7241d6dfd306
- **28.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:568; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 14 times through 31.0s; refs: 888bb545b38c4fdfa60568032c40cd3f, b8ccae91c9b14357afedd2b6f070384b, 131d7bc18afa4bd1827ed49feb7c918b, +11 trace refs
- **28.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:568; state="uncertain"; repeated 11 times through 30.4s; refs: fe05fb7609d44c768cbdea2c7ce3f558, f45e3e6b58334d5c96577135ccad323f, 90b38ee9f1b64b50b4c6eefe93ef8702, +8 trace refs
- **28.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:568; refs: 81719da61d874beea0b93222784fa89b
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: d0dc24de09dc4265b86f1f8874d826e0
- **28.55s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:436; repeated 54 times through 76.66537324700039s; refs: c3a67eb966524e4b887ba77fc6318fa6, 31c571e963744d4688a486c8fd779c1c, 3ae7f97d84c046c5a8815db58f965368, +51 trace refs
- **28.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:572; refs: 1a4f210d95694c3a9bc3106e31661b8b
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: da279f2eb44c45a7abe1fca23e237880
- **28.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:576; refs: 506f47b549134f479f3a046386562c68
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 0b8ba819f67e405abd1d4ff5318bb2eb
- **29.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:580; refs: 5fb8d959cf07429fb5794b84670d9e2a
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 953bbfc2b42e45d792f291321f65679b
- **29.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:584; refs: cd719465d2304388b34eb5589ff0df79
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 991b6b1e5a3f4ff38693f8db4542a960
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: b1422b200ecd4143a2ecb5a5a948c587
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 1ac1572578094bafafd6efdf958678ab
- **29.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:592; refs: d7789aba536a4064887613e635fd1e18
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: f8d8916656af4bb18a3c47c6beba09c2
- **29.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:596; refs: 3887352bd8564aed87fa286e79771b11
- **30.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:600; refs: 3d45517ad06a46b997350120d1ce7cce
- **30.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:604; refs: 85da940786cc406985182d21dc76f960
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 67a9864b47384edaa73bdeac355720d4
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 383e743e20a642798757c2d62abbd675
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4011, identity=0.73, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:4011"; player_identity_confidence=0.73; entities=[]; refs: 4107ada0f3414d219c5593b793620f47
- **30.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:612; state="active"; refs: b473af68d1b144f7a6665940e7c58641
- **30.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:612; refs: c6816d5e515c43a4bb86e65f41e9eb5d
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f0fd3d1fe8ab4f64b60c038054124c90
- **30.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:616; refs: 7ed4718f27b547eb80c3300689f993c7
- **30.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.81, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:616; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.81; entities=[]; refs: f07884f996714763ae2acc8fc202d9cb
- **31.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:620; refs: 5a605a6233b645e0a9f678676d28f83a
- **31.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.85, position=unknown, entities=65 (+58 provisional); obs=gga-1:blarglike:620; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 833e46a81efd4fbbb44c02c28abed31f
- **31.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:624; behavior="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:127"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:127"; visual=appropriate; refs: 1537c8dafde64c659998d4c6c38896ef
- **31.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:624; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=appropriate; refs: 108c5d187b6b47f693d26f902a55b186
- **31.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.85, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:624; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: 2cd28e4cf2b643138fe10adc223e935b
- **31.24s | G6** Learning update: action_sequence; obs=gga-1:blarglike:476; outcome="repeated_stagnation"; repeated 5 times through 71.58791308000218s; refs: 12f417bc751942998d529254f1a9bfbb, 05b09874159d47c58c4b2536251e29ae, 973f6f396f46400fbcd371d667b01059, +2 trace refs
- **31.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; refs: 46cba4b808074884998649533091c773
- **31.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 8d64472476cf4e81a94e405b56ef5210
- **31.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:628; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 58fcc2117ac74825886f0c96b4a428aa
- **31.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:628; expected_effect="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:127"; refs: 93384c6bc32f4a34b43faa38e4b91c17
- **31.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:628; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 82ee6e38d4df42fca6d65f2c57ddf7a3
- **31.40s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:624; refs: cb461281e8874990adcd1123965ef3f4
- **31.40s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:628; refs: 63760304e71d4f8cbc3e72d285a91943
- **31.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.85, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:628; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.85; entities=[]; refs: a453275009cf40ee8bd2a07df9f2d3c9
- **31.60s | G4** Physical input dispatched: ArrowUp; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; refs: b006b2a947b54e5aaab6f441a68a5032
- **31.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: bb3bb9e7bf52463cb0300359725c14f4
- **31.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:632; behavior="follow spatial navigation plan"; action={"_entity_semantic_role": "spatial_control", "_evaluated_sequences": 125, "_minimum_threat_distance_px": null, "_predict; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 6396ce7844bc4fa28d908b37b271c39b
- **31.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:632; expected_effect="produce the documented effect of ArrowUp"; refs: 7024ec0d1f6d4ba083c9f0ac0cdaef5e
- **31.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:632; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: ec1a2aa017fb46af85066fe0d196dac9
- **31.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:632; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 3bfdadedc9ff4fe68c4af76326ccf207
- **31.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:636; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: f975350df622482ca6710e2013d80b24
- **31.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:636; expected_effect="produce the documented effect of ArrowUp"; refs: abaf51093ec049a9829bb5e3147d43e0
- **31.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:632; refs: 416f51f7f51a4ee4890fb73f3f43a0da
- **31.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:636; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 6458d31e24dd4357b6319d4f29958eba
- **31.80s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:636; refs: 5c51333773cb4978aa36387aed48f588
- **31.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=60 (+58 provisional); obs=gga-1:blarglike:636; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 4a061083eee843c698d67f7ff4bd744b
- **32.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:640; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 32.6s; refs: df3887de61ef42d8a5bce5e2b8f1e361, f10e98a3d05b47528ce30fbbe216a7ad, d6bd54bbf4b341acb8a61176fdd4a4fc, +1 trace refs
- **32.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:640; expected_effect="produce the documented effect of ArrowUp"; refs: 6e9886a6de624c258f9c7133be581792
- **32.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:640; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 32.6s; refs: c323a0cee9dd465eb47bda5010343d84, 1d52bf85a274401fb24bbfad35558be0, f58dac8cde97447a9e0b6d9c5fa61b8d, +1 trace refs
- **32.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:640; refs: c9d4efa21eec4b20a58e75979316a448
- **32.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=182 (+58 provisional); obs=gga-1:blarglike:640; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: e7c604e625ec49d6921d8e242b54df56
- **32.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 0a9e372aa9cb419b887c16b485d701f6
- **32.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:644; expected_effect="produce the documented effect of ArrowRight"; repeated 4 times through 32.8s; refs: 73530934d0c3493698320d1c380c4a6a, 783e2a6d4d034371b68ae3a26f91c1ce, b178b2fbbe364db389cfa1a5114021f3, +1 trace refs
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: d3433f81eb5c431181d90701c4c9b95d
- **32.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=58 (+57 provisional); obs=gga-1:blarglike:644; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: ed713f88b76c4c3c8e00dc76cd08a879
- **32.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:648; refs: 9886f96ecd0a42679c088031380c0357
- **32.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:648; refs: 5374595abc8b43b4a840b5456fdbd759
- **32.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=180 (+57 provisional); obs=gga-1:blarglike:648; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 7aed1485ed374b78a445ad5d0cbe981e
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: 99b4867cf34e48bebceb979d39fd7a86
- **32.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:652; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: fbe2b126c04b49078f63dbf873f2d13f
- **32.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:656; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 33.0s; refs: f41d54c4b0784eef9a31709a62c837b1, 70e834315011403f9fd6014a6bbb7d41
- **32.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:656; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 2e2d6f9b09bb437c8878049645cae648
- **32.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:656; refs: de0796044e7248499b856198a7b70904
- **32.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=178 (+57 provisional); obs=gga-1:blarglike:656; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 266571b0921349a1a3c00c8116d6ca4b
- **33.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 486fda3165c243ffb240af7783f9846b
- **33.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:660; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 1672e3968dc04b47ac15642c3e10c6de
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: f4a6da30a5ef406c95258b5ede1316e6
- **33.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=57 (+64 provisional); obs=gga-1:blarglike:660; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 411128c3986d46f5922df2346cbdc0f1
- **33.20s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: 1eb17b578d014110a0642def094ded69
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 33.8s; refs: 696ecb447ef846c497572e62e8a6b1fd, 5f3bfe059c6341e9945c095dfcbea6a4, b3a4d702e96e42fd90dab1ebedcb7a99, +1 trace refs
- **33.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:664; expected_effect="produce the documented effect of ArrowUp"; repeated 8 times through 36.0s; refs: 64daa14d3de64b7ab1586b4913f3419b, e0625e8cbc9249c0b4a3eb4b9c468461, 6a5eb725c4ff4473898f39f0014b8141, +5 trace refs
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 14 times through 35.8s; refs: 4e82ec73c084431b8ec321a5262fe48b, e8b07cf479e144ab93248fa8f9512ec4, d1eeb1fde58e432aa2e7ea99e3383998, +11 trace refs
- **33.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:664; refs: 0cdcb10075cf44bca2d6137adf6e3b15
- **33.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: d43900e11ed347d19613c976c1478ac9
- **33.40s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 013553a2f79544e49e9fed9087b8c424
- **33.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:668; refs: 893a6e8759b34d6d8fe795f642e2dd43
- **33.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=66 (+57 provisional); obs=gga-1:blarglike:668; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 57e5fb60909743f7a88402e87119ce82
- **33.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:672; refs: 24ab7186c04744a5b8f1396bdfd2f990
- **33.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=178 (+57 provisional); obs=gga-1:blarglike:672; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: ad8171e5fb9d44189bade3fda86a44d1
- **33.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:676; refs: c03f1e95b008429a8ab46eb2e2d58e71
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: b79a64b20b864414b0627dace2b051d2
- **34.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:680; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 34.2s; refs: e6fb414a26fb4856be643a5aae907956, a7e927c80ef74b00ae73d9f243add623
- **34.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:680; refs: c01704906b554331a74799f349932247
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=180 (+57 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=180; refs: 91d1a838e1aa4e66b6b924188063f3ee
- **34.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:684; refs: 458f6531d6c2403daf490065bbb79842
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 1d5216e2b8604295b1a7d9e1c54f9fe6
- **34.22s | G3** Tactical recommendation selected; obs=gga-1:blarglike:520; changed_cpu_decision=false; visual=unclear; repeated 2 times through 75.30408421903849s; refs: 1f8df36482c5425f8e987c589a09d3dd, 7ea9499843094ed0b066412c392cda43
- **34.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:688; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 8 times through 35.8s; refs: 716fc7b7186b46669fdb4e2843f5c047, de94eaac11ee4954b205bd6a92bb77db, 3c7f12cef37849499bcd41d8c148f1ee, +5 trace refs
- **34.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:688; refs: fb2d1b9285624734a71da264583fc27b
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=178 (+57 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=178; refs: 0ab18b94f462443e990b956e5f84e173
- **34.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:692; refs: f299d6e4ea75402ab666f642fa639db7
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 407373bde73d46e78ca49bd44eb1018c
- **34.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:696; refs: dc1d7804f52c4e34abbc18e53ab3e58a
- **34.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=178 (+57 provisional); obs=gga-1:blarglike:696; player_identity_confidence=0.0; entities=[]; entity_count=178; refs: 706f3709f257484fbdbcf733bd927098
- **35.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:700; refs: 9aef0ab8d3dd4bbdad6874c54267f33f
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 6f172827a57b431d8f7e9f94dc0f4f17
- **35.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:704; refs: 8c42b6d4457a438998f56fced0c874e7
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=180 (+57 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=180; refs: a494945548ea4ecbbbb017014b466ab7
- **35.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:708; refs: ca0440f8b0be4edb9e87cd15e916ca6d
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=59 (+57 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=59; refs: 9bd61420b29e4f69bcadc79f402ffb65
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: 68aabfbfb63f49a1b741278b89ba0bc1
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=57; refs: 9996204836324f7ca982fcf4d05d7c29
- **35.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:716; refs: 9c2ef140681c428ea1ab76a970f093e5
- **35.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=59 (+57 provisional); obs=gga-1:blarglike:716; player_identity_confidence=0.0; entities=[]; entity_count=59; refs: 84bcc5a1740247758247b82eef6e1d41
- **36.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:720; behavior="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:137"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:137"; visual=unclear; refs: 927d6ffc6ee84d468467094e3f20a7d5
- **36.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:720; action={"params": {"hold_ms": 200, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: 1526469aeb48407c84f71b492161d536
- **36.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=181 (+57 provisional); obs=gga-1:blarglike:720; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 2bcd3b81491043afa4ca8ed09d1aa010
- **36.20s | G4** Physical input dispatched: ArrowDown; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; refs: da68e60f882c41bfafcdf6309dc1b5c6
- **36.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:724; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 36.8s; refs: 968204ae701f48919701376834ebcb3a, 81e432d0ca89413bac53fb61681e5e3d, 6124cf24ec80408bb983c90c68f7ab20, +1 trace refs
- **36.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:724; expected_effect="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:137"; refs: 5764cc69506f427b9b1130c5d647ddeb
- **36.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:720; refs: ddcd4350d7424965b86f4770a14f5e92
- **36.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:724; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 36.8s; refs: 72495bfda31e48bfb4afc54e0a832950, cb5991f1095f48f59b106a3fba34dc4e, 9f193a66ac3e44a58f0fd8ed4df8c522, +1 trace refs
- **36.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:724; refs: dabfafc36f3b49738857e0d898ba9918
- **36.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:724; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 5972bccfa95041168e22ca5ac78b1bd9
- **36.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: b2a391db9dd64123bb3ea1b01f0dd67f
- **36.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=67 (+57 provisional); obs=gga-1:blarglike:728; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: da5496653c5544768390c09e119ad1f9
- **36.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:732; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 37.0s; refs: 0a31c21f322542f2bdbbaccc96aad03b, ac91bc6e9efa4e209e454004e7514347
- **36.60s | G3** G3 inference context validated at 25% utilization; obs=gga-1:blarglike:728; refs: 3b7c7f04902041faadc7b0acd177c3b9
- **36.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:732; refs: bec964f003ce414ba9ba30bf30ac9a2e
- **36.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=58 (+57 provisional); obs=gga-1:blarglike:732; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 15b984399db44840aee80612c60d4c68
- **36.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=181 (+57 provisional); obs=gga-1:blarglike:736; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 9a5dd9e146f148a795adc705afa1270d
- **37.00s | G3** CPU selected wait; obs=gga-1:blarglike:740; behavior="avoid threat:pink drone:gather nutrients:entity:bfb470fc14:pink drone:1"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:bfb470fc14:pink_drone:1"; visual=unclear; refs: 13395975ecc04648a898adf7a33b7f11
- **37.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:740; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: e991536e19524309b1902c79dbee0d07
- **37.00s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:736; refs: 0894f23768c1472eaf272482a51b5312
- **37.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:740; refs: fc7ed782e244419ba6e956a67c42f59f
- **37.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:744; behavior="intercept target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:128"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:128"; visual=unclear; refs: f992c3b0ca214300b79ef8b7e51c77aa
- **37.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:744; expected_effect="avoid threat:pink drone:gather nutrients:entity:bfb470fc14:pink drone:1"; refs: b8604bff4fcc476e8f39e9af19c30004
- **37.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:744; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowDown"]}, {"buttons": [], "duration; visual=unclear; refs: 2f82c919dd3e4275a86340854227963a
- **37.20s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:744; refs: 991da99e08e640c99d1ff01ca2537ac5
- **37.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=179 (+57 provisional); obs=gga-1:blarglike:744; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 3e891c3c5a0c4f6889dc5122231d1dd9
- **37.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; refs: 87213f4729334b32ace3c598a513d177
- **37.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: e9f2d3444e9348edbbbd6aada2be3eef
- **37.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:748; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 5 times through 38.2s; refs: 08dc5c8dceff4f29833c448c20a56ed9, f58295f776fb4975bd7f5c6187b46470, 99363485281144f4a107e1cae1e5e8ea, +2 trace refs
- **37.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:748; expected_effect="intercept target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:128"; refs: d1f597f72a544b6ca2840d3b8ffe739c
- **37.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:748; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 8c428db666444ce1b5758394dddd2ad0
- **37.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:748; refs: d7833b04a7414749bc729a6f32c86eb1
- **37.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.88, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:748; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.88; entities=[]; refs: 7e069dcf64224e7288b2b9b011ddd605
- **37.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 11b9c0a158234d8190e1e5add8ef83e6
- **37.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fb03edd6405c4ad6a25ffc70920e5dfa
- **37.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:752; action={"params": {}, "tool": "skip"}; visual=unclear; refs: 3e4fa48a6d4a47d9a766cf4cc80fe1ea
- **37.60s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:752; refs: 542be6aa17cd40af91b0271760d7b945
- **37.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=179 (+57 provisional); obs=gga-1:blarglike:752; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: f7966f5e0fed4a9faa676887bd760e42
- **37.80s | G4** Action feedback: completed owner=unknown; actual_input=false; refs: b137c5694a57425b8c34229a801cd872
- **37.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:756; expected_effect="produce the documented effect of ArrowUp"; refs: a82ef33fde694c83afe15b08dbd25ce1
- **37.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:756; refs: 2156518839b04b6c9d46311349bfec74
- **37.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:756; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 3 times through 38.2s; refs: 47ea55febf6e44c48723533e30f29f3a, 9940e181dc5943408cfb29bf68726bde, aaeb94b4582e4d48be8b295fbdcbdc1e
- **37.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:756; refs: 49eb79c3d9c04e92addd2762275e18ff
- **37.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=57 (+57 provisional); obs=gga-1:blarglike:756; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 788fdebb88504b3084b316c9d1e98414
- **38.00s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: fdb32e5c89dd43548dfc16a3125279f4
- **38.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:760; expected_effect="produce the documented effect of ArrowUp"; repeated 3 times through 38.4s; refs: 09c22eda88894ea3b67c2912f55f2711, 92de789b0ef6489a8d250866abb8aea1, c54e1e81a4874841b3bf1784f71eab4b
- **38.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:760; refs: 8e2983c8fcce4392aca9cc0a05c5483c
- **38.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=178 (+57 provisional); obs=gga-1:blarglike:760; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: e781f484463a4990be220ea674a99466
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: 30343afd5ec042ed8eddbbcdfe2a6aa2
- **38.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=59 (+57 provisional); obs=gga-1:blarglike:764; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 7e367fb301974069b81c8adffe664218
- **38.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:768; behavior="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:112"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:112"; visual=unclear; refs: 93c986d6f6cd4c229ffff7d0a8b0be6f
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {"hold_ms": 200, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: f5b30d5caebe4b909d6e9f5e2bfba85b
- **38.40s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:768; refs: 32cf2f44eca244a086a705808ffc1cae
- **38.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=181 (+57 provisional); obs=gga-1:blarglike:768; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 4168b5b9f9314286968e871ff75ec222
- **38.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:772; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 407971cf32784987a84f8bdb21039822
- **38.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:772; expected_effect="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:112"; refs: a7a4709337ad477db4cb7051e03ec330
- **38.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:772; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: 426884dc4c39446bac23eb32cb90b469
- **38.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:772; refs: 34641ef4e0364bdebf97bf1b48f61d5b
- **38.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:772; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 288ea487cc46419ab9949f45cf5900d1
- **38.80s | G3** CPU selected wait; obs=gga-1:blarglike:776; behavior="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:102"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:102"; visual=unclear; refs: b4cb18caf6d44be7ae07120c8adff171
- **38.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:776; expected_effect="produce the documented effect of ArrowUp"; refs: e6c28f69d239407b8e7087abfdea3ada
- **38.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:776; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: 71115e6e94b9455c9b8bd679783ca3e0
- **38.80s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:776; refs: c72cd508bc5e4d5bba72a3d99c3bb111
- **38.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:776; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: f6b83a9fbd1c4053b2594c1c2669b976
- **39.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:780; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; refs: 10a22510a2a24401ac6753d4491ec398
- **39.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:780; expected_effect="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:102"; refs: b76d320b253e4b738df2f29191a18560
- **39.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:780; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: b783d5c0c5b64d22bdaf5206f1c5b06b
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: ac918ac7d98e403c8e1f4bb884d76c7f
- **39.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:780; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 56493ab8475443a4a2cba4ff9d6045e8
- **39.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 798f6ab77e584a44b26652b6f968c2da
- **39.20s | G3** CPU selected press_keys; obs=gga-1:blarglike:784; behavior="intercept target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:27"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:27"; visual=unclear; refs: 897d4cc955654173b207efaac7cf15c8
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowRight"; refs: 24993e1e227945c595e32f50c62c6f4f
- **39.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:784; action={"params": {"steps": [{"buttons": [], "duration_ms": 200, "keys": ["ArrowLeft", "ArrowUp"]}, {"buttons": [], "duration_m; visual=unclear; refs: 9a4b18e86f76492da0c9df7992ae3fce
- **39.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:784; refs: b46eead1a7654b969b10442585fef557
- **39.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:784; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: bcc1ab15a278443ba18ccc3bcb4857a2
- **39.40s | G4** Physical input dispatched: press_keys; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; refs: ece6a92c34db4a65baaa5161fb0839ca
- **39.40s | G4** Action feedback: running owner=unknown; actual_input=true; refs: 38717cc47e074d03af6124189905b591
- **39.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:788; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 10 times through 41.2s; refs: cd1fe3476a6f4b56997f5ec08c4bf27c, 69bde52357114915914f917537ff8e37, 1cc150e2b45c49058f746c7ff29dbfbf, +7 trace refs
- **39.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:788; expected_effect="intercept target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:27"; refs: 80adf35253e8441784cade7a7b7e666c
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 41.2s; refs: dd85681f534c40b6a2f5e1743a6d4c4f, f8f30c49f2584568a66d877bd07cc7db, 7530c8bfafab405293acdc19427a619a, +7 trace refs
- **39.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:788; refs: 77f9dca8fe6f4130b022a990ee4dae4d
- **39.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:788; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 26333f5e05cc497aa10b1ec3caa7e018
- **39.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: ffb37d63b353446d9aeabb68c0405bc8
- **39.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 386ca905449a460b89f62d17260fb22f
- **39.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:792; expected_effect="produce the documented effect of ArrowUp"; repeated 10 times through 41.4s; refs: dbf06bac970f493e82142bf5470ead35, 7b9a04c3036444cfb014d3ce2226edad, 2d2bc766e66c4cdbaa7f5b99b3267a0c, +7 trace refs
- **39.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:792; refs: 68ea1beb17d148cf80393274c6d6cdba
- **39.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:792; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: ab896a44c41145a98a87f9ac890e087d
- **39.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:796; refs: 0844de3935eb4803ad75dca443e6c960
- **39.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:796; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: c3362dfe978041c9ad55ba551b474ee5
- **39.94s | G2** Entity state changed: player appeared; state="appeared"; refs: fca09d4217b94989bc46f1b060f34e9d
- **40.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:800; refs: bcc65ca806814841a300614f3e58b6c3
- **40.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:800; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 75030365afc345dabb2d424cefe398bc
- **40.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:804; refs: d2682d1de9834050ade08a5284604689
- **40.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:804; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 69fbd5a1278e42f390f42888c9ab969c
- **40.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:808; refs: 674644e48ac74f6d852c3d132730f3b6
- **40.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:812; refs: 82c7526eb79f4d7aa0a1ad1e53a33923
- **40.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:812; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 0b469fea86cf43208f53f08a22fe311f
- **40.75s | G2** Entity state changed: resource appeared; state="appeared"; refs: 913bce4ef3024db3b90350dcfd58c27b
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 760e12d3d03d479fab9459e6f44780bd
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 25bd19e7014843a899a766b06604da74
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0bb4eb9d54974ecdbd1ef6c22e28e0f0
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 170dc02c7a3e47a1b654761f7bdd0855
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f4119bd7536049b2bb2990c31ab6276a
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9bd0592cdb614a648b66c4c1a1653759
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 595ed2c260d54b32bfea137cc59970bc
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f975de25d95241728b64255ffdcd5a4a
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0874ffab6c9340058ad1855444b510a9
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6d9ff96bbeeb43759f61e47745d48378
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3cbc451af9da4972baf637f0d9fe4642
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 805ad9f35727483fa306cd1b279365fc
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: edaddf05b8a041b89dc37ef740df49ef
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9672c9db22304e3091ed4ad1a2a04730
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 41f376ddf40b4b2797232b3c5fd678fa
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0aebb01722a64b7f999a5cdf6b4b8907
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f5c4c07e63954ef1b0e16bd72ebe76b5
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 80f3d14041c64f2fb29ccee5617ad4b5
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 61a7c961c1e04206b77eb39e1932ccdd
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ae7fb49716c14cc9ab6ee81cea2fb77f
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 94b41acb530245dfbe1170b75b825363
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: d4bc4b221f734b26b5d64e24a983c82d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 32895d9895404271ad02bee1b0dde362
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 71ad939d80254f09ae70a112f28798cc
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 58b1a3b1c20e44399e62c0fa10314133
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6db4fc0696254266a45ea51535904789
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0f2b90916ec04ab98c9cb4fb949e0406
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ae42dde9786d4b4a813873d936d9d5ce
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4458499c083f428fbbaf7774853fc10b
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 646b98c4249c462794c766eacdab8e87
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 52b410b2ab81409f96be6b470a7a2c3c
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: b8f2d677d455411c86f902576fd40a10
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6af1aa7fae344955a45658fcaf345cbe
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: b5187571a73e4a0d8ee3890237a8bc93
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ae498c7e4b7b41bfa9a6bf6ab3015ecf
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: a17658dff8dc400e8c320b76e3a0bd14
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: d89816adda3a4330a896b049e659bc7c
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9fd412ebcd02489bb5e6ee66bd7df7d2
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ed4e8995813d45bd843d6bc70c555ecc
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c5e6d58097eb42b5b003ce0dcd64a6ac
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: e90524f3a8cc41d9bcd1ebabf1557aaa
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ccb22633a0784ead84e8ca6df6b6ecf4
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c97b7fb3d859439b8bb19d9e057a6c24
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 35f5ca288bbb4cdd84682082563084cd
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: fc151f7582f64f0c9b6dc770a48c0404
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 62306bfd226a4a0d8b63977b91d2a0d5
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 84762b3395c4445cacf6566224b1b133
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7d290b7bb894489a8286aea8f7a39917
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8ba9ad5a57184096804d772200d321dd
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c328a82b0dc14afda1a6259a31aa6774
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6744fd99fbeb4cccba47f9b16b9f9ef9
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: a2d62ce393f94c1fa7f9f46673d6e67f
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 54ec64a26b474279a3c5def2b7e83837
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: a54f6474e70e4ae6b96c3396c10e7ba3
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c4c2f032d16d40e1a91440e18a9fd27d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f6a0be97f9df4a0ca71e7c127f33f6bd
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: dd56d097eb5b450fbecb8c476c3c498d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8325dda53f9a4e6e983744963169014c
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f17e35711be84475a04742c0480d65a3
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3650439a26904f8489399dd64154622e
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: a153498e24d74af4beea4b8126d9e2af
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f578bb2a8aa84461923da29547df5bbb
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 90113ed225e145fabe73f94231a89da9
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ff1f147056794240aa5fc58d320d2b6c
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 40ecd2f9cf5b488d8d5444993198c782
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: e92620b25ede465db565a97b549f5093
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6f6f146aa0ed487bac2fe10278ce9794
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: fbb9ab5305f148e5aeb85813af510994
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 29812436b18f498b9b1987892085334d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: b0812fae7c944a519d2a5cb99439da6f
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c0afd173888e484a8336da9d534ef862
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3574dbf1e3f64337b662ed5179ae848b
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: e53dc665f2b74a8abd9fef88dac74fd4
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6532fb2d1fd6446c9286423df2aee11d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9c38cfd18da9427b8f424a3f5f04d804
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 17f64b0368e64e32b86b6b543a56d177
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ee5cb1e9f6ce4c2fb1ebe7cea2afd330
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 96f14fe92a8a4844935635dbab59a791
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 116af649b9054bc9a085b0ca7d0619d0
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: af120c87a5e4419198f48ae640681f03
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4fc2469858cb4ee7b32e0bac0fa99d30
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: a23ae85aef1c4ee7a98ae93476f403c8
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: d967bf344fc943c2b0f9a11b190299ce
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 57f56f2a8ea5459298705a1a0f872cc4
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c7a8540d502b4b909ad2bac4af6ea996
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 7bf733519a544b1888811405a8726c38
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f1efe48430304d32aa60239dc2c51773
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: fdaaaf41bc7540a2acbe4149f130d43d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ad29e738204f418e938253d2873e2357
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 32c9525a050d48b7af4be2fb576ec4f7
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1a18a666bed547a5b095661efe262c5c
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 339abfe8ee84491184e6a56313a0567f
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1971d7370eec46dfad738777d5936a73
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0ca5ca1093fa42eab259f7261b10b260
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 3a8f2f4af3454a64a2ded268c5482f5b
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5b07236e1d4842e589e812f163724359
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ce68916556f049bea0710bac5bd783a0
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f44781d0e04c4ffb92e3523b31ced9a8
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 1220d625aa0845649fe6482523f817fa
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c9df6168ad8b418ab6c9279cca72fb26
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 27cbd7ad293645a1bd62a8485a16df13
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 4b6d0b166139415e9dce649b885d77b6
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 54ab406361c94829865ba0ebeb2586e5
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 924f8ec1d5a049a88a02d7630e46a438
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: e48be9df693f4add9f2e04b16a2d751a
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: bb978f204a464434bc22409d17c14e5e
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5d55005d82c64e6fb92802b960c894df
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c63579cfd67643f3bf0d3ff2e8057c49
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: def3fbb4cfb3416885e821899cf43e91
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 259e34bfc795421387c06e71000d3fcf
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 032b75c3fccc4dc48373a4ef16a1c72d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 6819dc5028ca4faeb815f5e771e3a272
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: cd27afdc4c3e47f09cd2da3a6609dcaf
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 62fea8f7abb24ffa9f44107bf6cf7cdb
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: fe634aa38ba442bf944669c6ec9fb42b
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0f9bb719b60f4eeb881be5fd8048a1da
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0e314beaf7894eedbb2d2de18610715d
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 34a7cc6899714abba9e723416f325734
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: bedac3e36f8b4522a8c00b2dd73ba946
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: ca7d9c8e86de4ffeae2230d4f94a7427
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: cc53125abc974170a257700f572831b9
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: c0201b3f8e1a46abac1bf3a0bffd60bf
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 85452e1a40f649debf738311f62f3b9a
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 23ca2da66d664926abd42e9705d6bbe7
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: f9e59bc470b04ce79c6473b55b3547d9
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 21c2ed5288044f5388e02bdaca3ea554
- **40.76s | G2** Entity state changed: resource appeared; state="appeared"; refs: 551947a8ed0d4671af28815f67d13e03
- **40.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:816; refs: 27d6556a86cc4567b314cfff77565c69
- **40.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=178 (+58 provisional); obs=gga-1:blarglike:816; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 0a9fae870bd84164914779d4d6217ea1
- **41.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:820; refs: fe7221fa411749b18999f2ed4b9b2e9f
- **41.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:820; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 19bddb491a944b179285619364c3e5a3
- **41.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: a6be9dc85a674414877e807fb81770f2
- **41.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0188bbe912124c02be3a6663d9c9f296
- **41.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:824; refs: 63c684c04ad147e79ebf899508db17b0
- **41.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+58 provisional); obs=gga-1:blarglike:824; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 9fffa85e34a84befa8465b88fa9203cf
- **41.31s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8ce9f7eb480c4c6caaba04d0bc2a51b8
- **41.31s | G2** Entity state changed: resource appeared; state="appeared"; refs: b0b2d8ff23344d1eab0eabed64022e56
- **41.31s | G2** Entity state changed: resource missing; state="missing"; refs: f7aef6cd4cf94aa88c577d682f65f86e
- **41.31s | G2** Entity state changed: resource missing; state="missing"; refs: b6b64bfc951844ebbb29db42fc0f754f
- **41.40s | G3** CPU selected wait; obs=gga-1:blarglike:828; behavior="avoid threat:pink drone:gather nutrients:entity:bfb470fc14:pink drone:4"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:bfb470fc14:pink_drone:4"; visual=unclear; refs: 58632b3cdcfd4d3584d905b7272442a8
- **41.40s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:828; refs: 15e9d72223ba4e9bb26595f7a0729c37
- **41.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:828; action={"params": {"duration_ms": 200, "release_inputs": false}, "tool": "wait"}; visual=unclear; refs: c0e1595036a44f4fa9ba1b1e1e81f875
- **41.40s | G3** G3 inference context validated at 22% utilization; obs=gga-1:blarglike:828; refs: 842f3299f1a34fc9a8a9eba57e45f1f5
- **41.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=60 (+64 provisional); obs=gga-1:blarglike:828; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 9998282bebf847c3b7719372c018158e
- **41.59s | G2** Entity state changed: player missing; state="missing"; refs: 7dd0aac2b8e145f987c8fc8b40271ede
- **41.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:832; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 8ca3c67c4fe74ad696e755b83f24e350
- **41.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:832; expected_effect="avoid threat:pink drone:gather nutrients:entity:bfb470fc14:pink drone:4"; refs: ceb2886a882147f2a6b413d94ce22c7a
- **41.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:832; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; refs: d46c918222974e1988cf3f0bfc39726a
- **41.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:832; refs: f5290322a9bf451b93795bcb1bad9660
- **41.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:832; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: b80c227f69cb4cc1b6768c49c35321ff
- **41.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:836; behavior="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:158"; action={"_behavior_expected_effect": "complete Gather nutrients from flowers and batteries to increase the nutrient total.", "_; target_id="entity:be0f4f239f:flower_patch:158"; visual=inappropriate; refs: eb17b48a0ae9488fba2720f0ea00a39e
- **41.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:836; expected_effect="produce the documented effect of ArrowUp"; refs: 47c7140d581d4b96bac67135dbd8a5b6
- **41.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:836; state="success"; refs: 2f468fc455044194a2dcc91a6b8392c0
- **41.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:836; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=inappropriate; refs: 6d2c799cc8d9484eb2534b45acbb37d0
- **41.80s | G3** G3 inference context validated at 34% utilization; obs=gga-1:blarglike:836; refs: 0b2920aa76704e2f859dafa050fb48d9
- **41.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:836; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 3808b1ffdd1b4f9989e69f8e47afbea2
- **41.86s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 644a80d3c0ad479c8e65d35e5d24df62
- **41.86s | G2** Entity state changed: resource missing; state="missing"; refs: 0233ec2c6f9e4b55b3cee036933340c6
- **42.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: b058ab72dd9a430c899fcf806256d014
- **42.00s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:840; behavior="navigate up"; action={"_entity_semantic_role": "navigation", "action": "press_key", "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: b7f6b252c5d746aeaba96bddb37fbcc3
- **42.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:840; expected_effect="follow target:flower patch:gather nutrients:entity:be0f4f239f:flower patch:158"; refs: e51dde8791a54422af3f108964325e96
- **42.00s | G2** Lifecycle success; obs=gga-1:blarglike:840; state="success"; refs: 7db6600dc2e04682aafbef555d8eaf6f
- **42.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:840; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 42.8s; refs: 1389a2f869ef4078a895db081d7e9d24, 16e7d7faad0e45dcb3f7da950803dbab, b5cec212d3234301a365740e32fcf587, +2 trace refs
- **42.00s | G3** G3 inference context validated at 14% utilization; obs=gga-1:blarglike:840; refs: 0ae12a996adc4d199450d662bc4cd8b0
- **42.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:840; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: a10afec64bd3410697441da24bd9bf76
- **42.13s | G2** Entity state changed: threat appeared; state="appeared"; refs: c334d267feb64ffd80bde05acd27682d
- **42.13s | G2** Entity state changed: threat appeared; state="appeared"; refs: 82dd3fe2d2c94007bcf30a8395ae5483
- **42.13s | G2** Entity state changed: threat appeared; state="appeared"; refs: f13f8fd093504ba584e20d7164d7c979
- **42.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:844; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 6 times through 43.2s; refs: 726874fb04914450b1aaf5db1eb60694, e6d4b6f5e9224727be2902971d6f6979, 3a2276c8b07544c39ad63a76af94552a, +3 trace refs
- **42.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:844; expected_effect="produce the documented effect of ArrowUp"; refs: c76cc47ac6334ebc9e176b789b4f3af7
- **42.20s | G2** Lifecycle success; obs=gga-1:blarglike:844; state="success"; refs: 9dde12cf127c428cabb0d8c9021cf214
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: eb567788996f49dc8a85d61f7e1aeede
- **42.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 81a120ba94144e84ac953bbba3e67a72
- **42.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:848; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 44.6s; refs: bfdf781af5b240eb891dc4244a4d3e61, 751f86b27b68491a942957560c3a1c4b, 77dd51cc01094d1d9f436bf0b6320bf4, +9 trace refs
- **42.40s | G2** Lifecycle success; obs=gga-1:blarglike:848; state="success"; refs: 75e419b5161f48b6ae6026e300500862
- **42.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:848; refs: cd5d152328b9445bbc0348553192971b
- **42.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: a757de1874334041807abc8180a0650f
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: a74e8936f57e47e3a3d49c3960bc8225
- **42.43s | G2** Entity state changed: resource appeared; state="appeared"; refs: ae58d3a785fa47c5a539a99a4feb4c16
- **42.43s | G2** Entity state changed: resource missing; state="missing"; refs: b626b2f82d7d46dfafae742bba8cfaea
- **42.43s | G2** Entity state changed: resource missing; state="missing"; refs: 9c625b121b344bf9a11536aa10cc8135
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: 08135ff26ffe4454b239b123cc59184a
- **42.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:852; refs: 0cc5686aaf3c4084a0344f81aa1cf4fd
- **42.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 7046119045834dfaae7f191d8e5dbc5a
- **42.67s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 0b423d9c976a44baa61125f9e3389c02
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: 94bdd76f23594e638bf6207f7278de90
- **42.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:856; refs: 39b199ca1e3c4fbb975a3b5bb2cafed8
- **42.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:856; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: c0f8d85ee86b4f34bc1bd5c0345583d0
- **43.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:860; state="uncertain"; refs: 969e43bc30e54e2abe190ca64ffd3fea
- **43.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:860; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 44.4s; refs: b99f5e57c2454995909d4a75f9c855e1, c04cdbf8ab844fdfae37aa90652ab636, 33757f76934743c3b3fa61383eb2b9fe, +5 trace refs
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: 538aa5dbdd524913ae8066efd3fc24be
- **43.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:860; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 0fc6af2636f84572a1d960bf5ed2405f
- **43.20s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 4f28ef0840c94434a4e90b1391c8236c
- **43.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:864; state="uncertain"; refs: 5b88de9a6cba4e87a82cbde6f026a3b9
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 68b88cf0971f4cd4a17257b971866157
- **43.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+60 provisional); obs=gga-1:blarglike:864; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: d5396bfe1502428b94e4eb9c5b8bb42f
- **43.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:868; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 5 times through 44.2s; refs: 0d5416df852f45668a29296717f5ce6b, 566025321cc342aaa7037b0b9f426d43, 7f267a691a1a4029b8099bee33c459d4, +2 trace refs
- **43.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:868; state="uncertain"; refs: 1ac4e51cef7d436b9262658e106c8b61
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: ff77ba6dae354b4d90be65fe48c77b07
- **43.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=60 (+3 provisional); obs=gga-1:blarglike:868; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: fac23da8486743deb4fc02b33843e8a2
- **43.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:872; state="uncertain"; refs: c2e6f8d2d02c4f42afe3cd5fcdf6518a
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: 8069e07e4bbf418f8f211ff95b50c1ce
- **43.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:872; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: ba9f1377f04f4dbfa265a70b27e56b90
- **43.79s | G2** Entity state changed: player moved; state="moved"; refs: 53aef6524def4c93afb0219961f7fc8f
- **43.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:876; state="uncertain"; refs: ed250dccd84a4ad7b03592a36d4d508f
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 11c9f8a2838c455fa20691c501db4cca
- **43.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 78531c2ef4de4c91a4f3effb316f12b2
- **44.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: d82c95f74c5f412eb7313b7bf626d987
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 41d74b4aadd4401dbc6cd0e447a5d988
- **44.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:880; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 2ab9e0cd5bbd4bf3af1b62081f3ef155
- **44.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 4968eef3dc3148d89d96c38ab6f04e39
- **44.10s | G2** Entity state changed: resource missing; state="missing"; refs: f285d2ad052b40e6863e1fafc69a9f6a
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; refs: d2f2285481004aaeb7cf1622f4838ffb
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: 360b86f0f29d4238906cfc98c3d798dc
- **44.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:884; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 59519e142f934706afe43be49994bc41
- **44.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:888; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; refs: 3e4fd45a94c24d109fd1b569afc6cd57
- **44.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:888; state="uncertain"; repeated 9 times through 46.0s; refs: 16ffc97518ef454db1ee6fa7ead2a2b4, 0dfa84a700dd4346954b5a0693b2258c, c8d69248051e47cd904ded24295fadab, +6 trace refs
- **44.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:888; refs: 0d2b29a43ff84a19882b32d81ea8dc47
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 87ae1b1414784b0092df58f2a0e69dec
- **44.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:892; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 27 times through 49.8s; refs: 28b0ec9b760f43c3a880baa545214804, 87b13c051687476e82ecf57b7f249c40, 323b162311404f9998c6a4c309feaefe, +24 trace refs
- **44.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:892; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 49.8s; refs: 277db3c9699d46cbbc87037372eb1816, bb5d8d588a214f02a6782ec49e305b67, 6115c61694a84b9eb5d6fed714c82753, +24 trace refs
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: e13ba4a0756a49498acd94c5c99de659
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5522000e260340b6880634426d1edfa9
- **44.63s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bb2a10325e4e43c1a38669cb62e0e756
- **44.63s | G2** Entity state changed: resource missing; state="missing"; refs: ecba17718876443387cc617b368f25c2
- **44.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 2787fd24782a40ec84862415a06c6e27
- **44.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:896; refs: 4a8a517a8983405ea6e5d18c2fb16a3f
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7851b66989e944deb418e9ac3aa39242
- **44.88s | G2** Entity state changed: player moved; state="moved"; refs: 167340391cb64258b3bb98807ae3638b
- **45.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:900; expected_effect="produce the documented effect of ArrowLeft"; repeated 13 times through 49.8s; refs: af4c572900dd4d918f9a41c850559477, 9ee5894a871f4c41a49343a07abe97b6, 8adc3344a2fd457397170d121076ddde, +10 trace refs
- **45.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:900; refs: 7aa782152e0c400697c76a9c1da9dddd
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 53b35117b34c49c1a0e6af4ce3fe1f8c
- **45.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: dedc5518e8894cfc90f26081f4e7176d
- **45.17s | G2** Entity state changed: resource missing; state="missing"; refs: e7ff36c5e9ea430581f88df9b01426e5
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: 329ef29a58bc44a7b19f28cc7cd0f8c6
- **45.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: 0375c7b61e804223a42dc6899956e73f
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: d74e30b5dae847c08c816ea2d1e334e2
- **45.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.91, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.91; entities=[]; refs: d6b1da677b3f467292e442d71b54d13c
- **45.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:912; refs: f51c08436094463c97ab5f66188a8333
- **45.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.94, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:912; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.94; entities=[]; refs: 48e9ee43be7845829db1612a1ed6edd5
- **45.72s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d06eccb6eb784d5a8174a0f40666040a
- **45.72s | G2** Entity state changed: resource missing; state="missing"; refs: 9c6720d291754aa38f39c1fbbfb1129e
- **45.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:916; refs: 5d102367a1b244918346ef77bd752491
- **45.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:916; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: e9aa9806c4f6485cac7077efabb524eb
- **45.99s | G2** Entity state changed: player moved; state="moved"; refs: f1e21fd5fffe43f883a6e729a9147830
- **46.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:920; refs: 7594a6bdc77a48dc8267f25cc5ca4779
- **46.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:920; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 6e525dd19f6543d4a9f265d374519574
- **46.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:924; state="active"; refs: 1e964d529c024d9c8415b7b5bb51897b
- **46.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:924; refs: 9e217796fdef4abab35056acc4f9fda0
- **46.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 78b9660549764d1485783f326ef2a763
- **46.29s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b70a38674c7d4107b52ffccbe971aec3
- **46.29s | G2** Entity state changed: resource missing; state="missing"; refs: f3d6e9c857994bc7895d6e6fef475051
- **46.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:928; refs: ab1cd298067043a39ec54c5eb63050ba
- **46.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 1e0f0a47b70c49839ead48ff4150aef4
- **46.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:932; refs: 4db0c5a7d72b44cb9f029bdb0aa865cf
- **46.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:932; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: 85f62a5ffbcf42eb9b17d951d031797a
- **46.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:936; refs: d869e8d11b974140bb3e565ba01074fc
- **46.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:936; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: f3674d42858144bc90e7d3aecb6f9fa5
- **46.83s | G2** Entity state changed: player moved; state="moved"; refs: d56aeda62e0d4167baeac079ad12e3ca
- **46.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 21f8b79c0578499dbcc2206757dc9b83
- **46.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: ea16cac0560f4cc4972036217eb33f57
- **46.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: a032cffa7a0648518ee11418808aae02
- **46.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: cf30d2bbfb5149069129ded27676b30f
- **46.85s | G2** Entity state changed: resource moved; state="moved"; refs: 79f32e9f3a5b48e5a052cd79e3daf8a7
- **46.85s | G2** Entity state changed: resource appeared; state="appeared"; refs: 245c15c164824fc7a83a15e28ef6ac97
- **46.85s | G2** Entity state changed: resource moved; state="moved"; refs: f2c18069ebca42658e117a594b13bf70
- **46.85s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 81fb4298321b4f0b995d9b2d21b542d5
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: dbd1040fd5214da78284788af401d965
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: 3a5b28b74b834603b6c14890a3e99225
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: a6979573af444f4ca171f6c40752bbb4
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: 9e2379c826284ec3839cae12952b4e0b
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: 143bc41bcb144c03bcc0d057de42ddb3
- **46.85s | G2** Entity state changed: resource missing; state="missing"; refs: 118564c54f294221a95509cc80bece76
- **47.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:940; refs: a34256d1d5a54b40a4e8d6708fefaf71
- **47.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.95, position=unknown, entities=60 (+58 provisional); obs=gga-1:blarglike:940; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.95; entities=[]; refs: e0bf6bca9f2a4959851146dd564bddf6
- **47.13s | G2** Entity state changed: threat moved; state="moved"; refs: cddcb484e2b64c5fa0114d3d3951fe6e
- **47.13s | G2** Entity state changed: threat missing; state="missing"; refs: 19f9678f95a64161b80ea88579d1efa2
- **47.13s | G2** Entity state changed: threat missing; state="missing"; refs: aa8e09278ec64600ac8684eb0bda8ac8
- **47.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:944; refs: 35c319d4504d4fe480ea0660bb0dda74
- **47.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:944; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: b85b7651e5c5418c96a1c88d8e1e5926
- **47.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:948; refs: 2e9085a2a79448ed8b6d97e0a583a05e
- **47.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=60 (+58 provisional); obs=gga-1:blarglike:948; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 4468968d676144f89749c7a7bc1cae4c
- **47.41s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c403c352c9a646dcb4e5b53ecff2da66
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: dcfb6fb3f3ac42738f34e4de415bbbc0
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: 60e4ab2611c44c45a0cebdbc58822c2f
- **47.41s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 30ae2d4ddd8447d18329d9fff2cbc744
- **47.41s | G2** Entity state changed: resource moved; state="moved"; refs: 72b73b6bb406492c8ea1c2e754cec9b0
- **47.41s | G2** Entity state changed: resource missing; state="missing"; refs: 72d84906843c4b4382caec6b6e601f7e
- **47.41s | G2** Entity state changed: resource missing; state="missing"; refs: 41db40f9cacd47788ac1f9291c1d4483
- **47.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:952; refs: 3889c01ab05a49098e75c8477a932025
- **47.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=182 (+58 provisional); obs=gga-1:blarglike:952; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0ad2d72ce4884265aefe9c03d4961798
- **47.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:956; refs: 9db1cbb0208843608882cc1dd8adccab
- **47.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:956; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 89b89a30db754be98d2764a1262bfe23
- **47.95s | G2** Entity state changed: threat moved; state="moved"; refs: 35e149add5d04149bf80cd1e597c22f4
- **47.95s | G2** Entity state changed: threat appeared; state="appeared"; refs: 770ffe041249416aa1b97f01cfccd694
- **48.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:960; refs: fb0bc4e5fd174a7ea7ccabad59a4e471
- **48.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=182 (+58 provisional); obs=gga-1:blarglike:960; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: f66460842f4441db85a674764ad0c1af
- **48.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:964; refs: a48d3224acfb472f89912b6dc655f9eb
- **48.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:964; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: eaebe956c6864f45a219ad6a658fd663
- **48.23s | G2** Entity state changed: resource moved; state="moved"; refs: 28dcd63f8e774235ad2273e88a131fe3
- **48.23s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ae410749820c443380728dafb644b30e
- **48.23s | G2** Entity state changed: resource moved; state="moved"; refs: 104e5f0c88994cd2a48a289361d667bd
- **48.23s | G2** Entity state changed: resource missing; state="missing"; refs: 44808210a3d04b38bbebe599dc567c7b
- **48.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:968; refs: c5444c6bbdc746709dfaf14172dc2abc
- **48.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:968; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 2efe5c4d7eef4759b4f8aafca7da6af7
- **48.50s | G2** Entity state changed: threat moved; state="moved"; refs: 052b7bd847804305bfcc7018893270e9
- **48.50s | G2** Entity state changed: threat moved; state="moved"; refs: fded202bd7b14808acc3208646a5d291
- **48.52s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d200fed6445b45d3914f68283d8a5c9b
- **48.52s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c4ec10406452442e85e247b158dd92e5
- **48.52s | G2** Entity state changed: resource moved; state="moved"; refs: 8b3f464b936644d4b24f58078a2ab7a1
- **48.52s | G2** Entity state changed: resource missing; state="missing"; refs: 68e5c069dbe04ed2a5fe3f5de6405992
- **48.52s | G2** Entity state changed: resource missing; state="missing"; refs: 95eec39878bc4baa9baf963a23a7a283
- **48.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:972; refs: 3153340f401b42398c88c15aa60469bb
- **48.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:972; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 91d033b2acc14885a719212752701b23
- **48.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:976; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 1848b28f575a4937a696c8f85c98d256
- **49.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:976; refs: 94be59eb02464ea3a77adafbd877bcfa
- **49.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=184 (+58 provisional); obs=gga-1:blarglike:980; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 1831071687c04628a9963f712bed567e
- **49.09s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: df0ca4231f3b4b26868b9a8869658671
- **49.09s | G2** Entity state changed: resource moved; state="moved"; refs: 5d12fffa8cec4e06b099313b984e7b97
- **49.09s | G2** Entity state changed: resource missing; state="missing"; refs: 5c56be688d9547de935d135bd5eb9a50
- **49.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:980; refs: 6ad989ee5e7245ffbb89667568804642
- **49.20s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:984; refs: e6c9e5a96e0241ce83997e105036660a
- **49.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:984; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: a6540157ecfa47dcbbcb259ea97c1100
- **49.33s | G2** Entity state changed: threat moved; state="moved"; refs: 67ccdf65e0414aa89c1e14bb136ed81e
- **49.33s | G2** Entity state changed: threat moved; state="moved"; refs: 7c519a037e754a428cd568b67a875a95
- **49.40s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:988; refs: e678c1ba3d6b45cdb72dbf76d5c54bdf
- **49.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=182 (+58 provisional); obs=gga-1:blarglike:988; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 2ca85f11b57f484bb679c4fb6a24bb6d
- **49.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:992; refs: 6e936a9610c64adbb938c350c5a51233
- **49.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:992; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 6b9ad81b750048a4ba249ac0833b3f93
- **49.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:996; repeated 2 times through 51.6s; refs: 49823c6bc33b4660b848a9f275628fbe, a9b44bc0c6404685bc56d48a9998cb08
- **49.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:996; refs: 4e6c6791db154382ba9b8819b7eaf4fe
- **49.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:996; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0211b042a51b4aa28b9105af89ab68c1
- **50.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1000; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 8 times through 51.4s; refs: 27b62960aff54382ace43ece6d6e1cdc, df865554776b4a54858157e57f5a2aca, 4bb193234ab64dbaadf00472801bd13c, +5 trace refs
- **50.00s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1000; expected_effect="produce the documented effect of ArrowLeft"; refs: f9a49c40d5364432b302225867def4a0
- **50.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1000; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 19 times through 53.6s; refs: 4de0a8307b9d496aa088b8b7b3215431, 7e61736e6eb84bd1a451a36010d5e0eb, 79ea8c2786eb4277ab180f431c35b921, +16 trace refs
- **50.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1000; refs: 24ad581c280548a799ec334093a099bb
- **50.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+58 provisional); obs=gga-1:blarglike:1000; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: bf99fed22ab54d6191cc1fea4566c445
- **50.16s | G2** Entity state changed: player missing; state="missing"; refs: 147efa0b5aa8491aaa474d59c8a786f8
- **50.17s | G2** Entity state changed: resource moved; state="moved"; refs: 0fbe0cf1066c48ef9cbd017b7d19e8d4
- **50.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: adf4a29d6e3e436eab47687e0ff987e7
- **50.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7eb5096356784ca3bcf7755936754d70
- **50.17s | G2** Entity state changed: resource moved; state="moved"; refs: 00d53302dbac4ba5a75271eea8a83d81
- **50.17s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3447c562ae084143845e78e9fdbad9d5
- **50.17s | G2** Entity state changed: resource missing; state="missing"; refs: 0fe6fc7bf5a148729c3d323fc591b309
- **50.17s | G2** Entity state changed: resource missing; state="missing"; refs: ed0f528c214241979650f92e9cdc896e
- **50.17s | G2** Entity state changed: resource missing; state="missing"; refs: 8078662db0354dc8b5f581cc0f5dd2cf
- **50.20s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: e48b4788bc0943d581af8cabd4a6956e
- **50.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1004; refs: bf9a447456e34f7e85221cbc750187d6
- **50.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:1004; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 7e73ac63964a431b93ed280d722d9576
- **50.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1008; expected_effect="produce the documented effect of ArrowRight"; repeated 10 times through 54.0s; refs: d254f5b40e9748df97bf9c82aa04a107, c1ad1b8814874a05ac7a96d9f12c36ec, 32eccd37034b4b108efdd1598ade924c, +7 trace refs
- **50.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1008; refs: 0f5642154999464fb731cab67edd664c
- **50.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1008; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 0f1ef2d86b4b42b194a3acd9dac64c1d
- **50.42s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 51.52861567900982s; refs: 3f4512636ddb46329fe2e9ddba65112e, 16ab822e9b294c3e9ca0740155b5bbd6
- **50.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1012; refs: 6a67ab8fb43343c8a3caf662e9f033c8
- **50.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1012; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: aab1bcd2e3ac4adfabdc56ee4393a1c9
- **50.70s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 628b8628baf644f99f4025545b45bc5f
- **50.72s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b28eaa3074fd452f86c1cb0fdc7d2f1b
- **50.72s | G2** Entity state changed: resource moved; state="moved"; refs: 676d668a1b0344a9b78abc0b99152471
- **50.72s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 58c17e6f503248778dee78c6f0de3bbb
- **50.72s | G2** Entity state changed: resource missing; state="missing"; refs: 729ab9d8d7c841fcaea0ff1b461b21ab
- **50.72s | G2** Entity state changed: resource missing; state="missing"; refs: 3e943abab4c24b71bf821edcf509a76c
- **50.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:1016; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 91bf3933d40e47f6a5c06c743263ded7
- **51.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1016; refs: 94d40a55d85c403385618e603c4b3f98
- **51.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=69 (+58 provisional); obs=gga-1:blarglike:1020; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 4bf13efa8f824bb591a33e2202ead5b0
- **51.20s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1020; refs: 6cb4789a49a44794aef697e708e5f4f2
- **51.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1024; refs: 90c4fdefff1e418799959f54caff1f5e
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=58; refs: 2559dbe16cd749f6b4cd56afc54d08eb
- **51.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1cf3dcfefcb14e528a1bcab24f1d0fdb
- **51.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 37945ed5b8034e709e3073893b4d145f
- **51.28s | G2** Entity state changed: resource moved; state="moved"; refs: 5eba355969464ebc97a0209cc2a72444
- **51.28s | G2** Entity state changed: resource moved; state="moved"; refs: 83186fc97d8f4edca434e1d61d1c3885
- **51.28s | G2** Entity state changed: resource moved; state="moved"; refs: 9d38a709eac34e3f872d17b49ffd916b
- **51.28s | G2** Entity state changed: resource moved; state="moved"; refs: 6de625a12adb4b3cbbe4ebd07ecdac4a
- **51.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f9aa57a9e45b45d7b30514fbaab84865
- **51.28s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ceae9328c3664e55b517cb081ebd7fb8
- **51.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: 907cecfc19b6479384cceea4e7cf278d
- **51.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: e4c7e5bf4b8846cea3447b62f7744c78
- **51.28s | G2** Entity state changed: resource appeared; state="appeared"; refs: cf2d63c001e3435c90472f4daa7bdbc4
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: c417faac67284ce189951f4ebbdd1a5c
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: 829baed3568243c5936e37bda84b265f
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: e27de32ea7ee497d96b006d0cb3a49d5
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: 0dde67efed04492dbf1b6f2219832e5d
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: 8788c120ffb846d9a2ce4b546eca9719
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: b2c961dbd44e49a5bf23c2bff3e900b6
- **51.28s | G2** Entity state changed: resource missing; state="missing"; refs: aa00de6f701d488286249f55e0fa2a05
- **51.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1028; refs: a2cdd85b0f48482a98b55bf4d563e43b
- **51.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=59 (+58 provisional); obs=gga-1:blarglike:1028; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 21c8885762e64313957232797788e788
- **51.53s | G2** Entity state changed: threat moved; state="moved"; refs: 9096d885f4cf4f66b189617fa047a820
- **51.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1032; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 52.2s; refs: e1e4c4bcc0bb4da785fb6aa5a6995cc1, 1f4afede59de4bb78f4b3bab72068e84, 6f29c4e6159e44e48926ed89265bf950, +1 trace refs
- **51.60s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1032; refs: 10a81fcc707a40a28b7b988ba0664c75
- **51.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:1032; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 8d37d99538fe400ea8b08b83039df451
- **51.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1036; refs: 1b488bdbf59c471ea42ea214dc4a3bc0
- **51.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:1036; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 5aa7a4cf9a9f419fa2e278b0194d209a
- **51.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ba024f3a136c4a82a36296b7458af473
- **51.83s | G2** Entity state changed: resource missing; state="missing"; refs: 8331880c922a48409cb378234a038a38
- **52.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1040; refs: 8a2353ebcb6a433f86b5ec2147b0d2de
- **52.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=180 (+58 provisional); obs=gga-1:blarglike:1040; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: e5ccf5069bfc4d23b361753826cfba05
- **52.08s | G2** Entity state changed: player missing; state="missing"; refs: 0bcbbc63c6f642ee8bfdeb8f61e75c4f
- **52.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1044; refs: 5ade055eb9c84729aaee4677fc4b30b3
- **52.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:1044; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 54c965269f69473a9300202eacb8726d
- **52.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 42ba49727c5b4da5b3eb5162f9c49b7c
- **52.38s | G2** Entity state changed: resource missing; state="missing"; refs: bf8a4f51dc324ebebf36271ac16c62db
- **52.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1048; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 52.6s; refs: 1648cccc995047fb832d9f91cc438ae6, e5dc6b7771cb4e588787873233a796ff
- **52.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1048; refs: 450eebc5c8324493b98c1c8c52da9912
- **52.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:1048; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: 6e33129f99564d0eaa0a7a012f315b5f
- **52.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.96, position=unknown, entities=183 (+58 provisional); obs=gga-1:blarglike:1052; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.96; entities=[]; refs: bf9359d0e15c4f68849389f324c87307
- **52.64s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 40ee221d21764af9a2681c7f60fc3c7c
- **52.64s | G2** Entity state changed: resource missing; state="missing"; refs: af1dc9318302416ca9b89f2ff57d6f20
- **52.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1056; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.0s; refs: acb78cfff45c42e08ebeee84d861b27f, 6d175e52125c4735bb4abbd81f082cf5
- **52.80s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1052; refs: 91da9f69336244048060ba6485a456c0
- **52.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=184 (+58 provisional); obs=gga-1:blarglike:1056; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: f6105dac54c14295b29434c6e3519d66
- **53.00s | G3** G3 inference context validated at 29% utilization; obs=gga-1:blarglike:1056; refs: 0f4fe98e029e4229bb08847596e0966a
- **53.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=61 (+58 provisional); obs=gga-1:blarglike:1060; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: d690edc727d0470399ad12fc357326e0
- **53.16s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 4fdb8fa867054cbdb237d8314df30a04
- **53.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1064; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.4s; refs: ea6ccfb187504d0a93145ac27aa91c88, 21685c1ec7a44c5dadf6e06da2877bde
- **53.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:1060; refs: 3e984a1219a14d87bfebbe05a97ce82a
- **53.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1064; refs: cb3e8792250f4701bfb953de07e354f2
- **53.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=59 (+64 provisional); obs=gga-1:blarglike:1064; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: ce85610adcaa44038e7ff8a6b1233dce
- **53.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1068; refs: 543204b5edc54d7aa8af4a9a5803c310
- **53.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1068; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 80a478ee35854ba683352adf0da064eb
- **53.49s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 76484acae13d479f86e22efb4b67d0bf
- **53.49s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bf1ada20160c4d05b12dd3b36e7a0bb4
- **53.49s | G2** Entity state changed: resource missing; state="missing"; refs: 6d8fa471b1774e44b38f6554b975f6a4
- **53.49s | G2** Entity state changed: resource missing; state="missing"; refs: e7ddef8ca317430d872b4ebde7701999
- **53.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1072; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 53.8s; refs: 8ea06be992f046789b772412127ba504, cf1682dd8bb84457b33bc986fb436c19
- **53.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=69 (+58 provisional); obs=gga-1:blarglike:1072; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: a337b945e8e94e36867901a31cd3329c
- **53.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:1076; state="success"; refs: d0dc1658f564451bbfbc7181636c24aa
- **53.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1076; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f34831f54aaa4c42a8ff4a6c84bce8d9
- **53.80s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1072; refs: 6adb5d9d2c00467face9f405f2e28a33
- **53.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1076; refs: 0f32113d7b204fb6ac620204545c057d
- **53.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:1076; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 2968560a646b43999331880f159f8853
- **54.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: e32757903919462c994d1d3141553923
- **54.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1080; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 54.6s; refs: 5659f96b253b4bad981bb9cf0d096088, 65c8b1be3d5243eb918668cf1b7f55db, e12a19d1ab7f4b4fb3cc6d0a8256b7dd, +1 trace refs
- **54.00s | G2** Lifecycle success; obs=gga-1:blarglike:1080; state="success"; refs: 4ce050b649d443b7bc0bdc31ff4c78c9
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 54.8s; refs: ca3e87f8c9264829a9c4cf1dd028b682, 38032eb4833b4ef5b80e78a1f5ef74cb, 1b920e9840614747b003dd7bad9c8066, +2 trace refs
- **54.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1080; refs: bcad0177fd0a408e945c2226150ec3d3
- **54.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1080; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 952f546117a04abd91bb52443f7c50ef
- **54.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f4e067a4b4444c66bd0dab46a0eca030
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: c40b98b3e1f7402db5b94dbe7f51e166
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 765cef10f71f419d94338a367cb8a31a
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: c21639627165456a8c0e60173b3806ac
- **54.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7c55faf0c1764f2ab0902db48f0a9b14
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: e064b852fc65495f85a62d95a6b77e6c
- **54.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0cb3a1b3d8854b5fa4549750504b3345
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 328bd4a2c13342328af07026308abefa
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 96bb0037abea46cc97519a9e199c7b31
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: c250df48dd5644f8bab273f6e5e44c17
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: a57b7577422e4ab68fa83482569f73be
- **54.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d3dcf9fc42f844c2bf321c9b95001e49
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: 06bd5d60e0be45eb8e9995b413bbcb6f
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8f25014b268e4f63942905c4ba2bf0bd
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: 71675361371d40a3ae31900ea134f636
- **54.06s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6f12dea1974e473f8651be3bec574846
- **54.06s | G2** Entity state changed: resource appeared; state="appeared"; refs: ce654afc6e0c4e4c8c649eb2b0879911
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: c9ad7f1584ba4b07a6fe6623e6a25c0a
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: 341ed7eb3a2044689edf250f4cab5b55
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: b68d33b29b60475ebde8f15d62278778
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: 54c18a591cf34a248295c3735ed555ff
- **54.06s | G2** Entity state changed: resource moved; state="moved"; refs: 2b46aca0c8a44a528e3a6714696ed218
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 844bb4f7db3b429b9e763a0c2963824d
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 23e492d5bf574ede871fca89b96f51ca
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 602ce575853d431c8c54bc83906fe569
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: af828554b8db4a748d2a831a700496de
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: f150fc989eec4becb00b03c66bbd38f3
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: ef7d067167994d8f849fd8dc61852538
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 6d0690a4775340e184ca37f0fa3f695b
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 3d1055d8372c4034b6aa0a7495bccb5e
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 55778f26cfab48a08084cfb82dedc29b
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 2b1ad42079e24ed5bce0077e7a730aa3
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: ec1e26f7a92940fdbe8a89f71170412f
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: c3d8f3d7f7954b87a9de1ab7a8991da6
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 426d064fa1a24c298942dd12493156e9
- **54.06s | G2** Entity state changed: resource missing; state="missing"; refs: 4116d6a33ade4d3fb39f2440f88ef358
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: 5934598b0be146c982239c8efeab5ddf
- **54.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1084; refs: 2653baf9700242f39ce1fc0feec88f6b
- **54.29s | G2** Entity state changed: threat moved; state="moved"; refs: e5bc0a102cfb4764a9c6f87a835fa085
- **54.29s | G2** Entity state changed: threat moved; state="moved"; refs: 325e4bdbc99044b7815c9fdf7b47d2ea
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: c9ed40d2af924b79ba431c013f36a43d
- **54.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1088; refs: 9d8494a3a57d4d2d8d24051750e414cc
- **54.58s | G2** Entity state changed: threat missing; state="missing"; refs: b1d37ff0d338493b8d6c4d1b8ad8c1a0
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; repeated 2 times through 54.8s; refs: 36641e574dd34a149e929c2ebbe6fbe4, 2d047db676484a40af00fe2bfa95b581
- **54.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1092; refs: 39bae6612434443891d4c7b68ffc3b48
- **54.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1092; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 826db524b328417f83c9381e2efd0408
- **54.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1096; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: d5b3d67eb7a44b7d9e68fe4a7e642d8a
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowRight"; refs: 1f31f9620720462ab946ea46caaf91ab
- **54.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:1096; refs: 5621cae9385c4c54958cb7816fc75865
- **54.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1096; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 868b0e1635bd48da9e64fd2db3add64e
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 8c977d5c6889425b8f7696d903f77b1b
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5924205678c9470097afbd9dc0881a29
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 76229e3133a2485b89dcabe292290602
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 9695071c2c7c40caae59959a7b9185bd
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: cfd23cc19b0c4babb2cbe846eabcddb9
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 91607ca9fcbb4bc8a8596aabcb8b8e2f
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 60fc80e572f1415eaef73e6aa56b80a1
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 2c095a6c26ee45c69fe441e2d941c3f8
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0e7e31c175f04cdc951ad23c0ae95622
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 836c3a6902b3443ea0c0f1726bc2e1e0
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: d0c1283c399d49ac8765a7f7b121637c
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 1747c613d32b49aeafef15407e52bc63
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: ea76c38f3daa4462a7c8f1d87fa8bc02
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: bf910ecf6ab54133a47db1e2c1f05fb9
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 4a9cfc63e03044c3a5dda9207afb2aea
- **54.86s | G2** Entity state changed: resource appeared; state="appeared"; refs: e36c782bddb341f39abc2a2b24977985
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 8df4a8394873442bac3db089e8579ac5
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 2dc19237da49432d81fe89a75405add6
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 5c83f2c2dfdc4db08df6aae856de2afa
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 340274cd6e8f47938dc9d68fa53d82ee
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: a71602cd269e4386bd7d466b38e6b48b
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 2566f1140fc94f9997f3bdf2d9888948
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 19a4f5eacf50427bb971c0017dd19f3f
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 2859f8e1e2e8426eb2bfbbbb1f1690bb
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: bf07d37f0ed64379a3a89567b06e7086
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: 85e05ad29cc94074860b4ac86a075e69
- **54.86s | G2** Entity state changed: resource moved; state="moved"; refs: a253a21c1b01482baf099272b104b544
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: 322abc9303ae40fc8691b46ecfd47342
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: c823d149fb5a4a9ab5a60db875763dc8
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: b0983b6a91a246fa9301959964daff16
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: 6bbe78ce08c146ed83678a2edfa7cb43
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: db421c74e846448e934eecbcd21da15a
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: 256d351c3a504fd18b65a7ab958f2133
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: 9d285f1dc0194225b38db2e2711c77f6
- **54.86s | G2** Entity state changed: resource missing; state="missing"; refs: 1945e65b2201420aa46180c25b6f8dac
- **55.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1100; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 2 times through 55.2s; refs: ba9c02cc22cc4c93a7beabac5f8b7c8a, 9f13f207f98244abb97cddf875ff868a
- **55.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1100; state="uncertain"; refs: 24987a09d31b48d2a53a388062a3ea0e
- **55.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1100; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 55.2s; refs: 44b77be6d54a418891a8c2af971622e6, a1d5f3a0167b42bc90dd634b6126cef8
- **55.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1100; refs: cb4b6cb48a424d78981c4b2ed6fc2ab8
- **55.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: d48bd65e27454e0faf36f63d1e24405d
- **55.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1104; state="uncertain"; refs: 35571c5930a1405b882a0d5316400ec6
- **55.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1104; refs: 97fb6ff6895e45f4b1724ea94fc1e7f5
- **55.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1104; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: f6357f544d8f4623bed47727fe8b0971
- **55.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1108; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 55.6s; refs: b7ea394f7b154d32adb5511973bfcbb5, 67da3f30ef4243ce979372b5aecdf22f
- **55.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1108; expected_effect="produce the documented effect of ArrowDown"; refs: 98d5c2906d6241fb85194b0a50b3472a
- **55.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1108; state="uncertain"; refs: 233f6da30ce14f4eb8e0c3b28aeb9bcc
- **55.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1108; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 56.4s; refs: f4126c95ae94467281b9420cf43c8e4f, c911f255c3e24a1896566e4ca86d075d, 059c14f585984420be7fa8d5623331ef, +3 trace refs
- **55.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:1108; refs: 5f5841afcce44bd3902e5ab75568c1fb
- **55.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+3 provisional); obs=gga-1:blarglike:1108; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: e6c5bb9e96ab48b08e26b7d815c3ac6c
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 9413c946bef2496694e05e6e1d976477
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 607a806242694ef4b059017f7d9b2916
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: dd7f3a4688d846298479f2fba51b31fc
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 186563eb588541b2bb5b95f3dbf3187e
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: b132e09252094a3ebf31deb2c4a0f6e6
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: c72cd41d81d54c8d90d01e8781853c0c
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 185e476828664206ad448322b608369c
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 965a42b2f0af45cba50060222162d97d
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: ed0f1c4f51f940119bb13dda7274ab75
- **55.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: efd68e60d54045e09c871f8352396daf
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: ff9392be33c14932827784bf195fe355
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 15b1e19190654fa8a0a249e201e9b258
- **55.40s | G2** Entity state changed: resource moved; state="moved"; refs: 65c52e66e8224f4c9471ee0b9d62ee37
- **55.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7cdbb6ebb39d4c518941ed075f5e44b9
- **55.40s | G2** Entity state changed: resource appeared; state="appeared"; refs: cd630619a6da43239329ffdc722f23ea
- **55.40s | G2** Entity state changed: resource missing; state="missing"; refs: 484332d1812341dfa859ebf7e7170b10
- **55.40s | G2** Entity state changed: resource missing; state="missing"; refs: 49b36389d8c34d63b3ce34639962f69b
- **55.40s | G2** Entity state changed: resource missing; state="missing"; refs: 73ec001bc80f44ad9ea4b960884ade71
- **55.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4722da6ee7f243f88e2839a0ddcb361a
- **55.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1112; state="uncertain"; refs: ca5320ea386c45c5865e7a652981ad13
- **55.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:1112; refs: 7683103ada804931a9e791430914dc36
- **55.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=4 (+48 provisional); obs=gga-1:blarglike:1112; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 492f590854b64daba40b45778fb51c91
- **55.80s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: 99d9c04219ff408a9be22e9d547b710c
- **55.80s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: da64780e12ed4a25ab90843b36747671
- **55.80s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: b5857a4a489a4ff0a5ff06d381c9cac8
- **55.80s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1116; reason="lifecycle_state_not_applicable:uncertain"; refs: 234f2e8b4595449e8d75c35a9a930b51
- **55.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1116; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 56.4s; refs: 1d97b7ed9fb04858b5a84b08e1aefa3f, 8e94fb14e6f8499eba250b8d93e2de76, 7cc94df47d71461093531140131894d6, +1 trace refs
- **55.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1116; expected_effect="produce the documented effect of ArrowRight"; repeated 3 times through 56.6s; refs: 0e6055881aaa474c98bd0dcffd2d728c, 07bcb426e24549bd89fbd8d42c8c34f4, 646b7cda734c4c85916269f5bd9fa83b
- **55.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1116; state="uncertain"; refs: 22d27f1b675c45f7b76da3afcff85439
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 57b154048c0641cdb8d0626b8d373830
- **55.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1116; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 6299f4121480479293572c30d099bc49
- **56.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1120; state="uncertain"; refs: 3ba8299241da43a0b96752ad5170d85f
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: db06f031ca1c40d6abbb9e4b1eab4534
- **56.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1120; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: a31dbe1e641c4bd0bdff951e077c4724
- **56.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1124; state="uncertain"; repeated 10 times through 58.0s; refs: e65377c3ef2041bb9c363866b6df610d, a89a3c79ab8c4616977630c4af7c4663, 98b1a12fa93541d4a01a86a6cb94b1b6, +7 trace refs
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: 779f7fb958c44cd7a5756899fbcd4eeb
- **56.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1124; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 92b411494a6f4fd7bf8b9e86c8ddbf3d
- **56.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1128; refs: 061251c2f1ef44198a06bf1acfe13d8e
- **56.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1128; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 4a2719e51c2c41d4ac13abef67cdfb64
- **56.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1132; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 79bb82c3fd1b463baca62a733c161b05
- **56.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1132; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 17 times through 59.8s; refs: afce6d28302841f28d446a71521c09a2, 42e016a68a404d49be7fc2ba3bdedf2d, 6e4e44ca06e740269fe05c0a4316dcc8, +14 trace refs
- **56.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1132; refs: 3031343dfc4d46f0a95b2e0dc6c4fec2
- **56.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1132; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 4a61960694c542018df1fa44e204dbd1
- **56.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 12816ffd949f48a18e60cc9d35db9663
- **56.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1136; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: e4be0cf00f39450c8d3c328af6d41c5a
- **56.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1136; refs: 297195ee75784345adc66a5cf8881c18
- **56.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1136; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: d16d65012d08409d99bce3a18a4a9cd5
- **57.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1140; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 57.6s; refs: c8e07f7f292c4987bcb7f7176f7eb64d, 5b7c70d2e73242e19dff8a09348992c6, ca53ce2d9eb54085aa2e1cab3e840e94, +1 trace refs
- **57.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:1140; expected_effect="produce the documented effect of ArrowDown"; repeated 8 times through 59.8s; refs: e7012dcaf3da446eac8a5b76fb5d9913, 1203545e2052426a9a69e68393a0c408, c2abc22ee2c04d5fa2bfd69792ac293c, +5 trace refs
- **57.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1140; refs: 9dccc261e1254d3baa4832c0db3341c9
- **57.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1144; refs: 2f6f1d8433d24349a3f6379eae133c60
- **57.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.98, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1144; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.98; entities=[]; refs: 56fd53ca2683434b929d45e7ccc0bbd7
- **57.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1148; refs: d6828229cdd34b9a9e5bf6193fdb4fd8
- **57.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1148; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 98dbaa0c89024ef3a51f5e3d3e780a66
- **57.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1152; refs: 4af3bbc1638d4e61b81132a8be1e74ae
- **57.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1152; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 986f4d8358924392991546d1cafbc51c
- **57.71s | G2** Entity state changed: player missing; state="missing"; refs: f157f1e8cbc947e78df5ac44097b19cb
- **57.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1156; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 59.2s; refs: bdddd2ed43ee42999be7b6a5e52fa895, 68feaf62a2e845f0a25c3a939ce9d70b, 206393a09851477bb4f6fb0f5b57832e, +5 trace refs
- **57.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1156; refs: f41a74a17da4412292b53985a1e1749e
- **57.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1156; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 2917f7bcd9834c099e57a5c68de6e0d7
- **58.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1160; refs: 2b3fe2799e9c4e1d9acca6b9217f615d
- **58.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1160; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 21b920ee184747ce8e9c80defdbbe5b6
- **58.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:1164; state="active"; refs: 21f9fc9475e04c93a4cfdd35c33aaf0f
- **58.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1164; refs: 90eb9f8dd3894fcca9ccc1d0f186cf31
- **58.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1168; refs: 2dad053fb42649efaaf17c73f2358b5d
- **58.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1168; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 57677f37fa72452ebae13d21748563c1
- **58.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1168; valid=true; value=0.7; refs: 8f2f319ccd2f4d258f7e6dcf1ca82f7f
- **58.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 1aecb9d7204c49afa152b554591c5162
- **58.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: 41ae274b62db47d7a4ab2627c7d54dbc
- **58.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1168; valid=true; value=1.0; refs: a524a6c9161c4a57ac3ece35600c2eb6
- **58.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1172; refs: f46125f1c9124af1b331b2eb4cb3861c
- **58.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=65 (+58 provisional); obs=gga-1:blarglike:1172; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 5b69892a5aff4fce8dd016a2f94b2b7a
- **58.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1172; valid=true; value=0.68; refs: 213d031ad80145329d8817bf74499abd
- **58.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 1ec7a1f217dc4564a60e287c81218123
- **58.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: bfb886b1ad8d4538b28a4b11f1b95f42
- **58.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1172; valid=true; value=1.0; refs: 6462988b1f0a48499b5919441f392f43
- **58.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1172; reward=-0.0014399999999999934; refs: be122a7ecf364098b1a27c6a542df59d
- **58.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1176; refs: 7e70307010d8441089d26e1f1e58d2e3
- **58.80s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=59 (+58 provisional); obs=gga-1:blarglike:1176; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 062af1891a82464fb9c1090c53cbae06
- **59.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1176; valid=true; value=0.66; refs: 6e5d6865799d4aaf8707822ea538e3bc
- **59.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 19eb815c85314c138242baf437d21a88
- **59.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 95c9137b4fd7444bb2299f84bce1a6a6
- **59.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1176; valid=true; value=1.0; refs: 26af6b49d7fa44e2ae87bdc46d5487c1
- **59.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1176; reward=-0.0014400000000000012; repeated 5 times through 59.8s; refs: 7c5d186982fc4296be7f6f606650e31f, 03ec471fe9a84f58b2099f03b93d453b, 1af5900408d64f1d8d81e1765c0fc8a5, +2 trace refs
- **59.00s | G3** G3 inference context validated at 28% utilization; obs=gga-1:blarglike:1180; refs: 675506363d8e4fa087a8bb9bf63a8643
- **59.00s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:1180; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 8206939edf804e3cb69b3a9dc22c07e3
- **59.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1180; valid=true; value=0.64; refs: f798fff433bb45379c138b47b86a4171
- **59.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 385c97d7263a41b38c3af36943afcd65
- **59.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 3aa8c459c728411dacbad5dce32fdc97
- **59.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1180; valid=true; value=1.0; refs: 5612f4c121d643f4b74203abb116f04e
- **59.20s | G3** G3 inference context validated at 33% utilization; obs=gga-1:blarglike:1184; refs: de5ab97b3cfd4eca93253cef006683e8
- **59.20s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=181 (+58 provisional); obs=gga-1:blarglike:1184; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: cd391f6c95744d57a8d8baf2569d312b
- **59.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1184; valid=true; value=0.62; refs: 077ca7a2e9674661bf6d3c76d0614c92
- **59.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 5b4a9ef2ec6b48fa9b6b39c13240e85b
- **59.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 9f562d117cbe4a22b96a69d348d4dc23
- **59.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1184; valid=true; value=1.0; refs: 9063c5baa4c241f0b0d27167e3551c6d
- **59.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1188; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 8fb2f5ea01884c29ae7445d54acae401
- **59.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:1188; refs: 64b34a37af744e9d8fb7ca7e2e253b41
- **59.40s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=58 (+58 provisional); obs=gga-1:blarglike:1188; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: bd5cd66de9a143d0a19a479935cff7c8
- **59.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1188; valid=true; value=0.6; refs: 65bfcc505f804a7b979c01478e8161c1
- **59.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: 8194c378f3334e379f22272894f30df3
- **59.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: a3de9afcf13a41e99ab076d0717401f9
- **59.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1188; valid=true; value=1.0; refs: a6b5ece551bd4776acbcdba1cdc96055
- **59.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 52777af43ec9494389c9e99ef8f35551
- **59.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1192; refs: 532792bf470d43aa840a296475eb6482
- **59.60s | G2** Spatial snapshot changed: player=entity:9c7c23376d:yellow_robot:1, identity=0.97, position=unknown, entities=58 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="entity:9c7c23376d:yellow_robot:1"; player_identity_confidence=0.97; entities=[]; refs: 54531faff3cf4ac38f9f5314f0bb1ff1
- **59.68s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 4c19526a5b9f41e9a064b3a928687bdc
- **59.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1192; valid=true; value=0.58; refs: 8ccd371ed5f0455d93939b5a84535aec
- **59.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: 2c7359ba478c4ec28245d692efb3c438
- **59.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: ebb51731505a462b960d0317d8d7b577
- **59.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1192; valid=true; value=1.0; refs: a1a0649d960847f89bcc3ccce8e64503
- **59.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:1196; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: f4593ce3448c416c80cd4fc10c203bcc
- **59.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1196; refs: f992c31cc8e64b1397f048f8e8a07bed
- **59.95s | G2** Entity state changed: player moved; state="moved"; refs: 701e37e8c1fe4a9e86479a7df9315438
- **60.21s | G2** Entity state changed: player moved; state="moved"; repeated 2 times through 60.5005447169533s; refs: 4c80930c9822416d8e1bb8ffc57a49ca, 136dda89e9414bae9b95aea1aa5fce5f
- **60.76s | G2** Entity state changed: player missing; state="missing"; refs: 8028b07eea524472a6d7b0620164ebf2
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: f5b99bc36f204650baf51945be5ef721
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 0cdfbf0dd4334c7a95b73e0dd00f5a74
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e313f3e07e7f4c18832ccd0a5392b427
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: cd83726f866a4c3c90b3e5e5354138c3
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: ffa9ecd00cdc4b868c4bd3e9e67a1010
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 4ecec902bc14485b8d867d3dd72d0f4f
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e61f2c2022d645e2a2b6a6c86f1b5055
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bb3d89ccb34c451088cd8bf5564a036d
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7cac7cc5f2d249e88f67ef7924a66d2e
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: ea2509d35e9941298ddeae3533327d03
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 447742b3767a461a8c063b6cabc81555
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 76af3f8215df4a58993cebc14555097c
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 78943ea14ee4477a81008126ed66caa4
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 6d2b08b943ea4d3283c460fc3be1adec
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 038203617fbc40c6981a5ea4d5b9bf57
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 5d6edb301b244228bfc5255605175375
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5f92b46c064e4405a2208c41d1f76ba1
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9d18b9faee204d50867080c0da11a5f9
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 254382eac65b46d1910ef6dd7812dc30
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: a8c0ce6ae862496ca7d931f91c708f87
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 86daa6f02012470cba170dbaa027ff7e
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1aa8d9b373694bc1a28a6dc3fee3d5c5
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 82ccd1a4b7744f7aa3db28110e061e3d
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 992d6ee971a24a69a61a12e45df0c814
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 59bceb8eca614e3489723a750ec35a12
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: f4e933e4c9b5478c92d02ea2690affa6
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c1393bce11a54e9fb40fad28ab44b016
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: c477a2bd87e34b36bb440d71d93dd7aa
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 52232d5be49648c088cb04fbf3ebad72
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: b77165d184514b22a971631f47f6a2ad
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f6cde1fdc0dc44cb9934188e1e9f8a2d
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f121854ad1c24feba013b1326a691fa6
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 350290470d314e099e8581518c15db16
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ef3cbb497a35452283470b52545c028f
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a7b99e13b0454626b0936473472f6689
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: b7f38a0382e141139ac8a14c22584a5b
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: e25344dc452b41f6b6262cc9b519a3c0
- **61.84s | G2** Entity state changed: resource moved; state="moved"; refs: 1bb6885151a042b99d4687a0dae27aea
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 40ee113fc70749fab835f41594fb906d
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 889a8ad9f4ba4d52a1d3738e2488d2c4
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a97b0e4431454648bc34b3bba0c04738
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: bf89bf3f990d42c6ba2bcd3244cb2c85
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 77f1f3ed403a4dc3a800ef2b4a969658
- **61.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9f6c0612faf24f45bb02a583cb62801c
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 161699d2dbcb43f5acbd6208959d8f0f
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 8cd6914bc0204519b0c888561f23a4c3
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: a84c7a4877b04c6ea923a943e7dae1d8
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 3ac7194d1d0e4582b5637238ec1327fb
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 4d28e92eced44af898b3445cd96d2818
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 14fe6003abdd4344ba8ab755ec19bd1b
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: c84d7db785004e57bb6e64045cb3eca3
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 0c287e22fcba4d2da7f3dde9c06d07e2
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 65fc69eebf0045a6a68d27ace36035c6
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 6faf3e130fd14751a984e24571294f16
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 8aa4a9cebde647b3875a25d0b625f520
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 4aa69ca011184d1b891eac11d2327e26
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 9d9dcb0a3bca45de9816f265e353e004
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 393d55cbe9b247d6a8843b674cac52dd
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: d3885532719044a1890981918d63ac2d
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 9a41565ba2e144dd84c13887d535405f
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 45d4d6246bfe46ebaf7e477aedddf5c9
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 2c3105b6952349a1bc8657a050f57050
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 6377adf98abd4e63b9dd90488af96894
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 44ae81e12d7545b599dbd6fdd65c8b1d
- **61.84s | G2** Entity state changed: resource missing; state="missing"; refs: 3fd1576c1ad945cd9de599bfed6be73c
- **62.40s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 5c248500ab774205906e8be1bfd9bafe
- **62.42s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a4aba7ddad934c22b6671807c750261f
- **62.42s | G2** Entity state changed: resource appeared; state="appeared"; refs: 722aec0bcdd14594bcc986c7e07f5e7b
- **62.42s | G2** Entity state changed: resource missing; state="missing"; refs: 5e79de1ca8164b2088289fa2d745ff8b
- **62.42s | G2** Entity state changed: resource missing; state="missing"; refs: 2602d2b54be449ba96eed2a1b3932c55
- **62.67s | G2** Entity state changed: player missing; state="missing"; refs: 949a8a12964f4298a3c94de6f7268183
- **62.96s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 29ff9910413c4131801175dbba3e092f
- **62.96s | G2** Entity state changed: resource missing; state="missing"; refs: 9c3c602744324c75a9d4665259ac3ea9
- **63.22s | G2** Entity state changed: threat appeared; state="appeared"; refs: 54260354241e447a9e126ac20cd4f6c1
- **63.22s | G2** Entity state changed: threat moved; state="moved"; repeated 2 times through 64.64254033495672s; refs: 5109558f0ae44164adc1aaad1e8feca5, 8f90e7305c3c47df975c2fbdfbf051d5
- **63.22s | G2** Entity state changed: threat appeared; state="appeared"; refs: 3a71c835690941b297cf79a887c4ddec
- **63.54s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7aa80ffdc4924a6ebe5b9c84191b0674
- **63.54s | G2** Entity state changed: resource missing; state="missing"; refs: 2be0484155a54625ad9d69942bede2b9
- **64.37s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0ab645700cb14f3cbae53461867a94c0
- **64.37s | G2** Entity state changed: resource missing; state="missing"; refs: c426bf22748f48148521d29ac04107c4
- **64.64s | G2** Entity state changed: threat moved; state="moved"; refs: 90bfbe28675c4215b79b82e88fcedd87
- **64.64s | G2** Entity state changed: threat moved; state="moved"; refs: 5488bcc7dba14af8983bbb3de0adb03c
- **64.67s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d8dc577c6173451cbee3f59e10d501a6
- **64.67s | G2** Entity state changed: resource missing; state="missing"; refs: a18cd6d44f684b408295054839088d9e
- **64.92s | G2** Entity state changed: player reacquired; state="reacquired"; refs: a03cd465ebda4514adb11133e271b6cf
- **65.18s | G2** Entity state changed: player missing; state="missing"; refs: 90da03df4d284405a9a4e6eb244bc810
- **65.20s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 43f67f8b30f342eba943d2d936c007a3
- **65.20s | G2** Entity state changed: resource missing; state="missing"; refs: b2d2fde73c4b4f6f8a4b185afe6e8d50
- **65.77s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ccbe7d162e6d4e7ebcd23eb14e3c4ff0
- **65.77s | G2** Entity state changed: resource missing; state="missing"; refs: 2f61fbfb3e644ee7aaef225007766941
- **66.59s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2dd339241574484eb7d18afe2d1951ee
- **66.59s | G2** Entity state changed: resource missing; state="missing"; refs: 10ecfac8179c48d2bcf6c3036d4f641a
- **67.13s | G2** Entity state changed: threat moved; state="moved"; refs: 783eda09ca7f4361b06cf2f7a0bd4d99
- **67.13s | G2** Entity state changed: threat moved; state="moved"; refs: dd0cf05f4ea340eb98c99af02275dfaf
- **67.13s | G2** Entity state changed: threat moved; state="moved"; refs: ebf7b7b6fb8b424498ecbbe48d209d15
- **67.44s | G2** Entity state changed: threat moved; state="moved"; refs: 3b81da7c27354e0ea24986adf28a22f6
- **67.44s | G2** Entity state changed: threat moved; state="moved"; refs: dfd150b60e82452e992d432a0d11cc43
- **67.44s | G2** Entity state changed: threat moved; state="moved"; refs: 7c74a147cf9248dfb60c68b628994765
- **68.01s | G2** Entity state changed: resource moved; state="moved"; refs: 4b80a614447540ceb4e82da7128f43fd
- **68.01s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0678313cc31a45da89cc34f9ac7d47f1
- **68.01s | G2** Entity state changed: resource moved; state="moved"; refs: 9d3ad4e2c4cf4ccfb9638e208a5d750d
- **68.01s | G2** Entity state changed: resource moved; state="moved"; refs: 8fb53a674a2a494a9627e7799743f81b
- **68.01s | G2** Entity state changed: resource missing; state="missing"; refs: e093a9643f0c483fb376a58c89787843
- **68.27s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 4c30a5cfaf4044beafae05e96cb6b448
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: 3c8d57e7d0794dd09f94e426692e6f52
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: 40f875cfaa604b23959dfed452ac379d
- **68.56s | G2** Entity state changed: resource moved; state="moved"; refs: e0ff74d844fd435a839f528f70ca7566
- **68.56s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0c0d32deb8d443a8a7014c88b90144dd
- **68.56s | G2** Entity state changed: resource missing; state="missing"; refs: c5d19e192a5f460ab3f37c218660134f
- **68.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d83085a0a819424e8e02c64d0985746d
- **68.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e644566e16824f82b0c96993a89c6013
- **68.83s | G2** Entity state changed: resource moved; state="moved"; refs: 82d99946bab84427b4272b52883ce0e8
- **68.83s | G2** Entity state changed: resource moved; state="moved"; refs: c8b2fb6f846b4247b10e896bbf1f15a6
- **68.83s | G2** Entity state changed: resource moved; state="moved"; refs: 784dbd13876e466fa58d4848b324fdee
- **68.83s | G2** Entity state changed: resource moved; state="moved"; refs: 565fb705fe9747a5be4659e52bc32ff2
- **68.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 9e27f637487c4ec699d3a66fc2e548c1
- **68.83s | G2** Entity state changed: resource appeared; state="appeared"; refs: 22df92cfcc5d417babbac8ccf4318875
- **68.83s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 89651b24bedc48649aace6d52b786f4f
- **68.83s | G2** Entity state changed: resource appeared; state="appeared"; refs: f5605ab13aec4971957726db9bff50fc
- **68.83s | G2** Entity state changed: resource moved; state="moved"; refs: a5a2166d72764f469a2416eba2f72b7b
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: 93d6638a59814305b2d7ba8237d4a3d5
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: eca749a88f0b4cc38bc850a02542ec66
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: 012535ec0f8b43a7bf49253f13d821e5
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: 2690011adea3474d877b6be1438a460b
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: e198e4a25d3a423d90ab0a2d1063f3ad
- **68.83s | G2** Entity state changed: resource missing; state="missing"; refs: b0fffe9dd3cd4587b77e5a513c638af0
- **69.38s | G2** Entity state changed: player moved; state="moved"; refs: 50d3d71bfaa6409db7627a2a9fa193fc
- **69.67s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 86d77c12135e43288de9b21e6fe5bb9e
- **69.67s | G2** Entity state changed: resource moved; state="moved"; refs: d614ddb7d3a743e3b7ec0d29f9a5f0d5
- **69.67s | G2** Entity state changed: resource appeared; state="appeared"; refs: 5cbd091544bc4c159a2de0332dbbd51c
- **69.67s | G2** Entity state changed: resource moved; state="moved"; refs: 613daccfaa904f14af3ef10f69b53ecb
- **69.67s | G2** Entity state changed: resource missing; state="missing"; refs: 4d5b57485f0a427c82fdaa8f7402cfe4
- **69.67s | G2** Entity state changed: resource missing; state="missing"; refs: 0c6fa3b1db704b8bb142f6f30fe43e52
- **69.93s | G2** Entity state changed: threat moved; state="moved"; refs: bc98c987a0614c6ea90e0e01d5caed91
- **69.93s | G2** Entity state changed: threat appeared; state="appeared"; refs: 3a80c7934e404f088e47f6c753f74df0
- **69.93s | G2** Entity state changed: threat moved; state="moved"; refs: 2ae55b9eb37c4012b79974bd643a4833
- **69.93s | G2** Entity state changed: threat missing; state="missing"; refs: 99c6b708339048139e91c40ee570e843
- **69.95s | G2** Entity state changed: resource moved; state="moved"; refs: 3f0610456a264c51953caa9670efeb3d
- **69.95s | G2** Entity state changed: resource moved; state="moved"; refs: dcbf99ebb66d419d88323dce582e07b4
- **69.95s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 588904bfdc0146a58b0986c00a7991db
- **69.95s | G2** Entity state changed: resource missing; state="missing"; refs: d04f43a69e2b435aa348c7a92eb10762
- **70.20s | G2** Entity state changed: player moved; state="moved"; refs: 55660f5522024576b84861362457643a
- **70.49s | G2** Entity state changed: threat moved; state="moved"; refs: 8ff01882ae3943b182813fd588eb195c
- **70.49s | G2** Entity state changed: threat moved; state="moved"; refs: f8f96de75d37448fbf626ccef9c297f7
- **70.49s | G2** Entity state changed: threat moved; state="moved"; refs: c0c50523852a4ae69d98ff31715fc9c7
- **70.76s | G2** Entity state changed: player moved; state="moved"; refs: ecd4b5fa9d8543c485033470b3906657
- **70.78s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6c35ad8de861442681cadcdeae5495d8
- **70.78s | G2** Entity state changed: resource moved; state="moved"; refs: a78d1e9813ce4ee4b9b5bf5492270191
- **70.78s | G2** Entity state changed: resource moved; state="moved"; refs: 2334396e910d41f2af05fc4d23842925
- **70.78s | G2** Entity state changed: resource missing; state="missing"; refs: 08a33b6ba30346aa8d60564c28db31e7
- **71.05s | G2** Entity state changed: player missing; state="missing"; refs: 3006685afc1243479f1b5d4174f17246
- **71.32s | G2** Entity state changed: threat appeared; state="appeared"; refs: a1713ac7bd62401691ed1da9061347e0
- **71.32s | G2** Entity state changed: threat moved; state="moved"; refs: 2483004716d24f78ad20720b70ad2c8b
- **71.32s | G2** Entity state changed: threat moved; state="moved"; refs: 114e006bb25648c0a95fd5ae6e5f1bd4
- **71.32s | G2** Entity state changed: threat missing; state="missing"; refs: bbde3b8ccef5483687ac15b5045dc534
- **71.60s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: ba37eaa0710a4195a2de13385f5fa26c
- **71.60s | G2** Entity state changed: resource moved; state="moved"; refs: 04bb8dc389b944c7a1dbcb3f7300ea2a
- **71.60s | G2** Entity state changed: resource moved; state="moved"; refs: 02ce669a82ea46b982865226cc40ec28
- **71.61s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: cc05904e4d6c4017aa5d4a1d4dbfa09d
- **71.61s | G2** Entity state changed: resource missing; state="missing"; refs: 030ec9808e1b4f958c0e97cbe08c4da6
- **71.61s | G2** Entity state changed: resource missing; state="missing"; refs: e6e3f67e839547c0bf2a3c1675fa3d2d
- **71.89s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 44406d694d6345d194d962b817016b23
- **73.86s | G2** Entity state changed: player missing; state="missing"; refs: 1a2e365a62474b06a85bbf4301efff2c
- **74.77s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 34f88c84d7164ea5a91671c802516351
- **75.03s | G2** Entity state changed: player moved; state="moved"; refs: 6e7ce525e7f24a0b8b0afcdfe64e372a
- **75.31s | G2** Entity state changed: player moved; state="moved"; refs: a5092e91e05e476d9d4a47b079f1c23d
- **75.58s | G2** Entity state changed: player missing; state="missing"; refs: d5094e9a7db847c3a4673660d99d8b02
- **76.15s | G2** Entity state changed: player reacquired; state="reacquired"; refs: 17099fb218d44c08bd08bb40b4dc7037
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c4715316ce314c0eadfd90d5b00869b9
- **78.10s | G2** Entity state changed: resource moved; state="moved"; refs: a284ecbf22c84a79b9f9b4803ab47a59
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 82fec6354ae041979e52cfa66f692977
- **78.10s | G2** Entity state changed: resource moved; state="moved"; refs: ad8c0282389f48daa0c98988c2eaf5d5
- **78.10s | G2** Entity state changed: resource moved; state="moved"; refs: 63078d72fda64a7c8742d856b58ee93d
- **78.10s | G2** Entity state changed: resource moved; state="moved"; refs: fecc17556d3a46cb94d265c0fdead4b9
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5772d7c6e73e489898cc3948f002b097
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 08893f70df744f6a8623e869b043f00a
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 19769563cd5d4434ae39f6048f4d46a4
- **78.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 2a10c727671a442eab9414940199829a
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: 45f45d4f7f3b46ad9204c6f56dc33a70
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: 449bee0437d94b5f9cc122aa6c3f9385
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: 276406452f2f4d30bddfde03d446cc0d
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: d1778dfd41b047ed94423e819e905a0f
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: cce867a06149453eb4309cd8af227d8b
- **78.10s | G2** Entity state changed: resource missing; state="missing"; refs: 923af238ee5047d395ac1bf52ad6e112
- **78.38s | G2** Entity state changed: threat moved; state="moved"; refs: 46bfe892c14b4c2da990f28956319a6e
- **78.38s | G2** Entity state changed: threat appeared; state="appeared"; refs: 5d5467ba31a34829a464fcaf7a8c2fa1
- **78.38s | G2** Entity state changed: threat appeared; state="appeared"; refs: a009a774befd4ece9d70d657f3b4e037
- **78.38s | G2** Entity state changed: threat missing; state="missing"; refs: dfe78b1420e6459cb728ca8556503ab0
- **78.38s | G2** Entity state changed: threat missing; state="missing"; refs: d6588cf7667944f787500cd2ccc8a240
- **78.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e48a4b5dc5a54d3db00caca6543b8aa8
- **78.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 51a738d4ed554999a0f6fb36ca2e46e9
- **78.40s | G2** Entity state changed: resource missing; state="missing"; refs: 77bdbf670c274bc589d5373eacc95688
- **78.40s | G2** Entity state changed: resource missing; state="missing"; refs: a906ad6ff20a415db3822595d7ae387f
- **79.27s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 531121c2ea23430e887bc30cb0b17411
- **79.27s | G2** Entity state changed: resource missing; state="missing"; refs: c22c5b86611e46fc81943dee0b8447b6
- **79.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8e2d7438045d4a7598e67f5ee6b19496
- **79.84s | G2** Entity state changed: resource missing; state="missing"; refs: cf8b8c7df632488590a115e1bd67876d
- **80.58s | G4** Inputs released during interruption; refs: 6071c8dd9bec45b7984d358be3e5b370

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 4 | 0 | 2 | 0 | 2 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | inconclusive | 0.67 | associated | `1537c8dafde64c659998d4c6c38896ef` / `gga-1:blarglike:624` | The selected diagonal movement is plausible for approaching a visible resource from the player’s apparent position; the 0.2-second pair shows no clear displacement or pickup. | 400adff9aedb4f2c858d8f1a742ae36b, 2dc5b0229c374f5d96c6c1bcd5e25c60, 1537c8dafde64c659998d4c6c38896ef, a3ce962ffd034be0a1415ed5ce459081, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000624.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000628.jpg |
| blarglike | cpu | unclear | inconclusive | 0.62 | associated | `f992c3b0ca214300b79ef8b7e51c77aa` / `gga-1:blarglike:744` | The frame pair does not visibly identify the selected flower target or show player movement, so direction quality cannot be judged reliably. | accb89a166bb428b935945c16de4a72f, 4cb1324eb84b4f3abdc2e6ad5857da66, f992c3b0ca214300b79ef8b7e51c77aa, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000744.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000748.jpg |
| blarglike | cpu | unclear | ineffective | 0.74 | associated | `897d4cc955654173b207efaac7cf15c8` / `gga-1:blarglike:784` | The target track is not visually identifiable in the supplied pair and the player appears stationary across the short interval. | d5ab743011124526bef9349149742857, 88a2acf276e14b7b8685520990f7f6b3, 897d4cc955654173b207efaac7cf15c8, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000784.jpg, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000788.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000784.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000788.jpg |
| blarglike | cpu | inappropriate | ineffective | 0.83 | associated | `eb17b48a0ae9488fba2720f0ea00a39e` / `gga-1:blarglike:836` | The pre-action image shows battery at zero and a mission-success state; selecting a resource-follow action at that terminal point is not visibly useful. | 67562c5436c647889e2b4103331322a9, d3e8af83a0d84007a48de8dec4e234a0, eb17b48a0ae9488fba2720f0ea00a39e, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000836.jpg, data/experiments/V10.2.44/20261209_0650/episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000840.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000836.jpg, episodes/20261209_0650_r01_01_blarglike_blarglike/screenshots/frame-000000840.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 15; Missing evidence: 2; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 1, "deferred": 0, "failed": 0, "incomplete": 1, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 1, "failed": 0, "incomplete": 1, "timed_out": 0}

Classification freshness: `current`; classification duration: `72.852s`; investigation duration this resume: `190.159s`; cumulative investigation duration: `190.159s`; per-issue limit: `200s`; new calls: `2`; recorded calls: `2`; reused results: `0`; remaining budget: `1311.67s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| BLARGLIKE-REUSABLE-BEHAVIOR-01 | incomplete | incomplete | 114.963 | 200.0 |  |
| V887-01 | complete | complete | 75.196 | 200.0 |  |

Codex reported 2 distinct issues and 2 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


