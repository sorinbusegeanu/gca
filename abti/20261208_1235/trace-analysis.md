# Trace Analysis

## Deterministic checks

Large repeated samples are summarized here; complete values remain in `analysis.json`. Event IDs link back to the authoritative episode trace.

### B-01 — Benchmark configuration correctness: PASS
Expected: Run matches its version profile and records a valid actual duration; non-default durations require an explicit recorded override.
Observed: Configuration matches the declared profile and records its actual duration.
Value: `{"agent": "hybrid", "benchmark_version": "V10.2.21", "duration_override_s": 60.0, "duration_s_per_game": 60.0, "games": {"count": 1, "samples": ["blarglike"]}, "headless": true, "model": "gpt-6-luna", "reasoning_effort": "medium", "runs": 1, "seed": 67}`

### S-01 — Spatial model latency and provenance: PASS
Expected: V10 spatial updates remain below the decision budget and cite agent-visible sources.
Observed: Spatial update timing and public-observation provenance were checked; this does not establish visual accuracy.
Value: `{"decision_budget_ms": 200, "evaluator_data_excluded": true, "processing_p95_ms": 33.423869987018406, "source_observations_complete": true, "updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `29faad4fbc444f47b51aa2bcdfa2ba1d` at `0.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9a5c52e9790e40778f75e7746337d856` at `0.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bfda2838c60b4a9db93cf8eab8e14e8b` at `0.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `be7e511237e04a6bb7eaeb2851798bad` at `1.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `5893cb72e6fb4a6ba64cdc5a8065c15b` at `1.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `56c94377e77d460c81def6faff414b85` at `1.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fa1eaa86456a4285b14734eb57bb0b09` at `1.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `0bcf0731b8484480bcb9879c0651b1e4` at `1.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `f6c9b239f55a4132ae11c53fcde5bc70` at `2.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c4456e87a56a4dea8bf46d84bfca6f1e` at `2.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `fc594b86e195490f8a63d5b1eef4f7dc` at `2.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `37f4d7875baa40eda73437ce16aaccc8` at `2.6s`.

### S-02 — Input-grounded player identity evidence: PASS
Expected: Player identities are supported by repeated confirmed input-to-motion correlations; runtime telemetry does not substitute for annotated accuracy fixtures.
Observed: Repeated input-to-motion evidence supports a runtime player identity; check annotated fixtures for accuracy.
Value: `{"accuracy_requires_annotated_fixtures": true, "confirmed_identity_observations": 2, "physical_input_events": 272, "spatial_updates": 297}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `ece808b3cb0e4ef0bfa0267f4976eb20` at `3.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7f46d7d8717642b7af23b3010598aa28` at `3.2s`.

### B-02 — Benchmark completion and game coverage: PASS
Expected: All four official games completed and have evaluator scores.
Observed: Completed/scored configured episodes: 1/1 across 1/1 repetitions.
Value: `{"configured_games": {"count": 1, "samples": ["blarglike"]}, "configured_runs": 1, "coverage_complete": true, "missing_runs": 0, "observed_runs": 1, "per_run_coverage": {"count": 1, "samples": [{"covered": 1, "expected": 1, "missing": {"count": 0, "samples": []}, "run_id": "20261208_1235_r01"}]}}`

### B-03 — Score calculation correctness: PASS
Expected: Normalized scores and the unweighted aggregate match the official calculation.
Observed: Scores and official unweighted aggregate are consistent.
Value: `{"aggregate": 0.0, "errors": {"count": 0, "samples": []}, "expected_aggregate": 0.0, "runs": 1, "validated_runs": 1}`

### B-04 — Reference benchmark compatibility: PASS
Expected: Comparisons identify protocol-compatible references.
Observed: Selected references are correctly marked compatible or contextual.
Value: `{"count": 2, "samples": [{"classification": "controlled_comparison", "compatible": true, "reference": "V10.2.20"}, {"classification": "historical_context", "compatible": false, "reference": "V10.2"}]}`

### T-01 — Trace schema integrity: PASS
Expected: Trace events are valid JSON objects with required fields.
Observed: All loaded trace events satisfy the basic schema.
Value: `{"event_count": 4864, "malformed_lines": {"count": 0, "samples": []}}`

### T-02 — Trace event uniqueness and sequence integrity: PASS
Expected: Event IDs are unique and sequence numbers increase.
Observed: Event identities and sequence order are valid.
Value: `{"identity_errors": 0, "sequence_errors": 0}`

### T-03 — Trace persistence errors and dropped events: PASS
Expected: Trace writers report no drops or persistence errors.
Observed: Trace writer reported clean shutdown and no drops.
Value: `{"failure_count": 0, "incomplete_count": 0, "metrics": {"count": 1, "samples": [{"agent_metrics": {"inference_errors": {"count": 0, "samples": []}, "inference_latency_s": {"count": 3, "samples": [16.874637929024175, 19.928134500980377, 5.882609896012582]}, "macro_acceptance_attempts": 1, "macro_compilation_attempts": 1, "macro_compilation_successes": 0, "macro_execution_failures": 0, "macro_horizon_completions": 0, "macro_parse_failures": 0, "macro_scene_invalidations": 1, "macro_typed_compilation_successes": 1, "macro_validation_attempts": 1, "macro_validation_successes": 1, "macros_accepted": 0, "macros_completed": 0, "macros_expired": 0, "macros_generated": 1, "macros_interrupted": 0, "macros_rejected": 1, "model_calls": 4, "rejection_reasons": {"expired": 1, "macro_applicability_conditions_failed": 1, "macro_scene_or_episode_invalid": 1}, "tactical_memory_effect_updates": 0, "tactical_memory_mechanic_updates": 0, "tactical_memory_summary": {}, "tokens": {"completion_tokens": 1946, "prompt_tokens": 68125, "total_tokens": 70071}}, "bytes_written": 15901241, "dropped": 0, "dropped_essential": 0, "events": 4802, "finalized": true, "flush_complete": true, "flush_duration_s": 0.0001805700594559312, "instrumentation_overhead_s": 0.7068060281453654, "persistence_status": "complete", "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1430712640285492, "total_instrumentation_overhead_s": 0.7068060281453654, "trace_bytes": 15901241, "trace_writer": {"bytes_written": 15901241, "dropped": 0, "dropped_essential": 0, "events": 4802, "flush_complete": true, "flush_duration_s": 0.0001805700594559312, "instrumentation_overhead_s": 0.7068060281453654, "producer_overhead_s": 0.0, "queue_capacity": 4096, "queue_occupancy": 0, "queue_peak": 11, "saturation": 0, "serialization_s": 0.1430712640285492, "total_instrumentation_overhead_s": 0.7068060281453654, "trace_bytes": 15901241, "write_errors": 0, "writer_busy_s": 0.5040251784957945, "writer_terminated": true, "written": 4802}, "write_errors": 0, "writer_busy_s": 0.5040251784957945, "writer_terminated": true, "written": 4802}]}}`

### T-06 — Required trace artifact availability: PASS
Expected: Each episode retains its authoritative trace and final runtime metrics artifact.
Observed: Episode trace and final runtime artifact reads completed.
Value: `{"errors": {"count": 0, "samples": []}, "missing": {"count": 0, "samples": []}}`

### R-01 — Screenshot capture latency: PASS
Expected: Capture latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.076048, "p95_s": 0.0863, "threshold_s": 0.5}`

### R-02 — Decision latency: PASS
Expected: Decision latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 298, "mean_s": 0.013595164069458968, "p95_s": 0.0169177659554407, "threshold_s": 2.0}`

### R-03 — Observation-to-action latency: PASS
Expected: Observation-to-action latency stays within the configured threshold.
Observed: Measured latency is within threshold.
Value: `{"count": 299, "mean_s": 0.10936, "p95_s": 0.1237, "threshold_s": 2.0}`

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
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `6fccf7ebc4a74b75a94d460084a38cd3` at `79.59389833500609s`.

### T-04 — Tactical recommendation age and processing stages: FAIL
Expected: Tactical recommendations are fresh at arbitration and retain unique stage timing samples.
Observed: Capture-to-arbitration p95 is 1.3719223480438814 s; successful requests 3/30; stage samples 64.
Value: `{"recommendation_age_s": {"count": 1, "mean": 1.3719223480438814, "p95": 1.3719223480438814}, "stage_latency_s": {"capture_to_arbitration_s": {"count": 1, "mean": 1.3719223480438814, "p95": 1.3719223480438814}, "inference_s": {"count": 3, "mean": 1.3160315630569432, "p95": 1.331970944069326}, "preprocessing_s": {"count": 30, "mean": 0.024360815614151456, "p95": 0.03411440702620894}, "queue_s": {"count": 30, "mean": 0.03885586176766083, "p95": 0.04655912704765797}}, "submitted": 30, "successful": 3}`

### T-05 — Tactical decision influence and outcome evidence: WARNING
Expected: Agreement is distinct from changed decisions, dispatched actions and attributed outcomes.
Observed: Reports recommendation agreement, changed selections, physical dispatch and attributed outcome separately.
Value: `{"abstention_reasons": {}, "changed_cpu_decision": 0, "cpu_agreement": 0, "dispatched": 2, "outcomes": 0, "outcomes_by_class": {"negative": 0, "neutral": 0, "positive": 0, "unknown": 0}, "recommendations": 1, "selected": 1, "visual_view_counts": {}}`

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
Value: `{"deadline_comparisons": 3, "games": {"blarglike": {"count": 3, "median_s": 16.874638, "p95_s": 19.928135}}, "outliers": 0, "threshold_s": null}`

### F2-01 — Screenshot availability and integrity: INSUFFICIENT_EVIDENCE
Expected: Referenced observation screenshots exist and decode.
Observed: Decoded screenshot references still retained at episode completion; explicit evictions are expected.
Value: `{"failed_references": {"count": 0, "samples": []}, "inspected": 0, "intentionally_evicted": 0, "missing_or_invalid": 0}`

### F1-01 — Primary objective initialization: PASS
Expected: Each episode using structured objectives commits a primary objective.
Observed: Checked for a nonempty committed primary objective in each recorded episode.
Value: `{"episodes_with_decisions": 1, "first_recorded_s_by_episode": {"gga-1:blarglike": 17.339951740927063}}`

### E-01 — Lifecycle uncertainty: PASS
Expected: The fraction of observed lifecycle time in uncertain or unknown states stays below the configured limit.
Observed: No lifecycle uncertainty branch exceeded configured threshold (0.500).
Value: `{"blarglike": {"fraction": 0.2390572390572389, "lifecycle_s": 59.4, "observed_s": 14.19999999999999}}`

### E-02 — Recovery exhaustion: PASS
Expected: The fraction of observed lifecycle time spent exhausted stays below the configured limit.
Observed: No recovery exhaustion branch exceeded configured thresholds (duration <= 0.250; success >= 0.200 after 3 attempts).
Value: `{"blarglike": {"exhaustion_duration_warning": false, "fraction": 0.0, "lifecycle_s": 59.4, "observed_s": 0, "program_success_warning": false}}`

### E-03 — Rejection attribution: WARNING
Expected: Recognized rejection cue onsets are attributed to actual actions when evidence supports it.
Observed: Cue onset outcomes with confirmed attribution or explicit unattributed evidence.
Value: `{"attributed": 0, "covered": 1, "cues": 13, "unattributed": 1, "unattributed_fraction": 1.0}`

### E-04 — Objective initialization latency: PASS
Expected: Primary objectives are committed within the configured time.
Observed: First committed objective per episode, threshold 60.0 seconds.
Value: `{"gga-1:blarglike": 17.339951740927063}`

### E-05 — Strategic initialization latency: WARNING
Expected: A provisional objective precedes the first decision; objective reasoning starts within 2s, validated objectives within 15s, and actionable guidance within 20s of the first informative observation.
Observed: Per-episode objective scheduling, request preparation, inference, validation and commit stages; outcomes distinguish missing, failed, rejected, incomplete and late initialization.
Value: `{"episodes": {"20261208_1235_r01_01_blarglike_blarglike": {"actionable_guidance_delay_s": 17.06866646290291, "first_observation_id": "gga-1:blarglike:8", "initialization_outcome": "late", "objective_request_delay_s": 0.01379182399250567, "provisional_before_first_decision": true, "request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "stage_timings_s": {"commit_s": 0.1780316160293296, "eligible_wait_s": 0.0014271429972723126, "inference_s": 16.874638, "request_preparation_s": 0.00026221293956041336, "route_to_request_created_s": 0.0006744270212948322, "scheduling_s": 0.012418052065186203, "validation_s": 0.000636475975625217}, "validated_objective_delay_s": 17.067051498102956}}, "targets_s": {"guidance": 20.0, "objective": 15.0, "request": 2.0}}`
Evidence: `episodes/20261208_1235_r01_01_blarglike_blarglike/trace.jsonl` event `0050b1af27c0489b942eee128f858a02` at `Nones`.

### E-06 — Strategic intervention effectiveness: WARNING
Expected: Applicable strategic guidance is followed by agent-visible objective progress within the configured observation window; report association, not causation.
Observed: Applicable strategic guidance followed by attributable beneficial objective reward within the window.
Value: `{"applicable_guidance_events": 50, "association_rate": 0.0, "associations": {"count": 32, "samples": [{"episode_id": "20261208_1235_r01_01_blarglike_blarglike", "guidance_event_id": "abf1c18aedc7464abf8371f300a303b5", "guidance_request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1235_r01_01_blarglike_blarglike", "guidance_event_id": "aa37d174271b4b73abac89017022c3e7", "guidance_request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1235_r01_01_blarglike_blarglike", "guidance_event_id": "7f046a550df74b818a1c016d12fbf29f", "guidance_request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1235_r01_01_blarglike_blarglike", "guidance_event_id": "44b5e06363dc4599b3864e14b3df862a", "guidance_request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "objective_progress_events": {"count": 0, "samples": []}}, {"episode_id": "20261208_1235_r01_01_blarglike_blarglike", "guidance_event_id": "906fe676941b4dfe8af108686ab546ef", "guidance_request_id": "b16e08f6156f45a1b53a361ea4f59fc1", "objective_progress_events": {"count": 0, "samples": []}}]}, "guidance_followed_by_attributed_progress": 0, "horizon_s": 20.0, "interpretation": "temporal association only; no causal claim"}`
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `abf1c18aedc7464abf8371f300a303b5` at `13.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `aa37d174271b4b73abac89017022c3e7` at `13.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `7f046a550df74b818a1c016d12fbf29f` at `13.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `44b5e06363dc4599b3864e14b3df862a` at `13.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `906fe676941b4dfe8af108686ab546ef` at `14.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `4749f44a925a4b1c8b9fe6c06d4e35e0` at `14.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `9dc4adda7729430d9083e1ac8d43a79b` at `14.4s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `bb4185df4ef047bead33a33087ee5c2e` at `14.6s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `e9799a4b9c9a4e13a56d22dd6aba156a` at `14.8s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `982f7a3148454b9a928a02f77e7991af` at `15.0s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `28cff7e43a81472cabd72bfffa71afa6` at `15.2s`.
Evidence: `episodes/gga-1:blarglike/trace.jsonl` event `c0b996d9ad7c4556a195d25a45e58c8b` at `15.4s`.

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
Value: `{"context_reuses": 0, "events": 333, "malformed": 0, "scene_transitions": 0, "trial_events": 333}`

# Component Contribution and Decision Effectiveness

Effectiveness is attributed only when an action trial or objective reward is linked to the decision. Score changes alone do not establish causality. Rejected recommendations are assessed even without execution: protocol-invalid or explicitly stale/inapplicable recommendations can be erroneous, while ordinary arbitration rejection without an outcome remains inconclusive.

## Aggregate component statistics

| Component | Invocations | /min | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Independently assessed rejects | High-confidence assessments | Influenced / changed | Actions executed | Execution mean / p95 (s) | Objective rewards | Effective / ineffective / erroneous / inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| CPU | 298 | 224.64 | 0.008695801872378778 / 0.011150366975925863 | 298 / 0 | 268 / 30 | 0 | 0 | 268 / 0 | 272 | 0.2337271607320872 / 0.25143046502489597 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 298 (100.0%) |
| Tactical LLM | 31 | 23.369 | 2.2907817158615216 / 2.516096952953376 | 3 / 27 | 1 / 0 | 0 | 0 | 0 / 0 | 2 | 0.23943249648436904 / 0.24319868499878794 | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 1 (100.0%) |
| Strategic LLM | 4 | 3.015 | 14.228461000000001 / 19.928135 | 3 / 0 | 1 / 0 | 0 | 0 | 1 / 1 | 0 | None / None | 0 | 0 (0.0%) / 0 (0.0%) / 0 (0.0%) / 4 (100.0%) |

Physical execution owners (from confirmed action feedback): {"cpu": 272}.

## blarglike

| Component | Invocations | Latency mean / p95 (s) | Valid / invalid | Accepted / rejected | Influenced / changed | Executed | Effective | Ineffective | Erroneous | Inconclusive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CPU | 298 | 0.008695801872378778 / 0.011150366975925863 | 298 / 0 | 268 / 30 | 268 / 0 | 272 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 298 (100.0%) |
| Tactical LLM | 31 | 2.2907817158615216 / 2.516096952953376 | 3 / 27 | 1 / 0 | 0 / 0 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| Strategic LLM | 4 | 14.228461000000001 / 19.928135 | 3 / 0 | 1 / 0 | 1 / 1 | 0 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 4 (100.0%) |

### Assessment coverage and inconclusive reasons

Coverage counts trace-linked decisions with an effective, ineffective or erroneous assessment; inconclusive decisions remain in the denominator.

| Component | Assessed / total | Coverage | Inconclusive reasons |
|---|---:|---:|---|
| CPU | 0/298 | 0.0% | no attributable action-effect or objective-progress evidence (298) |
| Tactical LLM | 0/1 | 0.0% | no attributable action-effect or objective-progress evidence (1) |
| Strategic LLM | 0/4 | 0.0% | no accepted, applicable guidance influence record (3); valid guidance was accepted/influential but no attributed action outcome is available (1) |

### 30-second timeline

| Interval (s) | Decisions | Tactical / strategic requests | Input dispatches | Completed actions | Evaluator score Δ | Objective progress events |
|---:|---:|---:|---:|---:|---:|---:|
| 0.0–30.0 | 148 | 16 / 1 | 132 | 132 | 0.0 | 0 |
| 30.0–60.0 | 150 | 15 / 2 | 140 | 140 | 1.0 | 0 |
| 60.0–79.59413032094017 | 0 | 0 / 0 | 0 | 0 | 0.0 | 0 |

### Evaluator score progression

| Time (s) | Current score | Best score | Normalized score | Δ current | Trace event |
|---:|---:|---:|---:|---:|---|
| 0.2 | 0 | 0 | 0.0 | None | `aca41e802f6649159ae570caea8d9b9d` |
| 1.2 | 0 | 0 | 0.0 | 0 | `02704dd2ca754046aee98ca0aee30f77` |
| 2.2 | 1 | 1 | 0.0 | 1 | `f97ba880edaa4d5f8663f7fc2dee9410` |
| 3.2 | 1 | 1 | 0.0 | 0 | `fc85234d10734178a09d8ab3d1498f3a` |
| 4.2 | 1 | 1 | 0.0 | 0 | `36915b6e546f45218b58506c6ac28c66` |
| 5.2 | 1 | 1 | 0.0 | 0 | `33e6cccd1b6a413487e914f664ef49ee` |
| 6.2 | 1 | 1 | 0.0 | 0 | `2b3456b0983b4b5296e7ee5133476cea` |
| 7.2 | 1 | 1 | 0.0 | 0 | `30c28247443643f892a5f87c531129db` |
| 8.2 | 1 | 1 | 0.0 | 0 | `82222af46d8747b88f0897f153a0f228` |
| 9.2 | 1 | 1 | 0.0 | 0 | `cb5001b4b2164b34a14a91bf271a070f` |
| 10.2 | 1 | 1 | 0.0 | 0 | `e2de8461b7224d3eb2d9e91f55adf5fa` |
| 11.2 | 1 | 1 | 0.0 | 0 | `e456206674d54289938f746261bd178b` |
| 12.2 | 1 | 1 | 0.0 | 0 | `ef2487431fa4424faab06a3db57f4594` |
| 13.2 | 1 | 1 | 0.0 | 0 | `739b5bf8ccac4fce97591b5dedd413a8` |
| 14.2 | 1 | 1 | 0.0 | 0 | `9881d861b4f54f3b92107d3523995e0e` |
| 15.2 | 0 | 1 | 0.0 | -1 | `3465fbf9431142b3832a78304b7bd7b2` |
| 16.2 | 1 | 1 | 0.0 | 1 | `cdf082bcb0bf424ebf4095c7c3e938ca` |
| 17.2 | 1 | 1 | 0.0 | 0 | `57bc74d7d4f645adbda4bf45230a20d8` |
| 18.2 | 1 | 1 | 0.0 | 0 | `93e5935cdc364c5ebd3b364d1ea90e1d` |
| 19.2 | 1 | 1 | 0.0 | 0 | `22fafb97240e407d9629d7ff63532c58` |
| 20.2 | 1 | 1 | 0.0 | 0 | `bb7078c6a023422dbb6ece8a7d8372fe` |
| 21.2 | 1 | 1 | 0.0 | 0 | `8ed2133c428d4dd987d2530cd47f78f5` |
| 22.2 | 1 | 1 | 0.0 | 0 | `7d8ae9ff86734156a72c4c365c7d6582` |
| 23.2 | 1 | 1 | 0.0 | 0 | `cc8a8f9d6ae24ba39ffaf732867eacfd` |
| 24.2 | 1 | 1 | 0.0 | 0 | `ba861b501258499db390c86c44927770` |
| 25.2 | 1 | 1 | 0.0 | 0 | `2859c985f5e449418367fe2c2af4075c` |
| 26.2 | 1 | 1 | 0.0 | 0 | `5445e29f804a4cb0bfc9a35106cb96e9` |
| 27.2 | 1 | 1 | 0.0 | 0 | `e073f547d91149c39d01b7932f7f8f0f` |
| 28.2 | 1 | 1 | 0.0 | 0 | `424720c73948465e9b111bdae31086d9` |
| 29.2 | 0 | 1 | 0.0 | -1 | `b97b1c04a8514c3392167240214a176d` |
| 30.2 | 1 | 1 | 0.0 | 1 | `9bcff6295cfb409796ec706bcc9e57ef` |
| 31.2 | 1 | 1 | 0.0 | 0 | `5eebf78f721e4062b13ae3557fd25e2a` |
| 32.2 | 1 | 1 | 0.0 | 0 | `d34a3b3659154cee8e40ded503790c3e` |
| 33.2 | 1 | 1 | 0.0 | 0 | `44670e5b719e495181e70c9f7a9a744a` |
| 34.2 | 1 | 1 | 0.0 | 0 | `5c987f3995d74b109b234f7f6e7de5c5` |
| 35.2 | 1 | 1 | 0.0 | 0 | `24436d896fb64edea4297cd027a0839b` |
| 36.2 | 1 | 1 | 0.0 | 0 | `b93947b0af9b4e48b023904d51ed737b` |
| 37.2 | 1 | 1 | 0.0 | 0 | `19e5d79759754a12a9b85a6b366f1732` |
| 38.2 | 1 | 1 | 0.0 | 0 | `f7aeca84659d4a1daf5c30ee28db784c` |
| 39.2 | 1 | 1 | 0.0 | 0 | `4c4ef8f9be104b2783d9259f52766e12` |
| 40.2 | 1 | 1 | 0.0 | 0 | `8655ca5caf7a49b3a99bf0f6b5810ff9` |
| 41.2 | 1 | 1 | 0.0 | 0 | `3107dba0c5594cd1ad7ae889556cf6d8` |
| 42.2 | 1 | 1 | 0.0 | 0 | `83f9a020f9614900a9fc3261e4f5d4a4` |
| 43.2 | 0 | 1 | 0.0 | -1 | `af748e3b2ef140be899ac8be6aad3103` |
| 44.2 | 1 | 1 | 0.0 | 1 | `db280187c5184f9b8da391f415b14a47` |
| 45.2 | 1 | 1 | 0.0 | 0 | `d2dde73c29084e04b093d3bb9ed60cdc` |
| 46.2 | 1 | 1 | 0.0 | 0 | `650cbf494f0143b9bdd7ad52b26f3323` |
| 47.2 | 1 | 1 | 0.0 | 0 | `4750e8fb6804471e97f4a86109dfc858` |
| 48.2 | 1 | 1 | 0.0 | 0 | `0b4a261cf2bc4dc9a7fb902d103cdeaf` |
| 49.2 | 1 | 1 | 0.0 | 0 | `76abdd64ef564112b442430cd5616037` |
| 50.2 | 1 | 1 | 0.0 | 0 | `367522765b404a6f8be86ccf87cbf590` |
| 51.2 | 1 | 1 | 0.0 | 0 | `4bffb5a71dab4825b387ad06a84ad692` |
| 52.2 | 1 | 1 | 0.0 | 0 | `591013daba2e4168867385ccb719f3ad` |
| 53.2 | 1 | 1 | 0.0 | 0 | `d285f04749ac47e68e61836948939a9e` |
| 54.2 | 1 | 1 | 0.0 | 0 | `57624c102d374396be61a687d39872aa` |
| 55.2 | 1 | 1 | 0.0 | 0 | `4ffd06ed01f5478389cf30448d038ad2` |
| 56.2 | 1 | 1 | 0.0 | 0 | `141bb6807e7941518b18219af2cc8f31` |
| 57.2 | 0 | 1 | 0.0 | -1 | `b979267d1a004bb3a666350e8ea58240` |
| 58.2 | 0 | 1 | 0.0 | 0 | `b378fe65abf04dabb95526e2395ce69d` |
| 59.2 | 1 | 1 | 0.0 | 1 | `7c237732b192485099705a36b40be760` |
| 60.0 | 1 | 1 | 0.0 | 0 | `d515fa5279ff4cca8398676a7e564d75` |

### Representative erroneous and ineffective decisions

No trace-linked erroneous or ineffective decision was established.

### Action-sequence assessment

| Outcome | Classification | Confidence | Trials / candidates | Evidence |
|---|---|---:|---|---|
| repeated_stagnation | ineffective | 0.9 | 3dd98463ba5946b495ef43530689b4d0, 074a172fc15647c7a219a8bc9906181e, 068e314f40c04eb7ad33f3393c7db999, 36cfc89017734846bb49b652f929febb, be173aebfec8474bb2e5b242005575c6 / action:0d44223ff9a2d01f, action:2ddac5e22c8f2383 | 9959cddf2d2e482ca12b0be882305b68, 8e8aa08423b143cc955a124022b1bc72, 0be7c1a9f0d44771866e54d5685e0aa8, 1e84b970f6f64ae49b890f596431c19e, bb5da668d58242cb8fb817f63bd1e6ee, 75f1090e16e14166909b3a9205fe55fd, 763bfd50a20f4d639f3abd194c43fdc3, bc7cda2d0c33431b8be517e9d228cbb7, 914deb9d56804a6e8c1892bcdd6ddd91 |
| repeated_stagnation | ineffective | 0.9 | 6d06f558898b47e68d2e42c32c4b9517, bf6ac6b9c42e49969ed1886558f4fbdd, f94d24f3ef2046ebb38601710ecf0cce, 49703b59e6b24bcaa8677dc0a53e1918, 84610a192d34485297a80c141759dbe6 / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | 2973ad40123c409d9aa195c87b9ca87c, de222e6eec984519915377ebeeebc1a5, 49bae4c672ec4b42a5d1ba1910d04bd7, 7c7dc1be7b6b49489d6119b7099c6cd2, cca0c653081a4109b496a890369871f4, 53760e515df241fca123cc49562bbe0c, 912c9dd912e440b39c05697bb09d337c, 32f2ed163c48419f810dd80676a1ea84, d0d64be056684f4c839ace43f737f8e8 |
| repeated_stagnation | ineffective | 0.9 | 6d06f558898b47e68d2e42c32c4b9517, bf6ac6b9c42e49969ed1886558f4fbdd, f94d24f3ef2046ebb38601710ecf0cce, 49703b59e6b24bcaa8677dc0a53e1918, 84610a192d34485297a80c141759dbe6 / action:2ddac5e22c8f2383, action:79f5e0b637a7b713 | 7e8e598a66cc498da61a2d55fb529921, de222e6eec984519915377ebeeebc1a5, 49bae4c672ec4b42a5d1ba1910d04bd7, 7c7dc1be7b6b49489d6119b7099c6cd2, cca0c653081a4109b496a890369871f4, 53760e515df241fca123cc49562bbe0c, 912c9dd912e440b39c05697bb09d337c, 32f2ed163c48419f810dd80676a1ea84, d0d64be056684f4c839ace43f737f8e8 |

### Rejected LLM recommendations assessed independently

No rejected LLM recommendation with an explicit selection outcome was recorded.

### Recurring failure patterns

| Category | Count | Confidence | Trace references |
|---|---:|---|---|
| stale_guidance | 1 | trace_explicit_signal | 6fccf7ebc4a74b75a94d460084a38cd3 |

### Component failure categories

- **CPU:** insufficient_outcome_evidence=298
- **Tactical LLM:** insufficient_outcome_evidence=1
- **Strategic LLM:** insufficient_outcome_evidence=4

## Evidence and attribution limits

Evaluator score events are appended to evaluator artifacts after gameplay and are never exposed to the agent. Positive or negative score movement is reported separately; it is not assigned to a component unless an objective reward or action-trial outcome supplies an explicit correlation. CPU candidate rankings are available only where `cpu.action_selection` was recorded. Screenshots omitted by the lean artifact profile remain unavailable and are identified as such.

## Objective reward pipeline

Counts use runtime trace events. The stop stage identifies where this run first lacked evidence for attributable learning; games with no objective-pipeline telemetry are marked not exercised or not instrumented. Evaluator score changes are excluded.

| Game | Discovery checks / requests | Proposed | Accepted | Registered | Discovery blockers | Measurements valid / total | Unchanged | Change attempts / resets | Baseline resets | Skips | Rewards attributed / total | Learning updates | First stop stage | Stop reasons | Evidence events |
|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| blarglike | 4 / 0 | 0 | 0 | 0 | objective_model_unavailable=1, another_strategic_request_selected=2 | 0 / 0 | 0 | 0 / 0 | 0 | 0 | 0 / 0 | 0 | indicator_discovery_or_registration | no_indicator_definition_proposed=1 | 8ac7f39086d5431599feb37c36a76c68, d6ed2695a32a4100bb2eb000bf57aad4, a5fd382c12f140198a016937dc465fda, 07d5c2a007c34f3382f268460d6af9d0, 6f8d5f229cf842c98594c88ed452cf62 |

## Lifecycle active-state confirmation gates

Runtime gate diagnostics identify frame freshness, timestamp confidence, episode/scene matching, post-dispatch ordering, activity streaks, OCR freshness and stronger terminal evidence. Historical runs without these fields remain explicitly unresolved.

| Game | Active decisions | Title | Uncertain | Gate diagnostics | Most common rejection gates | Sample evidence |
|---|---:|---:|---:|---:|---|---|
| blarglike | 196 | 6 | 72 | available (106) | no_positive_active_gameplay_evidence=102, two_frame_activity_or_title_transition_confirmation_not_reached=102, no_confirmed_post_dispatch_gameplay_input_interval=98, feature_frame_not_fresh_valid_or_same_episode_scene=76, current_terminal_loading_or_overlay_evidence_blocks_active=13 | gga-1:blarglike:8 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, no_positive_active_gameplay_evidence; gga-1:blarglike:12 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence; gga-1:blarglike:16 title: feature_frame_not_fresh_valid_or_same_episode_scene, no_confirmed_post_dispatch_gameplay_input_interval, two_frame_activity_or_title_transition_confirmation_not_reached, pre_dispatch_title_reference_frame_missing, no_positive_active_gameplay_evidence |

## Chronological G1-G6 functional evolution

Repeated observations are aggregated. Follow event and observation IDs into the episode trace for full payloads; execution, causal outcome and score contribution are separate claims.


### blarglike — 20261208_1235_r01_01_blarglike_blarglike

- **0.40s | G1** Provisional objective: Traverse a turn-based dungeon, gathering nutrients from flowers and batteries for power, and take the stairs down before the battery runs out. Score is the current floor number tim; obs=gga-1:blarglike:8; refs: 24f487bc908040e5baac8585895b05fa
- **0.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:8; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 8 times through 1.8s; refs: 1f763e41d24c4742a0a0be39b1791dce, 267b936aeb814dd7b64251789e578da6, 82f3763660d048ca8fda2823bcb37e81, +5 trace refs
- **0.40s | G2** Lifecycle unknown->title; obs=gga-1:blarglike:8; state="title"; refs: 2ce0de051af54127aa290bf1f246ae61
- **0.40s | G5** reward.indicator_discovery_eligibility: recorded; obs=gga-1:blarglike:8; repeated 4 times through 36.2s; refs: 8ac7f39086d5431599feb37c36a76c68, a5fd382c12f140198a016937dc465fda, 07d5c2a007c34f3382f268460d6af9d0, +1 trace refs
- **0.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:8; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: f4217cc33192486894fc67c7b903f431
- **0.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=0 (+64 provisional); obs=gga-1:blarglike:8; player_identity_confidence=0.0; entities=[]; entity_count=0; refs: 29faad4fbc444f47b51aa2bcdfa2ba1d
- **0.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: ebd2dbe7ef194a6d9510ba3e2f1dbdce
- **0.60s | G4** Action feedback: completed owner=cpu; actual_input=true; refs: 792fd05efe0c40d48e928ed331b5e9cf
- **0.60s | G2** Lifecycle title; obs=gga-1:blarglike:12; state="title"; repeated 5 times through 1.4s; refs: 00880bfdf8824351a547e9cd9723d66d, 893c34f78ae04a90897e0c050b83722d, 030650925459467f9830b78e7f44986e, +2 trace refs
- **0.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:12; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 1.4s; refs: 18c7dec35acc43bbbd20e58c63eadbd1, d68b9ccd25864da2a632bc0333c9ddcb, 54ede58438e34ec5957e7537278f17e8, +2 trace refs
- **0.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:12; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 9a5c52e9790e40778f75e7746337d856
- **1.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4, identity=0.30, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:20; player_track_id="cpu-provisional:gga-1:blarglike:4"; player_identity_confidence=0.3; entities=[]; refs: be7e511237e04a6bb7eaeb2851798bad
- **1.20s | G6** Action trial ended: 9229c070bdad415ca591c05083d082e9; obs=gga-1:blarglike:24; refs: 88a8a3cf0ef2468ea1a4b726449fa87d
- **1.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:158, identity=0.19, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:24; player_track_id="cpu-provisional:gga-1:blarglike:158"; player_identity_confidence=0.19; entities=[]; refs: 5893cb72e6fb4a6ba64cdc5a8065c15b
- **1.60s | G2** Lifecycle title->uncertain; obs=gga-1:blarglike:32; state="uncertain"; refs: 0c788c29e9bf4cf9b8055b1432ce16f4
- **1.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:32; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 1.8s; refs: 08a35376a50347bc8e36246d6749c484, d39d2cbc74314c4181257028c5f43a9d
- **1.80s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 6cfbf34a9cd142f3a7cc03c17f04f741
- **1.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:36; state="uncertain"; refs: d8c2b016d5a9441bbb607419fd884540
- **1.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.36, position=unknown, entities=64 (+56 provisional); obs=gga-1:blarglike:36; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.36; entities=[]; refs: 0bcf0731b8484480bcb9879c0651b1e4
- **2.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:40; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 2.2s; refs: ce008a9bd00749e8872f425e5ba0c85c, d5aaf2ea9e1b467caccc84f4eebf573f
- **2.00s | G6** Action trial completed: 2e62687b33c54a2287f18ab61c6f0074; obs=gga-1:blarglike:40; refs: 0be7c1a9f0d44771866e54d5685e0aa8
- **2.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:40; state="uncertain"; repeated 4 times through 2.6s; refs: ace8db42145e4d099d0ee9923bff7e65, 72b556333a78458c946a3b6698b7a62f, 8bb9f65624834dc2b12e5b14209ce041, +1 trace refs
- **2.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:40; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.2s; refs: 3208b72cc7554bcf8f520d4ad5cb9310, 4adc2e519c0649628c965d7545a8b66c
- **2.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.54, position=unknown, entities=56 (+3 provisional); obs=gga-1:blarglike:40; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.54; entities=[]; refs: f6c9b239f55a4132ae11c53fcde5bc70
- **2.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 6f2b23f24f6946f18771576b40d8e07e
- **2.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.54, position=unknown, entities=3 (+42 provisional); obs=gga-1:blarglike:44; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.54; entities=[]; refs: c4456e87a56a4dea8bf46d84bfca6f1e
- **2.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:48; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 2.6s; refs: cdeb12be0547429294bc314a1f7971e7, 630a990d6b0c47e7baa9c2f3907294ad
- **2.40s | G6** Action trial completed: cd9577753f75482ca34788523f337f12; obs=gga-1:blarglike:48; refs: f7fd2f0965014b6e91ce976b7ddd83f3
- **2.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:48; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 2 times through 2.6s; refs: cf13b29769674981b04d0b108a4a96a0, 32a5b9b3510f4c6a9ff7c5dbe13ca596
- **2.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.54, position=unknown, entities=42 (+64 provisional); obs=gga-1:blarglike:48; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.54; entities=[]; refs: fc594b86e195490f8a63d5b1eef4f7dc
- **2.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 8759105fe29c4eabab8a3a86285f1a43
- **2.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:2, identity=0.51, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:52; player_track_id="cpu-provisional:gga-1:blarglike:2"; player_identity_confidence=0.51; entities=[]; refs: 37f4d7875baa40eda73437ce16aaccc8
- **2.80s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:56; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 3.0s; refs: f413a9a6963444a38d9a7d10e56ee907, 1313623402e540a495bc0920ea5518ae
- **2.80s | G6** Action trial completed: 7b6dc439b6e045288f03858ee963f1fd; obs=gga-1:blarglike:56; refs: bb5da668d58242cb8fb817f63bd1e6ee
- **2.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:56; state="uncertain"; refs: 3e9237b06e3b44a9b99faf1362b9a3bb
- **2.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:56; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 26 times through 7.8s; refs: ccad85aa76a446fba57ff323bb893b97, 60a1e669c59140b2ba38ee7653360d9d, a04ce8c99e2042548b7f2bb1f2cb1fc8, +23 trace refs
- **3.00s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 1c51fb6ef68c4778aeede01efee3770d
- **3.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:60; state="uncertain"; repeated 7 times through 4.2s; refs: 63e410a0600f4f9a8d794ac25a877a03, 1312e667cce44735a2ac7e21d867a36e, 8bc7378d1d4b4c91a90a78916bf4430a, +4 trace refs
- **3.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.61, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:60; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.61; entities=[]; refs: ece808b3cb0e4ef0bfa0267f4976eb20
- **3.20s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:64; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 24 times through 7.8s; refs: 12b3f95f763347adb5d1b348019b692f, d2165df13a3b49959011fc5258ce56f4, 7a2a78a47fa643ffa3122f3025eaebcd, +21 trace refs
- **3.20s | G6** Action trial completed: a7da515284024a2092306a1de58fd66b; obs=gga-1:blarglike:64; refs: f8654f2fb68e4ed79d52d3eb812afc3f
- **3.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:171, identity=0.49, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:68; player_track_id="cpu-provisional:gga-1:blarglike:171"; player_identity_confidence=0.49; entities=[]; refs: 13ae83a5f8c042e0b203edb17f06b0f4
- **3.60s | G6** Action trial completed: 809620f73c1b41f98d5b985c9a4debc4; obs=gga-1:blarglike:72; refs: 35853dc976164535b01be8fce83ba52a
- **4.00s | G6** Action trial completed: 1987fefc72054a3f92c92519bbae06b4; obs=gga-1:blarglike:80; refs: a554f52a0c6e48a5aefe32ef7a4a1f5e
- **4.40s | G6** Action trial completed: 8acf00f4dd1a4cfab0d9e3bf0f430983; obs=gga-1:blarglike:88; refs: 3f27d3828f3c4a18bce0029a0fa859f4
- **4.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:88; state="active"; refs: 9225eda98eee45cb8fc8cd9b169a85e9
- **4.80s | G6** Action trial completed: 6c5bbb1daeeb4c988aa996ace489aa61; obs=gga-1:blarglike:96; refs: 7ea169e4de3b4faeafda140ed0346e6f
- **5.20s | G6** Action trial completed: 7b156669aa5a4da4be73a8a458ef972c; obs=gga-1:blarglike:104; refs: d3988a8a5aa74991a38edde117ffdf55
- **5.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:108; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1e8fee753d544a21823f7b9e65d9325d
- **5.60s | G6** Action trial completed: d9b4e0d301224688b611234a19bf8231; obs=gga-1:blarglike:112; refs: 089c627d2bfc4e1481838187b3b96c75
- **6.00s | G6** Action trial completed: b0d2c471e96047e6b9ad4c51b1e8f44c; obs=gga-1:blarglike:120; refs: 5617da9ec814433e94a26d354b4b3d87
- **6.40s | G6** Action trial completed: af212d171a6245f8a62abd1e45402fd3; obs=gga-1:blarglike:128; refs: 44b3612b30014096a8676ee1ca0e00cb
- **6.80s | G6** Action trial completed: 162416df8d2a40e980c01b910e6e8352; obs=gga-1:blarglike:136; refs: 2253aebf88c842feb0987d506c1d8601
- **7.20s | G6** Action trial completed: 50863c5da4954a5dbba5071f155f5234; obs=gga-1:blarglike:144; refs: 59372fbc06194593af6eee4d84e8c159
- **7.60s | G6** Action trial completed: 5b16366cb15447c9affb5cb9e965d42d; obs=gga-1:blarglike:152; refs: dd0654605b7f43bcbac3f1ebc3fad4df
- **7.80s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:156; repeated 2 times through 9.4s; refs: 678c3d866b7441d886dc401ee709d720, 423a2d992f474dccaed9158c43f3743e
- **8.00s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:160; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 10 times through 9.8s; refs: a298c79bd2384ee2bd786b16d3883c62, 7e54cb8b227e47b2ba0d6dc72a7ecea6, 6091f312f1934f868a8102c8436b3282, +7 trace refs
- **8.00s | G6** Action trial ended: e7044117b5004d7888cf565e89caa474; obs=gga-1:blarglike:160; refs: 563a2f61e26e461395d67a288944a0c3
- **8.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:160; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 10 times through 9.8s; refs: 23c9da87d4cc48a2a712b3ef167329b2, f33f9757b27e4800b238018aa4338bd4, a29d0b55aaae4011915af9cd478583a0, +7 trace refs
- **8.20s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 9317135bc605425496cd9e8a934c6c8d
- **8.40s | G6** Action trial completed: 916214f4e539412fa306acabf70bc008; obs=gga-1:blarglike:168; refs: 346049671683403885c4fbce877c71e1
- **8.80s | G6** Action trial completed: d0338af09b3b4bb09ee16f4029e35b95; obs=gga-1:blarglike:176; refs: a6867cbaa5aa4f54ae43e615695915a5
- **9.20s | G6** Action trial completed: dff6f35650e64c9f9c3ddc9241b9429d; obs=gga-1:blarglike:184; refs: 01c7b7c75e4941f7b9aaba06ac5226ba
- **9.60s | G6** Action trial completed: 5d908f2652ab4e30bf4f950342be6fa8; obs=gga-1:blarglike:192; refs: 136569547a24425f8a9d0998e0214126
- **9.80s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:180; refs: 72906777f85a455295ef483138f78d2f
- **10.00s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:200; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 10.2s; refs: 5c3e4890ee0e4f75b4739875d156e736, 2369c76e7ee74fe0b1fc3f6d0892ec95
- **10.00s | G6** Action trial completed: 4212a312080544039558786abfabffcc; obs=gga-1:blarglike:200; refs: ceb6b05ad9d744dc8fab2b924782e9a2
- **10.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:200; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 21 times through 14.0s; refs: 6f2e90791dae418b8dbf1ed7e0715727, 3f5585ec576f4cf3a772567690f71d59, 54d44eaae40a4f66a4f4f504c818061e, +18 trace refs
- **10.20s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: fb2ab014693c4e5a996495b9eadd44a0
- **10.28s | G6** Learning update: rejection_penalty_applied; obs=gga-1:blarglike:160; repeated 260 times through 78.72602621198166s; refs: d7abfd77144447f985bff2cb895c4d56, 954e48789c824c9c966cc09512e91d6b, 393d58b265af45a2a737a6a5264c1c83, +257 trace refs
- **10.40s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:208; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 14 times through 13.0s; refs: 14000b3df6214d658700fb47319c7b10, 56e87617521649a7b979c9b5ced57099, 07e07bb46d5446e3bfbf15670393ea9f, +11 trace refs
- **10.40s | G6** Action trial completed: aef6cffc5d4844348f63e79248cede27; obs=gga-1:blarglike:208; refs: 5c0589bf8eca481cb7f75be396164f3e
- **10.80s | G6** Action trial completed: b300b7381dfa410080cf49cfdd4bc2cd; obs=gga-1:blarglike:216; refs: 1e7f121a0c5b4bd5a2ab44d69705b8af
- **11.20s | G6** Action trial completed: 3cc9eb55a43947f4be63503afbe4dffb; obs=gga-1:blarglike:224; refs: 050272225fc746de99ce7b1355a6d457
- **11.60s | G6** Action trial completed: 8e57886b3a5d4999b2f2168644022ccc; obs=gga-1:blarglike:232; refs: 4ac914fc0cb84b7fba2e318ef9bd0303
- **12.00s | G6** Action trial completed: 9bcd2f89ded44c919fac161eb6ee64c8; obs=gga-1:blarglike:240; refs: 782fdc07e3a6413fab4fbaab323092a4
- **12.40s | G6** Action trial completed: 5f242defaa8b4a85aa6ddd093db3366e; obs=gga-1:blarglike:248; refs: 72e819333b0d48a18ea6b5a01b5cbc07
- **12.80s | G6** Action trial completed: 6eff3687e95e47c1a33bbcc1bf078834; obs=gga-1:blarglike:256; refs: 55eb7d2df0d54b7faf05ff9883fa263a
- **13.00s | G3** Tactical recommendation selected; obs=gga-1:blarglike:200; changed_cpu_decision=false; visual=unclear; refs: ef870f069adf43e5807c1e08278d3c69
- **13.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:240; refs: cfc68283a90b4e2ab49a2703713dc2a4
- **13.20s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:264; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 36 times through 20.2s; refs: 7603ed3e09324984b15e1d5026e3b6c6, c93f37238ac64309b72eb78b34e9e919, 6d480e0e9f5f4c49a752e3fb1b7c33cf, +33 trace refs
- **13.20s | G6** Action trial ended: bf91d0fc1c3b4ce2b9dd87d99d7f2f47; obs=gga-1:blarglike:264; refs: 54dddbf405974c1dbf2135c3244c1354
- **13.60s | G6** Action trial completed: 3bab535783634e768dc3ebeb74d7b746; obs=gga-1:blarglike:272; refs: 7de8bdbf0c634ef9901a5fd6f02bc9c7
- **14.00s | G6** Action trial completed: 71bf3fb8f17847b5af9d7d713a79cc35; obs=gga-1:blarglike:280; refs: 815774b7a3ac4428b79b18537b1d1b83
- **14.00s | G3** G3 inference context compacted 2 time(s); obs=gga-1:blarglike:260; refs: e18803fc00fd4075b4589d44fee2ff36
- **14.20s | G2** Lifecycle active->success; obs=gga-1:blarglike:284; state="success"; refs: f3ea894111f84cd0b383b98dfe1139df
- **14.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:284; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 5ec175b19c9743c6a14bcbdb985321ca
- **14.40s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 2510af9b399b4ccea2714cd47d50ff33
- **14.40s | G6** Action trial completed: 8bd1da56574d47d8880f9c4800be1698; obs=gga-1:blarglike:288; refs: dc030fa205484adb867767e31831bb09
- **14.40s | G2** Lifecycle success; obs=gga-1:blarglike:288; state="success"; refs: 8510092c0dc64e8eb6e620a8d205bfb6
- **14.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:288; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 15.2s; refs: ef8e8bfc2ee448ad97bc67c24ec3c363, fbad43ed08ab4c3d80601717d92de353, 31681b8fb9c1486bb8a9eaa6e04203bb, +2 trace refs
- **14.60s | G2** Lifecycle success; obs=gga-1:blarglike:292; state="success"; refs: 1de74582635540de848756d9f5d44bbd
- **14.80s | G2** Lifecycle success; obs=gga-1:blarglike:296; state="success"; refs: ec13afc7122943f8ba42f2762dd29832
- **15.00s | G2** Lifecycle success; obs=gga-1:blarglike:300; state="success"; repeated 2 times through 15.2s; refs: 748e9311692b42489e71bc44e826db0e, 803e2e67dc0545a89ae7100ee75df47b
- **15.20s | G6** Action trial ended: 44cea2d4ada04f4e99538fa97d4ff454; obs=gga-1:blarglike:304; refs: 51cb4e20700948ea8e51a71e5d48b409
- **15.40s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:308; state="uncertain"; refs: 20c5755727a54a8189374749f630df40
- **15.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:308; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 20.2s; refs: fe7c600131ad437280f4ebbbe7836a48, 83d4c1def8bc4014aa229584919cd5fa, 86ff29d1d1cc49258ad792fabac0bc24, +22 trace refs
- **15.60s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: 460af8dde8d64db687c19065b0740bd0
- **15.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:312; state="uncertain"; refs: 2bce0a4e82e841f6a746ae90fe6afc3a
- **15.80s | G6** Action trial completed: e8a0d58b137b4acab94be5f305bf05d3; obs=gga-1:blarglike:316; refs: 763bfd50a20f4d639f3abd194c43fdc3
- **15.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:316; state="uncertain"; refs: 8bb512472552491694826fc6a549c660
- **15.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:316; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 8bfd21eec5fc4a41b56dfe9f0ce3ff33
- **16.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:320; state="uncertain"; refs: d02d9bb71ea64e19b72fde942a77b732
- **16.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:320; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: f67efce0aaa44158a0172381ea4504a3
- **16.20s | G6** Action trial completed: 6192f9d3d97e4907b4fe3c15b9e9ca69; obs=gga-1:blarglike:324; refs: 914deb9d56804a6e8c1892bcdd6ddd91
- **16.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:324; state="uncertain"; refs: 4f47af632af74fda84a20b70a8251dca
- **16.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:324; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 29c047e58f244374ac467f135c3fc41d
- **16.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:328; state="uncertain"; refs: 45c64c4a62b54dcb83735d3f933d68a9
- **16.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4068, identity=0.56, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:328; player_track_id="cpu-provisional:gga-1:blarglike:4068"; player_identity_confidence=0.56; entities=[]; refs: 13287abe77034547a846f7fbf7473871
- **16.60s | G6** Action trial completed: cec349bbf77c4a7489e265f564326feb; obs=gga-1:blarglike:332; refs: 7103cc9469194f63a78e23dbd8904943
- **16.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:332; state="uncertain"; repeated 9 times through 18.2s; refs: 2655cf703e484327a3c5184ec8bfb1b3, 54a7d7a537fc472c8a04a03d35c4b843, 7e256ee2c9be461b9d81c859a1b1df5f, +6 trace refs
- **17.00s | G6** Action trial completed: 3625b5521b5a4b6089af2551e0bd3488; obs=gga-1:blarglike:340; refs: de43d5da4a79422db81bed90b2936913
- **17.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:4068, identity=0.53, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:344; player_track_id="cpu-provisional:gga-1:blarglike:4068"; player_identity_confidence=0.53; entities=[]; refs: 0f2399cf35924947b9603dc97dd384db
- **17.34s | G1/G3** Objective refined: {'primary': {'text': 'Traverse the dungeon, collect nutrients from flowers and batteries, and reach the stairs down before battery runs out.', 'source': 'documented', 'evidence': {; obs=gga-1:blarglike:8; reason="Initial screen is a start prompt; active-game indicators and route are not yet visible."; refs: d19e670e81e34b6ca7fa1f50625d4109
- **17.34s | G1** Objective validated: Traverse the dungeon, collect nutrients from flowers and batteries, and reach the stairs down before battery runs out.; obs=gga-1:blarglike:8; refs: 0050b1af27c0489b942eee128f858a02
- **17.40s | G6** Action trial completed: 28dc71f1e8be464dac7aae940b765d7f; obs=gga-1:blarglike:348; refs: 2ea08cfc8689402b9bf5e687487a2367
- **17.80s | G6** Action trial completed: 48fedafe2cd541838ad382ccc39c5939; obs=gga-1:blarglike:356; refs: b0c8f681be2b4ffa812ba771001eda30
- **18.20s | G6** Action trial completed: a5197cf33c764a21920add19a9de0934; obs=gga-1:blarglike:364; refs: 78a97d23ac574ac2992ab1d294351346
- **18.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:368; state="active"; refs: d7e0bbf2e086472cb46a4a23bbe0e489
- **18.60s | G6** Action trial completed: ada6fe97b1924b8c9fd905ebfb5086eb; obs=gga-1:blarglike:372; refs: 561996a5c2de407b9c15ad86b1fba6d8
- **19.00s | G6** Action trial completed: 240e237622bf4372956c4ffb3261a418; obs=gga-1:blarglike:380; refs: 208d6653b308426eac8ec0df83fb84b8
- **19.40s | G6** Action trial completed: f4a4a8f335b9465093d3b2a398328ea3; obs=gga-1:blarglike:388; refs: 4e7d1d26634341e7bcf1fa426a3fe64f
- **19.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:392; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 958606e9dcb542ce803f49d9beba2059
- **19.80s | G6** Action trial completed: c0d41b4f87b5458596258427b4ce4f34; obs=gga-1:blarglike:396; refs: a57cd9640aca4aa9b745f3f33cd14c8b
- **20.20s | G6** Action trial completed: af0e77ec775943a6a8f68e4bf6d455bf; obs=gga-1:blarglike:404; refs: 3489ab91ac5748e8a0a5f9846f1b9a36
- **20.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:404; repeated 2 times through 21.8s; refs: 4185dd8df24c44c7917ce29ceaae8a18, 2a892730f3c64cc5a5b8171695065737
- **20.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:408; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 14 times through 23.0s; refs: 63461c21f5f14b1faaa2e5c6ceb754f5, 63daf48211bc486c9a804b29dcd07285, d43b57b642564914b93f5642e65638d3, +11 trace refs
- **20.40s | G6** Action trial ended: 83972cb377964e0bac02ce2922ecddc0; obs=gga-1:blarglike:408; refs: 86ac666b41b648088a872471b51b6215
- **20.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:408; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 25 times through 25.2s; refs: 95d3f38744f3409eb2ee18c402d76b85, 3238fa74e4ea4f50a1dd8206337f0863, 77f35a532381423c92c2dff6cb500a55, +22 trace refs
- **20.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 672a5bd7043d42409b8c044859d826f0
- **20.80s | G6** Action trial completed: 13114c79c59743a9949660e769cd3d44; obs=gga-1:blarglike:416; refs: c7515817e62449f895d3859b2c7c6a5d
- **21.20s | G6** Action trial completed: 6943ef948a5148b19c1c8e4b6fd8ba4f; obs=gga-1:blarglike:424; refs: fbb790a0cea74b7392ed1b02b77081a6
- **21.60s | G6** Action trial completed: b8f44a7e1ac24e1c925467ac6de754f0; obs=gga-1:blarglike:432; refs: 111669faa4fb40d1b1a8362f03ac07b5
- **22.00s | G6** Action trial completed: 8ed6dae2dc74499d802cd84d98ac5f7b; obs=gga-1:blarglike:440; refs: d861d87932384e8a9b77f3716ab9c108
- **22.40s | G6** Action trial completed: db19c7e0be354904a2d49ce06ab15712; obs=gga-1:blarglike:448; refs: c18b5d436f82429488fb9d703897b039
- **22.80s | G6** Action trial completed: 8ef4a566266240eabfc62ee5bbce3561; obs=gga-1:blarglike:456; refs: d52568b0cadf4d3b90ae16611441c111
- **23.20s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:464; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 11 times through 25.2s; refs: c686679f696e470f86c531ef02b08edd, 152061157ae1478ab0878fbaf8d7b589, 1a93bfab26d14e9c911b847a6991e04a, +8 trace refs
- **23.20s | G6** Action trial ended: 7a698411a58a46c69bb0c8f6d654a46c; obs=gga-1:blarglike:464; refs: 3b6cef86dafe44618e692156988491da
- **23.60s | G6** Action trial completed: 59dac3b627334db382e070bf4b25fdd2; obs=gga-1:blarglike:472; refs: 84f7cf096bbb4cf4ad69535a94b8c3e4
- **24.00s | G6** Action trial completed: 79352293e03b49ea9f013c7e234fca1a; obs=gga-1:blarglike:480; refs: 5a6228fffe204e2c8836b69e22bef075
- **24.40s | G6** Action trial completed: 40df44f44c544c4b8a2238259da12b1a; obs=gga-1:blarglike:488; refs: d7e66b1fdf53445c87a1e9321331cdda
- **24.80s | G6** Action trial completed: fbd5cec5d6454ada95f8ca0066568501; obs=gga-1:blarglike:496; refs: fe1fcd84d19143c99b46cccda6194085
- **25.20s | G6** Action trial completed: 84b065f643fb41e5844ee6c804ca4122; obs=gga-1:blarglike:504; refs: 0d853a87ded14487ba0fb217b6f32f13
- **25.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:504; repeated 2 times through 26.8s; refs: 4f77b9f0ca454d54af15a46167a73de5, 94879a1e781e4fd1b776a4a18e6bc777
- **25.40s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:508; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 50 times through 35.2s; refs: 9b2537d156324f2e861781932eb44d29, 7d198f9951f049969af84a1e26f179cd, 976f76fd03d64cbc91c681765c007954, +47 trace refs
- **25.40s | G6** Action trial ended: e0dffbe4b53444b9af0e1328ae2a1647; obs=gga-1:blarglike:508; refs: 7f4124628d66418e8c1730de6b1868a8
- **25.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:508; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 15 times through 28.2s; refs: 5feb3ef9c8454052afecef7471eb36ef, 8c4d94f0e68740cfb50cc33c6003767c, cea8ce4099cd40369ac2fd648e0f3d80, +12 trace refs
- **25.60s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 2dfc1efbe8254649bd117912770b5419
- **25.80s | G6** Action trial completed: 6ab987b80ba74c9f9b2a73b2a85d5a13; obs=gga-1:blarglike:516; refs: c470c60cdfb24dd799e386ef9c6066d5
- **26.20s | G6** Action trial completed: 7e3c35ac44464c9aa859a39f672dca5a; obs=gga-1:blarglike:524; refs: 180ae8c7af924e11ad512520bdedefb2
- **26.60s | G6** Action trial completed: 03d76d770d394974a685d60a0540a80d; obs=gga-1:blarglike:532; refs: 30031d3a9f534c77a166d80e6133ac8f
- **26.69s | G6** Learning update: rejection_selection; obs=gga-1:blarglike:408; repeated 14 times through 30.213186656008475s; refs: 1ab7458d231d4aa5a9a4d7aae1dd4403, 0b77eb90077049dd8556adba7c06ee0d, b9fbdf3df6964a2287fb2cc861153e62, +11 trace refs
- **27.00s | G6** Action trial completed: e68c2d7b5cff45918228980b9cc57abc; obs=gga-1:blarglike:540; refs: fa38246b9fed44c79242d622a331c92a
- **27.40s | G6** Action trial completed: 65046c2e476f47478dab13da2e29d5de; obs=gga-1:blarglike:548; refs: 91db8ac3a34c4724aded7860c9a6ae59
- **27.80s | G6** Action trial completed: c3c4fcd10291468b91822dc3f2139aba; obs=gga-1:blarglike:556; refs: f9d85c7df3aa48e28d6b3276d2a7b8f8
- **28.20s | G6** Action trial completed: 70cb8a5b001549849f1b4055d8bfe2bc; obs=gga-1:blarglike:564; refs: 4786c631bb1e42429facc91144376716
- **28.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:568; state="success"; refs: 39d44c18aab341f7a1b67201b108ccf1
- **28.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:568; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 374f73e8be5e421bb1f0b6a2caeb1092
- **28.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 0e3670e8c3c940c69a8ba044cd6213b0
- **28.60s | G6** Action trial completed: d3ad4ca559a84b7eb8c7c4d76dd47a88; obs=gga-1:blarglike:572; refs: 38289e37fcfc47de816aa7ab767258df
- **28.60s | G2** Lifecycle success; obs=gga-1:blarglike:572; state="success"; refs: 1ce2097f6d494c6c9b78455056e151e1
- **28.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:572; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 29.4s; refs: 8b695b46af7f423db65bf5f57f2839ac, 395b0dcece28483d8ba432e2316a22a5, 0e4178d59f82445e85092bbd29e04b57, +2 trace refs
- **28.80s | G2** Lifecycle success; obs=gga-1:blarglike:576; state="success"; refs: 6a145a2d8be94d7d80aa103ba685423c
- **28.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:576; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: c6ab70d61e6a47a4b109745ef56a2fbc
- **29.00s | G2** Lifecycle success; obs=gga-1:blarglike:580; state="success"; repeated 2 times through 29.2s; refs: 37bbd12afc144320b8f5f6ca1f477119, 16a2e30a33194ec29490aacf20a24f9b
- **29.40s | G6** Action trial ended: 5a1eee8d779b4aea9d65f0ba6ba4b12e; obs=gga-1:blarglike:588; refs: 22843c5db3644093905e26f30bc83a1e
- **29.40s | G2** Lifecycle success; obs=gga-1:blarglike:588; state="success"; refs: e845769f0f1a47c99199644dd446cf02
- **29.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:592; state="uncertain"; refs: 54f4a37bf4f84c3faeda1fcdfdccb60e
- **29.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:592; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; repeated 29 times through 35.2s; refs: 3ed54c6ad70c4ed5a65ddb122e5ff985, 1c6c31ce896449cd9bb1f272bf458137, 22d9870a012d44b59f10d91a0fc33f50, +26 trace refs
- **29.80s | G4** Physical input dispatched: ArrowRight; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; refs: 4648f8d76ce341c2b0a851b977154100
- **29.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:596; state="uncertain"; refs: 02bfcd66982d4b138122dea200fcae94
- **29.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+53 provisional); obs=gga-1:blarglike:596; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 7a9c0becc61a4f1991832fe60cfe278e
- **30.00s | G6** Action trial completed: b9e390c5e7a54627a196ef860be6ba9f; obs=gga-1:blarglike:600; refs: cf2f967c51f24b4f8a1c0862315f621f
- **30.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:600; state="uncertain"; refs: 04339c3ccc594f4b99a50c9bcb6269d6
- **30.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=53 (+3 provisional); obs=gga-1:blarglike:600; player_identity_confidence=0.0; entities=[]; entity_count=53; refs: 3f61d5284d0844b89475866e2b8d1e37
- **30.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:604; state="uncertain"; refs: 0c77de1b0741468dbe2cadc8160b497f
- **30.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:604; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: 54582077930a4faa8d29330983320584
- **30.40s | G6** Action trial completed: f143b77e59044bfe812ed484c068fe55; obs=gga-1:blarglike:608; refs: 49bae4c672ec4b42a5d1ba1910d04bd7
- **30.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:608; state="uncertain"; refs: b77b304bdccb4309af91b11da0b9aee0
- **30.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:608; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 7e8e0836da444be682c4ab079900e42a
- **30.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:612; state="uncertain"; repeated 14 times through 33.2s; refs: 7c70a037a1434b17b0f83467d8aa4ccb, e2bd9077d90e4f21abf6c2afc5e63d20, ee44c1b45493462e96d09cc2cdc33946, +11 trace refs
- **30.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:612; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: d62fa007090747fa9cde5d8acbdabfe3
- **30.80s | G6** Action trial completed: 6acb5335256246fc9271c218c941e6be; obs=gga-1:blarglike:616; refs: 6d7ab38a7bb8496eafc5c7886b000346
- **31.03s | G6** Learning update: action_sequence; obs=gga-1:blarglike:472; outcome="repeated_stagnation"; repeated 3 times through 71.76761446194723s; refs: 9959cddf2d2e482ca12b0be882305b68, 2973ad40123c409d9aa195c87b9ca87c, 7e8e598a66cc498da61a2d55fb529921
- **31.20s | G6** Action trial completed: ec860d090afb45dca2b541edd808d316; obs=gga-1:blarglike:624; refs: a236807d38054a9a985df67810b2c51e
- **31.60s | G6** Action trial completed: 93023321841f48f28715654965518129; obs=gga-1:blarglike:632; refs: eed78a6c49864801a5902f6c9a8b1535
- **32.00s | G6** Action trial completed: 27b7d23d2f2e47f285ed4bbdb4e41b77; obs=gga-1:blarglike:640; refs: 40c6d81999ac466b9cc608e70699a03c
- **32.40s | G6** Action trial completed: a8eef2290b994f87a6ff0013624c16dd; obs=gga-1:blarglike:648; refs: cf6feec7cf7b445c9d3a120f1e9e3d27
- **32.80s | G6** Action trial completed: efead4638942457fbb45c11ae81b3e7d; obs=gga-1:blarglike:656; refs: e4fdc6f707c14f0c9b0db5849d1249c6
- **33.20s | G6** Action trial completed: 19eba885f232413a88338c40ba1c8deb; obs=gga-1:blarglike:664; refs: ddb91937817c40f5ac0b22b1d09843b9
- **33.40s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:668; state="active"; refs: f96afcc61e1540c0baa7472015a97f3e
- **33.60s | G6** Action trial completed: 9a464bc3fb12403cbb3534bcd9dd7048; obs=gga-1:blarglike:672; refs: 2efc6a89c66f46cba2b260e0cab2ed6b
- **34.00s | G6** Action trial completed: 25611092a2d04af996333ed8b7ee2fbb; obs=gga-1:blarglike:680; refs: 3b05b7bdcb664c3998627395140b6b78
- **34.40s | G6** Action trial completed: dfe7c507d25749ffb2910f239610df39; obs=gga-1:blarglike:688; refs: 6aaeb9ea51844d0f94d8a6958449e0dc
- **34.80s | G6** Action trial completed: 8c1d85a54a0f40c8ac0bdd06ee61dca7; obs=gga-1:blarglike:696; refs: b8bc8b011db8418e974447c02eced9d0
- **35.20s | G6** Action trial completed: 282c7797c8e34a72a69588796dc6ac8f; obs=gga-1:blarglike:704; refs: d9b1c04a775a4fa8a8f20918ed556bc8
- **35.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:704; repeated 2 times through 37.0s; refs: a5484b4943134bf8bcede36182c5a103, 7ea28eed6ddb419981af675a12e554c1
- **35.40s | G3** CPU selected ArrowUp; obs=gga-1:blarglike:708; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; intended_effect="produce the documented effect of ArrowUp"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 47 times through 44.6s; refs: d0249cd2637f48688d771d0c09ed8e9c, b1c5125469fc4e288ae16aaad10c787d, 7f36cd819132423888fc4a887ccdfc8a, +44 trace refs
- **35.40s | G6** Action trial ended: 8b697db2716a4a8aaf30388ad7095daa; obs=gga-1:blarglike:708; refs: 77b28489202e4d618213ab43ef842004
- **35.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:708; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 35 times through 42.2s; refs: 9b10aa7c50254304a7290cdecc3a108f, c3fa03f91cbc48df994598438b5a5b92, 0a5d0f79d0c64264add6e7e20a5a77d3, +32 trace refs
- **35.60s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: 9c82b460f7e84914a74c62ad2034044e
- **35.80s | G6** Action trial completed: 81a8c78e730240ec9f4b7fb48efc5ab5; obs=gga-1:blarglike:716; refs: 9db15837ce9c412db8ffc6f4335c9373
- **36.20s | G6** Action trial completed: f03211c139d14e54a0ca6e6809910733; obs=gga-1:blarglike:724; refs: 3ea1e038fafc400d9b83fb56aab10bba
- **36.60s | G6** Action trial completed: e20807698f464bdb83800094de49fa34; obs=gga-1:blarglike:732; refs: a4149c5d666c47adb1b6e36a1527a0d1
- **37.00s | G6** Action trial completed: 118c555d639a4ed2894fc88beb32663c; obs=gga-1:blarglike:740; refs: 4b563681614c41fdbc48e8086ce4c056
- **37.40s | G6** Action trial completed: 8f37753c16874cf9ab80acd20f881d12; obs=gga-1:blarglike:748; refs: 84f0625f216444d395b5b4071ae43dc8
- **37.74s | G2** Entity state changed: threat appeared; state="appeared"; refs: 223bc9b28ecb4baa9343978442f627dd
- **37.74s | G2** Entity state changed: threat appeared; state="appeared"; refs: 5a690ee403ce484d8ae95a1db96f8784
- **37.74s | G2** Entity state changed: threat appeared; state="appeared"; refs: bed0b4711d2b47e498ee245d188e2900
- **37.80s | G6** Action trial completed: 7fb8e127f752424aa94425a1fc66d38d; obs=gga-1:blarglike:756; refs: f22d50456adb4923b9aeaf1d84344433
- **38.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 880a047e9fb640a2946aed68e069d7f8
- **38.03s | G2** Entity state changed: resource appeared; state="appeared"; refs: 0995e6471c8a4685bf9e190c60f0fa09
- **38.20s | G6** Action trial completed: 6e78ef5f4aa84166b0827afa7e9e2175; obs=gga-1:blarglike:764; refs: 61580de0b9324d1694308703e4a41678
- **38.33s | G2** Entity state changed: threat missing; state="missing"; refs: be6f858b9277454c9ef4feeed22b85fb
- **38.33s | G2** Entity state changed: threat missing; state="missing"; refs: 8e7ee7f4b48443f488f0a032ac3133ad
- **38.60s | G6** Action trial completed: 0b6eb6750f2642d494777940beaa6b2e; obs=gga-1:blarglike:772; refs: 55b6558f38064e558e2109cfff494e5d
- **38.80s | G6** Learning update: rejection_unattributed; obs=gga-1:blarglike:776; refs: 7ba0eaa2b29a4d85b70e5dd3fb98b884
- **39.00s | G6** Action trial completed: eba4bc5ef4cf4d5bb7c94a78a53b6f9c; obs=gga-1:blarglike:780; refs: 19041c7343614407939bb2fc89aa8b0e
- **39.40s | G6** Action trial completed: 258c42867a4c4e198cdc2f220b67545c; obs=gga-1:blarglike:788; refs: 0dceb712da9944ebadc5d35f09109825
- **39.80s | G6** Action trial completed: 89b7401f2aaf4eec96246f2a88b04c19; obs=gga-1:blarglike:796; refs: 365c4b7f5c1a40f5ba94a5772b516fe4
- **40.20s | G6** Action trial completed: fbef6400d04f4026866edf2f291e3af8; obs=gga-1:blarglike:804; refs: 6aa8fd14248b4fe88bd15cea608d6460
- **40.60s | G6** Action trial completed: c78850bfb9244ea4b389b22b4e3d8ed7; obs=gga-1:blarglike:812; refs: d0898bb732c4499e8efdbb4e9342acdb
- **40.60s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:812; refs: 3f5566998c89481e8c13b0b171a941b7
- **40.80s | G6** Action trial ended: 94300b480cb0490a83cf50f9da048630; obs=gga-1:blarglike:816; refs: c95d6a84d9d74a2e91cf22bcf192d183
- **41.00s | G6** Action trial ended: eeb0ef76c339482188b173a3169b5326; obs=gga-1:blarglike:820; refs: 6b13f8952c254d2a916aae4a9b2487e4
- **41.20s | G6** Action trial ended: 7264f5e66982408e803eb0e4d966a4ab; obs=gga-1:blarglike:824; refs: e1cb37feb4ca475ba6897c61a598a43c
- **41.40s | G6** Action trial ended: 5c90240c99144005b9ae9b02d5bc1f17; obs=gga-1:blarglike:828; refs: 7c1459a0bc484370a3d368aaa754562e
- **41.60s | G6** Action trial ended: 1e82e8644456435ebfb75542318ad0e7; obs=gga-1:blarglike:832; refs: 70ed2a0050f549d4a1c1915d3c2a13a2
- **41.80s | G6** Action trial ended: 066586ea56c44960996fce12f4ca2116; obs=gga-1:blarglike:836; refs: 196e4dbbaf1940049b5eadb7564d1266
- **42.00s | G6** Action trial ended: cabb0e8a3e6048719fd476654c5fbb65; obs=gga-1:blarglike:840; refs: 5a8394d98fc54bd4b37917ec940b7edb
- **42.20s | G6** Action trial ended: aad8cb12edaf450183e3caa906a402c1; obs=gga-1:blarglike:844; refs: 8e574d4703fc444295b3a91744dc8956
- **42.40s | G6** Action trial ended: 6b7eb758ca7f4af7b18f3a1bee9b935d; obs=gga-1:blarglike:848; refs: 2e00450e64974d60bfa00e5b6f473b1d
- **42.40s | G2** Lifecycle active->success; obs=gga-1:blarglike:848; state="success"; refs: d7dea7e4b83345e29f3372ff4ecd82ca
- **42.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:848; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: b1cb48f89d35456e866a271718b18401
- **42.60s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: df28b301de8a42288018b31c0fe9a825
- **42.60s | G6** Action trial ended: 761ec28b0c0a4ebb9a093767c8c30dc1; obs=gga-1:blarglike:852; refs: 61e211a165df49eaa2868cca3d35f195
- **42.60s | G2** Lifecycle success; obs=gga-1:blarglike:852; state="success"; refs: feb5024999fd419490fd6f5ac8c397d0
- **42.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:852; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 43.4s; refs: 7cca267bc8c546c398f6b8bcdb1ac494, 499f4cde92244026b4903796d137764f, 8a0e3d167f764d67aa1c145bd4a451f1, +2 trace refs
- **42.80s | G6** Action trial ended: 11c4f8e2595a4348b2a121a819d0ab8f; obs=gga-1:blarglike:856; refs: 82fc6f62026f49a2bd3aa4f3a9f07dc0
- **42.80s | G2** Lifecycle success; obs=gga-1:blarglike:856; state="success"; refs: 192f51d0e15b4353adbf021d4d48a0a8
- **43.00s | G6** Action trial ended: 922e1706dac4439292c6b6a9cc614db2; obs=gga-1:blarglike:860; refs: 0c52558826094059b1ae8f1ef8004f4a
- **43.00s | G2** Lifecycle success; obs=gga-1:blarglike:860; state="success"; repeated 3 times through 43.4s; refs: 5abed54a3b0044dfbd0aafe179b6791d, 6bd8535ae1df4bb0bd424805b4e52433, 73d13d82f74d453fabe92a2d0b46c06b
- **43.20s | G6** Action trial ended: eff018ef6b2e453ab582cfd93b452ca7; obs=gga-1:blarglike:864; refs: a66521c3cf284ea195aca6a60219d8dd
- **43.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=69 (+64 provisional); obs=gga-1:blarglike:864; player_identity_confidence=0.0; entities=[]; entity_count=69; refs: 5fa8d34f9f6c460c8842eddde2f5c7bc
- **43.40s | G6** Action trial ended: dd99ff115a4745aa9878ba82b507e88b; obs=gga-1:blarglike:868; refs: 62ad5316fc8044409749e885f6b59ea8
- **43.60s | G6** Action trial ended: d879a2d942d04d5fbb2e4881cfc3320a; obs=gga-1:blarglike:872; refs: c704be5d14de4a04bfef117aaa5cc42e
- **43.60s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:872; state="uncertain"; refs: a14f76308a1645109d122a23c04df6b3
- **43.60s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:872; action={"params": {"hold_ms": 50, "key": "ArrowUp"}, "tool": "press_key"}; visual=unclear; repeated 6 times through 44.6s; refs: 0458a49936f143f48832ad53c0ae8754, 7eb5d9610b4b46bf866055f6fcec1371, 223603586f0a434bb0672bdc362fbbc0, +3 trace refs
- **43.80s | G4** Physical input dispatched: ArrowUp; action={"action": "press_key", "duration": 0.05, "key": "ArrowUp"}; refs: db3b6985edfb44e58d5c693936802929
- **43.80s | G6** Action trial ended: 1f6f51a21fac463abe8996dbc07aa212; obs=gga-1:blarglike:876; refs: cca0c653081a4109b496a890369871f4
- **43.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:876; state="uncertain"; refs: ce648adf183a408baa4c3a9f74e11551
- **43.80s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8522, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:876; player_track_id="cpu-provisional:gga-1:blarglike:8522"; player_identity_confidence=0.6; entities=[]; refs: 9f3886fbc6594805a083787db505711b
- **44.00s | G6** Action trial ended: a5f8bc9e0ed8495fb049c9b2a4fdf4b9; obs=gga-1:blarglike:880; refs: 912c9dd912e440b39c05697bb09d337c
- **44.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:880; state="uncertain"; refs: 805caf9ebdfb44078b5d528b00c49b76
- **44.00s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8522, identity=0.60, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:880; player_track_id="cpu-provisional:gga-1:blarglike:8522"; player_identity_confidence=0.6; entities=[]; refs: 23ea664a8cb24c53892aaaf2abdd8dbf
- **44.20s | G6** Action trial ended: eb7894c71bec4053940da450eea4b031; obs=gga-1:blarglike:884; refs: d0d64be056684f4c839ace43f737f8e8
- **44.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:884; state="uncertain"; refs: 294a6b4d208b4a8d902d17478c91f00f
- **44.20s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8522, identity=0.60, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:884; player_track_id="cpu-provisional:gga-1:blarglike:8522"; player_identity_confidence=0.6; entities=[]; refs: 8a65a187616242e5b8d28206843ba87d
- **44.40s | G6** Action trial ended: 751434eb9b984324a49d02868d72d649; obs=gga-1:blarglike:888; refs: f2f9587024c543e5a57f17458fbff83b
- **44.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:888; state="uncertain"; refs: b109b7b1b79f41e69a725cec83463fe2
- **44.40s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8522, identity=0.60, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:888; player_track_id="cpu-provisional:gga-1:blarglike:8522"; player_identity_confidence=0.6; entities=[]; refs: 8b00952391454dffbacc56835c49ded1
- **44.60s | G6** Action trial ended: d70b61621d03467aa3a30181b7c81e24; obs=gga-1:blarglike:892; refs: b8846ba0e4f4413faca734fc4e0cd6a6
- **44.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:892; state="uncertain"; refs: e641104f083a491bbb2cfc3e96396780
- **44.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:8522, identity=0.60, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:892; player_track_id="cpu-provisional:gga-1:blarglike:8522"; player_identity_confidence=0.6; entities=[]; refs: 98a779ea6e1d48fabdd1998288dbf1a7
- **44.80s | G3** CPU selected ArrowDown; obs=gga-1:blarglike:896; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; intended_effect="produce the documented effect of ArrowDown"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 28 times through 50.2s; refs: b10fa5ab4dca453ba9ca413afc5a840c, 510eb50b61d74a829f8f5e4627c7317c, 8ead0f690dc94570a7c2d223c640b93b, +25 trace refs
- **44.80s | G6** Action trial ended: 164b39caf245417d9a316c538afbfdcd; obs=gga-1:blarglike:896; refs: ae9b212ef7214c0e9957601f7d093b89
- **44.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:896; state="uncertain"; repeated 9 times through 46.4s; refs: 4f0847d8cc464b41be7b96743f398db1, ca821e2c5a2e4b2da4a4722560d4f99e, 2d1ad551994542aab3ce9a0e64b6813b, +6 trace refs
- **44.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:896; action={"params": {"hold_ms": 50, "key": "ArrowDown"}, "tool": "press_key"}; visual=unclear; repeated 28 times through 50.2s; refs: 56f80005b1f342ddacaeebef6c60a79a, b5a13ec4cb834e49a1e9e80e44e3544a, caee7b6f09264a8591cb81a197d9ba1d, +25 trace refs
- **45.00s | G4** Physical input dispatched: ArrowDown; action={"action": "press_key", "duration": 0.05, "key": "ArrowDown"}; refs: f801a07bbcb14c1b92098ca571a2b06c
- **45.20s | G6** Action trial completed: d0ac23c213ec4e61939d259a4db12cd3; obs=gga-1:blarglike:904; refs: 1d8a00cec177440cbd94061813e6c398
- **45.60s | G6** Action trial completed: 48554107f182466db003dd0822e97dd7; obs=gga-1:blarglike:912; refs: f6414223736a4b899243f6e33748ece2
- **46.00s | G6** Action trial completed: 778208fd8c1d4032a47dd86cabc12c73; obs=gga-1:blarglike:920; refs: 2b3f4898ce0a40c086c67060c7005fcb
- **46.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:924; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: e2a6d3dd8acb42fca85071df353e98db
- **46.40s | G6** Action trial completed: c6f53f4114b343a1b262b315bc263bce; obs=gga-1:blarglike:928; refs: 93a6579eb1974ac9838edd56f1ecbd42
- **46.60s | G2** Lifecycle uncertain->active; obs=gga-1:blarglike:932; state="active"; refs: ac9a85b342d948069b124c5269c90a7f
- **46.80s | G6** Action trial completed: 2e8880d2a8394a30bb612fb531222db0; obs=gga-1:blarglike:936; refs: 9752bb07fd1a43a9ab0ec1a73cfb107a
- **47.20s | G6** Action trial completed: fe0e267ff2f44e2e87487b3894383b47; obs=gga-1:blarglike:944; refs: 4ef7e2f1339f46d18625961701eb57bc
- **47.60s | G6** Action trial completed: a3e39b25698f49ce8a4aef35261cb886; obs=gga-1:blarglike:952; refs: 5536eb619ce54d7b8f9f62f554448265
- **48.00s | G6** Action trial completed: 9aaa2e853e884a2cad9309d55706494c; obs=gga-1:blarglike:960; refs: f875c4f67b5041f0a23a0fe6e0b2f271
- **48.40s | G6** Action trial completed: dd9644bf0e1f43f3ad398040fbd73899; obs=gga-1:blarglike:968; refs: 3cdaad66c10f45c889e6a79afbe3ec0e
- **48.80s | G6** Action trial completed: 68f0fa84bd97422ebfb3571ad510716b; obs=gga-1:blarglike:976; refs: 795f62ccbf68404a831305ce1dd2f0fe
- **49.20s | G6** Action trial completed: f519e4686e994e719cb99ec103f799f3; obs=gga-1:blarglike:984; refs: 1b3cd09093c949ffb17465aeec63aee1
- **49.60s | G6** Action trial completed: 32e0164d67b64f4e88782be8d6e30459; obs=gga-1:blarglike:992; refs: 8424018a4ead412ab790ef6288a60979
- **50.00s | G6** Action trial completed: be2c87a240644a048bd7417b50320aed; obs=gga-1:blarglike:1000; refs: f7401dcbdfbd44dd8bcd085c12c8468a
- **50.20s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1004; repeated 2 times through 51.8s; refs: 4f3348d9b3d6464db0ee9ce68c190ee3, 1ac5b8e196e54d97b37c96ae73d80d39
- **50.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1008; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 41 times through 58.4s; refs: d96c5777382047d48d3814ae2bf5d463, 22b789685c6c4346bd34253f31d6af3e, c1d6afd7ee184b0eba8f2eb5a542afe8, +38 trace refs
- **50.40s | G6** Action trial ended: d7756cf699d7442d9ff1f0975ee5e659; obs=gga-1:blarglike:1008; refs: d492ee4b4eb243d2b084bdf132372c44
- **50.40s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1008; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 33 times through 56.8s; refs: 28e965117d8843ee867952724d301df2, e2405b5bb2254696b6453d3be282e33a, 01ff82e2844f451f91df0332e6f1a646, +30 trace refs
- **50.60s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: ff0d904b905d410ab7a7a901c4ec477b
- **50.80s | G6** Action trial completed: 065d7bd8dedd4ec4adb864cd65f5c1e8; obs=gga-1:blarglike:1016; refs: be4e5304f7e94abcadc322e3ca4bcc38
- **51.20s | G6** Action trial completed: 8987b63de9dc4090b0194479e05de15e; obs=gga-1:blarglike:1024; refs: 24a103f3c8d1423eb706dca598da0959
- **51.60s | G6** Action trial completed: f8d3bba8f69c4ab78b21a34f4c8fcd50; obs=gga-1:blarglike:1032; refs: 736455a8c60f40249fffcb63351d6707
- **52.00s | G6** Action trial completed: 59829cea38a44c6ba5ccd98d42bdef74; obs=gga-1:blarglike:1040; refs: 9fbb54f84d114c65813f69cbac8ca50e
- **52.40s | G6** Action trial completed: 28023ebad2b94cdeb4117fc5dbbcbadf; obs=gga-1:blarglike:1048; refs: 2276bad1858940afb6eec2a1ed091787
- **52.80s | G6** Action trial completed: d66a765cc270433eb90789875a5c7d54; obs=gga-1:blarglike:1056; refs: 5b8c8f8dd6a84f00a043b44ecd984034
- **53.20s | G6** Action trial completed: b493b2b52936434aa2a3c2e67bd2aaac; obs=gga-1:blarglike:1064; refs: 86227628824a41d5912f52949eac0109
- **53.60s | G6** Action trial completed: b821ad9269b549959168037523fb6e28; obs=gga-1:blarglike:1072; refs: 959ade00a200403ab7fe443faf308a8c
- **54.00s | G6** Action trial completed: df4b3f421da2442abec81f6c1308be3f; obs=gga-1:blarglike:1080; refs: 507015bf8f5d4d5d817810a9f171466d
- **54.40s | G6** Action trial completed: c0804136224e4e6da3b66fd1bbdc868d; obs=gga-1:blarglike:1088; refs: a89cd63b24424795a05c74545f2be2f3
- **54.80s | G6** Action trial completed: e5d2b477ada341abaa173b84762c0c06; obs=gga-1:blarglike:1096; refs: 45041e28d79d4973acce2df39f6e01dc
- **55.20s | G6** Action trial completed: b7ebbd1ff89d4eab9fad2a835e1410c5; obs=gga-1:blarglike:1104; refs: 81c28e3511714a1889f1585e52d83c96
- **55.40s | G6** Learning update: rejection_attributed; obs=gga-1:blarglike:1108; refs: 2fc685e8eff341919428b9518f1b038f
- **55.60s | G6** Action trial ended: b8087ef6b7434ca7bbd476a7f5acc51b; obs=gga-1:blarglike:1112; refs: 05edb38130ee41839bbc92df91574fe6
- **55.80s | G6** Action trial ended: df7392d218ed4e5a8289d582e4ee623d; obs=gga-1:blarglike:1116; refs: 22fa3ace304c46349ed56d8f2f762a3f
- **56.00s | G6** Action trial ended: 877ef16a32b3436a81eabcc164deb041; obs=gga-1:blarglike:1120; refs: a0306802eb7f44c38cf008c389a75e31
- **56.20s | G6** Action trial ended: 441b6e3606714af5a2b26b1794559246; obs=gga-1:blarglike:1124; refs: b8579b2c7a9943b2a68efa549f273d27
- **56.40s | G6** Action trial ended: eb6a85126bba41da8376d3e4a2dbd5ca; obs=gga-1:blarglike:1128; refs: f24b3b59155c4190bb98fda073ce467b
- **56.50s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 8ed3a48171f54736bb45a8010dc0407c
- **56.50s | G2** Entity state changed: threat appeared; state="appeared"; refs: baed29c68f2b4359aec9315f009fa2bd
- **56.50s | G2** Entity state changed: threat appeared; state="appeared"; refs: eea48ee09ea04271aeba9f687245606d
- **56.50s | G2** Entity state changed: threat missing; state="missing"; refs: efea43d4bb0a479dbeb9aac4611cc0b6
- **56.60s | G6** Action trial ended: 8d6146b5276743d8bf7f268139332f14; obs=gga-1:blarglike:1132; refs: d8b0de43195e471294715652926031e2
- **56.80s | G6** Action trial ended: 1abe5e15cc4d4ab68168d38b96153a47; obs=gga-1:blarglike:1136; refs: 0740ceacc239495286dfcece94b2c71a
- **57.00s | G6** Action trial ended: 34122c4d493747e6831d7e628a2e1ee9; obs=gga-1:blarglike:1140; refs: 25053304caf54a58837ee8734b31c6b3
- **57.00s | G2** Lifecycle active->success; obs=gga-1:blarglike:1140; state="success"; refs: 7612d0b2e53d48e3bfe7c9b26a5ba44a
- **57.00s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1140; action={"params": {"hold_ms": 50, "key": "r"}, "tool": "press_key"}; visual=unclear; refs: 1a567266010648f496d3ef1411e5c9b0
- **57.20s | G4** Physical input dispatched: r; action={"action": "press_key", "duration": 0.05, "key": "r"}; refs: 831c9b2a5c174ab3865d12bc85b9deeb
- **57.20s | G6** Action trial ended: f7d3cb0a39554cb9935df2244d03a443; obs=gga-1:blarglike:1144; refs: 58b0e5a906ac48aa8ff1f22a8f44daa9
- **57.20s | G2** Lifecycle success; obs=gga-1:blarglike:1144; state="success"; refs: a5935ed2df764978a9c1a8891847f3a6
- **57.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1144; action={"params": {}, "tool": "skip"}; visual=unclear; repeated 5 times through 58.0s; refs: f3bf0be793ee4b4aa486ff1baff7de50, 12e3a8aec15348e497b8da61a6253f6f, cda5bcb75837493c920d2528a666758d, +2 trace refs
- **57.40s | G6** Action trial ended: cb3156090fdf4f779e3bf0f0da35b759; obs=gga-1:blarglike:1148; refs: 868c9a0b4e0d48d78f018a03450c2c96
- **57.40s | G2** Lifecycle success; obs=gga-1:blarglike:1148; state="success"; refs: 16252a29857e48ddb09e9187c14ff58d
- **57.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1148; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 351d2b9e797a4747bcf284df69b84061
- **57.60s | G6** Action trial ended: 9c38a31d5626455291e47514aa48db36; obs=gga-1:blarglike:1152; refs: 0f8b1dc9f98d4238b70e439ab8667389
- **57.60s | G2** Lifecycle success; obs=gga-1:blarglike:1152; state="success"; repeated 3 times through 58.0s; refs: 95346206639f4a0d9955b50c43ec54fe, b01a67334f0045c483e8f2681a80542c, 0242d0afa71f4801a0cf24cab60fde64
- **57.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=67 (+64 provisional); obs=gga-1:blarglike:1152; player_identity_confidence=0.0; entities=[]; entity_count=67; refs: d58a88784f8b4e41ba5072f6be32646a
- **57.80s | G6** Action trial ended: 55d2a96ef21a44fcb1783e62d8b7f84a; obs=gga-1:blarglike:1156; refs: f7abd484a01b43aab446c570ca653f05
- **57.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=68 (+64 provisional); obs=gga-1:blarglike:1156; player_identity_confidence=0.0; entities=[]; entity_count=68; refs: 4d332b5b208145bba0d4ece42dbd5925
- **58.00s | G6** Action trial ended: b36f3c131e6243f999878b5d78f2ae65; obs=gga-1:blarglike:1160; refs: 8b9c75a2f33f4a69895f3138aae5926d
- **58.20s | G6** Action trial ended: 7e6ae61c55f54df28daf0087d60ec976; obs=gga-1:blarglike:1164; refs: 3ec3de1ff4a947e1b658a5a4a44d8318
- **58.20s | G2** Lifecycle success->uncertain; obs=gga-1:blarglike:1164; state="uncertain"; refs: af309c65d8d54edba84ec3961c376fd6
- **58.20s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1164; action={"params": {"hold_ms": 50, "key": "ArrowLeft"}, "tool": "press_key"}; visual=unclear; repeated 8 times through 59.6s; refs: d5641f93ef30491285db67a2050acd80, a7df559d890046a99c2b3138750ae48e, 42f336222cf844f0ba38e7a388d2cfbe, +5 trace refs
- **58.40s | G4** Physical input dispatched: ArrowLeft; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; refs: 3282227a70984f96875b00cae299ba7b
- **58.40s | G6** Action trial ended: 503d2c4ab60145b989c97d387773b432; obs=gga-1:blarglike:1168; refs: 766a69d8a96e4b91b63d3849f4d271dc
- **58.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1168; state="uncertain"; refs: bb49e5a6b8c344dfbc4e66b009ab088c
- **58.40s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1168; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: 1f8d1d81b1ed483bb34b5a87a9102a77
- **58.60s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1172; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 4 times through 59.2s; refs: 96825db2c2b74cf5b3d8b0acca4ea8d3, 0764e240a41e4b6da36776ff442383fb, 06773c0973914acba000406582ea1c64, +1 trace refs
- **58.60s | G6** Action trial ended: 744cb70c0b954465b4275cde4c15134f; obs=gga-1:blarglike:1172; refs: 8b00a8d9c7f74dbba958e783750db66b
- **58.60s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1172; state="uncertain"; refs: a628e5a1b3eb4c6d903e96c22de4dce8
- **58.60s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+3 provisional); obs=gga-1:blarglike:1172; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: c02b3cdd953248c5b5baa3441a7adb7c
- **58.80s | G6** Action trial ended: 2f86f47b7d4b42f185b6adf3e3dd90f8; obs=gga-1:blarglike:1176; refs: 86e715129b94454a8bf3ea15af9718a8
- **58.80s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1176; state="uncertain"; refs: 4613f25a3d4b43829ae9cedb10b30f71
- **58.80s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=3 (+48 provisional); obs=gga-1:blarglike:1176; player_identity_confidence=0.0; entities=[]; entity_count=3; refs: dda46c0db8ca41bd951bfc1b9a8bbfc9
- **59.00s | G6** Action trial ended: 92417d40ddd541b3bcd11324a50275a7; obs=gga-1:blarglike:1180; refs: 3fa97e3500494528b438d52907117a3c
- **59.00s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1180; state="uncertain"; refs: b15e7d1585034eea8ac520dc85d2ffad
- **59.00s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=48 (+64 provisional); obs=gga-1:blarglike:1180; player_identity_confidence=0.0; entities=[]; entity_count=48; refs: 83824e18323b4b44bd435e78c6878591
- **59.20s | G6** Action trial ended: 1c578612f399469cbdc04a2698f31f57; obs=gga-1:blarglike:1184; refs: 51bbe1c13b6544988fb2c5a1a9c9cdbe
- **59.20s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1184; state="uncertain"; refs: 3db241bbdb724864a2e92c5d2dc3d5cd
- **59.20s | G2** Spatial snapshot changed: player=unidentified, identity=0.00, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1184; player_identity_confidence=0.0; entities=[]; entity_count=64; refs: dc698d759aef4128be902f33d394f335
- **59.40s | G3** CPU selected ArrowLeft; obs=gga-1:blarglike:1188; action={"action": "press_key", "duration": 0.05, "key": "ArrowLeft"}; intended_effect="produce the documented effect of ArrowLeft"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; repeated 2 times through 59.6s; refs: 2755a50fdac14dad907050279f1ecb4c, ed982681c6014964b61f08845c7b1262
- **59.40s | G6** Action trial ended: 511061f9bb904a069735a3c924d60724; obs=gga-1:blarglike:1188; refs: b00323896a01432c9b6eb58c27383a05
- **59.40s | G2** Lifecycle uncertain; obs=gga-1:blarglike:1188; state="uncertain"; repeated 3 times through 59.8s; refs: 170d855afb30471f954bd16943c9d0c8, 1199e894107b44faa8fbe369d5431fb1, d3996f93d0d143d59ee9db3beb23a89f
- **59.60s | G6** Action trial ended: 691c907b4d734a3c9c36879b847221f1; obs=gga-1:blarglike:1192; refs: 9502338abf7e4580ab0cb2a26a3c65e4
- **59.60s | G2** Spatial snapshot changed: player=cpu-provisional:gga-1:blarglike:16439, identity=0.57, position=unknown, entities=64 (+64 provisional); obs=gga-1:blarglike:1192; player_track_id="cpu-provisional:gga-1:blarglike:16439"; player_identity_confidence=0.57; entities=[]; refs: 0ed57c43bffa41dca79ab6e168dec3d1
- **59.80s | G3** CPU selected ArrowRight; obs=gga-1:blarglike:1196; action={"action": "press_key", "duration": 0.05, "key": "ArrowRight"}; intended_effect="produce the documented effect of ArrowRight"; selection_rationale={"causal_effect_preference": 0.0, "controllability": 0.0, "exploration": 0.0, "exploration_bonus": 0.4, "mechanics_prefe; visual=unclear; refs: 0c63fea2acce40839a6da9a490147c7e
- **59.80s | G6** Action trial ended: 9cdffae836f94880987056d3b6948674; obs=gga-1:blarglike:1196; refs: 0213acc2cd4e4953942f5f184830dbf8
- **59.80s | G3** Final behaviour source=cpu; obs=gga-1:blarglike:1196; action={"params": {"hold_ms": 50, "key": "ArrowRight"}, "tool": "press_key"}; visual=unclear; refs: 1b17cad827844754b27a49e69bbae341
- **75.55s | G2** Entity state changed: threat reacquired; state="reacquired"; refs: 2d990ed828d649b29486c55267472b0b
- **75.55s | G2** Entity state changed: threat appeared; state="appeared"; refs: 8e17e8f6943c4288b0fc7430a37ceb9d
- **75.55s | G2** Entity state changed: threat appeared; state="appeared"; refs: eb7b7516c47744e5b1af42adf74fe2c2
- **75.55s | G2** Entity state changed: threat missing; state="missing"; refs: 877b7a70c32542c5bd3dec5bf183bd40
- **75.55s | G2** Entity state changed: threat missing; state="missing"; refs: 31d146a730f54117a3496538bb2de09c
- **75.55s | G2** Entity state changed: threat missing; state="missing"; refs: 2ba47390b0234cd2b86a5244c541e417
- **76.13s | G2** Entity state changed: threat missing; state="missing"; refs: 98f1c222727d4eb989c23186a863ca6b
- **76.86s | G2** Entity state changed: threat missing; state="missing"; refs: abe80ea4c6584b30a37b3985cf9f7132
- **79.59s | G4** Inputs released during interruption; refs: 9cdd035489254a288f163dcbaca707b6

## LLM visual decision assessments (sampled)

No structured semantic decision assessments were returned. Deterministic action-trial and reward assessments remain authoritative; this section is unavailable for this run.

## Original 100-check coverage

| Original check | Requirement | Coverage | Current check | Result |
|---|---|---|---|---|
| F1-01 | Primary objective initialized | Covered | F1-01 | PASS |
| F1-02 | Objective updates preserve provenance | Unimplemented | — | — |
| F1-03 | Objective consistency across strategy updates | Unimplemented | — | — |
| F1-04 | Intermediate objectives have observable completion criteria | Unimplemented | — | — |
| F1-05 | Objective changes have supporting evidence | Unimplemented | — | — |
| F1-06 | Completed or obsolete objectives are retired appropriately | Unimplemented | — | — |
| F2-01 | Screenshot availability and integrity | Missing evidence | F2-01 | INSUFFICIENT_EVIDENCE |
| F2-02 | Screenshot freshness at decision time | Not applicable | F2-02 | NOT_APPLICABLE |
| F2-03 | Repeated or frozen screenshots | Unimplemented | — | — |
| F2-04 | Black, blank or loading-screen persistence | Unimplemented | — | — |
| F2-05 | Visual feature validity and numerical bounds | Unimplemented | — | — |
| F2-06 | Scene-change detection consistency | Unimplemented | — | — |
| F2-07 | Visual detection confidence and coverage | Unimplemented | — | — |
| F2-08 | Visual processing latency and missed observations | Unimplemented | — | — |
| F3-01 | Episode and scene isolation of world state | Unimplemented | — | — |
| F3-02 | Observation provenance of stored facts | Unimplemented | — | — |
| F3-03 | Stale world-state information | Unimplemented | — | — |
| F3-04 | Contradictory structured knowledge | Unimplemented | — | — |
| F3-05 | Confidence updates and supporting evidence | Unimplemented | — | — |
| F3-06 | Temporal consistency of tracked entities and state | Unimplemented | — | — |
| F3-07 | Relevant memory retrieval and context duplication | Unimplemented | — | — |
| F4-01 | Action-effect attribution to actual executed inputs | Unimplemented | — | — |
| F4-02 | Input-to-effect temporal consistency | Unimplemented | — | — |
| F4-03 | Repeated mechanics experiments without new evidence | Unimplemented | — | — |
| F4-04 | Mechanics claims with supporting observations | Unimplemented | — | — |
| F4-05 | Contradictory mechanics hypotheses | Unimplemented | — | — |
| F4-06 | Predicted versus observed action effects | Unimplemented | — | — |
| F4-07 | Utilization of previously confirmed mechanics | Unimplemented | — | — |
| F5-01 | Strategic request trigger validity | Unimplemented | — | — |
| F5-02 | Event deduplication and cooldown effectiveness | Unimplemented | — | — |
| F5-03 | Strategic proposal freshness | Not applicable | F5-03 | NOT_APPLICABLE |
| F5-04 | Strategic proposal applicability | Unimplemented | — | — |
| F5-05 | Strategy lifetime and premature replacement | Unimplemented | — | — |
| F5-06 | Objective and strategy churn | Unimplemented | — | — |
| F5-07 | Guidance references valid action candidates | Unimplemented | — | — |
| F5-08 | Expected outcomes are subsequently assessed | Unimplemented | — | — |
| F5-09 | Actual influence of strategic guidance | Unimplemented | — | — |
| F5-10 | Strategy continuation, replacement and recovery effectiveness | Unimplemented | — | — |
| F6-01 | Macro response contract validity | Unimplemented | — | — |
| F6-02 | Macro compilation correctness | Unimplemented | — | — |
| F6-03 | Macro timing and execution horizon | Not applicable | F6-03 | NOT_APPLICABLE |
| F6-04 | Macro activation and rejection reasons | Missing evidence | F6-04 | INSUFFICIENT_EVIDENCE |
| F6-05 | Macro completion and interruption consistency | Partial | R-07 | PASS |
| F6-06 | Generated-controller source validation | Unimplemented | — | — |
| F6-07 | Generated-controller activation and initialization | Unimplemented | — | — |
| F6-08 | Controller action validity and applicability | Unimplemented | — | — |
| F6-09 | Controller failure, termination and fallback | Unimplemented | — | — |
| F6-10 | Actual controller utilization and gameplay contribution | Unimplemented | — | — |
| F7-01 | Decision cadence against the 200 ms target | Partial | R-04 | PASS |
| F7-02 | Missed decision boundaries and scheduling gaps | Covered | R-04 | PASS |
| F7-03 | Screenshot capture latency | Covered | R-01 | PASS |
| F7-04 | Decision computation latency | Covered | R-02 | PASS |
| F7-05 | Observation-to-action latency | Covered | R-03 | PASS |
| F7-06 | Exclusive execution ownership | Partial | R-08 | PASS |
| F7-07 | Intended versus dispatched input consistency | Not applicable | F7-07 | NOT_APPLICABLE |
| F7-08 | Execution completion and cancellation | Partial | R-07 | PASS |
| F7-09 | Key and mouse release correctness | Partial | R-08 | PASS |
| F7-10 | Action duration and repeat timing | Unimplemented | — | — |
| F7-11 | Fallback execution after failures | Unimplemented | — | — |
| F7-12 | Episode termination and runtime resource cleanup | Unimplemented | — | — |
| F8-01 | Assessment availability and coverage | Unimplemented | — | — |
| F8-02 | Reward validity and numerical bounds | Unimplemented | — | — |
| F8-03 | Reward attribution to executed actions | Unimplemented | — | — |
| F8-04 | Reward correlation with evaluator-side progress | Unimplemented | — | — |
| F8-05 | Positive rewards during objective regression | Unimplemented | — | — |
| F8-06 | Negative rewards during objective improvement | Unimplemented | — | — |
| F8-07 | Potentially false stagnation assessments | Unimplemented | — | — |
| F8-08 | Strategy success and failure evidence | Unimplemented | — | — |
| F8-09 | Assessment horizon adequacy | Unimplemented | — | — |
| F8-10 | Consistency between expected and observed outcomes | Unimplemented | — | — |
| F9-01 | Learning updates supported by actual execution | Unimplemented | — | — |
| F9-02 | Repeated ineffective actions | Unimplemented | — | — |
| F9-03 | Repeated unsuccessful strategies | Unimplemented | — | — |
| F9-04 | Penalty applicability and contextual consistency | Not applicable | F9-04 | NOT_APPLICABLE |
| F9-05 | Penalty effectiveness against objective progress | Unimplemented | — | — |
| F9-06 | Exploration and exploitation balance | Unimplemented | — | — |
| F9-07 | Utilization of successful actions and strategies | Unimplemented | — | — |
| F9-08 | Behavioural improvement over the episode | Unimplemented | — | — |
| M-01 | Model request and response completeness | Partial | R-07 | PASS |
| M-02 | Response contract and schema validity | Partial | R-06 | WARNING |
| M-03 | Output truncation | Unimplemented | — | — |
| M-04 | Inference failures, retries and cancellations | Partial | R-06 | WARNING |
| M-05 | Inference latency and latency outliers | Covered | M-05 | PASS |
| M-06 | Context budget utilization | Unimplemented | — | — |
| M-07 | Redundant prompts, screenshots and history | Unimplemented | — | — |
| M-08 | Useful proposal generation relative to inference workload | Unimplemented | — | — |
| T-01 | Trace schema and required fields | Covered | T-01 | PASS |
| T-02 | Event ID uniqueness | Covered | T-02 | PASS |
| T-03 | Event sequence integrity | Covered | T-02 | PASS |
| T-04 | Timestamp consistency | Unimplemented | — | — |
| T-05 | Correlation ID and reference integrity | Unimplemented | — | — |
| T-06 | Request, proposal and execution lifecycle reconciliation | Covered | R-07 | PASS |
| T-07 | Trace drops, persistence errors and completeness | Partial | T-03 | PASS |
| T-08 | Consistency between traces and reported aggregate metrics | Partial | R-12 | PASS |
| B-01 | Benchmark configuration matches declared protocol | Covered | B-01 | PASS |
| B-02 | Game and episode coverage | Covered | B-02 | PASS |
| B-03 | Gameplay duration and seed correctness | Covered | B-01 | PASS |
| B-04 | Score validity and normalization | Covered | B-03 | PASS |
| B-05 | Aggregate score and metric calculation | Partial | B-03 | PASS |
| B-06 | Historical comparison compatibility | Covered | B-04 | PASS |

## Root-cause investigation status

Investigation statuses: {"complete": 0, "deferred": 4, "failed": 0, "incomplete": 4, "timed_out": 0, "unnecessary": 0}
Investigation attempt outcomes: {"complete": 0, "failed": 0, "incomplete": 4, "timed_out": 0}

Classification freshness: `current`; classification duration: `57.945s`; investigation duration this resume: `417.788s`; cumulative investigation duration: `417.788s`; per-issue limit: `200s`; new calls: `4`; recorded calls: `4`; reused results: `0`; remaining budget: `1294.708s`.

| Issue | Current status | Last attempt | Duration (s) | Timeout (s) | Error |
|---|---|---|---:|---:|---|
| V889-01 | incomplete | incomplete | 95.082 | 200.0 |  |
| V887-04 | incomplete | incomplete | 146.616 | 200.0 |  |
| V889-02 | incomplete | incomplete | 89.411 | 200.0 |  |
| V886-01 | incomplete | incomplete | 86.679 | 200.0 |  |
| V886-03 | deferred | None | N/A | N/A |  |
| V887-01 | deferred | None | N/A | N/A |  |
| V886-02 | deferred | None | N/A | N/A |  |
| NEW-T04-20261208 | deferred | None | N/A | N/A |  |

Codex reported 8 distinct issues and 4 actionable improvements.

## Codex Investigation

See classified issues and individual investigation records.

## Investigation status: Limited


