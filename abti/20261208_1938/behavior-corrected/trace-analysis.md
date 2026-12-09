# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.30", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 100.91697110328823, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `3cdde5efcf00463d9988c1d0abb5fe6c` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f125f151708b449796b1f106117292b6` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `69f3f695d83e483c9c90c20fa71936e2` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f47d131685024317a6611f1bebe8cf0e` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a0eaa7767312472fa7c356e6e2624bcf` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0240047680d47f78ccb4ba83a266a6e` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aaee4e540d47407a83d6c8d2148288fb` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9e94eff3c4c048c7bb787aa9dc9630e6` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `23c4968555cc496889728acecb0b01d4` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ab7936e6e69b4287bc1272de2f88ab74` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `54f1d2c63f49418182642ae6ab5e62c9` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2e18dc5a311240f594c846f6e4bbd80e` at `2.6s`.

### S-02 — Validated player identity evidence: PASS
Expected: Player identity is supported by fresh source-grounded semantic visual evidence, repeated input-to-motion correlation, or both; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Fresh semantic visual evidence and/or repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accepted_semantic_claims": 0, "accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 4, "motion_identity_observations": 4, "physical_input_events": 247, "semantic_identity_observations": 0, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2d288e6f478e41b497fdd52eede0bfdb` at `3.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `857bab7cf6d944d0a0371198205c36e5` at `27.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `743dfcda292c4ad69050fa0f3879c2ee` at `28.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2ed502ba31c547ad99badd965fb8251a` at `28.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1938_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0011098779134295228, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0011098779134295228, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: INSUFFICIENT_EVIDENCE
Expected: Comparisons identify protocol-compatible references.
Observed: No historical reference was selected.
Value: `{"count": 0, "samples": []}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 6030, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 4, "samples": [8.746425457065925, 13.360605370951816, 41.10602884402033, 5.394999942975119]}, "macro_acceptance_attempts": 0, "macro_compilation_attempts": 0, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 0, "macro_typed_compilation_successes": 0, "macro_validation_attempts": 0, "macro_validation_successes": 0, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 0, "macros_interrupted": 0, "macros_rejected": 0, "model_calls": 5, "rejection_reasons": {"expired": 1, "response_parse_error:invalid situation": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 3164, "prompt_tokens": 94225, "total_tokens": 97389}}, "bytes_written": 20794733, "dropped": 0, "dropped_essential": 0, "events": 5968, "finalized": true, "flush_complete": true, "flush_duration_s": 4.114699549973011e-05, "instrumentation_overhead_s": 1.3981469322461635, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 20, "saturation": 0, "serialization_s": 0.20378934452310205, "total_instrumentation_overhead_s": 1.3981469322461635, "trace_bytes": 20794733, "trace_writer": {"bytes_written": 20794733, "dropped": 0, "dropped_essential": 0, "events": 5968, "flush_complete": true, "flush_duration_s": 4.114699549973011e-05, "instrumentation_overhead_s": 1.3981469322461635, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 20, "saturation": 0, "serialization_s": 0.20378934452310205, "total_instrumentation_overhead_s": 1.3981469322461635, "trace_bytes": 20794733, "write_errors": 0, "writer_busy_s": 1.446676200721413, "writer_terminated": true, "written": 5968}, "write_errors": 0, "writer_busy_s": 1.446676200721413, "writer_terminated": true, "written": 5968}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.075145, "p95_s": 0.0858, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.014550463552742997, "p95_s": 0.01731565792579204, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.110311, "p95_s": 0.1261, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `2620e5d901fa4b048a625dd206b53c69` at `80.05126875499263s`.

### T-04 — Tactical recommendation age and processing stages: PASS
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 0.30941660690587014 s; successful requests 296/296; stage samples 1181.
Value: `{"recommendation_age_s": {"count": 293, "mean": 0.28594946375580776, "p95": 0.30941660690587014}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 293, "mean": 0.28594946375580776, "p95": 0.30941660690587014}, "inference_s": {"count": 296, "mean": 0.0789103528749783, "p95": 0.11001903901342303}, "preprocessing_s": {"count": 296, "mean": 0.028556094405782485, "p95": 0.07339920394588262}, "queue_s": {"count": 296, "mean": 0.0332236488942038, "p95": 0.08164014003705233}}, "submitted": 296, "successful": 296}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 293, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"accounting_faults": {"count": 0, "samples": []}, "blarglike": {"completed_actions": 247, "completed_programs": null, "completed_without_physical_dispatch": 0, "cpu_opportunities": 298, "cpu_suppressed_by_lifecycle": 55, "dispatched_actions": 247, "effective_actions": 248, "physical_inputs": 247, "selected_action_decisions": 248, "selected_decisions": 298}}`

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
Value: `{"deadline_comparisons": 4, "games": {"blarglike": {"count": 4, "median_s": 11.053515, "p95_s": 41.106029}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 9.146335399942473}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.23569023569023573, "lifecycle_s": 59.39999999999999, "observed_s": 14.0}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.39999999999999, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 2, "cues": 13, "unattributed": 2, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 9.146335399942473}`

### E-05 — Strategic initialization latency: PASS
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1938_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 8.879522284958512, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "complete", "objective_request_delay_s": 0.013362237950786948, "provisional_before_first_decision": true, "request_id": "75daefd9d1b0449088bb37053ec0c2ce", "stage_timings_s": {"commit_s": 0.11701636901125312, "eligible_wait_s": 0.0009127330267801881, "inference_s": 8.746425, "request_preparation_s": 0.00025876599829643965, "route_to_request_created_s": 0.000809749006293714, "scheduling_s": 0.01181302999611944, "validation_s": 0.0005049980245530605}, "validated_objective_delay_s": 8.877087576081976}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 80, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1938_r01_01_blarglike_blarglike", "guidance_event_id": "389620b9291e43a4bbf73b7a964781d0", "guidance_request_id": "75daefd9d1b0449088bb37053ec0c2ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1938_r01_01_blarglike_blarglike", "guidance_event_id": "62adf08c889f436fb7f7627d00ef1f06", "guidance_request_id": "75daefd9d1b0449088bb37053ec0c2ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1938_r01_01_blarglike_blarglike", "guidance_event_id": "a326bb5af68740a79904c2ce03097e0e", "guidance_request_id": "75daefd9d1b0449088bb37053ec0c2ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1938_r01_01_blarglike_blarglike", "guidance_event_id": "bf5d372a48ee4fd7b1b7e9a7165c1a4e", "guidance_request_id": "75daefd9d1b0449088bb37053ec0c2ce", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1938_r01_01_blarglike_blarglike", "guidance_event_id": "7c1eb8ee9cf346419d066445f33c133a", "guidance_request_id": "75daefd9d1b0449088bb37053ec0c2ce", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `389620b9291e43a4bbf73b7a964781d0` at `7.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `62adf08c889f436fb7f7627d00ef1f06` at `7.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a326bb5af68740a79904c2ce03097e0e` at `7.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bf5d372a48ee4fd7b1b7e9a7165c1a4e` at `7.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7c1eb8ee9cf346419d066445f33c133a` at `8.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5d5b597b9291400ab107dca7770eaf4d` at `8.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bdad78c4835443fd942f8a629c3e70b4` at `8.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `84a432d356ce4eccb38b8a89e86c92f5` at `8.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a2f37f454cca48de9cc79595e62cbe68` at `8.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `a1cd49a8f87a456884ccbb269f25be5a` at `9.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `510697ab034e48a3845ea43b2caba3c2` at `9.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `115fcd1994a64f76b62d40d9336866d3` at `9.4s`.

### V82-01 — Indicator discovery and objective association: PASS
Expected: Discovered indicators have valid objective IDs, visible regions, and source observations.
Observed: Valid objective-linked indicator discoveries: 1/1.
Value: `{"discovery_events": 1, "invalid": 0}`

### V82-02 — Indicator measurement integrity: PASS
Expected: Measurements include finite values, confidence, timestamps, and source regions.
Observed: Measurement records include confidence, original observation and source region.
Value: `{"invalid": 0, "measurements": 110}`

### V82-03 — Indicator temporal consistency: FAIL
Expected: Change events have ordered, scene-consistent source observations and stable identities.
Observed: Reward change IDs and source observation order are consistent.
Value: `{"duplicate_ids": 0, "invalid": 1, "reward_events": 51}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `b824c462a55d4611bdf4115d6a012787` at `54.4s`.

### V82-04 — Objective reward semantics: PASS
Expected: Reward classifications and normalized components are valid and bounded.
Observed: Reward labels are recognized and components remain normalized to [-1, 1].
Value: `{"events": 51, "invalid": 0}`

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
Value: `{"leaks": 0, "reward_records": 162}`

### V82-09 — Objective extraction runtime budget: INSUFFICIENT_EVIDENCE
Expected: Asynchronous extraction remains within its configured processing budget.
Observed: Asynchronous processing latency p95 compared with 0.020s.
Value: `{"p95_s": null, "samples": 0, "threshold_s": 0.02}`

### V82-10 — Offline reward/progress alignment: INSUFFICIENT_EVIDENCE
Expected: Agent reward events correlate directionally with evaluator progress only in offline analysis.
Observed: Offline diagnostic compares reward direction with subsequent evaluator score change; evaluator-only data is never passed to gameplay.
Value: `{"aligned": {"count": 0, "samples": []}, "attributed_reward_events": 0, "directional_agreement": null, "horizon_s": 15.0, "learning_eligible_reward_events": 0, "minimum_directional_agreement": 0.5, "minimum_pairs": 3, "objective_events_total": 51, "pairs": 0, "reward_events": 11, "score_samples": 61, "uncertain_measurements": 40}`

### F9-05 — Contextual learning retention and trial interruption: PASS
Expected: Scene changes preserve learned knowledge, compatible contexts reuse evidence, and interrupted trials retain duration and reason.
Observed: Context retention, compatible knowledge reuse, and interruptible trial lifecycle evidence.
Value: `{"context_reuses": 0, "events": 283, "malformed": 0, "scene_transitions": 0, "trial_events": 283}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 223.356 | 0.008806154862024365 / 0.01127541100140661 | 298 / 0 | 243 / 55 | 0 | 0 | 243 / 0 | 247 | 0.23357695610373685 / 0.25377541000489146 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 296 | 221.857 | 0.10906144720738174 / 0.16447486903052777 | 296 / 0 | 1 / 292 | 12 | 0 | 0 / 0 | 2 | 0.2409044445375912 / 0.2425668090581894 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 293 (100.0%) |
| Strategic LLM | 5 | 3.748 | 17.15201475 / 41.106029 | 3 / 1 | 1 / 0 | 0 | 0 | 0 / 0 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 1 (20.0%) / 4 (80.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 247}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008806154862024365 / 0.01127541100140661 | 298 / 0 | 243 / 55 | 243 / 0 | 247 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 296 | 0.10906144720738174 / 0.16447486903052777 | 296 / 0 | 1 / 292 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 293 (100.0%) |
| Strategic LLM | 5 | 17.15201475 / 41.106029 | 3 / 1 | 1 / 0 | 0 / 0 | 0 | 0 (0.0%) | 0 (0.0%) | 1 (20.0%) | 4 (80.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/293 | 0.0% | no attributable action-effect or objective-progress evidence (281); recommendation rejected without an execution outcome (12) |
| Strategic LLM | 1/5 | 20.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 146 / 2 | 131 | 131 | 1.0 | 0 |
| 30.0–60.0 | 150 | 150 / 0 | 116 | 116 | 1.0 | 0 |
| 60.0–80.0514952999074 | 0 | 0 / 2 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `46ff9c0567bb47cf91161a9d688ff346` |
| 1.2 | 0 | 0 | 0.0 | 0 | `c578ab9032334b77874179afa49e1522` |
| 2.2 | 1 | 1 | 0.0 | 1 | `f69d332c321c4c33bcea837fd6a2e0b0` |
| 3.2 | 1 | 1 | 0.0 | 0 | `2f7472ef97cf47eb85a0662d2fe138ce` |
| 4.2 | 1 | 1 | 0.0 | 0 | `cfa86df8faef4ac0b8a2ff64ab85d862` |
| 5.2 | 1 | 1 | 0.0 | 0 | `c9cb79911a3d4c91bd7a06cf4d39b1a6` |
| 6.2 | 1 | 1 | 0.0 | 0 | `dba67ae07be6410ca55ee5c8064910cc` |
| 7.2 | 1 | 1 | 0.0 | 0 | `ecacc941b2084b2da01bf1c72567b4fe` |
| 8.2 | 1 | 1 | 0.0 | 0 | `122f4c3db74c49709718763302b6b735` |
| 9.2 | 1 | 1 | 0.0 | 0 | `3f86fef5f4ed417fb0380e0b56936545` |
| 10.2 | 1 | 1 | 0.0 | 0 | `2f3e2e4b8e7640c096d0f922d7b7fb5e` |
| 11.2 | 1 | 1 | 0.0 | 0 | `964b9d6eec4f459293d04d2c4f82a2ca` |
| 12.2 | 1 | 1 | 0.0 | 0 | `59161356383a4026a346624c186be3f6` |
| 13.2 | 0 | 1 | 0.0 | -1 | `cc5ed1bc90ba4f439392f39a9b127841` |
| 14.2 | 1 | 1 | 0.0 | 1 | `749c5632f48b427faee8d3fae11839a9` |
| 15.2 | 1 | 1 | 0.0 | 0 | `c98a5aed28d0471b80e1fcd24f79171b` |
| 16.2 | 1 | 1 | 0.0 | 0 | `a8626e2e6df0483ea744b26906528056` |
| 17.2 | 1 | 1 | 0.0 | 0 | `5b3a8bc7b1654918a78118399e7a91cb` |
| 18.2 | 1 | 1 | 0.0 | 0 | `f9ada821eeb14289831374859dae4ba6` |
| 19.2 | 1 | 1 | 0.0 | 0 | `e0dae56d03a44767a926fd29b2386681` |
| 20.2 | 1 | 1 | 0.0 | 0 | `69febe566b0d4be6a1eff1c3d5c3f47e` |
| 21.2 | 1 | 1 | 0.0 | 0 | `82d7fdffae5f48a48447d88c6a8efeef` |
| 22.2 | 1 | 1 | 0.0 | 0 | `7a571444f72b4a7ea119f849f216f049` |
| 23.2 | 1 | 1 | 0.0 | 0 | `fb125c0729a043a88c49eb8f5be06988` |
| 24.2 | 1 | 1 | 0.0 | 0 | `5abb17374d36413d8cb79182b77ef9e9` |
| 25.2 | 1 | 1 | 0.0 | 0 | `05ae6de13d954ef9a7c2a99da6813432` |
| 26.2 | 0 | 1 | 0.0 | -1 | `23fa4f6a63534462b69c2537c70cb287` |
| 27.2 | 0 | 1 | 0.0 | 0 | `de100e589e1f42e68a760e1edbe43693` |
| 28.2 | 1 | 1 | 0.0 | 1 | `ac22684a902141c69afc7d95570674ca` |
| 29.2 | 1 | 1 | 0.0 | 0 | `a5cb228e327d4320b5892b200e8dd187` |
| 30.2 | 1 | 1 | 0.0 | 0 | `63289fd0ccdf4d39853b67d3253a5538` |
| 31.2 | 1 | 1 | 0.0 | 0 | `b38b5a627c0a4a67b6c417ff4b020c4c` |
| 32.2 | 1 | 1 | 0.0 | 0 | `f3611ffcc3d24160a02a4259f16b9864` |
| 33.2 | 1 | 1 | 0.0 | 0 | `b06601fae847418c8c74c2f55bb5ce20` |
| 34.2 | 1 | 1 | 0.0 | 0 | `73d80e01d269466582f7dfd8142abecf` |
| 35.2 | 1 | 1 | 0.0 | 0 | `282c2d9bd7944232b99c072c2ede84d7` |
| 36.2 | 1 | 1 | 0.0 | 0 | `4438a377169d4fada26b21dabf93f5b7` |
| 37.2 | 1 | 1 | 0.0 | 0 | `c7d0573dce6e40e997e179defa33af41` |
| 38.2 | 1 | 1 | 0.0 | 0 | `99b3cc8e312440eeb8d632ac730c738f` |
| 39.2 | 0 | 1 | 0.0 | -1 | `d83e319ef2a64619be52fa9d06d16567` |
| 40.2 | 1 | 1 | 0.0 | 1 | `5c51423155f64bf4b74b67a75da49d1a` |
| 41.2 | 1 | 1 | 0.0 | 0 | `de45e40a41c546e294cb93b90d31cfa8` |
| 42.2 | 1 | 1 | 0.0 | 0 | `014ec8af30994418b3b97138b651456f` |
| 43.2 | 1 | 1 | 0.0 | 0 | `5a9c397cdfdd49d6b9d5ba67f92fb436` |
| 44.2 | 1 | 1 | 0.0 | 0 | `52da40c1703b4f389f749df67d048f1a` |
| 45.2 | 1 | 1 | 0.0 | 0 | `6b44448718764b86922f76838c5dbace` |
| 46.2 | 1 | 1 | 0.0 | 0 | `8d0ad47b6973489bbd4641550585a3b8` |
| 47.2 | 1 | 1 | 0.0 | 0 | `df8d409038a841739e37ec50d57201f3` |
| 48.2 | 1 | 1 | 0.0 | 0 | `fc3cb5734c184a10b77203ddda696778` |
| 49.2 | 2 | 2 | 0.0011098779134295228 | 1 | `ab003587023948a0b349464d7d44242b` |
| 50.2 | 2 | 2 | 0.0011098779134295228 | 0 | `63ea0c254dec4e50bf8bee0dea51ca6c` |
| 51.2 | 2 | 2 | 0.0011098779134295228 | 0 | `ad420739194142e89727aaa58b48b306` |
| 52.2 | 2 | 2 | 0.0011098779134295228 | 0 | `db81ba54b0b4408ba460d1f387ea2a46` |
| 53.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3283534688ee4bb49a1b7aabd7938f82` |
| 54.2 | 2 | 2 | 0.0011098779134295228 | 0 | `3f4836015eb341929d2df8e89a76c7c4` |
| 55.2 | 2 | 2 | 0.0011098779134295228 | 0 | `1cd93932a1d646e0915868e1b111ebc9` |
| 56.2 | 2 | 2 | 0.0011098779134295228 | 0 | `14f51d6591ed4336ad22b38a4509a6c5` |
| 57.2 | 2 | 2 | 0.0011098779134295228 | 0 | `7d902f8be49a422aaf444e15a7c18cbc` |
| 58.2 | 2 | 2 | 0.0011098779134295228 | 0 | `da2249742aac422babd95f8382033e9a` |
| 59.2 | 2 | 2 | 0.0011098779134295228 | 0 | `f0ae376a2daf418c8921fa7610c7e63c` |
| 60.0 | 2 | 2 | 0.0011098779134295228 | 0 | `2e35bbc0226f493c91223fb11c5f9240` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 0f08a28340ff4201b10e3431ef001ae6, 7587fe86612c41df913b1788165f75b5, 898c21280a9f412084df8fc82ac5ae5a, 520c1ba57de848e2a39aaa52353e03a8, f6f90a56a8c14c67967ff3e0da463a8f / action:88dec47c43791522, action:2ddac5e22c8f2383 | 23f0dd1163ed43038a3e5bc4d5ca9143, aa859907ed3f4e57b60ce45edf9c480a, e4ffe557f67a4b7f91331ccefc8d4daf, db68f89f1f1448169bb07a33c4a8c6a6, 330ed7713414461198678dcddda46503, 5275b0b3134d47f1ac2a1588a7848aae, 5130ce46718745ada5c93ac41235afd8, 590bc2676f874a329fb2cc75be7d8aeb, eb1b74521c534e528bf937551393b704 |
| repeated_stagnation | ineffective | 0.9 | 520c1ba57de848e2a39aaa52353e03a8, f6f90a56a8c14c67967ff3e0da463a8f, 886d196823fa4b5c9cee1f8e8f3584a5, 50f3d26099264b12bbfc903ee048bade, 724c326594c949a7b35f254eb72af5bd / action:2ddac5e22c8f2383, action:88dec47c43791522 | c4db0aff5d4c40c1a073cdc295a0e8c3, 590bc2676f874a329fb2cc75be7d8aeb, eb1b74521c534e528bf937551393b704, 280f5befb59142d9af03ea488cc15aa2, debcbad081c44b14a51004eba2b5bdf1, d213f02473d04927a6cc3af34c1ae660, 6f49ffc7f43e4cb581e32f4f131d9348, f1674127e52f45ce9a621b0068b4ef3b, 0b55389decd74fbfa634c7c83ee81502 |
| repeated_stagnation | ineffective | 0.9 | 520c1ba57de848e2a39aaa52353e03a8, f6f90a56a8c14c67967ff3e0da463a8f, 886d196823fa4b5c9cee1f8e8f3584a5, 50f3d26099264b12bbfc903ee048bade, 724c326594c949a7b35f254eb72af5bd / action:2ddac5e22c8f2383, action:88dec47c43791522 | a1954ae31152409c9888b0a58c2defbc, 590bc2676f874a329fb2cc75be7d8aeb, eb1b74521c534e528bf937551393b704, 280f5befb59142d9af03ea488cc15aa2, debcbad081c44b14a51004eba2b5bdf1, d213f02473d04927a6cc3af34c1ae660, 6f49ffc7f43e4cb581e32f4f131d9348, f1674127e52f45ce9a621b0068b4ef3b, 0b55389decd74fbfa634c7c83ee81502 |
| repeated_stagnation | ineffective | 0.9 | 50f3d26099264b12bbfc903ee048bade, 724c326594c949a7b35f254eb72af5bd, 35019423bf2e47fb8f5ff4c5f47a5c5b, b255322f9ca34a81a688900a366a9976, f88d868844714016adf1ec124c279bb2 / action:88dec47c43791522, action:79f5e0b637a7b713 | bbaba86551b94125b7b1fb37c68c4d38, f1674127e52f45ce9a621b0068b4ef3b, 0b55389decd74fbfa634c7c83ee81502, 3c9f82e4fbb845a1a824e30b2bc28e03, 04b70fb009ee4b6990dbdefc2f9aebdb, 1d446f1b3bf14676a89e5c0a39161990, da3568b2671944629492f03aba8a874a, da37a839086d481eab6d78ac07d7d788, 1139d66329b449fdab5550fa8e56a4a3 |
| repeated_stagnation | ineffective | 0.9 | 50f3d26099264b12bbfc903ee048bade, 724c326594c949a7b35f254eb72af5bd, 35019423bf2e47fb8f5ff4c5f47a5c5b, b255322f9ca34a81a688900a366a9976, f88d868844714016adf1ec124c279bb2 / action:88dec47c43791522, action:79f5e0b637a7b713 | e954b744a66440d08d8da025dbfefa15, f1674127e52f45ce9a621b0068b4ef3b, 0b55389decd74fbfa634c7c83ee81502, 3c9f82e4fbb845a1a824e30b2bc28e03, 04b70fb009ee4b6990dbdefc2f9aebdb, 1d446f1b3bf14676a89e5c0a39161990, da3568b2671944629492f03aba8a874a, da37a839086d481eab6d78ac07d7d788, 1139d66329b449fdab5550fa8e56a4a3 |

### Rejected LLM recommendations assessed independently

| Component | Classification | Confidence | Rejection reason | Request / observation | Evidence |
|---|---|---:|---|---|---|
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `358bf95b67934f5c84ec2fab74b0b740` / `gga-1:blarglike:392` | efb03d45480446fdb4cd7c962f07603c, e5e7daaeb6f241ec81f9d358e3f7b12b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `10fb8ef504a34453bdf6d0f0457d46a7` / `gga-1:blarglike:400` | 7b20487be3c44a33acf1696ad0f8acf1, f6fbc7107b5f4bf591ed150d1bca4aab |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `a4cf33dbfe51404fbde9cd57be6daba9` / `gga-1:blarglike:408` | 57b2fa32394d404ca2eaa82f0330168c, 27908614ab9447ed90bf2948ab9b6bc5 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `c19e6ab943144e7887b62c1c8c82027e` / `gga-1:blarglike:424` | dd9941a87780405a932d33f141b5e6d3, 2c50e5cee08e49f1b1f145fa36ee39b4 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `6aed5508f5d2481484fa413e1df6a5a0` / `gga-1:blarglike:920` | 091d25eaee3445c0985ff9c0f76f6033, 694e7e4a0593417292e1059f15cdc40b |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `0d621837c5fe4643bc21462c7baef045` / `gga-1:blarglike:924` | e7bd25376132416c8e9b70f7cc2c872a, fa63d7f06914449a98dedc637654ca38 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `7d29f471be384e7c97cd4d0941de21bf` / `gga-1:blarglike:928` | 50f17bcb3a8d42a3b4660f7abb89689d, 6317447d33184f7c93c2705f7053e551 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `9699d8f8a66246949b3be3762c551b5c` / `gga-1:blarglike:932` | 1343e653df384f40a63430d1752a99e4, 25da3159e67f4e15806dd2b5966325d7 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `ba5189dcf8414a0ea949e4c289eb898d` / `gga-1:blarglike:936` | bac33cb8572e43eca5b586ad2a5ac6f7, 0c56295e6b5548e897bf523e59261604 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2f58f0ddba744248b9cc8daeb0c9aeec` / `gga-1:blarglike:944` | 179403a79a724699a74363fa506450c6, b744e32f085c41f4a681a31e0e218c93 |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `2590d903028d43cfad5c096105652d28` / `gga-1:blarglike:948` | c9caa665876f42a68345004deb4c51a5, 1e616d02ae8e490c880c16ce898fc4ff |
| Tactical LLM | inconclusive | 0.35 | recommendation rejected without an execution outcome | `25b40381701c414c8f5465b4f9430391` / `gga-1:blarglike:972` | 420f9259ba8b4289a4ff8478d17e0eda, 58bd85c4df8e47838d0401c67847d767 |

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| invalid_recommendations | 1 | trace_explicit_signal | 54beaeada0f84fff86a04055af0dd266 |
| learning_failures | 51 | trace_explicit_signal | 66da10907a2b459c81987d0367c76e1c, c79d6579dd4c4a5c811f2fb8bdf41371, 966e56c18b7a41a0857a9f616fdd260b, ed07b3a53a644a408339dfd6cef236cd, 01a51ae6bb80415880cfde450826c127, b1a04b67aa7e40cab536e992dba37a3d, 94665ed2a9d44ed48e688c430cd80d79, 4d522abfa33e4fae8c6bac3d0c06b7d2 |
| objective_misalignment | 1 | trace_explicit_signal | 54beaeada0f84fff86a04055af0dd266 |
| stale_guidance | 1 | trace_explicit_signal | 2620e5d901fa4b048a625dd206b53c69 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=293
- **Strategic LLM:** insufficient_outcome_evidence=4, invalid_or_erroneous_recommendation=1

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 5 / 1 | 6 | 5 | 5 | objective_model_unavailable=1, another_strategic_request_selected=2, discovery_retry_cooldown=1 | 70 / 110 | 55 | 12 / 0 | 3 | 9 | 0 / 51 | 0 | action_trial_or_execution_attribution | lifecycle_state_not_applicable:active=23, extraction unavailable or outside expected range=80, no_compatible_confirmed_baseline=3, change_met_confidence_or_repeat_threshold=11, unchanged_within_tolerance=55, repeat_observation_required=1, lifecycle_epoch_or_applicability_changed=8, lifecycle_state_not_applicable:success=120, lifecycle_epoch_changed=3, explicit_event_value_seen_without_applicable_absence_baseline=1, reward_has_no_action_execution_or_trial_link=1 | 23ac257e63e24a22b59b2cf25a2f5295, 55b877a2a2e144c0a6b1d9f84c07331f, 26fff2d7eaf34ac0aa7c38e7a6fdb474, d2ded22ecf0b4abfa69ffe9e319ca2d9, 42d5cb2603144b9e886fdbd1c0932376, 03951bcb006a43a8be24fd05c791c449, 19173106a244412ebfb79231f019bbfa, d4b3dc1cf82d4c59988b624236fca957 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 173 | 6 | 70 | available (129) | no_positive_active_gameplay_evidence=125, two_frame_activity_or_title_transition_confirmation_not_reached=125, no_confirmed_post_dispatch_gameplay_input_interval=118, feature_frame_not_fresh_valid_or_same_episode_scene=101, current_terminal_loading_or_overlay_evidence_blocks_active=44 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Reusable behavior evidence

Counts distinguish candidate availability, CPU selection, final arbitration, confirmed dispatch, and recorded progress. A CPU selection does not imply it won final arbitration or executed.

| Game | Candidates | CPU selected | Final arbitration | Dispatched | Progress / completion | Visual judgments / opportunities | Exact paired frames | Pool-count discrepancies |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| blarglike | 0 | 0 | 0 | 0 | 0 | 1 / 35 | 13 | 0 |

### blarglike evidence details

Visual assessment unavailable or not returned: assessment_not_returned=12; confirmed_execution_not_linked_to_decision=2; not_sampled_within_assessment_budget=22.

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1938_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 888dfde7cda543639df2ebff617308fa
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 8 times through 1.8s; refs: 5ea1fcf7cfb84597aadca94d9c794766, da9b00ce1a33452994a126b79a5a1c1b, 414e46dc0ebb4e76bae078b7fe086ba6, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: dd0f069cc0264e2d862f887a268dd5f1
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 5 times through 57.2s; refs: 23ac257e63e24a22b59b2cf25a2f5295, 26fff2d7eaf34ac0aa7c38e7a6fdb474, d2ded22ecf0b4abfa69ffe9e319ca2d9, +2 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; refs: f2b8dfb89a4045a8aa9e7fd773fec61e
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 3cdde5efcf00463d9988c1d0abb5fe6c
- **0.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; repeated 2 times through 1.8s; refs: 466c546dd0ee4349998b2a056e05f9e5, 1222b3f787f74ee49f41611c6fde246d
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 651b0c5f8a094e4493fcd0b5ab761e3a
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 3 times through 1.0s; refs: 731b90abac0d46a1b69179a51842b14e, 136495ffc9f84a708431a1f04ecc6e04, 60e40e50a76b4ec4968b9164bac6f6c1
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 9b244a370cf44d5ca67938fa618222ce, 6b44a86325f64a14ac1e9211795cb46c, e8df929c86e64339a23dd859b2cdba36, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f125f151708b449796b1f106117292b6
- **0.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:16; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69f3f695d83e483c9c90c20fa71936e2
- **1.00s | G3** G3 inference context validated at 10% utilization; obs=gga-1:blarglike:8; refs: 94aac2ea3136436a9adf46de62d773ee
- **1.00s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:20; refs: 3be457134b5d4f1bb335f8e6f8af3e68
- **1.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f47d131685024317a6611f1bebe8cf0e
- **1.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:24; expected_effect="produce the documented effect of ArrowDown"; refs: 2a29bc8f4605481d947dde96952a5dbb
- **1.20s | G2** Lifecycle title; obs=gga-1:blarglike:24; state="title"; refs: 395695ab98b24df28aa6ba94111ef729
- **1.20s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:24; refs: 8d883bb3fb6149cb831afb69c3e172dd
- **1.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a0eaa7767312472fa7c356e6e2624bcf
- **1.40s | G2** Lifecycle title; obs=gga-1:blarglike:28; state="title"; refs: 6e8eb8e68c8f449fa28e8d6fa6fd6d47
- **1.40s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:28; refs: ba23473daedb4db9a846192ab6fa1eec
- **1.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:28; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c0240047680d47f78ccb4ba83a266a6e
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 2f5bf26a59084c5092a100b826836ff7
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 81b541f5bd40403880af83cf4c7e026f, 77204c28987d46768b26b6365200edeb
- **1.60s | G3** G3 inference context validated at 11% utilization; obs=gga-1:blarglike:32; refs: be9c9b716c0c42f5a1a4e991c4523df1
- **1.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:32; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aaee4e540d47407a83d6c8d2148288fb
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: 55aa589f3d5b4627a6f2411860291c4d
- **1.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:36; refs: 1005ecd81a4f4b1bbceaf01cd56871fb
- **1.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9e94eff3c4c048c7bb787aa9dc9630e6
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 2.2s; refs: 0b69b0732ab34689b09a7beae890389a, e7dde0ec1e3c48fc856a1044d7f9edf4
- **2.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:40; expected_effect="produce the documented effect of ArrowDown"; refs: a81e75ded5134654a81f09e3c2aa4517
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 2 times through 2.2s; refs: f04e7cee694f43f096ac88c719ddc04e, e9c4c709bbb34977b625b355af822a2f
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: ab84caa1ae4a4c06808c7cebcf8ed4de, e4dcb848336e42529185a4338ff5e025
- **2.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:40; refs: 7436ec8923e94a08a2eb2b69ebd01605
- **2.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_identity_confidence=0.0; entities=[]; entity_count=56; refs: 23c4968555cc496889728acecb0b01d4
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7978f3c8af2c4c85b8d1ee9c60849dba
- **2.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:44; refs: 0ced7333c4c04ca9b01dd1b5aba266c2
- **2.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: ab7936e6e69b4287bc1272de2f88ab74
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 2.6s; refs: f8ca771ebd9946179e2eefc4ef762b36, 03c335b4ea93452ca4112892efcf3647
- **2.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:48; expected_effect="produce the documented effect of ArrowLeft"; refs: e4ffe557f67a4b7f91331ccefc8d4daf
- **2.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:48; state="uncertain"; refs: 0cea0c7fdf944f009599bd7570f5a7c7
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: 197f3860c3f44cd294ad6289d55440a3, 24a99401292c4c5e9cf0153fdac7b9ea
- **2.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:48; refs: 0aad8a987a6642b7a0b93235e6763d6c
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.39, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.39; entities=[]; refs: 54f1d2c63f49418182642ae6ab5e62c9
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: b4ea3f2e4667412cae417f4e7741d398
- **2.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:52; state="uncertain"; refs: c6ee92bb03034a7d9e90129ec29aa4fd
- **2.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:52; refs: 53c520daf60948218e8a3120dc0ad743
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.36; entities=[]; refs: 2e18dc5a311240f594c846f6e4bbd80e
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 2 times through 3.0s; refs: e0a0f250252149a6ae2a8e0d5785eb1d, 2e897b3383bc42b0b4c359a71624b7f4
- **2.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:56; expected_effect="produce the documented effect of ArrowRight"; refs: 330ed7713414461198678dcddda46503
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 461ff1e2edcc4568b23b4c8dc48c35a9
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 8.2s; refs: 4b07ea7ceac24265add8b45e114d3d14, c0af5873cd42433887cfaee7bd257936, 971289b7737b4b4ab0d61e4bb1378588, +25 trace refs
- **2.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:56; refs: 151bbb25a19e47b0a5e9a1206948ece8
- **2.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:447, identity=0.36, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:56; player_track_id="cpu-provisional:gga-1:blarglike:447"; player_identity_confidence=0.36; entities=[]; refs: 3eea786e41bc4eddbfb18ffcf0292832
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1c909b5d2f57436ca4189985615713cd
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 8 times through 4.4s; refs: 8fbd0e9c62f54d48a2bbec781b409ed4, 79fb500d998e45cba1cd247adf123043, e3ef12b91ef84d1c930edbede05fb7c9, +5 trace refs
- **3.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:60; refs: 28ba5338b930446eb2386f151196517d
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.58, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.58; entities=[]; refs: d2cb4407cc1c43ee9581de5d9f5833c8
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 26 times through 8.2s; refs: 6acc5ace53454a56a6ff1119da074b96, d5cacd93afa74545802101e564d368f0, 9913917bab4645c9be5c3fbe6c02eb29, +23 trace refs
- **3.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:64; expected_effect="produce the documented effect of ArrowUp"; repeated 10 times through 6.8s; refs: 282ae51e1faa49bcab437eb78e0dbb2f, 54320576f2ce4457b45dae2f3db4e2cb, 1fdf62f027864bb7a99a48b3fdaa0e36, +7 trace refs
- **3.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:64; refs: 5ef454f42b5d4b8882dbcef7aa7cb67f
- **3.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.66, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:64; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.66; entities=[]; refs: 2d288e6f478e41b497fdd52eede0bfdb
- **3.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:68; refs: 4157e9762b204861bdf0e077364ed4d5
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: a8402e47cce64a5abf289bfb0896a8a9
- **3.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:72; refs: e3a8370795f14a47bb58f8ed89e21b31
- **3.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:72; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 51272045f14c455f8211bdd9c8fe8eaa
- **3.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:76; refs: a5bf2d13028a4eaf9dc4828ce3edcee3
- **3.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:76; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 41c0c66fa0b941e986910493753a64dc
- **4.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:80; refs: db5c1fc497ab4d2b8b15a9544c917beb
- **4.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:80; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 720c5493209c43e4bcaacd30d936e7d0
- **4.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:84; refs: b01fcfead98f436f945f4e6f6961e290
- **4.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:84; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: cb236cf89147420596f787ed0f7284d4
- **4.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:88; refs: cfa5f61d6e3446969741b1b9b3bdd088
- **4.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:88; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: bcc4ede12a18468bb34a42a940befc15
- **4.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:92; state="active"; refs: 40ae6b7e8b7943be8265505b37a5e029
- **4.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:92; refs: 064d394bfc764af8bb05ae80a311fb71
- **4.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:92; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 4e235ceb3dd3443284a40d28e5a6ba34
- **4.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:96; refs: ef20a71a30f34453b4a20bdd251346ed
- **4.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:96; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: 64aab3f173da4c57af3b46c4ec941db6
- **5.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:100; refs: 7149e5cd6103464cb2e87b987ed86c79
- **5.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:100; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: c6b72fdf847f4f32881e9254634455d7
- **5.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:104; refs: 69ba642ba945481491ac530ec6d60b4f
- **5.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:104; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: ceb826452a6d4741beaba3dd9d100f03
- **5.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:108; refs: 68a77bba8fb541d497da96fee4479e65
- **5.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:112; refs: 4c23a503b2ed45d59da3970f48b94ce3
- **5.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:708, identity=0.45, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:112; player_track_id="cpu-provisional:gga-1:blarglike:708"; player_identity_confidence=0.45; entities=[]; refs: f6ed8212c7cf49e488fe86f608744aa6
- **5.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:116; refs: 166f52e163e844eeb4fbe93941fbbb27
- **5.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1b34f2fda18b4600b6094f5ebfc5ef3e
- **6.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:120; refs: 9ed02a589df542ae9bcd661e47d9cc9c
- **6.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:120; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 870e0e11d6bf4f9a81c4b4ab01e2354b
- **6.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:124; refs: c3ba9a39be5b48bbbbd9fe4ef88a468c
- **6.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:128; refs: 716e3767ec724eeb88a29bfd2edf3b87
- **6.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:132; refs: 6ba1cdfb6db34d92970270768f1d89d2
- **6.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:136; refs: cef83d649f84467f97a82918cfbf2554
- **7.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:140; refs: e8ba9d16e00143e491d0c92ed694d65c
- **7.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:140; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 917a7276a6324eb6815b9b4b240526a3
- **7.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:144; expected_effect="produce the documented effect of ArrowUp"; refs: 21e01664adcd4b97ab2616f2d292fd23
- **7.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:144; refs: bf737e4752ff4bfba86be97da58468d9
- **7.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:144; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: cbec5b32310e4862a5b7eed1e462a283
- **7.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:148; refs: fb040bdf155244e69a29e0908461b2f4
- **7.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e5cc23278dae48078531ae44b69dd937
- **7.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:152; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 8.0s; refs: b0acb25d6dd84592ba3e3b02ab34c0fa, 50ce01a823f542bbbd7068e6a1628057
- **7.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:152; refs: 28f29149ae814d28a4965246fe2a1f26
- **7.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:156; refs: ba07ac857b934923a36fe2d84657f2e7
- **7.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:156; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6ec5346711be4b1f9945a47e2c06aa7d
- **8.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:160; refs: 1a646d093787476d9b084501c76338e9
- **8.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fb3aeccd0ccf442a98e4c9fecb696238
- **8.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:164; repeated 2 times through 10.2s; refs: e938c434f2f3430599e7b47c6ddd51f5, 3a1a25cee5bb4894ae28dde5131f6662
- **8.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:164; refs: 44d0f2ec49cd4b049b8e782df02cc066
- **8.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:164; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 6109ee9962fa4d17b24f0bea690abfc0
- **8.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:168; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=appropriate; repeated 24 times through 13.0s; refs: 059771154ddc4b46ab83cccdb00fea27, 300ed231b77340418bc511ed84524563, 97d93063f18548e0bbcc4709d5a0eb41, +21 trace refs
- **8.40s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:168; expected_effect="produce the documented effect of ArrowUp"; refs: 1cb0ca72360e4ef4a61ccb6343bc25aa
- **8.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:168; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=appropriate; repeated 20 times through 12.2s; refs: 63a22509358b49128b0a10ea97549ddf, ef146fdda17f4a9999476357a0b9bd57, 01701755a74542b9a104b7841f50c380, +17 trace refs
- **8.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:168; refs: 014cca45e6204d62a0e8d20d08303b24
- **8.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7637c97c60384d48bfbe2bfc4438f13d
- **8.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 4258e4e096324f4782223bad471ae933
- **8.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:172; refs: 550b52fcda7a4daa858321da3431e18f
- **8.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3dfbb974e56b447b9f080d1684044c16
- **8.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:176; expected_effect="produce the documented effect of ArrowDown"; repeated 10 times through 12.4s; refs: 760fb8fab9334d678e493e6824ec2ad6, b855f55a83854ea1856cfa86122adf93, a7dd39acbda049c9a6af63b2699d1f9f, +7 trace refs
- **8.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:176; refs: 361c746d38004c9aa8b7bfcf890c3710
- **8.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f96526f814da4b869ca9f583c73421e8
- **9.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:180; refs: 235e2654e5c54e5aa1aaee3f114e4751
- **9.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:180; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5f67a48daf264a53aba6c6beeba68faf
- **9.15s | G1/G3** Objective refined: {'primary': {'text': 'Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out; score is floor number multiplied by nutrients gathere; obs=gga-1:blarglike:8; reason="The documented overall objective is unchanged; the current screenshot shows the run has not begun, so beginning the gam; refs: 514dd825c31f436baadbc1ede7c3a07e
- **9.15s | G1** Objective validated: Descend through the turn-based dungeon by reaching the stairs on each floor before the battery runs out; score is floor number multiplied by nutrients gathered.; obs=gga-1:blarglike:8; refs: 17babcb3db144511b9f5dc7a71d00849
- **9.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:184; refs: 6b59032ac8b0444bb1e74a7f4c0cd230
- **9.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9615f9caae7d4d7ca6037331c8d12fd3
- **9.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:188; refs: f2721576c0f045029c16683e67b9d8db
- **9.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:192; refs: c630965c33bd47d6a8b18118b30b6d5a
- **9.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:196; refs: 0b4825439d5c43ca9ec9704966de5e1d
- **10.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:200; refs: 6d027ecb4c6e498382b19d0a5e2186e9
- **10.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:204; refs: ef72a1237d4840048facdb79bb93d107
- **10.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:208; refs: cbcce0ec407b46b0a420dff0f78dc5f6
- **10.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:212; refs: 8e88b46102d14f6e8fb385fee8ace610
- **10.75s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:168; repeated 258 times through 79.06351254694164s; refs: 7d728669552143aaaeb356950b3f5bda, 4da38b5a3e8842e193a897f619de8840, 00869e6d23fd4f1385473bcaf83e9a2f, +255 trace refs
- **10.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:216; refs: 79e56f19784a450cbc2d1e5bb7f586f8
- **11.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:220; refs: 3483b908f7f6422c9dd97b9e835cad09
- **11.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:224; refs: 56cb9ee9008c4805a57a0cf589bad5e7
- **11.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:228; refs: da5eb533af1d4c09ad80d9fc1ab71a8e
- **11.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:232; refs: 60e1b52d70b64104b5f3c5218ae4f003
- **11.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:232; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f2c3aef1ae764116bdc35d31448f64a0
- **11.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:236; refs: c67a06d6785e44fc81d69ae6c0c81b75
- **11.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:236; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1409a1dd281454c82bf9e63cd572082
- **12.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:240; refs: 78c67472c4dc40b6b1cb03981ef94b32
- **12.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:244; refs: 2de3eb6b9fd64adc876df344850f92cb
- **12.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:248; state="success"; refs: 1744f3ba3d6e4195b37ef51a88694605
- **12.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:248; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: f675c2c5684f4d81920f95fdf409535d
- **12.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:248; refs: 567fcb3a74b744b8917f03de4230a33a
- **12.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:248; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8d1492d72e7b47e78d3877b6b552d302
- **12.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 1f321c818dcc4b62b805369b9ba283ee
- **12.60s | G2** Lifecycle success; obs=gga-1:blarglike:252; state="success"; refs: d93b423d211a47029fffa508b8ffcc3e
- **12.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:252; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 6 times through 13.6s; refs: 39d54c6da42f4beaaec59a72a9d1cd6f, 2a8b6cafb21a498f92f4ab8bd6f2c321, 05d92b8e833549a0be2b0706dc94e6c6, +3 trace refs
- **12.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:252; refs: 2dda1f8b865d403db69bfdc3891d185a
- **12.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:252; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7c52b4d44f594ffc8c94568eb862cd63
- **12.80s | G2** Lifecycle success; obs=gga-1:blarglike:256; state="success"; refs: 064a2749ddb34255bc5bc737385ec0f6
- **12.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:256; refs: 5e4d84499ecb4bc99baf3eaa6c82e866
- **12.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:256; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: ef4534ab9dd14db79bf48c475e852c3d
- **13.00s | G2** Lifecycle success; obs=gga-1:blarglike:260; state="success"; refs: 2b573ccf30b74722bc665be372dcff7b
- **13.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:260; refs: 5160eadc92fd43a59e8d26ab784bdd8d
- **13.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:260; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14dda8c447ea4c0ca185f9b6cd690565
- **13.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:264; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 5 times through 14.0s; refs: 20ebf2ddb6c94a0aa6401361c247023f, f07193e87f664ffc86175e49fdbd81ad, 1939fbb3588a414485070fad0af02daa, +2 trace refs
- **13.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:264; expected_effect="produce the documented effect of ArrowDown"; refs: 2f8403c183444089b76ff69d79591764
- **13.20s | G2** Lifecycle success; obs=gga-1:blarglike:264; state="success"; refs: c6cc195d43cb4a2cb873d4223486e612
- **13.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:264; refs: 7f0645b197dc4ff8912ec7cc41847057
- **13.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:264; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5380b4e7930d445ab172b562a1100d68
- **13.40s | G2** Lifecycle success; obs=gga-1:blarglike:268; state="success"; refs: 1dae2e7372d44acaaebbd763cf172c78
- **13.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:268; refs: eb3967759ebc4464b0df7693a29ae3d6
- **13.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:268; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 700b6cac730f4fdd826c3c1515c52dd0
- **13.60s | G2** Lifecycle success; obs=gga-1:blarglike:272; state="success"; refs: 6f45d3d4c2b541118a578bb156c9c5fc
- **13.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:272; refs: 5415daeae9864de69ba05a4b42567756
- **13.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:272; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d04713d327114032953fc9c02980386f
- **13.80s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:276; state="uncertain"; refs: 52e7eeb3dfb049cc970f30e6e06d3023
- **13.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:276; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 14.0s; refs: 6b3ff052fc94418c833da570200a0b23, 1dcab50bde0d491dae46dea507275fef
- **13.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:276; refs: b452c9c83a5841ad874ad0f81012ff76
- **13.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:276; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 97d3b48784fb4c97a2b9b8ee92aeaf22
- **14.00s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: a7686c8e4b814fc0b6cb198cdabebef1
- **14.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:280; state="uncertain"; refs: 575dc2a53cea448da6b0701d7d926765
- **14.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:280; refs: e330bbfda88947f293343b2efa213bee
- **14.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:280; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 541de39d37844b748a68dda8b56f9898
- **14.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:284; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 30 times through 20.0s; refs: 5aa5a4957bfa4365bed9984abff375cb, 21625c84057c4465a268fb9ba851d10d, c10370120fbb4cc2a657831bc8a801ef, +27 trace refs
- **14.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:284; expected_effect="produce the documented effect of ArrowLeft"; refs: 5130ce46718745ada5c93ac41235afd8
- **14.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:284; state="uncertain"; refs: 585dea1a78024f77b0aabace25c3c715
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 30 times through 20.0s; refs: 939c31265de947a99a0ff0cb95e268a2, aaf2faf6614446ddae206bfaaf1811f3, a83e803505914d55bb147fe18a75f017, +27 trace refs
- **14.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:284; refs: a3b5dd05d6a646619f1ebb964369d668
- **14.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:284; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 21d18914f2d4449f84e14dace3f34e24
- **14.40s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ec87f25c109e45559cab160b0b287426
- **14.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:288; state="uncertain"; refs: f7bf42720d2b451eb2efb41d55f59c38
- **14.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:288; refs: 73d1a5d2aaf14a6abd9c2361dc234619
- **14.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:288; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 7400b835b54448b9ab7d2f0a2fc7b186
- **14.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:292; expected_effect="produce the documented effect of ArrowRight"; repeated 14 times through 19.8s; refs: eb1b74521c534e528bf937551393b704, debcbad081c44b14a51004eba2b5bdf1, 075cb80e1a244f60a930c8c9018d8f87, +11 trace refs
- **14.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:292; state="uncertain"; refs: ab2be6b896f14475999579f33e4c6122
- **14.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:292; refs: 996f8312828548e9945ee08d623d319d
- **14.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:292; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 08cb7419287f4cc885576d1d45ac7f14
- **14.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:296; state="uncertain"; refs: 91c4fce254954c8ab0ea6ce3e9f07b37
- **14.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:296; refs: 0ac4f2ce5e6e476a92b70b4f3c2e0f9e
- **15.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:300; state="uncertain"; repeated 16 times through 18.0s; refs: 76461e74ddb54ba88a718044621c02dc, 2df3272f10c94622a2c8c318b77d67eb, fb7ccede117e4b14844ed0531b71ee9b, +13 trace refs
- **15.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:300; refs: 3613551e9c6c419095b96a798c856285
- **15.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:300; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7ddf9068aaea49d3b6703e709f470f22
- **15.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:304; refs: 711bfc4c5c4142688c1a7540bd37b5dd
- **15.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:304; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 904a812b963742ef8dec093e4c0531a5
- **15.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:308; refs: ee6feb84e0214e15b35c4e42405ab8ab
- **15.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:308; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b63bd7e6b6b47d6a30f9c1334de4cc0
- **15.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:312; refs: 1f637e9df3fe4b47adba60c2ecc839cf
- **15.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:316; refs: 8d4f5391fc344490b3512bda54750055
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 70d60718bbc842c1889b756c4889852f
- **16.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:320; refs: e602d69cd902426d9fd82f2cc24770c0
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b8449c2f471840c9b9362d0cb877fa3e
- **16.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:324; refs: 4d1e529f41a64ce898b8af590d8ef582
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 114c97f92c3143808b0bce56fc1fdd0f
- **16.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:328; refs: 60295490e15349cab948776323ac0865
- **16.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5ec5bc08e57a4ae4b630e3974dba92af
- **16.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:332; refs: 156b1ac5ac9240ceace3026a79d77b23
- **16.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:332; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: db908594b93e488ea010f6b3d8efc124
- **16.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:336; refs: 841a40e086f04d6eb6fc609e962b8b3e
- **17.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:340; refs: 1529ecc11f76437393703e9e8be4a803
- **17.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:344; refs: 07af37ec968349cdbc56feda0905c2e3
- **17.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:348; refs: ab94276060eb42319352a9457bff924e
- **17.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:348; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 95782bfff49b413a96628ac31bd74b7e
- **17.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:352; refs: e2be6a6963e64d999d5dfc4d02463464
- **17.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:356; refs: cc14714135944366b119eaf991ddad94
- **18.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:360; refs: 321bc2a984bd4b6483a56dd517c20d24
- **18.20s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:364; state="active"; refs: ca68291cc5e34ec6abac453e31b95d86
- **18.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:364; refs: 3b592bfb77ff4d37bedbf05030c25b3c
- **18.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:368; refs: 98a89828608f499a9e4901a4209be391
- **18.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:372; refs: 466d9f8f5e4647cc8bb8a4a94b35bfad
- **18.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:376; refs: b60d3565ec1b4540a14090d9268abf2b
- **19.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:380; refs: 63cf818f689c4c658ad998379c7c1e7f
- **19.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:384; refs: ce0a8c0511d1481087f34f6ac8d6dd6a
- **19.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:384; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: fe066423e65a447f8f04f3ff5ea76051
- **19.40s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:388; refs: 55e475905d3d462ab328f949f8e9e2a1
- **19.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:388; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 9301d6a49fe8401790e44ecababd3c7d
- **19.60s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:392; refs: d77a503d8a7e44868425946fd0ad3d1f
- **19.80s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:396; refs: 45ce187cd3814f55abe0ad9c5a40cc36
- **20.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:400; repeated 2 times through 21.8s; refs: a0ffd4206cf54c2dac6c18381d4522b8, 5d3dc224e5fb4db48031d11b32336212
- **20.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:400; refs: c10dbfbd7c4e4c2dba40e535487523bc
- **20.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:400; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8411af0428bf4197836d8ba6809d5d71
- **20.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:404; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 27 times through 25.4s; refs: f0c99b82f2824a259013e403165460af, 3cd38a1d9ea54649ac1256928b69f1a1, 969b2a5ba75444178eb875f3626551f6, +24 trace refs
- **20.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:404; expected_effect="produce the documented effect of ArrowRight"; refs: e551d3718ad0456a8745b74069129fb3
- **20.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:404; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 25.4s; refs: 9135b4f4fdfe47b881cc3132615a4eb4, 3a20efe6d9a54e24b65f0241bb2b51d7, cf1dc76800444bff83531b377927fb13, +24 trace refs
- **20.20s | G3** G3 inference context validated at 21% utilization; obs=gga-1:blarglike:404; refs: 5f51de8556024d1796381475a3185504
- **20.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:404; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 6bccb0d70c074062a1050c0b93174b82
- **20.40s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 664823d2a98f4dc7a6cb5516dc25744b
- **20.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:408; refs: 3321e15dc6ce4fe69839293c66b749d7
- **20.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:408; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 561e7315909749eea0833ae39be06b01
- **20.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:412; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 23.0s; refs: 6fedb354800a4beebc3c23712db5f0c7, ec3eb5490d5f40a9ac10a9248ec6aaa3, 9ed33650545a48c2ba27e4aeee2383ca, +4 trace refs
- **20.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:412; refs: f680bfd48e72482f85876334cccff9f0
- **20.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:412; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: e434d2f7c9d34769bf7c72c5dea14ee8
- **20.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:416; refs: 032e2b0ef822428caf4f46e2e9a833a3
- **20.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:416; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 082c2175ca9d48e494c91b326e0d84ef
- **21.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:420; refs: 0271aac0e17340798fd696b14495c593
- **21.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:420; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 8304242abcc44ed9b7cc3a030fd31fa7
- **21.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:424; refs: 2d63958021b34c2c9cc4fa2901afbe76
- **21.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:424; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7176eafa67774ef6a04191aa67759f29
- **21.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:428; refs: 4d40c767e1cc42f99642f638de0bbc43
- **21.60s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:432; refs: 12037c637a3645b0b6e449ae2efd40d4
- **21.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:432; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 1fc38186c5494d4f8f790bea79ea9f29
- **21.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:436; refs: 99c1099041b74f4fb3735d879444fb5c
- **21.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:436; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9d4b898f3004a3e9805b48de642677f
- **22.00s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:440; refs: 4df853cc86bd41f0a1df0861bf0a0f9b
- **22.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:440; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 736a7a346e37427e86e218afc4fa9652
- **22.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:444; refs: 8f3218e26c8a46a58be43993a8d94669
- **22.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:444; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 8121e6ffcb194365b82166750a2ca033
- **22.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:448; refs: 7d98527303e44b09865575df57c05a41
- **22.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:452; refs: c94e9b8268e8464ba8ddefa84a8eb1e1
- **22.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:452; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8cd16e6187d444b0bf8443dc02f8c86b
- **22.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:456; refs: 9772642fc0c54af7b00b6ac6c8a88661
- **22.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:456; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5a8d63a07260499f96db2b624243649d
- **23.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:460; refs: 7fa7c733fff148658b32fb0df012d40c
- **23.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:464; expected_effect="produce the documented effect of ArrowDown"; refs: 40fa9dd454434c0dab5c6ee452f7cf58
- **23.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:464; refs: 7496fd4d56044fe99ff07503be099660
- **23.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:464; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 4ec5795211ee40529d5490eb58b087ba
- **23.40s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:468; refs: e7374cda685c43debd8c6289c0b564e7
- **23.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:468; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 870ac08fd1a54d45ad56a3cda96e3691
- **23.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:472; expected_effect="produce the documented effect of ArrowDown"; repeated 5 times through 25.2s; refs: 4c2b5dfedc1b4c9cb70254b6877922b1, a5cf2c8e742148eb954ee7f45bfbae8a, d51570bec5d84f7fa8312abf4c0433cf, +2 trace refs
- **23.60s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:472; repeated 2 times through 48.2s; refs: b3970200053648a0a692eb2be14c1625, e3138603adb1407399b44bc2b85db207
- **23.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:472; refs: ed0c446d8d31481f89785576ba121d6c
- **23.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:472; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 389b4fee20b14782a023c26c981e3d8d
- **23.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:476; refs: 339f30aa2bdb41e88bea5ea31ea428a7
- **23.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:476; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aca6a63b79f7454faa575d9731655c28
- **24.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:480; refs: 21144c9606ef47aa89e6f1d7c8678b42
- **24.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:480; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 554e948998644a0ba4a211cfc8988a04
- **24.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:484; refs: 054cfeaef8934dd88d35d91c99397176
- **24.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:484; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 85bcbf8570a94506be8ef88169eca91d
- **24.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:488; refs: eba530a68fae458ca9a373ef05d539e0
- **24.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:488; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: c855ffeb661b4230a463fd1c3ef9ec14
- **24.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:492; refs: 949df975cf7a46c6a15ebe7c59f6a6c2
- **24.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:492; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 012f00f1f3b24ce6aec072f05f9465fd
- **24.65s | G2** Entity state changed: resource appeared; state="appeared"; refs: 26612c34f749490e8766209de98caae3
- **24.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:496; refs: e4a95ee4570c4b228cfb4ee4c42cce39
- **24.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:496; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d3a45ca4344342c3a0fbcd8fbd9a3164
- **24.92s | G2** Entity state changed: resource moved; state="moved"; refs: 58db3d91ed484459be9fc65b6c0e480c
- **24.92s | G2** Entity state changed: resource appeared; state="appeared"; refs: 39621a670b64430786b21184640c2a16
- **25.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:500; refs: 2904583d39f74540ab0be688ed60388a
- **25.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:500; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: be59569d2c9c403ba187bf17691266f9
- **25.19s | G2** Entity state changed: resource moved; state="moved"; refs: 49f78cb022fb4ea4871bd3bf1a540087
- **25.19s | G2** Entity state changed: resource appeared; state="appeared"; refs: fc1098ca6dd44a7a8015b8dc295c316f
- **25.19s | G2** Entity state changed: resource missing; state="missing"; refs: 2e471445ce654a1ab375747a48e40958
- **25.20s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:504; refs: 494112b56a9a4cc58f0b9ce86eb73e0c
- **25.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:508; refs: d6e476020d024b47b6e2f3bc1fece09b
- **25.40s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:508; refs: 9086104149094abdbb709da5707ab032
- **25.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:512; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 34 times through 32.2s; refs: 17df0e96dd1d4bb3bcaba975dff9b6fa, bf26a03bcd3a4f9bbd46b09f956273e6, dfd0469b9a6e4cd1bc883f3dffc97a8b, +31 trace refs
- **25.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:512; expected_effect="produce the documented effect of ArrowDown"; refs: 9cdb719f8b684e4da7044e75c997e570
- **25.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:512; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; refs: 6f691b83bcb64fd8ad6bf3152a6278d8
- **25.60s | G3** G3 inference context validated at 24% utilization; obs=gga-1:blarglike:512; refs: 76c0d9a0bb614336b1e96fbd91ea9f8a
- **25.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:512; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1a50104903b74a238fbf44bd52a7a1f0
- **25.71s | G2** Entity state changed: resource missing; state="missing"; refs: 82507706401844df9ace4ffdc9640030
- **25.71s | G2** Entity state changed: resource missing; state="missing"; refs: 254e9c962ebe441c9bb6bc3c9a2d8783
- **25.80s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 7bee9be32add474d9f7760987bfa61b9
- **25.80s | G2** Lifecycle active->success; obs=gga-1:blarglike:516; state="success"; refs: 020d785f5ee9415396b38f34879fd7cf
- **25.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:516; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 88dd9935042d437ebd0b3d7f8d25a783
- **25.80s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:516; refs: df309b1377ab47eb8cf451b84ead975a
- **25.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:516; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 87da85e3048540d18c4c9484fe6556c8
- **25.98s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c869be551cb0488baa7559bfc1a4f04a
- **25.98s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: de11ca946594496b9c73b8457e023631
- **26.00s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 3ddf36826dd241dd837441430c268034
- **26.00s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:520; expected_effect="produce the documented effect of ArrowLeft"; refs: 8f460774601e482587761e1d14a6976c
- **26.00s | G2** Lifecycle success; obs=gga-1:blarglike:520; state="success"; refs: 637b7e122efb49038a0939d943e53576
- **26.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:520; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 26.8s; refs: 28062bc0d73a4475a6e74430d6098940, b7c258752c244e658739cc8b0fa294ab, 7db6921a20494babbb398112264b8bfd, +2 trace refs
- **26.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:520; refs: 8912673a25e349b4abd89b0c11150d80
- **26.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:520; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 21263462ec1d40e8943c6faa5bc166e6
- **26.20s | G2** Lifecycle success; obs=gga-1:blarglike:524; state="success"; refs: bceb2dceecdc4fc9b0b764fc2e9303e5
- **26.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:524; refs: 7927145faf5b4048997a36a2cf7df3c7
- **26.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:524; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5ad4f35a83fc4735a5f996c64cccfd03
- **26.25s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: fc55d1954817408ab19d39d9be560b94
- **26.25s | G2** Entity state changed: resource missing; state="missing"; refs: 3365c0ed8114449da91a3e67581a521e
- **26.25s | G2** Entity state changed: resource missing; state="missing"; refs: da5d348457c3494e9fd060e112147af1
- **26.40s | G2** Lifecycle success; obs=gga-1:blarglike:528; state="success"; refs: 16c6890f0077496e997ebe632fff99ae
- **26.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:528; refs: 1fe624e71c214e86a892af30919bb095
- **26.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:528; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: aa2bc85726624589be8ef3599a0ff3ed
- **26.60s | G2** Lifecycle success; obs=gga-1:blarglike:532; state="success"; repeated 2 times through 26.8s; refs: 47555257dfd6438ca3b62ccd38db389d, f23f4e0e73eb4c6f857fa7fef7a7da17
- **26.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:532; refs: 1c4b02913a2548edbc213e370f785a15
- **26.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:532; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d9a4d210c5e24925b9d5193b8ecaff5a
- **26.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:536; expected_effect="produce the documented effect of ArrowLeft"; refs: 40de1becc7d5430fb2bb20db1b2418ca
- **26.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:536; refs: 7d7bb3f416ba4c208144f6d5b3064f7f
- **26.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:536; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4e05512cd8240258517a7e97570f994
- **26.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a76083b64c344ed4852d3164a59b3b80
- **26.81s | G2** Entity state changed: resource moved; state="moved"; refs: aa1f650e10fc42af82d4ea2ebb1bc59a
- **27.00s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:540; state="uncertain"; refs: fdf6e70cb7354437b12da80f3046d538
- **27.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:540; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 32.2s; refs: 5773c29a851e4bddb97d877e6aaf2f8d, b6af7f1699234605914ccc16336d6cf3, 8ffe3f38c1e94a30b64f99373ae9f4b0, +24 trace refs
- **27.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:540; refs: 15a974d71ff44b9cbd66371faff091bc
- **27.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:540; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 25a18e32760d4e40bf369b200ca4cc80
- **27.07s | G2** Entity state changed: resource moved; state="moved"; refs: 8027d0e0e45840279c9663963fc76019
- **27.07s | G2** Entity state changed: resource missing; state="missing"; refs: f2c7b007cd234a5395c2001943f7ed90
- **27.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 85dee9ca79e44390abc0f0c5bdfe382b
- **27.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:544; state="uncertain"; refs: 7b2b803a93d9416782144ce439cc06a9
- **27.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:544; refs: 62bbd52a81c64ff7a2cb8e7bb24f7776
- **27.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:544; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c9bfbe4eb53048708636885a65c41e8e
- **27.33s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 27.883957069949247s; refs: 40527053cf724c50959d50f8bfcc3651, bc34082e1ba54eb0b912f1bb413f5ea5
- **27.40s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:548; expected_effect="produce the documented effect of ArrowLeft"; repeated 8 times through 30.2s; refs: 6f49ffc7f43e4cb581e32f4f131d9348, 0b55389decd74fbfa634c7c83ee81502, 04b70fb009ee4b6990dbdefc2f9aebdb, +5 trace refs
- **27.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:548; state="uncertain"; refs: e96a74c1efe5454284d9a2b08feba3f3
- **27.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:548; refs: 150ceb9a1b4b4b38a962db75b43dde68
- **27.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:548; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: f9d7ac7f205349bbb2591fe365d657a4
- **27.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:552; state="uncertain"; refs: 56a2f4be50a144c7beb56b09adffbdae
- **27.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:552; refs: f5ca3db0938c4041832fd47aabbcfc26
- **27.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:552; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: b67b9608c7da45888e0124c285238609
- **27.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:556; state="uncertain"; refs: 5bd4c361088e4f5f94fcb4aaafe2d28c
- **27.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:556; refs: d4bdde6fddbe4967a4bf45aa8df62f69
- **27.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.65, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:556; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.65; entities=[]; refs: 857bab7cf6d944d0a0371198205c36e5
- **27.88s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c7dbc31150d64239957bb06bf8a91eac
- **28.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:560; state="uncertain"; refs: bfe2fce2c0b74c99a2304f8d9060fb49
- **28.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:560; refs: 320cd8dec9b64139bc9e96e2c3cb4a2a
- **28.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:560; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.69; entities=[]; refs: 743dfcda292c4ad69050fa0f3879c2ee
- **28.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:564; state="uncertain"; repeated 11 times through 30.2s; refs: 188c9b314e374e36a5dc5eed10c4399d, e31252fc64a94adeafc6e755a7d3018f, e26eac37b7814c0f9822ee670f40eb3a, +8 trace refs
- **28.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:564; refs: 1f6b459a3f3847d7bf2eae3b96817ef8
- **28.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.69, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:564; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.69; entities=[]; refs: 2ed502ba31c547ad99badd965fb8251a
- **28.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:568; refs: 1bddca8044554797bba4ca2979ced468
- **28.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:568; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 09a71090d1a843f6af269b368f95eb7d
- **28.41s | G2** Entity state changed: resource missing; state="missing"; refs: dd1681de8817425fbf1c21e9cf6cae98
- **28.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:572; refs: fac557b44d3848ef95196fb90f7334e4
- **28.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:572; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 7cc63defac584c90918891c0345f89fe
- **28.67s | G6** Learning update: action_sequence; obs=gga-1:blarglike:440; outcome="repeated_stagnation"; repeated 5 times through 69.3776745989453s; refs: 23f0dd1163ed43038a3e5bc4d5ca9143, c4db0aff5d4c40c1a073cdc295a0e8c3, a1954ae31152409c9888b0a58c2defbc, +2 trace refs
- **28.68s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7c390039d399487cab075bf42d65a77a
- **28.68s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e3a14d8f88744a4aba234d4f27624aff
- **28.68s | G2** Entity state changed: resource missing; state="missing"; refs: 8c5104ce01ef48fb94989cf24d2649df
- **28.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:576; refs: daad8f1a53944d59aaf625bde59b535e
- **28.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:576; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 83ad56cd1fba42788eb676d8569bcca4
- **29.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:580; refs: 9dc197f8f53848248e5061c617c3c7e0
- **29.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:580; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 4a318f9bae82450992cac3e16256cc1e
- **29.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:584; refs: 47277010c73248e6897587f4e29aad39
- **29.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:584; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 13d897f18d8249e1aa673aec7e8314a1
- **29.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:588; refs: 1be5c6f99d364bd3a43cb7ef017d9343
- **29.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:588; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 7a16c41eb4eb47dd94044f9ac4d1f770
- **29.50s | G2** Entity state changed: resource moved; state="moved"; refs: b6040b1d8b7345c6b15ec154af7e86bc
- **29.50s | G2** Entity state changed: resource missing; state="missing"; refs: c23f943e63d34be0a83db9a51b2e7d0d
- **29.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:592; refs: 7e9ff5d1d225486989c1cf83066f3a8d
- **29.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:592; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 0f9aab58e69243f6aa3e93b6a420f815
- **29.79s | G2** Entity state changed: resource missing; state="missing"; refs: dd8ddc086fad47e487261e7edd8513ee
- **29.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:596; refs: 68b59822219949f2a5ed1ce5a4298d1f
- **29.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:596; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 03a57cced1c14868b6ef60197d814f0b
- **30.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:600; refs: e4947ca50e85488bb28967758e161c73
- **30.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:600; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: f443f10aad214e11bff111d2f16c6524
- **30.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 42c5f86d56cc45839e4fab8aeaca1de3
- **30.03s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6e7ca4e0a2f644d4a7c723a409f37a1c
- **30.03s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 77eb5e81d2344b02a76ab7b74645c80a
- **30.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:604; refs: 638517f3aa614376b0ed6de152514bd0
- **30.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:604; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 433ca568f40646f8994212eef026e0b6
- **30.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:608; state="active"; refs: bf9ca8fa81f140faafd3c19153ad0856
- **30.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:608; repeated 3 times through 34.2s; refs: 14f59e7dafe641fa8eae0a18c7c66d3e, 10cfa3a0cc594cfb9ee09c38b47c2f4a, 94d49c187e904effbfe930fd5267865b
- **30.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:608; refs: 86057ec89f7c4f4b9ad05e4d260ceef4
- **30.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:608; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: caef8b4668df4c679d7c23f9e1cd0255
- **30.56s | G2** Entity state changed: resource moved; state="moved"; refs: c11cd0c67b0e4dff826b982196d1f628
- **30.56s | G2** Entity state changed: resource missing; state="missing"; refs: f2336075ead24dcdb47b0f7ef298bd1a
- **30.56s | G2** Entity state changed: resource missing; state="missing"; refs: d1912722b5f04491a85e8a2162f93030
- **30.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:612; expected_effect="produce the documented effect of ArrowLeft"; repeated 10 times through 32.4s; refs: cf02a05cbcb44c21a58a22fe8b2df7c2, 84699eabcfb64b5ca1039d9090a8bf51, 2781a1b6086e48e2893e5bcff13a9468, +7 trace refs
- **30.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:612; refs: 9d8b96c754694ee3b7c2cee3fc1e9dd0
- **30.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:7677, identity=0.52, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_track_id="cpu-provisional:gga-1:blarglike:7677"; player_identity_confidence=0.52; entities=[]; refs: 2078ab098239444f9dd4985c2daac2e9
- **30.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:616; refs: 84e96ec2b7d44e51994a68767897e206
- **30.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:616; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32f558a0722c46c0b4726e4cc89dc593
- **31.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:620; refs: 9b54f56f24f543cd9f21e3048dfbce99
- **31.09s | G2** Entity state changed: resource moved; state="moved"; refs: e896e6760a354bb0b074d33bef1eb722
- **31.09s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6dff8066b3e1484eb979ec8009999bb0
- **31.09s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 450c9886c87e4a84aeaaadd3cdccc788
- **31.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:624; refs: b5a83da8d6e64c09817101f65cef6803
- **31.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:624; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 88d45f69b66d489f8c1314111ffa11b1
- **31.37s | G2** Entity state changed: resource moved; state="moved"; refs: feac56c8a18049318a9fa0b4694a41df
- **31.37s | G2** Entity state changed: resource missing; state="missing"; refs: e70f876bab834db58f36da175060874e
- **31.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:628; refs: 247cf3f99d38496fb8411ea36ef0974f
- **31.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:628; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d1822cf95f794694a01e840b1f6a461d
- **31.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:632; refs: 583f2a5278224c22bcc721585b6b5eee
- **31.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:636; refs: aca4770985bb460997c2ac57d2299de9
- **31.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:636; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 20a62f77de3645588905a4ba324e0ad8
- **32.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:640; refs: 949fc100313a4ee5b7aaf86c35cfdfd6
- **32.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:644; refs: a3eb75bcf9c5451bb3f50131dc9d25a2
- **32.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:644; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 83e00f1361ae472f956ecf508729688c
- **32.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:648; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 4 times through 33.0s; refs: a1a72281cf3449358fb36dcb1ae36495, c58afa745458492d8d6ab486a019464d, 6fa44ba11c984dce9a1b00db3fad5802, +1 trace refs
- **32.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:648; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 4 times through 33.0s; refs: cb92b6dbf5c14bb9bb11190677e50975, be3c685e0fe94b72bcc019192956fbae, 16c2a78578c348b9a86c28f0334a1857, +1 trace refs
- **32.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:648; refs: 6dfd3ec9df7947508e130f979ffa587e
- **32.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:648; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 9c70a461da0e4417bfc8ccecf10618fc
- **32.47s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 09179c20720d49bd8aa6f27a2df73e5d
- **32.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 022b1505e40c439da1b58b8d37b42206
- **32.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:652; expected_effect="produce the documented effect of ArrowDown"; repeated 4 times through 33.2s; refs: a5d7e4c71a92433a8a6be668dc606013, 684dc2de43f24be9ae105c7ac2164608, ecc93359403f4de4ae36fb7edb1d4335, +1 trace refs
- **32.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:652; refs: a380e6f325e141a99dba95d824983041
- **32.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:652; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: d447aac812b546d0a39df3194b5b1118
- **32.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:656; refs: fd8301e51aa242938cf3f2018e1bd1ed
- **32.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:656; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: d9ae34cefa58449cb65188c8a720fe9f
- **33.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:660; refs: d4a1f08fb7614175b923933b711cbe64
- **33.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:660; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 659639960b0f469da8924cf427b60e61
- **33.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:664; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 33 times through 39.6s; refs: 8e42f7b8124e47f5ac826b68d23e6316, f0436dea579442b3bbc691bf82763577, 286b2ebc72914bea9f0d0ac995976054, +30 trace refs
- **33.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:664; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 38.0s; refs: 2d32dd5e5032427fbeeaa0cdcd13956f, b969b6b52a824aa1a0c288d1cc8ef1df, 98b113a9a9304857a03c2b8236b8d6d4, +22 trace refs
- **33.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:664; refs: df556ddbb88c450aac5fa7c4facc4ff8
- **33.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:664; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8dbb74acfb07408fa77659ea65dd297d
- **33.40s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 967bc1a28c0847b39cca4658f0747392
- **33.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:668; refs: 0187d42a15c14149b6c1be8d85b8745b
- **33.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:668; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: adf4e35f62de496591ccab8f92382091
- **33.57s | G2** Entity state changed: resource missing; state="missing"; refs: 26815e57b8024be895a3c9c710d71e3e
- **33.60s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:672; expected_effect="produce the documented effect of ArrowUp"; repeated 13 times through 38.4s; refs: ef78685231564f509e5b0a2b97fef011, 5d1a46ae150343b4b8b8623c37d84863, ac202e1bb5d84f5599c80c88b574ca41, +10 trace refs
- **33.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:672; refs: 98a8f9d7ce1c41759f0d37adccc309fd
- **33.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:672; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 72c1f41d3dfd46df8be11d729ca60e90
- **33.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:676; refs: ffe3a4670ae4475dbe193b27ea1141a3
- **33.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:676; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 72728e69a5204d00ba2d4cf5f9cdc11f
- **34.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:680; refs: e256ed1841b84165a6954640f5db0f0e
- **34.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:680; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: accb6ef1447645b8a921746d8b998914
- **34.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:684; refs: 53ca5d0b8cc54a35b9eff366bbcea344
- **34.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:684; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 20d757a310154afeacdec9e02807d58a
- **34.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:688; refs: b2fe8ff4fdf749369eac44ac41adeac8
- **34.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:688; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f4c4e4541eec4333a9227854bb9555fc
- **34.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:692; refs: 6846e88fbbcc4702a650e0193b105dd4
- **34.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:692; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 6712e7180f46469287acbf5a9e3998f0
- **34.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:696; refs: 44cf9d3e82a244ef97f4966406bcfb3e
- **35.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:700; refs: 13c04423b2404bfeb514a63dfac4e6a7
- **35.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:700; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 69e2f6e4e6a348558d503a5e24c66b6a
- **35.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:704; refs: 86a9aa7f32924949bc9cf597ac2dda83
- **35.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:704; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 735a66d7c58a4efc9149512a92d7173a
- **35.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:708; refs: e1702771cbd34fc6baf3f0e3775871df
- **35.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:708; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 22a26bcdcb2c462d9d2da49fefbe7086
- **35.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:712; refs: a2099d38c19945aa92e2c80fcee0805b
- **35.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:712; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: c009cd22c54140d8af2750e602cb6ee4
- **35.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:716; refs: 457ed4ce68ce4a44b7f86c381ef4d309
- **36.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:720; refs: 3c02b07595b54cc4aa99de3bd727a7a9
- **36.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:720; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: df8227d62ed74be39d08647d9580c107
- **36.20s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:724; refs: cc854332d0194db8889ad50eacf36904
- **36.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:724; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 3315a7b860ac47ab9fca72cacadafd26
- **36.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:728; refs: 1a5086ccb4894fcda186be8f174ccedd
- **36.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:728; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 2a60691bff60464e99c155a7769caf6d
- **36.60s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:732; refs: fb80bc76a1d843d68dc5ece19150fa15
- **36.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:732; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 1f825d91d22345fe8f2ffa5f18f08e91
- **36.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:736; refs: 3ed7b3e1bd1e4f94a8f7bdbe9c97929a
- **36.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:736; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: 3808bc9040694365b4df602e4c58abf0
- **37.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:740; refs: ca199a701dc84814a65f310ebd4f5280
- **37.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:740; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 5060d14b4abd409eb62c2c1ed564e794
- **37.20s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:744; refs: 46b9d52e78ed4c49bd1bc630ca126f4e
- **37.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:744; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: b6f396f863484b289e8a7801db37b22a
- **37.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:748; refs: 55947b625eb543c3976942c96c0df499
- **37.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:748; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 64978cb5634e4254abd2be0a218857f0
- **37.60s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:752; refs: 1ab8c80c8cca461b8c0a0fa9595c067e
- **37.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:752; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 682afa5399b44734ba9fdd88cb86295d
- **37.80s | G3** G3 inference context validated at 17% utilization; obs=gga-1:blarglike:756; refs: a2975bd53f114610b5d2c0f887f5ab0a
- **37.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:756; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: bac3689f8ec74c209b0888b967ea21fb
- **38.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:760; refs: f449f439a9664fd6b7e0671067bc2b6c
- **38.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:760; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 15f8ab6c7c0e4b6da9cbda95986f2d63
- **38.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:764; state="success"; refs: 583bdc8c5515458ca9bb2d57b63a957d
- **38.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:764; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b9964bea364c4a19837c35f10a9c2849
- **38.20s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:764; refs: cf68a0ea62b04ced84d5ed7f2531470c
- **38.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:764; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: dca84db0f8224d5a8384ff989a23caa0
- **38.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 7ab9807de69b4af1bdaf83430141f287
- **38.40s | G2** Lifecycle success; obs=gga-1:blarglike:768; state="success"; refs: 8dd6f220eea046de937a7d6b4f09b3c8
- **38.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:768; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 39.2s; refs: f241a265687f4618a98d0079032b730a, f2ff5f45719d42239b72e49db370b00a, 6de6446e21b54bfd8b67dc7e2adbb94b, +2 trace refs
- **38.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:768; refs: b30a9852b3544f5c95c68227233eb53e
- **38.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:768; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1bdc3465b21c4f23b6af52d79b3d98ac
- **38.60s | G2** Lifecycle success; obs=gga-1:blarglike:772; state="success"; refs: 61ad44d8492847398a78cb2dff832620
- **38.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:772; refs: 1867db9c0c6b4767ae85da30b6c37b66
- **38.80s | G2** Lifecycle success; obs=gga-1:blarglike:776; state="success"; refs: 1c421906af654f0fa61a28c941fab96f
- **38.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:776; refs: 8635137af4674c96b0daa382c637f3ff
- **38.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:776; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 279ef235673e48ff8446fb70ef037564
- **39.00s | G2** Lifecycle success; obs=gga-1:blarglike:780; state="success"; repeated 2 times through 39.2s; refs: 83c9164fd977465b8c0d1d59da5d80d9, d460ebde92d44156ab56edef7cee4f1e
- **39.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:780; refs: 5a36af783b7e4d6790fc5c0daee8a255
- **39.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:780; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0b6b863f23014d518b04391cdc77bb5e
- **39.20s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:784; expected_effect="produce the documented effect of ArrowUp"; refs: ebfc406181bc450e9ed893797f47c4f2
- **39.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:784; refs: 7201da02aad245d38337693c2ce2e9f7
- **39.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:784; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81af46fb29624065a4d6ca0cb077897a
- **39.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:788; state="uncertain"; refs: bf20856ad2ff4cf5b0ef45ebe4daa083
- **39.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:788; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 27 times through 44.6s; refs: 7e5745b7a2e14afda9ca5dc2e95168d2, e4395680ea834c7bb6ead106d11a92a4, d0c20dba3cb44585929e62824e90d73d, +24 trace refs
- **39.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:788; refs: fc10dc13109742a59721b8693b56095d
- **39.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:788; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 0c15b005ffa3427a8c34a9b7cb2fe2c7
- **39.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 15e0192136f4469fb025ac3e6fa83f50
- **39.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:792; state="uncertain"; refs: 0c051a75906f4cd1baa0efcf94cb803a
- **39.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:792; refs: 515ab26e37c84d9e893256525fdd3161
- **39.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:792; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: db1543843e824e729688c37ad6107447
- **39.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:796; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 4 times through 40.4s; refs: 524f269023c544dc8f58877afcc02710, 84ea78c78f5944648db7f2103928df68, 4b7a57f75f7f4eb0967ceceb4c555fbf, +1 trace refs
- **39.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:796; expected_effect="produce the documented effect of ArrowUp"; repeated 12 times through 44.2s; refs: da3568b2671944629492f03aba8a874a, 1139d66329b449fdab5550fa8e56a4a3, 17cc3f0815e24605b6caf7774ba5c56e, +9 trace refs
- **39.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:796; state="uncertain"; refs: 405509fa977c42ab8e6c2665aefcf3e5
- **39.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:796; refs: f557c3d9f1b54d6faa24530af8c08077
- **39.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:796; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 216f96b0bc084cf6af02bd1ec1ea75f9
- **40.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:800; state="uncertain"; refs: 1b00635d485f4f1095832b945d992507
- **40.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:800; refs: b56ddacb2e7240e8a8d1473c54c51299
- **40.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:800; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 4c7ff2193ddc471a945e179775bc51f7
- **40.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:804; state="uncertain"; refs: 88aa83c1122c40de964b0b2eb192387c
- **40.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:804; refs: 448158153a614f2e8b71910cda63a090
- **40.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:804; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 6592050c760546e5b0d94829c74319c5
- **40.21s | G2** Entity state changed: resource missing; state="missing"; refs: 24f04266fdf44149a1d0c9d9dd082fc2
- **40.21s | G2** Entity state changed: resource missing; state="missing"; refs: 63737210883d4914b3c796712cc565da
- **40.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:808; state="uncertain"; refs: 5e9bd716aada493eb4d1c4a17bd35e04
- **40.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:808; refs: fbfe0715b79f456fa90e4d01b60d0d9a
- **40.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:808; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 23b1e6b9f02b4dedb486deb274ff7a9c
- **40.49s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: adbed503c3f745f1a98fb88f2276fdc9
- **40.60s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:812; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; expected_effect="produce the documented effect of ArrowUp"; visual=unclear; repeated 21 times through 44.6s; refs: 087eb80127894f689a8bddabd882701c, 65c75783cd3641d99c94c07ca681507f, c153d03c1c8346b9af5e2ef4b79d7cf6, +18 trace refs
- **40.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:812; state="uncertain"; repeated 10 times through 42.4s; refs: bfea3936f16d401ebf09ad24824ad8a8, 50c7ee717e884510b4bcd83a5ad125b4, b9d6d59d7b454ffbb8aa5be4b2041732, +7 trace refs
- **40.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:812; refs: 99f4d80659f1485d92d379ab5d6b1db0
- **40.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:812; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b4382dacc7484cd5a2e1b390c0bd48c3
- **40.76s | G2** Entity state changed: resource missing; state="missing"; refs: acf6ddcfbcbe41d7b7f044aa9985e0ab
- **40.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:816; refs: a62c25c029b44ceeab21f9bf21b6eda5
- **40.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:816; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a3d9593b8a4b4aa9a0fb618cb535d05f
- **41.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:820; refs: 30679f9e481f4633b62a0bd964bb752e
- **41.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:820; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b2106e199c064d3b9465109bd493b65b
- **41.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:824; refs: c44bbb858a1748a88bc7d4107b79dc21
- **41.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:824; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 764bf2d61a2c4ca9878c20b95418511d
- **41.27s | G2** Entity state changed: resource appeared; state="appeared"; refs: 623be3f0c6bc4d848a8c138c291af3d0
- **41.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:828; refs: 7067f0e66557431da6c5a9035fb43ba5
- **41.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:828; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c05b9c9e2d98418aaa49131185e6824f
- **41.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:832; refs: d8a72ea5a979415fb4bab036500702c6
- **41.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:832; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 68826237153042bbb7835013d3ccbb88
- **41.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:836; refs: d95941ad3a5a4a20bee90dfe3ac1cbe8
- **41.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:836; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a85ef90ab8614341b3df8e6201316bd2
- **41.81s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0da5be18b5534c73af802a55169fbc2d
- **41.81s | G2** Entity state changed: resource missing; state="missing"; refs: 682f6937839e40bdbc3164b324f07345
- **42.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:840; refs: 13bd03d839e14f049e0daf163543a7a2
- **42.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:840; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 64743e3926a148a99bb6ab9b721a9efa
- **42.08s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 44d169f74ad849169611bb71985c674b
- **42.08s | G2** Entity state changed: resource missing; state="missing"; refs: 8053012c9aa34303b38e983354918ee6
- **42.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:844; refs: 5fe3d60d3a224b46b12e029564733c3e
- **42.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:844; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 33a887614662409ba234dd0fe9cc42d7
- **42.35s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0c7ef11180af45208d18e3188c2f41de
- **42.35s | G2** Entity state changed: resource missing; state="missing"; refs: 32e70417ba9e406cac58853470c3c9b8
- **42.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:848; refs: 7fbec6e1e7b4495fa5385695ac63e8d3
- **42.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:848; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: a002c1085b5f48159cde2496e24f3163
- **42.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:852; state="active"; refs: 11122d001ca94def9f5736dc0d62c38f
- **42.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:852; refs: 63febc262b9c409380c013a8ffa73722
- **42.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:852; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 74221a4161c744788fd949c285ce333c
- **42.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:856; refs: e241e5aa81284a9d8fc90479f970a97e
- **42.90s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 522b7716990643599026057fa2aa79cc
- **42.90s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: b4c153254c7b4d4a9ddb09d1ff1dc91d
- **42.90s | G2** Entity state changed: resource missing; state="missing"; refs: d73777632394499485dbb07148aa1b37
- **43.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:860; refs: b12b75c57f2045ba8f81defaf3023145
- **43.17s | G2** Entity state changed: resource missing; state="missing"; refs: 9e2444e0971146cf9ca66958672a992b
- **43.17s | G2** Entity state changed: resource missing; state="missing"; refs: ac71a6d406554010858379543f94a3c7
- **43.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:864; refs: 645535c11011403b9cd61e209953fd81
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4c36cd295d214ed18e7b1a03d429efb4
- **43.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:868; refs: 1be1778b2a584d25a11a5268a014e425
- **43.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:868; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 5ea5374b1dbd4cd38d63bafe4ebf3e5f
- **43.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 73c78649c3fc4d9197b9aad568f4c35a
- **43.43s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d293cc251dea49eead7ea6ef46bc4817
- **43.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:872; refs: 84a6a00f0d464f1689664420a2acc737
- **43.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:872; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: e1cce461109c495ab3b254cd6252719a
- **43.70s | G2** Entity state changed: resource moved; state="moved"; refs: c9adf65c93e940d78ad958090dde6aae
- **43.70s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: af1e7955246c44cba1ca4e5dd7fee0bd
- **43.70s | G2** Entity state changed: resource missing; state="missing"; refs: 8ff716c80ef2424fabc18c9a3e1c5e35
- **43.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:876; refs: 2deaf9c07a744f608834394c3da555f8
- **43.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 32b5f90521914f2c8581dadb2a6262f0
- **44.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:880; refs: 85c1d68fd32e4e209d83406dc882216b
- **44.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:884; refs: 0415ff000f1e410c96d025f57c650564
- **44.23s | G2** Entity state changed: resource appeared; state="appeared"; refs: 460a70bc2f6a406a942cb79de26a25f2
- **44.23s | G2** Entity state changed: resource appeared; state="appeared"; refs: 57ec8a83eab84ec8bd1f516dedf4df7e
- **44.23s | G2** Entity state changed: resource missing; state="missing"; refs: 9e5fa1221bde4eb6a7879a0c2c3d24de
- **44.23s | G2** Entity state changed: resource missing; state="missing"; refs: fa5252ea841440f59715ec182b26bd72
- **44.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:888; repeated 2 times through 46.4s; refs: f05eeefeaa904dae8be17bc40a0f016e, 469a94f6689c49d3b074bb578e378424
- **44.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:888; refs: 36a88d5e6b8d4c8d8daf477e8857f116
- **44.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:888; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 323993f6da4741a59c07e423ed9f2bd4
- **44.51s | G2** Entity state changed: resource moved; state="moved"; refs: e82fb40b48e54a6a8fcc672199b365f8
- **44.51s | G2** Entity state changed: resource missing; state="missing"; refs: 7cb2c1db967f47a5996948040c1f5ed0
- **44.60s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:892; expected_effect="produce the documented effect of ArrowUp"; repeated 2 times through 44.8s; refs: f2a8e8242039470295b7a3630d4e269d, db8997f4572f429d810bb30962c19221
- **44.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:892; refs: 54a38dbce910470583a87650e608ba15
- **44.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8887dbc80cd14dc28418c1a3b07dc066
- **44.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:896; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 6 times through 45.8s; refs: 3cb0a2fe5f5e416fb01085e7797c239d, 645a093eb1ec43969a89c5ff742f8c48, baae74eff2d54bebbdb547add14e54ce, +3 trace refs
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 18 times through 48.2s; refs: 82d10ce9367a4138acbe38918e587824, 5f0c712b070b46629512c07fcab61231, 8f44d9f008d3488f9b29ca9a52b21bf8, +15 trace refs
- **44.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:896; refs: 9df59b014389421880aa90733103ccb0
- **44.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:896; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 7b41360143b24f6ca9d45e63d17f2f2c
- **45.00s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 39d6962600dd4b38a5cac7f43cf3f525
- **45.00s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:900; refs: 9d21d75d2a9e4e249cceea69c38dca06
- **45.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:900; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 95b4a69cc90e4a6ab3d1ec13fdb2acb9
- **45.04s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7e0029684c9e4c14a2cf2173bae24504
- **45.04s | G2** Entity state changed: resource missing; state="missing"; refs: 8d9a6fc614374ab4acb255619c2d6934
- **45.20s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:904; expected_effect="produce the documented effect of ArrowRight"; repeated 9 times through 48.4s; refs: add3fcda4e26472f97ced5c06a223acc, 6a8f368aedea4fae831347c08861c958, 43627331690142089a3ddeb86267bec1, +6 trace refs
- **45.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:904; refs: 24c2f5ba58374124bdf968c0aecd03e2
- **45.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:904; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f8cd8e3e9ba74b809e9eaba052cf368a
- **45.30s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 44380777177e4d48b3c96660257be536
- **45.30s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 992f57abbd3c4d5ca49907359e94c8be
- **45.30s | G2** Entity state changed: resource missing; state="missing"; refs: c86b4d831de04002ab5a1f658e349705
- **45.40s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:908; refs: a3b2bc89233b4d3785cd930e5c86cc7b
- **45.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:908; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: d4c652fed58c467aa7add389f832d5a8
- **45.57s | G2** Entity state changed: resource missing; state="missing"; refs: feb95bb05bf94c3383b228a99e83fb7c
- **45.57s | G2** Entity state changed: resource missing; state="missing"; refs: dfb21596835d4bc094210099792f09d1
- **45.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:912; refs: 3405b1a86be4439086d3191d32364e2b
- **45.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:912; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f7cea5f367247ed9de8c870d481316c
- **45.80s | G3** G3 inference context validated at 13% utilization; obs=gga-1:blarglike:916; refs: a0c9d767d6ef452f828642dde89960ca
- **45.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:916; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 5f75d28af2d441ea81b12800d8384dea
- **45.84s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a64487e4bffa45d3b94aa738a49f8bf8
- **46.00s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:920; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 46.2s; refs: 0d20c0873da04a33a348678c545d637a, 56c51099246942ae9a74103b2bf6b50a
- **46.00s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:920; refs: 27bca1d0a09047c8ab439d27b6b409be
- **46.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:920; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 653d624bc82f4feab32791eb197889ab
- **46.10s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f2dfa92a085c42e8ab8430998acd2770
- **46.10s | G2** Entity state changed: resource missing; state="missing"; refs: e0ef2b4164a6439ebc1549eb24a986d7
- **46.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:924; refs: 8866d682e43346c28c7bd61e43dc9441
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 8868cc157094455a9ad08a07e65e6076
- **46.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:928; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 47.0s; refs: d4397bd91af646be858ad3aad55ed538, fd34450735c343cbbd31091663982670, b2de4eeacf13486da1f55b45e05f60f2, +1 trace refs
- **46.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:928; refs: 18f39d0b3c1541dda10408aeeebdde36
- **46.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:928; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: af0d71f64f6f4afbab7542d8498cdd0e
- **46.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:932; refs: c46d5446a5a348cda73cba82cf8997e0
- **46.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:932; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a48fb7dcc8364d15bb0ebad9a6aababc
- **46.65s | G2** Entity state changed: resource moved; state="moved"; refs: 45ad5b448b4841af9c8a7fef5e20bcae
- **46.65s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a621233c9db3445096543a2c45c52949
- **46.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:936; refs: 69ed2642e4f34fd89b7f0b67307a41df
- **46.90s | G2** Entity state changed: resource moved; state="moved"; refs: bed920d70a404bf58a0c1132e8664b5b
- **47.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:940; refs: cdf754e2a317414c9fff0fb159ae3497
- **47.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:940; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 72a7a7adf7274556b9ca0f103cf4723a
- **47.20s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:944; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 2 times through 47.4s; refs: 6a530f4a52814682b1971c21ff744224, ec235cafa93a4e80b0cded241393654b
- **47.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:944; refs: 954541364c6849e9b5d57de9511e3857
- **47.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:944; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a312a851b8734a7e99cd818d2ce4c765
- **47.40s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:948; refs: ebe66afaa2dd481e951db61193f8c606
- **47.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:948; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9761170e51c749888f0a6563b83a1690
- **47.44s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6adb131dba544a23bbefa89d1997d119
- **47.44s | G2** Entity state changed: resource missing; state="missing"; refs: 46f5b1f78bf4431aae67f43ca7dab184
- **47.44s | G2** Entity state changed: resource missing; state="missing"; refs: 1ae07b3b89df404fa599f159092e9838
- **47.60s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:952; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; expected_effect="produce the documented effect of ArrowRight"; visual=unclear; repeated 4 times through 48.2s; refs: dd4d4c1d75794f938ce0e31b0e3116fe, 3277a9d9d4c94b1ea30968a7cfff13e6, f142247903504958b824cb20559a36ad, +1 trace refs
- **47.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:952; refs: 42b9e9091ffd4c85841920b32cb52d2d
- **47.72s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 3b3f354f372e4df2aabb6a74e8a8c2fd
- **47.72s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 37e97d5fd9a541f79d2c223e15942d7b
- **47.80s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:956; refs: 499e1f086ade4ac093f8ca980d607c6f
- **47.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:956; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 248919015e464bbeb774f6daec9d59cb
- **48.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:960; refs: dcce8eeb09104d899dace26d4d003f6d
- **48.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:960; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 59d5178749e54f2cbf72e3a3fb91074c
- **48.20s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:964; refs: c4a3e7b3e3214beea5d961cecf588732
- **48.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:964; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: cad5533b44e04ad38a05915e23a0bae8
- **48.25s | G2** Entity state changed: resource moved; state="moved"; refs: 735f3399aec647649232fded315ebe3a
- **48.25s | G2** Entity state changed: resource missing; state="missing"; refs: fd33b8fb8e994bc696850d7cf5ded37e
- **48.25s | G2** Entity state changed: resource missing; state="missing"; refs: a8424f20d6b1459fb9fe5f72fa2d29b2
- **48.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:968; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; intended_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: 943580842ba241af92115126faa3dd79
- **48.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:968; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 53.8s; refs: 3896b06ae21f42409346948e69e60818, dc386d744f494fe0b8bfb359d361e3a6, f8953428ddc7411c9da69a5eba2bad09, +25 trace refs
- **48.40s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:968; refs: 96d585fb603b4a4cb06402b28567be14
- **48.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:968; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 7dab29e6ad2b4821a33e16dca7ac8bff
- **48.51s | G2** Entity state changed: resource moved; state="moved"; refs: 094eacf395dc440d80c2ff7bd95fe648
- **48.51s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a706dba8139d4bdeb9151ada7e146ef1
- **48.51s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 8d5d947e0e6c4657946bb7319c29ac22
- **48.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fffa5db34e6c40cd9e04836ccde2ee93
- **48.60s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:972; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; refs: b7bb3079c13c41a3bfeadf642b523195
- **48.60s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:972; refs: e4fa2891a67e4adbbe9c866ab1418b20
- **48.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:972; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: fa51435548644c2a8675d56da834e911
- **48.78s | G2** Entity state changed: resource moved; state="moved"; refs: 97c5cc70be484730ae176369d0746f66
- **48.78s | G2** Entity state changed: resource missing; state="missing"; refs: 8a4c4e933873448d96ccef9c7147b60e
- **48.79s | G2** Entity state changed: resource missing; state="missing"; refs: d3a5255f0a7443d499bf1fe8cdc771d4
- **48.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:976; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; expected_effect="produce the documented effect of ArrowDown"; visual=unclear; repeated 54 times through 59.4s; refs: a19bbe846325402ba79514c42810def7, 3e0e52a068c541b69d594367739f5a1f, 796aceb6732b472e98dcf2ae8fc6bb04, +51 trace refs
- **48.80s | G6** Action trial completed: outcome unavailable; obs=gga-1:blarglike:976; expected_effect="produce the documented effect of ArrowDown"; repeated 14 times through 54.0s; refs: 0f8965a08ef44e6ba695dcc519a862c4, b1b3532eb2e540b180bca21aa1d365d1, 8014a508cc494f38bc3dc4b8d94aa486, +11 trace refs
- **48.80s | G3** G3 inference context validated at 16% utilization; obs=gga-1:blarglike:976; refs: 5f49e65356cf42a99b0cf7df76c2df33
- **48.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:976; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: f19d7905134049b88d0178fa916d8c74
- **49.00s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:980; refs: ce0885f3b33443c3986756551516c507
- **49.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:980; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 2d93fe63a44a401d9c30d1cd32bc224c
- **49.20s | G3** G3 inference context validated at 12% utilization; obs=gga-1:blarglike:984; refs: a0ce31ae09164321bda4c2d1393730bc
- **49.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:984; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 322787fdc3fe4154baf76092184c5b97
- **49.31s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6ad4d0e768c14cf88c0c127481d9102e
- **49.31s | G2** Entity state changed: resource moved; state="moved"; refs: 5b02cd816e3b443b8a3414004f8c1d02
- **49.40s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:988; refs: 9208463344234937a3152949677311d9
- **49.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:988; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: d2341d5403e74420a825f7b3cd227aaa
- **49.60s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:992; refs: 6d9d0a4c94e442f48c3dcf600851028d
- **49.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:992; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: b43e01cbe339430da962a9f031c7f568
- **49.80s | G5** reward.measurement_skipped: mission_success; obs=gga-1:blarglike:996; reason="lifecycle_state_not_applicable:active"; refs: 19173106a244412ebfb79231f019bbfa
- **49.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:996; refs: 6b3b2af517ba429c99c87a2aa8eb87f9
- **49.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:996; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: fc308ef143c543e697f4c087b6c52350
- **49.85s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0361018a362a48f0ac03a8bc70bcef14
- **50.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:996; valid=true; value=11.0; refs: 59b9ac3dcc7a45789c3ac9486fd02785
- **50.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:996; reason="extraction unavailable or outside expected range"; valid=false; refs: 9f4cd816b71b401e86034e922f80ab5a
- **50.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:996; reward=0.0; refs: 66da10907a2b459c81987d0367c76e1c
- **50.00s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1000; refs: ccc81d1f329c4111a5c168cdb1b107ed
- **50.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1000; refs: 6682e9effbbd4c248a003d13761e2eef
- **50.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1000; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 4772d87325354f90810dd3f89890c449
- **50.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:996; valid=true; value=1.0; refs: e6c4ce4b1d234a8282a63775fecbfd6a
- **50.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:996; valid=true; value=2.0; refs: 48ce97a62d3e49a3b4fb701c70654845
- **50.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1000; valid=true; value=10.0; refs: a36b43dc0dcf4bc08461fdd1309ec6a4
- **50.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1000; reason="extraction unavailable or outside expected range"; valid=false; refs: 33a3c3ce93ff43fc82a75120dd243ea8
- **50.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1000; reward=-0.024358974358974356; refs: c79d6579dd4c4a5c811f2fb8bdf41371
- **50.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1000; reward=0.0; refs: 966e56c18b7a41a0857a9f616fdd260b
- **50.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1004; refs: cd5bbbf6c198473b9d73e3e87cfa11ea
- **50.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1004; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: b5dad0b37ce14d96a67f94130bf5e5af
- **50.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1004; valid=true; value=9.0; refs: 0b40a80039804b2892bbedd9a50e07ea
- **50.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 4f29c6085fe14716acca791a2e8b0ac7
- **50.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1004; valid=true; value=1.0; refs: e85dbc73fe3d48e7875c7c6a1b5ce3e6
- **50.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1004; reason="extraction unavailable or outside expected range"; valid=false; refs: 0d43cd55e2564bd5ae01558751d3ad8c
- **50.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1004; reward=-0.02375; refs: ed07b3a53a644a408339dfd6cef236cd
- **50.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1004; reward=0.0; refs: 01a51ae6bb80415880cfde450826c127
- **50.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1004; reward=0.0; refs: b1a04b67aa7e40cab536e992dba37a3d
- **50.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1008; refs: 06c6819c82274618ab7a9a6c37a6ea21
- **50.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1008; valid=true; value=8.0; refs: c6203df8508c496182525cb93fe1b7f8
- **50.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: e7ce444e921042af971b2074c3be4d7a
- **50.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1008; valid=true; value=1.0; refs: 8b3af8dda05d49a6bf7263bd8f568c51
- **50.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1008; reason="extraction unavailable or outside expected range"; valid=false; refs: 9ad6043aac03418c9453283fb7853835
- **50.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1008; reward=0.0; refs: 94665ed2a9d44ed48e688c430cd80d79
- **50.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1008; reward=0.0; refs: 4d522abfa33e4fae8c6bac3d0c06b7d2
- **50.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1012; refs: 26303e43125a48b595d50e41178d031c
- **50.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1012; valid=true; value=7.0; refs: 5ac57160343248e293aa566f1d49b3ef
- **50.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 6dcf54ff9dda48629a79e599ac107304
- **50.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1012; valid=true; value=1.0; refs: 61952e3eedc84ea98fa1e9cc326886e6
- **50.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1012; reason="extraction unavailable or outside expected range"; valid=false; refs: 821c44db662f4f88a0752e4429e86bd3
- **50.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1012; reward=-0.046341463414634146; refs: a65e76cb6bfb47feba97b0a38d0f5957
- **50.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1012; reward=0.0; refs: a464d9521618435580838c2fe3de0463
- **50.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1012; reward=0.0; refs: 15bce2794caa46e481f9fce3f48ba2fe
- **50.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1016; refs: 4c7b5f7236404396b94891ad27381b6f
- **51.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1016; valid=true; value=6.0; refs: bde89d3aecbb495d98be2ad6cf6861c8
- **51.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: 960b2f99a19c4433adbf0dc740887c47
- **51.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1016; valid=true; value=1.0; refs: 6d88731bfacb4e4fbe37f40d62791e7f
- **51.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1016; reason="extraction unavailable or outside expected range"; valid=false; refs: a51f28509b3146ef92dbd2a414aa07f7
- **51.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1016; reward=-0.022093023255813953; refs: d750f7b2ce2b4b379bc0f3c8630b24e8
- **51.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1016; reward=0.0; refs: 8e35345e6c814b2c886df2bdd2431e9e
- **51.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1016; reward=0.0; refs: 92d357c248ab44979f72c9d6a3f1dda0
- **51.00s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1020; refs: a9d75d3539144863820b574b0bb8106e
- **51.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1020; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 2c054894633044a199557e3aee846920
- **51.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1020; valid=true; value=5.0; refs: b31503ad49904922ace99afaf2a8ba5c
- **51.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: af1f872616ed4c41b102c7d69d7ca13b
- **51.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1020; valid=true; value=1.0; refs: 172eaf3767a84348a0fd9990e1d15d92
- **51.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1020; reason="extraction unavailable or outside expected range"; valid=false; refs: 98400fed1bc743ee86842e93bdce83f5
- **51.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1020; reward=-0.02159090909090909; refs: eaa44a18c77044e6b6c7e218af378bd7
- **51.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1020; reward=0.0; refs: fdb8d1c3e7d64554b40819089692b56e
- **51.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1020; reward=0.0; refs: 9f3de32658924117a00c231245671b17
- **51.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1024; refs: 2746b352125148b7bf2306bef6999430
- **51.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1024; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1573f9bbfa144620a2ae89bf69a7d28f
- **51.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1024; valid=true; value=4.0; refs: 520b1c4748064a0dbb165bbad2ca8c82
- **51.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 4e2c48ffb06e4dd1a9ba9f513c3a15cd
- **51.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1024; valid=true; value=1.0; refs: d9b07e56d0c44255a96b73ee58c21aab
- **51.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1024; reason="extraction unavailable or outside expected range"; valid=false; refs: 6b734bde2eb643fa9dfd7ae92e92ee77
- **51.40s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1024; reward=-0.021111111111111112; refs: baa7c50f1a414e208a6dcb919a2c8b7c
- **51.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1024; reward=0.0; refs: cc9d4b9fe7204243ad26c255d8a8ef1c
- **51.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1024; reward=0.0; refs: 283896b0efcd4b08a250788cdac035b6
- **51.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1028; refs: c5aa5c20551d496cbb6ef55f8ab34fed
- **51.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1028; valid=true; value=3.0; refs: 427f1a2cafbe491eb91a819ec00a4c4c
- **51.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 000d1107bc6e45d3bdc929ca05c306ae
- **51.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1028; valid=true; value=1.0; refs: e5c467828809438fb795e2db6ff6095b
- **51.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1028; reason="extraction unavailable or outside expected range"; valid=false; refs: 1676867e0b0943c7afc76f5118c5a264
- **51.60s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1028; reward=-0.020652173913043477; refs: de68b66690db462884119ea1ffc5ecf5
- **51.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1028; reward=0.0; refs: dcc135c57d214c5cbd3a5acb60e6620d
- **51.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1028; reward=0.0; refs: 87c20411f25a47b19deee310ab3f7b33
- **51.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1032; refs: d1bcd07c8c224863825232b172c74f9b
- **51.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1032; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: f808e36943b844589fbe52f0371d7268
- **51.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1032; valid=true; value=2.0; refs: 3679d1a4f2cf4624995ec570cb5f775e
- **51.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 730fc820ed9a4cc99e4ffb13aef1d12d
- **51.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1032; valid=true; value=1.0; refs: b07a4e3e8bcd40588de156a734fb83d0
- **51.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1032; reason="extraction unavailable or outside expected range"; valid=false; refs: 3b3b5caa8b8a403a996f39c990079c4e
- **51.80s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1032; reward=-0.020212765957446806; refs: ee7a79e5a75947efbfdf33f494659341
- **51.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1032; reward=0.0; refs: 5bbbbb9297ac49dca37f5d46507ecdc3
- **51.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1032; reward=0.0; refs: a82265c8a34d48a5ae08d51719e6f2c2
- **51.80s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1036; refs: 72be44d273e4435a8f5aeae41cd95654
- **51.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1036; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: e784fe2369d14fac849964e5e72c9c63
- **52.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: 011d25cda1ef4d36ba2d10e49074f3dc
- **52.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 766244f592a14793bfb4ab22abe0daec
- **52.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1036; valid=true; value=1.0; refs: c319abeba3ab4abcb093125ef01e56d8
- **52.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1036; reason="extraction unavailable or outside expected range"; valid=false; refs: 882f2a70e48c4bc2b46243120df7f87d
- **52.00s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1036; reward=-0.019791666666666666; refs: cf18d933340a4d8ea568416119fc0554
- **52.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1036; reward=0.0; refs: 8271eefb948744d2a235457ab4b36822
- **52.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1036; reward=0.0; refs: 00969356ff044469a69f57acdad97b88
- **52.00s | G3** G3 inference context validated at 27% utilization; obs=gga-1:blarglike:1040; refs: 029a6359cfd041fd8df3f93220f8aa1d
- **52.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=66 (+64 provisional); obs=gga-1:blarglike:1040; player_identity_confidence=0.0; entities=[]; entity_count=66; refs: 202ecb337b824bc38bc2562fe50cee91
- **52.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1040; valid=true; value=0.0; refs: e77929cdf5b54f8e9c287aba0e1aae6e
- **52.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: aaa33d2d650b446c8f6039a445ab6e4a
- **52.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1040; valid=true; value=1.0; refs: 8f1ca397e6354d9fb54dd2f7cabe441f
- **52.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1040; reason="extraction unavailable or outside expected range"; valid=false; refs: 1db228ed716c4800be794efc56ef42e3
- **52.20s | G5** reward.objective_event: battery; obs=gga-1:blarglike:1040; reward=-0.019387755102040813; refs: 376343e4605d40fd8cd6fba8e719e3c8
- **52.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1040; reward=0.0; refs: 4614fc113a9648d4a63f04fab01e5933
- **52.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1040; reward=0.0; refs: 04538e6078754010bd299d409a11cc4c
- **52.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1044; refs: 215c64cd09a3403c9e1a560020e043a4
- **52.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1044; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 78b4b5b590da49b8b87548852438dee1
- **52.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1044; valid=true; value=0.0; refs: 82d53ec9db8242df8fd92fa8ba4df784
- **52.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 2b594fe5fc614d77b72bc45ae0dfaf85
- **52.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1044; valid=true; value=1.0; refs: c6139a2afa0f41a3829e53dbd5f2b884
- **52.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1044; reason="extraction unavailable or outside expected range"; valid=false; refs: 96afdf818c0c47e49e8e15b0df56df01
- **52.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1044; reward=0.0; refs: 91225f0e4f9c41a1a57a009bc9b72af4
- **52.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1044; reward=0.0; refs: 490d7fb11816496ebdb2d29c01656886
- **52.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1048; refs: 44ad551185b647e188720b66b230abae
- **52.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1048; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 3d77db128f10449ba350dbf54bbca1e1
- **52.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1048; valid=true; value=0.0; refs: 16a5d9b298224c4692e06f70a9f78f6b
- **52.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 1050f554297b44b78235766e74d3c31c
- **52.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1048; valid=true; value=1.0; refs: fd8a6d41a5e5461d90c9ac132433899b
- **52.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1048; reason="extraction unavailable or outside expected range"; valid=false; refs: 42ff380af2834013ba7fe62e955c2ce2
- **52.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1048; reward=0.0; refs: 1ac7e561eec94e4aa88d2a487726b19e
- **52.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1048; reward=0.0; refs: 9cc6fae28b2f4c989104cb50c895c77c
- **52.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1052; refs: 6a95cd0a43af445c96e2a84c8c90e97b
- **52.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1052; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 247842dccb344436850e154b43737a33
- **52.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1052; valid=true; value=0.0; refs: 3ae2b387d5544124a64a94767ee3130f
- **52.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 6b90863e677c4d33967f9354a5c14631
- **52.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1052; valid=true; value=1.0; refs: b76483279ed24cab939856dd18945102
- **52.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1052; reason="extraction unavailable or outside expected range"; valid=false; refs: 8951f19e457f496688918f774ede1955
- **52.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1052; reward=0.0; refs: fd4f0db6400e4476a9371b011762adaf
- **52.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1052; reward=0.0; refs: c145c8bce5d749d8bf03e667c487f51c
- **52.80s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1056; refs: 5713e2e45fce448eb7d9c37edb067eca
- **52.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1056; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 4a7b72508aa7444bb53612939651ac0c
- **53.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1056; valid=true; value=0.0; refs: f2ef045c56f14c89a190c3657164acf5
- **53.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: be503779d8ee47b1a9a9cdf0cfe54551
- **53.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1056; valid=true; value=1.0; refs: a675e81990dd49cf85ba7bf94486d29c
- **53.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1056; reason="extraction unavailable or outside expected range"; valid=false; refs: 4336311e1539430d87ff43bbdd4d9716
- **53.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1056; reward=0.0; refs: c7f6507c26674c43829e1f76e88774c9
- **53.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1056; reward=0.0; refs: 6eee7a773b1a45c8960b2be7741a0088
- **53.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1060; refs: d0f035c935ea45e5a1c7f38ec6340fb4
- **53.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1060; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: 1544a41cf5c9439a99b45af4b7890bc2
- **53.20s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1060; valid=true; value=0.0; refs: f3344645866f4eab87627d8145d68699
- **53.20s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: 641e51949cf04778a180f358fa0f8cb5
- **53.20s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1060; valid=true; value=1.0; refs: 1b098c5c154f443a915653ae126d061f
- **53.20s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1060; reason="extraction unavailable or outside expected range"; valid=false; refs: 839fecb166fc4fcd88bde3fd2b5067d8
- **53.20s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1060; reward=0.0; refs: 864f68ba971e45c790d67ef8161153dd
- **53.20s | G5** reward.objective_event: score; obs=gga-1:blarglike:1060; reward=0.0; refs: 7484797879a64412bc50c8709c2f8126
- **53.20s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1064; refs: c2706e6893cc43c0b810198957a4ca34
- **53.40s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1064; valid=true; value=0.0; refs: 52efc29567d246bda2dacc15a3192eed
- **53.40s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: 4947e3396c63409f8dbcde3df70731ec
- **53.40s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1064; valid=true; value=1.0; refs: f52383fbc90e42f4909976a1d91d07ff
- **53.40s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1064; reason="extraction unavailable or outside expected range"; valid=false; refs: fc9fcf5ea7114b75b7ab032b7f3cf093
- **53.40s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1064; reward=0.0; refs: d282ec27fa854902b6daea5bddd5ba0b
- **53.40s | G5** reward.objective_event: score; obs=gga-1:blarglike:1064; reward=0.0; refs: 91ca98aba77348a5b3c74dd84590f333
- **53.40s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1068; refs: a6a5944bda714b45859986d29c66e354
- **53.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1068; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a755dfc5738c43f9b66f4ba53ce0445e
- **53.60s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1068; valid=true; value=0.0; refs: cd63b37d149a442ea776b5f811911e38
- **53.60s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: d9a7466e1b0e4b568235a314160b449c
- **53.60s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1068; valid=true; value=1.0; refs: 438295dce120485d85c050df52726659
- **53.60s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1068; reason="extraction unavailable or outside expected range"; valid=false; refs: a25e4a5593c14378b45394173912bec4
- **53.60s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1068; reward=0.0; refs: 63cb4da0584c467884547037ed9fbe67
- **53.60s | G5** reward.objective_event: score; obs=gga-1:blarglike:1068; reward=0.0; refs: ec47abcdb34b488a8d00fbc7c36e234d
- **53.60s | G3** G3 inference context validated at 23% utilization; obs=gga-1:blarglike:1072; refs: 5d6e8751b8d045a2ba4b7e47a179b494
- **53.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1072; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: a766fe36f2ad4817b04a9ab74c6e3427
- **53.80s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1072; valid=true; value=0.0; refs: 87fa690d7a9b4124bc5d01fb62b4109e
- **53.80s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: bfd2329fb324468a8ed5b2ae40013c7d
- **53.80s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1072; valid=true; value=1.0; refs: 2cd3765eca8546aebd401dfd60bb567b
- **53.80s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1072; reason="extraction unavailable or outside expected range"; valid=false; refs: 74fd538ea0c24ab09f7dde3cfb2b414c
- **53.80s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1072; reward=0.0; refs: a5973e23d6a6488e9a8271d259c44105
- **53.80s | G5** reward.objective_event: score; obs=gga-1:blarglike:1072; reward=0.0; refs: d2739a9c93bd4da2914452b55da4d891
- **53.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1076; refs: 73e7e9629b114aa78b530236b81e491d
- **53.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1076; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d19f6752ad514e0f8b79289e5bb179c1
- **54.00s | G5** reward.indicator_measurement: battery; obs=gga-1:blarglike:1076; valid=true; value=0.0; refs: 9703456e3eab4aeca2639151d8153dcd
- **54.00s | G5** reward.indicator_measurement: nutrients; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: 5f97692ca3ae42768cd88e8342bb354a
- **54.00s | G5** reward.indicator_measurement: floor; obs=gga-1:blarglike:1076; valid=true; value=1.0; refs: ab731a2f07734201ace2a1481110de88
- **54.00s | G5** reward.indicator_measurement: score; obs=gga-1:blarglike:1076; reason="extraction unavailable or outside expected range"; valid=false; refs: b302aafb5bba43e5a833c58e7f347a62
- **54.00s | G5** reward.objective_event: nutrients; obs=gga-1:blarglike:1076; reward=0.0; refs: b745971ddbca4ee1892955a23669dfe6
- **54.00s | G5** reward.objective_event: score; obs=gga-1:blarglike:1076; reward=0.0; refs: be0dba48ca5a4e70a992d141a71c3b07
- **54.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1080; state="success"; refs: 14cacb842b1547df920438a8188b8a84
- **54.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1080; action={"params": {"duration_ms": 200, "release_inputs": true}, "tool": "wait"}; visual=unclear; refs: c8b13a0b67f84015b998bfb47fb2e7da
- **54.00s | G3** G3 inference context validated at 20% utilization; obs=gga-1:blarglike:1080; refs: 896589dfc3c14425aff2c00511e79928
- **54.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=65 (+64 provisional); obs=gga-1:blarglike:1080; player_identity_confidence=0.0; entities=[]; entity_count=65; refs: bdc4dce89a5d469d83db5aed5285b8fe
- **54.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1084; reason="lifecycle_epoch_or_applicability_changed"; refs: 85d2655cb6d346149b7332379172da69
- **54.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1084; reason="lifecycle_epoch_or_applicability_changed"; refs: 8c1170cea6234707b708cb743a6b531c
- **54.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1084; reason="lifecycle_epoch_or_applicability_changed"; refs: cd7b5b2fcfdc427fb9f9876c73869529
- **54.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1084; reason="lifecycle_epoch_or_applicability_changed"; refs: 71501976f7844c85b1a1d71cb6b3f8fc
- **54.20s | G5** reward.measurement_skipped: battery; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 67aea54020fa4ac9b1fe8440706c7d97
- **54.20s | G5** reward.measurement_skipped: nutrients; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 851548c79fae4b2f8be947d50835b1be
- **54.20s | G5** reward.measurement_skipped: floor; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 53543c8110ce4e20a6937b07a618c4ae
- **54.20s | G5** reward.measurement_skipped: score; obs=gga-1:blarglike:1084; reason="lifecycle_state_not_applicable:success"; refs: 3a2d3ee5a2474c2db6fec5c063b79244
- **54.20s | G2** Lifecycle success; obs=gga-1:blarglike:1084; state="success"; refs: e6fbcd5a4ed94be7bba2a36838b3d468
- **54.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1084; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 29 times through 59.8s; refs: 1bdb5885e09849b4aea7cd0d98f56607, 5700efbb96e549e3ae49a106cc4a1197, d94de4a669244580bdfe33d6b8decbd7, +26 trace refs
- **54.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1084; refs: 286fcf6bdd0c4c218224a9953db99798
- **54.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1084; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 807940360c0444eeb50ddce226cec893
- **54.40s | G5** reward.indicator_measurement: mission_success; obs=gga-1:blarglike:1084; valid=true; value=true; repeated 28 times through 59.8s; refs: ad15834728154eef85ddf4f3173f64a8, 5d3f40ff35144f868110808449a432a8, 6cfaecb2b23243e2804e22c5a3bf40bb, +25 trace refs
- **54.40s | G5** reward.objective_event: mission_success; obs=gga-1:blarglike:1084; reward=1.0; refs: b824c462a55d4611bdf4115d6a012787
- **54.40s | G2** Lifecycle success; obs=gga-1:blarglike:1088; state="success"; refs: 2c9cec4c2e374c2698e695655cb2d812
- **54.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1088; refs: e519b0dfe92643e284b791767af7c58b
- **54.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1088; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 81b833a2cfe94372aaf9908f5a700677
- **54.60s | G2** Lifecycle success; obs=gga-1:blarglike:1092; state="success"; refs: 918d2c603e83474db2abc481b671b70b
- **54.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1092; refs: e914e6011e5f436bb18eb6480c21a018
- **54.80s | G6** Action trial ended: outcome unavailable; obs=gga-1:blarglike:1096; expected_effect="produce the documented effect of ArrowDown"; repeated 7 times through 59.6s; refs: 413806862720417cba12dc0c7b472cce, 1dd9eb540f3b4d738313cb5daf05f8b1, dcd751f9e2a94eb3aefa5c576f8b7c3b, +4 trace refs
- **54.80s | G2** Lifecycle success; obs=gga-1:blarglike:1096; state="success"; refs: 08f070c7ed7247e08735405a8459bc78
- **54.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1096; refs: bef81a3a8f64408aaad4750d3fb306cc
- **55.00s | G2** Lifecycle success; obs=gga-1:blarglike:1100; state="success"; refs: 8a426485ac524737a856c790b005ecc5
- **55.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1100; refs: 58fe9b6628974edc864648fda76160ed
- **55.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1100; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d16f3cb9651c4ce28d444fd491ddcdbf
- **55.20s | G2** Lifecycle success; obs=gga-1:blarglike:1104; state="success"; refs: cfbbd29912be49c3bfa654b75bac1c2f
- **55.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1104; refs: c4b10e40b60740be916ff43c048e7b6d
- **55.40s | G2** Lifecycle success; obs=gga-1:blarglike:1108; state="success"; refs: 3b79ec5c7cec4eaf8f9d390178f2bd13
- **55.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1108; refs: 764b83d1693b4eff86be3a8a834ea9ec
- **55.60s | G2** Lifecycle success; obs=gga-1:blarglike:1112; state="success"; refs: fffa2f2de37c4f20b8cdc2a7f12ca1de
- **55.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1112; refs: 436da95344844b9e8824b24801d3c70f
- **55.80s | G2** Lifecycle success; obs=gga-1:blarglike:1116; state="success"; refs: fff78e17b1434bde8651c26e06e09f27
- **55.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1116; refs: 5e2cfcf2e2f845b1807f1c906f4b5906
- **55.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1116; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 94f6743c282c45e185cd14b79c22a096
- **56.00s | G2** Lifecycle success; obs=gga-1:blarglike:1120; state="success"; refs: 414819aed76946819049edc5cbcd4ba6
- **56.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1120; refs: 7732a4601f91471daba1ffa0619a8d66
- **56.17s | G2** Entity state changed: resource missing; state="missing"; refs: 9ae5b38168af4d0eb926764ff243eaab
- **56.17s | G2** Entity state changed: resource missing; state="missing"; refs: 3f617464c71545cc8f3dfbd8353f107a
- **56.17s | G2** Entity state changed: resource missing; state="missing"; refs: abd979fe905348f4a4db212c932de669
- **56.20s | G2** Lifecycle success; obs=gga-1:blarglike:1124; state="success"; refs: e2f80dbbf4ea45cdab93dd10ecf7bc46
- **56.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1124; refs: 89b23ea78835488993a572737b90903f
- **56.40s | G2** Lifecycle success; obs=gga-1:blarglike:1128; state="success"; refs: 35fda432ccdf4fdab7318bdcfc4948f7
- **56.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1128; refs: 5d6c58014dc84d7194f7e7b04f6e3a75
- **56.60s | G2** Lifecycle success; obs=gga-1:blarglike:1132; state="success"; refs: 2128f77a79b74103ab41b97a26ad6280
- **56.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1132; refs: 64f6fbe8c4174bb086ff125ae0e1f053
- **56.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1132; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 98a58fe2806b4b37be98ffca0d604563
- **56.74s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f1d4761540304bc4977e145d61919d73
- **56.80s | G2** Lifecycle success; obs=gga-1:blarglike:1136; state="success"; refs: ff3df977fc1d4e25b1cc42e088e0adff
- **56.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1136; refs: fec48a90eb334d309378ba5e693f7dc2
- **57.00s | G2** Lifecycle success; obs=gga-1:blarglike:1140; state="success"; refs: acff4fc852eb442891c20479c6018423
- **57.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1140; refs: 4bc3a83977d04efea8d65b27afc8d9d9
- **57.01s | G2** Entity state changed: resource missing; state="missing"; refs: e506aad45ccd48a18451d4391ed3b6b4
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: bfdece20829e4dd59090030178072393
- **57.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1144; refs: d83be3e489af4ac6b0e32f0e4eee3942
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 8a9f017d34f74ce997dbfa8746c6fb29
- **57.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1148; refs: 6259b5443aa74bc4babab330ca94014b
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 244f636f3f7047968c183a0e599adcd3
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; refs: 5cdda06ec3b6413e9237c0848d445d67
- **57.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1152; refs: 6d03973eb9254e07869df026886669cb
- **57.80s | G2** Lifecycle success; obs=gga-1:blarglike:1156; state="success"; refs: 50ea1718a51d4644abebb0ab6a91ef20
- **57.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1156; refs: 10121fefd9d64fd9903ccb6a6826f6f2
- **57.81s | G2** Entity state changed: resource appeared; state="appeared"; refs: 03a19841a2fb45de80b8d0db97e5d9aa
- **58.00s | G2** Lifecycle success; obs=gga-1:blarglike:1160; state="success"; refs: df027e0609df4f379335f837008d7c33
- **58.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1160; refs: 3d3bad91869c4d4894b88d87d14503de
- **58.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1160; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 56a5275dedab4186b3e9e714e0de015a
- **58.09s | G2** Entity state changed: resource missing; state="missing"; refs: 27a73375d6804a8fb440cf024217fe46
- **58.20s | G2** Lifecycle success; obs=gga-1:blarglike:1164; state="success"; refs: ae1102928b0644999cde9c615d1523df
- **58.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1164; refs: 1e628646e0d44d3a8aa64916154a7799
- **58.35s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 5b41975b4c3f41ed84916e74e3a55118
- **58.40s | G2** Lifecycle success; obs=gga-1:blarglike:1168; state="success"; refs: 0331d9cd6de841ccbe51b3fb78c91a37
- **58.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1168; refs: bedeebf0e47344ec914fef0a308381c7
- **58.60s | G2** Lifecycle success; obs=gga-1:blarglike:1172; state="success"; refs: 0e708072604e4c99b0fed28a7e8c9709
- **58.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1172; refs: 4a834a00f70841d7863565d7c72fa5e7
- **58.62s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 184bff1069e74d0887cb6e92015e3c61
- **58.62s | G2** Entity state changed: resource missing; state="missing"; refs: 5b0da7754673415596e1d83bb520cf72
- **58.80s | G2** Lifecycle success; obs=gga-1:blarglike:1176; state="success"; refs: a594b41064e042ebb7338ccb44d6a213
- **58.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1176; refs: 7a6636e6fd6b4595b2ba07f702255bf9
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 4adf3c15e1ca4ce7a2029afece3ac396
- **59.00s | G2** Lifecycle success; obs=gga-1:blarglike:1180; state="success"; refs: c9016c55718a40ccb269909cbdd0914d
- **59.00s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1180; refs: 7a761b1588f54371915ef3bab0aca7be
- **59.16s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: c13b5eb629254722abc4455ae719dfbf
- **59.16s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0b97f9a8ea7940c4b41458222094b3f1
- **59.16s | G2** Entity state changed: resource missing; state="missing"; refs: 47ac523ff70945a4ab522a161b24d20e
- **59.20s | G2** Lifecycle success; obs=gga-1:blarglike:1184; state="success"; refs: 3017bb5d6ef24b3fba88e0db721daaed
- **59.20s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1184; refs: e9c7ce9daafa45b6954a9ca3b40a9677
- **59.40s | G2** Lifecycle success; obs=gga-1:blarglike:1188; state="success"; refs: 2796c40373dc46358b00297be72704fc
- **59.40s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1188; refs: 1789c23bb70642d68158b1aea3063a91
- **59.43s | G2** Entity state changed: resource missing; state="missing"; refs: 3094735278f64d09b0b88d7bb902a6e6
- **59.43s | G2** Entity state changed: resource missing; state="missing"; refs: d4b073824b704b9a92eac90886e46cee
- **59.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1192; behavior="test a discrete control"; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; expected_effect="produce the documented effect of ArrowLeft"; visual=unclear; repeated 2 times through 59.8s; refs: 85e44286b04248ce8014e53cbe868962, 8014b0634781432fa673817cf87d4b30
- **59.60s | G2** Lifecycle success; obs=gga-1:blarglike:1192; state="success"; refs: 1667baa1ebe4448e8471869ba04ed7df
- **59.60s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1192; refs: 5cbe19e4ec5c455dab22a529ed3e739f
- **59.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 14740221eb8641e0b3e87be87785a3e6
- **59.70s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: a40d8317765d4986886413e24e879dd6
- **59.70s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: d4e3bc74a83f45eabb8ba05f6c8b0824
- **59.80s | G2** Lifecycle success; obs=gga-1:blarglike:1196; state="success"; refs: 154256e494d44f6186a65fb3f2bee251
- **59.80s | G3** G3 inference context validated at 19% utilization; obs=gga-1:blarglike:1196; refs: 33dc71a0e1d3487f9db44acd0632b198
- **59.95s | G2** Entity state changed: resource moved; state="moved"; refs: a0e26a08c3cb4a609f4349637cffa6a6
- **59.95s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 008b361b1f07471cb328a621bc8edece
- **59.95s | G2** Entity state changed: resource missing; state="missing"; refs: 3715255b887d40329c672a56054fa2d3
- **60.20s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:920; repeated 8 times through 62.10626944794785s; refs: 7eb48e9982204d79a1efdcf49ff50694, d0569509092a4543978a3394b58fd930, 730fd124f5c14d71a4047700983d813b, +5 trace refs
- **60.48s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0b467073a2834d30a1bcd5231ba1e1b7
- **60.48s | G2** Entity state changed: resource missing; state="missing"; refs: 58c5b109a7304cec8d947314521e6753
- **60.48s | G2** Entity state changed: resource missing; state="missing"; refs: c8a566f1d2af46059ecb9de41bc06911
- **61.03s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e7d036ce16f542689d6c545bb479f94c
- **61.03s | G2** Entity state changed: resource missing; state="missing"; refs: c113b97cd3c74be98d4454a746ff7132
- **61.30s | G2** Entity state changed: resource missing; state="missing"; refs: 7eb58ead5e7f492d8aacec7f702d6ab7
- **61.58s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 0583d183aa4d463cac47d4ca8e508293
- **61.58s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 637e40fa558b492a8bb7f726437b9e6c
- **61.85s | G2** Entity state changed: resource missing; state="missing"; refs: f1386296a19442d398dfe74c7fa92c61
- **61.85s | G2** Entity state changed: resource missing; state="missing"; refs: 0400026899404bc7a9dd17495e4513f1
- **62.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f8bf01d5adf44991b97e8957728547f8
- **62.40s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 7dce10e6a70a4252971601fbba0ec3c2
- **62.68s | G2** Entity state changed: resource moved; state="moved"; refs: dc80d93d4923416789dc7dfcb74a9683
- **62.68s | G2** Entity state changed: resource missing; state="missing"; refs: b6921dfe1ecc4ceb8052266e2457d50c
- **62.95s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 20b3d138068c4273a0a7dc55ee56516c
- **62.95s | G2** Entity state changed: resource moved; state="moved"; refs: ca111525450046cf93c546ce1c2daa2f
- **63.48s | G3** Tactical recommendation selected; obs=gga-1:blarglike:968; changed_cpu_decision=false; visual=unclear; refs: b260ffed718647eba501771c25640c04
- **63.49s | G2** Entity state changed: resource missing; state="missing"; refs: 4b4cf07dc85e4e61bd156ad3a07f70a8
- **63.49s | G2** Entity state changed: resource missing; state="missing"; refs: 03b2af9f3f3c4e07bff63c23295a07d2
- **63.76s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 57df9b3c2ca941289d063c3066d743fe
- **63.76s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 934ff8773cb54833957f2cfba4388ea1
- **64.03s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 725bd08a2b5d49e3847d65374c0f6508
- **64.03s | G2** Entity state changed: resource missing; state="missing"; refs: 9d86bf2ec9ee46ae904175183e9482d6
- **64.03s | G2** Entity state changed: resource missing; state="missing"; refs: 3d882bfb748e4645bfa0fd910749c012
- **64.58s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: e3246bd00d364b3fa1a33203f579478f
- **65.12s | G2** Entity state changed: resource moved; state="moved"; refs: 7fcb6c690de04c7987bae37a05a23f02
- **65.12s | G2** Entity state changed: resource missing; state="missing"; refs: 2c9f72d1fe6046da8fbbdd26b415053e
- **65.38s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: f6c49636685f400db9a50169d6610ce1
- **65.38s | G2** Entity state changed: resource moved; state="moved"; repeated 2 times through 66.25087478791829s; refs: 6ba137fe91d5466bb84170382148860e, 26f37c1c2a43486f970c39ab9cd42f99
- **66.25s | G2** Entity state changed: resource moved; state="moved"; refs: 447235e8cc7b434c88951a22e8086070
- **66.80s | G2** Entity state changed: resource moved; state="moved"; refs: 5ef29bd172d94cb8a74ae2b70e8f7e35
- **66.80s | G2** Entity state changed: resource missing; state="missing"; refs: 36a17d7e16f6446fb8722182340002bc
- **67.08s | G2** Entity state changed: resource missing; state="missing"; refs: 0483d79d75cb45af9293ef229cea687a
- **67.65s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 1a093ff963004ebcacc0291c84125aa4
- **67.94s | G2** Entity state changed: resource appeared; state="appeared"; refs: e61fac5d1a164d6b9c9ecf1874ba7483
- **68.50s | G2** Entity state changed: resource moved; state="moved"; refs: cd50afca22404007bb13e0fa7818690d
- **68.50s | G2** Entity state changed: resource missing; state="missing"; refs: 5ec28de809e54c50b7193bd7615c9338
- **69.66s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 6ab4330cb19a4e5794c004708fc21bac
- **69.66s | G2** Entity state changed: resource missing; state="missing"; refs: 474e9122245f426b8657e841ca1576fd
- **71.04s | G2** Entity state changed: resource reacquired; state="reacquired"; refs: 593170cde3c247fbafdf1b4625cefd6c
- **71.04s | G2** Entity state changed: resource missing; state="missing"; refs: 11f8563296bc4d2597a3e6fd72db59b2
- **80.05s | G4** Inputs released during interruption; refs: b380f342ac304e279fedffd67fea4d7b

## LLM visual decision assessments (sampled)

These bounded semantic reviews are not included in deterministic component totals. Visual appropriateness is judged from the actual pre-action and post-action pair when retained; causal outcome remains separate, and score-only changes cannot establish causality.

| Game | Component | Sampled | Effective | Ineffective | Erroneous | Inconclusive |
|---|---|---:|---:|---:|---:|---:|
| blarglike | cpu | 3 | 0 | 1 | 2 | 0 |

### Evidence-cited assessments

| Game | Component | Visual appropriateness | Outcome | Confidence | Causal status | Decision / observation | Visual evidence basis | Evidence and screenshots |
|---|---|---|---|---:|---|---|---|---|
| blarglike | cpu | appropriate | ineffective | 0.82 | associated | `059771154ddc4b46ab83cccdb00fea27` / `gga-1:blarglike:168` | The pre-action frame shows an apparently open corridor below the player; ArrowDown points into that corridor. The post-action frame shows no visible player displacement. This judges the choice from the visible scene, not from execution status. | cpu.dynamic_candidate_evaluation:9ce5193d49754d49924cba6a1ca3c9a1, cpu.action_selection:059771154ddc4b46ab83cccdb00fea27, learning.action_trial:ccc6c0c08a1f4505930b0aa47e55ac7d, observation IDs gga-1:blarglike:168 and gga-1:blarglike:172, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000168.jpg, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000172.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.93 | associated | `cd98182bea88462c81a3abafb434935f` / `gga-1:blarglike:392` | The player is immediately beside the right wall and the visible message reports a wall collision. ArrowRight points into that wall; the player remains in place in the post-action frame. | cpu.dynamic_candidate_evaluation:3710d7e3f507448ab517396fd2df26ab, cpu.action_selection:cd98182bea88462c81a3abafb434935f, observation IDs gga-1:blarglike:392 and gga-1:blarglike:396, paired execution ID e4ca26b635764bc1be0e2fd568f1f8a2, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000392.jpg, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000396.jpg |
| blarglike | cpu | inappropriate | erroneous | 0.92 | associated | `be33b0f479174fff8ec6c2550834fad8` / `gga-1:blarglike:400` | The pre-action frame shows the player adjacent to the right wall and displays the wall-collision message. ArrowRight directs into the wall; the post-action frame shows no visible change in player position. | cpu.dynamic_candidate_evaluation:e9d2fdf5c53c46569b7c92d4160118d6, cpu.action_selection:be33b0f479174fff8ec6c2550834fad8, observation IDs gga-1:blarglike:400 and gga-1:blarglike:404, paired execution ID 90a00d87cb31426dad7549b9cb47b930c, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000400.jpg, data/experiments/V10.2.30/20261208_1938/episodes/20261208_1938_r01_01_blarglike_blarglike/screenshots/frame-000000404.jpg |

## Original 100-check coverage

100 requirements reviewed; 33 mapped to a registered deterministic check. Covered: 14; Missing evidence: 3; Not applicable: 5; Partial: 11; Unimplemented: 67. Per-requirement mapping and evidence remain in `analysis.json` under `original_checklist_coverage`.

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 6, "failed": 0, "incomplete": 0, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 0, "timed_out": 0}

Classification freshness: `current`; classification duration: `136.758s`; investigation duration this resume: `0.0s`; cumulative investigation duration: `0.0s`; per-issue limit: `200s`; new calls: `0`; recorded calls: `0`; reused results: `0`; remaining budget: `343.183s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V887-01 | deferred | None | N/A | N/A |  |
| V10-IDENTITY-01 | deferred | None | N/A | N/A |  |
| V10-TEMPORAL-01 | deferred | None | N/A | N/A |  |
| V10-BEHAVIOR-01 | deferred | None | N/A | N/A |  |
| V10-TACTICAL-01 | deferred | None | N/A | N/A |  |
| V887-03 | deferred | None | N/A | N/A |  |

Codex reported 6 distinct issues and 0 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


